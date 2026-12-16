"""The planner-alone run (tools/planner_alone): what counts as solved within a limit."""
from tools.planner_alone.ipc26 import OPTIMAL_SETS, final_plan_lines, within


def test_within_needs_a_plan_in_time():
    assert within({"status": "solved", "solve_time": 299.9}, 300)
    assert not within({"status": "solved", "solve_time": 300.1}, 300)
    assert not within({"status": "time"}, 300)
    assert not within({"status": "memory"}, 300)
    assert not within(None, 300)


def test_the_printed_plan_is_read_back_unchanged():
    plan = ["(move r0 a b)", "(apply-penalty-one)", "(turbo-work r0 assembly1)"]
    assert final_plan_lines("\n".join(plan)) == plan


def test_three_optimal_sets_stay_out():
    assert len(OPTIMAL_SETS) == 3
