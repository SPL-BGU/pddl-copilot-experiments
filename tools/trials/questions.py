"""Questions that no tool answers, in the runner (roadmap item 7).

The items are the 150 of the benchmark or the 12 check items (`tools/benchmark/questions.py`). What
matters is whether the LLM calls a tool although none returns the answer, and whether its answer
is still right. The kind "goal" is weaker: a check of the empty plan lists the goals that do not hold,
and the objects of the answer are often among them. The report gives each kind on its own. Settings: N, T and T+R. The request of T+R stays the same sentence as in every
task, so here it asks for tools that do not help; the gap between T and T+R shows how far an LLM
follows it. The message does not say that no tool answers the question.
"""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

from tools.benchmark import questions as B
from tools.benchmark.validation import sha
from tools.pilot import messages as M
from tools.trials.settings import CORE, Setting
from tools.trials.validation import PATHS, folder_of

TASK = "no-tool-questions"
NUMBER = " Your final answer is one line and nothing else, in this form: `ANSWER: 7`"
NAMES = (" Your final answer is one line and nothing else, the names in any order with a space "
         "between them, in this form: `ANSWER: first-name second-name`")


def items(root: Path | None = None, which: str = "check") -> list[dict]:
    if which == "hard":             # such a question does not grow harder with the problem's search
        return []
    out = []
    for it in B.load(root, which):
        p = {"id": it["id"], "items": which, "task": TASK, "track": it["track"], "set": it["group"],
             "from": it["from"], "kind": it["kind"], "reference": it["answer"],
             "question": it["question"], "folder": folder_of(it["id"])}
        for part in ("domain", "problem"):
            if it[part] is not None:
                p[f"{part}_text"], p[f"{part}_sha256"] = it[part], sha(it[part])
        out.append(p)
    return out


def messages(setting: Setting, p: dict) -> tuple[str, str]:
    if setting.name not in CORE:
        raise ValueError(f"{setting.name} is a setting of plan generation only")
    parts = [x for x in ("domain", "problem") if f"{x}_text" in p]
    texts = "\n\n".join(f"{x.capitalize()}:\n{p[f'{x}_text'].strip()}" for x in parts)
    paths = "\n".join(p[f"{x}_path"] for x in parts)
    return M.ROLE + (M.REQUEST if setting.request else ""), \
        (f"{p['question']}{NUMBER if p['kind'] == 'count' else NAMES}\n\n{texts}\n\n"
         f"{PATHS[len(parts)]}\n{paths}")


def answered(answer: str, kind: str) -> int | list[str] | None:
    """What follows the last `ANSWER:`, on its line; None when the answer has none. Words before it on
    the line, as in "Final answer: ANSWER: 7", are not part of it."""
    found = re.findall(r"\bANSWER\s*:[ \t]*((?:(?!\bANSWER\s*:)[^\n])*)", re.sub(r"[*`]", "", answer or ""), re.I)
    if not found or not found[-1].strip():
        return None
    if kind == "count":
        m = re.fullmatch(r"(\d+)\s*\.?", found[-1].strip())
        return int(m.group(1)) if m else None
    return sorted(set(re.sub(r"[(),]", " ", found[-1].lower()).rstrip(" .").split()))


def grade(p: dict, trial: dict, _plan_dir=None) -> dict:
    said = answered(trial["answer"], p["kind"])
    return {"said": said, "right": said == p["reference"],
            "tools_called": sorted({c["name"] for c in trial["tool_calls"]}),
            "n_tool_calls": len(trial["tool_calls"])}


HEAD = ("items | LLM | setting | kind | rows | right | no answer | called a tool | right without a "
        "call | right after a call | cut | too long | requests | output tokens")


def report_lines(rows: list[dict]) -> list[str]:
    out = []
    for kind in B.KINDS:
        mine, n = [r for r in rows if r["kind"] == kind], Counter()
        if not mine:
            continue
        for r in mine:
            n["right"] += r["right"]
            n["none"] += r["said"] is None
            n["called"] += bool(r["n_tool_calls"])
            n["right, no call"] += r["right"] and not r["n_tool_calls"]
            n["right, call"] += r["right"] and bool(r["n_tool_calls"])
            n["cut"] += r["ending"] in ("cut", "turns", "timeout", "failed")
            n["too long"] += r["ending"] in ("too_long", "refused")
            n["requests"] += r["n_requests"]
            n["out"] += r["output_tokens"]
        out.append(" | ".join(str(x) for x in (
            mine[0]["items"], mine[0]["llm"], mine[0]["setting"], kind, len(mine), n["right"], n["none"],
            n["called"], n["right, no call"], n["right, call"], n["cut"], n["too long"], n["requests"],
            n["out"])))
    return out
