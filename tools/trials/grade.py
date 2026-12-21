"""What a trial delivered, and whether it is a valid plan.

The delivered plan is the final answer's plan lines; in a by-reference setting an answer that
names a plan file of this run is read from that file. A plan is valid when the tools copy's own
validator accepts it for the item's files, called outside the conversation. Where the KCL VAL
binary of the earlier runs is on disk, its verdict is recorded beside it.
"""
from __future__ import annotations

import hashlib
import json
import platform
from pathlib import Path

from tools.pilot.planner_alone import call
from tools.reanalysis.ipc26_val_delivered import VAL_REL, VAL_SHA256, final_plan_lines, run_val

PLANNERS = ("classic_planner", "numeric_planner")


def delivered(answer: str, plan_dir: Path | None) -> tuple[list[str], str]:
    """The plan lines of the final answer, and "file" or "text" for where they were read."""
    if plan_dir is not None:
        for line in (answer or "").splitlines():
            path = Path(line.strip().strip("`\"' "))
            if path.is_absolute() and path.is_file() and plan_dir.resolve() in path.resolve().parents:
                return [x.strip() for x in path.read_text().splitlines() if x.strip()], "file"
    return final_plan_lines(answer or ""), "text"


def planner_plan(tool_calls: list[dict]) -> list[str] | None:
    """The plan of the last planner call that returned one, as text or as a file."""
    for c in reversed(tool_calls):
        if c["name"] not in PLANNERS:
            continue
        try:
            out = json.loads(c["result"])
        except (TypeError, ValueError):
            continue
        if isinstance(out, dict) and out.get("plan"):
            return list(out["plan"])
        if isinstance(out, dict) and out.get("plan_file") and Path(out["plan_file"]).is_file():
            return [x.strip() for x in Path(out["plan_file"]).read_text().splitlines() if x.strip()]
    return None


def llm_validated(tool_calls: list[dict]) -> bool:
    """True when a validate_plan call of the LLM came back valid."""
    for c in tool_calls:
        if c["name"] == "validate_plan":
            try:
                if json.loads(c["result"]).get("valid") is True:
                    return True
            except (TypeError, ValueError, AttributeError):
                pass
    return False


class Grader:
    def __init__(self, root: Path, plugins: Path, work: Path):
        self.plugins, self.work, self._seen = plugins, work, {}
        work.mkdir(parents=True, exist_ok=True)
        val = root / VAL_REL
        ok = val.is_file() and hashlib.sha256(val.read_bytes()).hexdigest() == VAL_SHA256
        self.val_cmd = ((["arch", "-x86_64"] if platform.machine() == "arm64" else [])
                        + [str(val)]) if ok else None

    def valid(self, p: dict, lines: list[str]) -> dict:
        """{"valid": bool | None, "val": verdict | None} for a plan on problem `p`."""
        if not lines:
            return {"valid": False, "val": None}
        key = (p["id"], hashlib.sha256("\n".join(lines).encode()).hexdigest())
        if key not in self._seen:
            plan = self.work / f"{key[0]}_{key[1][:16]}.plan"
            plan.write_text("\n".join(lines) + "\n")
            tool = call(self.plugins, "pddl-validator",
                        ["validate", "-", p["domain_path"], p["problem_path"], str(plan)], {}, 1800)
            val = run_val(self.val_cmd, p["domain_text"], p["problem_text"], lines)["verdict"] \
                if self.val_cmd else None
            self._seen[key] = {"valid": tool.get("valid"), "val": val}
        return self._seen[key]

    def grade(self, p: dict, trial: dict, plan_dir: Path | None) -> dict:
        lines, read_from = delivered(trial["answer"], plan_dir)
        got = self.valid(p, lines)
        tool_plan = planner_plan(trial["tool_calls"])
        return {
            "delivered_valid": got["valid"], "delivered_val": got["val"],
            "delivered_len": len(lines), "delivered_from": read_from,
            "planner_called": any(c["name"] in PLANNERS for c in trial["tool_calls"]),
            "planner_plan_valid": self.valid(p, tool_plan)["valid"] if tool_plan else None,
            "delivered_is_planner_plan": bool(tool_plan) and lines == tool_plan,
            "llm_validated": llm_validated(trial["tool_calls"]),
        }
