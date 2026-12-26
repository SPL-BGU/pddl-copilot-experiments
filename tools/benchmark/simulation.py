#!/usr/bin/env python3
"""The items of plan simulation (roadmap item 6): the state after the last action of a plan.

    python -m tools.benchmark.simulation write [--tools-commit C]   # once; needs VAL
    python -m tools.benchmark.simulation report

An item is the first L actions of a confirmed valid plan, L = 5, 10, 20, 40 and 80, and its
answer is the state after the last of them: every true ground atom and every numeric fluent with
its value. The same problems are used at all five lengths, so that only the length differs. They
are the problems with a plan of 80 actions or more: up to three of each domain or set, spread over
the plan lengths. No problem of spanner has such a plan.

An item enters only when two programs give the same state: the simulator of the tools copy, and
VAL, whose printed changes are applied here to the problem's initial state. ztalloc-sum is left
out: our simulator does not keep its counter `total-cost`. What the two could not confirm is
listed. The check items (`which="check"`) are made in the same way from the check problems of
`check_items.py`, each at 5 actions and at its longest length; none of them is in the benchmark.
The hard check items (`which="hard"`) come in the same way from the problems of `hard.py`.
"""
from __future__ import annotations

import argparse
import json
import math
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.benchmark import check_items as K
from tools.benchmark import hard as D
from tools.benchmark import mutations as H
from tools.benchmark import validation as B
from tools.pilot.problems import main_checkout

HERE = Path(__file__).parent
MANIFEST = {"benchmark": HERE / "manifest_simulation.json", "check": HERE / "manifest_simulation_check.json",
            "hard": HERE / "manifest_simulation_hard.json"}
LENGTHS = (5, 10, 20, 40, 80)
PER_GROUP = 3
NO_COUNTER = ("ztalloc-sum",)
TOLERANCE = 1e-4                  # of a numeric value, absolute


# --- states -------------------------------------------------------------------------------

def read_state(text: str) -> tuple[set[str], dict[str, float]]:
    """The atoms and the numeric values in a text of `(p a b)` and `(= (f a) 4)`, in any order;
    case and white space do not count."""
    text = " ".join(text.lower().split())
    values = {}
    number = r"[-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?"
    for m in re.finditer(rf"\(\s*=\s*\(([^()]*)\)\s*({number})\s*\)", text):
        values[" ".join(m.group(1).split())] = float(m.group(2))
    rest = re.sub(rf"\(\s*=\s*\([^()]*\)\s*{number}\s*\)", " ", text)
    atoms = {" ".join(a.split()) for a in re.findall(r"\(([^()=]*)\)", rest) if a.strip()}
    return atoms, values


def differences(ref: tuple, got: tuple) -> dict:
    """What `got` lacks, adds and has with a wrong value."""
    (ra, rv), (ga, gv) = ref, got
    return {"missing": len(ra - ga) + len(rv.keys() - gv.keys()),
            "extra": len(ga - ra) + len(gv.keys() - rv.keys()),
            "wrong_value": sum(not math.isclose(rv[k], gv[k], rel_tol=0, abs_tol=TOLERANCE)
                               for k in rv.keys() & gv.keys())}


def same(ref: tuple, got: tuple) -> bool:
    return not any(differences(ref, got).values())


def state_text(state: dict) -> str:
    """The simulator's `final_state` as one line."""
    return " ".join(state["true_predicates"] + state["numeric_values"])


def init_of(problem: str) -> tuple[set[str], dict[str, float]]:
    low = "\n".join(re.sub(r";.*", "", x) for x in problem.splitlines()).lower()
    start = re.search(r"\(\s*:init\b", low)
    depth = 0
    for i in range(start.start(), len(low)):
        depth += (low[i] == "(") - (low[i] == ")")
        if depth == 0:
            return read_state(low[start.end():i])
    raise ValueError("no end of :init")


def by_val(val: B.Val, domain: str, problem: str, plan: str) -> tuple | None:
    """The state after the plan by VAL's printed changes, or None when VAL did not run it all."""
    out = val.run(domain, problem, plan).lower()
    if "plan executed successfully" not in out:
        return None
    atoms, values = init_of(problem)
    for block in re.split(r"checking next happening \(time \d+\)", out.split("checking goal")[0])[1:]:
        gone = re.findall(r"^deleting \(([^()]*)\)", block, re.M)
        new = re.findall(r"^adding \(([^()]*)\)", block, re.M)
        atoms = (atoms - {" ".join(a.split()) for a in gone}) | {" ".join(a.split()) for a in new}
        for name, old, amount, how in re.findall(
                r"^updating \(([^()]*)\) \(([^()]*)\) by (\S+) (\w+)", block, re.M):
            k, x = " ".join(name.split()), float(amount)
            if k in values and not math.isclose(values[k], float(old), rel_tol=1e-4, abs_tol=TOLERANCE):
                return None                                     # this reading of VAL is wrong
            v = values.get(k, 0.0)
            how = {"increase": v + x, "decrease": v - x, "assignment": x}.get(how)
            if how is None:
                return None
            values[k] = how
    return atoms, values


# --- write and load -----------------------------------------------------------------------

def bases(root: Path, which: str) -> list[tuple[dict, tuple]]:
    """The problems with their plan, and the lengths each is asked at."""
    if which in ("check", "hard"):
        source = {"check": K, "hard": D}[which]
        plans = json.loads(source.PLANS.read_text())
        out = []
        for x in source.base(root):
            steps = H.plan_steps(plans.get(x["id"], ""))
            fits = [n for n in LENGTHS if n <= len(steps)]
            if fits:
                out.append(({**x, "steps": steps}, tuple(sorted({fits[0], fits[-1]}))))
        return out
    groups: dict[tuple, list] = {}
    for it in B.load(root):
        if it["task"] == "plan validation" and it["valid"] and it["steps"] >= LENGTHS[-1] \
                and it["group"] not in NO_COUNTER:
            groups.setdefault((it["track"], it["group"]), []).append(
                {"id": it["from"], "track": it["track"], "group": it["group"], "domain": it["domain"],
                 "problem": it["problem"], "steps": H.plan_steps(it["plan"])})
    return [(x, LENGTHS) for _, xs in sorted(groups.items())
            for x in B.spread(sorted(xs, key=lambda x: (len(x["steps"]), x["id"])), PER_GROUP)]


def write(root: Path, commit: str, which: str) -> None:
    from tools.trials import toolbox
    if MANIFEST[which].exists():
        raise SystemExit("HALT: the manifest exists; the items are fixed")
    validator, val = B.Validator(toolbox.check(root, commit)), B.Val(root)

    def one(arg):
        x, n = arg
        plan = H.plan_text(x["steps"][:n])
        o = validator.ask("get_state_transition", x["domain"], x["problem"], plan)
        name = f"simulation_{x['id'].replace('/', '_')}_{n}"
        if not o.get("final_state") or any(s["status"] != "OK" for s in o["steps"]):
            return None, f"{name}: our simulator did not run it"
        text = state_text(o["final_state"])
        v = by_val(val, x["domain"], x["problem"], plan)
        if v is None or not same(read_state(text), v):
            return None, f"{name}: VAL {'gave no state' if v is None else differences(read_state(text), v)}"
        return {"id": name, "track": x["track"], "group": x["group"], "from": x["id"], "length": n,
                "of_steps": len(x["steps"]), "plan_sha256": B.sha(plan), "state": text}, None

    todo = [(x, n) for x, lengths in bases(root, which) for n in lengths]
    with ThreadPoolExecutor(4) as ex:
        got = list(ex.map(one, todo))
    validator.close()
    MANIFEST[which].write_text(json.dumps(
        {"tools_commit": commit, "val_sha256": B.VAL_SHA256, "items": [i for i, _ in got if i],
         "left_out": [m for _, m in got if m]}, indent=0) + "\n")


def load(root: Path | None = None, which: str = "benchmark") -> list[dict]:
    """Every item with `domain`, `problem`, `plan` and its answer `state`."""
    root = root or main_checkout()
    base = {x["id"]: x for x, _ in bases(root, which)}
    out = []
    for it in json.loads(MANIFEST[which].read_text())["items"]:
        x = base[it["from"]]
        plan = H.plan_text(x["steps"][:it["length"]])
        if B.sha(plan) != it["plan_sha256"]:
            raise SystemExit(f"HALT: {it['id']}: the plan differs from the manifest")
        out.append({**it, "domain": x["domain"], "problem": x["problem"], "plan": plan})
    return out


def report(which: str) -> None:
    man = json.loads(MANIFEST[which].read_text())
    print(f"{which}: {len(man['items'])} items of {len({i['from'] for i in man['items']})} problems, "
          f"tools {man['tools_commit']}")
    for track in ("classical", "numeric"):
        mine = [i for i in man["items"] if i["track"] == track]
        print(f"  {track}: {dict(Counter(i['group'] for i in mine))}")
    for n in LENGTHS:
        size = sorted(len(i["state"]) for i in man["items"] if i["length"] == n)
        if size:
            print(f"  {n} actions: {len(size)} items, state of {size[len(size) // 2]:,} characters "
                  f"(median), {size[-1]:,} (longest)")
    print("  left out:", *(man["left_out"] or ["nothing"]), sep="\n    ")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("write", "report"))
    ap.add_argument("--items", choices=tuple(MANIFEST), default="benchmark")
    ap.add_argument("--tools-commit", default="52e9317")
    a = ap.parse_args()
    if a.command == "write":
        write(main_checkout(), a.tools_commit, a.items)
    report(a.items)


if __name__ == "__main__":
    main()
