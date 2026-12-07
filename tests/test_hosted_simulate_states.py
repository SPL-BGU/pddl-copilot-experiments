"""Unit tests for how tools/reanalysis/hosted_simulate_states.py labels a simulate answer.

No results/ data is read: the answer key and the answers are small hand-made traces.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.reanalysis import hosted_simulate_states as HS  # noqa: E402


def step(i, preds, numeric=None):
    return {"step": i, "action": "" if i == 0 else f"(a{i})",
            "state": {"boolean": [f"({p})" for p in preds], "numeric": numeric or {}}}


def answer(steps):
    return json.dumps({"trajectory": steps})


KEY_STEPS = [step(0, ["p a"]), step(1, ["p b"]), step(2, ["p c"]), step(3, ["p d"])]
ORACLE = HS._normalize_trajectory(KEY_STEPS)


def end(steps, over_cap=False):
    return HS.score(answer(steps), ORACLE, over_cap)


def test_a_full_right_trace_is_all_right_and_the_cap_flag_names_which():
    s = end(KEY_STEPS)
    assert (s["matched"], s["prefix"], s["end"]) == (4, 4, "all right, other")
    assert end(KEY_STEPS, over_cap=True)["end"] == "all right, over cap"


def test_an_answer_that_stops_before_the_end_with_right_states_ends_early():
    s = end(KEY_STEPS[:2])
    assert (s["matched"], s["prefix_lenient"], s["end"]) == (2, 2, "ends early")


def test_a_wrong_first_state_and_a_wrong_later_state_are_told_apart():
    later = [KEY_STEPS[0], KEY_STEPS[1], step(2, ["p x"]), KEY_STEPS[3]]
    s = end(later)
    assert (s["matched"], s["prefix"], s["end"]) == (3, 2, "wrong state later")
    assert s["numeric_only"] is False
    first = [step(0, ["p x"])] + KEY_STEPS[1:]
    s = end(first)
    assert (s["prefix"], s["end"], s["numeric_only"]) == (0, "initial state differs", False)


def test_a_first_state_that_differs_in_a_numeric_value_alone_is_counted_apart():
    steps = [step(i, [p], {"(total-cost)": 0}) for i, p in enumerate(["p a", "p b", "p c", "p d"])]
    s = end(steps)
    assert (s["matched"], s["end"], s["numeric_only"]) == (0, "initial state differs", True)


def test_a_cut_off_answer_is_read_by_the_lenient_score_only():
    cut = answer(KEY_STEPS)[:-40]
    s = HS.score(cut, ORACLE, False)
    assert s["parsed"] is False and s["matched"] == 0
    assert s["matched_lenient"] >= 1 and s["end"] == "ends early"
    assert HS.score("no trace here", ORACLE, False)["end"] == "no trace"
