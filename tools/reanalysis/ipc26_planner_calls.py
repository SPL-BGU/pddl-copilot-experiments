#!/usr/bin/env python3
"""Post hoc: the trials that called a planner on the IPC 2026 numeric track, by model and arm.

    python -m tools.reanalysis.ipc26_planner_calls --root DIR [--out-dir DIR] [--numbers]

Descriptive and post hoc (asked after a review of the RQ2 paragraphs, 2026-12-13: the
paragraph gave the count for one model only). Nothing here is a registered figure, and
nothing is graded: the script counts, in each of the two tool arms of a model, the trials
whose row lists at least one planner call.

`--root` is the folder that holds one sub-folder per model and arm (`<model>_tools-plain`
for the plain system message, `<model>_tools` for the steered one), each with a
`trials.jsonl` of one row per instance. The rows are kept outside this repository.

A planner call is counted in two ways, and the script halts if they differ in any trial:
the field `planner_tools_called` of the row, and the names in `result.tool_calls` that
are `classic_planner` or `numeric_planner`. It also halts unless an arm holds the 260
instances once each, and unless the count of trials in which a planner returned a valid
plan (`tool_plan_valid`) is the one in Table `tab:ipc26` of the paper.

Each model is its own corpus: nothing is pooled, ranked or tested.

Writes `ipc26_planner_calls.md` to `--out-dir`, the LaTeX rows of Table `tab:ipc26-calls`
of `paper/supplement_source.tex` to `tools/reanalysis/out/tex/ipc26_planner_calls.tex`,
and with `--numbers` the same markdown into the generated block of
`development/NUMBERS.md`.
"""
from __future__ import annotations

import argparse
import ast
import json
import sys
from pathlib import Path

from tools.reanalysis.gen_common import md_table, write_numbers

REPO = Path(__file__).resolve().parents[2]
TAG = "IPC26-PLANNER-CALLS"
PLANNERS = {"classic_planner", "numeric_planner"}
N = 260
# name in the paper, folder prefix, name in LaTeX, valid planner plans in Table tab:ipc26
# (plain, steered)
MODELS = (
    ("GPT 6.2 Sol", "gpt-6.2-sol", "GPT~6.2 Sol", (4, 95)),
    ("Claude Sonnet 5.5", "claude-sonnet-5-5-hosted", "Claude Sonnet~5.5", (85, 102)),
    ("Claude Haiku 5.5", "claude-haiku-5-5-hosted", "Claude Haiku~5.5", (79, 93)),
    ("Qwen3.5-397B", "qwen3-5-397b-a17b-hosted", "Qwen3.5-397B", (73, 72)),
    ("Qwen3.5-122B", "qwen3.5-122b-a10b-hosted", "Qwen3.5-122B", (81, 77)),
    ("Qwen3.5-35B", "qwen3.5-35b-a3b-hosted", "Qwen3.5-35B", (19, 57)),
)
ARMS = (("plain", "_tools-plain"), ("steered", "_tools"))


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def tool_names(res: dict) -> list[str]:
    calls = res.get("tool_calls") or []
    if isinstance(calls, str):
        calls = ast.literal_eval(calls)
    return [c["name"] for c in calls]


def count_arm(folder: Path, valid_expected: int) -> dict:
    rows = [json.loads(line) for line in (folder / "trials.jsonl").read_text().splitlines() if line]
    if len(rows) != N or len({r["instance"] for r in rows}) != N:
        halt(f"{folder.name}: {len(rows)} rows, expected {N} instances once each")
    planner = any_tool = both = 0
    for r in rows:
        names = tool_names(r["result"])
        by_field = set(r["planner_tools_called"])
        by_calls = set(names) & PLANNERS
        if by_field != by_calls:
            halt(f"{folder.name} {r['instance']}: planner calls {by_field} against {by_calls}")
        planner += bool(by_field)
        both += by_field == PLANNERS
        any_tool += bool(names)
    valid = sum(bool(r["tool_plan_valid"]) for r in rows)
    if valid != valid_expected:
        halt(f"{folder.name}: {valid} valid planner plans, Table tab:ipc26 has {valid_expected}")
    return {"planner": planner, "any_tool": any_tool, "both": both, "valid": valid}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", required=True, type=Path)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    md_rows, tex_rows = [], []
    for i, (name, prefix, tex_name, valid) in enumerate(MODELS):
        c = {arm: count_arm(args.root / f"{prefix}{suffix}", valid[k])
             for k, (arm, suffix) in enumerate(ARMS)}
        md_rows.append([name] + [c[arm][k] for arm, _ in ARMS
                                 for k in ("planner", "any_tool", "both", "valid")])
        if i == 3:
            tex_rows.append("\\addlinespace")
        tex_rows.append(" & ".join([tex_name] + [f"${c[arm][k]}$" for k in ("planner", "any_tool")
                                                 for arm, _ in ARMS]) + " \\\\")
    md = (
        "Post hoc and descriptive (2026-12-13); a count over the stored rows, nothing graded. "
        f"Trials of {N} per arm. \"A planner\": at least one call to `classic_planner` or "
        "`numeric_planner`. \"Any tool\": at least one tool call of any kind. \"Both planners\": "
        "the trial called both. \"Valid planner plan\": the registered count of Table "
        "`tab:ipc26`, reproduced as a check. Each model is its own corpus.\n\n"
        + md_table(["model", "plain: a planner", "plain: any tool", "plain: both planners",
                    "plain: valid planner plan", "steered: a planner", "steered: any tool",
                    "steered: both planners", "steered: valid planner plan"], md_rows)
        + "\n"
    )
    tex_path = REPO / "tools" / "reanalysis" / "out" / "tex" / "ipc26_planner_calls.tex"
    tex_path.parent.mkdir(parents=True, exist_ok=True)
    tex_path.write_text("\n".join(tex_rows) + "\n")
    print(f"wrote {tex_path}")
    if args.out_dir:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        (args.out_dir / "ipc26_planner_calls.md").write_text(md)
        print(f"wrote {args.out_dir}/ipc26_planner_calls.md")
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
