#!/usr/bin/env python3
"""Hosted runs: requests that an arm sends more than once, and how their grades differ.

    python -m tools.reanalysis.hosted_repeated_requests \
        --results <main checkout>/results \
        --grades FILE [--grades FILE ...] [--numbers]

Post hoc and descriptive (Omer, 2026-12-14, after a review of the draft); not registered;
nothing is graded again. Every trial of the hosted runs was sampled once. Two tasks still
send some requests more than once inside an arm:

  plan validation   the valid plan of a problem is shown five times (labels v1 to v5).
                    In 99 of the 100 problems the five plans are the same file; in one
                    problem four are the same and one differs.
  domain checking   the valid domain is shown once with each of its five problems, and
                    the request holds the domain only.

So an arm holds 360 groups of identical requests, 300 on plan validation (297 of five
trials, 3 of four) and 60 on domain checking (of five), 1,797 trials in all. Each trial
of a group was sent and answered separately. This is the only measure of the change from
one run to the next that the hosted runs hold. It covers valid items of two tasks; plan
generation, problem checking and plan simulation repeat no request.

Two requests are the same when the sha256 of the body of the first request of the trial
is the same (`request_body_sha256` in `trial_meta.jsonl`). In the arm with tools the
later requests of a trial depend on what the model did, so there a group is a set of
trials that start from the same request.

For each model, arm and task the script reports:

  groups, split      the groups, and those whose trials are not all graded the same;
  runs               the copies read as five runs: run i holds the trials with label vi
                     (plan validation, 300 trials) or with problem p0i (domain checking,
                     60 trials); the lowest and the highest share of right answers among
                     the five runs, and the difference between them in points.

Grades are the registered ones, exported per trial from the frozen code (the files that
`hosted_token_consumption.py` reads). The script halts unless every arm has 4,560 graded
trials, the groups have the sizes above, and every trial of a group has its own response.
Each model is its own corpus: nothing is pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_token_consumption import ARMS, ARM_WORDS, NAMES, load_grades

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-REPEATED-REQUESTS"
# The paper's order of the ten models, by run letter.
ORDER = ("A", "C", "D", "E", "B", "I", "J", "K", "H", "N")
TASKS = ("validate_plan", "validate_domain")
GROUPS = {"validate_plan": {5: 297, 4: 3}, "validate_domain": {5: 60}}
RUN_TRIALS = {"validate_plan": 300, "validate_domain": 60}
RUNS = {"validate_plan": ("v1", "v2", "v3", "v4", "v5"),
        "validate_domain": ("p01", "p02", "p03", "p04", "p05")}
HEADING = "#### Hosted runs: identical requests inside an arm and the spread of their grades"


def halt(msg: str) -> None:
    raise SystemExit(f"HALT: {msg}")


def arm_folder(results: Path, model_id: str, arm: str) -> Path:
    """The one folder of a model's arm under results/hosted-*."""
    hits = [p for p in results.glob(f"hosted-*/*_{arm}")
            if p.is_dir() and "pilot" not in p.parent.name
            and p.name in (f"{model_id}_{arm}", f"{model_id}-hosted_{arm}")]
    if len(hits) != 1:
        halt(f"{model_id}, {arm}: {len(hits)} run folders, expected 1")
    return hits[0]


def read_first_requests(folder: Path) -> dict:
    """(task, domain, problem, plan label, version) -> (hash of the first request, id of
    its response). The first record of a trial is kept."""
    out = {}
    with (folder / "trial_meta.jsonl").open() as fh:
        for line in fh:
            m = json.loads(line)
            k = m["key"]
            key = (k[1], k[2], k[3], k[4], int(k[5]))
            if key in out or not m.get("turns"):
                continue
            t = m["turns"][0]
            out[key] = (t.get("request_body_sha256"), t.get("response_id") or t.get("request_id"))
    return out


def run_of(task: str, key: tuple) -> str | None:
    """The run a trial belongs to when the copies are read as five runs."""
    label = key[3] if task == "validate_plan" else key[2]
    return label if label in RUNS[task] else None


def analyse(first: dict, grades: dict, who: str) -> dict:
    """task -> counts, for one arm of one model."""
    if len(grades) != 4560:
        halt(f"{who}: {len(grades)} graded trials, expected 4,560")
    groups = defaultdict(list)
    for key, right in grades.items():
        if key not in first:
            halt(f"{who}: a graded trial has no request record: {key}")
        h, rid = first[key]
        if not h or not rid:
            halt(f"{who}: a trial has no request hash or no response id: {key}")
        groups[(key[0], h)].append((key, right, rid))
    out = {}
    repeated = {g: v for g, v in groups.items() if len(v) > 1}
    if {g[0] for g in repeated} - set(TASKS):
        halt(f"{who}: a request is repeated outside plan validation and domain checking")
    for task in TASKS:
        mine = [v for g, v in repeated.items() if g[0] == task]
        sizes = defaultdict(int)
        for v in mine:
            sizes[len(v)] += 1
            if len({rid for _, _, rid in v}) != len(v):
                halt(f"{who}, {task}: two trials of a group share a response")
        if dict(sizes) != GROUPS[task]:
            halt(f"{who}, {task}: groups of sizes {dict(sizes)}, expected {GROUPS[task]}")
        split = sum(len({r for _, r, _ in v}) > 1 for v in mine)
        runs = {r: [0, 0] for r in RUNS[task]}
        for key, right in grades.items():
            r = run_of(task, key) if key[0] == task else None
            if r is not None:
                runs[r][0] += 1
                runs[r][1] += bool(right)
        if any(n != RUN_TRIALS[task] for n, _ in runs.values()):
            halt(f"{who}, {task}: a run does not hold {RUN_TRIALS[task]} trials")
        shares = [100.0 * k / n for n, k in runs.values()]
        out[task] = {"groups": len(mine), "split": split,
                     "trials": sum(len(v) for v in mine),
                     "low": min(shares), "high": max(shares),
                     "range": max(shares) - min(shares)}
    return out


def collect(results: Path, grade_files: list[Path], model_ids: dict) -> list[dict]:
    grades = load_grades(grade_files)
    rows = []
    for letter in ORDER:
        if letter not in grades:
            halt(f"no grades for run {letter} ({NAMES[letter]})")
        for arm in ARMS:
            folder = arm_folder(results, model_ids[letter], arm)
            res = analyse(read_first_requests(folder), grades[letter][arm],
                          f"{NAMES[letter]}, {ARM_WORDS[arm]}")
            for task in TASKS:
                rows.append({"model": NAMES[letter], "arm": ARM_WORDS[arm], "task": task,
                             **res[task]})
    return rows


def render(rows: list[dict]) -> str:
    head = ("*Generated by `tools/reanalysis/hosted_repeated_requests.py`. Post hoc and "
            "descriptive (Omer, 2026-12-14); not registered; nothing is graded again. The "
            "grades are the registered ones. A group is a set of trials of one arm whose "
            "first request is the same, byte for byte; each trial of a group was sent and "
            "answered separately. Per arm: 300 groups on plan validation (the valid plan of a "
            "problem shown five times; 297 groups of five trials and 3 of four) and 60 on "
            "domain checking (the valid domain shown with each of its five problems). "
            "\"Split\": groups whose trials are not all graded the same. \"Runs\": the copies "
            "read as five runs (plan validation: the trials labelled v1 to v5, 300 each; "
            "domain checking: the valid-domain trials of p01 to p05, 60 each), with the "
            "lowest and the highest share of right answers among the five and their "
            "difference in points. Valid items of two tasks only: plan generation, problem "
            "checking and plan simulation repeat no request. In the arm with tools a group "
            "starts from the same request and the later requests depend on the model. Each "
            "model is its own corpus.*")
    table = md_table(
        ["model", "arm", "task", "groups", "split", "trials in the groups",
         "lowest run (%)", "highest run (%)", "range over the five runs (points)"],
        [[r["model"], r["arm"], r["task"], r["groups"], r["split"], f"{r['trials']:,}",
          f"{r['low']:.1f}", f"{r['high']:.1f}", f"{r['range']:.1f}"] for r in rows])
    return head + "\n\n" + HEADING + "\n\n" + table


# The identifier in the name of a run's folders, by run letter.
MODEL_IDS = {"A": "gpt-6.2-sol", "C": "gemini-3.1-pro-preview", "D": "claude-haiku-5-5",
             "E": "claude-sonnet-5-5", "B": "qwen3.6-35b-a3b", "I": "qwen3.5-35b-a3b",
             "J": "qwen3.5-122b-a10b", "K": "qwen3-5-397b-a17b", "H": "qwen3.6-27b",
             "N": "nemotron-3-nano-30b-a3b"}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", required=True, type=Path,
                    help="the results folder that holds the hosted-* runs")
    ap.add_argument("--grades", action="append", required=True, type=Path,
                    help="per-trial grades exported from the frozen code (repeatable)")
    ap.add_argument("--numbers", action="store_true", help="write the block into NUMBERS.md")
    args = ap.parse_args(argv)
    md = render(collect(args.results, args.grades, MODEL_IDS))
    print(md)
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
