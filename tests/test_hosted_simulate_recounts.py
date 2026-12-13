"""Unit tests for tools/reanalysis/hosted_simulate_recounts.py.

No results/ data is read: the answer key and the answers are small hand-made traces.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.reanalysis import hosted_simulate_recounts as HR  # noqa: E402


def step(i, preds, numeric=None):
    return {"step": i, "action": "" if i == 0 else f"(a{i})",
            "state": {"boolean": [f"({p})" for p in preds], "numeric": numeric or {}}}


def answer(steps):
    return json.dumps({"trajectory": steps})


def numeric(i, **more):
    return {"(max_x)": 5, "(x b1)": i, **more}


KEY_STEPS = [step(i, [f"p {c}"], numeric(i)) for i, c in enumerate("abcd")]
ORACLE = HR._normalize_trajectory(KEY_STEPS)
CONSTANTS = HR.constants_of(ORACLE)


def test_the_waiver_changes_the_grade_of_an_exact_answer_over_the_cap_only():
    exact = answer(KEY_STEPS)
    assert HR.grades_of(exact, False, ORACLE, set()) == {
        "registered": True, "waived": True, "both": True}
    assert HR.grades_of(exact, True, ORACLE, set()) == {
        "registered": False, "waived": True, "both": True}
    wrong = answer([KEY_STEPS[0], step(1, ["p x"], numeric(1))] + KEY_STEPS[2:])
    assert HR.grades_of(wrong, True, ORACLE, set()) == {
        "registered": False, "waived": False, "both": False}


def test_a_fluent_the_key_lacks_counts_only_under_the_grade_that_ignores_it():
    extra = answer([step(i, [f"p {c}"], numeric(i, **{"(total-cost)": 0}))
                    for i, c in enumerate("abcd")])
    g = HR.grades_of(extra, True, ORACLE, {"total-cost"})
    assert g == {"registered": False, "waived": False, "both": True}


def test_a_constant_is_a_fluent_with_one_value_in_every_state_of_the_key():
    assert CONSTANTS == {"max_x"}


def first(numeric_part):
    return HR._normalize_trajectory([step(0, ["p a"], numeric_part)])[0]


def test_the_kinds_of_numeric_difference_in_the_first_state():
    def kind(numeric_part, lacks=frozenset()):
        return HR.numeric_difference(first(numeric_part), ORACLE[0], CONSTANTS, set(lacks))
    d = kind({"(x b1)": 0})
    assert (d["kind"], d["left_all_constants"], d["writes_no_value"]) == ("leaves out", True,
                                                                           False)
    d = kind({})
    assert (d["kind"], d["left_all_constants"], d["writes_no_value"]) == ("leaves out", False,
                                                                           True)
    d = kind({"(max_x)": 5, "(x b1)": 0, "(total-cost)": 0}, {"total-cost"})
    assert (d["kind"], d["added_all_key_lacks"]) == ("adds", True)
    assert kind({"(max_x)": 5, "(x b1)": 7})["kind"] == "a value differs"
    assert kind({"(x b1)": 0, "(total-cost)": 0})["kind"] == "leaves out and adds"
    assert kind({"(max_x)": 5, "(x b1)": 0})["kind"] is None


def test_an_answer_that_never_writes_a_constant_is_right_but_for_it():
    no_const = answer([step(i, [f"p {c}"], {"(x b1)": i}) for i, c in enumerate("abcd")])
    assert HR.right_but_for_constants(no_const, ORACLE, CONSTANTS) is True
    assert HR.grades_of(no_const, False, ORACLE, set())["waived"] is False
    # a changing fluent left out is not excused, and neither is a wrong value
    no_x = answer([step(i, [f"p {c}"], {"(max_x)": 5}) for i, c in enumerate("abcd")])
    assert HR.right_but_for_constants(no_x, ORACLE, CONSTANTS) is False
    bad = answer([step(i, [f"p {c}"], {"(x b1)": i + 1}) for i, c in enumerate("abcd")])
    assert HR.right_but_for_constants(bad, ORACLE, CONSTANTS) is False
    assert HR.right_but_for_constants(answer(KEY_STEPS), ORACLE, CONSTANTS) is False


def test_which_versions_of_the_simulate_prompt_name_the_numeric_part():
    assert [HR.names_numeric_part(v) for v in (11, 12, 13)] == [True, False, True]
