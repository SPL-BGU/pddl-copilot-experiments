#!/usr/bin/env python3
"""Post hoc: the tool-choice classes of the hosted runs, by what was called and by grade.

    python -m tools.reanalysis.hosted_rq2_classes \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --root A=DIR [--root C=DIR ...] --out-dir DIR [--numbers]

Descriptive and post hoc (asked after a review of the RQ2 paragraphs, 2026-12-13).
Nothing here is a registered figure. The classes are those of `rq23_metrics.classify`
(no call; only the right tool; the right tool and another; other tools only), and the
script reproduces the class counts of every cell of the frozen outputs
(`--frozen-json`, table `tool_choice`) and halts on any difference. "Right" is the
registered grade of the frozen analyses, per trial, as exported from the frozen code
(`--grades`); the script reproduces the right count of every tool-arm cell of the frozen
outputs (table `rates`) and halts on any difference.

What is added:
  1. per class: the trials whose final answer is right with tools, the wrong answers
     that stopped for length (`done_reason` = `length`), and the right answers on the
     same trials in the arm without tools;
  2. which other tools were called, in the trials that called the right tool with
     another tool and in the trials that called only other tools.

Each model is its own corpus: nothing is pooled, ranked or tested. A difference between
two classes of one model is a description: the trials of a class are not a random set
(a model may add calls on the longer problems).
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
from collections import Counter
from pathlib import Path

from tools.reanalysis.bc_common import domain_track
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.rq23_metrics import CLASSES, TASKS, classify, right_tool

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-RQ2-CLASSES"
NAMES = {"A": "GPT 6.2 Sol", "C": "Gemini 3.1 Pro", "D": "Claude Haiku 5.5",
         "E": "Claude Sonnet 5.5", "B": "Qwen3.6-35B", "I": "Qwen3.5-35B",
         "J": "Qwen3.5-122B", "K": "Qwen3.5-397B", "H": "Qwen3.6-27B",
         "N": "Nemotron-3-Nano-30B"}
ORDER = ("A", "C", "D", "E", "B", "I", "J", "K", "H", "N")
CLASS_WORDS = {"none": "no call", "right_only": "right only", "right_plus": "right + other",
               "other_only": "other only"}


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def tool_names(res: dict) -> list[str]:
    calls = res.get("tool_calls") or []
    if isinstance(calls, str):
        calls = ast.literal_eval(calls)
    return [c["name"] for c in calls]


def trial_key(res: dict) -> tuple:
    return (res["task"], res["domain_name"], res["problem_name"], res.get("plan_label") or "",
            res["prompt_variant"])


def load_frozen(paths: list[Path]) -> tuple[dict, dict]:
    """(run, task) -> frozen class counts; (run, task) -> frozen right count, tool arm."""
    counts, right = {}, {}
    for p in paths:
        d = json.loads(p.read_text())
        for c in d["tool_choice"]:
            if c.get("error_rows_left_out"):
                halt(f"{p}: run {c['run']} {c['task']} leaves error rows out; not handled here")
            counts[(c["run"], c["task"])] = c["counts"]
        for r in d["rates"]:
            if r["arm"] == "tools":
                right[(r["run"], r["task"])] = r["right"]
    return counts, right


def load_grades(paths: list[Path]) -> dict:
    out: dict = {}
    for p in paths:
        for run, arms in json.loads(p.read_text()).items():
            out[run] = {arm: {tuple(k): bool(v) for k, v in rows} for arm, rows in arms.items()}
    return out


def analyse(letter: str, root: Path, frozen_counts: dict, frozen_right: dict,
            grades: dict, track: dict) -> dict:
    files = sorted(root.glob("*_tools/trials.jsonl"))
    if len(files) != 1:
        halt(f"run {letter}: expected one tool-arm trials.jsonl under {root}, found {len(files)}")
    if letter not in grades:
        halt(f"run {letter}: no exported grades")
    g_tools, g_none = grades[letter]["tools"], grades[letter]["no-tools"]
    cells: dict = {}
    for line in files[0].read_text().splitlines():
        res = json.loads(line)["result"]
        task, key, names = res["task"], trial_key(res), tool_names(res)
        tr = track[res["domain_name"]] if task == "solve" else None
        cls = classify(task, tr, names)["cls"]
        if key not in g_tools or key not in g_none:
            halt(f"run {letter}: no exported grade for {key}")
        c = cells.setdefault((task, cls), {"n": 0, "right": 0, "wrong_length": 0,
                                           "right_no_tools": 0, "added": Counter(),
                                           "sets": Counter()})
        c["n"] += 1
        c["right"] += g_tools[key]
        c["right_no_tools"] += g_none[key]
        if not g_tools[key] and res.get("done_reason") == "length":
            c["wrong_length"] += 1
        others = sorted(set(names) - {right_tool(task, tr)})
        for t in others:
            c["added"][t] += 1
        if cls == "other_only":
            c["sets"][" + ".join(others)] += 1
    for task in TASKS:
        got = {cls: cells.get((task, cls), {"n": 0})["n"] for cls in CLASSES}
        if got != {cls: frozen_counts[(letter, task)].get(cls, 0) for cls in CLASSES}:
            halt(f"run {letter} {task}: classes {got} differ from the frozen output "
                 f"{frozen_counts[(letter, task)]}")
        right = sum(cells.get((task, cls), {"right": 0})["right"] for cls in CLASSES)
        if right != frozen_right[(letter, task)]:
            halt(f"run {letter} {task}: {right} right, the frozen output has "
                 f"{frozen_right[(letter, task)]}")
    return {"run": letter, "model": NAMES[letter], "cells": cells}


def listed(counter: Counter) -> str:
    return "; ".join(f"`{k}` {v}" for k, v in counter.most_common()) or "–"


def render(results: list[dict]) -> str:
    by_class, added = [], []
    for r in results:
        for task in TASKS:
            for cls in CLASSES:
                c = r["cells"].get((task, cls))
                if not c:
                    continue
                wrong = c["n"] - c["right"]
                by_class.append([r["model"], task, CLASS_WORDS[cls], c["n"], c["right"], wrong,
                                 c["wrong_length"], c["right_no_tools"]])
                if cls == "right_plus":
                    added.append([r["model"], task, CLASS_WORDS[cls], c["n"], listed(c["added"])])
                if cls == "other_only":
                    added.append([r["model"], task, CLASS_WORDS[cls], c["n"], listed(c["sets"])])
    L = [f"*Generated by `tools/reanalysis/hosted_rq2_classes.py`. Post hoc and descriptive "
         f"(2026-12-13); not registered. The classes are those of `rq23_metrics.py`; the class "
         f"counts and the tool-arm right counts of every cell of the frozen outputs are "
         f"reproduced, or the script halts. \"Right\" is the registered grade, per trial, as "
         f"exported from the frozen code. Each model is its own corpus: never pooled or ranked. "
         f"The trials of a class are not a random set, so a difference between two classes of "
         f"one model is a description.*", "",
         "#### Hosted runs, RQ2: the final answer by class of tool choice (tool arm)", "",
         md_table(["model", "task", "class", "trials", "right with tools", "wrong",
                   "of the wrong, stopped for length",
                   "right on the same trials without tools"], by_class), "",
         "#### Hosted runs, RQ2: the other tools that were called", "",
         "For \"right + other\": the trials that called each other tool beside the task's tool "
         "(a trial with two other tools counts under both). For \"other only\": the trials by "
         "the set of tools they called. On solve the task's tool is the planner that fits the "
         "domain, so `numeric_planner` in a row of solve is the numeric planner called on a "
         "classical domain.", "",
         md_table(["model", "task", "class", "trials", "tools"], added)]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path)
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    frozen_counts, frozen_right = load_frozen(args.frozen_json)
    grades = load_grades(args.grades)
    roots = {}
    for item in args.root:
        letter, _, d = item.partition("=")
        if letter not in NAMES:
            halt(f"unknown run letter {letter!r}")
        roots[letter] = Path(d)
    track = domain_track()
    results = [analyse(l, roots[l], frozen_counts, frozen_right, grades, track)
               for l in ORDER if l in roots]
    md = render(results)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_rq2_classes.md").write_text(md)
    print(f"wrote {args.out_dir}/hosted_rq2_classes.md ({len(results)} runs)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
