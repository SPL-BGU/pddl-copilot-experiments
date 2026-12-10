#!/usr/bin/env python3
"""LaTeX rows of the paper's table of how the lost traces ended, from the frozen outputs.

    python -m tools.reanalysis.hosted_lost_traces_tex --json FILE --run-b-json FILE [--out FILE]

Reads only the two output files that the frozen analyses of the hosted runs wrote for
the registration `development/reference/hosted_gpt_qwen_prereg.md`:

  --run-b-json  `hosted_runs.json` (package hash 8353f75e...), which holds the four
                frontier runs and Run B, the hosted Qwen3.6-35B
  --json        `hosted_open_runs.json` (package hash 729e7e61...), which holds the
                other hosted open-weight runs

Both are kept outside this repository, so they are named on the command line. No trial
is read and no number is computed again: each cell is a count of the block
"tool right and final answer wrong" of those files for the task simulate (its column
"how the wrong answers ended"), or a sum of such counts. The script halts unless each
file is the live output of its frozen package.

Writes `tools/reanalysis/out/tex/hosted_lost_traces_main.tex`, the rows between \\midrule
and \\bottomrule of Table `tab:lost-traces` in `paper/main.tex` (review of 2026-12-10,
item A): one row per model, ten models, with the columns

  1. tool-arm trials in which a tool call returned the right trace
  2. of those, the trials whose final answer is wrong: count and share (%)
  3. answer over the visible cap
  4. a trace that differs from the reference (`trajectory_mismatch`)
  5. no trace that the grader can read (`format_parse_fail`)
  6. stopped at the cap or no room left (the four endings of `STOPPED` below)

Columns 3 to 6 are the endings of the trials of column 2. The script halts when an
ending is one it does not know, or when the endings of a row do not sum to column 2.
No lost trace of any model ended at the turn limit (`loop exhausted`), which the
table's caption states; the column was dropped on 2026-12-10 (Omer) and the script
halts if that count is ever not zero.

Each model is its own corpus: the rows are never pooled, ranked or tested against each
other. `paper/main.tex` holds a pasted copy. Never edit a number in the tex by hand.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tools.reanalysis.frontier55_tex import Halt
from tools.reanalysis.hosted_open_runs_tex import FROZEN_B, FROZEN_OPEN, read_output

HERE = Path(__file__).resolve().parent
# Run letter of the registration, the name in the paper, a part of the run's model name
# that must be found in the output (a guard against a moved letter), and the output
# that holds the run ("b": hosted_runs.json; "open": hosted_open_runs.json).
MODELS = (("A", "GPT~6.2 Sol", "gpt-6.2", "b"), ("C", "Gemini~3.1 Pro", "gemini-3.1", "b"),
          ("D", "Claude Haiku~5.5", "haiku-5-5", "b"),
          ("E", "Claude Sonnet~5.5", "sonnet-5-5", "b"),
          ("B", "Qwen3.6-35B", "3.6-35b", "b"), ("I", "Qwen3.5-35B", "3.5-35b", "open"),
          ("J", "Qwen3.5-122B", "122b", "open"), ("K", "Qwen3.5-397B", "397b", "open"),
          ("H", "Qwen3.6-27B", "3.6-27b", "open"),
          ("N", "Nemotron-3-Nano-30B", "nemotron", "open"))
N_FRONTIER = 4          # a space after the frontier rows, as between the two tables
TASK = "simulate"
OVER, DIFFERS, UNREADABLE, LOOP = ("over the visible cap", "trajectory_mismatch",
                                   "format_parse_fail", "loop exhausted")
STOPPED = ("stopped at the cap with an answer", "stopped at the cap with no answer",
           "refused for length (no room)", "stopped at the allowance the window left")
KNOWN = {OVER, DIFFERS, UNREADABLE, LOOP, *STOPPED}


def _cell(res: dict, run: str, name: str, part: str) -> dict:
    """The simulate cell of one analysed run, exactly once."""
    analysed = {x["run"]: x["model"] for x in res["analysed"]}
    if run not in analysed or part not in analysed[run].lower():
        raise Halt(f"Run {run} is not an analysed run of {name} in the output")
    mine = [x for x in res["tool_right_answer_wrong"]
            if x["run"] == run and x["task"] == TASK]
    if len(mine) != 1:
        raise Halt(f"Run {run}: the output does not hold one {TASK} cell")
    return mine[0]


def _row(name: str, w: dict) -> str:
    why = w["why"]
    if set(why) - KNOWN:
        raise Halt(f"{name}: an ending the table does not know: {sorted(set(why) - KNOWN)}")
    if sum(why.values()) != w["n_answer_wrong"]:
        raise Halt(f"{name}: the endings do not sum to the wrong answers")
    if why.get(OVER, 0) != w["of_which_over_the_visible_cap"]:
        raise Halt(f"{name}: two counts of the answers over the visible cap differ")
    if (w["answer_wrong"]["n"] != w["n_tool_right"] or abs(
            w["answer_wrong"]["est"] - 100.0 * w["n_answer_wrong"] / w["n_tool_right"]) > 1e-9):
        raise Halt(f"{name}: the share of wrong answers is not over the tool-right trials")
    if why.get(LOOP, 0):
        raise Halt(f"{name}: a lost trace ended at the turn limit; the table has no "
                   f"column for it and its caption says there is none")
    stopped = sum(why.get(k, 0) for k in STOPPED)
    return " & ".join([name, f"${w['n_tool_right']}$", f"${w['n_answer_wrong']}$",
                       f"${w['answer_wrong']['est']:.1f}$", f"${why.get(OVER, 0)}$",
                       f"${why.get(DIFFERS, 0)}$", f"${why.get(UNREADABLE, 0)}$",
                       f"${stopped}$"]) + r" \\"


def rows(res_open: dict, res_b: dict) -> str:
    """Ten rows, one per model, in the order of the two tables of the hosted runs."""
    if (res_open.get("run_b") or {}).get("package_sha256") != FROZEN_B:
        raise Halt("the open models' output was not written beside the frozen output of "
                   "Run B")
    out = []
    for i, (run, name, part, where) in enumerate(MODELS):
        res = res_b if where == "b" else res_open
        out.append(_row(name, _cell(res, run, name, part)))
        if i == N_FRONTIER - 1:
            out.append(r"\addlinespace")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--run-b-json", type=Path, required=True)
    ap.add_argument("--out", type=Path,
                    default=HERE / "out" / "tex" / "hosted_lost_traces_main.tex")
    args = ap.parse_args(argv)
    text = rows(read_output(args.json, FROZEN_OPEN, "the open runs' frozen package"),
                read_output(args.run_b_json, FROZEN_B, "the hosted runs' frozen package"))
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
