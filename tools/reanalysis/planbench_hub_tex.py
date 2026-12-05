#!/usr/bin/env python3
"""LaTeX rows of the paper's PlanBench table of the four frontier models, from the frozen output.

    python -m tools.reanalysis.planbench_hub_tex --json FILE [--out FILE]

Reads only the output file (`planbench_hub.json`) that the frozen analysis of PlanBench
through the gateway wrote for its registration (`reference/planbench_hub_prereg.md`, on
the local runner branch). That analysis and its output are kept outside this repository
for now, so the file is named on the command line. No response is read and no number is
computed again: each cell is a figure of that file, formatted. The script halts unless
the file is the live output of the frozen package.

Writes `tools/reanalysis/out/tex/planbench_hub_main.tex`, the rows between \\midrule and
\\bottomrule of Table `tab:pb-frontier` in `paper/main.tex`: eight rows, four models by
two domains, with the columns

  1. right without tools (% of 600, Wilson 95% interval)
  2. right with tools (% of 600, Wilson 95% interval)
  3. tools minus no tools, paired on the instance (points, 95% interval); a dagger
     where the interval excludes zero and the Holm-adjusted p is 0.05 or more
  4. instances right with tools only / right without tools only
  5. Holm-adjusted p of the exact McNemar test (two tests of a model)
  6. tool-arm trials that called the planner (%)

and one last row that says which models have no row yet. The output lists every model of
the registration; the four below must be analysed and every other must be "not run",
or the script halts (this table is then no longer the whole of what was read).

Each model is its own corpus: the rows are never pooled, ranked or tested against each
other, against the filed PlanBench study or against an open-weight model.
`paper/main.tex` holds a pasted copy. Never edit a number in the tex by hand.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from tools.reanalysis.frontier55_tex import HOLM_ALPHA, Halt
from tools.reanalysis.hosted_runs_tex import MODELS

HERE = Path(__file__).resolve().parent
FROZEN = "5f508e9c6ea4dc2e8ac71169207b6b49cf60d8c2e3ab50767af7b123adec05f3"
DOMAINS = (("clean", "Blocksworld"), ("mystery", "Mystery"))
N = 600
NOT_RUN = (r"\multicolumn{8}{@{}l}{\emph{Hosted open-weight models: runs are being collected; "
           r"the rows are added when they are complete}} \\")


def read_output(path: Path) -> dict:
    """The analysis output, or a halt when it is not the frozen live one."""
    res = json.loads(path.read_text())
    meta = res.get("meta") or {}
    if meta.get("package_sha256") != FROZEN or meta.get("mode") != "live":
        raise Halt(f"{path} is not the live output of the frozen PlanBench package")
    return res


def _rate(cell: dict) -> str:
    if cell["n"] != N:
        raise Halt(f"a cell holds {cell['n']} instances, not {N}")
    lo, hi = (100 * x for x in cell["wilson95"])
    return f"${100 * cell['correct'] / N:.1f}$ {{\\scriptsize$[{lo:.1f},\\,{hi:.1f}]$}}"


def _p(p: float) -> str:
    if p >= 0.001:
        return f"${p:.2g}$"
    mant, exp = f"{p:.1e}".split("e")
    return f"${mant}\\times10^{{{int(exp)}}}$"


def rows(res: dict) -> str:
    """The eight rows and the note. Halts when a model of the four is not analysed or
    another model is."""
    by = {m["model"]: m for m in res["models"]}
    if len(by) != len(res["models"]):
        raise Halt("a model is listed twice in the output")
    mine = {m for m, _ in MODELS}
    for m, rec in by.items():
        want = "analysed" if m in mine else "not run"
        if rec["status"] != want:
            raise Halt(f"a model's status is {rec['status']!r} where this table expects "
                       f"{want!r}")
    if not mine <= set(by):
        raise Halt("the output does not hold the four frontier models")
    out = []
    for m, name in MODELS:
        c = by[m]["confirmatory"]
        for di, (d, dname) in enumerate(DOMAINS):
            p, holm, med = c["primary"][d], c["holm"][d], c["mediators"][d]
            nt, wt = c["cells"][f"{d} NT"], c["cells"][f"{d} WT"]
            if (p["nt"], p["wt"]) != (nt["correct"], wt["correct"]) or med["trials"] != N:
                raise Halt(f"{name}/{dname}: the paired test and the cells disagree")
            if holm["significant"] != (holm["p_holm"] < HOLM_ALPHA):
                raise Halt(f"{name}/{dname}: the Holm flag and its p disagree")
            lo, hi = p["ci95_pp"]
            dagger = (lo > 0 or hi < 0) and not holm["significant"]
            out.append(" & ".join([
                name if di == 0 else "", dname, _rate(nt), _rate(wt),
                f"${p['delta_pp']:+.1f}$ {{\\scriptsize$[{lo:+.1f},\\,{hi:+.1f}]$}}"
                + ("$^{\\dagger}$" if dagger else ""),
                f"${p['b']}$ / ${p['c']}$", _p(holm["p_holm"]),
                f"${100 * med['delegated'] / N:.1f}$"]) + r" \\")
        out.append(r"\addlinespace")
    out.append(NOT_RUN)
    return "\n".join(out) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=HERE / "out" / "tex" / "planbench_hub_main.tex")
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
