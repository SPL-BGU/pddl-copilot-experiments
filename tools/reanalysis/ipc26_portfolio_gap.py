#!/usr/bin/env python3
"""IPC 2026, stored answers: the portfolio gap, and what each LLM gave the planner.

    python -m tools.reanalysis.ipc26_portfolio_gap --root DIR --dataset DIR [--numbers]

Roadmap item 2 (2026-12-17). Planning data from the runs of December: post hoc, not
registered, nothing graded again, no model called. Each LLM is its own corpus: nothing is
pooled or ranked.

The portfolio is what the LLM and the planner reach between them: the instances that the LLM
delivers without tools, and those that the planner alone solves within 120 s, the limit it had
inside the trials (99 of 260). The gap is the delivered plans with tools minus the portfolio.
Its interval is a percentile bootstrap over the 13 sets. Every lost instance is put in one of
three places: no planner call, a call but no valid plan for the instance, or a valid plan from
the planner that the final answer does not hold.

The planner's input is compared with the instance's own files, comments, case and spacing
ignored. A trial is classed by its last planner call that returned a plan.

Halts unless the delivered counts and the counts of valid planner plans are the recorded ones.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import median

import numpy as np

from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_called_not_right import norm_pddl
from tools.reanalysis.ipc26_planner_calls import MODELS, N, PLANNERS, halt
from tools.reanalysis.ipc26_planner_inputs import ALONE, last_plan_call
from tools.reanalysis.ipc26_val_delivered import MODELS as DELIVERED

REPO = Path(__file__).resolve().parents[2]
TAG = "IPC26-PORTFOLIO-GAP"
ARMS = (("plain", "_tools-plain"), ("request", "_tools"))
DRAWS, SEED = 10_000, 20261217
WINDOW = 16_384
LEAKED = "2048"        # its problem files hold a solution in a comment


def load(folder: Path) -> dict:
    """instance -> (row, sidecar record), the 260 instances once each."""
    rows = [json.loads(x) for x in (folder / "trials.jsonl").open() if x.strip()]
    meta = {json.dumps(m["key"]): m
            for m in (json.loads(x) for x in (folder / "trial_meta.jsonl").open() if x.strip())}
    out = {r["instance"]: (r, meta[json.dumps(r["key"])]) for r in rows}
    if len(rows) != N or len(out) != N:
        halt(f"{folder.name}: {len(rows)} rows, {N} instances expected once each")
    return out


def delivered(t) -> bool:
    return t[0]["delivered_valid"] is True and t[1]["over_visible_cap"] is not True


def planner_calls(row: dict) -> list[dict]:
    return [c for c in row["result"].get("tool_calls") or [] if c.get("name") in PLANNERS]


def place(t) -> str:
    """Where a trial that delivers no valid plan lost it."""
    if not planner_calls(t[0]):
        return "no call"
    return "not delivered" if str(t[0]["tool_plan_valid"]) == "True" else "no valid plan"


def interval(diff: dict) -> tuple[float, float]:
    """95% bootstrap interval over whole sets, of the sum of `diff` (instance -> difference)."""
    sets = sorted({k.split("/")[0] for k in diff})
    sums = np.array([sum(v for k, v in diff.items() if k.split("/")[0] == s) for s in sets])
    draws = np.random.default_rng(SEED).integers(0, len(sets), (DRAWS, len(sets)))
    lo, hi = np.percentile(sums[draws].sum(axis=1), [2.5, 97.5])
    return float(lo), float(hi)


def own_files(dataset: Path, instance: str, meta: dict, cache: dict) -> tuple[str, str]:
    if instance not in cache:
        folder = dataset / instance.split("/")[0]
        domains = list(folder.glob("domain*.pddl"))
        if len(domains) != 1:
            halt(f"{folder.name}: {len(domains)} domain files")
        cache[instance] = (norm_pddl(domains[0].read_text()), norm_pddl(
            (folder / "instances" / meta["instance_file"]).read_text()))
    return cache[instance]


def given(t, own: tuple[str, str]) -> str:
    """What the last planner call that returned a plan was given, and what its plan is worth."""
    if not planner_calls(t[0]):
        return "no call"
    hit = last_plan_call(t[0]["result"])
    if hit is None:
        return "no plan back"
    args = hit[0].get("arguments") or {}
    if (norm_pddl(args.get("domain")), norm_pddl(args.get("problem"))) == own:
        return "own files"
    return "changed, plan valid" if str(t[0]["tool_plan_valid"]) == "True" \
        else "changed, plan not valid"


def first_empty_call(t) -> str | None:
    """Why the first planner call without a domain was empty; None when there is none."""
    turns = {x["turn"]: x for x in t[1]["turns"]}
    for c, r in zip(t[0]["result"].get("tool_calls") or [], t[1]["tool_results"]):
        if c.get("name") in PLANNERS and not (c.get("arguments") or {}).get("domain"):
            turn = turns[r["turn"]]
            use = turn.get("usage") or {}
            cut = (use.get("total_tokens", 0) >= WINDOW
                   or use.get("completion_tokens", 0) >= turn.get("max_tokens_sent", 10 ** 9))
            return "cut" if cut else "not cut"
    return None


def analyse(root: Path, dataset: Path) -> list[dict]:
    cache, out = {}, []
    for (name, prefix, _tex, valid), (name2, _p, _r, table) in zip(MODELS, DELIVERED):
        if name != name2:
            halt("the two model lists differ")
        base = load(root / f"{prefix}_no-tools")
        planner = {k for k, t in base.items() if t[1]["planner_only"]["status"] == "solved"}
        llm = {k for k, t in base.items() if delivered(t)}
        if len(planner) != ALONE or len(llm) != table[0]:
            halt(f"{name}: planner {len(planner)}, without tools {len(llm)}")
        either = planner | llm
        for i, (arm, suffix) in enumerate(ARMS):
            trials = load(root / f"{prefix}{suffix}")
            got = {k for k, t in trials.items() if delivered(t)}
            if len(got) != table[i + 1]:
                halt(f"{name} {arm}: {len(got)} delivered, {table[i + 1]} recorded")
            if sum(str(t[0]["tool_plan_valid"]) == "True" for t in trials.values()) != valid[i]:
                halt(f"{name} {arm}: the valid planner plans are not the recorded {valid[i]}")
            diff = {k: (k in got) - (k in either) for k in trials}
            rest = {k: v for k, v in diff.items() if not k.startswith(LEAKED + "/")}
            classes, lengths, ratios, also_alone = Counter(), Counter(), [], 0
            for k, t in trials.items():
                c = given(t, own_files(dataset, k, t[1], cache))
                classes[c] += 1
                if c == "changed, plan not valid" and delivered(t):
                    plan = len(last_plan_call(t[0]["result"])[1]["plan"])
                    lengths["shorter" if plan < t[0]["delivered_plan_len"] else
                            "same" if plan == t[0]["delivered_plan_len"] else "longer"] += 1
                    ratios.append(plan / t[0]["delivered_plan_len"])
                    also_alone += k in llm
            empty = Counter(filter(None, (first_empty_call(t) for t in trials.values()))) \
                if name.startswith("Qwen") else Counter()
            out.append({
                "model": name, "arm": arm, "llm": len(llm), "either": len(either),
                "got": len(got), "gap": len(got) - len(either), "gap_ci": interval(diff),
                "gap_rest": sum(rest.values()), "gap_rest_ci": interval(rest),
                "lost": len(either - got), "beyond": len(got - either),
                "lost_planner": Counter(place(trials[k]) for k in planner - got),
                "lost_llm_only": Counter(place(trials[k]) for k in (llm - planner) - got),
                "on_solved": (len(llm & planner), len(got & planner)),
                "on_unsolved": (len(llm - planner), len(got - planner)),
                "on_unsolved_ci": interval({k: (k in got) - (k in llm)
                                            for k in trials if k not in planner}),
                "given": classes, "lengths": lengths,
                "ratio": median(ratios) if ratios else None, "also_alone": also_alone, "empty": empty})
    return out


def ci(pair) -> str:
    return f"[{pair[0]:.0f}, {pair[1]:.0f}]"


def render(rows: list[dict]) -> str:
    places = ("no call", "no valid plan", "not delivered")
    kinds = ("own files", "changed, plan valid", "changed, plan not valid", "no plan back",
             "no call")
    out = [
        "*Generated by `tools/reanalysis/ipc26_portfolio_gap.py`. Planning data from the stored "
        "answers of December 2026: post hoc, not registered, nothing graded again. 260 instances, "
        "one answer each. The planner alone solves 99 within 120 s, its limit inside the trials. "
        "Intervals: 95%, bootstrap over the 13 sets. Each LLM is its own corpus. The Qwen models "
        "ran in a 16,384-token window.*", "",
        "#### IPC 2026: delivered plans with tools against what the LLM and the planner reach "
        "between them (instances)", "",
        md_table(["LLM", "system message", "LLM alone", "LLM or planner alone", "with tools",
                  "gap", "interval", "lost", "new", "gap without `2048` (240)", "interval"],
                 [[r["model"], r["arm"], r["llm"], r["either"], r["got"], r["gap"],
                   ci(r["gap_ci"]), r["lost"], r["beyond"], r["gap_rest"], ci(r["gap_rest_ci"])]
                  for r in rows]), "",
        "#### IPC 2026: the instances lost, by where the plan was lost", "",
        "Each cell: no planner call / a call but no valid plan / a valid planner plan that the "
        "answer does not hold.", "",
        md_table(["LLM", "system message", "the planner alone solves it",
                  "only the LLM alone delivers it"],
                 [[r["model"], r["arm"]] + [" / ".join(str(r[f][p]) for p in places)
                                            for f in ("lost_planner", "lost_llm_only")]
                  for r in rows]), "",
        "#### IPC 2026: delivered plans without and with tools, by whether the planner alone "
        "solves the instance", "",
        md_table(["LLM", "system message", "solves it (99): without", "with",
                  "does not (161): without", "with", "interval of the difference on the 161"],
                 [[r["model"], r["arm"], *r["on_solved"], *r["on_unsolved"],
                   ci(r["on_unsolved_ci"])] for r in rows]), "",
        "#### IPC 2026: what the planner was given (trials of 260, by the last call that "
        "returned a plan)", "",
        md_table(["LLM", "system message", *kinds],
                 [[r["model"], r["arm"], *(r["given"][k] for k in kinds)] for r in rows]), "",
        "Where the changed PDDL gave a plan that is not valid for the instance and the LLM still "
        "delivered a valid one, the planner's plan against the delivered one (shorter / same "
        "length / longer; the median of the planner's length over the delivered length), and the "
        "trials among them on instances that the LLM also delivers without tools: " + "; ".join(
            f"{r['model']}, {r['arm']}: {r['lengths']['shorter']} / {r['lengths']['same']} / "
            f"{r['lengths']['longer']}, {r['ratio']:.2f}, {r['also_alone']} of "
            f"{sum(r['lengths'].values())}" for r in rows if r["lengths"]) + ".", "",
        "Planner calls that arrived without a domain, trials of the Qwen models, by whether the "
        "first such call was cut at the window or the answer cap (cut / not cut): " + "; ".join(
            f"{r['model']}, {r['arm']}: {r['empty']['cut']} / {r['empty']['not cut']}"
            for r in rows if r["model"].startswith("Qwen")) + "."]
    return "\n".join(out) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--dataset", type=Path, required=True)
    ap.add_argument("--numbers", action="store_true")
    a = ap.parse_args()
    md = render(analyse(a.root, a.dataset))
    sys.stdout.write(md)
    if a.numbers:
        print("NUMBERS.md " + ("updated" if write_numbers(
            REPO / "development" / "NUMBERS.md", TAG, md) else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
