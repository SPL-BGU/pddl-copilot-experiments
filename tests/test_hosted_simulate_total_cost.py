"""Unit tests for tools/reanalysis/hosted_simulate_total_cost.py: the fluents a problem
sets, and the two grades of one answer. No results/ data is read."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.reanalysis import hosted_simulate_total_cost as TC  # noqa: E402

PROBLEM = """(define (problem p) (:domain d)
  (:objects a b)
  (:init (p a) (= (total-cost) 0) (= (fuel a) 3.5))
  (:goal (and (p b) (= (fuel a) 1)))
  (:metric minimize (total-cost)))"""


def step(i, pred, numeric=None):
    return {"step": i, "action": "" if i == 0 else f"(a{i})",
            "state": {"boolean": [f"({pred})"], "numeric": numeric or {}}}


KEY = [step(0, "p a"), step(1, "p b")]
ORACLE = TC._normalize_trajectory(KEY)
LACKS = {"total-cost"}


def trial(steps, over_cap=False):
    return {"response": json.dumps({"trajectory": steps}), "over_cap": over_cap}


def test_declared_fluents_are_read_from_init_only_in_the_graders_notation():
    assert TC.declared_fluents(PROBLEM) == {"total-cost", "fuel a"}


def test_an_answer_that_writes_the_fluent_is_right_only_when_it_is_ignored():
    steps = [step(0, "p a", {"(total-cost)": 0}), step(1, "p b", {"(total-cost)": 0})]
    assert TC.grade(trial(steps), ORACLE, LACKS) == {"registered": False, "writes": True,
                                                     "ignored": True}
    # the same answer on a problem where the key lacks nothing stays wrong
    assert TC.grade(trial(steps), ORACLE, set())["ignored"] is False


def test_nothing_else_is_relaxed():
    wrong = [step(0, "p a", {"(total-cost)": 0}), step(1, "p x", {"(total-cost)": 0})]
    assert TC.grade(trial(wrong), ORACLE, LACKS)["ignored"] is False
    other = [step(0, "p a", {"(fuel a)": 1}), step(1, "p b", {"(fuel a)": 1})]
    assert TC.grade(trial(other), ORACLE, LACKS)["ignored"] is False
    right = [step(0, "p a", {"(total-cost)": 0}), step(1, "p b", {"(total-cost)": 0})]
    assert TC.grade(trial(right, over_cap=True), ORACLE, LACKS)["ignored"] is False


def test_an_exact_answer_is_right_under_both_grades_and_the_cap_rule_holds():
    assert TC.grade(trial(KEY), ORACLE, LACKS) == {"registered": True, "writes": False,
                                                   "ignored": True}
    assert TC.grade(trial(KEY, over_cap=True), ORACLE, LACKS)["registered"] is False
