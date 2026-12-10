#!/usr/bin/env python3
"""LaTeX rows of the paper's frontier table, from the output of the hosted runs' analysis.

    python -m tools.reanalysis.hosted_runs_tex --json FILE [--out FILE]

Reads only the output file (`hosted_runs.json`) that the frozen analysis of the hosted
runs wrote for the registration `development/reference/hosted_gpt_qwen_prereg.md`.
That analysis and its output are kept outside this repository for now, so the file is
named on the command line. No trial is read and no number is computed again: each cell
is a figure of that file, formatted. The script halts unless the file is the live
output of the frozen package.

Writes `tools/reanalysis/out/tex/hosted_runs_main.tex`, the rows between \\midrule and
\\bottomrule of Table `tab:frontier` in `paper/main.tex`: twenty rows, four models by
five tasks in the paper's order, with the columns of the earlier Claude table
(`frontier55_tex.py`):

  1. delivered right, no tools (%, 95% interval)
  2. delivered right, tools offered (%, 95% interval)
  3. tools minus no tools, paired on the trial (points, 95% interval); a dagger where
     the reading carries the words "not after Holm"
  4. the right tool was called, alone or with others (% of the classed tool-arm
     trials, 95% interval), the "called" measure of Table `tab:hosted-open`
  5. exactly the right tool called, and no other (% of the classed tool-arm trials;
     no interval, as in Table `tab:hosted-open`: with both intervals the table is
     wider than the page; the intervals are in `development/NUMBERS.md`)
  6. tool right and final answer wrong: count / tool-right trials, and the share (%)

Column 4 was added on 2026-12-10 (review item I) so that both tables show the same two
measures of tool choice. The script halts unless each of the two shares is the share its
class counts give ("called" is right only plus right with another tool).

Each model is its own corpus: the rows are never pooled, ranked or tested against each
other or against an open-weight model. `paper/main.tex` holds a pasted copy; after a
new output, run this again and paste again. Never edit a number in the tex by hand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tools.reanalysis.frontier55_tex import Halt, diff, not_after_holm, task_tex
from tools.reanalysis.rq1_tex import ci

HERE = Path(__file__).resolve().parent
FROZEN = "8353f75e0f1e069ef9a5af8478c564f5ba42b876036aae83a7c3ac0bb91f4927"
MODELS = (("gpt-6.2-sol", "GPT~6.2 Sol"), ("gemini-3.1-pro-preview", "Gemini~3.1 Pro"),
          ("claude-haiku-5-5", "Claude Haiku~5.5"), ("claude-sonnet-5-5", "Claude Sonnet~5.5"))
# A name is set on two lines (the first two task rows), as the long name of Table
# `tab:hosted-open` is: with the "called" column a one-line name makes the table wider
# than the page.
TEX_NAME_LINES = {"gpt-6.2-sol": ("GPT", "6.2 Sol"),
                  "gemini-3.1-pro-preview": ("Gemini", "3.1 Pro"),
                  "claude-haiku-5-5": ("Claude", "Haiku~5.5"),
                  "claude-sonnet-5-5": ("Claude", "Sonnet~5.5")}
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
ARMS = ("no-tools", "tools")


def read_output(path: Path) -> dict:
    """The analysis output, or a halt when it is not the frozen live one."""
    res = json.loads(path.read_text())
    if res.get("package_sha256") != FROZEN or res.get("mode") != "live":
        raise Halt(f"{path} is not the live output of the hosted runs' frozen package")
    return res


def _keyed(res: dict, name: str, key, want: set) -> dict:
    """The cells of the four models in one block of the output, each exactly once. Cells
    of other runs (an open model) are passed over; they are not this table's."""
    models = {m for m, _ in MODELS}
    cells = [x for x in res[name] if x["model"] in models]
    out = {key(x): x for x in cells}
    if len(out) != len(cells) or set(out) != want:
        raise Halt(f"the output does not hold the {len(want)} cells of \"{name}\" "
                   f"(four models, five tasks)")
    return out


def rows(res: dict) -> str:
    """The twenty rows. Halts when a cell is missing, doubled or of another task."""
    cells = {(m, t) for m, _ in MODELS for t in TASKS}
    rates = _keyed(res, "rates", lambda r: (r["model"], r["task"], r["arm"]),
                   {(m, t, a) for m, t in cells for a in ARMS})
    cons = _keyed(res, "contrasts", lambda c: (c["model"], c["task"]), cells)
    choice = _keyed(res, "tool_choice", lambda c: (c["model"], c["task"]), cells)
    lost = _keyed(res, "tool_right_answer_wrong", lambda c: (c["model"], c["task"]), cells)
    out = []
    for mi, (m, name) in enumerate(MODELS):
        for ti, t in enumerate(TASKS):
            c, w = cons[(m, t)], lost[(m, t)]
            if w["answer_wrong"]["n"] != w["n_tool_right"]:
                raise Halt(f"{m}/{t}: the share of wrong answers is not over the tool-right "
                           f"trials")
            ch = choice[(m, t)]
            n, k = ch["n_classed"], ch["counts"]
            if (sum(k.values()) != n or ch["right_called"]["n"] != n
                    or ch["exactly_right"]["n"] != n
                    or abs(ch["right_called"]["est"]
                           - 100.0 * (k["right_only"] + k["right_plus"]) / n) > 1e-9
                    or abs(ch["exactly_right"]["est"] - 100.0 * k["right_only"] / n) > 1e-9):
                raise Halt(f"{m}/{t}: a share of tool choice is not the share its class "
                           f"counts give")
            out.append(" & ".join([
                TEX_NAME_LINES[m][ti] if ti < 2 else "", task_tex(t),
                ci(rates[(m, t, "no-tools")]), ci(rates[(m, t, "tools")]),
                diff(c) + ("$^{\\dagger}$" if not_after_holm(c) else ""),
                ci(ch["right_called"]), f"${ch['exactly_right']['est']:.1f}$",
                f"${w['n_answer_wrong']}$ / ${w['n_tool_right']}$",
                f"${w['answer_wrong']['est']:.1f}$"]) + r" \\")
        if mi < len(MODELS) - 1:
            out.append(r"\addlinespace")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=HERE / "out" / "tex" / "hosted_runs_main.tex")
    args = ap.parse_args(argv)
    text = rows(read_output(args.json))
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
