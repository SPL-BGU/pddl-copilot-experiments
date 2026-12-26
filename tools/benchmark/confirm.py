#!/usr/bin/env python3
"""Every reference answer of the benchmark, asked again of the tools at one commit.

    python -m tools.benchmark.confirm --tools-commit C [--part K --of N]

The items were confirmed by our validator and VAL when they were made. Trials may use a later commit
of the tools, so the tools' side is asked again at that commit: the verdict of the 880 validation
items, with the failing step of an invalid plan, and the state of the 225 simulation items, and the
same for the check items. VAL's binary is one file with a fixed checksum and is not asked again.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.benchmark import check_items as K
from tools.benchmark import hard as D
from tools.benchmark import simulation as SIM
from tools.benchmark import validation as B
from tools.pilot.problems import main_checkout
from tools.trials import toolbox


def wrong(root: Path, plugins: Path, part: int = 1, of: int = 1) -> tuple[int, list[str]]:
    """How many items were asked, and the ids on which the tools do not give the reference."""
    v = B.Validator(plugins)

    def verdict(it):
        if it["task"] == "plan validation":
            o = v.plan(it["domain"], it["problem"], it["plan"])
            ok = o["valid"] is it["valid"] and (it["valid"] or o["step"] == it["fails_at"])
        else:
            ok = v.file(it["domain"], it["problem"]).get("valid") is it["valid"]
        return None if ok else it["id"]

    def state(it):
        o = v.ask("get_state_transition", it["domain"], it["problem"], it["plan"])
        ok = o.get("final_state") and SIM.same(SIM.read_state(it["state"]),
                                               SIM.read_state(SIM.state_text(o["final_state"])))
        return None if ok else it["id"]

    todo = [(verdict, i) for i in B.load(root) + K.load(root) + D.load(root)] + \
        [(state, i) for w in SIM.MANIFEST for i in SIM.load(root, w)]
    todo = todo[part - 1::of]
    with ThreadPoolExecutor(1 if of > 1 else 4) as ex:
        out = [x for x in ex.map(lambda t: t[0](t[1]), todo) if x]
    v.close()
    return len(todo), out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tools-commit", required=True)
    ap.add_argument("--part", type=int, default=1)
    ap.add_argument("--of", type=int, default=1)
    a = ap.parse_args()
    root = main_checkout()
    n, bad = wrong(root, toolbox.check(root, a.tools_commit), a.part, a.of)
    print(f"{n - len(bad)} of {n} items confirmed at {a.tools_commit}; not confirmed: {bad or 'none'}")
    raise SystemExit(bool(bad))


if __name__ == "__main__":
    main()
