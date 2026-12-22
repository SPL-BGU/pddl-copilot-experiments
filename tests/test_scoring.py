"""Unit tests for pure scoring helpers in run_experiment.py.

Run standalone: `python3 tests/test_scoring.py`
Or via the shell wrapper: `bash tests/verify.sh`
"""

import sys
from pathlib import Path

# Make run_experiment importable when run from the tests directory
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import run_experiment as rx
from tests._helpers import TestResults


def test_wilson_ci(r: TestResults):
    lo, hi = rx.wilson_ci(0, 0)
    r.check_eq("wilson (0,0)", (lo, hi), (0.0, 0.0))

    lo, hi = rx.wilson_ci(0, 10)
    r.check("wilson (0,10) lower==0", lo == 0.0, f"lo={lo}")
    r.check("wilson (0,10) upper>0", hi > 0.0 and hi < 1.0, f"hi={hi}")

    lo, hi = rx.wilson_ci(10, 10)
    r.check("wilson (10,10) upper==1", hi == 1.0, f"hi={hi}")
    r.check("wilson (10,10) lower<1", lo < 1.0 and lo > 0.0, f"lo={lo}")

    lo, hi = rx.wilson_ci(5, 10)
    r.check("wilson (5,10) brackets 0.5", lo < 0.5 < hi, f"lo={lo} hi={hi}")


def test_parse_validation_verdict(r: TestResults):
    r.check_eq("verdict valid=true", rx._parse_validation_verdict('{"valid": true, "status": "VALID"}'), True)
    r.check_eq("verdict valid=false", rx._parse_validation_verdict('{"valid": false}'), False)
    r.check_eq("verdict error shape", rx._parse_validation_verdict('{"error": true, "message": "x"}'), None)
    r.check_eq("verdict not json", rx._parse_validation_verdict("not json"), None)
    r.check_eq("verdict empty dict", rx._parse_validation_verdict("{}"), None)
    r.check_eq("verdict None input", rx._parse_validation_verdict(""), None)


def test_tool_error_seen(r: TestResults):
    # Transport error string
    calls = [{"name": "classic_planner", "arguments": {}, "result": "Tool error: boom"}]
    r.check_eq("transport error", rx._tool_error_seen(calls, "classic_planner"), True)

    # Plugin error shape
    calls = [{"name": "classic_planner", "arguments": {}, "result": '{"error": true, "message": "bad"}'}]
    r.check_eq("plugin error", rx._tool_error_seen(calls, "classic_planner"), True)

    # Healthy response
    calls = [{"name": "classic_planner", "arguments": {}, "result": '{"plan": ["(a)"]}'}]
    r.check_eq("healthy call", rx._tool_error_seen(calls, "classic_planner"), False)

    # Call for a different tool is ignored
    calls = [{"name": "other", "arguments": {}, "result": "Tool error: boom"}]
    r.check_eq("other tool ignored", rx._tool_error_seen(calls, "classic_planner"), False)

    # Non-JSON, non-error string → continue to next; no errors overall
    calls = [{"name": "classic_planner", "arguments": {}, "result": "free-form text"}]
    r.check_eq("non-json ignored", rx._tool_error_seen(calls, "classic_planner"), False)


def test_used_tool(r: TestResults):
    r.check_eq("empty list", rx._used_tool([], "x"), False)
    r.check_eq("present", rx._used_tool([{"name": "x"}], "x"), True)
    r.check_eq("absent", rx._used_tool([{"name": "y"}], "x"), False)


def test_get_tool_results(r: TestResults):
    calls = [
        {"name": "a", "arguments": {}, "result": "r1"},
        {"name": "b", "arguments": {}, "result": "r2"},
        {"name": "a", "arguments": {}, "result": "r3"},
    ]
    r.check_eq("filter by name", rx._get_tool_results(calls, "a"), ["r1", "r3"])
    r.check_eq("no matches", rx._get_tool_results(calls, "z"), [])
    # Missing 'result' field → skipped
    calls2 = [{"name": "a", "arguments": {}}]
    r.check_eq("missing result", rx._get_tool_results(calls2, "a"), [])


def test_extract_plan_from_tool_result(r: TestResults):
    r.check_eq("plan list", rx._extract_plan_from_tool_result('{"plan": ["(pick-up a)", "(stack a b)"]}'),
               ["(pick-up a)", "(stack a b)"])
    r.check_eq("plan empty", rx._extract_plan_from_tool_result('{"plan": []}'), [])
    r.check_eq("error shape", rx._extract_plan_from_tool_result('{"error": true}'), [])
    r.check_eq("not json", rx._extract_plan_from_tool_result("junk"), [])
    r.check_eq("no plan key", rx._extract_plan_from_tool_result('{"other": 1}'), [])


def test_extract_plan_lines(r: TestResults):
    # Bare actions
    r.check_eq("bare actions",
               rx.extract_plan_lines("(pick-up a)\n(stack a b)"),
               ["(pick-up a)", "(stack a b)"])

    # Numbered
    r.check_eq("numbered dot",
               rx.extract_plan_lines("1. (pick-up a)\n2. (stack a b)"),
               ["(pick-up a)", "(stack a b)"])

    r.check_eq("numbered colon",
               rx.extract_plan_lines("1: (pick-up a)"),
               ["(pick-up a)"])

    # Bulleted — B2 new behaviour
    r.check_eq("dash bullet (B2)",
               rx.extract_plan_lines("- (pick-up a)\n- (stack a b)"),
               ["(pick-up a)", "(stack a b)"])

    r.check_eq("asterisk bullet (B2)",
               rx.extract_plan_lines("* (pick-up a)\n* (stack a b)"),
               ["(pick-up a)", "(stack a b)"])

    # Code fences ignored
    r.check_eq("fence ignored",
               rx.extract_plan_lines("```\n(pick-up a)\n```"),
               ["(pick-up a)"])

    # Case normalization
    r.check_eq("uppercase → lower",
               rx.extract_plan_lines("(PICK-UP A)"),
               ["(pick-up a)"])

    # Non-action lines skipped
    r.check_eq("prose skipped",
               rx.extract_plan_lines("Here is the plan:\n(pick-up a)\nThat's it."),
               ["(pick-up a)"])

    # Empty
    r.check_eq("empty string", rx.extract_plan_lines(""), [])
    r.check_eq("None", rx.extract_plan_lines(None), [])

    # <think>...</think> blocks must be stripped before parsing (PR-2):
    # a thinking-mode model that inlines its reasoning in `content` could
    # otherwise leak action-shaped lines from inside the reasoning block.
    r.check_eq("think block stripped",
               rx.extract_plan_lines(
                   "<think>I should call (pick-up x) first</think>\n(pick-up a)"),
               ["(pick-up a)"])
    r.check_eq("think block stripped (case-insensitive)",
               rx.extract_plan_lines(
                   "<THINK>(stack a b)</THINK>\n(pick-up a)"),
               ["(pick-up a)"])
    r.check_eq("think block stripped (multiline)",
               rx.extract_plan_lines(
                   "<think>\nLine 1\n(stack a b)\nLine 3\n</think>\n(pick-up a)"),
               ["(pick-up a)"])


def test_extract_verdict(r: TestResults):
    r.check_eq("VALID", rx.extract_verdict("VERDICT: VALID"), True)
    r.check_eq("INVALID", rx.extract_verdict("VERDICT: INVALID"), False)
    r.check_eq("no verdict", rx.extract_verdict("hello world"), None)
    r.check_eq("empty", rx.extract_verdict(""), None)
    r.check_eq("None", rx.extract_verdict(None), None)
    r.check_eq("case insensitive", rx.extract_verdict("verdict: valid"), True)
    r.check_eq("last wins",
               rx.extract_verdict("VERDICT: INVALID\n...actually VERDICT: VALID"),
               True)
    # Surrounded by other text
    r.check_eq("embedded",
               rx.extract_verdict("The plan is fine.\nVERDICT: VALID\nEnd."),
               True)

    # <think>...</think> blocks must be stripped before parsing (PR-2):
    # if a thinking-mode model emits VERDICT: VALID inside its reasoning
    # block but VERDICT: INVALID outside, the graded answer is INVALID.
    r.check_eq("think block ignored, outer wins",
               rx.extract_verdict(
                   "<think>VERDICT: VALID looks right</think>\nVERDICT: INVALID"),
               False)
    r.check_eq("think block stripped, outer parses",
               rx.extract_verdict(
                   "<think>thinking...</think>\nVERDICT: VALID"),
               True)
    r.check_eq("think-only response → no verdict",
               rx.extract_verdict("<think>VERDICT: VALID</think>"),
               None)


def test_classify_step_failure_think_overflow(r: TestResults):
    # _classify_step_failure must NOT relabel a pre-set FR_THINK_OVERFLOW
    # back to FR_TRUNCATED_NO_ANSWER via the truncation override, even
    # though done_reason=="length".
    fr, trunc = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_THINK_OVERFLOW,
    )
    r.check_eq("FR_THINK_OVERFLOW survives length-override", fr, rx.FR_THINK_OVERFLOW)
    r.check_eq("FR_THINK_OVERFLOW marks truncated=True", trunc, True)

    # Regression: FR_TRUNCATED_NO_ANSWER still applies to the legacy
    # empty-output reasons under the same length cap.
    fr2, trunc2 = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_PLAN_INVALID,
    )
    r.check_eq("FR_PLAN_INVALID still overrides to FR_TRUNCATED_NO_ANSWER",
               fr2, rx.FR_TRUNCATED_NO_ANSWER)
    r.check_eq("override marks truncated=True", trunc2, True)

    # FR_LOOP_EXHAUSTED takes precedence over a length cap (it's the more
    # specific tag for tool-loop cap-hit). PR-2 design decision #4.
    fr3, trunc3 = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=True,
        failure_reason=rx.FR_OK,  # would-be classifier output before override
    )
    r.check_eq("LOOP_EXHAUSTED beats truncation override", fr3, rx.FR_LOOP_EXHAUSTED)

    # New (post-fold-in): the classifier itself sets FR_THINK_OVERFLOW
    # when given non-empty thinking and empty response under a length cap.
    # Previously this override lived inline in evaluate_one with the
    # ordering pinned only by a comment.
    fr4, trunc4 = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_NO_VERDICT_PARSED,
        thinking_text="rambling reasoning here", response_text="",
    )
    r.check_eq("classifier sets FR_THINK_OVERFLOW from texts",
               fr4, rx.FR_THINK_OVERFLOW)
    r.check_eq("FR_THINK_OVERFLOW (from texts) marks truncated=True",
               trunc4, True)

    # Guard: non-empty response_text means the model emitted *something*,
    # so the cap isn't a thinking-spiral. Falls through to the truncation
    # override (FR_NO_VERDICT_PARSED → FR_TRUNCATED_NO_ANSWER).
    fr5, _ = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_NO_VERDICT_PARSED,
        thinking_text="thinking", response_text="VERDICT: VALID",
    )
    r.check_eq("non-empty response_text blocks think-overflow override",
               fr5, rx.FR_TRUNCATED_NO_ANSWER)

    # Guard: empty thinking_text → no spiral, no override. Falls through
    # to the truncation override.
    fr6, _ = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_NO_VERDICT_PARSED,
        thinking_text="", response_text="",
    )
    r.check_eq("empty thinking_text blocks think-overflow override",
               fr6, rx.FR_TRUNCATED_NO_ANSWER)

    # Precedence: FR_LOOP_EXHAUSTED beats FR_THINK_OVERFLOW even when the
    # think-overflow conditions are satisfied. The tool-loop cap-hit is
    # the more specific failure mode.
    fr7, _ = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=True,
        failure_reason=rx.FR_OK,
        thinking_text="thinking", response_text="",
    )
    r.check_eq("LOOP_EXHAUSTED beats THINK_OVERFLOW", fr7, rx.FR_LOOP_EXHAUSTED)

    # Guard: a populated `error` string (exception path or extracted
    # tool-error message) blocks the think-overflow override. The original
    # failure_reason is preserved.
    fr8, _ = rx._classify_step_failure(
        success=False, done_reason="length", loop_exhausted=False,
        failure_reason=rx.FR_EXCEPTION,
        thinking_text="thinking", response_text="",
        error="ConnectionError: refused",
    )
    r.check_eq("non-empty error blocks think-overflow override",
               fr8, rx.FR_EXCEPTION)


def test_expand_conditions(r: TestResults):
    # 'both' must preserve (True, False) order so pre-ISS-004 reproductions
    # that iterate conditions in the legacy order stay byte-comparable.
    r.check_eq("both → (True, False)", rx._expand_conditions("both"), (True, False))
    r.check_eq("tools → (True,)", rx._expand_conditions("tools"), (True,))
    r.check_eq("no-tools → (False,)", rx._expand_conditions("no-tools"), (False,))


def test_shard_filter(r: TestResults):
    # N=1 is the no-shard fast path: every key passes regardless of i.
    r.check("N=1 always passes", rx._shard_filter(0, 1, ("Qwen3.5:0.8B", "solve", "blocksworld", "p01", "0")))
    r.check("N=1 always passes (even i unused)", rx._shard_filter(7, 1, ("any",)))

    # Determinism: same key → same bucket, repeatedly.
    key = ("gemma4:26b-a4b", "validate_plan", "logistics", "p03", "1")
    bucket = next(i for i in range(4) if rx._shard_filter(i, 4, key))
    for _ in range(5):
        b2 = next(i for i in range(4) if rx._shard_filter(i, 4, key))
        r.check_eq(f"determinism N=4 key={key[1]}", b2, bucket)

    # Stable across hosts: the SHA-256 bucket for a fixed key is the same
    # number on every machine. Pin one as a regression guard.
    pinned = ("Qwen3.5:0.8B", "solve", "blocksworld", "p01", "0")
    pinned_bucket = next(i for i in range(4) if rx._shard_filter(i, 4, pinned))
    import hashlib
    expected = int.from_bytes(hashlib.sha256("|".join(pinned).encode()).digest()[:8], "big") % 4
    r.check_eq("sha256 pinned bucket", pinned_bucket, expected)

    # Disjointness + completeness over a non-trivial key set: every key
    # lands in exactly one shard, and the union covers the whole set.
    keys = [
        (m, t, d, p, v)
        for m in ("Qwen3.5:0.8B", "gpt-oss:20b", "Qwen3.5:27b")
        for t in ("solve", "validate_domain", "validate_plan", "simulate")
        for d in ("blocksworld", "logistics", "depot")
        for p in ("p01", "p02")
        for v in ("0", "1")
    ]
    N = 4
    seen: set = set()
    for k in keys:
        matches = [i for i in range(N) if rx._shard_filter(i, N, k)]
        r.check_eq(f"exactly-one-shard {k[0][:8]}|{k[1][:6]}", len(matches), 1)
        seen.add(matches[0])
    r.check("every shard saw at least one key", seen == set(range(N)), f"shards seen={sorted(seen)}")
    # Rough balance check: each shard gets >12% of the 144 keys (chance of
    # any shard < 12% under uniform sha256 is < 1e-6).
    counts = [sum(1 for k in keys if rx._shard_filter(i, N, k)) for i in range(N)]
    r.check(f"rough balance counts={counts}", all(c >= len(keys) * 0.12 for c in counts))


def test_normalize_trajectory(r: TestResults):
    """PR-4: oracle (boolean_fluents dict) and model (state.boolean list)
    shapes must collapse to the same canonical form, so the with-tools
    and no-PDDL-tools simulate branches share one equality rule.
    """
    f = rx._normalize_trajectory

    # Non-list input → None (tagged as parse-fail by callers).
    r.check_eq("traj None", f(None), None)
    r.check_eq("traj str", f("not a list"), None)

    # Oracle shape: dict[predicate, bool], with action=None on step 0.
    oracle = [
        {
            "step": 0,
            "action": None,
            "boolean_fluents": {"clear(a)": True, "on(a, b)": False, "handempty": True},
            "numeric_fluents": {},
        },
        {
            "step": 1,
            "action": "(pick-up a)",
            "boolean_fluents": {"clear(a)": False, "holding(a)": True},
            "numeric_fluents": {"cost": 1.0},
        },
    ]
    # Model shape: equivalent {true predicates as list} per step.
    model = [
        {
            "step": 0,
            "action": "",  # initial state
            "state": {"boolean": ["handempty", "clear(a)"], "numeric": {}},
        },
        {
            "step": 1,
            "action": "(pick-up a)",
            "state": {"boolean": ["holding(a)"], "numeric": {"cost": 1.0}},
        },
    ]
    oracle_canon = f(oracle)
    model_canon = f(model)
    r.check_eq("oracle and model canonicalise to same shape",
               oracle_canon, model_canon)

    # Boolean ordering does not matter (sorted internally).
    model_unsorted = [
        {
            "step": 0,
            "action": None,
            "state": {"boolean": ["clear(a)", "handempty"], "numeric": {}},
        },
        {
            "step": 1,
            "action": "(pick-up a)",
            "state": {"boolean": ["holding(a)"], "numeric": {"cost": 1.0}},
        },
    ]
    r.check_eq("boolean order independent",
               f(model_unsorted), oracle_canon)

    # Whitespace + case normalisation on action names.
    spaced = [
        {"step": 0, "action": None, "state": {"boolean": [], "numeric": {}}},
        {"step": 1, "action": "  (PICK-UP   a)  ", "state": {"boolean": [], "numeric": {}}},
    ]
    canon_spaced = f(spaced)
    r.check_eq("action whitespace + case canonical",
               canon_spaced[1]["action"], "pick-up a")

    # Mismatch: boolean differs → not equal.
    diff_boolean = [
        {"step": 0, "action": None,
         "state": {"boolean": ["handempty"], "numeric": {}}},
        {"step": 1, "action": "(pick-up a)",
         "state": {"boolean": ["holding(b)"], "numeric": {"cost": 1.0}}},
    ]
    r.check("boolean mismatch detected", f(diff_boolean) != oracle_canon)

    # Malformed model output: `state` present but non-dict. Must return
    # None instead of silently canonicalising to an empty state — the
    # latter would false-positive against an empty oracle init (post-
    # review fix on PR-4).
    bad_state_str = [
        {"step": 0, "action": None, "state": "oops"},
    ]
    r.check_eq("non-dict state returns None", f(bad_state_str), None)
    bad_state_list = [
        {"step": 0, "action": None, "state": ["clear(a)"]},
    ]
    r.check_eq("list state returns None", f(bad_state_list), None)

    # Predicate-syntax bridge (frontier simulate fix): the no-tools model emits
    # PDDL s-expressions while the oracle emits functional syntax — same atoms,
    # different notation. They MUST canonicalise equal (boolean preds, numeric
    # keys, and the action string all bridged).
    sexpr_model = [
        {"step": 0, "action": None,
         "state": {"boolean": ["(ontable shaker1)", "(handempty)",
                               "(dispenses dispenser1 ingredient1)"],
                   "numeric": {"(level shaker1)": 2}}},
        {"step": 1, "action": "(grasp left shot1)",
         "state": {"boolean": ["(holding left shot1)"], "numeric": {}}},
    ]
    func_oracle = [
        {"step": 0, "action": None,
         "boolean_fluents": {"ontable(shaker1)": True, "handempty": True,
                             "dispenses(dispenser1, ingredient1)": True},
         "numeric_fluents": {"level(shaker1)": 2.0}},
        {"step": 1, "action": "grasp(left, shot1)",
         "boolean_fluents": {"holding(left, shot1)": True}, "numeric_fluents": {}},
    ]
    r.check_eq("s-expr model == functional oracle (predicate-syntax bridge)",
               f(sexpr_model), f(func_oracle))

    # The bridge reconciles notation only — it must NOT widen equality. Swapping
    # one predicate's argument order is genuinely different content.
    swapped_args = [
        {"step": 0, "action": None,
         "state": {"boolean": ["(ontable shaker1)", "(handempty)",
                               "(dispenses dispenser1 ingredient1)"],
                   "numeric": {"(level shaker1)": 2}}},
        {"step": 1, "action": "(grasp left shot1)",
         "state": {"boolean": ["(holding shot1 left)"], "numeric": {}}},
    ]
    r.check("arg order is load-bearing (no false merge)",
            f(swapped_args) != f(func_oracle))

    # Idempotency: re-canonicalising an already-canon trajectory is stable.
    canon_once = f(sexpr_model)
    remodel = [
        {"step": s["step"], "action": s["action"],
         "state": {"boolean": s["boolean"], "numeric": s["numeric"]}}
        for s in canon_once
    ]
    r.check_eq("normalize is idempotent", f(remodel), canon_once)


def test_leaked_gemma_channel_prefix(r: TestResults):
    """The empty thought-channel marker Gemma leaks (no reasoning parser,
    thinking off) must not cost the graders the first line of the answer.

    Responses are verbatim from the canonical cell
    results/sweep5v2-live/slurm_vllm_gemma4_26b-a4b_off_tools_all_minimal.
    """
    from pddl_eval import scoring as sc

    pfx = "<|channel>thought\n<channel|>"
    r.check_eq("prefix constant is the corpus literal",
               sc._EMPTY_THOUGHT_CHANNEL_PREFIX, pfx)

    # --- solve: blocksworld/p01 v12 and blocksworld/p02 v12 (verbatim) ---
    bw_p01 = ("<|channel>thought\n<channel|>(unstack b2 b1)\n(put_down b2)\n"
              "(pick_up b3)\n(stack b3 b1)")
    r.check_eq(
        "solve: first action on the marker line is kept",
        rx.extract_plan_lines(bw_p01),
        ["(unstack b2 b1)", "(put_down b2)", "(pick_up b3)", "(stack b3 b1)"],
    )
    bw_p02 = "<|channel>thought\n<channel|>(pick_up b3)\n(stack b3 b2)"
    r.check_eq("solve: two-action plan complete",
               rx.extract_plan_lines(bw_p02),
               ["(pick_up b3)", "(stack b3 b2)"])
    # Same plan as the un-prefixed text: the strip is exactly a prefix removal.
    r.check_eq("solve: prefixed == unprefixed extraction",
               rx.extract_plan_lines(bw_p01),
               rx.extract_plan_lines(bw_p01[len(pfx):]))

    # --- solve, prose opener (barman/p01 v12, start of the stored answer) ---
    barman = ("<|channel>thought\n<channel|>To achieve the goal of having "
              "`shot1` contain `cocktail1` and `shot2` contain `cocktail2`, "
              "the following plan is executed:\n\n(grasp left shot1)\n"
              "(fill_shot shot1 ingredient1 left right dispenser1)")
    r.check_eq("solve: prose after the marker is unaffected",
               rx.extract_plan_lines(barman),
               ["(grasp left shot1)",
                "(fill_shot shot1 ingredient1 left right dispenser1)"])

    # --- validate_*: verdict directly after the marker ---
    r.check_eq("verdict on the marker line",
               rx.extract_verdict(pfx + "VERDICT: INVALID"), False)
    r.check_eq("verdict after prose",
               rx.extract_verdict(pfx + "The plan was validated.\n\nVERDICT: VALID"),
               True)

    # --- structured (JSON) paths used by no-tools grading and the overlay ---
    from pddl_eval.schemas import SolveResponse, ValidateResponse
    parsed = sc._safe_pydantic_validate(
        ValidateResponse, pfx + '{"verdict": "VALID", "reason": "ok"}')
    r.check("JSON verdict parses behind the marker",
            parsed is not None and parsed.verdict == "VALID", str(parsed))
    parsed = sc._safe_pydantic_validate(
        SolveResponse, pfx + '```json\n{"plan": ["(pick_up b3)"]}\n```')
    r.check("fenced JSON plan parses behind the marker",
            parsed is not None and parsed.plan == ["(pick_up b3)"], str(parsed))
    traj = ('{"trajectory": [{"step": 0, "action": "", '
            '"state": {"boolean": ["(clear a)"], "numeric": {}}}]}')
    steps_raw, compliant_raw = sc._coerce_simulate_trajectory(traj)
    steps_pfx, compliant_pfx = sc._coerce_simulate_trajectory(pfx + traj)
    r.check("simulate JSON coerces behind the marker",
            steps_pfx is not None and steps_pfx == steps_raw, str(steps_pfx))
    r.check_eq("simulate format-compliance unchanged by the marker",
               compliant_pfx, compliant_raw)

    # --- conservative: only the exact empty prefix, only at the start ---
    f = sc.strip_leaked_channel_prefix
    plain = "(pick_up b3)\n(stack b3 b2)"
    r.check("no-op returns the same object for unprefixed text",
            f(plain) is plain)
    r.check_eq("no-op on empty string", f(""), "")
    r.check("no-op on None", f(None) is None)
    # Verbatim non-empty / malformed thought channels from the same cell:
    # these carry model text and must be left alone.
    for label, text in (
        ("thought with content",
         "<|channel>thought\n1.  The user wants to validate a PDDL domain "
         "for syntactic correctness."),
        ("doubled open marker",
         "<|channel><|channel>thought\n<channel|>The plan was executed "
         "step-by-step."),
        ("indented close marker",
         "<|channel>thought\n    <channel|>The provided plan contains action "
         "names that do not match"),
        ("marker not at the start",
         "Answer:\n<|channel>thought\n<channel|>(pick_up b3)"),
        ("leading whitespace before the marker",
         " <|channel>thought\n<channel|>(pick_up b3)"),
    ):
        r.check(f"not stripped: {label}", f(text) is text)
    r.check_eq("stripped once, not repeatedly",
               f(pfx + pfx + "(pick_up b3)"), pfx + "(pick_up b3)")


def main():
    r = TestResults("test_scoring")
    test_wilson_ci(r)
    test_parse_validation_verdict(r)
    test_tool_error_seen(r)
    test_used_tool(r)
    test_get_tool_results(r)
    test_extract_plan_from_tool_result(r)
    test_extract_plan_lines(r)
    test_extract_verdict(r)
    test_classify_step_failure_think_overflow(r)
    test_expand_conditions(r)
    test_shard_filter(r)
    test_normalize_trajectory(r)
    test_leaked_gemma_channel_prefix(r)
    r.report_and_exit()


if __name__ == "__main__":
    main()


# --- get_state_transition answers of pddl-validator >= 4.0.0 (field `states`) ---

_OLD_SIM = {"trajectory": [
    {"step": 0, "action": None,
     "boolean_fluents": {"on(a, b)": True, "clear(b)": False, "handempty": True},
     "numeric_fluents": {"fuel(t1)": 5.0, "total": 0.0}},
    {"step": 1, "action": "(unstack a b)",
     "boolean_fluents": {"on(a, b)": False, "clear(b)": True, "handempty": False},
     "numeric_fluents": {"fuel(t1)": 4.5, "total": 1.0}},
]}
_NEW_SIM = {"states": [
    {"step": 0, "action": None,
     "true_predicates": ["(handempty)", "(on a b)"],
     "numeric_values": ["(= (fuel t1) 5)", "(= (total) 0)"]},
    {"step": 1, "action": "(unstack a b)",
     "true_predicates": ["(clear b)"],
     "numeric_values": ["(= (fuel t1) 4.5)", "(= (total) 1)"]},
]}


def test_simulator_states_field_normalises_like_trajectory():
    from pddl_eval.scoring import _normalize_trajectory, _simulator_states
    old = _normalize_trajectory(_simulator_states(_OLD_SIM))
    new = _normalize_trajectory(_simulator_states(_NEW_SIM))
    assert old is not None and old == new
    assert _simulator_states({"valid": True}) is None


def test_simulator_states_bad_numeric_value_is_rejected():
    from pddl_eval.scoring import _normalize_trajectory
    bad = [{"step": 0, "action": None, "true_predicates": [], "numeric_values": ["fuel 5"]}]
    assert _normalize_trajectory(bad) is None


_CHANGES_SIM = {
    "initial_state": {"true_predicates": ["(handempty)", "(on a b)"],
                      "numeric_values": ["(= (fuel t1) 5)", "(= (total) 0)"]},
    "steps": [{"index": 1, "action": "(unstack a b)", "status": "OK", "changes": {
        "now_true": ["(clear b)"], "now_false": ["(handempty)", "(on a b)"],
        "numeric_values": ["(= (fuel t1) 4.5)", "(= (total) 1)"]}}],
    "final_state": {"true_predicates": ["(clear b)"],
                    "numeric_values": ["(= (fuel t1) 4.5)", "(= (total) 1)"]},
}


def test_simulator_changes_rebuild_the_same_states():
    from pddl_eval.scoring import _normalize_trajectory, _simulator_states
    assert _normalize_trajectory(_simulator_states(_CHANGES_SIM)) \
        == _normalize_trajectory(_simulator_states(_OLD_SIM))


def test_simulator_changes_that_miss_the_final_state_are_rejected():
    from pddl_eval.scoring import _simulator_states
    wrong = {**_CHANGES_SIM, "final_state": {"true_predicates": ["(clear a)"], "numeric_values": []}}
    assert _simulator_states(wrong) is None
    assert _simulator_states({"initial_state": None, "steps": [], "final_state": None}) is None
