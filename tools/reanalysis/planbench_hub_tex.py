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
\\bottomrule of Table `tab:pb-frontier` in `paper/main.tex`: two rows per analysed model
(the four frontier models, then the hosted open-weight models of the group), one per
domain, with the columns

  1. right without tools (% of 600, Wilson 95% interval)
  2. right with tools (% of 600, Wilson 95% interval)
  3. tools minus no tools, paired on the instance (points, 95% interval); a dagger
     where the interval excludes zero and the Holm-adjusted p is 0.05 or more
  4. instances right with tools only / right without tools only
  5. Holm-adjusted p of the exact McNemar test (two tests of a model)
  6. tool-arm trials that called the planner (%)

and one last row that names the models of the hosted group whose runs are not complete.
The output lists every model of the registration. The four frontier models must be
analysed. A model of the hosted group is analysed (rows), has no folder yet or has an
incomplete folder (named in the note row); any other fault halts the script. Every model
outside the two groups must be "not run", or the script halts (this table is then no
longer the whole of what was read).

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
# The hosted open-weight group, by the last part of the model's name in the output, with the
# name in the paper on one or two lines (a model has two rows).
OPEN = (("qwen3.6-35b-a3b", ("Qwen3.6-35B",)), ("qwen3.5-35b-a3b", ("Qwen3.5-35B",)),
        ("qwen3.5-122b-a10b", ("Qwen3.5-122B",)), ("qwen3-5-397b-a17b", ("Qwen3.5-397B",)),
        ("qwen3.6-27b", ("Qwen3.6-27B",)), ("nemotron-3-nano-30b-a3b", ("Nemotron-3-", "Nano-30B")))
PENDING = (r"\multicolumn{8}{@{}l}{\emph{%s: runs are being collected; the rows are added "
           r"when they are complete}} \\")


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


def _two_rows(lines: tuple, c: dict, where: str) -> list:
    out = []
    for di, (d, dname) in enumerate(DOMAINS):
        p, holm, med = c["primary"][d], c["holm"][d], c["mediators"][d]
        nt, wt = c["cells"][f"{d} NT"], c["cells"][f"{d} WT"]
        if (p["nt"], p["wt"]) != (nt["correct"], wt["correct"]) or med["trials"] != N:
            raise Halt(f"{where}/{dname}: the paired test and the cells disagree")
        if holm["significant"] != (holm["p_holm"] < HOLM_ALPHA):
            raise Halt(f"{where}/{dname}: the Holm flag and its p disagree")
        lo, hi = p["ci95_pp"]
        dagger = (lo > 0 or hi < 0) and not holm["significant"]
        out.append(" & ".join([
            lines[di] if di < len(lines) else "", dname, _rate(nt), _rate(wt),
            f"${p['delta_pp']:+.1f}$ {{\\scriptsize$[{lo:+.1f},\\,{hi:+.1f}]$}}"
            + ("$^{\\dagger}$" if dagger else ""),
            f"${p['b']}$ / ${p['c']}$", _p(holm["p_holm"]),
            f"${100 * med['delegated'] / N:.1f}$"]) + r" \\")
    return out


def rows(res: dict) -> str:
    """Two rows per analysed model and the note. Halts when a frontier model is not
    analysed, a hosted model has a fault other than an unfinished run, or a model outside
    the two groups is not "not run"."""
    by = {m["model"]: m for m in res["models"]}
    if len(by) != len(res["models"]):
        raise Halt("a model is listed twice in the output")
    last = {m.split("/")[-1]: m for m in by}
    if len(last) != len(by):
        raise Halt("two models share the last part of their name")
    frontier = {m for m, _ in MODELS}
    hosted = {k for k, _ in OPEN}
    if not frontier <= set(by) or not hosted <= set(last):
        raise Halt("the output does not hold the models of the two groups")
    for m, rec in by.items():
        if m in frontier:
            if rec["status"] != "analysed":
                raise Halt(f"a frontier model's status is {rec['status']!r}")
        elif m.split("/")[-1] in hosted:
            st = rec["status"]
            if not (st in ("analysed", "not run") or (st.startswith("not analysed:")
                                                      and "incomplete" in st)):
                raise Halt(f"a hosted model's status is not an unfinished run: {st[:80]!r}")
        elif rec["status"] != "not run":
            raise Halt(f"a model outside the two groups has the status {rec['status']!r}")
    out = []
    for m, name in MODELS:
        out.extend(_two_rows((name,), by[m]["confirmatory"], name))
        out.append(r"\addlinespace")
    pending = []
    for key, lines in OPEN:
        rec = by[last[key]]
        if rec["status"] == "analysed":
            out.extend(_two_rows(lines, rec["confirmatory"], "".join(lines)))
            out.append(r"\addlinespace")
        else:
            pending.append("".join(lines))
    if pending:
        out.append(PENDING % ", ".join(pending))
    else:
        out.pop()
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
