#!/usr/bin/env python3
"""Post hoc: two recounts of simulate on the hosted runs, asked after three reviews.

    python -m tools.reanalysis.hosted_simulate_recounts \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --root A=DIR [--root C=DIR ...] --out-dir DIR [--gt-cache FILE] [--numbers]

Descriptive and post hoc (Omer, 2026-12-13). No grade is changed and the registered
figures stand. The registered grade of simulate is the exact trace, and an answer over
the cap on the visible answer is wrong whatever it holds.

Recount 1, the rule on length waived. The registered grade is rebuilt from the stored
answer, as `hosted_simulate_total_cost.py` does (a reading of the frozen grader, or a
trace written one JSON object per line, equals the answer key; and the answer is not
over the cap), and the script halts unless it equals the exported grade on every trial
and unless every cell's trial and right counts equal the frozen outputs. Then:

  waived   the same rule without its last clause: a reading of the answer equals the
           answer key, whatever the answer's length. Nothing else is relaxed.
  both     waived, and the fluents the answer key lacks (`total-cost` on parking, see
           `hosted_simulate_total_cost.py`) dropped from the answer's states.

The same waiver is applied to the trials in which a tool call returned the right trace
(the stored grade of the tool row; the counts of the frozen outputs are reproduced).

Recount 2, what differs when the first state differs in the numeric part. The base is
the class "initial state differs, numeric only" of `hosted_simulate_states.py` (the
answer's first state has the answer key's predicates). For each such answer the numeric
part of its first state is compared with the answer key's:

  leaves out     the answer lacks fluents that the key holds, and nothing else differs
  adds           the answer holds fluents that the key lacks, and nothing else differs
  a value differs  a fluent held by both has another value (alone or with the above)
  leaves out and adds  both of the first two, no value differs

A fluent is a constant when it has one value in every state of the answer key. One more
count: the answers that equal the answer key in full once the constants they never
write are dropped from the key (step numbers, action labels, predicates and every
other numeric value must still be equal), split by whether the answer is over the cap.

The three versions of the simulate prompt differ in what they say about numeric values.
A version "names the numeric part" when its text holds `state.numeric` outside the
example (read from `pddl_eval.prompts.PROMPT_TEMPLATES`); the others show it only as an
empty map in the example. The answers that leave fluents out are counted by version,
and the registered and waived differences are given again on the trials of the versions
that name the numeric part and on the trials of those that do not. These are subsets of
the same trials under the same grades; nothing is graded differently.

Intervals: 95% domain-cluster bootstrap (`rq1_metrics.boot`); differences are tools
minus no tools on the same problem and wording. Each model is its own corpus: nothing
is pooled or ranked, and no test is run on a recounted grade.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pddl_eval.prompts import PROMPT_TEMPLATES
from pddl_eval.scoring import _normalize_trajectory
from tools.e2e_regrade import oracle_canon_for, simulate_candidates
from tools.gt_cache_gate import PREREG_PINNED_HASH, canonical_hash
from tools.reanalysis import hosted_simulate_states as HS
from tools.reanalysis import hosted_simulate_total_cost as TC
from tools.reanalysis import rq1_control_metrics as RC
from tools.reanalysis import rq1_metrics as R1
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_token_consumption import (ARM_WORDS, ARMS, NAMES, ORDER, arm_dir,
                                                       frozen_rates, halt, load_grades)

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-SIMULATE-RECOUNTS"
TASK = HS.TASK
KINDS = ("leaves out", "adds", "a value differs", "leaves out and adds")


def names_numeric_part(variant: int) -> bool:
    """True when this version of the simulate prompt names `state.numeric` in its text
    (and not only as the empty map of its example)."""
    return "`state.numeric`" in PROMPT_TEMPLATES[TASK][variant]


def grades_of(response: str, over_cap: bool, oracle: list[dict], lacks: set[str]) -> dict:
    """The registered grade rebuilt, the grade with the rule on length waived, and the
    grade with that rule waived and the fluents the key lacks dropped from the answer."""
    cands = TC.readings(response)
    exact = any(c == oracle for c in cands)
    dropped = bool(lacks) and any(TC.drop(c, lacks) == oracle for c in cands)
    return {"registered": (not over_cap) and exact, "waived": exact,
            "both": exact or dropped}


def constants_of(oracle: list[dict]) -> set[str]:
    """The numeric fluents that hold one value in every state of the answer key."""
    first = oracle[0]["numeric"]
    return {k for k, v in first.items() if all(s["numeric"].get(k) == v for s in oracle)}


def first_state_reading(response: str, oracle: list[dict]) -> list[dict] | None:
    """The first reading of the answer whose first state has the answer key's predicates
    (the readings of `hosted_simulate_states.first_state_numeric_only`, in its order)."""
    cands = [_normalize_trajectory(steps) for steps, _mode in simulate_candidates(response)]
    cands += [RC.PILOT.line_reader_steps(response),
              _normalize_trajectory(R1.salvage_steps(response))]
    want = oracle[0]["boolean"]
    for c in cands:
        if c and c[0]["boolean"] == want:
            return c
    return None


def numeric_difference(answer_first: dict, key_first: dict, constants: set[str],
                       lacks: set[str]) -> dict:
    """How the numeric part of an answer's first state differs from the answer key's."""
    a, k = answer_first["numeric"], key_first["numeric"]
    left = set(k) - set(a)
    added = set(a) - set(k)
    changed = {f for f in set(a) & set(k) if a[f] != k[f]}
    if changed:
        kind = "a value differs"
    elif left and added:
        kind = "leaves out and adds"
    elif left:
        kind = "leaves out"
    elif added:
        kind = "adds"
    else:
        kind = None                      # the numeric parts are equal
    return {"kind": kind, "left": sorted(left), "added": sorted(added),
            "changed": sorted(changed),
            "left_all_constants": bool(left) and left <= constants,
            "writes_no_value": bool(left) and not a,
            "added_all_key_lacks": bool(added) and added <= lacks}


def right_but_for_constants(response: str, oracle: list[dict], constants: set[str]) -> bool:
    """True when a reading the registered grade takes equals the answer key in full once
    the constants that this reading never writes are dropped from the key."""
    for c in TC.readings(response):
        written = {f for s in c for f in s["numeric"]}
        gone = constants - written
        if gone and c == TC.drop(oracle, gone):
            return True
    return False


def tool_right_of(folder: Path) -> dict:
    """(domain, problem, wording) -> the stored grade of the tool row, simulate trials."""
    out = {}
    for line in (folder / "trials.jsonl").open():
        res = json.loads(line)["result"]
        if res["task"] == TASK:
            out[(res["domain_name"], res["problem_name"], int(res["prompt_variant"]))] = \
                bool(res.get("success"))
    return out


def frozen_tool_right(paths: list[Path]) -> dict:
    """run letter -> (trials with a right tool result, of those the answer wrong)."""
    out = {}
    for p in paths:
        for r in json.loads(p.read_text()).get("tool_right_answer_wrong", []):
            if r["task"] == TASK:
                out[r["run"]] = (int(r["n_tool_right"]), int(r["n_answer_wrong"]))
    return out


def analyse(run: dict, root: Path, gt_cache: dict, lacks: dict, frozen_tr: dict) -> dict:
    letter, arms = run["letter"], run["arms"]
    tool_right = tool_right_of(arm_dir(root, "tools"))
    for arm in ARMS:
        for t in arms[arm]:
            oracle = oracle_canon_for(gt_cache, {"domain_name": t["domain"],
                                                 "problem_name": t["problem"]})
            lack = lacks.get((t["domain"], t["problem"]), set())
            t.update(grades_of(t["response"], t["over_cap"], oracle, lack))
            if t["registered"] != t["right"]:
                halt(f"run {letter} {arm} {t['domain']}/{t['problem']} wording "
                     f"{t['variant']}: rebuilt grade {t['registered']}, exported {t['right']}")
            s = HS.score(t["response"], oracle, t["over_cap"])
            t["first"] = None
            t["but_for_constants"] = False
            if not t["right"] and s["end"] == "initial state differs":
                t["first"] = {"numeric_only": s["numeric_only"]}
                if s["numeric_only"]:
                    consts = constants_of(oracle)
                    reading = first_state_reading(t["response"], oracle)
                    if reading is None:
                        halt(f"run {letter} {arm} {t['domain']}/{t['problem']}: classed "
                             "numeric only, and no reading has the key's predicates")
                    t["first"].update(numeric_difference(reading[0], oracle[0], consts, lack))
                    t["but_for_constants"] = right_but_for_constants(t["response"], oracle,
                                                                     consts)
            del t["response"], t["tool_calls"]

    def rate(ts, field):
        return R1.boot([float(t[field]) for t in ts], [t["domain"] for t in ts])
    cells = {}
    for arm in ARMS:
        ts = arms[arm]
        firsts = [t for t in ts if t["first"]]
        numeric = [t for t in firsts if t["first"]["numeric_only"]]
        kinds = {k: sum(t["first"]["kind"] == k for t in numeric) for k in KINDS}
        left = [t for t in numeric if t["first"]["kind"] == "leaves out"]
        added = [t for t in numeric if t["first"]["kind"] == "adds"]
        but = [t for t in numeric if t["but_for_constants"]]
        cells[arm] = {
            "n": len(ts), "right": sum(t["right"] for t in ts),
            "over_cap": sum(t["over_cap"] for t in ts),
            "over_cap_exact": sum(t["over_cap"] and t["waived"] for t in ts),
            "right_waived": sum(t["waived"] for t in ts),
            "right_both": sum(t["both"] for t in ts),
            "registered": rate(ts, "right"), "waived": rate(ts, "waived"),
            "both": rate(ts, "both"),
            "initial_differs": len(firsts), "numeric_only": len(numeric),
            "numeric_equal": sum(t["first"]["kind"] is None for t in numeric),
            "kinds": kinds,
            "left_all_constants": sum(t["first"]["left_all_constants"] for t in left),
            "left_writes_no_value": sum(t["first"]["writes_no_value"] for t in left),
            "added_all_key_lacks": sum(t["first"]["added_all_key_lacks"] for t in added),
            "but_for_constants_within_cap": sum(not t["over_cap"] for t in but),
            "but_for_constants_over_cap": sum(t["over_cap"] for t in but),
            "left_by_version": {str(v): sum(t["variant"] == v for t in left)
                                for v in sorted({t["variant"] for t in ts})},
            "left_no_value_by_version": {
                str(v): sum(t["variant"] == v and t["first"]["writes_no_value"] for t in left)
                for v in sorted({t["variant"] for t in ts})},
            "left_names": _top_names(left)}
    idx = {arm: {(t["domain"], t["problem"], t["variant"]): t for t in ts}
           for arm, ts in arms.items()}
    keys = sorted(set(idx["tools"]) & set(idx["no-tools"]))
    dom = [k[0] for k in keys]

    def diff(field):
        return R1.boot([float(idx["tools"][k][field]) - float(idx["no-tools"][k][field])
                        for k in keys], dom)
    subsets = {}
    for label, want in (("names the numeric part", True), ("does not", False)):
        sub = [k for k in keys if names_numeric_part(k[2]) is want]
        sdom = [k[0] for k in sub]

        def sdiff(field, sub=sub, sdom=sdom):
            return R1.boot([float(idx["tools"][k][field]) - float(idx["no-tools"][k][field])
                            for k in sub], sdom)
        subsets[label] = {
            "versions": sorted({k[2] for k in sub}), "n_pairs": len(sub),
            "right": {arm: sum(idx[arm][k]["right"] for k in sub) for arm in ARMS},
            "right_waived": {arm: sum(idx[arm][k]["waived"] for k in sub) for arm in ARMS},
            "diff_registered": sdiff("right"), "diff_waived": sdiff("waived")}
    # the trials in which a tool call returned the right trace
    tr = [idx["tools"][k] for k in sorted(idx["tools"]) if tool_right.get(k)]
    if set(idx["tools"]) - set(tool_right):
        halt(f"run {letter}: a simulate trial of the tool arm has no stored tool grade")
    lost = [t for t in tr if not t["right"]]
    if letter not in frozen_tr:
        halt(f"run {letter}: the frozen outputs hold no tool-right count for {TASK}")
    if (len(tr), len(lost)) != frozen_tr[letter]:
        halt(f"run {letter}: tool right {len(tr)}, answer wrong {len(lost)}; the frozen "
             f"output has {frozen_tr[letter][0]} and {frozen_tr[letter][1]}")
    tr_dom = [t["domain"] for t in tr]
    use = {"tool_right": len(tr), "lost": len(lost),
           "lost_waived": sum(not t["waived"] for t in tr),
           "lost_both": sum(not t["both"] for t in tr),
           "share": R1.boot([float(not t["right"]) for t in tr], tr_dom),
           "share_waived": R1.boot([float(not t["waived"]) for t in tr], tr_dom),
           "share_both": R1.boot([float(not t["both"]) for t in tr], tr_dom)}
    return {"run": letter, "model": NAMES[letter], "cells": cells, "n_pairs": len(keys),
            "diff_registered": diff("right"), "diff_waived": diff("waived"),
            "diff_both": diff("both"), "use": use, "subsets": subsets}


def _top_names(left: list[dict], n: int = 8) -> list:
    """The fluent names (without arguments) left out most often, with the answers."""
    count: dict[str, int] = {}
    for t in left:
        for name in {f.split(" ")[0] for f in t["first"]["left"]}:
            count[name] = count.get(name, 0) + 1
    return sorted(count.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def _by_version(counts: dict) -> str:
    return " / ".join(str(counts[v]) for v in sorted(counts, key=int))


def render(results: list[dict], lacks: dict) -> str:
    listed = "; ".join(f"{d}/{p}" for (d, p) in sorted(lacks))
    vs = sorted(int(v) for v in results[0]["cells"]["tools"]["left_by_version"]) if results else []
    versions = "; ".join(
        f"version {i + 1} " + ("names the numeric part" if names_numeric_part(v)
                               else "shows it only as an empty map in its example")
        for i, v in enumerate(vs))
    L = ["*Generated by `tools/reanalysis/hosted_simulate_recounts.py`. Post hoc and "
         "descriptive (Omer, 2026-12-13); not registered. **No grade is changed: the "
         "registered figures stand** (the exact trace, and an answer over the cap on the "
         "visible answer is wrong). The registered grade is rebuilt from the stored answers "
         "and equals the exported grade on every trial; every cell's trial and right counts "
         "and every tool-right count equal the frozen outputs. \"Rule waived\" = the "
         "registered rule without the clause on the answer's length; nothing else is "
         "relaxed. \"And `total-cost` ignored\" also drops from the answer the fluents the "
         f"answer key lacks ({listed if listed else 'none'}). Intervals: 95% domain-cluster "
         "bootstrap; differences are tools minus no tools on the same problem and wording. "
         "No test and no Holm adjustment on a recounted grade. Each model is its own "
         "corpus; nothing is pooled or ranked.*", "",
         "#### Hosted simulate, rule on length waived: right answers per arm (of 300)", "",
         md_table(["model", "arm", "right, registered", "answers over the cap",
                   "of those, the exact trace", "right, rule waived",
                   "right, rule waived and `total-cost` ignored"],
                  [[r["model"], ARM_WORDS[a],
                    f"{c['right']} ({R1.cell(c['registered'])})", c["over_cap"],
                    c["over_cap_exact"], f"{c['right_waived']} ({R1.cell(c['waived'])})",
                    f"{c['right_both']} ({R1.cell(c['both'])})"]
                   for r in results for a, c in r["cells"].items()]), "",
         "#### Hosted simulate, rule on length waived: tools minus no tools (points)", "",
         md_table(["model", "pairs", "registered", "rule waived",
                   "rule waived and `total-cost` ignored"],
                  [[r["model"], r["n_pairs"], HS.signed(r["diff_registered"]),
                    HS.signed(r["diff_waived"]), HS.signed(r["diff_both"])]
                   for r in results]), "",
         "#### Hosted simulate, rule on length waived: tool right and final answer wrong "
         "(tool arm)", "",
         md_table(["model", "tool right", "answer wrong, registered", "share, registered",
                   "answer wrong, rule waived", "share, rule waived",
                   "answer wrong, rule waived and `total-cost` ignored", "share"],
                  [[r["model"], u["tool_right"], u["lost"], R1.cell(u["share"]),
                    u["lost_waived"], R1.cell(u["share_waived"]), u["lost_both"],
                    R1.cell(u["share_both"])]
                   for r in results for u in [r["use"]]]), "",
         "#### Hosted simulate: what differs when the first state differs in the numeric "
         "part (trials)", "",
         "Base: the answers that are not right under the registered grade and whose first "
         "state is not the answer key's (\"initial state differs\" of the block on how the "
         "answers end), and of those the ones whose first state has the key's predicates "
         "(\"numeric only\"). \"Leaves out\": the answer lacks numeric fluents that the key "
         "holds and nothing else differs in that state. \"Adds\": it holds fluents the key "
         "lacks and nothing else differs. A constant is a fluent with one value in every "
         "state of the key. \"Right but for constants left out\": a reading of the answer "
         "equals the key in full once the constants it never writes are dropped from the "
         "key; the two columns split these by the answer's length. The count of \"leaves "
         "out\" is followed by its split over the three versions of the prompt, in their "
         f"order ({versions}).", "",
         md_table(["model", "arm", "initial state differs", "numeric only",
                   "leaves out (by version of the prompt)",
                   "of those, only constants", "of those, no numeric value written", "adds",
                   "of those, only fluents the key lacks", "a value differs",
                   "leaves out and adds", "right but for constants left out, within the cap",
                   "right but for constants left out, over the cap"],
                  [[r["model"], ARM_WORDS[a], c["initial_differs"], c["numeric_only"],
                    f"{c['kinds']['leaves out']} ({_by_version(c['left_by_version'])})",
                    c["left_all_constants"],
                    c["left_writes_no_value"], c["kinds"]["adds"], c["added_all_key_lacks"],
                    c["kinds"]["a value differs"], c["kinds"]["leaves out and adds"],
                    c["but_for_constants_within_cap"], c["but_for_constants_over_cap"]]
                   for r in results for a, c in r["cells"].items()]), "",
         "#### Hosted simulate: by whether the version of the prompt names the numeric part "
         "(right answers, and tools minus no tools in points)", "",
         "The same trials and the same grades, split by the version of the prompt. A "
         "subset of the registered trials, not a registered contrast.", "",
         md_table(["model", "versions of the prompt", "pairs", "right, no tools / tools",
                   "difference, registered", "right with the rule waived, no tools / tools",
                   "difference, rule waived"],
                  [[r["model"], label, u["n_pairs"],
                    f"{u['right']['no-tools']} / {u['right']['tools']}",
                    HS.signed(u["diff_registered"]),
                    f"{u['right_waived']['no-tools']} / {u['right_waived']['tools']}",
                    HS.signed(u["diff_waived"])]
                   for r in results for label, u in r["subsets"].items()]), "",
         "#### Hosted simulate: the fluents left out most often (name: answers)", "",
         md_table(["model", "arm", "fluents left out, by name"],
                  [[r["model"], ARM_WORDS[a],
                    ", ".join(f"`{n}`: {k}" for n, k in c["left_names"]) or "–"]
                   for r in results for a, c in r["cells"].items()])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path,
                    help="registered per-trial grades exported from the frozen code")
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--gt-cache", type=Path, default=REPO / "results/derived/gt_cache.json")
    ap.add_argument("--domains-dir", type=Path, default=REPO / "domains")
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true",
                    help="splice the tables into development/NUMBERS.md")
    args = ap.parse_args(argv)
    gt_cache = json.loads(args.gt_cache.read_text())
    if canonical_hash(gt_cache) != PREREG_PINNED_HASH:
        halt("ground-truth cache does not match the pinned canonical hash")
    rates = frozen_rates(args.frozen_json)
    grades = load_grades(args.grades)
    frozen_tr = frozen_tool_right(args.frozen_json)
    roots = {}
    for item in args.root:
        letter, _, d = item.partition("=")
        if letter not in NAMES:
            halt(f"unknown run letter {letter!r}")
        roots[letter] = Path(d)
    runs = [HS.load_run(l, roots[l], rates, grades, gt_cache) for l in ORDER if l in roots]
    problems = {(t["domain"], t["problem"]) for r in runs for a in ARMS for t in r["arms"][a]}
    lacks = TC.key_lacks(args.domains_dir, gt_cache, problems)
    results = [analyse(r, roots[r["letter"]], gt_cache, lacks, frozen_tr) for r in runs]
    md = render(results, lacks)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_simulate_recounts.md").write_text(md)
    (args.out_dir / "hosted_simulate_recounts.json").write_text(json.dumps(
        {"key_lacks": {f"{d}/{p}": sorted(f) for (d, p), f in sorted(lacks.items())},
         "task": TASK, "runs": results}, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_simulate_recounts.md and .json ({len(results)} runs)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
