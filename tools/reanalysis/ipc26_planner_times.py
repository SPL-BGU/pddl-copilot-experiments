#!/usr/bin/env python3
"""IPC 2026 numeric: the instances that the planner alone solves within each time.

    python3 tools/reanalysis/ipc26_planner_times.py [--numbers]

Post hoc count of a run made before the trials (2026-12-14). It reads the records of
the planner-only run of 2026-12-05 (`external/ipc2026-numeric/runs/solve.jsonl`, local
and not in git: the suite's numeric planner, ENHSP with greedy best-first search and the
additive heuristic, 120 s per instance, five instances at a time on the laptop). It keeps
the 13 sets of the paper (the satisficing sets; the three optimal sets are left out) and
counts the instances solved within each time that the planner reports. Halts unless the
run holds 260 instances of 13 sets, unless every record is either solved or at the limit,
and unless 99 are solved, the count of the paper. Calls no model and grades nothing.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from tools.reanalysis.gen_common import md_table, write_numbers  # noqa: E402

TAG = "IPC26-PLANNER-TIMES"
RUN = REPO / "external" / "ipc2026-numeric" / "runs" / "solve.jsonl"
OPTIMAL_SETS = {"onlycraft-opt", "rainbowttles-opt", "sailing-wind-opt"}
LIMITS = (1, 5, 10, 30, 60, 90, 120)


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--numbers", action="store_true", help="write the block into NUMBERS.md")
    args = ap.parse_args()
    rows = [json.loads(line) for line in RUN.read_text().splitlines() if line.strip()]
    rows = [r for r in rows if r["set"] not in OPTIMAL_SETS]
    if len(rows) != 260 or len({r["set"] for r in rows}) != 13:
        halt(f"expected 260 instances of 13 sets, got {len(rows)}")
    if {r["status"] for r in rows} - {"solved", "timeout"}:
        halt("a record is neither solved nor at the limit")
    if any(r["timeout"] != 120 for r in rows):
        halt("a record has another limit than 120 s")
    solved = [r for r in rows if r["status"] == "solved"]
    if len(solved) != 99:
        halt(f"expected 99 solved, got {len(solved)}")
    counts = [sum(1 for r in solved if r["solve_time"] <= t) for t in LIMITS]
    late = sorted((r for r in solved if r["solve_time"] > 60), key=lambda r: r["solve_time"])
    md = (
        "Post hoc count (2026-12-14) of the planner-only run of 2026-12-05, made before any model "
        "ran on this benchmark; nothing graded. 260 instances of the 13 sets of the paper; every "
        "record is solved or at the limit of 120 s. Times as the planner reports them.\n\n"
        "#### IPC 2026: instances that the planner alone solves within each time\n\n"
        + md_table(["within (s)"] + [str(t) for t in LIMITS],
                   [["instances solved"] + counts])
        + "\n\nSolved after 60 s: "
        + ", ".join(f"`{r['key']}` {r['solve_time']:.1f} s" for r in late) + ".\n"
    )
    print(md)
    if args.numbers:
        write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)


if __name__ == "__main__":
    main()
