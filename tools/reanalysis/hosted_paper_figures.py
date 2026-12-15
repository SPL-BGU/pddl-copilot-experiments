#!/usr/bin/env python3
"""The two results figures of the 8-page paper.

    python -m tools.reanalysis.hosted_paper_figures [--source paper/main_long_with_notes.tex] [--out DIR]

Nothing is counted here. The script reads the rows of the two full tables of the long
text (Tables `tab:frontier` and `tab:hosted-open`, the same rows that
`hosted_compact_table_tex.py` reads and that the supplement prints) and draws the same
figures as marks, so a figure cannot differ from the full tables:

  rq1_by_task.pdf   one panel per task, one line per model: the share of final answers
                    that are right without tools (open circle) and with the tools
                    offered (filled). A difference is drawn in blue when its interval
                    excludes zero and the row has no dagger, which in the full tables
                    means that it holds after Holm's correction, and in grey otherwise.
                    Blue is used for a gain and for a loss alike; the side of the
                    filled circle gives the direction.
  lost_by_size.pdf  of the tool-arm trials in which a tool call returned the right
                    result, the share whose final answer is wrong, by what the answer
                    carries: a verdict (one mark per checking task), a plan, a sequence
                    of states. Nine models; Nemotron-3-Nano-30B is left out, as in the
                    prose of RQ3.

The two groups of models ran under different settings. The lines are in the order of the
tables, which is not a ranking, and nothing is pooled or tested across models.

Writes the two PDFs under `paper/figures/` (and a PNG of each under
`tools/reanalysis/out/figs/` for reading). It halts unless it finds 4 and 6 models with
the five tasks each.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from tools.reanalysis import hosted_compact_table_tex as CT

REPO = Path(__file__).resolve().parents[2]
TASK_KEYS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
CHECKING = ("validate_domain", "validate_problem", "validate_plan")
SHORT = {"GPT~6.2 Sol": "GPT", "Gemini~3.1 Pro": "Gemini", "Claude Haiku~5.5": "Haiku",
         "Claude Sonnet~5.5": "Sonnet", "Nemotron-3-Nano-30B": "Nemotron"}
ALWAYS_VALID = 83.3  # domain checking: 300 valid of 360 trials
BLUE, GREY, ORANGE, RULE = "#1b6fb5", "#8a8f98", "#d9822b", "#b0453a"


def read(tex: str) -> list[dict]:
    """The ten models in the order of the full tables, with their cells as numbers."""
    out = []
    for gi, (label, n) in enumerate(CT.GROUPS):
        rows = [CT.parse_row(l) for l in CT.table_rows(tex, label)]
        for m in CT.models(rows, n, label):
            cells = {}
            for key, r in zip(TASK_KEYS, m["cells"]):
                cells[key] = {"none": float(r["no_tools"]), "tools": float(r["tools"]),
                              "holds": r["holds"], "lost": float(r["lost"])}
            out.append({"name": m["name"], "short": SHORT.get(m["name"], m["name"]),
                        "frontier": gi == 0, "cells": cells})
    if len(out) != 10 or sum(m["frontier"] for m in out) != 4:
        CT.halt(f"{len(out)} models read, expected 4 and 6")
    return out


def nine(models: list[dict]) -> list[dict]:
    return [m for m in models if not m["name"].startswith("Nemotron")]


def lost_labels(models: list[dict]) -> tuple[str, str]:
    """The two notes beside the sequences of states, as the figure prints them."""
    front = [m for m in nine(models) if m["frontier"]]
    qwen = [m["cells"]["simulate"]["lost"] for m in nine(models) if not m["frontier"]]
    parts = [f"{m['short']} {m['cells']['simulate']['lost']:.0f}" for m in front]
    return (", ".join(parts[:2]) + ",\n" + ", ".join(parts[2:]),
            f"five Qwen\nmodels, {min(qwen):.0f}–{max(qwen):.0f}")


def draw(models: list[dict], out_dir: Path, png_dir: Path) -> list[Path]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "serif",
                         "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
                         "font.size": 7, "axes.linewidth": 0.5, "pdf.fonttype": 42})
    out_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)
    written = []

    # ---- right answers without and with the tools, one panel per task
    ys, pos = {}, 0.0
    for i, m in enumerate(reversed(models)):
        ys[m["name"]] = pos
        nxt = models[len(models) - 2 - i] if i + 1 < len(models) else None
        # a gap above Nemotron (reported apart) and between the two groups
        gap = m["name"].startswith("Nemotron") or (nxt is not None and nxt["frontier"]
                                                   and not m["frontier"])
        pos += 1.5 if gap else 1.0
    top = max(ys.values())
    fig, axes = plt.subplots(1, 5, figsize=(7.0, 1.8), sharey=True)
    for ax, key, head in zip(axes, TASK_KEYS, CT.HEADS):
        for m in models:
            c, y = m["cells"][key], ys[m["name"]]
            col = BLUE if c["holds"] else GREY
            ax.plot([c["none"], c["tools"]], [y, y], lw=1.6 if c["holds"] else 0.7,
                    color=col, solid_capstyle="butt", zorder=2)
            ax.plot(c["none"], y, "o", ms=3.6, mfc="white", mec="#333", mew=0.7, zorder=3)
            ax.plot(c["tools"], y, "o", ms=3.6, color=col, zorder=4)
        if key == "validate_domain":
            ax.axvline(ALWAYS_VALID, ls=(0, (2, 2)), lw=0.6, color=RULE)
            ax.text(ALWAYS_VALID - 2.3, top + 0.75, "always “valid”", fontsize=6.5,
                    color=RULE, ha="right", va="bottom")
        ax.set_title(head, fontsize=8.5, pad=9)
        ax.axhline(ys[models[-1]["name"]] + 0.75, lw=0.4, color="#999")
        ax.set_xlim(-3, 103)
        ax.set_xticks([0, 50, 100])
        ax.set_ylim(-1.6, top + 0.6)
        ax.grid(axis="x", lw=0.3, color="#e3e3e3")
        ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.tick_params(labelsize=7.5)
        ax.tick_params(axis="y", length=0)
    axes[0].set_yticks([ys[m["name"]] for m in models])
    axes[0].set_yticklabels([m["short"] for m in models], fontsize=7.5)
    fig.supxlabel("accuracy (%), higher is better", fontsize=8, y=0.01)
    handles = [
        plt.Line2D([], [], marker="o", ls="", ms=3, mfc="white", mec="#333", label="no tools"),
        plt.Line2D([], [], marker="o", ls="", ms=3, color=BLUE,
                   label="tools, difference established (a gain or a loss)"),
        plt.Line2D([], [], marker="o", ls="", ms=3, color=GREY,
                   label="tools, difference not established")]
    fig.legend(handles=handles, ncol=3, loc="upper center", bbox_to_anchor=(0.56, 1.0),
               frameon=False, fontsize=7.5)
    fig.subplots_adjust(left=0.115, right=0.995, top=0.76, bottom=0.2, wspace=0.12)
    written.append(out_dir / "rq1_by_task.pdf")
    fig.savefig(written[-1])
    fig.savefig(png_dir / "rq1_by_task.png", dpi=220)
    plt.close(fig)

    # ---- right tool results that are lost, by what the answer carries
    fig, ax = plt.subplots(figsize=(3.3, 1.2))
    for m in nine(models):
        col, mark, dx = (BLUE, "o", -0.09) if m["frontier"] else (ORANGE, "D", 0.09)
        kw = {"ms": 3.4 if m["frontier"] else 3.1, "color": col, "mec": "white", "mew": 0.35}
        for key in CHECKING:
            ax.plot(0 + dx, m["cells"][key]["lost"], mark, **kw)
        ax.plot(1 + dx, m["cells"]["solve"]["lost"], mark, **kw)
        ax.plot(2 + dx, m["cells"]["simulate"]["lost"], mark, **kw)
    front_note, qwen_note = lost_labels(models)
    front_y = [m["cells"]["simulate"]["lost"] for m in nine(models) if m["frontier"]]
    qwen_y = [m["cells"]["simulate"]["lost"] for m in nine(models) if not m["frontier"]]
    ax.text(2.2, min(front_y), front_note, fontsize=6, color=BLUE, va="center")
    ax.text(2.2, (min(qwen_y) + max(qwen_y)) / 2, qwen_note, fontsize=6, color=ORANGE,
            va="center")
    ax.plot([], [], "o", ms=3.4, color=BLUE, mec="white", mew=0.35, label="frontier models")
    ax.plot([], [], "D", ms=3.1, color=ORANGE, mec="white", mew=0.35, label="Qwen models")
    ax.set_xticks([0, 1, 2], ["verdict\n(three validation tasks)", "plan\n(plan generation)",
                              "sequence of states\n(plan simulation)"], fontsize=7)
    ax.set_xlim(-0.35, 2.95)
    ax.set_ylabel("right tool results\nlost (%)", fontsize=7.5)
    ax.set_ylim(-3, 85)
    ax.tick_params(labelsize=7)
    ax.legend(frameon=False, fontsize=6.8, loc="upper left", handletextpad=0.1)
    ax.grid(axis="y", lw=0.3, color="#e3e3e3")
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout(pad=0.3)
    written.append(out_dir / "lost_by_size.pdf")
    fig.savefig(written[-1])
    fig.savefig(png_dir / "lost_by_size.png", dpi=220)
    plt.close(fig)
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", type=Path, default=REPO / "paper" / "main_long_with_notes.tex",
                    help="the tex file that holds the two full tables")
    ap.add_argument("--out", type=Path, default=REPO / "paper" / "figures")
    ap.add_argument("--png", type=Path, default=REPO / "tools" / "reanalysis" / "out" / "figs")
    args = ap.parse_args(argv)
    for path in draw(read(args.source.read_text()), args.out, args.png):
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
