#!/usr/bin/env python3
"""The compact table of the 8-page paper: one row per model, one column group per task.

    python -m tools.reanalysis.hosted_compact_table_tex [--source paper/main_long_with_notes.tex] [--out FILE]

Nothing is counted here. The script reads the rows of the two full tables of the long
text (Tables `tab:frontier` and `tab:hosted-open`, written by `hosted_runs_tex.py` and
`hosted_open_runs_tex.py` from the frozen outputs) and sets the same figures in another
layout, so the compact table cannot differ from the full ones:

  top     share of final answers right without tools and with tools, and the paired
          difference. A difference is bold when its interval excludes zero and the row
          has no dagger, which in the full tables means that it holds after Holm's
          correction; a dagger is kept as it is.
  bottom  share of tool-arm trials that called the task's tool, share that called it
          alone, and the share of tool-right trials whose final answer is wrong.

With `--layout calls` it writes the one-column table that the paper prints since the
shares of right answers and the lost results are drawn as figures
(`hosted_paper_figures.py`): for each model the share that called the task's tool on each
of the five tasks, and the share that called it alone on plan generation only.

It halts unless it finds 4 and 6 models with the five tasks each, in the order of the
full tables. The intervals and the counts stay in the full tables (the supplement).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
TASKS = ("solve", "validate\\_domain", "validate\\_problem", "validate\\_plan", "simulate")
HEADS = ("plan generation", "domain validation", "problem validation", "plan validation",
         "plan simulation")
GROUPS = (("tab:frontier", 4), ("tab:hosted-open", 6))
NUM = r"\$([+\-]?[\d.]+)\$"
INTERVAL = r"\[([+\-]?[\d.]+),\\,([+\-]?[\d.]+)\]"


def halt(msg: str) -> None:
    raise SystemExit("HALT: " + msg)


def table_rows(tex: str, label: str) -> list[str]:
    """The data rows of the tabular that precedes `\\label{label}`."""
    end = tex.find("\\label{" + label + "}")
    if end < 0 or tex.count("\\label{" + label + "}") != 1:
        halt(f"expected one \\label{{{label}}}")
    start = tex.rfind("\\begin{tabular}", 0, end)
    stop = tex.find("\\end{tabular}", start)
    if start < 0 or not start < stop < end:
        halt(f"no tabular before \\label{{{label}}}")
    return [l for l in tex[start:stop].split("\n") if "\\emph{" in l and l.count("&") == 8]


def parse_row(line: str) -> dict:
    c = [x.strip() for x in line.rstrip().removesuffix("\\\\").split("&")]
    task = re.search(r"\\emph\{([^}]*)\}", c[1]).group(1)
    lo, hi = (float(x) for x in re.search(INTERVAL, c[4]).groups())
    dagger = "\\dagger" in c[4]
    return {"name": c[0], "task": task,
            "no_tools": re.search(NUM, c[2]).group(1), "tools": re.search(NUM, c[3]).group(1),
            "diff": re.search(NUM, c[4]).group(1), "dagger": dagger,
            "holds": (lo > 0 or hi < 0) and not dagger,
            "called": re.search(NUM, c[5]).group(1), "alone": re.search(NUM, c[6]).group(1),
            "lost": re.search(NUM, c[8]).group(1)}


def models(rows: list[dict], n_models: int, label: str) -> list[dict]:
    if len(rows) != 5 * n_models:
        halt(f"{label}: {len(rows)} rows, expected {5 * n_models}")
    out = []
    for m in range(n_models):
        rs = rows[5 * m:5 * m + 5]
        if tuple(r["task"] for r in rs) != TASKS:
            halt(f"{label}: model {m + 1} does not have the five tasks in order")
        a, b = rs[0]["name"], rs[1]["name"]
        # a long name is set on two lines in the full tables; join it as the prose has it
        name = a if not b else (a + b if a.endswith("-") else a + ("~" if "~" not in b else " ") + b)
        if not name or any(r["name"] for r in rs[2:]):
            halt(f"{label}: cannot read the name of model {m + 1}")
        out.append({"name": name, "cells": rs})
    return out


def diff_cell(r: dict) -> str:
    if r["holds"]:
        return f"$\\mathbf{{{r['diff']}}}$"
    return f"${r['diff']}$" + ("$^{\\dagger}$" if r["dagger"] else "")


def tabular(groups: list[list[dict]], sub: str, cell) -> list[str]:
    head = " & ".join(f"\\multicolumn{{3}}{{c}}{{{h}}}" for h in HEADS)
    rules = "".join(f"\\cmidrule(lr){{{2 + 3 * i}-{4 + 3 * i}}}" for i in range(5))
    out = ["\\begin{tabular}{@{}l" + "rrr" * 5 + "@{}}", "\\toprule", " & " + head + " \\\\",
           rules, "\\textbf{LLM} & " + " & ".join([sub] * 5) + " \\\\", "\\midrule"]
    for gi, group in enumerate(groups):
        if gi:
            out.append("\\addlinespace")
        for m in group:
            out.append(m["name"] + " & " + " & ".join(cell(r) for r in m["cells"]) + " \\\\")
    return out + ["\\bottomrule", "\\end{tabular}"]


def render(tex: str) -> str:
    groups = [models([parse_row(l) for l in table_rows(tex, label)], n, label)
              for label, n in GROUPS]
    top = tabular(groups, "none & tools & diff.",
                  lambda r: f"${r['no_tools']}$ & ${r['tools']}$ & {diff_cell(r)}")
    bottom = tabular(groups, "called & alone & lost",
                     lambda r: f"${r['called']}$ & ${r['alone']}$ & ${r['lost']}$")
    return "\n".join(top + ["", "\\vspace{3pt}", ""] + bottom) + "\n"


CALLS_HEADS = ("gen.", "dom.", "prob.", "val.", "sim.")
CALLS_NAMES = {"Claude Haiku~5.5": "Haiku~5.5", "Claude Sonnet~5.5": "Sonnet~5.5",
               "Nemotron-3-Nano-30B": "Nemotron"}


def render_calls(tex: str) -> str:
    """The one-column table: `called` on the five tasks, `alone` on plan generation."""
    groups = [models([parse_row(l) for l in table_rows(tex, label)], n, label)
              for label, n in GROUPS]
    out = ["\\begin{tabular}{@{}lrrrrrr@{}}", "\\toprule",
           " & \\multicolumn{2}{c}{" + CALLS_HEADS[0] + "} & "
           + " & ".join(CALLS_HEADS[1:]) + " \\\\",
           "\\cmidrule(lr){2-3}",
           "\\textbf{LLM} & called & alone & " + " & ".join(["called"] * 4) + " \\\\",
           "\\midrule"]
    for gi, group in enumerate(groups):
        if gi:
            out.append("\\addlinespace")
        for m in group:
            c = m["cells"]
            cells = [c[0]["called"], c[0]["alone"]] + [r["called"] for r in c[1:]]
            out.append(CALLS_NAMES.get(m["name"], m["name"]) + " & "
                       + " & ".join(f"${v}$" for v in cells) + " \\\\")
    return "\n".join(out + ["\\bottomrule", "\\end{tabular}"]) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", type=Path, default=REPO / "paper" / "main_long_with_notes.tex",
                    help="the tex file that holds the two full tables")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--layout", choices=("full", "calls"), default="full",
                    help="full: the two fifteen-column tabulars; calls: the one-column "
                         "table of the paper (called on five tasks, alone on plan generation)")
    args = ap.parse_args(argv)
    text = (render_calls if args.layout == "calls" else render)(args.source.read_text())
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text)
        print(f"wrote {args.out}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
