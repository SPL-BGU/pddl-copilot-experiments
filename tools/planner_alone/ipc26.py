#!/usr/bin/env python3
"""IPC 2026 numeric: the planner alone, and the fixed pipeline, at stated limits.

    python -m tools.planner_alone.ipc26 solve  --out DIR --limit 300 [--only coins/]
    python -m tools.planner_alone.ipc26 grade  --out DIR
    python -m tools.planner_alone.ipc26 report --out DIR [DIR ...]

Roadmap item 1 (2026-12-16). Calls no model.

`solve` runs the suite's `numeric_planner` (ENHSP, greedy best-first search with the additive
heuristic) on the own files of the 260 instances: the 13 sets, without the three `-opt` sets.
Two calls at a time, 8 GB of Java heap. It can be stopped and started again: an instance with a
record is skipped, and a call during which the laptop slept is not recorded but made again.

`grade` is the rest of the fixed pipeline, the program with no LLM in it: the planner's result is
printed as a final answer in the answer format, read back by the harness's own extraction, and
checked by the suite's validator and by KCL VAL.

Data, tools and VAL are local and not in git, so they are looked up in the main checkout
(--root), also when this file runs from a worktree.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import median

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from tools.reanalysis.gen_common import md_table  # noqa: E402
from tools.reanalysis.ipc26_val_delivered import (  # noqa: E402
    ACCEPT, NO_FALLBACK_SETS, VAL_REL, VAL_SHA256, final_plan_lines, run_val)

WORKER = Path(__file__).with_name("worker.py")
OPTIMAL_SETS = {"onlycraft-opt", "rainbowttles-opt", "sailing-wind-opt"}
TOOLS_REL = "external/pddl-copilot-5e4f9c0-acp"
DATASET_REL = "external/ipc2026-numeric/dataset"
DECEMBER_REL = "external/ipc2026-numeric/runs/solve.jsonl"     # 120 s, five at a time, 2026-12-05
N = 260
NEAR = 0.8      # a solve time this close to the limit can fall on either side of it


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] \
        if path.exists() else []


def git_head(path: Path) -> str:
    return subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"], capture_output=True,
                          text=True, check=True).stdout.strip()


def swap_mb() -> float | None:
    """Swap in use, in MB (macOS). A rise during a call means that memory ran short."""
    p = subprocess.run(["sysctl", "-n", "vm.swapusage"], capture_output=True, text=True)
    m = re.search(r"used = ([\d.]+)M", p.stdout)
    return float(m.group(1)) if m else None


def instances(root: Path) -> list[dict]:
    out = []
    for folder in sorted((root / DATASET_REL).iterdir()):
        if folder.name in OPTIMAL_SETS or not (folder / "instances").is_dir():
            continue
        domains = sorted(folder.glob("domain*.pddl"))
        if len(domains) != 1:
            halt(f"{folder.name}: {len(domains)} domain files")
        for p in sorted((folder / "instances").glob("*.pddl")):
            out.append({"key": f"{folder.name}/{p.stem}", "set": folder.name,
                        "domain": str(domains[0]), "problem": str(p)})
    if len(out) != N or len({i["set"] for i in out}) != 13:
        halt(f"{len(out)} instances, {N} of 13 sets expected")
    return out


def call(mode: str, plugins: Path, inst: dict, *extra: str, env: dict | None = None,
         guard: float | None = None) -> dict:
    plugin = "pddl-solver" if mode == "solve" else "pddl-validator"
    with tempfile.TemporaryDirectory(prefix="planner-alone-") as td:
        out = Path(td) / "out.json"
        cmd = [str(plugins / plugin / ".venv/bin/python"), str(WORKER), mode, inst["domain"],
               inst["problem"], str(plugins), str(out), *extra]
        full = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PDDL_TEMP_DIR=td, **(env or {}))
        try:
            p = subprocess.run(cmd, env=full, capture_output=True, text=True, timeout=guard)
        except subprocess.TimeoutExpired:
            return {"status": "guard", "valid": None, "message": f"stopped after {guard} s"}
        if not out.exists():
            return {"status": "worker died", "valid": None, "message": p.stderr[-1500:]}
        return json.loads(out.read_text())


def cmd_solve(a) -> None:
    plugins = a.root / TOOLS_REL / "plugins"
    jar = next((plugins / "pddl-solver/.venv").glob("lib/*/site-packages/up_enhsp/ENHSP/enhsp.jar"))
    setup = {"limit_s": a.limit, "java_heap": a.heap, "at_once": a.workers, "worker_sha256": sha(WORKER),
             "tools_commit": git_head(a.root / TOOLS_REL), "enhsp_jar_sha256": sha(jar),
             "dataset_commit": git_head(a.root / DATASET_REL),
             "machine": platform.platform() + " " + platform.machine()}
    a.out.mkdir(parents=True, exist_ok=True)
    setup_file = a.out / "setup.json"
    if setup_file.exists() and json.loads(setup_file.read_text()) != setup:
        halt(f"{setup_file} was written under another setup; use another --out")
    setup_file.write_text(json.dumps(setup, indent=1) + "\n")

    path = a.out / "solve.jsonl"
    have = {r["key"] for r in read_jsonl(path)}
    jobs = [i for i in instances(a.root)
            if i["key"] not in have and i["key"].startswith(a.only or "")]
    print(f"{len(jobs)} to run, {len(have)} recorded, limit {a.limit} s, heap {a.heap}, "
          f"{a.workers} at once", flush=True)
    env = {"PDDL_TIMEOUT": str(a.limit), "JAVA_TOOL_OPTIONS": f"-Xmx{a.heap}",
           "PDDL_MAX_LOG_CHARS": "50000"}     # so that a Java memory error is never cut off

    def one(inst: dict) -> dict:
        for _ in range(3):
            load, swap = round(os.getloadavg()[0], 1), swap_mb()
            r = call("solve", plugins, inst, env=env)
            if r.get("slept_s", 0) < 2:
                break
            print(f"  {inst['key']}: the laptop slept {r['slept_s']} s; again", flush=True)
        else:
            halt(f"{inst['key']}: the laptop slept in three calls")
        return {"key": inst["key"], "set": inst["set"], "load_at_start": load,
                "swap_mb": [swap, swap_mb()],
                "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), **r}

    with ThreadPoolExecutor(a.workers) as ex, open(path, "a") as f:
        for n, rec in enumerate(ex.map(one, jobs), 1):
            f.write(json.dumps(rec) + "\n")
            f.flush()
            if n % 10 == 0 or n == len(jobs):
                print(f"  {n}/{len(jobs)} {time.strftime('%d %b %H:%M')}", flush=True)


def cmd_grade(a) -> None:
    plugins = a.root / TOOLS_REL / "plugins"
    val = a.root / VAL_REL
    if sha(val) != VAL_SHA256:
        halt(f"{val} is not the registered KCL VAL")
    val_cmd = (["arch", "-x86_64"] if platform.machine() == "arm64" else []) + [str(val)]
    by_key = {i["key"]: i for i in instances(a.root)}
    path = a.out / "grade.jsonl"
    have = {r["key"] for r in read_jsonl(path)}
    jobs = [r for r in read_jsonl(a.out / "solve.jsonl")
            if r["status"] == "solved" and r["key"] not in have]
    print(f"{len(jobs)} plans to grade, {len(have)} recorded", flush=True)

    def one(r: dict) -> dict:
        inst = by_key[r["key"]]
        lines = final_plan_lines("\n".join(r["plan"]))
        with tempfile.TemporaryDirectory(prefix="planner-alone-") as td:
            plan = Path(td) / "answer.plan"
            plan.write_text("\n".join(lines) + "\n")
            tool = call("validate", plugins, inst, str(plan), guard=3600)
        rec = {"key": r["key"], "set": r["set"], "plan_len": len(r["plan"]),
               "answer_keeps_plan": lines == [" ".join(x.split()).lower() for x in r["plan"]],
               "tool": tool}
        if r["set"] not in NO_FALLBACK_SETS:
            rec["val"] = run_val(val_cmd, Path(inst["domain"]).read_text(),
                                 Path(inst["problem"]).read_text(), lines)
        return rec

    with ThreadPoolExecutor(a.workers) as ex, open(path, "a") as f:
        for rec in ex.map(one, jobs):
            f.write(json.dumps(rec) + "\n")
            f.flush()


def within(r: dict | None, limit: float) -> bool:
    return bool(r) and r["status"] == "solved" and r["solve_time"] <= limit


def cmd_report(a) -> None:
    december = {r["key"]: r for r in read_jsonl(a.root / DECEMBER_REL)
                if r["set"] not in OPTIMAL_SETS}
    keys = [i["key"] for i in instances(a.root)]
    runs = []
    for out in a.out:
        setup = json.loads((out / "setup.json").read_text())
        rows = {r["key"]: r for r in read_jsonl(out / "solve.jsonl")}
        if set(rows) - set(keys) or (len(rows) != N and not a.partial):
            halt(f"{out}: {len(rows)} records, {N} expected")
        grades = {r["key"]: r for r in read_jsonl(out / "grade.jsonl")}
        runs.append((setup, rows, grades))

    for setup, rows, grades in runs:
        limit = setup["limit_s"]
        print(f"\n### Limit {limit} s, heap {setup['java_heap']}, {setup['at_once']} at once"
              f" ({len(rows)} instances)\n")
        table = []
        for s in sorted({k.split("/")[0] for k in keys}) + ["all"]:
            ks = [k for k in keys if k in rows and s in ("all", k.split("/")[0])]
            solved = [rows[k] for k in ks if rows[k]["status"] == "solved"]
            g = [grades[r["key"]] for r in solved if r["key"] in grades]
            stops = [rows[k]["status"] for k in ks]
            other = len(ks) - sum(stops.count(x) for x in ("solved", "time", "memory"))
            lens = sorted(len(r["plan"]) for r in solved)
            table.append([
                s, len(ks), sum(within(december.get(k), 120) for k in ks), len(solved),
                stops.count("time"), stops.count("memory"), other,
                sum(x["answer_keeps_plan"] and x["tool"]["valid"] is True for x in g),
                sum(x.get("val", {}).get("verdict") == ACCEPT for x in g),
                f"{lens[0]} / {median(lens):g} / {lens[-1]}" if lens else "-"])
        print(md_table(["set", "n", "December, 120 s", "solved", "time limit", "memory limit",
                        "other", "pipeline right", "VAL accepts", "plan length min/med/max"],
                       table))
        steps = [t for t in (10, 60, 120, 300, 600, 1200, 1800) if t <= limit]
        print("\nSolved within: " + ", ".join(
            f"{t} s {sum(within(r, t) for r in rows.values())}" for t in steps))
        for k, r in rows.items():
            if r["status"] not in ("solved", "time", "memory"):
                print(f"- other: {k}: {r['status']} {r.get('message', '')[-200:]!r}")
        for k, x in grades.items():
            if not x["answer_keeps_plan"] or x["tool"]["valid"] is not True \
                    or x.get("val", {}).get("verdict") not in (None, ACCEPT):
                print(f"- grade: {k}: keeps plan {x['answer_keeps_plan']}, tool {x['tool']}, "
                      f"VAL {x.get('val')}")
        slow = sorted(grades.values(), key=lambda x: -x["tool"].get("seconds", 0))[:3]
        print("Slowest validations: " + ", ".join(
            f"{x['key']} {x['tool'].get('seconds')} s for {x['plan_len']} actions" for x in slow))
        lost = [k for k in rows if within(december.get(k), 120) and not within(rows[k], 120)]
        new = [k for k in rows if within(rows[k], 120) and not within(december.get(k), 120)]
        print(f"Against December within 120 s: newly solved {new or 'none'}; "
              f"not solved now {lost or 'none'}")

    if len(runs) == 2:
        limit = min(r[0]["limit_s"] for r in runs)
        one, two = runs[0][1], runs[1][1]
        both = [k for k in keys if k in one and k in two]
        diff = [k for k in both if within(one[k], limit) != within(two[k], limit)]
        print(f"\n### Borderline at {limit} s: {len(diff)} of {len(both)}\n")
        for k in diff:
            print(f"- {k}: " + " / ".join(f"{r[k]['status']} {r[k].get('solve_time', '')}"
                                          for r in (one, two)))
        near = [k for k in both if any(r[k]["status"] == "solved"
                                       and NEAR * limit < r[k]["solve_time"] <= limit / NEAR
                                       for r in (one, two))]
        print(f"\nSolved within {round((1 - NEAR) * 100)}% of the limit in a run: "
              + (", ".join(f"{k} ({one[k].get('solve_time', '-')} / "
                           f"{two[k].get('solve_time', '-')} s)" for k in near) or "none"))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    main_checkout = Path(subprocess.run(
        ["git", "-C", str(REPO), "rev-parse", "--path-format=absolute", "--git-common-dir"],
        capture_output=True, text=True, check=True).stdout.strip()).parent
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("solve", "grade", "report"):
        p = sub.add_parser(name)
        p.add_argument("--root", type=Path, default=main_checkout)
        p.add_argument("--out", type=Path, required=True, nargs="+" if name == "report" else None)
        if name != "report":
            p.add_argument("--workers", type=int, default=2)
        if name == "solve":
            p.add_argument("--limit", type=int, required=True, help="seconds per call")
            p.add_argument("--heap", default="8g")
            p.add_argument("--only", help="key prefix, for example coins/pfile01")
        if name == "report":
            p.add_argument("--partial", action="store_true", help="also report an unfinished run")
    a = ap.parse_args()
    {"solve": cmd_solve, "grade": cmd_grade, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    main()
