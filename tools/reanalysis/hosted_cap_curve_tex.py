#!/usr/bin/env python3
"""LaTeX rows of the supplement's tables of the recount under smaller output limits.

    python -m tools.reanalysis.hosted_cap_curve_tex [--out-dir DIR]

Reads two tables of the block "Output-cap curve of the hosted runs" of
`development/NUMBERS.md`, which `tools/reanalysis/hosted_cap_curve.py` generated:

  "1. Right answers, recounted under each output cap"                    (the five-task benchmark)
  "4. PlanBench: right answers, recounted under each output cap (of 600)"

No trial is read and nothing is counted again: each cell of the LaTeX tables is a pair of
counts of those tables, the arm without tools and the arm with tools, written `a / b`.

The recount is post hoc and descriptive. An answer counts under a limit when it is right
(the registered grade) and every response of its trial is within the limit, thinking and
answer together. No model was run under a smaller limit, so no column is the result of a
capped run.

Writes three files to `tools/reanalysis/out/tex/`, the rows between \\midrule and
\\bottomrule of three tables of `paper/supplement_source.tex`:

  hosted_cap_curve_frontier.tex   Table `tab:cap-frontier`   four frontier models, five tasks
  hosted_cap_curve_open.tex       Table `tab:cap-open`       six open-weight models, five tasks
  hosted_cap_curve_planbench.tex  Table `tab:cap-planbench`  ten models, two domains

The script halts when a model lacks a row, when the trials of a task are not the
benchmark's, when a count rises as the limit shrinks, or when one of the counts that the
paper's section on token consumption states is not the one in the table.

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
H_TASKS = "#### 1. Right answers, recounted under each output cap"
H_PB = "#### 4. PlanBench: right answers, recounted under each output cap (of 600)"
CAPS = ("1,024", "2,048", "4,096", "6,144", "8,192", "16,384", "as run")
FRONTIER = ("GPT 6.2 Sol", "Gemini 3.1 Pro", "Claude Haiku 5.5", "Claude Sonnet 5.5")
OPEN = ("Qwen3.6-35B", "Qwen3.5-35B", "Qwen3.5-122B", "Qwen3.5-397B", "Qwen3.6-27B",
        "Nemotron-3-Nano-30B")
TEX_NAME = {"GPT 6.2 Sol": "GPT~6.2 Sol", "Gemini 3.1 Pro": "Gemini~3.1 Pro",
            "Claude Haiku 5.5": "Claude Haiku~5.5", "Claude Sonnet 5.5": "Claude Sonnet~5.5"}
TASKS = (("solve", 300), ("validate_domain", 360), ("validate_problem", 600),
         ("validate_plan", 3000), ("simulate", 300))
DOMAINS = ("Blocksworld", "Mystery")
ARMS = ("no tools", "tools")


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def table_after(lines: list[str], heading: str, header: tuple[str, ...]) -> list[list[str]]:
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
    if tuple(rows[0]) != header:
        halt(f"unexpected columns under {heading!r}: {rows[0]}")
    return rows[2:]


def num(s: str) -> int:
    return int(s.replace(",", ""))


def falling(counts: list[int], where: str) -> None:
    if any(a > b for a, b in zip(counts, counts[1:])):
        halt(f"{where}: a count rises as the limit shrinks: {counts}")


def load() -> tuple[dict, dict]:
    lines = NUMBERS.read_text().split("\n")
    tasks: dict = {}
    for r in table_after(lines, H_TASKS, ("model", "task", "arm", "trials") + CAPS):
        counts = [num(x) for x in r[4:]]
        falling(counts, f"{r[0]} {r[1]} {r[2]}")
        tasks[(r[0], r[1], r[2])] = (num(r[3]), counts)
    pb: dict = {}
    for r in table_after(lines, H_PB, ("model", "domain", "arm") + CAPS):
        counts = [num(x) for x in r[3:]]
        falling(counts, f"{r[0]} {r[1]} {r[2]}")
        pb[(r[0], r[1], r[2])] = counts
    for model in FRONTIER + OPEN:
        for task, trials in TASKS:
            for arm in ARMS:
                v = tasks.get((model, task, arm))
                if v is None:
                    halt(f"no row for {(model, task, arm)}")
                if v[0] != trials:
                    halt(f"{(model, task, arm)}: {v[0]} trials, expected {trials}")
        for dom in DOMAINS:
            for arm in ARMS:
                if (model, dom, arm) not in pb:
                    halt(f"no PlanBench row for {(model, dom, arm)}")
    # The counts that the section on token consumption states (as run; under 4,096).
    k4, run = CAPS.index("4,096"), CAPS.index("as run")
    stated = [
        (tasks[("Gemini 3.1 Pro", "solve", "no tools")][1], (299, 208)),
        (tasks[("Gemini 3.1 Pro", "solve", "tools")][1], (299, 295)),
        (tasks[("GPT 6.2 Sol", "solve", "no tools")][1], (299, 299)),
        (pb[("Gemini 3.1 Pro", "Mystery", "no tools")], (598, 300)),
    ]
    for counts, (as_run, under) in stated:
        if (counts[run], counts[k4]) != (as_run, under):
            halt(f"the paper states {(as_run, under)}, the table has {(counts[run], counts[k4])}")
    if pb[("Gemini 3.1 Pro", "Mystery", "tools")][k4] != 585:
        halt("the paper states 585 for Gemini on Mystery with tools under 4,096")
    return tasks, pb


def pair(a: list[int], b: list[int]) -> list[str]:
    return [f"${x}$ / ${y}$" for x, y in zip(a, b)]


def rows_tasks(tasks: dict, models: tuple[str, ...]) -> str:
    out = []
    for m, model in enumerate(models):
        if m:
            out.append("\\addlinespace")
        for t, (task, trials) in enumerate(TASKS):
            name = TEX_NAME.get(model, model) if t == 0 else ""
            cells = pair(tasks[(model, task, "no tools")][1], tasks[(model, task, "tools")][1])
            out.append(" & ".join([name, "\\emph{" + task.replace("_", "\\_") + "}",
                                   f"${trials:,}$".replace(",", "{,}")] + cells) + " \\\\")
    return "\n".join(out) + "\n"


def rows_pb(pb: dict) -> str:
    out = []
    for m, model in enumerate(FRONTIER + OPEN):
        if model == OPEN[0]:
            out.append("\\addlinespace")
        for d, dom in enumerate(DOMAINS):
            name = TEX_NAME.get(model, model) if d == 0 else ""
            dom_name = "Blocksworld" if dom == "Blocksworld" else "Mystery Blocksworld"
            cells = pair(pb[(model, dom, "no tools")], pb[(model, dom, "tools")])
            out.append(" & ".join([name, dom_name] + cells) + " \\\\")
    return "\n".join(out) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out-dir", type=Path, default=REPO / "tools" / "reanalysis" / "out" / "tex")
    args = ap.parse_args(argv)
    tasks, pb = load()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, text in (("hosted_cap_curve_frontier.tex", rows_tasks(tasks, FRONTIER)),
                       ("hosted_cap_curve_open.tex", rows_tasks(tasks, OPEN)),
                       ("hosted_cap_curve_planbench.tex", rows_pb(pb))):
        (args.out_dir / name).write_text(text)
        print(f"wrote {args.out_dir / name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
