#!/usr/bin/env python3
"""LaTeX rows of the paper's table of hosted open-weight models, from the frozen outputs.

    python -m tools.reanalysis.hosted_open_runs_tex --json FILE --run-b-json FILE [--out FILE]

Reads only the two output files that the frozen analyses of the hosted runs wrote for
the registration `development/reference/hosted_gpt_qwen_prereg.md`:

  --run-b-json  `hosted_runs.json` (sections 1 to 9), which holds Run B, the hosted
                Qwen3.6-35B, beside the frontier runs
  --json        `hosted_open_runs.json` (section 14), which holds the other hosted
                open-weight runs

Both are kept outside this repository for now, so they are named on the command line.
No trial is read and no number is computed again: each cell is a figure of those
files, formatted. The script halts unless each file is the live output of its frozen
package.

Writes `tools/reanalysis/out/tex/hosted_open_runs_main.tex`, the rows between \\midrule
and \\bottomrule of Table `tab:hosted-open` in `paper/main.tex`. The group is six
models (`GROUP` below). A model whose run the analysis has read gets five rows, one per
task in the paper's order, with the columns

  1. delivered right, no tools (%, 95% interval)
  2. delivered right, tools offered (%, 95% interval)
  3. tools minus no tools, paired on the trial (points, 95% interval); a dagger where
     the reading carries the words "not after Holm"
  4. the right tool was called, alone or with others (% of the classed tool-arm
     trials, 95% interval)
  5. only the right tool was called (%), the measure the frontier table shows
  6. tool right and final answer wrong: count / tool-right trials, and the share (%)

A model of the group whose run is not complete gets one row that says so, and no
number: nothing of an unfinished run is read. A model outside the group never gets a
row. When a run completes, run the frozen analysis again, then this script, and paste
again.

Each model is its own corpus: the rows are never pooled, ranked or tested against each
other, against a frontier model or against a cluster run. `paper/main.tex` holds a
pasted copy. Never edit a number in the tex by hand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tools.reanalysis.frontier55_tex import Halt, diff, not_after_holm, task_tex
from tools.reanalysis.rq1_tex import ci

HERE = Path(__file__).resolve().parent
FROZEN_B = "8353f75e0f1e069ef9a5af8478c564f5ba42b876036aae83a7c3ac0bb91f4927"
FROZEN_OPEN = "729e7e61428388f8e1656dd848bc0f7d2ded25c61c7cf08551c06cdbf7e7d89f"
# The group, by the registration's run letter: the name in the paper, and a part of the
# run's model name that must be found in the output (a guard against a moved letter).
GROUP = (("B", "Qwen3.6-35B", "3.6-35b"), ("I", "Qwen3.5-35B", "3.5-35b"),
         ("J", "Qwen3.5-122B", "122b"), ("K", "Qwen3.5-397B", "397b"),
         ("H", "Qwen3.6-27B", "3.6-27b"), ("N", "Nemotron-3-Nano-30B", "nemotron"))
# A name too long for the first column is set on two lines (the first two task rows).
TEX_NAME_LINES = {"N": ("Nemotron-3-", "Nano-30B")}
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
ARMS = ("no-tools", "tools")


def name_cell(run: str, name: str, ti: int) -> str:
    """The first cell of a model's row for its task number `ti`."""
    lines = TEX_NAME_LINES.get(run, (name,))
    return lines[ti] if ti < len(lines) else ""
BLOCKS = ("rates", "contrasts", "tool_choice", "tool_right_answer_wrong")
# A note row spans the table, so that a pending model's name does not widen the first column.
PENDING = (r"\multicolumn{9}{@{}l}{%s: \emph{trials are still being collected; the rows "
           r"are added when both arms are complete}} \\")


def read_output(path: Path, frozen: str, what: str) -> dict:
    """An analysis output, or a halt when it is not the frozen live one."""
    res = json.loads(path.read_text())
    if res.get("package_sha256") != frozen or res.get("mode") != "live":
        raise Halt(f"{path} is not the live output of {what}")
    return res


def _cells(res: dict, run: str) -> dict:
    """The four blocks of one run, keyed by task (and arm for the rates). Halts when a
    cell is missing, doubled or of another task."""
    out = {}
    for name in BLOCKS:
        mine = [x for x in res[name] if x["run"] == run]
        key = (lambda x: (x["task"], x["arm"])) if name == "rates" else (lambda x: x["task"])
        want = ({(t, a) for t in TASKS for a in ARMS} if name == "rates" else set(TASKS))
        got = {key(x): x for x in mine}
        if len(got) != len(mine) or set(got) != want:
            raise Halt(f"Run {run}: the output does not hold the {len(want)} cells of "
                       f"\"{name}\"")
        out[name] = got
    return out


def _has_cells(res: dict, run: str) -> bool:
    return any(x["run"] == run for name in BLOCKS for x in res[name])


def _model_rows(run: str, name: str, c: dict) -> list:
    out = []
    for ti, t in enumerate(TASKS):
        con, ch, w = c["contrasts"][t], c["tool_choice"][t], c["tool_right_answer_wrong"][t]
        if w["answer_wrong"]["n"] != w["n_tool_right"]:
            raise Halt(f"{name}/{t}: the share of wrong answers is not over the tool-right "
                       f"trials")
        out.append(" & ".join([
            name_cell(run, name, ti), task_tex(t),
            ci(c["rates"][(t, "no-tools")]), ci(c["rates"][(t, "tools")]),
            diff(con) + ("$^{\\dagger}$" if not_after_holm(con) else ""),
            ci(ch["right_called"]), f"${ch['exactly_right']['est']:.1f}$",
            f"${w['n_answer_wrong']}$ / ${w['n_tool_right']}$",
            f"${w['answer_wrong']['est']:.1f}$"]) + r" \\")
    return out


def rows(res_open: dict, res_b: dict) -> str:
    """Five rows per analysed model of the group, one note row per model still running."""
    if (res_open.get("run_b") or {}).get("package_sha256") != FROZEN_B:
        raise Halt("the open models' output was not written beside the frozen output of "
                   "Run B")
    out = []
    for gi, (run, name, part) in enumerate(GROUP):
        res = res_b if run == "B" else res_open
        analysed = {x["run"]: x["model"] for x in res["analysed"]}
        listed = {x["run"]: x["model"] for x in res["runs"]}
        if run not in listed or part not in listed[run].lower():
            raise Halt(f"Run {run} is not {name} in the output")
        if run in analysed:
            out.extend(_model_rows(run, name, _cells(res, run)))
        else:
            if _has_cells(res, run):
                raise Halt(f"Run {run} is not analysed and the output holds cells of it")
            out.append(PENDING % name)
        if gi < len(GROUP) - 1:
            out.append(r"\addlinespace")
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--run-b-json", type=Path, required=True)
    ap.add_argument("--out", type=Path,
                    default=HERE / "out" / "tex" / "hosted_open_runs_main.tex")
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
