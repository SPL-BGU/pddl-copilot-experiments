#!/usr/bin/env python3
"""Figure: right answers without and with the tools, per task, the frontier and the hosted open-weight models.

    python -m tools.reanalysis.hosted_runs_figure --json FILE --run-b-json FILE [--out DIR]

Reads only the two output files of the frozen analyses of the hosted runs, the same two
that `hosted_runs_tex.py` and `hosted_open_runs_tex.py` read (they are kept outside this
repository for now and are named on the command line):

  --run-b-json  `hosted_runs.json`: the four frontier models and Run B (Qwen3.6-35B)
  --json        `hosted_open_runs.json`: the other hosted open-weight runs

No trial is read and no number is computed: each mark is a rate of those files with its
95% interval, the figures of Tables `tab:frontier` and `tab:hosted-open`. The script
halts unless each file is the live output of its frozen package.

Writes `hosted_runs_by_task.pdf` and `.png` under `tools/reanalysis/out/figs/`; the PDF
is copied to `paper/figures/`. One panel per task, one line per model: the share of
delivered answers that are right without tools and with the tools offered. A model of
the hosted group whose run is not complete has its name and the words "being collected"
in every panel, and no mark: nothing of an unfinished run is read. A model outside the
group never appears.

The two groups are separated by a rule. Each model is its own corpus: the lines are in
the order of the tables, which is not a ranking, and nothing is pooled or tested across
models.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from tools.reanalysis.frontier55_tex import Halt  # noqa: E402
from tools.reanalysis.hosted_open_runs_tex import (FROZEN_B, FROZEN_OPEN, GROUP,  # noqa: E402
                                                   read_output)
from tools.reanalysis.rq1_figures import ARMS, GRID, SPINE, save  # noqa: E402

HERE = Path(__file__).resolve().parent
FRONTIER = (("A", "GPT 6.2 Sol"), ("C", "Gemini 3.1 Pro"), ("D", "Claude Haiku 5.5"),
            ("E", "Claude Sonnet 5.5"))
# the paper's order of the three parts of RQ1: checking, planning, tracing
TASKS = ("validate_domain", "validate_problem", "validate_plan", "solve", "simulate")
MUTED = "#5A6270"
NAME = "hosted_runs_by_task"


def _rate(res: dict, run: str, task: str, arm: str) -> dict:
    cells = [x for x in res["rates"] if (x["run"], x["task"], x["arm"]) == (run, task, arm)]
    if len(cells) != 1:
        raise Halt(f"Run {run}: {len(cells)} cells for {task}, {arm}")
    return cells[0]


def lines(res_open: dict, res_b: dict) -> list:
    """(name, output or None, run letter) per line, top to bottom; None marks the gap
    between the groups, and an output of None a model whose run is not complete."""
    analysed_b = {x["run"] for x in res_b["analysed"]}
    out = []
    for run, name in FRONTIER:
        if run not in analysed_b:
            raise Halt(f"Run {run} ({name}) is not analysed in the output")
        out.append((name, res_b, run))
    out.append(None)
    for run, name, _ in GROUP:
        res = res_b if run == "B" else res_open
        done = run in {x["run"] for x in res["analysed"]}
        out.append((name, res if done else None, run))
    return out


def draw(res_open: dict, res_b: dict, out: Path) -> None:
    rows = lines(res_open, res_b)
    ys = list(range(len(rows)))[::-1]
    gap = ys[rows.index(None)]
    grey, blue = ARMS["none"][1], ARMS["tools"][1]
    fig, axes = plt.subplots(1, len(TASKS), figsize=(13.4, 4.1), sharey=True)
    for ax, task in zip(axes, TASKS):
        for y, row in zip(ys, rows):
            if row is None:
                continue
            _, res, run = row
            if res is None:
                ax.text(50, y, "being collected", ha="center", va="center", fontsize=7.5,
                        color=MUTED, style="italic")
                continue
            nt, wt = _rate(res, run, task, "no-tools"), _rate(res, run, task, "tools")
            ax.plot([nt["est"], wt["est"]], [y, y], color=SPINE, lw=2.2, zorder=1,
                    solid_capstyle="round")
            for r, col, dy, mk in ((nt, grey, 0.16, "o"), (wt, blue, -0.16, "s")):
                ax.plot([r["lo"], r["hi"]], [y + dy, y + dy], color=col, lw=0.9, alpha=0.75,
                        zorder=2)
                ax.plot(r["est"], y + dy, mk, color=col, ms=5.5, markeredgecolor="white",
                        markeredgewidth=0.8, zorder=3)
        ax.set_title(task, style="italic")
        ax.set_xlim(-3, 103)
        ax.set_xticks((0, 25, 50, 75, 100))
        ax.set_ylim(-0.7, len(rows) - 0.3)
        ax.grid(axis="x")
        ax.set_axisbelow(True)
        ax.tick_params(axis="y", length=0)
        ax.axhline(gap, color=GRID, lw=0.8)
        ax.spines["left"].set_visible(False)
        ax.set_xlabel("delivered right (%)")
    axes[0].set_yticks([y for y, r in zip(ys, rows) if r is not None])
    axes[0].set_yticklabels([r[0] for r in rows if r is not None])
    handles = [plt.Line2D([], [], color=grey, marker="o", ms=5.5, lw=0.9, label=ARMS["none"][0]),
               plt.Line2D([], [], color=blue, marker="s", ms=5.5, lw=0.9, label=ARMS["tools"][0])]
    fig.legend(handles=handles, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.04))
    fig.tight_layout(rect=(0.018, 0, 1, 0.97))
    # group names beside the lines, at the height of each group's middle line
    y0, y1 = axes[0].get_position().y0, axes[0].get_position().y1
    span = len(rows) - 0.3 + 0.7

    def at(y: float) -> float:
        return y0 + (y + 0.7) / span * (y1 - y0)
    fig.text(0.006, at((ys[0] + gap + 1) / 2), "frontier", rotation=90, va="center",
             fontsize=8, color=MUTED)
    fig.text(0.006, at((gap - 1 + ys[-1]) / 2), "hosted open-weight", rotation=90, va="center",
             fontsize=8, color=MUTED)
    save(fig, out, NAME)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--json", type=Path, required=True)
    ap.add_argument("--run-b-json", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=HERE / "out" / "figs")
    args = ap.parse_args(argv)
    draw(read_output(args.json, FROZEN_OPEN, "the open runs' frozen package"),
         read_output(args.run_b_json, FROZEN_B, "the hosted runs' frozen package"), args.out)
    print(f"wrote {args.out / NAME}.pdf and .png")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Halt as e:
        print(f"HALT: {e}", file=sys.stderr)
        sys.exit(2)
