#!/usr/bin/env python3
"""The planner alone on the benchmark's 410 problems, as it runs inside a trial. Calls no LLM.

    python -m tools.benchmark.planner_alone run    --tools-commit C --repeat 1 [--limit K]
    python -m tools.benchmark.planner_alone report --tools-commit C

Run it on the machine of the trials, once for each repeat (1 and 2): the planner has a time limit,
so its count depends on the machine. As in a trial: classical problems go to `classic_planner` with
its default strategy and numeric ones to `numeric_planner`, on the same files, 300 s, 8 GB, one
planner at a time under the same lock. The tools' validator checks every plan. The rows carry the
setup, and a repeat halts before it mixes two. A problem that has a row is not run again.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from tools.pilot.planner_alone import TOOL, call
from tools.pilot.problems import main_checkout
from tools.trials import records as REC
from tools.trials import run as RUN
from tools.trials import settings as S
from tools.trials import toolbox as T


def rows_path(root: Path, commit: str, repeat: int) -> Path:
    return root / "results" / "planner-alone" / f"benchmark_{commit[:7]}_run{repeat}.jsonl"


def run(root: Path, commit: str, repeat: int, limit: int | None) -> None:
    plugins, path = T.check(root, commit), rows_path(root, commit, repeat)
    path.parent.mkdir(parents=True, exist_ok=True)
    RUN.drop_cut_line(path)
    before = RUN.read_rows(path)
    stamped = {k: v for k, v in REC.stamp(T._git(T.tools_dir(root, commit), "rev-parse", "HEAD"),
                                          plugins, {}).items() if k not in ("llm_sha256", "runner_sha256")}
    for k, v in stamped.items():
        if {r[k] for r in before} - {v}:
            raise SystemExit(f"HALT: {path} holds rows with another {k}")
    env, done = RUN.tool_env(S.BY_NAME["T"], path.parent), {r["id"] for r in before}
    todo = [p for p in RUN.problems(root, RUN.GENERATION, "benchmark") if p["id"] not in done][:limit]
    for k, p in enumerate(todo, 1):
        RUN.keep_files(p)
        started = REC.now()
        with T.PlannerLock():
            rec = call(plugins, "pddl-solver", ["solve", TOOL[p["track"]], p["domain_path"],
                                                p["problem_path"]], env, RUN.PLANNER_LIMIT_S + 120)
        valid = None
        if rec.get("plan"):
            plan = path.parent / f"last_plan_run{repeat}"
            plan.write_text("\n".join(rec["plan"]) + "\n")
            valid = call(plugins, "pddl-validator", ["validate", "-", p["domain_path"],
                                                     p["problem_path"], str(plan)], {}, 1800).get("valid")
        row = {x: p[x] for x in ("id", "track", "set", "size", "problem_sha256")} | \
            {"repeat": repeat, "started_at_utc": started, **stamped, **rec, "valid": valid}
        with open(path, "a") as f:
            f.write(json.dumps(row) + "\n")
        print(f"  {k}/{len(todo)} {p['id']}: {rec.get('status')} {rec.get('wall_s', '')} s, valid={valid}",
              flush=True)


def report(root: Path, commit: str) -> None:
    runs = {r: RUN.read_rows(rows_path(root, commit, r)) for r in (1, 2)}
    print("run | track or size | rows | solved | other endings")
    for k, rows in runs.items():
        for g in ("small", "medium", "large", None):
            mine = [r for r in rows if r["size"] == g]
            if mine:
                rest = Counter(r["status"] for r in mine if r["valid"] is not True)
                print(f"{k} | {g or 'numeric'} | {len(mine)} | {sum(r['valid'] is True for r in mine)} | {dict(rest)}")
    solved = [{r["id"] for r in rows if r["valid"] is True} for rows in runs.values()]
    both = {r["id"] for r in runs[1]} & {r["id"] for r in runs[2]}
    if both:
        print("solved in one run only:", sorted((solved[0] ^ solved[1]) & both) or "none")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("run", "report"))
    ap.add_argument("--tools-commit", required=True)
    ap.add_argument("--repeat", type=int, choices=(1, 2), default=1)
    ap.add_argument("--limit", type=int)
    a = ap.parse_args()
    root = main_checkout()
    if a.command == "run":
        run(root, a.tools_commit, a.repeat, a.limit)
    report(root, a.tools_commit)


if __name__ == "__main__":
    main()
