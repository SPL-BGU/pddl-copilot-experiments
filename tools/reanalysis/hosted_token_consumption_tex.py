#!/usr/bin/env python3
"""LaTeX rows of the paper's token-consumption table, from the output of `hosted_token_consumption.py`.

    python -m tools.reanalysis.hosted_token_consumption_tex --json FILE [--out FILE]

Reads only `hosted_token_consumption.json`, the output of the post hoc script
`hosted_token_consumption.py` (which joins the stored token counts of the hosted runs to
the grades of the frozen analyses and halts unless it reproduces every cell's counts).
That output is kept outside this repository for now, so the file is named on the command
line. Nothing is counted again here: each cell is a figure of that file, formatted.

Writes `tools/reanalysis/out/tex/hosted_token_consumption_main.tex`, the rows between
\\midrule and \\bottomrule of Table `tab:tokens` in `paper/main.tex`. One row per model
and task, the frontier models first and then the hosted open-weight models in the order
of their tables, with the columns

  1. mean tokens per trial without tools (input, thinking and answer together)
  2. the same with the tools offered
  3. tools over no tools, all tokens (ratio, 95% interval over the domains)
  4. tools over no tools, thinking tokens (ratio, 95% interval); a dash where the model
     runs with thinking off
  5. tools over no tools, generated tokens, thinking and answer (ratio, 95% interval)
  6. right answers whose every response is within 4,096 output tokens, without tools
  7. the same with tools

Columns 6 and 7 are a recount of the same stored answers, not the result of a run under
that cap. A model of the hosted group that the output does not hold gets one row that
says its trials are still being collected. A model outside the two groups never gets a
row.

Post hoc and descriptive: nothing here is a registered figure. Each model is its own
corpus: the rows are never pooled, ranked or tested against each other. `paper/main.tex`
holds a pasted copy. Never edit a number in the tex by hand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tools.reanalysis.frontier55_tex import Halt, task_tex
from tools.reanalysis.hosted_open_runs_tex import GROUP, name_cell

HERE = Path(__file__).resolve().parent
FRONTIER = (("A", "GPT~6.2 Sol"), ("C", "Gemini~3.1 Pro"), ("D", "Claude Haiku~5.5"),
            ("E", "Claude Sonnet~5.5"))
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
CAP = "4096"
PENDING = (r"\multicolumn{9}{@{}l}{%s: \emph{trials are still being collected; the rows "
           r"are added when both arms are complete}} \\")


def _ratio(b) -> str:
    est, lo, hi = b
    return f"${est:.2f}$ {{\\scriptsize$[{lo:.2f},\\,{hi:.2f}]$}}"


def _total(arm: dict) -> float:
    return arm["input"] + arm["thinking"] + arm["answer"]


def _model_rows(run: str, name: str, rec: dict) -> list:
    if set(rec["tasks"]) != set(TASKS):
        raise Halt(f"{name}: the output does not hold the five tasks")
    out = []
    for ti, t in enumerate(TASKS):
        c = rec["tasks"][t]
        nt, wt, pt = c["arms"]["no-tools"], c["arms"]["tools"], c["per_trial"]
        if nt["n"] != wt["n"]:
            raise Halt(f"{name}/{t}: the two arms hold different numbers of trials")
        # the ratio of all tokens is the ratio of the two totals shown beside it
        if abs(_total(wt) / _total(nt) - pt["all"][0]) > 0.005:
            raise Halt(f"{name}/{t}: the totals and the ratio of all tokens disagree")
        thinking = _ratio(pt["thinking"]) if nt["thinking"] > 0 else "--"
        out.append(" & ".join([
            name_cell(run, name, ti), task_tex(t),
            f"${_total(nt):,.0f}$".replace(",", "{,}"), f"${_total(wt):,.0f}$".replace(",", "{,}"),
            _ratio(pt["all"]), thinking, _ratio(pt["generated"]),
            f"${c['caps']['no-tools'][CAP]}$", f"${c['caps']['tools'][CAP]}$"]) + r" \\")
    return out


def rows(res: list) -> str:
    by = {r["run"]: r for r in res}
    if len(by) != len(res):
        raise Halt("a run is listed twice in the output")
    wanted = [(run, name, True) for run, name in FRONTIER] + \
             [(run, name, False) for run, name, _ in GROUP]
    extra = set(by) - {w[0] for w in wanted}
    if extra:
        raise Halt(f"the output holds runs outside the two groups: {sorted(extra)}")
    out = []
    for i, (run, name, frontier) in enumerate(wanted):
        if run in by:
            out.extend(_model_rows(run, name, by[run]))
        elif frontier:
            raise Halt(f"Run {run} ({name}) is not in the output")
        else:
            out.append(PENDING % name)
        if i < len(wanted) - 1:
            out.append(r"\addlinespace")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--out", type=Path,
                    default=HERE / "out" / "tex" / "hosted_token_consumption_main.tex")
    args = ap.parse_args(argv)
    text = rows(json.loads(args.json.read_text()))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Halt as e:
        print(f"HALT: {e}", file=sys.stderr)
        sys.exit(2)
