#!/usr/bin/env python3
"""Post hoc: the trials that called the task's tool and got no right result, hosted runs.

    python -m tools.reanalysis.hosted_called_not_right \
        --frozen-json FILE [--frozen-json FILE ...] --root A=DIR [--root C=DIR ...] \
        --out-dir DIR [--gt-cache FILE] [--numbers]

Descriptive and post hoc (Omer, 2026-12-13, after three reviews of the draft). Nothing is
graded again. "Tool right" is the stored grade of the tool row (a call returned the right
result); the script reproduces the tool-right count of every cell of the frozen outputs
and halts on a difference.

The tables of the paper give, per model and task, the share of trials that called the
task's tool and the number of trials with a right tool result. Between the two lies a
step the text does not count: the tool is called and no call returns the right result.
For each such trial the script looks at the LAST call to the task's tool and says why:

  no argument   the tool answered that a required argument is missing (the call arrived
                incomplete)
  other error   the tool answered with another error
  plan differs  the tool ran, and the plan in the call is not the plan of the item
                (compared action by action, case and spacing ignored)
  PDDL differs  the tool ran, the plan (if the task has one) is the item's, and the
                domain or problem text in the call is not the item's (comments, case and
                spacing ignored)
  as given      the tool ran on the item's own texts and its result is not the right one
                (expected to be zero: the answer key is the tool's output)

The task's tool: the validator of the task, the state simulator on simulate, a planner
on solve. On simulate the item's plan is the plan of the answer key's trace.

Each model is its own corpus: nothing is pooled or ranked, and no test is run.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from tools.e2e_regrade import oracle_canon_for
from tools.gt_cache_gate import PREREG_PINNED_HASH, canonical_hash
from tools.reanalysis.gen_common import md_table, write_numbers
from tools.reanalysis.hosted_token_consumption import NAMES, ORDER, arm_dir, halt

REPO = Path(__file__).resolve().parents[2]
TAG = "HOSTED-CALLED-NOT-RIGHT"
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
TOOLS = {"solve": ("classic_planner", "numeric_planner"), "validate_domain": ("validate_domain",),
         "validate_problem": ("validate_problem",), "validate_plan": ("validate_plan",),
         "simulate": ("get_state_transition",)}
REASONS = ("no argument", "other error", "plan differs", "PDDL differs", "as given")


def norm_pddl(text) -> str:
    """PDDL text with comments, case and spacing removed from the comparison."""
    text = re.sub(r";[^\n]*", "", str(text or ""))
    return re.sub(r"\s+", " ", re.sub(r"\s*([()])\s*", r" \1 ", text)).strip()


def actions(text) -> list[str]:
    """The actions of a plan text, in order, in a comparable form."""
    text = re.sub(r";[^\n]*", "", str(text or ""))
    return [re.sub(r"\s+", " ", a).strip() for a in re.findall(r"\(([^()]*)\)", text)]


def item_texts(domains_dir: Path, gt_cache: dict, res: dict) -> dict:
    """The domain, problem and plan of the item a trial asks about."""
    task, d, p = res["task"], res["domain_name"], res["problem_name"]
    hits = list(domains_dir.glob(f"*/{d}"))
    if len(hits) != 1:
        halt(f"{d}: expected one domain folder, found {len(hits)}")
    folder = hits[0]
    if task == "validate_domain" and p != "domain_neg" and not re.fullmatch(r"p\d+", p):
        halt(f"{d}: unexpected item name {p!r} on validate_domain")
    invalid_domain = task == "validate_domain" and p == "domain_neg"
    dom = folder / ("domain_neg.pddl" if invalid_domain else "domain.pddl")
    out = {"domain": norm_pddl(dom.read_text()), "problem": None, "plan": None}
    if task != "validate_domain":
        out["problem"] = norm_pddl((folder / f"{p}.pddl").read_text())
    out["plan_case"] = None
    if task == "validate_plan":
        out["plan"] = actions((folder / f"{p}_{res['plan_label']}.plan").read_text())
    if task == "simulate":
        oracle = oracle_canon_for(gt_cache, {"domain_name": d, "problem_name": p})
        out["plan"] = [s["action"] for s in oracle[1:]]
        out["plan_case"] = "folded"          # the answer key's actions are stored lower-case
    return out


def result_of(call: dict):
    res = call.get("result")
    if isinstance(res, str):
        try:
            return json.loads(res)
        except Exception:
            return res
    return res


def reason(task: str, call: dict, item: dict) -> tuple[str, bool]:
    """Why the last call to the task's tool did not return the right result, and whether
    a text that differs does so in the case of its letters alone."""
    why = _reason(call, item)
    if why not in ("plan differs", "PDDL differs"):
        return why, False
    args = call.get("arguments") or {}
    low = {"domain": item["domain"].lower(),
           "problem": None if item["problem"] is None else item["problem"].lower(),
           "plan": None if item["plan"] is None else [a.lower() for a in item["plan"]],
           "plan_case": item["plan_case"]}
    lowered = {"arguments": {k: str(v).lower() for k, v in args.items()},
               "result": call.get("result")}
    return why, _reason(lowered, low) == "as given"


def _reason(call: dict, item: dict) -> str:
    res = result_of(call)
    if isinstance(res, dict) and res.get("error"):
        msg = str(res.get("message") or res.get("error"))
        return "no argument" if "missing required argument" in msg else "other error"
    if not isinstance(res, dict):
        return "other error"
    args = call.get("arguments") or {}
    if item["plan"] is not None:
        sent = actions(args.get("plan"))
        if item["plan_case"] == "folded":
            sent = [a.lower() for a in sent]
        want = [re.sub(r"\s+", " ", a).strip() for a in item["plan"]]
        if sent != want:
            return "plan differs"
    if norm_pddl(args.get("domain")) != item["domain"]:
        return "PDDL differs"
    if item["problem"] is not None and norm_pddl(args.get("problem")) != item["problem"]:
        return "PDDL differs"
    return "as given"


def frozen_tool_right(paths: list[Path]) -> dict:
    out = {}
    for p in paths:
        for r in json.loads(p.read_text()).get("tool_right_answer_wrong", []):
            out[(r["run"], r["task"])] = int(r["n_tool_right"])
    return out


def analyse(letter: str, root: Path, frozen: dict, gt_cache: dict, domains_dir: Path) -> list:
    cells = {t: {"n": 0, "called": 0, "tool_right": 0, "gap": 0,
                 "case_only": 0, "reasons": dict.fromkeys(REASONS, 0)} for t in TASKS}
    for line in (arm_dir(root, "tools") / "trials.jsonl").open():
        res = json.loads(line)["result"]
        task = res["task"]
        c = cells[task]
        c["n"] += 1
        right = bool(res.get("success"))
        c["tool_right"] += right
        calls = [k for k in res.get("tool_calls") or [] if k.get("name") in TOOLS[task]]
        if not calls:
            continue
        c["called"] += 1
        if right:
            continue
        c["gap"] += 1
        why, case_only = reason(task, calls[-1], item_texts(domains_dir, gt_cache, res))
        c["reasons"][why] += 1
        c["case_only"] += case_only
    for task, c in cells.items():
        if (letter, task) not in frozen:
            halt(f"run {letter}: the frozen outputs hold no tool-right count for {task}")
        if c["tool_right"] != frozen[(letter, task)]:
            halt(f"run {letter} {task}: {c['tool_right']} trials with a right tool result, "
                 f"the frozen output has {frozen[(letter, task)]}")
        if sum(c["reasons"].values()) != c["gap"]:
            halt(f"run {letter} {task}: the reasons do not add up")
    return [{"run": letter, "model": NAMES[letter], "task": t, **c} for t, c in cells.items()]


def render(rows: list[dict]) -> str:
    L = ["*Generated by `tools/reanalysis/hosted_called_not_right.py`. Post hoc and "
         "descriptive (Omer, 2026-12-13); not registered. Tool arm of the hosted runs. "
         "\"Tool right\" is the stored grade of the tool row and equals the frozen outputs in "
         "every cell. \"Called, no right result\": the trials that called the task's tool (a "
         "planner on solve) and in which no call returned the right result; the reason is "
         "that of the last call to the task's tool. \"No argument\": the tool answered that a "
         "required argument is missing. \"Plan differs\": the tool ran on a plan that is not "
         "the item's. \"PDDL differs\": the plan is the item's (or the task has none) and the "
         "domain or problem text is not the item's. \"As given\": the tool ran on the item's "
         "own texts. Texts are compared with comments and spacing ignored and with the case "
         "of the letters kept, because the validator reads names as written; \"case only\" "
         "counts the differing texts that are the item's once case is ignored. On solve the "
         "last planner call is described, and \"as given\" there means that the planner ran "
         "on the item's own files and returned no valid plan. Each model is its own "
         "corpus.*", "",
         "#### Hosted runs: the task's tool called and no right result (tool arm, trials)", "",
         md_table(["model", "task", "trials", "called the task's tool", "tool right",
                   "called, no right result", "no argument", "other error", "plan differs",
                   "PDDL differs", "of the differing, case only", "as given"],
                  [[r["model"], r["task"], r["n"], r["called"], r["tool_right"], r["gap"],
                    *[r["reasons"][k] for k in REASONS[:4]], r["case_only"],
                    r["reasons"]["as given"]] for r in rows])]
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--gt-cache", type=Path, default=REPO / "results/derived/gt_cache.json")
    ap.add_argument("--domains-dir", type=Path, default=REPO / "domains")
    ap.add_argument("--out-dir", required=True, type=Path)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    gt_cache = json.loads(args.gt_cache.read_text())
    if canonical_hash(gt_cache) != PREREG_PINNED_HASH:
        halt("ground-truth cache does not match the pinned canonical hash")
    frozen = frozen_tool_right(args.frozen_json)
    roots = {}
    for item in args.root:
        letter, _, d = item.partition("=")
        if letter not in NAMES:
            halt(f"unknown run letter {letter!r}")
        roots[letter] = Path(d)
    rows = [r for l in ORDER if l in roots
            for r in analyse(l, roots[l], frozen, gt_cache, args.domains_dir)]
    md = render(rows)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_called_not_right.md").write_text(md)
    (args.out_dir / "hosted_called_not_right.json").write_text(
        json.dumps(rows, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_called_not_right.md and .json ({len(rows)} cells)")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
