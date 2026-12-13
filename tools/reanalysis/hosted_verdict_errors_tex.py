#!/usr/bin/env python3
"""LaTeX rows of the supplement's table of verdict errors, from development/NUMBERS.md.

    python -m tools.reanalysis.hosted_verdict_errors_tex [--out FILE]

Reads the two tables of `development/NUMBERS.md` that hold the verdict errors of the
hosted runs on the three checking tasks:

  "Hosted runs: verdict errors on the validation tasks"          (the four frontier models)
  "Hosted open models: verdict errors on the validation tasks"   (the six open-weight models)

Both are copies of the output of the frozen analyses. No trial is read and nothing is
graded again: each cell of the LaTeX table is a count of those tables, or the sum of the
two "no verdict" counts of one row (valid inputs and invalid inputs).

Writes `tools/reanalysis/out/tex/hosted_verdict_errors.tex`, the rows between \\midrule
and \\bottomrule of Table `tab:verdict-errors` in `paper/supplement_source.tex`: two rows
per model (no tools, tools) and, for each of domain checking, problem checking and plan
validation, three counts:

  1. valid inputs that the model calls invalid
  2. invalid inputs that the model calls valid
  3. answers with no verdict (valid and invalid inputs together)

The script halts when a model lacks one of its six rows, when the number of valid or
invalid inputs of a task is not the benchmark's, or when a count of the paper's RQ1
paragraph (GPT 6.2 Sol without tools) is not the one in the table.

Each model is its own corpus: the rows are never pooled, ranked or tested against each
other. `paper/supplement_source.tex` holds a pasted copy. Never edit a number in the tex
by hand.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
NUMBERS = REPO / "development" / "NUMBERS.md"
HEADINGS = ("#### Hosted runs: verdict errors on the validation tasks",
            "#### Hosted open models: verdict errors on the validation tasks")
NAMES = {"A": "GPT~6.2 Sol", "C": "Gemini~3.1 Pro", "D": "Claude Haiku~5.5",
         "E": "Claude Sonnet~5.5", "B": "Qwen3.6-35B", "I": "Qwen3.5-35B",
         "J": "Qwen3.5-122B", "K": "Qwen3.5-397B", "H": "Qwen3.6-27B",
         "N": "Nemotron-3-Nano-30B"}
ORDER = ("A", "C", "D", "E", "B", "I", "J", "K", "H", "N")
FRONTIER = ("A", "C", "D", "E")
TASKS = ("validate_domain", "validate_problem", "validate_plan")
INPUTS = {"validate_domain": (300, 60), "validate_problem": (300, 300),
          "validate_plan": (1500, 1500)}
ARMS = ("no tools", "tools")
COLS = ("run", "task", "arm", "valid inputs", "called invalid", "no verdict",
        "of which error rows", "of which over the visible cap", "invalid inputs",
        "called valid", "no verdict", "of which error rows", "of which over the visible cap")


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def table_after(lines: list[str], heading: str) -> list[list[str]]:
    """The cells of the first markdown table after `heading`."""
    hits = [i for i, line in enumerate(lines) if line.strip() == heading]
    if len(hits) != 1:
        halt(f"{len(hits)} headings {heading!r} in NUMBERS.md, expected 1")
    i = hits[0] + 1
    while i < len(lines) and not lines[i].startswith("|"):
        if lines[i].startswith("#"):
            halt(f"no table under {heading!r}")
        i += 1
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    if tuple(rows[0]) != COLS:
        halt(f"unexpected columns under {heading!r}: {rows[0]}")
    return rows[2:]


def load() -> dict:
    lines = NUMBERS.read_text().split("\n")
    cells: dict = {}
    for heading in HEADINGS:
        for r in table_after(lines, heading):
            run, task, arm = r[0], r[1], r[2]
            vals = [int(x) for x in r[3:]]
            key = (run, task, arm)
            if key in cells and cells[key] != vals:
                halt(f"two different rows for {key}")
            cells[key] = vals
    for run in ORDER:
        for task in TASKS:
            for arm in ARMS:
                v = cells.get((run, task, arm))
                if v is None:
                    halt(f"no row for {(run, task, arm)}")
                if (v[0], v[5]) != INPUTS[task]:
                    halt(f"{(run, task, arm)}: inputs {(v[0], v[5])}, expected {INPUTS[task]}")
    # The counts that the RQ1 paragraph of the paper states for GPT 6.2 Sol without tools.
    stated = {("A", "validate_domain", "no tools"): (81, 4),
              ("A", "validate_problem", "no tools"): (64, 3)}
    for key, (rej, acc) in stated.items():
        if (cells[key][1], cells[key][6]) != (rej, acc):
            halt(f"{key}: {(cells[key][1], cells[key][6])}, the paper states {(rej, acc)}")
    return cells


def render(cells: dict) -> str:
    out = []
    for run in ORDER:
        if run == "B":
            out.append("\\addlinespace")
        for a, arm in enumerate(ARMS):
            row = [NAMES[run] if a == 0 else "", "no tools" if arm == "no tools" else "tools"]
            for task in TASKS:
                v = cells[(run, task, arm)]
                row += [f"${v[1]}$", f"${v[6]}$", f"${v[2] + v[7]}$"]
            out.append(" & ".join(row) + " \\\\")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", type=Path,
                    default=REPO / "tools" / "reanalysis" / "out" / "tex" / "hosted_verdict_errors.tex")
    args = ap.parse_args(argv)
    tex = render(load())
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(tex)
    print(f"wrote {args.out} ({len(ORDER)} models)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
