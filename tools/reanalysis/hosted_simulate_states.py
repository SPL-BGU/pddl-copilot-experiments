#!/usr/bin/env python3
"""Post hoc: how far into the trace a simulate answer stays right, the hosted runs.

    python -m tools.reanalysis.hosted_simulate_states \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --root A=DIR [--root C=DIR ...] --out-dir DIR [--gt-cache FILE] [--numbers]

Descriptive and post hoc (asked by Omer, 2026-12-07). Nothing here is a registered
figure and nothing here is the simulate grade. The grade of simulate is the exact trace:
"right" below is the registered grade of the frozen analyses, per trial, as exported from
the frozen code (`--grades`), and the script reproduces the trial count and the right
count of every simulate cell of the frozen outputs (`--frozen-json`) and halts on any
difference. What is added is a description of the answers that are not an exact trace.

Per trial, against the answer key's trace (a state = the true predicates and the numeric
values; the step number and the action label are not compared):

  states   share of the answer key's states that the answer has right at the same
           position. Strict: read from the trace the registered grade reads (the frozen
           grader's candidates, or a trace written one JSON object per line). Lenient:
           also reads the complete leading steps of an answer that was cut off mid-trace.
  start    share of the trace that is right before the first wrong or missing state.
  how the answer ends (lenient read), one of:
    exact                   right under the registered grade
    all right, over cap     every state right and none missing, and the answer is over
                            the registered cap on the visible answer, which the
                            registered grade counts as wrong whatever the answer holds
                            (the flag `over_visible_cap` of the run's own records)
    all right, other        every state right and none missing, not right under the
                            registered grade, not over the cap (expected to be rare)
    ends early              every state the answer holds is right; it stops before the end
    initial state differs   the first state of the answer is not the answer key's; counted
                            apart when the predicates of that state are the key's and
                            only the numeric values differ (left out, added or changed)
    wrong state later       the first state is right and a later state is not
    no trace                no step can be read, strictly or leniently
  For "wrong state later" the position of the first wrong state is given in actions (a
  state at position p follows p actions); for "ends early" the number of actions covered.

The scoring functions are those of `rq1_metrics.py` and `rq1_control_metrics.py`
(imported, not edited). A problem is left out only if in every run the plan the tool
rows pass to the simulator is not the plan of the answer key (the rule of ISS-029,
applied to the trial set and not to one model's calls); the list is printed.

Intervals: 95% domain-cluster bootstrap (`rq1_metrics.boot`). Differences are tools minus
no tools on the same problem and wording. Each model is its own corpus: nothing is
pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path

from pddl_eval.scoring import _normalize_trajectory
from tools.e2e_regrade import oracle_canon_for, simulate_candidates
from tools.gt_cache_gate import PREREG_PINNED_HASH, canonical_hash
from tools.reanalysis import rq1_control_metrics as RC
from tools.reanalysis import rq1_metrics as R1
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_token_consumption import (ARM_WORDS, ARMS, NAMES, ORDER, arm_dir,
                                                       frozen_rates, halt, load_grades)

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-SIMULATE-STATES"
TASK = "simulate"
ENDS = ("exact", "all right, over cap", "all right, other", "ends early",
        "initial state differs", "wrong state later", "no trace")
SHARES = ("exact", "states", "states_lenient", "start", "start_lenient")


def first_state_numeric_only(response: str, oracle: list[dict]) -> bool:
    """True when some reading of the answer has a first state whose predicates are the
    answer key's (so that state differs in the numeric values alone)."""
    cands = [_normalize_trajectory(steps) for steps, _mode in simulate_candidates(response)]
    cands += [RC.PILOT.line_reader_steps(response),
              _normalize_trajectory(R1.salvage_steps(response))]
    want = R1.state_of(oracle[0])[0]
    return any(c and R1.state_of(c[0])[0] == want for c in cands)


def score(response: str, oracle: list[dict], over_cap: bool) -> dict:
    """Strict and lenient per-state scores of one answer, and how it ends (for an answer
    that is not right under the registered grade)."""
    n = len(oracle)
    s = RC.best_state_score_second(response, oracle)
    lenient = s
    if not s["parsed"]:
        canon = _normalize_trajectory(R1.salvage_steps(response))
        if canon:
            lenient = dict(R1.state_score(canon, oracle), parsed=True)
    held = min(lenient["answer_states"], n)
    if not lenient["parsed"] or held == 0:
        end = "no trace"
    elif lenient["matched"] == n:
        end = "all right, over cap" if over_cap else "all right, other"
    elif lenient["prefix"] == held:
        end = "ends early"
    elif lenient["prefix"] == 0:
        end = "initial state differs"
    else:
        end = "wrong state later"
    return {"n_states": n, "matched": s["matched"], "prefix": s["prefix"],
            "parsed": bool(s["parsed"]), "matched_lenient": lenient["matched"],
            "prefix_lenient": lenient["prefix"], "end": end,
            "numeric_only": (end == "initial state differs"
                             and first_state_numeric_only(response, oracle))}


def read_arm(folder: Path, grades: dict) -> list[dict]:
    """The simulate trials of one arm, with the registered grade of each and the run's
    own flag for an answer over the cap on the visible answer."""
    over = {}
    for line in (folder / "trial_meta.jsonl").open():
        m = json.loads(line)
        if m["key"][1] == TASK:
            over[tuple(m["key"])] = bool(m.get("over_visible_cap"))
    out, seen = [], set()
    for line in (folder / "trials.jsonl").open():
        row = json.loads(line)
        res = row["result"]
        if res["task"] != TASK:
            continue
        key = tuple(row["key"])
        if key in seen:
            halt(f"{folder.name}: a trial appears twice")
        seen.add(key)
        if key not in over:
            halt(f"{folder.name}: a trial has no per-request record")
        gk = (res["task"], res["domain_name"], res["problem_name"], res.get("plan_label"),
              int(res["prompt_variant"]))
        if gk not in grades:
            halt(f"{folder.name}: a trial has no registered grade: {gk}")
        if grades[gk] and over[key]:
            halt(f"{folder.name}: a trial over the visible cap is graded right: {gk}")
        out.append({"task": TASK, "domain": res["domain_name"], "problem": res["problem_name"],
                    "variant": int(res["prompt_variant"]), "right": grades[gk],
                    "over_cap": over[key], "response": res.get("response") or "",
                    "tool_calls": [(c.get("name"), c.get("arguments"), c.get("result"))
                                   for c in res.get("tool_calls") or []]})
    return out


def load_run(letter: str, root: Path, rates: dict, grades: dict, gt_cache: dict) -> dict:
    if letter not in grades:
        halt(f"run {letter} has no exported grades")
    arms = {}
    for arm in ARMS:
        if (letter, TASK, arm) not in rates:
            halt(f"run {letter}: no frozen rates for {TASK}, {arm}; it was not analysed")
        trials = read_arm(arm_dir(root, arm), grades[letter][arm])
        n, right = rates[(letter, TASK, arm)]
        if (len(trials), sum(t["right"] for t in trials)) != (n, right):
            halt(f"run {letter} {arm}: {sum(t['right'] for t in trials)} right of "
                 f"{len(trials)}, the frozen output has {right} of {n}")
        arms[arm] = trials
    return {"letter": letter, "arms": arms,
            "facts": R1.problem_facts(arms["tools"], gt_cache)}


def summarise(sub: list[dict]) -> dict:
    dom = [t["domain"] for t in sub]

    def share(f):
        return R1.boot([f(t) for t in sub], dom)
    later = [t["prefix_lenient"] for t in sub if t["end"] == "wrong state later"]
    early = [t["prefix_lenient"] - 1 for t in sub if t["end"] == "ends early"]
    return {"n": len(sub),
            "exact": share(lambda t: t["right"]),
            "states": share(lambda t: t["matched"] / t["n_states"]),
            "states_lenient": share(lambda t: t["matched_lenient"] / t["n_states"]),
            "start": share(lambda t: t["prefix"] / t["n_states"]),
            "start_lenient": share(lambda t: t["prefix_lenient"] / t["n_states"]),
            "no_trace_strict": sum(not t["parsed"] for t in sub),
            "over_cap": sum(t["over_cap"] for t in sub),
            "ends": {e: sum(t["end"] == e for t in sub) for e in ENDS},
            "initial_numeric_only": sum(t["numeric_only"] for t in sub),
            "first_wrong_median": statistics.median(later) if later else None,
            "early_covered_median": statistics.median(early) if early else None}


def analyse(run: dict, left_out: set, gt_cache: dict) -> dict:
    letter, arms, facts = run["letter"], run["arms"], run["facts"]
    own_plan = sorted(f"{d}/{p}" for (d, p), f in facts.items()
                      if f["sim_plan_differs"] and (d, p) not in left_out)
    for arm in ARMS:
        kept = []
        for t in arms[arm]:
            if (t["domain"], t["problem"]) in left_out:
                continue
            oracle = oracle_canon_for(gt_cache, {"domain_name": t["domain"],
                                                 "problem_name": t["problem"]})
            t.update(score(t["response"], oracle, t["over_cap"]),
                     actions=facts[(t["domain"], t["problem"])]["trace_actions"])
            if t["right"]:
                if t["matched"] != t["n_states"]:
                    halt(f"run {letter} {arm} {t['domain']}/{t['problem']}: graded exact "
                         f"but only {t['matched']} of {t['n_states']} states match")
                t["end"], t["numeric_only"] = "exact", False
            del t["response"], t["tool_calls"]
            kept.append(t)
        arms[arm] = kept
    cells = {arm: summarise(ts) for arm, ts in arms.items()}
    by_length = [{"arm": arm, "bin": lab, **summarise(sub)}
                 for arm in ARMS for lab in R1.bin_labels()
                 if (sub := [t for t in arms[arm] if R1.bin_of(t["actions"]) == lab])]
    # paired: tools minus no tools on the same problem and wording
    idx = {arm: {(t["domain"], t["problem"], t["variant"]): t for t in ts}
           for arm, ts in arms.items()}
    keys = sorted(set(idx["tools"]) & set(idx["no-tools"]))
    dom = [k[0] for k in keys]

    def diff(f):
        return R1.boot([f(idx["tools"][k]) - f(idx["no-tools"][k]) for k in keys], dom)
    paired = {"n_pairs": len(keys),
              "exact": diff(lambda t: float(t["right"])),
              "states": diff(lambda t: t["matched"] / t["n_states"]),
              "states_lenient": diff(lambda t: t["matched_lenient"] / t["n_states"]),
              "start_lenient": diff(lambda t: t["prefix_lenient"] / t["n_states"])}
    return {"run": letter, "model": NAMES[letter], "own_plan_problems": own_plan,
            "cells": cells, "by_length": by_length, "paired": paired}


def signed(b: dict) -> str:
    return f"{b['est']:+.1f} [{b['lo']:+.1f}, {b['hi']:+.1f}]"


def med(x) -> str:
    return "–" if x is None else f"{x:g}"


def render(results: list[dict], left_out: list[str]) -> str:
    own = [f"{r['model']} {len(r['own_plan_problems'])}" for r in results
           if r["own_plan_problems"]]
    L = ["*Generated by `tools/reanalysis/hosted_simulate_states.py`. Post hoc and "
         "descriptive (Omer, 2026-12-07); not registered. **The simulate grade is the exact "
         "trace** (the registered grade of the frozen analyses; every cell's trial and right "
         "counts reproduced). The other columns describe the answers that are not an exact "
         "trace and are never quoted as the simulate score. \"States\" = mean share of the "
         "answer key's states right at the same position; \"lenient\" also reads the "
         "complete leading steps of an answer cut off mid-trace; \"right start\" = mean "
         "share of the trace right before the first wrong or missing state. Intervals: 95% "
         "domain-cluster bootstrap. Each model is its own corpus; nothing is pooled or "
         "ranked. Problems left out (in every run the plan sent to the simulator is not "
         f"the answer key's plan): {', '.join(left_out) if left_out else 'none'}. Problems "
         "where one model's own calls sent another plan are kept"
         + (f" ({'; '.join(own)})" if own else "") + ".*", "",
         "#### Hosted simulate: exact trace and the per-state description", "",
         md_table(["model", "arm", "trials", "exact trace", "states, strict",
                   "states, lenient", "right start, lenient", "no trace (strict)",
                   "over the visible cap"],
                  [[r["model"], ARM_WORDS[a], c["n"], R1.cell(c["exact"]), R1.cell(c["states"]),
                    R1.cell(c["states_lenient"]), R1.cell(c["start_lenient"]),
                    c["no_trace_strict"], c["over_cap"]]
                   for r in results for a, c in r["cells"].items()]), "",
         "#### Hosted simulate: tools minus no tools, same problem and wording (points)", "",
         md_table(["model", "pairs", "exact trace", "states, strict", "states, lenient",
                   "right start, lenient"],
                  [[r["model"], r["paired"]["n_pairs"], signed(r["paired"]["exact"]),
                    signed(r["paired"]["states"]), signed(r["paired"]["states_lenient"]),
                    signed(r["paired"]["start_lenient"])] for r in results]), "",
         "#### Hosted simulate: how the answers end (lenient read; trials)", "",
         "\"All right, over cap\": every state right, wrong by the registered rule on the "
         "visible answer's length. \"First wrong state\" (answers whose first state is "
         "right and a later one is not) and \"actions covered\" (answers that end early) "
         "are medians, in actions from the start of the plan. \"Numeric only\": of the "
         "answers whose initial state differs, those whose predicates in that state are "
         "the key's, so only the numeric values differ.", "",
         md_table(["model", "arm", "trials", "exact", "all right, over cap",
                   "all right, other", "ends early, right so far", "initial state differs",
                   "wrong state later", "no trace", "initial state: numeric only",
                   "first wrong state (median)",
                   "actions covered when ending early (median)"],
                  [[r["model"], ARM_WORDS[a], c["n"], *[c["ends"][e] for e in ENDS],
                    c["initial_numeric_only"],
                    med(c["first_wrong_median"]), med(c["early_covered_median"])]
                   for r in results for a, c in r["cells"].items()]), "",
         "#### Hosted simulate: by trace length", "",
         md_table(["model", "arm", "bin (actions)", "trials", "exact trace", "states, strict",
                   "states, lenient", "all right, over cap", "ends early",
                   "initial state differs", "wrong state later", "no trace"],
                  [[r["model"], ARM_WORDS[c["arm"]], c["bin"], c["n"], R1.cell(c["exact"]),
                    R1.cell(c["states"]), R1.cell(c["states_lenient"]),
                    c["ends"]["all right, over cap"], c["ends"]["ends early"],
                    c["ends"]["initial state differs"], c["ends"]["wrong state later"],
                    c["ends"]["no trace"]]
                   for r in results for c in r["by_length"]])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path,
                    help="registered per-trial grades exported from the frozen code")
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--gt-cache", type=Path, default=REPO / "results/derived/gt_cache.json")
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true",
                    help="splice the tables into development/NUMBERS.md")
    args = ap.parse_args(argv)
    gt_cache = json.loads(args.gt_cache.read_text())
    if canonical_hash(gt_cache) != PREREG_PINNED_HASH:
        halt("ground-truth cache does not match the pinned canonical hash")
    rates = frozen_rates(args.frozen_json)
    grades = load_grades(args.grades)
    roots = {}
    for item in args.root:
        letter, _, d = item.partition("=")
        if letter not in NAMES:
            halt(f"unknown run letter {letter!r}")
        roots[letter] = Path(d)
    runs = [load_run(l, roots[l], rates, grades, gt_cache) for l in ORDER if l in roots]
    left = set.intersection(*[{k for k, f in r["facts"].items() if f["sim_plan_differs"]}
                              for r in runs])
    results = [analyse(r, left, gt_cache) for r in runs]
    left_out = sorted(f"{d}/{p}" for d, p in left)
    md = render(results, left_out)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_simulate_states.md").write_text(md)
    (args.out_dir / "hosted_simulate_states.json").write_text(
        json.dumps({"left_out": left_out, "runs": results}, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_simulate_states.md and .json ({len(results)} runs)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
