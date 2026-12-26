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
              "domain_path": str(tmp_path / "files" / "d"), "problem_path": str(tmp_path / "files" / "p")}
             for i in range(8)]

    def go(client, n=8, llm=LLM, limit=1000, sample=1):
        return asyncio.run(RUN.run_cell(tmp_path, tmp_path, "abcdef0", "llm", llm, client,
                                        S.BY_NAME["N"], sample, probs[:n], limit))
    go.probs = probs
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
    monkeypatch.setattr(REC, "RUNNER", "changed")
    with pytest.raises(SystemExit, match="another runner_sha256"):
        cell(Scripted([]))


def test_a_trial_that_fails_three_times_gets_a_row_that_says_so(cell):
    down = [_error(503, "x")] * 3                       # the first request and two more
    for k in (1, 2):
        assert cell(Faulty([{"text": "OK"}], down), n=1)["held"] == ["q0"] and not cell.rows()
    assert cell(Faulty([{"text": "OK"}], down), n=1)["held"] == []
    assert [(r["ending"], r["delivered_valid"], r["n_requests"]) for r in cell.rows()] == [("failed", False, 0)]
    assert sum(r.get("counts", False) for r in RUN.read_rows(cell.dir / "failures.jsonl")) == 3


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


def test_an_outage_counts_against_no_problem_however_often_the_run_is_started(cell):
    for _ in range(4):
        assert "stopped" in cell(Faulty([], [_error(503, "x")] * 100))
        assert "refused the key" in cell(Faulty([], [_error(403, "x")] * 100))["stopped"]
    assert not cell.rows()
    assert cell(Scripted([{"text": "(a)"}] * 8))["held"] == [] and len(cell.rows()) == 8


def test_a_problem_that_fails_while_others_work_gets_its_row_at_the_third_start(cell):
    class One(Scripted):                               # an error for q0 only
        async def create(self, **kw):
            if "D0" in kw["messages"][-1]["content"]:
                raise _error(501, "x")
            return await super().create(**kw)
    cell.probs[0]["domain_text"] = "D0"
    assert [cell(One([{"text": "(a)"}] * 8))["held"] for _ in range(3)] == [["q0"], ["q0"], []]
    assert [r["ending"] for r in cell.rows() if r["id"] == "q0"] == ["failed"]


def test_five_timeouts_in_a_row_stop_the_run_and_keep_their_rows(cell):
    res = cell(Faulty([], [APITimeoutError()] * 100))
    assert "ran out of time" in res["stopped"] and {r["ending"] for r in cell.rows()} == {"timeout"}


def test_a_gateway_that_cuts_a_long_request_is_a_timeout_and_a_quick_504_is_a_fault():
    assert G.fault(_error(504, "x"), 200) == "timeout" and G.fault(_error(504, "x"), 2) == "outside"
    assert G.fault(_error(502, "x"), 200) == "outside"


class ClosedResourceError(Exception):
    pass


def test_a_tool_server_that_is_gone_is_no_answer_to_the_llm():
    class Gone:
        async def call_tool(self, *a, **k):
            raise ClosedResourceError
    box = T.Toolbox()
    box.tools, box._session = FakeTools.tools, {"validate_plan": Gone()}
    with pytest.raises(T.ToolsGone):
        asyncio.run(G.converse(Scripted([{"calls": [("validate_plan", {})]}]), LLM, "s", "u", box))


def test_a_row_cut_by_a_kill_is_dropped_and_asked_again(cell):
    cell(Scripted([{"text": "(a)"}] * 2), n=2)
    path = cell.dir / "trials.jsonl"
    path.write_text(path.read_text()[:-20])
    assert len(cell.rows()) == 1
    cell(Scripted([{"text": "(a)"}]), n=2)
    assert len(cell.rows()) == 2 and path.read_text().endswith("\n")


def test_the_settings_of_a_task_share_one_setup(cell, monkeypatch):
    cell(Scripted([{"text": "(a)"}]), n=1)
    monkeypatch.setattr(REC, "machine", lambda: "another")
    with pytest.raises(SystemExit, match="another machine"):
        cell(Scripted([]), n=1, sample=2)


def test_the_machine_does_not_depend_on_the_host_name(monkeypatch):
    REC.machine.cache_clear()
    a = REC.machine()
    REC.machine.cache_clear()
    monkeypatch.setattr(REC.platform, "node", lambda: "another-name")
    assert REC.machine() == a


def test_a_name_that_begins_like_another_llms_is_not_mixed_with_it(tmp_path):
    for name in ("qwen_N", "qwen_big_N"):
        (tmp_path / name).mkdir()
        (tmp_path / name / "trials.jsonl").write_text(json.dumps({"id": name}) + "\n")
    assert [r["id"] for r in RUN.rows_of(tmp_path, "qwen")] == ["qwen_N"]


def test_a_second_run_of_a_cell_halts(cell):
    cell(Scripted([{"text": "(a)"}]), n=1)
    held = RUN.one_run_at_a_time(cell.dir)
    with pytest.raises(SystemExit, match="another run"):
        cell(Scripted([]))
    held.close()


def test_a_changed_reference_answer_halts(cell):
    cell.probs[0]["reference"] = "x"
    cell(Scripted([{"text": "(a)"}]), n=1)
    cell.probs[0]["reference"] = "y"
    with pytest.raises(SystemExit, match="reference of q0 has changed"):
        cell(Scripted([]), n=1)


def test_the_files_of_a_trial_are_there_again_when_the_system_removed_them(cell):
    d = cell.probs[0]["domain_path"]
    cell(Scripted([{"text": "(a)"}]), n=1)
    RUN.Path(d).unlink()
    cell(Scripted([{"text": "(a)"}]), n=2)
    assert RUN.Path(d).read_text() == "D"


def test_an_outage_with_one_problem_left_counts_against_nobody(cell):
    for _ in range(4):
        assert "does not answer" in cell(Faulty([], [_error(503, "x")] * 100), n=1)["stopped"]
    assert not cell.rows()


def test_a_cell_ends_although_many_of_its_problems_always_fail(cell):
    class Six(Scripted):
        async def create(self, **kw):
            if "BAD" in kw["messages"][-1]["content"]:
                raise _error(500, "x")
            self.replies.append({"text": "(a)"})
            return await super().create(**kw)
    for p in cell.probs[:6]:
        p["domain_text"] = "BAD"
    assert [len(cell(Six([]))["held"]) for _ in range(3)] == [6, 6, 0]
    assert sorted(r["ending"] for r in cell.rows()) == ["answer"] * 2 + ["failed"] * 6


def test_timeouts_of_a_gateway_that_answers_do_not_stop_the_run(cell):
    class Slow(Scripted):
        async def create(self, **kw):
            if len(kw["messages"]) == 2:
                raise APITimeoutError
            self.replies.append({"text": "OK"})
            return await super().create(**kw)
    res = cell(Slow([]))
    assert "stopped" not in res and [r["ending"] for r in cell.rows()] == ["timeout"] * 8
