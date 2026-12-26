"""The runner of roadmap item 10, offline: no gateway, no tool server."""
import asyncio
import json
from pathlib import Path
from types import SimpleNamespace as NS

import pytest

from tools.pilot import messages as M
from tools.trials import gateway as G
from tools.trials import grade as GR
from tools.trials import run as RUN
from tools.trials import settings as S


@pytest.fixture(autouse=True)
def no_waiting(monkeypatch):
    monkeypatch.setattr(G, "WAITS", (0, 0))


def test_core_settings_send_the_pilots_messages():
    for name in S.CORE:
        new = S.messages(S.BY_NAME[name], "D", "P", "/d", "/p")
        assert new == M.messages(M.BY_NAME[name], "D", "P", "/d", "/p")


def test_a_test_setting_differs_from_its_base_in_its_own_sentences_only():
    base_sys, base_user = S.messages(S.BY_NAME["T+R"], "D", "P", "/d", "/p")
    system, user = S.messages(S.BY_NAME["T+R+val"], "D", "P", "/d", "/p")
    assert system == base_sys + S.VALIDATE_FIRST and user == base_user
    system, user = S.messages(S.BY_NAME["T+R+file"], "D", "P", "/d", "/p")
    assert system == base_sys + S.BY_REFERENCE and user != base_user
    assert user.replace(S.ANSWER_FORM_BY_REFERENCE, S.ANSWER_FORM) == base_user
    # the sentence as Omer approved it on 24 December
    assert user.split("\n")[0] == (
        "Solve this PDDL planning problem. Your final answer is the plan and nothing else: the path "
        "of the file a planner tool wrote it to, alone on one line, or, for a plan of your own, one "
        "action per line, in the order of execution, each a parenthesised PDDL action, "
        "e.g. `(pick-up a)`.")


def test_no_gateway_detail_is_in_the_package():
    text = "".join(p.read_text() for p in Path(RUN.__file__).parent.glob("*.py"))
    example = json.loads((Path(RUN.__file__).parent / "gateway.example.json").read_text())
    assert example["base_url"] == "https://gateway.example/v1"
    assert "http://" not in text and "https://" not in text.replace(
        "https://github.com/SPL-BGU/pddl-copilot", "")


def test_missing_gateway_file_halts(tmp_path, monkeypatch):
    monkeypatch.setenv("PDDL_GATEWAY_CONFIG", str(tmp_path / "none.json"))
    with pytest.raises(SystemExit):
        G.load_config()


class Scripted:
    """Stands for the gateway: answers the requests of one trial from a list."""
    def __init__(self, replies):
        self.replies, self.seen = list(replies), []
        self.chat = NS(completions=NS(create=self.create))

    async def create(self, **kw):
        self.seen.append(kw)
        r = self.replies.pop(0)
        calls = [NS(id=f"c{i}", function=NS(name=n, arguments=json.dumps(a)))
                 for i, (n, a) in enumerate(r.get("calls", []))]
        msg = NS(content=r.get("text", ""), tool_calls=calls or None)
        return NS(id="req", model="served", choices=[NS(message=msg, finish_reason=r.get("finish", "stop"))],
                  usage=NS(model_dump=lambda: {"prompt_tokens": 10, "completion_tokens": 5,
                                               "completion_tokens_details": {"reasoning_tokens": 2}}))


class FakeTools:
    tools = [{"type": "function", "function": {"name": "numeric_planner", "parameters": {}}}]

    def __init__(self, results):
        self.results = results

    async def call(self, name, arguments):
        return json.dumps(self.results[name])


LLM = {"route": "r", "max_tokens": 100}


def test_converse_without_tools_is_one_request():
    c = Scripted([{"text": "(a)\n(b)"}])
    t = asyncio.run(G.converse(c, LLM, "s", "u"))
    assert t["answer"] == "(a)\n(b)" and t["ending"] == "answer" and t["n_requests"] == 1
    assert "tools" not in c.seen[0] and c.seen[0]["model"] == "r" and t["output_tokens"] == 5


def test_converse_calls_the_tool_and_keeps_the_call():
    c = Scripted([{"calls": [("numeric_planner", {"domain": "/d"})]}, {"text": "(a)"}])
    t = asyncio.run(G.converse(c, LLM, "s", "u", FakeTools({"numeric_planner": {"plan": ["(a)"]}})))
    assert t["n_requests"] == 2 and t["ending"] == "answer"
    assert t["tool_calls"][0]["name"] == "numeric_planner"
    assert json.loads(t["tool_calls"][0]["result"]) == {"plan": ["(a)"]}
    assert c.seen[1]["messages"][-1]["role"] == "tool"


def test_converse_marks_a_cut_answer_and_a_trial_without_an_end():
    assert asyncio.run(G.converse(Scripted([{"text": "(a)", "finish": "length"}]), LLM, "s", "u"))["ending"] == "cut"
    loop = Scripted([{"calls": [("numeric_planner", {})]}] * G.MAX_TURNS)
    t = asyncio.run(G.converse(loop, LLM, "s", "u", FakeTools({"numeric_planner": {"error": True}})))
    assert t["ending"] == "turns" and t["n_requests"] == G.MAX_TURNS and t["answer"] == ""


def test_delivered_reads_a_named_plan_file_of_this_run_only(tmp_path):
    plans = tmp_path / "plans"
    plans.mkdir()
    (plans / "plan_1.solution").write_text("(a)\n(b)\n")
    outside = tmp_path / "other.solution"
    outside.write_text("(z)\n")
    assert GR.delivered(f"`{plans / 'plan_1.solution'}`", plans) == (["(a)", "(b)"], "file")
    assert GR.delivered(str(outside), plans)[1] == "text"          # not a file of this run
    assert GR.delivered(str(plans / "plan_1.solution"), None)[1] == "text"   # not by reference
    assert GR.delivered("(a)\n(b)", plans) == (["(a)", "(b)"], "text")


def test_planner_plan_reads_text_or_file(tmp_path):
    f = tmp_path / "p.solution"
    f.write_text("(a)\n")
    as_text = [{"name": "classic_planner", "result": json.dumps({"plan": ["(x)"]})}]
    as_file = [{"name": "numeric_planner", "result": json.dumps({"plan_file": str(f), "plan_length": 1})}]
    failed = [{"name": "numeric_planner", "result": json.dumps({"error": True, "reason": "memory"})}]
    assert GR.planner_plan(as_text) == ["(x)"] and GR.planner_plan(as_file) == ["(a)"]
    assert GR.planner_plan(failed) is None
    assert GR.llm_validated([{"name": "validate_plan", "result": json.dumps({"valid": True})}])
    assert not GR.llm_validated([{"name": "validate_plan", "result": json.dumps({"valid": False})}])


def test_run_cell_writes_a_row_a_problem_resumes_and_stops_at_the_request_limit(tmp_path, monkeypatch):
    class FakeGrader:
        def __init__(self, *a):
            pass

        def grade(self, p, trial, plan_dir):
            return {"delivered_valid": trial["answer"] == "(a)", "delivered_val": None,
                    "delivered_len": 1, "delivered_from": "text", "planner_called": False,
                    "planner_plan_valid": None, "delivered_is_planner_plan": False,
                    "llm_validated": False}
    monkeypatch.setattr(RUN, "Grader", FakeGrader)
    monkeypatch.setattr(RUN.T, "_git", lambda *a: "0" * 40)
    probs = [{"id": f"q{i}", "set": "s", "name": "n", "domain_text": "D", "problem_text": "P",
              "domain_path": str(tmp_path / "f" / "d"), "problem_path": str(tmp_path / "f" / "p"),
              "domain_sha256": "x",
              "problem_sha256": "y"} for i in range(3)]
    n = S.BY_NAME["N"]
    go = lambda client, limit: asyncio.run(RUN.run_cell(  # noqa: E731
        tmp_path, tmp_path, "abcdef0", "llm", LLM, client, n, 1, probs, limit))
    first = go(Scripted([{"text": "(a)"}] * 3), 2 * G.MAX_TURNS)      # room for two trials
    assert first["rows"] == 2 and len(first["held"]) == 1
    second = go(Scripted([{"text": "(b)"}]), 100)                    # asks only the one left
    rows = RUN.read_rows(RUN.cell_dir(tmp_path, "abcdef0", 1, "llm", n) / "trials.jsonl")
    assert second["rows"] == 3 and second["asked"] == 1 and len({r["id"] for r in rows}) == 3
    assert sum(r["delivered_valid"] for r in rows) == 2
    setup = json.loads((RUN.cell_dir(tmp_path, "abcdef0", 1, "llm", n) / "setup.json").read_text())
    assert setup["setting"]["name"] == "N" and "base_url" not in json.dumps(setup)
    monkeypatch.setattr(RUN.S, "messages", lambda *x: ("another system message", "u"))
    with pytest.raises(SystemExit, match="another system message"):
        go(Scripted([]), 100)


class Refusing(Scripted):
    """The gateway refuses the second request of a trial."""
    def __init__(self, error):
        super().__init__([{"calls": [("numeric_planner", {})]}])
        self.error = error

    async def create(self, **kw):
        if not self.replies:
            raise self.error
        return await super().create(**kw)


def _error(status, text):
    e = RuntimeError(text)
    e.status_code = status
    return e


def test_a_conversation_too_long_for_the_llm_ends_the_trial_with_a_row():
    tools = FakeTools({"numeric_planner": {"plan": ["(a)"]}})
    t = asyncio.run(G.converse(Refusing(_error(400, "prompt is too long: 573000 tokens > 262144 maximum")),
                               LLM, "s", "u", tools))
    assert t["ending"] == "too_long" and t["answer"] == "" and t["n_requests"] == 2
    assert len(t["tool_calls"]) == 1 and t["turns"][-1]["chars_sent"] > 0
    t = asyncio.run(G.converse(Refusing(_error(400, "invalid tool schema")), LLM, "s", "u", tools))
    assert t["ending"] == "refused"


def test_a_fault_outside_the_trial_is_raised_and_leaves_no_row():
    tools = FakeTools({"numeric_planner": {"plan": ["(a)"]}})
    for err in (_error(429, "rate limit"), _error(503, "context deadline exceeded upstream"),
                RuntimeError("connection reset")):
        with pytest.raises(RuntimeError):
            asyncio.run(G.converse(Refusing(err), LLM, "s", "u", tools))
