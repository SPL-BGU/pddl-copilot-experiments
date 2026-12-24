#!/usr/bin/env python3
"""Validation items for a check run, none of them in the benchmark (roadmap item 10).

    python -m tools.benchmark.check_items write [--tools-commit C]   # once; needs VAL
    python -m tools.benchmark.check_items report

A check run tests the runner, the messages and the grading before the analysis is frozen, so it
must not ask the benchmark's items. These are made by the benchmark's builder, under its rule that
two programs agree on every item, from ten of the pilot's 24 problems, one of each set. The plans
are the planner's own from the pilot; sailing-wind-opt has none, because the planner found none.
Domain items come only from the four domains that the benchmark does not hold.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from tools.benchmark import validation as B
from tools.benchmark.classical import without_stray_types
from tools.pilot import problems as P

HERE = Path(__file__).parent
MANIFEST = HERE / "manifest_check.json"
PLANS = HERE / "check_plans.json"
PROBLEMS = ("q01", "q05", "q08", "q10", "q14", "q17", "q21", "q22", "q23", "q24")
PLANNER_ALONE = Path("results/pilot-item4/planner_alone_300s.jsonl")


def base(root: Path) -> list[dict]:
    """The ten problems. The two programs would rightly refuse the types that the source writes in
    blocksworld, whose domain declares none; they are removed, as in the benchmark."""
    return [{"id": p["id"], "track": p["track"], "group": p["set"], "domain": p["domain_text"],
             "problem": without_stray_types(p["set"], p["problem_text"])}
            for p in P.load(root) if p["id"] in PROBLEMS]


def load(root: Path | None = None) -> list[dict]:
    """Every check item with its texts, as `validation.load` gives the benchmark's."""
    root = root or P.main_checkout()
    return B.with_texts(json.loads(MANIFEST.read_text()), json.loads(PLANS.read_text()),
                        {x["id"]: (x["domain"], x["problem"]) for x in base(root)})


def write(root: Path, commit: str) -> None:
    if MANIFEST.exists():
        raise SystemExit("HALT: the manifest exists; the items are fixed")
    found = {r["id"]: r["plan"] for r in map(json.loads, (root / PLANNER_ALONE).read_text().splitlines())
             if r["status"] == "solved"}
    man, plans = B.make(root, commit, [{**x, "plan": found.get(x["id"]), "plan_by": "planner"}
                                       for x in base(root)], domains=P.SMALL)
    held = {i["sha256"] for i in json.loads(B.MANIFEST.read_text())["items"]}
    if twice := [i["id"] for i in man["items"] if i["sha256"] in held]:
        raise SystemExit(f"HALT: also in the benchmark: {twice}")
    MANIFEST.write_text(json.dumps(man, indent=1) + "\n")
    PLANS.write_text(json.dumps(plans, indent=0) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("write", "report"))
    ap.add_argument("--tools-commit", default="d585ddb")
    a = ap.parse_args()
    if a.command == "write":
        write(P.main_checkout(), a.tools_commit)
    B.report(MANIFEST)


if __name__ == "__main__":
    main()
