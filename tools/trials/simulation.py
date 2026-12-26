"""Plan simulation in the runner: the state after the last action of a plan.

The items are the 225 of the benchmark or the 18 check items (`tools/benchmark/simulation.py`).
The LLM gives the last state only. The simulator returns that state in full, so an answer that is
wrong after a right call is a result that was not carried over, whatever the length of the plan.
Settings: N, T and T+R. As in the other tasks, the folder that the LLM sees is a checksum.

An answer is right when it holds exactly the atoms and numeric values of the reference, in any
order; case and white space do not count, and a value may be off by 0.0001.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from tools.benchmark import simulation as B
from tools.benchmark.validation import sha
from tools.pilot import messages as M
from tools.trials.settings import CORE, Setting
from tools.trials.validation import PATHS, folder_of, is_the_items

TASK = "plan-simulation"
TOOL = "get_state_transition"
PARTS = ("domain", "problem", "plan")
QUESTION = (
    "Execute this plan from the initial state of the problem and give the state after its last "
    "action. Every action of the plan is applicable; the plan need not reach the goal. The state is "
    "every ground atom that is true and every numeric fluent with its value, including those that no "
    "action changes. Your final answer is one line and nothing else, in this form, the items in any "
    "order: `STATE: (p a b) (q c) (= (f a) 4)`")


def items(root: Path | None = None, which: str = "check") -> list[dict]:
    out = []
    for it in B.load(root, which):
        p = {"id": it["id"], "items": which, "task": TASK, "track": it["track"], "set": it["group"],
             "from": it["from"], "length": it["length"], "folder": folder_of(it["id"]),
             "reference_text": it["state"], "reference_sha256": sha(it["state"])}
        for part in PARTS:
            p[f"{part}_text"], p[f"{part}_sha256"] = it[part], sha(it[part])
        out.append(p)
    return out


def messages(setting: Setting, p: dict) -> tuple[str, str]:
    if setting.name not in CORE:
        raise ValueError(f"{setting.name} is a setting of plan generation only")
    texts = "\n\n".join(f"{x.capitalize()}:\n{p[f'{x}_text'].strip()}" for x in PARTS)
    paths = "\n".join(p[f"{x}_path"] for x in PARTS)
    return M.ROLE + (M.REQUEST if setting.request else ""), \
        f"{QUESTION}\n\n{texts}\n\n{PATHS[3]}\n{paths}"


def answered(answer: str) -> tuple | None:
    """The state after the last `STATE:`, or None when the answer has none."""
    parts = re.split(r"\bSTATE\s*:", re.sub(r"[*`]", "", answer or ""), flags=re.I)
    state = B.read_state(parts[-1]) if len(parts) > 1 else (set(), {})
    return state if any(state) else None


def tool_state(result: str) -> tuple | None:
    try:
        out = json.loads(result)
        return B.read_state(B.state_text(out["final_state"]))
    except (TypeError, ValueError, KeyError):
        return None


def grade(p: dict, trial: dict, _plan_dir=None) -> dict:
    ref = B.read_state(p["reference_text"])
    said = answered(trial["answer"])
    calls = [c for c in trial["tool_calls"] if c["name"] == TOOL]
    gave = [(c, s) for c in calls if (s := tool_state(c["result"])) is not None]
    last, tool_said = gave[-1] if gave else (None, None)
    args = (last or {}).get("arguments")
    args = args if isinstance(args, dict) else {}
    diff = B.differences(ref, said) if said else {"missing": None, "extra": None, "wrong_value": None}
    return {
        "answered": said is not None, "right": said is not None and B.same(ref, said),
        "state_size": len(ref[0]) + len(ref[1]), **diff,
        "tools_called": sorted({c["name"] for c in trial["tool_calls"]}),
        "task_tool_called": bool(calls),
        "tool_right": None if last is None else B.same(ref, tool_said),
        "tool_input_is_item": None if last is None else
        all(is_the_items(p, x, args.get(x)) for x in PARTS),
    }


HEAD = ("items | LLM | setting | actions | rows | right | no state | tool called | tool right | of "
        "those answered wrong | tool given another input | cut | too long | requests | output tokens")


def report_lines(rows: list[dict]) -> list[str]:
    """One line for each length of the plan."""
    out = []
    for length in sorted({r["length"] for r in rows}):
        mine, n = [r for r in rows if r["length"] == length], Counter()
        for r in mine:
            n["right"] += r["right"]
            n["none"] += not r["answered"]
            n["called"] += r["task_tool_called"]
            n["tool right"] += r["tool_right"] is True
            n["lost"] += r["tool_right"] is True and not r["right"]
            n["other input"] += r["tool_input_is_item"] is False
            n["cut"] += r["ending"] in ("cut", "turns", "timeout", "failed")
            n["too long"] += r["ending"] in ("too_long", "refused")
            n["requests"] += r["n_requests"]
            n["out"] += r["output_tokens"]
        out.append(" | ".join(str(x) for x in (
            mine[0]["items"], mine[0]["llm"], mine[0]["setting"], length, len(mine), n["right"],
            n["none"], n["called"], n["tool right"], n["lost"], n["other input"], n["cut"],
            n["too long"], n["requests"], n["out"])))
    return out
