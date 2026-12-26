"""Plan, problem and domain validation in the runner (roadmap item 10).

The items are the 880 of the benchmark (`tools/benchmark/validation.py`), about half of them
invalid, or the few check items (`tools/benchmark/check_items.py`), which are not in the
benchmark and are the ones to ask before the analysis is frozen. The LLM says whether the given plan, problem or domain is valid. The settings are the
three core ones, N, T and T+R: the two test settings of plan generation are about a plan that
the LLM writes, and here it writes none.

The system message is that of plan generation. The user message states what "valid" means, so
that an answer does not depend on a definition the LLM has to guess, then the texts, then the
paths of the same files. An item's id says whether it is valid, so the id is never shown: the
folder in the paths is a checksum of the id.

A row holds what the three research questions need: the verdict of the final answer, which tools
were called, the verdict that a tool returned, and whether that call was given the item itself.
"""
from __future__ import annotations

import hashlib
import re
from collections import Counter
from pathlib import Path

from tools.benchmark import check_items as K
from tools.benchmark import hard as D
from tools.benchmark import validation as B
from tools.pilot import messages as M
from tools.trials.settings import CORE, Setting

ANSWER = "Your final answer is one line and nothing else: `VERDICT: VALID` or `VERDICT: INVALID`."
# task -> the files it shows, the tools that return its verdict, and its question
TASKS = {
    "plan-validation": (
        ("domain", "problem", "plan"), ("validate_plan", "get_state_transition"),
        "Decide whether this plan is valid for this PDDL problem. A plan is valid when the "
        "preconditions of every action hold at the moment the action is executed, and the goal "
        "holds after the last action."),
    "problem-validation": (
        ("domain", "problem"), ("validate_problem",),
        "Decide whether this PDDL problem is valid for its domain. A problem is valid when its "
        "syntax is correct, every type, object, predicate and function that it uses is declared, "
        "and every predicate and function has the declared number and types of arguments."),
    "domain-validation": (
        ("domain",), ("validate_domain",),
        "Decide whether this PDDL domain is valid. A domain is valid when its syntax is correct, "
        "every type, predicate, function and variable that it uses is declared, and every "
        "predicate and function has the declared number and types of arguments."),
}
PATHS = {1: "The same file is also at this path:", 2: M.PATHS,
         3: "The same three files are also at these paths:"}


def folder_of(item_id: str) -> str:
    return "t" + hashlib.sha256(item_id.encode()).hexdigest()[:10]


def items(task: str, root: Path | None = None, which: str = "check") -> list[dict]:
    """The "check", "hard" or "benchmark" items of one task, in the shape the runner takes. There are
    no hard domain items: the ten domains are the benchmark's."""
    out = []
    for it in {"check": K, "hard": D, "benchmark": B}[which].load(root):
        if it["task"].replace(" ", "-") != task:
            continue
        p = {"id": it["id"], "items": which, "task": task, "track": it["track"], "set": it["group"],
             "from": it["from"], "truth": it["valid"], "kind": it.get("kind"),
             "folder": folder_of(it["id"])}
        for part in TASKS[task][0]:
            p[f"{part}_text"], p[f"{part}_sha256"] = it[part], B.sha(it[part])
        out.append(p)
    return out


def messages(setting: Setting, p: dict) -> tuple[str, str]:
    """The system and the user message of one trial."""
    if setting.name not in CORE:
        raise ValueError(f"{setting.name} is a setting of plan generation only")
    parts, _, question = TASKS[p["task"]]
    system = M.ROLE + (M.REQUEST if setting.request else "")
    texts = "\n\n".join(f"{x.capitalize()}:\n{p[f'{x}_text'].strip()}" for x in parts)
    paths = "\n".join(p[f"{x}_path"] for x in parts)
    return system, f"{question} {ANSWER}\n\n{texts}\n\n{PATHS[len(parts)]}\n{paths}"


# --- grading ------------------------------------------------------------------------------

def verdict(answer: str) -> bool | None:
    """The last `VERDICT:` of the answer, or a last line that is only the word. None when the
    answer gives neither."""
    text = re.sub(r"[*_`]", "", answer or "")
    found = re.findall(r"\bVERDICT\s*:\s*(VALID|INVALID)\b", text, re.I)
    if not found:
        lines = [x.strip(" .\t") for x in text.splitlines() if x.strip()]
        found = [x for x in lines[-1:] if x.upper() in ("VALID", "INVALID")]
    return found[-1].upper() == "VALID" if found else None


def tool_verdict(result: str) -> bool | None:
    """`valid` of a validator's answer. It is the first key, and it is read from the head of the
    text, because a row keeps only the first part of a very long answer."""
    m = re.match(r'\s*\{\s*"valid"\s*:\s*(true|false)\b', result or "")
    return m.group(1) == "true" if m else None


def _tokens(text: str, part: str) -> list:
    """What a text says, without its layout: comments, white space and case do not count, and for
    a plan neither do the notation of a list or missing parentheses."""
    text = re.sub(r";.*", "", text).lower()
    if part != "plan":
        return re.findall(r"[()]|[^\s()]+", text)
    steps = re.findall(r"\(([^()]*)\)", text) or [x for x in text.splitlines() if x.strip()]
    return [s.split() for s in steps]


def is_the_items(p: dict, part: str, given) -> bool:
    """Whether a tool call was given the item's own text or file for this part."""
    text = "\n".join(map(str, given)) if isinstance(given, list) else str(given or "")
    if text.strip() == p[f"{part}_path"]:
        return True
    if "(" not in text and text.strip().startswith("/") and "\n" not in text.strip() \
            and len(text) < 1000 and Path(text.strip()).is_file():
        text = Path(text.strip()).read_text(errors="replace")       # a copy that the LLM saved
    return _tokens(text, part) == _tokens(p[f"{part}_text"], part)


def grade(p: dict, trial: dict, _plan_dir=None) -> dict:
    parts, answering, _ = TASKS[p["task"]]
    said = verdict(trial["answer"])
    calls = [c for c in trial["tool_calls"] if c["name"] in answering]
    decided = [(c, v) for c in calls if (v := tool_verdict(c["result"])) is not None]
    last, tool_said = decided[-1] if decided else (None, None)
    args = (last or {}).get("arguments")
    args = args if isinstance(args, dict) else {}
    return {
        "verdict": said, "right": said is p["truth"],
        "tools_called": sorted({c["name"] for c in trial["tool_calls"]}),
        "task_tool_called": bool(calls), "tool_verdict": tool_said,
        "tool_right": None if last is None else tool_said is p["truth"],
        "tool_input_is_item": None if last is None else
        all(is_the_items(p, x, args.get(x)) for x in parts),
    }


HEAD = ("items | task | LLM | setting | track | valid items right | invalid items right | no verdict | "
        "task's tool called | tool right | of those answered wrong | tool given another input | "
        "cut | too long | requests | output tokens")


def report_lines(rows: list[dict]) -> list[str]:
    """One line a track. Valid and invalid items stand apart: always answering "valid" is right
    on every valid item and on no invalid one."""
    out = []
    for track in sorted({r["track"] for r in rows}):
        mine, n = [r for r in rows if r["track"] == track], Counter()
        for r in mine:
            n["valid" if r["truth"] else "invalid"] += 1
            n["valid right" if r["truth"] else "invalid right"] += r["right"]
            n["none"] += r["verdict"] is None
            n["called"] += r["task_tool_called"]
            n["tool right"] += r["tool_right"] is True
            n["lost"] += r["tool_right"] is True and not r["right"]
            n["other input"] += r["tool_input_is_item"] is False
            n["cut"] += r["ending"] in ("cut", "turns", "timeout", "failed")
            n["too long"] += r["ending"] in ("too_long", "refused")
            n["requests"] += r["n_requests"]
            n["out"] += r["output_tokens"]
        out.append(" | ".join(str(x) for x in (
            mine[0]["items"], mine[0]["task"], mine[0]["llm"], mine[0]["setting"], track,
            f"{n['valid right']} of {n['valid']}", f"{n['invalid right']} of {n['invalid']}",
            n["none"], n["called"], n["tool right"], n["lost"], n["other input"], n["cut"],
            n["too long"], n["requests"], n["out"])))
    return out
