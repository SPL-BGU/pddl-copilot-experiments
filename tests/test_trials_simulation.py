"""Plan simulation, offline: states, the second program, messages, grading, the manifests."""
import json

import pytest

from tools.benchmark import simulation as B
from tools.trials import settings as S
from tools.trials import simulation as SIM

REF = "(at t1 b) (road a b) (= (fuel t1) 4) (= (dist a b) 2.5)"
P = {"id": "simulation_x_5", "reference_text": REF,
     **{f"{x}_text": f"({x} text)" for x in SIM.PARTS}, **{f"{x}_path": f"/f/{x}" for x in SIM.PARTS}}


def test_read_state():
    atoms, values = B.read_state("(On  A b)\n(handempty) (= (Fuel t1) 4.0) (= (total) -2)")
    assert atoms == {"on a b", "handempty"} and values == {"fuel t1": 4.0, "total": -2.0}


@pytest.mark.parametrize("text,right,diff", [
    (REF, True, (0, 0, 0)),
    ("(= (dist a b) 2.50001) (road a b)\n(= (fuel t1) 4.0) (AT t1 b)", True, (0, 0, 0)),
    (REF.replace("(road a b) ", ""), False, (1, 0, 0)),
    (REF + " (at t1 a)", False, (0, 1, 0)),
    (REF.replace("4)", "5)"), False, (0, 0, 1)),
    (REF.replace(" (= (dist a b) 2.5)", ""), False, (1, 0, 0)),
    (REF.replace("road a b", "road b a"), False, (1, 1, 0))])
def test_a_state_is_right_only_when_it_is_the_whole_state(text, right, diff):
    g = SIM.grade(P, {"answer": f"I ran it.\n**STATE:** `{text}`", "tool_calls": []})
    assert g["right"] is right and (g["missing"], g["extra"], g["wrong_value"]) == diff


def test_an_answer_without_a_state_and_a_quoted_form():
    none = SIM.grade(P, {"answer": "The plan works.", "tool_calls": []})
    assert none["right"] is False and none["answered"] is False
    assert SIM.answered("STATE: (p) is the form.\nSTATE: (q)") == ({"q"}, {})
    assert SIM.answered("") is None and SIM.answered(None) is None


def call(state, plan="/f/plan"):
    atoms = [x for x in state if not x.startswith("(=")]
    out = {"valid": False, "final_state": {"true_predicates": atoms,
                                           "numeric_values": [x for x in state if x.startswith("(=")]}}
    return {"name": "get_state_transition", "arguments": {"domain": "/f/domain", "problem": "/f/problem",
                                                          "plan": plan}, "result": json.dumps(out)}


def test_the_tools_state_is_graded_apart_from_the_answer():
    right = ["(at t1 b)", "(road a b)", "(= (fuel t1) 4)", "(= (dist a b) 2.5)"]
    g = SIM.grade(P, {"answer": "STATE: (at t1 b)", "tool_calls": [call(right)]})
    assert g["tool_right"] is True and g["right"] is False and g["tool_input_is_item"] is True
    g = SIM.grade(P, {"answer": f"STATE: {REF}", "tool_calls": [call(right[:2], plan="(other)")]})
    assert g["tool_right"] is False and g["right"] is True and g["tool_input_is_item"] is False


def test_messages():
    n, t, r = (SIM.messages(S.BY_NAME[x], P) for x in S.CORE)
    assert n == t and r[1] == n[1] and r[0] == n[0] + SIM.M.REQUEST
    assert P["id"] not in n[1] and n[1].endswith("/f/domain\n/f/problem\n/f/plan")
    with pytest.raises(ValueError):
        SIM.messages(S.BY_NAME["T+R+file"], P)


VAL_OUT = """Checking next happening (time 1)
Deleting (at t1 a)
Adding (at t1 b)
Updating (fuel t1) (5) by 1 decrease

Checking next happening (time 2)
Updating (fuel t1) (4) by 2.5 increase
Plan executed successfully - checking goal
Goal not satisfied
"""
PROBLEM = "(define (problem p) (:domain d) (:init (at t1 a) (road a b) ; note (x)\n (= (fuel t1) 5)) (:goal (and (at t1 a))))"


def test_the_second_program():
    class Fake:
        def __init__(self, out):
            self.out = out

        def run(self, *_):
            return self.out
    assert B.by_val(Fake(VAL_OUT), "", PROBLEM, "") == ({"at t1 b", "road a b"}, {"fuel t1": 6.5})
    assert B.by_val(Fake(VAL_OUT.replace("(5) by", "(7) by")), "", PROBLEM, "") is None   # not our reading
    assert B.by_val(Fake("Plan failed because of unsatisfied precondition"), "", PROBLEM, "") is None


def test_the_manifests():
    bench, check = (json.loads(B.MANIFEST[w].read_text())["items"] for w in ("benchmark", "check"))
    assert len({i["id"] for i in bench}) == len(bench) == 225 and not {i["from"] for i in bench} & {i["from"] for i in check}
    by = {}
    for i in bench:
        by.setdefault(i["from"], set()).add(i["length"])
        assert any(B.read_state(i["state"])) and i["group"] not in B.NO_COUNTER
    assert all(v == set(B.LENGTHS) for v in by.values())         # the same problems at every length
    states = {}
    for i in bench:
        states.setdefault(i["from"], set()).add(i["state"])
    assert sum(len(v) > 1 for v in states.values()) == len(states)
