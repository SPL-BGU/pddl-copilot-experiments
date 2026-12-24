"""The three validation tasks of the runner, offline: no gateway, no tool server."""
import asyncio
import json

import pytest

from test_trials import LLM, Scripted
from tools.benchmark import validation as B
from tools.trials import gateway as G
from tools.trials import run as RUN
from tools.trials import settings as S
from tools.trials import validation as V

TEXTS = {"domain": "(define (domain d))\n", "problem": "(define (problem p) (:domain d))\n",
         "plan": "(move a b)\n(move b c)\n"}


def item(task="plan-validation", truth=False, folder="t0", id="plan_x_invalid"):
    p = {"id": id, "task": task, "track": "classical", "set": "s", "from": "x", "truth": truth,
         "kind": None, "folder": folder}
    for part in V.TASKS[task][0]:
        p |= {f"{part}_text": TEXTS[part], f"{part}_path": f"/f/{part}", f"{part}_sha256": "h"}
    return p


def test_settings_differ_in_the_request_only_and_every_file_is_shown():
    for task, (parts, _, question) in V.TASKS.items():
        p = item(task)
        n, t, r = (V.messages(S.BY_NAME[x], p) for x in S.CORE)
        assert n == t and r[1] == n[1] and r[0] == n[0] + V.M.REQUEST
        assert n[0] == S.messages(S.BY_NAME["N"], "", "", "", "")[0]        # as in plan generation
        assert n[1].startswith(question) and all(TEXTS[x].strip() in n[1] for x in parts)
        assert n[1].endswith("\n".join(f"/f/{x}" for x in parts))
        with pytest.raises(ValueError):
            V.messages(S.BY_NAME["T+R+path"], p)


def test_the_folder_does_not_say_whether_an_item_is_valid():
    ids = [i["id"] for i in json.loads(B.MANIFEST.read_text())["items"]]
    folders = {V.folder_of(i) for i in ids}
    assert len(folders) == len(ids) and not any("valid" in f for f in folders)
    p = item(folder=V.folder_of("plan_x_invalid"))
    p |= {f"{x}_path": f"/f/{p['folder']}/{x}" for x in V.TASKS[p["task"]][0]}
    _, user = V.messages(S.BY_NAME["N"], p)
    assert p["id"] not in user and "invalid" not in user.replace("VERDICT: INVALID", "")


@pytest.mark.parametrize("answer,said", [
    ("VERDICT: VALID", True), ("**VERDICT:** `INVALID`", False), ("verdict : invalid.", False),
    ("Not VERDICT: VALID, since step 3 fails.\nVERDICT: INVALID", False),
    ("The goal holds.\nVALID.", True), ("invalid", False),
    ("The plan is valid.", None), ("VERDICT: unclear", None), ("", None), (None, None)])
def test_verdict(answer, said):
    assert V.verdict(answer) is said


def test_tool_verdict_reads_a_result_that_was_cut():
    long = json.dumps({"valid": False, "status": "INVALID", "report": "x" * 1000}, indent=2)[:200]
    assert V.tool_verdict(long) is False and V.tool_verdict('{"valid": true}') is True
    assert V.tool_verdict('{"error": true, "message": "\\"valid\\": true"}') is None


def test_the_items_own_input_is_known_in_every_notation(tmp_path):
    p = item()
    saved = tmp_path / "plan_1.solution"
    saved.write_text("; saved\n" + TEXTS["plan"])
    for same in ("/f/plan", TEXTS["plan"], ["(move a b)", "(move b c)"], "move a b\nmove b c",
                 "['(move a b)', '(move b c)']", str(saved), "(MOVE a b) (move b  c)"):
        assert V.is_the_items(p, "plan", same), same
    for other in (["(move a b)"], "(move a b)\n(move b d)", "/f/other", None, ""):
        assert not V.is_the_items(p, "plan", other), other
    assert V.is_the_items(p, "domain", "(define\n  (domain d) )") \
        and not V.is_the_items(p, "domain", "(define (domain e))")


def trial(answer, *calls):
    return {"answer": answer, "tool_calls": [
        {"name": n, "arguments": a, "result": json.dumps(r)} for n, a, r in calls]}


def test_grade_separates_the_tools_verdict_from_the_answer():
    p, own = item(), {x: f"/f/{x}" for x in TEXTS}
    g = V.grade(p, trial("VERDICT: VALID", ("validate_plan", own, {"valid": False})))
    assert g["right"] is False and g["tool_right"] is True and g["tool_input_is_item"] is True
    g = V.grade(p, trial("VERDICT: INVALID", ("validate_plan", {**own, "plan": ["(z)"]}, {"valid": False})))
    assert g["right"] is True and g["tool_input_is_item"] is False
    g = V.grade(p, trial("VERDICT: INVALID", ("validate_domain", own, {"valid": True})))
    assert g["task_tool_called"] is False and g["tool_right"] is None and g["tools_called"] == ["validate_domain"]
    g = V.grade(p, trial("", ("validate_plan", own, {"error": True})))
    assert g["right"] is False and g["verdict"] is None and g["task_tool_called"] and g["tool_verdict"] is None


def test_a_run_writes_rows_apart_from_plan_generation_and_reports_valid_and_invalid(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(RUN.T, "_git", lambda *a: "0" * 40)
    monkeypatch.setattr(RUN, "Grader", None)                    # no validator is needed
    todo = [item(truth=t, id=f"i{k}") for k, t in enumerate((True, False, False))]
    go = lambda replies: asyncio.run(RUN.run_cell(  # noqa: E731
        tmp_path, tmp_path, "abcdef0", "llm", LLM, Scripted(replies), S.BY_NAME["N"], 1, todo,
        10 * G.MAX_TURNS, task="plan-validation"))
    assert go([{"text": "VERDICT: VALID"}] * 3)["rows"] == 3
    path = tmp_path / "results/trials/abcdef0/sample1/plan-validation/llm_N/trials.jsonl"
    rows = RUN.read_rows(path)
    assert {r["task"] for r in rows} == {"plan-validation"} and "plan_text" not in rows[0]
    RUN.report(tmp_path, "abcdef0", 1)
    assert "| classical | 1 of 1 | 0 of 2 | 0 |" in capsys.readouterr().out
    assert go([])["asked"] == 0                                 # every item has its row
    todo[0]["plan_text"] = "(other)"
    with pytest.raises(SystemExit, match="another user message"):
        go([])
