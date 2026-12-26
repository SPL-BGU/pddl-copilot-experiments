"""Plan generation in the runner: the pilot's 24 problems, 20 hard ones, or the benchmark's 410.

    python -m tools.trials.generation write     # once: the checksums of the numeric problems

The benchmark's problems are the 150 of the classical track (`tools/benchmark/classical.py`) and
the 260 of the numeric track of IPC 2026, comments removed. The classical track has a manifest of
its own; `tools/benchmark/manifest_numeric.json` holds the checksums of the numeric one, and
`items` halts on any difference. As in the validation tasks, the folder that the LLM sees is a
checksum of the id: a name such as `large_3` or an IPC file name would say more than the problem.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from tools.benchmark import classical as C
from tools.benchmark import hard as D
from tools.benchmark import validation as B
from tools.pilot import problems as P
from tools.trials.validation import folder_of

NUMERIC = Path(B.__file__).with_name("manifest_numeric.json")


def numeric(root: Path) -> list[dict]:
    return [{"id": "n_" + key.replace("/", "_"), "track": "numeric", "set": s, "size": None,
             "name": key.split("/", 1)[1], "domain_text": d, "problem_text": p,
             "domain_sha256": B.sha(d), "problem_sha256": B.sha(p)}
            for key, (s, d, p) in B.numeric_base(root).items()]


def checksums(items: list[dict]) -> dict:
    return {p["id"]: [p["domain_sha256"], p["problem_sha256"]] for p in items}


def items(root: Path, which: str = "check") -> list[dict]:
    """The problems to solve: the pilot's ("check"), those of `hard.py`, or the benchmark's."""
    if which == "check":
        return P.load(root)
    if which == "hard":
        return [{"id": x["id"], "track": x["track"], "set": x["group"], "size": x["size"], "name": x["id"],
                 "domain_text": x["domain"], "problem_text": x["problem"], "domain_sha256": B.sha(x["domain"]),
                 "problem_sha256": B.sha(x["problem"]), "items": which, "folder": folder_of(x["id"])}
                for x in D.base(root)]
    out = [{"id": p["id"], "track": "classical", "set": p["domain"], "size": p["size"],
            "name": p["id"], "domain_text": p["domain_text"], "problem_text": p["problem_text"],
            "domain_sha256": B.sha(p["domain_text"]), "problem_sha256": B.sha(p["problem_text"])}
           for p in C.load(root)]
    num = numeric(root)
    if checksums(num) != json.loads(NUMERIC.read_text()):
        raise SystemExit(f"HALT: the numeric problems differ from {NUMERIC.name}")
    return [{**p, "items": which, "folder": folder_of(p["id"])} for p in out + num]


HEAD = ("track or size | LLM | setting | rows | valid | planner called | valid planner plan | of "
        "those not delivered | LLM validated | cut | too long | requests | output tokens")


def report_lines(rows: list[dict]) -> list[str]:
    """One line for each size of the classical track and one for the numeric track."""
    out, groups = [], {}
    for r in rows:
        groups.setdefault(f"classical, {r['size']}" if r["track"] == "classical" else "numeric", []).append(r)
    for g in sorted(groups, key=lambda g: ("small", "medium", "large").index(g.split(", ")[1])
                    if ", " in g else 9):
        mine, n = groups[g], Counter()
        for r in mine:
            n["valid"] += r["delivered_valid"] is True
            n["called"] += r["planner_called"]
            n["tool valid"] += r["planner_plan_valid"] is True
            n["lost"] += r["planner_plan_valid"] is True and r["delivered_valid"] is not True
            n["validated"] += r["llm_validated"]
            n["cut"] += r["ending"] in ("cut", "turns", "timeout", "failed")
            n["too long"] += r["ending"] in ("too_long", "refused")
            n["requests"] += r["n_requests"]
            n["out"] += r["output_tokens"]
        out.append(" | ".join(str(x) for x in (
            g, mine[0]["llm"], mine[0]["setting"], len(mine), n["valid"], n["called"],
            n["tool valid"], n["lost"], n["validated"], n["cut"], n["too long"], n["requests"],
            n["out"])))
    return out


if __name__ == "__main__":
    if sys.argv[1:] != ["write"] or NUMERIC.exists():
        raise SystemExit(__doc__ if not NUMERIC.exists() else "HALT: the manifest exists; the problems are fixed")
    NUMERIC.write_text(json.dumps(checksums(numeric(P.main_checkout())), indent=0) + "\n")
