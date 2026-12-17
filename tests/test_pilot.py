"""The pilot's messages and problem list (tools/pilot)."""
from tools.pilot.messages import BY_NAME, REQUEST, messages
from tools.pilot.problems import CLASSICAL, NUMERIC, SMALL, strip_comments

ARGS = ("(define (domain d))", "(define (problem p))", "/x/domain.pddl", "/x/problem.pddl")


def test_offering_the_tools_changes_no_byte():
    assert messages(BY_NAME["N"], *ARGS) == messages(BY_NAME["T"], *ARGS)


def test_the_request_is_the_only_difference():
    (sys_t, user_t), (sys_r, user_r) = (messages(BY_NAME[s], *ARGS) for s in ("T", "T+R"))
    assert user_t == user_r
    assert sys_r == sys_t + REQUEST


def test_comments_are_removed_and_nothing_else():
    assert strip_comments("; a solution: up left\n(a b) ; note\n\n (c)\n") == "(a b)\n (c)\n"


def test_no_set_of_the_benchmark_is_used():
    assert all(s.endswith("-opt") for s in NUMERIC)
    assert sum(map(len, (*CLASSICAL.values(), *NUMERIC.values()))) + len(SMALL) == 24
