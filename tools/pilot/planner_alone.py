#!/usr/bin/env python3
"""The planner alone on the pilot's 24 problems (roadmap item 4). Calls no model.

    python -m tools.pilot.planner_alone [--limit 300] [--only q13]

Classical problems go to `classic_planner`, numeric ones to `numeric_planner`, on the files as
the pilot shows them (comments removed), with the limits of item 1: 300 s, 8 GB of Java heap, two
calls at a time. Every plan is checked by the suite's validator. It runs on the machine on which
the pilot runs, because an LLM's planner calls run there. A problem with a record is skipped.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.pilot import problems as P

WORKER = Path(__file__).with_name("planner_worker.py")
TOOLS_REL = "external/pddl-copilot-5e4f9c0-acp/plugins"
TOOL = {"classical": "classic_planner", "numeric": "numeric_planner"}


def call(plugins: Path, plugin: str, args: list[str], env: dict, guard: float) -> dict:
    with tempfile.TemporaryDirectory(prefix="pilot-planner-") as td:
        out = Path(td) / "out.json"
        cmd = [str(plugins / plugin / ".venv/bin/python"), str(WORKER), *args[:4], str(plugins),
               str(out), *args[4:]]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=guard,
                               env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1",
                                        PDDL_TEMP_DIR=td, **env))
        except subprocess.TimeoutExpired:
            return {"status": "guard", "valid": None}
        return json.loads(out.read_text()) if out.exists() else \
            {"status": "worker died", "valid": None, "message": p.stderr[-800:]}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--heap", default="8g")
    ap.add_argument("--only", help="a problem id, for example q13")
    ap.add_argument("--track", choices=tuple(TOOL), help="one track only")
    a = ap.parse_args()
    root = P.main_checkout()
    plugins = root / TOOLS_REL
    path = root / "results" / "pilot-item4" / f"planner_alone_{a.limit}s.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    have = {json.loads(x)["id"] for x in path.read_text().splitlines()} if path.exists() else set()
    tracks = (a.track,) if a.track else tuple(TOOL)
    todo = [p for p in P.load(root, check=a.track is None, tracks=tracks)
            if p["id"] not in have and a.only in (None, p["id"])]
    env = {"PDDL_TIMEOUT": str(a.limit), "JAVA_TOOL_OPTIONS": f"-Xmx{a.heap}"}

    def one(p: dict) -> dict:
        with tempfile.TemporaryDirectory(prefix="pilot-files-") as td:
            dom, prob, plan = (str(Path(td) / n) for n in ("domain.pddl", "problem.pddl", "plan"))
            Path(dom).write_text(p["domain_text"])
            Path(prob).write_text(p["problem_text"])
            rec = call(plugins, "pddl-solver", ["solve", TOOL[p["track"]], dom, prob], env,
                       a.limit + 120)
            if rec.get("status") == "solved":
                Path(plan).write_text("\n".join(rec["plan"]) + "\n")
                rec["validator"] = call(plugins, "pddl-validator",
                                        ["validate", "-", dom, prob, plan], {}, 1800)
        return {"id": p["id"], "track": p["track"], "set": p["set"], "name": p["name"], **rec}

    with ThreadPoolExecutor(2) as ex, open(path, "a") as f:
        for rec in ex.map(one, todo):
            f.write(json.dumps(rec) + "\n")
            f.flush()
    rows = [json.loads(x) for x in path.read_text().splitlines()]
    print("id | set | problem | status | seconds | plan length | validator accepts")
    for r in sorted(rows, key=lambda r: r["id"]):
        print(" | ".join(str(x) for x in (
            r["id"], r["set"], r["name"], r["status"], r.get("solve_time", "-"),
            len(r["plan"]) if r.get("plan") else "-", (r.get("validator") or {}).get("valid", "-"))))
    print(f"solved {sum(r['status'] == 'solved' for r in rows)} of {len(rows)}; file {path}")


if __name__ == "__main__":
    main()
