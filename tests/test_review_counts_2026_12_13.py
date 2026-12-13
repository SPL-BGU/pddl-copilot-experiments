"""Unit tests for the review counts of 2026-12-13 (no results/ data read)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.reanalysis import hosted_called_not_right as CN  # noqa: E402
from tools.reanalysis import hosted_verdicts_vs_val as VV  # noqa: E402
from tools.reanalysis import ipc26_planner_inputs as PI  # noqa: E402

DOMAIN = "(define (domain d) ; a comment\n  (:predicates (P ?x)))"
ITEM = {"domain": CN.norm_pddl(DOMAIN), "problem": CN.norm_pddl("(define (problem q))"),
        "plan": ["move a b", "move b c"], "plan_case": None}


def call(result, **args):
    return {"name": "validate_plan", "arguments": args, "result": result}


OK = {"valid": False, "status": "INVALID"}
ARGS = {"domain": "(define (domain d)(:predicates (P ?x)))", "problem": "(define (problem q))",
        "plan": "(move a b)\n(move b c)"}


def test_comments_and_spacing_are_ignored_and_case_is_kept():
    assert CN.norm_pddl(DOMAIN) == CN.norm_pddl("(define(domain d)(:predicates(P ?x)))")
    assert CN.norm_pddl(DOMAIN) != CN.norm_pddl(DOMAIN.lower())
    assert CN.actions("(move a  b) ; cost 1\n(move b c)") == ["move a b", "move b c"]


def test_the_reason_of_a_call_that_returned_no_right_result():
    assert CN.reason("validate_plan", call(OK, **ARGS), ITEM) == ("as given", False)
    short = dict(ARGS, plan="(move a b)")
    assert CN.reason("validate_plan", call(OK, **short), ITEM) == ("plan differs", False)
    other = dict(ARGS, domain="(define (domain d)(:predicates (Q ?x)))")
    assert CN.reason("validate_plan", call(OK, **other), ITEM) == ("PDDL differs", False)
    lower = dict(ARGS, domain=ARGS["domain"].lower())
    assert CN.reason("validate_plan", call(OK, **lower), ITEM) == ("PDDL differs", True)
    missing = {"error": True, "message": "validate_plan: missing required argument 'plan'."}
    assert CN.reason("validate_plan", call(missing, domain="x"), ITEM) == ("no argument", False)
    crash = {"error": True, "message": "PDDL parse error"}
    assert CN.reason("validate_plan", call(crash, **ARGS), ITEM) == ("other error", False)


def test_the_last_planner_call_with_a_plan_is_the_one_described():
    res = {"tool_calls": [
        {"name": "numeric_planner", "arguments": {"domain": "a"}, "result": {"plan": ["(x)"]}},
        {"name": "validate_plan", "arguments": {}, "result": {"valid": True}},
        {"name": "numeric_planner", "arguments": {"domain": "b"},
         "result": '{"plan": ["(y)"], "solve_time": 3.5}'},
        {"name": "numeric_planner", "arguments": {"domain": "c"}, "result": {"plan": []}}]}
    c, out = PI.last_plan_call(res)
    assert c["arguments"]["domain"] == "b" and out["solve_time"] == 3.5
    assert PI.last_plan_call({"tool_calls": []}) is None


def test_val_verdicts_are_read_against_the_answer_key(tmp_path):
    f = tmp_path / "val_items.csv"
    f.write_text("kind,domain,problem,item,harness_verdict,val_verdict\n"
                 "fixture_domain,d,,domain.pddl,valid,valid\n"
                 "fixture_domain,d,,domain_neg.pddl,invalid,valid\n"
                 "fixture_problem,d,n01,n01.pddl,invalid,invalid\n"
                 "fixture_problem,d,n05,n05.pddl,invalid,cannot_handle\n"
                 "fixture_plan,d,p01,p01_v1.plan,valid,valid\n")
    v = VV.val_verdicts(f)
    assert v == {("validate_domain", "d", "domain"): (True, "agree"),
                 ("validate_domain", "d", "domain_neg"): (False, "accepts"),
                 ("validate_problem", "d", "n01"): (False, "agree"),
                 ("validate_problem", "d", "n05"): (False, "unread")}
    assert VV.item_of("validate_domain", "d", "p03") == ("validate_domain", "d", "domain")
    assert VV.item_of("validate_domain", "d", "domain_neg") == ("validate_domain", "d",
                                                                "domain_neg")
