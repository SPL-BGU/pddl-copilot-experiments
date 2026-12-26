#!/usr/bin/env python3
"""Check problems as hard as the benchmark's, none of them in it (roadmap item 10).

    python -m tools.benchmark.hard write [--tools-commit C]    # once; needs VAL
    python -m tools.benchmark.hard build                       # the files, on another machine
    python -m tools.benchmark.hard report

The first check items are easy: an LLM can be right on all of them and still fail on the
benchmark. These show before the freeze whether a task has room for a difference. Twenty problems,
one medium and one large of each classical domain, from the benchmark's generators with the
parameters of its third problem of that size and seeds of their own (7001 up). From them come
problem validation, plan validation and plan simulation items, by the benchmark's own builders.
Plans are the planner's, within 120 s; a problem without one is asked for a plan and for its
validity only. There are no domain items: the ten domains are the benchmark's.

As for the benchmark, the generated files are not committed; `build` makes them again and halts on
a difference. Needs `python -m tools.benchmark.classical fetch` once.
"""
from __future__ import annotations

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.benchmark import classical as C
from tools.benchmark import validation as B
from tools.pilot.problems import main_checkout

HERE = Path(__file__).parent
PROBLEMS = HERE / "manifest_hard_problems.json"
MANIFEST = HERE / "manifest_hard.json"
PLANS = HERE / "hard_plans.json"
SIZES = ("medium", "large")
PLAN_LIMIT_S = 120


def specs() -> list[dict]:
    return [{"id": f"h_{d}_{size}", "domain": d, "size": size, "seed": 7001 + 10 * i + j,
             "params": dict(zip((f.lstrip("-") for f in flags.split()), sizes[size][2]))}
            for i, (d, (flags, sizes)) in enumerate(C.SPEC.items()) for j, size in enumerate(SIZES)]


def folder(root: Path) -> Path:
    return root / "results" / "benchmark" / "hard"


def build(root: Path) -> list[dict]:
    src, out = C.check_source(root), folder(root)
    out.mkdir(parents=True, exist_ok=True)
    known = {C.sha(C.body(f.read_text())) for d in C.SPEC for f in (src / d).glob("**/*.pddl")
             if f.name != "domain.pddl"} | {C.sha(C.body(p["problem_text"])) for p in C.load(root)}
    made = []
    for p in specs():
        text = C.generate_one(src, p)
        if C.sha(C.body(text)) in known or len(text.encode()) > C.MAX_BYTES:
            raise SystemExit(f"HALT: {p['id']}: a known problem, or too long")
        (out / f"{p['id']}.pddl").write_text(text)
        domain = C.strip_comments((src / p["domain"] / "domain.pddl").read_text())
        (out / f"{p['domain']}.domain.pddl").write_text(domain)
        made.append({**p, "sha256": C.sha(text), "domain_sha256": C.sha(domain)})
    return made


def base(root: Path) -> list[dict]:
    """The twenty problems as the builders take them. Halts on a missing or changed file."""
    out = []
    for p in json.loads(PROBLEMS.read_text()):
        prob, dom = folder(root) / f"{p['id']}.pddl", folder(root) / f"{p['domain']}.domain.pddl"
        if not prob.is_file() or C.sha(prob.read_text()) != p["sha256"] \
                or not dom.is_file() or C.sha(dom.read_text()) != p["domain_sha256"]:
            raise SystemExit(f"HALT: {p['id']}: no file, or not the manifest's; run `build`")
        out.append({"id": p["id"], "track": "classical", "group": p["domain"], "size": p["size"],
                    "domain": dom.read_text(), "problem": prob.read_text()})
    return out


def load(root: Path | None = None) -> list[dict]:
    """The validation items with their texts, as `validation.load` gives the benchmark's."""
    root = root or main_checkout()
    return B.with_texts(json.loads(MANIFEST.read_text()), json.loads(PLANS.read_text()),
                        {x["id"]: (x["domain"], x["problem"]) for x in base(root)})


def write(root: Path, commit: str) -> None:
    from tools.pilot.planner_alone import call
    from tools.trials import toolbox
    if MANIFEST.exists():
        raise SystemExit("HALT: the manifest exists; the items are fixed. Use `build`")
    PROBLEMS.write_text(json.dumps(build(root), indent=1) + "\n")
    plugins, problems = toolbox.check(root, commit), base(root)

    def plan(x):
        out = folder(root)
        r = call(plugins, "pddl-solver", ["solve", "classic_planner", str(out / f"{x['group']}.domain.pddl"),
                                          str(out / f"{x['id']}.pddl")],
                 {"PDDL_TIMEOUT": str(PLAN_LIMIT_S)}, PLAN_LIMIT_S + 60)
        print(f"{x['id']}: {r.get('status')} {len(r.get('plan') or [])}", flush=True)
        return {**x, "plan": r.get("plan"), "plan_by": "planner"}

    with ThreadPoolExecutor(3) as ex:
        problems = list(ex.map(plan, problems))
    man, plans = B.make(root, commit, problems, domains=())
    MANIFEST.write_text(json.dumps(man, indent=1) + "\n")
    PLANS.write_text(json.dumps(plans, indent=0) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("write", "build", "report"))
    ap.add_argument("--tools-commit", default="52e9317")
    a = ap.parse_args()
    root = main_checkout()
    if a.command == "write":
        write(root, a.tools_commit)
    elif a.command == "build" and build(root) != json.loads(PROBLEMS.read_text()):
        raise SystemExit("HALT: the generated files differ from the manifest")
    B.report(MANIFEST)


if __name__ == "__main__":
    main()
