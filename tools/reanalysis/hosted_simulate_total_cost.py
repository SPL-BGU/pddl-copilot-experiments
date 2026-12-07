#!/usr/bin/env python3
"""Post hoc: simulate on the hosted runs when a fluent the answer key lacks is ignored.

    python -m tools.reanalysis.hosted_simulate_total_cost \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --root A=DIR [--root C=DIR ...] --out-dir DIR [--gt-cache FILE] [--numbers]

Descriptive and post hoc (asked by Omer, 2026-12-07). A sensitivity check: no grade is
changed and the registered figures stand.

What it checks. A problem's `:init` can give a numeric fluent a value while the answer
key's trace (the simulator's output) holds no value for it in any state. An answer that
writes that fluent in its states then differs from the key in every state and is wrong
under the exact trace. The script finds such fluents from the problem files and the
key (on these fixtures: `total-cost` on the parking problems, which no action changes),
and regrades with them dropped from the answer.

The two grades, per trial:

  registered   the grade of the frozen analyses, exported per trial (`--grades`). The
               script rebuilds it for simulate from the stored answer (a reading of the
               frozen grader, or a trace written one JSON object per line, equals the
               answer key; and the answer is not over the cap on the visible answer) and
               halts unless that equals the exported grade on every trial, and unless
               every cell's trial and right counts equal the frozen outputs.
  ignored      the same rule after the fluents the key lacks are dropped from the
               answer's states. Nothing else is relaxed: step numbers, action labels,
               predicates and the other numeric values must equal the key, and an
               answer over the visible cap stays wrong.

Intervals: 95% domain-cluster bootstrap (`rq1_metrics.boot`); differences are tools
minus no tools on the same problem and wording. Each model is its own corpus. No test
and no Holm adjustment is run on the "ignored" grade.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from pddl_eval.scoring import _canon_atom, _normalize_trajectory
from tools.e2e_regrade import oracle_canon_for, simulate_candidates
from tools.gt_cache_gate import PREREG_PINNED_HASH, canonical_hash
from tools.reanalysis import rq1_control_metrics as RC
from tools.reanalysis import rq1_metrics as R1
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_simulate_states import TASK, load_run, signed
from tools.reanalysis.hosted_token_consumption import (ARM_WORDS, ARMS, NAMES, ORDER,
                                                       frozen_rates, halt, load_grades)

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-SIMULATE-TOTAL-COST"
INIT_FLUENT = re.compile(r"\(\s*=\s*(\([^()]+\))\s*-?[\d.]+\s*\)")


def declared_fluents(problem_text: str) -> set[str]:
    """The numeric fluents a problem's `:init` gives a value, in the grader's notation."""
    init = problem_text[problem_text.find("(:init"):]
    goal = init.find("(:goal")
    return {_canon_atom(m) for m in INIT_FLUENT.findall(init[:goal] if goal >= 0 else init)}


def key_lacks(domains_dir: Path, gt_cache: dict, problems: set) -> dict:
    """(domain, problem) -> the fluents its `:init` sets and no state of the key holds."""
    out = {}
    for d, p in sorted(problems):
        files = list(domains_dir.glob(f"*/{d}/{p}.pddl"))
        if len(files) != 1:
            halt(f"{d}/{p}: expected one problem file, found {len(files)}")
        oracle = oracle_canon_for(gt_cache, {"domain_name": d, "problem_name": p})
        held = {k for s in oracle for k in s["numeric"]}
        lacks = declared_fluents(files[0].read_text()) - held
        if lacks:
            out[(d, p)] = lacks
    return out


def readings(response: str) -> list[list[dict]]:
    """Every trace the registered grade reads from an answer, normalised."""
    cands = [_normalize_trajectory(steps) for steps, _mode in simulate_candidates(response)]
    cands.append(RC.PILOT.line_reader_steps(response))
    return [c for c in cands if c]


def drop(trace: list[dict], fluents: set[str]) -> list[dict]:
    return [{**s, "numeric": {k: v for k, v in s["numeric"].items() if k not in fluents}}
            for s in trace]


def grade(t: dict, oracle: list[dict], lacks: set[str]) -> dict:
    cands = readings(t["response"])
    registered = (not t["over_cap"]) and any(c == oracle for c in cands)
    writes = bool(lacks) and any(k in lacks for c in cands for s in c for k in s["numeric"])
    ignored = registered or ((not t["over_cap"]) and bool(lacks)
                             and any(drop(c, lacks) == oracle for c in cands))
    return {"registered": registered, "writes": writes, "ignored": ignored}


def analyse(run: dict, gt_cache: dict, lacks: dict) -> dict:
    letter, arms = run["letter"], run["arms"]
    for arm in ARMS:
        for t in arms[arm]:
            oracle = oracle_canon_for(gt_cache, {"domain_name": t["domain"],
                                                 "problem_name": t["problem"]})
            t.update(grade(t, oracle, lacks.get((t["domain"], t["problem"]), set())))
            if t["registered"] != t["right"]:
                halt(f"run {letter} {arm} {t['domain']}/{t['problem']} wording "
                     f"{t['variant']}: rebuilt grade {t['registered']}, exported {t['right']}")
            del t["response"], t["tool_calls"]

    def rate(ts, field):
        return R1.boot([float(t[field]) for t in ts], [t["domain"] for t in ts])
    cells = {}
    for arm in ARMS:
        ts = arms[arm]
        hit = [t for t in ts if (t["domain"], t["problem"]) in lacks]
        cells[arm] = {"n": len(ts), "right": sum(t["right"] for t in ts),
                      "right_ignored": sum(t["ignored"] for t in ts),
                      "registered": rate(ts, "right"), "ignored": rate(ts, "ignored"),
                      "affected_trials": len(hit),
                      "affected_right": sum(t["right"] for t in hit),
                      "affected_writes": sum(t["writes"] for t in hit),
                      "affected_right_ignored": sum(t["ignored"] for t in hit)}
    idx = {arm: {(t["domain"], t["problem"], t["variant"]): t for t in ts}
           for arm, ts in arms.items()}
    keys = sorted(set(idx["tools"]) & set(idx["no-tools"]))
    dom = [k[0] for k in keys]

    def diff(field):
        return R1.boot([float(idx["tools"][k][field]) - float(idx["no-tools"][k][field])
                        for k in keys], dom)
    return {"run": letter, "model": NAMES[letter], "cells": cells, "n_pairs": len(keys),
            "diff_registered": diff("right"), "diff_ignored": diff("ignored")}


def render(results: list[dict], lacks: dict, n_problems: int) -> str:
    listed = "; ".join(f"{d}/{p} ({', '.join(sorted(f))})" for (d, p), f in sorted(lacks.items()))
    n_aff = results[0]["cells"]["tools"]["affected_trials"] if results else 0
    L = ["*Generated by `tools/reanalysis/hosted_simulate_total_cost.py`. Post hoc sensitivity "
         "check (Omer, 2026-12-07); not registered. **No grade is changed: the registered "
         "figures stand.** \"Ignored\" = the registered rule after the fluents the answer key "
         "lacks are dropped from the answer's states; nothing else is relaxed and an answer "
         "over the visible cap stays wrong. The registered grade is rebuilt from the stored "
         "answers and equals the exported grade on every trial. Intervals: 95% "
         "domain-cluster bootstrap; differences are tools minus no tools on the same problem "
         "and wording. No test and no Holm adjustment on the \"ignored\" grade. Each model is "
         "its own corpus.*", "",
         f"Problems whose `:init` sets a numeric fluent that no state of the answer key "
         f"holds, of the {n_problems} simulate problems: "
         f"{listed if listed else 'none'}. Trials on them: {n_aff} of 300 per arm.", "",
         "#### Hosted simulate: the trials on those problems (counts)", "",
         md_table(["model", "arm", "trials", "right, registered", "answer writes the fluent",
                   "right, fluent ignored"],
                  [[r["model"], ARM_WORDS[a], c["affected_trials"], c["affected_right"],
                    c["affected_writes"], c["affected_right_ignored"]]
                   for r in results for a, c in r["cells"].items()]), "",
         "#### Hosted simulate: all 300 trials per arm, registered and with the fluent ignored", "",
         md_table(["model", "no tools, registered", "tools, registered",
                   "difference, registered", "no tools, ignored", "tools, ignored",
                   "difference, ignored", "change in the difference"],
                  [[r["model"], R1.cell(r["cells"]["no-tools"]["registered"]),
                    R1.cell(r["cells"]["tools"]["registered"]), signed(r["diff_registered"]),
                    R1.cell(r["cells"]["no-tools"]["ignored"]),
                    R1.cell(r["cells"]["tools"]["ignored"]), signed(r["diff_ignored"]),
                    f"{r['diff_ignored']['est'] - r['diff_registered']['est']:+.1f}"]
                   for r in results])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path)
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--gt-cache", type=Path, default=REPO / "results/derived/gt_cache.json")
    ap.add_argument("--domains-dir", type=Path, default=REPO / "domains")
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true")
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
    problems = {(t["domain"], t["problem"]) for r in runs for a in ARMS for t in r["arms"][a]}
    lacks = key_lacks(args.domains_dir, gt_cache, problems)
    results = [analyse(r, gt_cache, lacks) for r in runs]
    md = render(results, lacks, len(problems))
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_simulate_total_cost.md").write_text(md)
    (args.out_dir / "hosted_simulate_total_cost.json").write_text(json.dumps(
        {"key_lacks": {f"{d}/{p}": sorted(f) for (d, p), f in sorted(lacks.items())},
         "task": TASK, "runs": results}, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_simulate_total_cost.md and .json ({len(results)} runs)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
