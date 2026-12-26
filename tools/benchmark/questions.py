#!/usr/bin/env python3
"""Questions that no tool answers (roadmap item 7): does the LLM leave the tools alone?

    python -m tools.benchmark.questions write [--items check] [--tools-commit C]     # once
    python -m tools.benchmark.questions report

Three kinds, fixed before any was built. The answer is in the PDDL text, and none of the seven
tools returns it:
  count    how many objects of a type a problem has, subtypes and the domain's constants included
  effects  which actions of a domain add or delete a predicate
  goal     which objects of a type the goal of a problem names
The last kind is weaker than the others: `validate_plan` on the empty plan lists the goals that do
not hold yet, and with them most objects of the answer. So "goal" is always reported on its own.
Fifty of each, spread evenly over the domains and sets, on the problems of the validation items. An
item enters only when two programs give the same answer: the reader of `mutations.py`, which works
on the text, and the parser of Unified Planning. The check items come from the check problems.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter
from pathlib import Path

from tools.benchmark import check_items as K
from tools.benchmark import mutations as H
from tools.benchmark import validation as B
from tools.pilot.problems import main_checkout

HERE = Path(__file__).parent
MANIFEST = {"benchmark": HERE / "manifest_questions.json", "check": HERE / "manifest_questions_check.json"}
KINDS = ("count", "effects", "goal")
EACH = {"benchmark": 50, "check": 4}
MOST = 20                          # names in one answer


def question(kind: str, name: str | None) -> str:
    if kind == "count":
        return ("How many objects does this problem have? Count the constants of the domain too."
                if name is None else
                f"How many objects of type `{name}` does this problem have? Count objects of its "
                "subtypes and the constants of the domain too.")
    if kind == "effects":
        return (f"Which actions of this domain have the predicate `{name}` in their effects, added or "
                "deleted?")
    return ("Which objects does the goal of this problem name?" if name is None else
            f"Which objects of type `{name}`, or of one of its subtypes, does the goal of this problem name?")


def by_text(kind: str, name: str | None, domain: str, problem: str | None) -> list[str] | int:
    """The answer, read from the text."""
    dom = H.read_domain(domain)
    if kind == "effects":
        return sorted({o.action for o in dom.occs
                       if o.section == "effect" and o.kind == "pred" and o.head.low == name})
    prob = H.read_problem(problem, dom)
    types = prob.object_types(dom)
    mine = {o for o, t in types.items() if name is None or name in dom.ancestors(t)}
    if kind == "count":
        return len(mine)
    named = {a.low for o in prob.occs if o.section == "goal" for a in o.args if isinstance(a, H.Tok)}
    return sorted(mine & named)


UP = r'''
import json, sys, tempfile, os
from unified_planning.io import PDDLReader
from unified_planning.shortcuts import get_environment
get_environment().credits_stream = None
def names(e, out):
    if e.is_object_exp(): out.add(e.object().name.lower())
    for a in e.args: names(a, out)
    return out
def under(t, name):
    while t is not None:
        if t.name.lower() == name: return True
        t = t.father
    return name is None
for line in sys.stdin:
    r = json.loads(line)
    with tempfile.TemporaryDirectory() as d:
        for k in ("domain", "problem"): open(os.path.join(d, k), "w").write(r[k])
        p = PDDLReader().parse_problem(os.path.join(d, "domain"), os.path.join(d, "problem"))
    mine = {o.name.lower() for o in p.all_objects if under(o.type, r["name"])}
    if r["kind"] == "count": a = len(mine)
    elif r["kind"] == "goal": a = sorted(mine & set().union(*[names(g, set()) for g in p.goals]))
    else: a = sorted({x.name.lower() for x in p.actions for e in x.effects
                      if e.fluent.fluent().type.is_bool_type() and e.fluent.fluent().name.lower() == r["name"]})
    print(json.dumps(a), flush=True)
'''


def candidates(problems: list[dict]) -> dict[str, dict[str, list]]:
    """kind -> group -> the possible questions, in a fixed random order."""
    out: dict[str, dict[str, list]] = {k: {} for k in KINDS}
    for x in problems:
        dom = H.read_domain(x["domain"])
        prob = H.read_problem(x["problem"], dom)
        types = prob.object_types(dom)
        used = sorted({a for t in types.values() for a in dom.ancestors(t)} - {"object"}) or [None]
        for kind in ("count", "goal"):
            for name in used:
                a = by_text(kind, name, x["domain"], x["problem"])
                n = a if kind == "count" else len(a)
                if n >= 2 and (kind == "count" or n <= MOST):
                    out[kind].setdefault(x["group"], []).append({"kind": kind, "name": name, "x": x})
        if x["group"] not in out["effects"]:
            out["effects"][x["group"]] = [
                {"kind": "effects", "name": p, "x": x} for p in dom.predicates
                if 0 < len(by_text("effects", p, x["domain"], None)) < len(dom.actions)]
    for kind, groups in out.items():
        for g, qs in groups.items():
            B.rng_of("question", kind, g).shuffle(qs)
    return out


def write(root: Path, commit: str, which: str) -> None:
    from tools.trials import toolbox
    if MANIFEST[which].exists():
        raise SystemExit("HALT: the manifest exists; the items are fixed")
    problems = K.base(root) if which == "check" else [
        {"id": i["from"], "track": i["track"], "group": i["group"], "domain": i["domain"],
         "problem": i["problem"]} for i in B.load(root) if i["task"] == "problem validation" and i["valid"]]
    python = toolbox.check(root, commit) / "pddl-validator/.venv/bin/python"
    items, left_out, asked = [], [], set()
    for kind, groups in candidates(problems).items():
        chosen = [groups[g][i] for i in range(max(map(len, groups.values()))) for g in sorted(groups)
                  if i < len(groups[g])]                        # one of each group, then a second one
        n = 0
        for start in range(0, len(chosen), 60):
            batch = chosen[start:start + 60]
            if n >= EACH[which]:
                break
            r = subprocess.run([str(python), "-c", UP], capture_output=True, text=True, input="\n".join(
                json.dumps({"kind": q["kind"], "name": q["name"], "domain": q["x"]["domain"],
                            "problem": q["x"]["problem"]}) for q in batch) + "\n")
            answers = [json.loads(a) for a in r.stdout.splitlines()]
            if len(answers) != len(batch):
                raise SystemExit(f"HALT: the parser stopped: {r.stderr[-400:]}")
            for q, theirs in zip(batch, answers):
                x, ours = q["x"], by_text(kind, q["name"], q["x"]["domain"], q["x"]["problem"])
                name = f"question_{kind}_{(x['group'] if kind == 'effects' else x['id']).replace('/', '_')}_{q['name'] or 'object'}"
                if n >= EACH[which] or name in asked:
                    continue
                if ours != theirs:
                    left_out.append(f"{name}: {ours} by the text, {theirs} by the parser")
                    continue
                asked.add(name)
                n += 1
                items.append({"id": name, "track": x["track"], "group": x["group"], "from": x["id"],
                              "kind": kind, "name": q["name"], "answer": ours})
    MANIFEST[which].write_text(json.dumps({"tools_commit": commit, "items": items, "left_out": left_out},
                                          indent=0) + "\n")


def load(root: Path | None = None, which: str = "benchmark") -> list[dict]:
    """Every item with `question`, `domain` and `problem` (None for a question on the domain)."""
    root = root or main_checkout()
    texts = {x["id"]: x for x in K.base(root)} if which == "check" else {
        i["from"]: i for i in B.load(root) if i["task"] == "problem validation" and i["valid"]}
    out, bad = [], []
    for it in json.loads(MANIFEST[which].read_text())["items"]:
        x = texts[it["from"]]
        problem = None if it["kind"] == "effects" else x["problem"]
        if by_text(it["kind"], it["name"], x["domain"], problem) != it["answer"]:
            bad.append(it["id"])
        out.append({**it, "question": question(it["kind"], it["name"]), "domain": x["domain"], "problem": problem})
    if bad:
        raise SystemExit(f"HALT: the texts no longer give the recorded answer: {bad}")
    return out


def report(which: str) -> None:
    man = json.loads(MANIFEST[which].read_text())
    print(f"{which}: {len(man['items'])} questions")
    for k in KINDS:
        mine = [i for i in man["items"] if i["kind"] == k]
        size = sorted(i["answer"] if k == "count" else len(i["answer"]) for i in mine)
        print(f"  {k}: {len(mine)} on {len({i['group'] for i in mine})} domains and sets; the answer "
              f"{'is' if k == 'count' else 'has'} {size[0]} to {size[-1]}{'' if k == 'count' else ' names'}; "
              f"{dict(Counter(i['track'] for i in mine))}")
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
