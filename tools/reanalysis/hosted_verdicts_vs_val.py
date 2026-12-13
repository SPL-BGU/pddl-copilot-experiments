#!/usr/bin/env python3
"""Post hoc: domain and problem checking on the hosted runs, read against VAL.

    python -m tools.reanalysis.hosted_verdicts_vs_val \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --val-items FILE --out-dir DIR [--numbers]

Descriptive and post hoc (Omer, 2026-12-13, after three reviews of the draft). No grade
is changed. The answer key of domain checking and problem checking is the verdict of the
suite's validator. VAL (Howey, Long and Fox 2004) was run on the same 240 files on
2026-10-27 (`development/reference/val_crosscheck.md`; per-file verdicts in
`val_items.csv`, kept outside the repository): it accepts every valid file, and it also
accepts some of the files the key calls invalid (a stray parenthesis after the define, a
missing goal). Two invalid problem files crash it.

The script asks how much of a result rests on the files where VAL and the key differ:

  1. per model, the wrong answers without tools on invalid items, split by what VAL says
     of the file (rejects it too, accepts it, cannot read it);
  2. per model, the paired difference of tools against no tools on all trials (the
     registered figure, reproduced from the exported grades) and on the trials whose file
     VAL judges as the key does.

Grades are the registered ones, exported per trial from the frozen code. The script halts
unless every cell's trial and right counts equal the frozen outputs. Intervals: 95%
domain-cluster bootstrap. A subset is not a registered contrast, and no test is run on
it. Each model is its own corpus.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from tools.reanalysis import rq1_metrics as R1
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_simulate_states import signed
from tools.reanalysis.hosted_token_consumption import (ARMS, NAMES, ORDER, frozen_rates, halt,
                                                       load_grades)

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-VERDICTS-VS-VAL"
TASKS = ("validate_domain", "validate_problem")


def val_verdicts(path: Path) -> dict:
    """(task, domain, item name) -> (key says valid, what VAL says: agree | accepts | unread)."""
    out = {}
    for r in csv.DictReader(path.open()):
        if r["kind"] == "fixture_domain":
            name = "domain_neg" if r["item"] == "domain_neg.pddl" else "domain"
            k = ("validate_domain", r["domain"], name)
        elif r["kind"] == "fixture_problem":
            k = ("validate_problem", r["domain"], r["problem"])
        else:
            continue
        valid = r["harness_verdict"] == "valid"
        if r["val_verdict"] not in ("valid", "invalid"):
            val = "unread"
        elif (r["val_verdict"] == "valid") == valid:
            val = "agree"
        else:
            val = "accepts" if not valid else "rejects a valid file"
        out[k] = (valid, val)
    return out


def item_of(task: str, domain: str, problem: str) -> tuple:
    if task == "validate_domain":
        return (task, domain, "domain_neg" if problem == "domain_neg" else "domain")
    return (task, domain, problem)


def analyse(letter: str, grades: dict, rates: dict, val: dict) -> list[dict]:
    rows = []
    for task in TASKS:
        arms = {}
        for arm in ARMS:
            trials = {k: v for k, v in grades[arm].items() if k[0] == task}
            n, right = rates[(letter, task, arm)]
            if (len(trials), sum(trials.values())) != (n, right):
                halt(f"run {letter} {task} {arm}: {sum(trials.values())} right of "
                     f"{len(trials)}, the frozen output has {right} of {n}")
            arms[arm] = trials
        info = {}
        for k in arms["no-tools"]:
            item = item_of(task, k[1], k[2])
            if item not in val:
                halt(f"{item}: the VAL file holds no verdict for this item")
            info[k] = val[item]
        wrong = [k for k, ok in arms["no-tools"].items() if not ok]
        keys = sorted(set(arms["tools"]) & set(arms["no-tools"]))
        agreed = [k for k in keys if info[k][1] == "agree"]

        def diff(ks):
            return R1.boot([float(arms["tools"][k]) - float(arms["no-tools"][k]) for k in ks],
                           [k[1] for k in ks])
        rows.append({
            "run": letter, "model": NAMES[letter], "task": task, "n": len(keys),
            "wrong_valid": sum(info[k][0] for k in wrong),
            "wrong_invalid": {v: sum((not info[k][0]) and info[k][1] == v for k in wrong)
                              for v in ("agree", "accepts", "unread")},
            "invalid_trials": {v: sum((not info[k][0]) and info[k][1] == v for k in keys)
                               for v in ("agree", "accepts", "unread")},
            "diff_all": diff(keys), "n_agreed": len(agreed), "diff_agreed": diff(agreed)})
    return rows


def render(rows: list[dict]) -> str:
    first = {t: next(r for r in rows if r["task"] == t) for t in TASKS}
    sizes = "; ".join(
        f"{t}: {first[t]['invalid_trials']['agree']} trials on invalid files that VAL rejects "
        f"too, {first[t]['invalid_trials']['accepts']} on invalid files that VAL accepts, "
        f"{first[t]['invalid_trials']['unread']} on files VAL cannot read" for t in TASKS)
    L = ["*Generated by `tools/reanalysis/hosted_verdicts_vs_val.py`. Post hoc and "
         "descriptive (Omer, 2026-12-13); not registered; no grade is changed. The grades are "
         "the registered ones and every cell's counts equal the frozen outputs. VAL's verdict "
         "on each file is that of the cross-check of 2026-10-27. \"VAL agrees\": VAL judges "
         "the file as the answer key does. Per arm, on invalid items: " + sizes + ". "
         "Intervals: 95% domain-cluster bootstrap. The difference on a subset is not a "
         "registered contrast and no test is run on it. Each model is its own corpus.*", "",
         "#### Hosted runs: wrong answers without tools on domain and problem checking, by "
         "what VAL says of the file (trials)", "",
         md_table(["model", "task", "wrong on valid files", "wrong on invalid files that VAL "
                   "rejects too", "wrong on invalid files that VAL accepts",
                   "wrong on invalid files VAL cannot read"],
                  [[r["model"], r["task"], r["wrong_valid"], r["wrong_invalid"]["agree"],
                    r["wrong_invalid"]["accepts"], r["wrong_invalid"]["unread"]]
                   for r in rows]), "",
         "#### Hosted runs: tools minus no tools on all trials and on the trials where VAL "
         "agrees with the answer key (points)", "",
         md_table(["model", "task", "pairs", "difference, all trials (registered)",
                   "pairs where VAL agrees", "difference where VAL agrees"],
                  [[r["model"], r["task"], r["n"], signed(r["diff_all"]), r["n_agreed"],
                    signed(r["diff_agreed"])] for r in rows])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path)
    ap.add_argument("--val-items", required=True, type=Path)
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    rates = frozen_rates(args.frozen_json)
    grades = load_grades(args.grades)
    val = val_verdicts(args.val_items)
    rows = [r for l in ORDER if l in grades for r in analyse(l, grades[l], rates, val)]
    md = render(rows)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_verdicts_vs_val.md").write_text(md)
    (args.out_dir / "hosted_verdicts_vs_val.json").write_text(
        json.dumps(rows, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_verdicts_vs_val.md and .json ({len(rows)} cells)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
