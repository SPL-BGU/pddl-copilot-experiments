#!/usr/bin/env python3
"""The runner of roadmap item 10: plan generation and the three validation tasks.

    python -m tools.trials.run setup   --tools-commit C
    python -m tools.trials.run dry-run --tools-commit C
    python -m tools.trials.run live    --tools-commit C --llm L --setting S --sample 1
                                       --max-requests N [--limit K] [--only q13]
                                       [--task TASK] [--items check|benchmark]
    python -m tools.trials.run report  --tools-commit C [--sample 1]

A run states its setup: the tools commit, the LLM, the setting, the sample. Answers go to
`results/trials/<tools commit>/sample<N>/<LLM>_<setting>/` for the pilot's problems, all others to
`.../sample<N>/<items>/<task>/<LLM>_<setting>/`, so answers under different tools never share a folder.
The gateway's details are read from a private file (`gateway.py`); the rows hold neither its
address nor the key. A run can be stopped and started again: a problem
that has a row is not asked again. A request that fails for a reason outside the trial (the
network, a rate limit, a server error) leaves no row, and the problem is asked again; a request
that the gateway refuses as it stands (the conversation no longer fits the LLM's window) ends
the trial, with a row. Pilot answers are never part of a result.

By default a task asks problems that are not in the benchmark: plan generation (`generation.py`)
the pilot's 24, the validation tasks (`validation.py`) the 50 check items. With `--items benchmark`
it asks the benchmark's own, and a live run then reads answers that belong to the experiment: not
before the freeze.
A setting with tools runs one trial at a time, so at most one planner runs for one LLM. Planner: 300 s and 8 GB of Java heap, as in items 1 and 4.
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import subprocess
import time
from collections import Counter
from pathlib import Path

from tools.pilot import problems as P
from tools.trials import gateway as G
from tools.trials import generation as GEN
from tools.trials import settings as S
from tools.trials import toolbox as T
from tools.trials import validation as V
from tools.trials.grade import Grader

FILES = Path("/tmp/pddl-tasks")          # what the message names: neutral, one folder a problem
PLANNER_LIMIT_S, JAVA_HEAP = 300, "8g"
AT_ONCE_WITHOUT_TOOLS = 4
GENERATION = "plan-generation"
TASKS = (GENERATION, *V.TASKS)


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def problems(root: Path, task: str = GENERATION, items: str = "check") -> list[dict]:
    """The items of a task, with their files written where the message says they are."""
    out = GEN.items(root, items) if task == GENERATION else V.items(task, root, items)
    for p in out:
        folder = FILES / p.get("folder", p["id"])
        folder.mkdir(parents=True, exist_ok=True)
        for part in ("domain", "problem", "plan"):
            if f"{part}_text" not in p:
                continue
            path = folder / ("plan.solution" if part == "plan" else f"{part}.pddl")
            if not path.exists() or path.read_text() != p[f"{part}_text"]:
                path.write_text(p[f"{part}_text"])
            p[f"{part}_path"] = str(path)
    return out


def messages(task: str, setting: S.Setting, p: dict) -> tuple[str, str]:
    if task != GENERATION:
        return V.messages(setting, p)
    return S.messages(setting, p["domain_text"], p["problem_text"], p["domain_path"],
                      p["problem_path"])


def cell_dir(root: Path, commit: str, sample: int, llm: str, setting: S.Setting,
             task: str = GENERATION, items: str = "check") -> Path:
    base = root / "results" / "trials" / commit[:7] / f"sample{sample}"
    pilot = task == GENERATION and items == "check"
    return (base if pilot else base / items / task) / f"{llm}_{setting.folder}"


def read_rows(path: Path) -> list[dict]:
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()] if path.exists() else []


def tool_env(setting: S.Setting, plans: Path) -> dict:
    env = {"PDDL_TIMEOUT": str(PLANNER_LIMIT_S), "JAVA_TOOL_OPTIONS": f"-Xmx{JAVA_HEAP}"}
    if setting.by_reference:
        plans.mkdir(parents=True, exist_ok=True)
        env.update(PDDL_PLAN_BY_REFERENCE="1", PDDL_PLAN_DIR=str(plans))
    return env


async def run_cell(root: Path, plugins: Path, commit: str, llm_name: str, llm: dict, client,
                   setting: S.Setting, sample: int, todo: list[dict], max_requests: int,
                   toolbox=None, task: str = GENERATION, items: str = "check") -> dict:
    """Ask every problem of `todo` once; a row a problem, written as soon as it is graded."""
    out = cell_dir(root, commit, sample, llm_name, setting, task, items)
    out.mkdir(parents=True, exist_ok=True)
    rows_path, plans = out / "trials.jsonl", out / "plans"
    before = read_rows(rows_path)
    asks = {p["id"]: messages(task, setting, p) for p in todo}
    if {r["system_sha256"] for r in before} - {sha(system) for system, _ in asks.values()} and asks:
        raise SystemExit(f"HALT: {out} holds answers to another system message; a changed "
                         "sentence is another setting and needs a name of its own")
    if any(r["user_sha256"] != sha(asks[r["id"]][1]) for r in before if r["id"] in asks):
        raise SystemExit(f"HALT: {out} holds answers to another user message; the task's sentence, "
                         "an item or a path has changed since")
    done = {r["id"] for r in before}
    todo = [p for p in todo if p["id"] not in done]
    (out / "setup.json").write_text(json.dumps({
        "tools_commit": T._git(T.tools_dir(root, commit), "rev-parse", "HEAD"),
        "runner_commit": T._git(P.REPO, "rev-parse", "HEAD"),
        "task": task, "items": "pilot" if task == GENERATION and items == "check" else items,
        "llm": llm_name, "max_tokens": llm["max_tokens"],
        "extra_body": llm.get("extra_body") or {},
        "setting": vars(setting), "sample": sample, "max_turns": G.MAX_TURNS,
        "planner_limit_s": PLANNER_LIMIT_S, "java_heap": JAVA_HEAP,
        "written_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}, indent=1) + "\n")
    grade_of = Grader(root, plugins, out / "graded-plans").grade if task == GENERATION else V.grade
    own_toolbox = None
    if setting.tools and toolbox is None:
        own_toolbox = toolbox = await T.Toolbox().connect(plugins, tool_env(setting, plans))
    used, held = 0, []
    lock, gate = asyncio.Lock(), asyncio.Semaphore(1 if setting.tools else AT_ONCE_WITHOUT_TOOLS)

    async def one(p: dict):
        nonlocal used
        async with gate:
            async with lock:
                if used + G.MAX_TURNS > max_requests:     # a trial may need this many
                    held.append(p["id"])
                    return
                used += G.MAX_TURNS
            system, user = asks[p["id"]]
            try:
                trial = await G.converse(client, llm, system, user,
                                         toolbox if setting.tools else None)
            except Exception as e:  # noqa: BLE001  a failed request leaves no row: asked again
                async with lock:
                    used -= G.MAX_TURNS
                    held.append(p["id"])
                print(f"  {p['id']}: request failed, no row: {type(e).__name__} "
                  f"{getattr(e, 'status_code', '')}", flush=True)
                return
            grade = await asyncio.to_thread(grade_of, p, trial,
                                            plans if setting.by_reference else None)
            row = {**{k: v for k, v in p.items() if not k.endswith(("_text", "_path"))},
                   "task": task, "llm": llm_name, "setting": setting.name, "sample": sample,
                   "system_sha256": sha(system), "user_sha256": sha(user), **grade, **trial}
            async with lock:
                used += trial["n_requests"] - G.MAX_TURNS
                with open(rows_path, "a") as f:
                    f.write(json.dumps(row) + "\n")
            print(f"  {p['id']} {setting.name}: right={grade.get('right', grade.get('delivered_valid'))} "
                  f"requests={trial['n_requests']} ending={trial['ending']}", flush=True)

    try:
        await asyncio.gather(*(one(p) for p in todo))
    finally:
        if own_toolbox is not None:
            await own_toolbox.close()
    return {"asked": len(todo) - len(held), "held": held, "requests": used,
            "rows": len(read_rows(rows_path))}


def report(root: Path, commit: str, sample: int) -> None:
    base = root / "results" / "trials" / commit[:7] / f"sample{sample}"
    print(f"tools {commit[:7]}, sample {sample}. Pilot answers are never part of a result.\n")
    print("LLM | setting | rows | valid | planner called | valid planner plan | of those not "
          "delivered | LLM validated | answers read from a file | cut | too long | requests | "
          "output tokens")
    for cell in sorted(base.glob("*_*")):
        rows = read_rows(cell / "trials.jsonl")
        if not rows:
            continue
        n = Counter()
        for r in rows:
            n["valid"] += r["delivered_valid"] is True
            n["called"] += r["planner_called"]
            n["tool valid"] += r["planner_plan_valid"] is True
            n["lost"] += r["planner_plan_valid"] is True and r["delivered_valid"] is not True
            n["validated"] += r["llm_validated"]
            n["file"] += r["delivered_from"] == "file"
            n["cut"] += r["ending"] in ("cut", "turns")
            n["too long"] += r["ending"] in ("too_long", "refused")
            n["requests"] += r["n_requests"]
            n["out"] += r["output_tokens"]
        print(" | ".join(str(x) for x in (
            rows[0]["llm"], rows[0]["setting"], len(rows), n["valid"], n["called"],
            n["tool valid"], n["lost"], n["validated"], n["file"], n["cut"], n["too long"],
            n["requests"],
            n["out"])))
    solved = [read_rows(f) for f in sorted((base / "benchmark" / GENERATION).glob("*_*/trials.jsonl"))]
    if any(solved):
        print("\nplan generation, the benchmark\n" + GEN.HEAD)
        for rows in filter(None, solved):
            print("\n".join(GEN.report_lines(rows)))
    checks = [read_rows(f) for items in ("check", "benchmark") for task in V.TASKS
              for f in sorted((base / items / task).glob("*_*/trials.jsonl"))]
    if any(checks):
        print("\n" + V.HEAD)
        for rows in filter(None, checks):
            print("\n".join(V.report_lines(rows)))


def dry_run(root: Path, commit: str) -> None:
    plugins = T.check(root, commit)
    probs = problems(root)
    print(f"tools at {commit[:7]}: {plugins}\n{len(probs)} problems; files under {FILES}")
    for s in S.SETTINGS:
        system, user = S.messages(s, probs[0]["domain_text"], probs[0]["problem_text"],
                                  probs[0]["domain_path"], probs[0]["problem_path"])
        print(f"  {s.name:8} tools={s.tools!s:5} system message {sha(system)[:12]}: {system}")
    try:
        asked = problems(root, GENERATION, "benchmark")
        chars = [len(messages(GENERATION, S.BY_NAME["N"], p)[1]) for p in asked]
        print(f"{GENERATION}, benchmark: {len(asked)} problems; the user message has "
              f"{sum(chars) // len(chars):,} characters on average, {max(chars):,} at most")
    except (SystemExit, OSError):
        print(f"{GENERATION}, benchmark: not built on this machine")
    for task in V.TASKS:
        print(f"{task}: {V.TASKS[task][2]} {V.ANSWER}")
        for items in ("check", "benchmark"):
            try:
                asked = problems(root, task, items)
            except (SystemExit, OSError):
                print(f"  {items}: not built on this machine")
                continue
            chars = [len(V.messages(S.BY_NAME["N"], p)[1]) for p in asked]
            print(f"  {items}: {len(asked)} items, {sum(p['truth'] for p in asked)} of them valid; "
                  f"the user message has {sum(chars) // len(chars):,} characters on average, "
                  f"{max(chars):,} at most")
    print(f"one trial is at most {G.MAX_TURNS} requests; one setting of one LLM is "
          "a trial an item. Nothing was sent.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("setup", "dry-run", "live", "report"))
    ap.add_argument("--tools-commit", required=True, help="at least 7 characters")
    ap.add_argument("--llm")
    ap.add_argument("--setting", choices=tuple(S.BY_NAME))
    ap.add_argument("--task", choices=TASKS, default=GENERATION)
    ap.add_argument("--items", choices=("check", "benchmark"), default="check",
                    help="the benchmark's only after the freeze")
    ap.add_argument("--sample", type=int, default=1)
    ap.add_argument("--max-requests", type=int)
    ap.add_argument("--limit", type=int, help="the first K problems only")
    ap.add_argument("--only", help="one problem id")
    a = ap.parse_args()
    root = P.main_checkout()
    if a.command == "setup":
        print(f"tools ready: {T.setup(root, a.tools_commit)}")
    elif a.command == "dry-run":
        dry_run(root, a.tools_commit)
    elif a.command == "report":
        report(root, a.tools_commit, a.sample)
    else:
        if not (a.llm and a.setting and a.max_requests):
            ap.error("live needs --llm, --setting and --max-requests")
        if a.task != GENERATION and a.setting not in S.CORE:
            ap.error(f"{a.setting} is a setting of plan generation only")
        cfg = G.load_config()
        if a.llm not in cfg["llms"]:
            ap.error(f"the gateway file has no LLM named {a.llm}")
        plugins = T.check(root, a.tools_commit)
        todo = [p for p in problems(root, a.task, a.items) if a.only in (None, p["id"])][:a.limit]
        res = asyncio.run(run_cell(root, plugins, a.tools_commit, a.llm, cfg["llms"][a.llm],
                                   G.client_of(cfg), S.BY_NAME[a.setting], a.sample, todo,
                                   a.max_requests, task=a.task, items=a.items))
        print(json.dumps(res))
        if res["held"]:
            print(f"not asked ({len(res['held'])}): the request stop or a failed request. "
                  "Start the same command again to ask them.")


if __name__ == "__main__":
    main()
