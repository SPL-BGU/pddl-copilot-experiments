#!/usr/bin/env python3
"""LaTeX rows of the paper's tables of prompt examples.

    python -m tools.reanalysis.prompt_examples_tex [--excerpt] [--out FILE]

With --excerpt: the three rows of Table `tab:prompts` in the body (plan generation on the
five-task benchmark). Without it: the full table, kept in `paper/supplement_source.tex`.

One row per task of the main benchmark, one for PlanBench and one for the IPC 2026
numeric track. Each row shows the system message of the no-tools arm, the system
message of the tool arm (two for IPC 2026) and the first of the user wordings, as the
gateway runs sent them. No text is typed here: every message is read from the code
that built the requests, and the script halts unless its sha256 equals the one the
runs recorded in their `run_manifest.json`:

  * main benchmark, no tools: `pddl_eval.control_prompts` ("format-stated") for solve
    and simulate, `pddl_eval.prompts.WITHOUT_TOOLS_SYSTEM_BY_TASK` for the three
    validation tasks; tools: `pddl_eval.prompts.WITH_TOOLS_SYSTEM_BY_TASK`; user:
    `PROMPT_TEMPLATES[task][11]` (the first of the three wordings v11 to v13).
  * PlanBench: the two system texts of `planbench/engine.py` (`_PB_POLICY_*` plus
    `_PB_SHARED_T1_FORMAT`). The user message is PlanBench's own prompt of the instance.
  * IPC 2026: no tools and the steered tool arm use the solve texts of the main
    benchmark; the plain tool arm uses `WITH_TOOLS_SYSTEM_NEUTRAL_BY_TASK["solve"]`.

The hashes below were copied on 2026-12-12 from the manifests of the runs
(`results/hosted-gpt62sol`, `results/planbench-hub/gpt-6.2-sol`,
`results/ipc26-numeric/gpt-6.2-sol_*`; local, not in git).

Two changes are made for print, both stated in the table's caption: line breaks are not
shown, and the arXiv identifier inside the solve tool-arm message is shown as
"[citation]" (the paper is anonymous). `paper/main.tex` holds a pasted copy of the rows.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))

from pddl_eval import control_prompts as C  # noqa: E402
from pddl_eval import prompts as P  # noqa: E402

# sha256 of the system texts as recorded by the runs (run_manifest.json, system_sha256).
RECORDED = {
    ("main", "tools", "solve"): "9b179ca12c2cd2220b46c5478bc637f6dd47356a2f81a4795d3541ecdf6dbb2c",
    ("main", "tools", "validate_domain"): "2351f7b2257621ca0155af5206a4304ba7bef79caf974712ac2563101dda839d",
    ("main", "tools", "validate_problem"): "fa18dc28613de2ae12a75efca36bd2aaeb3950fd6f6b6cf7d176295a6a88c54e",
    ("main", "tools", "validate_plan"): "dae2e397c4fc933163608debcab8a6004c170db9f1242ea53b1953909a616f0f",
    ("main", "tools", "simulate"): "ebf8e7fe9d55ab56b9d2d4ba02be4f2b7770fe1b9fdd4d77bba790a68a0d0ac6",
    ("main", "no-tools", "solve"): "3dbc1baf9e2670b024a7fec73b2fe7031c5fa5a5c13b711a12b18debf0ad0588",
    ("main", "no-tools", "simulate"): "7ccf5d9deccd98e72590f3649113929ea099ba855a72db1c571e91b6d1d47cf9",
    ("planbench", "no-tools"): "b2caf1a2048666d05384a050085e4041f6bd05275970b16e7e033ad9df5bdf10",
    ("planbench", "tools"): "61e8b86d60b11f8426509809a522e645b7e3a499685fbb54248ed1ad26a6bec8",
}
# Hash prefixes checked on 2026-12-12 against the manifests for the texts that the
# manifests name only by their full hash elsewhere (validation tasks without tools; the
# plain tool arm of IPC 2026): they are compared with the code's own texts below.

TASKS = [
    ("solve", "Plan generation"),
    ("validate_domain", "Domain checking"),
    ("validate_problem", "Problem checking"),
    ("validate_plan", "Plan validation"),
    ("simulate", "Plan simulation"),
]


class Halt(Exception):
    pass


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def need(cond: bool, what: str) -> None:
    if not cond:
        raise Halt(what)


def planbench_texts() -> dict[str, str]:
    """The three string constants of planbench/engine.py, read without importing it."""
    tree = ast.parse((REPO / "planbench" / "engine.py").read_text(encoding="utf-8"))
    out = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in ("_PB_POLICY_TOOLS", "_PB_POLICY_NOTOOLS",
                                           "_PB_SHARED_T1_FORMAT")):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    need(len(out) == 3, "planbench/engine.py: the three _PB_ texts were not found")
    return out


def no_tools_system(task: str) -> str:
    if task in C.CONTROL_TASKS:
        return C.NO_TOOLS_SYSTEM_CONTROL["format-stated"][task]
    return P.WITHOUT_TOOLS_SYSTEM_BY_TASK[task]


_SPECIAL = {"\\": r"\textbackslash{}", "{": r"\{", "}": r"\}", "_": r"\_", "%": r"\%",
            "&": r"\&", "#": r"\#", "$": r"\$", "^": r"\^{}", "~": r"\~{}",
            "—": "---", '"': r"\textquotedbl{}"}


def esc(text: str) -> str:
    return "".join(_SPECIAL.get(ch, ch) for ch in text)


def tex(text: str) -> str:
    """Escape a message for a p-column. `code` becomes \\texttt, the three file slots
    become italic placeholders, and line breaks become spaces."""
    text = text.replace("(arXiv:2509.12987)", "([citation])")
    text = re.sub(r"\s*\n\s*", " ", text.strip())
    parts = re.split(r"(`[^`]*`|<<[a-z]+>>)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(r"\texttt{" + esc(part[1:-1]) + "}")
        elif part.startswith("<<"):
            out.append(r"\emph{$\langle$" + part[2:-2] + r"$\rangle$}")
        else:
            out.append(esc(part))
    return "".join(out)


def user_message(task: str) -> str:
    template = P.PROMPT_TEMPLATES[task][11]
    return template.format(domain="<<domain>>", problem="<<problem>>", plan="<<plan>>")


def rows() -> list[str]:
    for task, _ in TASKS:
        need(sha(P.WITH_TOOLS_SYSTEM_BY_TASK[task]) == RECORDED[("main", "tools", task)],
             f"tool-arm system text of {task} differs from the runs' record")
    for task in C.CONTROL_TASKS:
        need(sha(no_tools_system(task)) == RECORDED[("main", "no-tools", task)],
             f"no-tools system text of {task} differs from the runs' record")
    pb = planbench_texts()
    pb_no = pb["_PB_POLICY_NOTOOLS"] + pb["_PB_SHARED_T1_FORMAT"]
    pb_yes = pb["_PB_POLICY_TOOLS"] + pb["_PB_SHARED_T1_FORMAT"]
    need(sha(pb_no) == RECORDED[("planbench", "no-tools")], "PlanBench no-tools text differs")
    need(sha(pb_yes) == RECORDED[("planbench", "tools")], "PlanBench tool-arm text differs")

    out = []
    for task, name in TASKS:
        out.append(f"{name} & {tex(no_tools_system(task))} & "
                   f"{tex(P.WITH_TOOLS_SYSTEM_BY_TASK[task])} & {tex(user_message(task))} \\\\")
        out.append(r"\addlinespace")
    out.append("PlanBench, plan generation & "
               f"{tex(pb['_PB_POLICY_NOTOOLS'])} \\emph{{[format clause]}} & "
               f"{tex(pb['_PB_POLICY_TOOLS'])} \\emph{{[format clause]}} & "
               "The benchmark's own prompt of the instance: the domain in words, one "
               "solved example and the new problem. \\\\")
    out.append(r"\addlinespace")
    out.append("IPC 2026, plan generation & As plan generation above. & "
               f"Plain arm: {tex(P.WITH_TOOLS_SYSTEM_NEUTRAL_BY_TASK['solve'])} "
               "Steered arm: as plan generation above. & "
               "As plan generation above, the first wording only. \\\\")
    out.append("% format clause of the two PlanBench system messages, for the caption:")
    out.append("% " + tex(pb["_PB_SHARED_T1_FORMAT"]))
    return out


def excerpt_rows() -> list[str]:
    """Three rows for the single-column table of the body: the two system messages and
    the user message of plan generation on the five-task benchmark."""
    need(sha(P.WITH_TOOLS_SYSTEM_BY_TASK["solve"]) == RECORDED[("main", "tools", "solve")],
         "tool-arm system text of solve differs from the runs' record")
    need(sha(no_tools_system("solve")) == RECORDED[("main", "no-tools", "solve")],
         "no-tools system text of solve differs from the runs' record")
    return [f"System, no tools & {tex(no_tools_system('solve'))} \\\\",
            r"\addlinespace",
            f"System, tools offered & {tex(P.WITH_TOOLS_SYSTEM_BY_TASK['solve'])} \\\\",
            r"\addlinespace",
            f"User, both arms & {tex(user_message('solve'))} \\\\"]


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", help="write the rows here (default: stdout)")
    ap.add_argument("--excerpt", action="store_true",
                    help="the three rows of the body's table (plan generation only); "
                         "without it, the full table of the supplement")
    a = ap.parse_args(argv)
    try:
        text = "\n".join(excerpt_rows() if a.excerpt else rows()) + "\n"
    except Halt as e:
        print(f"halt: {e}", file=sys.stderr)
        return 2
    if a.out:
        Path(a.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
