"""The portfolio-gap recount (tools/reanalysis/ipc26_portfolio_gap)."""
from tools.reanalysis.ipc26_portfolio_gap import first_empty_call, given, interval, place


def trial(calls=(), valid=False, turns=(), results=()):
    return ({"result": {"tool_calls": list(calls)}, "tool_plan_valid": valid},
            {"turns": list(turns), "tool_results": list(results)})


def test_place_of_a_lost_plan():
    call = {"name": "numeric_planner", "arguments": {}}
    assert place(trial()) == "no call"
    assert place(trial([call])) == "no valid plan"
    assert place(trial([call], valid=True)) == "not delivered"


def test_given_ignores_comments_and_spacing():
    call = {"name": "numeric_planner", "result": '{"plan": ["(a)"]}',
            "arguments": {"domain": "( define  (domain d)) ; note", "problem": "(define (problem p))"}}
    own = ("( define ( domain d ) )", "( define ( problem p ) )")
    assert given(trial([call]), own) == "own files"
    assert given(trial([call], valid=True), ("x", "y")) == "changed, plan valid"


def test_an_empty_call_at_the_window_is_cut():
    call = {"name": "numeric_planner", "arguments": {}}
    turn = {"turn": 1, "max_tokens_sent": 5365,
            "usage": {"total_tokens": 16384, "completion_tokens": 5365}}
    assert first_empty_call(trial([call], turns=[turn], results=[{"turn": 1}])) == "cut"


def test_interval_of_equal_sets_is_a_point():
    assert interval({f"{s}/{i}": -1 for s in "abc" for i in range(4)}) == (-12.0, -12.0)
