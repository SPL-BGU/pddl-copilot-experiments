"""One setup for compared trials, offline: records, halts, failures, the planner lock."""
import asyncio
import json
import threading
import time

import pytest

from test_trials import LLM, FakeTools, Scripted, _error, no_waiting  # noqa: F401
from tools.trials import gateway as G
from tools.trials import records as REC
from tools.trials import run as RUN
from tools.trials import settings as S
from tools.trials import toolbox as T


class Faulty(Scripted):
    """Raises each error of `errors` before it answers from the list."""
    def __init__(self, replies, errors):
        super().__init__(replies)
        self.errors = list(errors)

    async def create(self, **kw):
        if self.errors and (e := self.errors.pop(0)) is not None:
            raise e
        return await super().create(**kw)


class APITimeoutError(Exception):
    pass


def test_an_outside_fault_is_sent_again_and_recorded():
    t = asyncio.run(G.converse(Faulty([{"text": "(a)"}], [_error(503, "x"), _error(429, "y")]), LLM, "s", "u"))
    assert t["answer"] == "(a)" and t["n_requests"] == 1
    assert [(r["status"], r["fault"]) for r in t["retries"]] == [(503, "outside"), (429, "outside")]


def test_a_timeout_ends_the_trial_and_is_not_asked_again():
    c = Faulty([{"text": "(a)"}], [APITimeoutError()])
    t = asyncio.run(G.converse(c, LLM, "s", "u"))
    assert t["ending"] == "timeout" and t["answer"] == "" and not c.seen and len(t["retries"]) == 1


@pytest.fixture
def cell(tmp_path, monkeypatch):
    monkeypatch.setattr(RUN.T, "_git", lambda *a: "0" * 40)

    class NoGrader:
        def __init__(self, *a):
            pass

        def grade(self, p, trial, plans):
            return {"delivered_valid": trial["answer"] == "(a)"}
    monkeypatch.setattr(RUN, "Grader", NoGrader)
    probs = [{"id": f"q{i}", "set": "s", "name": "n", "domain_text": "D", "problem_text": "P",
              "domain_path": "/d", "problem_path": "/p"} for i in range(8)]

    def go(client, n=8, llm=LLM, limit=1000):
        return asyncio.run(RUN.run_cell(tmp_path, tmp_path, "abcdef0", "llm", llm, client,
                                        S.BY_NAME["N"], 1, probs[:n], limit))
    go.dir = RUN.cell_dir(tmp_path, "abcdef0", 1, "llm", S.BY_NAME["N"])
    go.rows = lambda: RUN.read_rows(go.dir / "trials.jsonl")
    return go


def test_every_row_holds_its_setup_and_another_setup_halts(cell, monkeypatch):
    cell(Scripted([{"text": "(a)"}]), n=1)
    row = cell.rows()[0]
    assert all(row[k] for k in REC.FIXED) and row["started_at_utc"].endswith("Z")
    assert len(row["llm_sha256"]) == 16
    with pytest.raises(SystemExit, match="another llm_sha256"):
        cell(Scripted([]), llm={**LLM, "max_tokens": 5})
    first = (cell.dir / "setup.json").read_text()
    cell(Scripted([{"text": "(a)"}]), n=2)
    assert (cell.dir / "setup.json").read_text() == first
    assert len((cell.dir / "starts.jsonl").read_text().splitlines()) == 2
    monkeypatch.setattr(REC, "_sha", lambda text: "changed")
    with pytest.raises(SystemExit, match="another runner_sha256"):
        cell(Scripted([]))


def test_a_trial_that_fails_three_times_gets_a_row_that_says_so(cell):
    down = [_error(503, "x")] * 3                       # the first request and two more
    for k in (1, 2):
        assert cell(Faulty([], down), n=1)["held"] == ["q0"] and not cell.rows()
    assert cell(Faulty([], down), n=1)["held"] == []
    assert [(r["ending"], r["delivered_valid"], r["n_requests"]) for r in cell.rows()] == [("failed", False, 0)]
    assert len((cell.dir / "failures.jsonl").read_text().splitlines()) == 3


def test_five_failures_in_a_row_stop_the_run(cell):
    res = cell(Faulty([], [_error(503, "x")] * 100))
    assert "in a row" in res["stopped"] and len(res["held"]) == 8 and not cell.rows()


def test_a_second_name_of_the_llm_stops_the_run_and_the_next_start(cell):
    cell(Scripted([{"text": "(a)"}]), n=1)

    class Other(Scripted):
        async def create(self, **kw):
            r = await super().create(**kw)
            r.model = "served-2"
            return r
    assert "second name" in cell(Other([{"text": "(a)"}] * 8), n=2)["stopped"]
    with pytest.raises(SystemExit, match="2 names"):
        cell(Scripted([]))


def test_one_planner_at_a_time_on_the_machine(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "PLANNER_LOCK", tmp_path / "lock")
    inside, most = [], []

    def plan():
        with T.PlannerLock():
            inside.append(1)
            most.append(len(inside))
            time.sleep(0.05)
            inside.pop()
    threads = [threading.Thread(target=plan) for _ in range(4)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    assert most == [1, 1, 1, 1]


def test_a_long_tool_answer_is_graded_in_full_and_stored_in_part(monkeypatch):
    monkeypatch.setattr(G, "KEPT_TOOL_RESULT_CHARS", 10)
    c = Scripted([{"calls": [("numeric_planner", {})]}, {"text": "(a)"}])
    t = asyncio.run(G.converse(c, LLM, "s", "u", FakeTools({"numeric_planner": {"plan": ["(a)"] * 50}})))
    assert len(t["tool_calls"][0]["result"]) > 10


def test_a_sweep_covers_every_task_and_setting():
    assert set(RUN.TASKS) == {"plan-generation", "plan-validation", "problem-validation",
                              "domain-validation", "plan-simulation", "no-tool-questions"}
    assert RUN.settings_of("plan-generation") == ("N", "T", "T+R", "T+R+file")
    assert RUN.settings_of("plan-simulation") == ("N", "T", "T+R")
