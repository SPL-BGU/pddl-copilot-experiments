#!/usr/bin/env python3
"""Post hoc: what the planner was given in the IPC 2026 trials where it returned a valid plan.

    python -m tools.reanalysis.ipc26_planner_inputs --root DIR --manifest FILE --dataset DIR \
        [--out-dir DIR] [--numbers]

Descriptive and post hoc (Omer, 2026-12-13, after three reviews of the draft). Nothing is
graded. The paper says that the planner alone solves 99 of the 260 instances within its
limit of 120 seconds, and Table `tab:ipc26` counts up to 102 trials of an arm in which a
planner returned a valid plan. This script says where the difference comes from.

For every trial of a tool arm in which a planner returned a valid plan
(`tool_plan_valid`), it takes the last planner call whose result holds a plan and
compares the domain and problem text of that call with the instance's own files
(comments and spacing ignored, as in `hosted_called_not_right.norm_pddl`). It splits the
trials by whether the planner alone solves the instance (`planner_only.status` of the
corpus manifest, which records the run of the pinned tools with no model).

`--root` holds one folder per model and arm with a `trials.jsonl`; `--manifest` is the
manifest of the corpus; `--dataset` is the clone of the public data set. All three are
kept outside this repository. The script halts unless an arm holds the 260 instances
once each, unless the valid planner plans of an arm are those of Table `tab:ipc26`, and
unless the manifest counts 99 instances that the planner alone solves among the 260.

Each model is its own corpus: nothing is pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_called_not_right import norm_pddl
from tools.reanalysis.ipc26_planner_calls import ARMS, MODELS, N, PLANNERS, halt

REPO = Path(__file__).resolve().parents[2]
TAG = "IPC26-PLANNER-INPUTS"
ALONE = 99


def last_plan_call(res: dict):
    """The last planner call of a trial whose result holds a plan, and that result."""
    best = None
    for call in res.get("tool_calls") or []:
        if call.get("name") not in PLANNERS:
            continue
        out = call.get("result")
        if isinstance(out, str):
            try:
                out = json.loads(out)
            except Exception:
                continue
        if isinstance(out, dict) and out.get("plan"):
            best = (call, out)
    return best


def count_arm(folder: Path, valid_expected: int, instances: dict) -> dict:
    rows = [json.loads(l) for l in (folder / "trials.jsonl").open() if l.strip()]
    if len(rows) != N or {r["instance"] for r in rows} != set(instances):
        halt(f"{folder.name}: the rows are not the {N} instances once each")
    cell = {"valid": 0, "alone": {"own": 0, "changed": 0, "no_call": 0},
            "limit": {"own": 0, "changed": 0, "no_call": 0}, "limit_trials": []}
    for r in rows:
        if str(r["tool_plan_valid"]) != "True":
            continue
        cell["valid"] += 1
        inst = instances[r["instance"]]
        group = cell["alone" if inst["solved"] else "limit"]
        hit = last_plan_call(r["result"])
        if hit is None:
            group["no_call"] += 1
            continue
        call, out = hit
        args = call.get("arguments") or {}
        own = (norm_pddl(args.get("domain")) == inst["domain"]
               and norm_pddl(args.get("problem")) == inst["problem"])
        group["own" if own else "changed"] += 1
        if not inst["solved"]:
            cell["limit_trials"].append({"instance": r["instance"], "own_files": own,
                                         "solve_time_s": out.get("solve_time")})
    if cell["valid"] != valid_expected:
        halt(f"{folder.name}: {cell['valid']} valid planner plans, Table tab:ipc26 has "
             f"{valid_expected}")
    return cell


def load_instances(manifest: Path, dataset: Path, wanted: set) -> dict:
    m = json.loads(manifest.read_text())
    out = {}
    for name, s in m["sets"].items():
        domain = None
        for i in s["instances"]:
            if i["key"] not in wanted:
                continue
            if domain is None:
                domain = norm_pddl((dataset / name / s["domain"]["file"]).read_text())
            hits = [p for p in (dataset / name / "instances" / i["file"],
                                dataset / name / i["file"]) if p.exists()]
            if not hits:
                halt(f"{i['key']}: the instance file is not under {dataset}")
            out[i["key"]] = {"solved": i["planner_only"]["status"] == "solved",
                             "domain": domain, "problem": norm_pddl(hits[0].read_text())}
    if set(out) != wanted:
        halt("the manifest does not hold every instance of the rows")
    if sum(v["solved"] for v in out.values()) != ALONE:
        halt(f"the manifest counts {sum(v['solved'] for v in out.values())} instances that "
             f"the planner alone solves, the paper says {ALONE}")
    return out


def render(results: list[dict]) -> str:
    def cell(g):
        return f"{g['own']} / {g['changed']}" + (f" (+{g['no_call']} with no stored call)"
                                                  if g["no_call"] else "")
    listed = []
    for r in results:
        for arm, c in r["arms"].items():
            for t in c["limit_trials"]:
                if r["model"].startswith("Claude"):
                    listed.append([r["model"], arm, t["instance"],
                                   "own files" if t["own_files"] else "changed PDDL",
                                   "–" if t["solve_time_s"] is None
                                   else f"{float(t['solve_time_s']):.1f}"])
    own = {}
    for r in results:
        for c in r["arms"].values():
            for t in c["limit_trials"]:
                if t["own_files"] and t["solve_time_s"] is not None:
                    own.setdefault(t["instance"], []).append(float(t["solve_time_s"]))
    own_line = ("Instances that the planner alone does not solve and on which a planner "
                "call with the instance's own files returned a valid plan, over the six "
                f"models and both arms: {len(own)}"
                + ("" if not own else " (" + "; ".join(
                    f"`{k}` in {len(v)} trials, {min(v):.1f} to {max(v):.1f} s"
                    for k, v in sorted(own.items())) + ")") + ".")
    L = ["*Generated by `tools/reanalysis/ipc26_planner_inputs.py`. Post hoc and descriptive "
         "(Omer, 2026-12-13); not registered; nothing graded. The trials of a tool arm in "
         "which a planner returned a valid plan (the counts of Table `tab:ipc26`, reproduced), "
         "split by whether the planner alone solves the instance within 120 seconds (99 of "
         "the 260), and by what the last planner call with a plan was given: the instance's "
         "own domain and problem (comments and spacing ignored) or changed PDDL. Each cell is "
         "\"own files / changed PDDL\". Each model is its own corpus.*", "",
         "#### IPC 2026: valid planner plans by what the planner was given (trials)", "",
         md_table(["model", "arm", "valid planner plans",
                   "planner solves the instance alone: own files / changed PDDL",
                   "planner alone reaches its limit: own files / changed PDDL"],
                  [[r["model"], arm, c["valid"], cell(c["alone"]), cell(c["limit"])]
                   for r in results for arm, c in r["arms"].items()]), "",
         "#### IPC 2026: the Claude trials with a valid planner plan on an instance the "
         "planner alone does not solve", "",
         md_table(["model", "arm", "instance", "planner was given", "planner time (s)"], listed),
         "", own_line]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--manifest", required=True, type=Path)
    ap.add_argument("--dataset", required=True, type=Path)
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    first = args.root / (MODELS[0][1] + ARMS[0][1]) / "trials.jsonl"
    wanted = {json.loads(l)["instance"] for l in first.open() if l.strip()}
    instances = load_instances(args.manifest, args.dataset, wanted)
    results = [{"model": name,
                "arms": {arm: count_arm(args.root / (prefix + suffix), valid[i], instances)
                         for i, (arm, suffix) in enumerate(ARMS)}}
               for name, prefix, _tex, valid in MODELS]
    md = render(results)
    if args.out_dir:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        (args.out_dir / "ipc26_planner_inputs.md").write_text(md)
        (args.out_dir / "ipc26_planner_inputs.json").write_text(
            json.dumps(results, indent=1, sort_keys=True) + "\n")
    else:
        sys.stdout.write(md)
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
