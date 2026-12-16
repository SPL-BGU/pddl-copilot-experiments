"""One call of a pddl-copilot tool, in its own process, under that plugin's venv Python.

    worker.py solve    DOMAIN PROBLEM  PLUGINS_DIR JSON_OUT
    worker.py validate DOMAIN PROBLEM  PLUGINS_DIR JSON_OUT PLAN

The tool function is the one the MCP server offers, called with file paths. The planner's
limits come from the environment the driver sets: PDDL_TIMEOUT (seconds) and
JAVA_TOOL_OPTIONS (-Xmx, the Java heap). No model is called.
"""
from __future__ import annotations

import json
import os
import resource
import sys
import time


def solve(plugins: str, domain: str, problem: str) -> dict:
    sys.path.insert(0, os.path.join(plugins, "pddl-solver", "server"))
    import solver_server as S
    wall, mono = time.time(), time.monotonic()
    out = S.numeric_planner(domain, problem)
    wall, mono = time.time() - wall, time.monotonic() - mono
    try:                                    # a planner stopped at its limit is killed and not
        while True:                         # waited for; its usage counts only after this
            os.wait()
    except ChildProcessError:
        pass
    used = resource.getrusage(resource.RUSAGE_CHILDREN)
    rec = {"limit_s": S.DEFAULT_TIMEOUT, "wall_s": round(wall, 2),
           # the clock went on while the laptop slept: the call did not get its time
           "slept_s": round(max(0.0, wall - mono), 1),
           "cpu_s": round(used.ru_utime + used.ru_stime, 1),
           "peak_mem_gb": round(used.ru_maxrss / (2 ** 30 if sys.platform == "darwin" else 2 ** 20), 2)}
    message = str(out.get("message", "")) + str(out.get("log", ""))
    if out.get("plan"):
        rec.update(status="solved", solve_time=out["solve_time"], plan=out["plan"])
    elif "OutOfMemoryError" in message or "out of memory" in message:
        rec.update(status="memory", message=message[-600:])
    elif "timed out" in message:
        rec.update(status="time")
    elif out.get("note"):
        rec.update(status="says unsolvable", solve_time=out.get("solve_time"))
    else:
        rec.update(status="failed", message=message[-1500:])
    return rec


def validate(plugins: str, domain: str, problem: str, plan: str) -> dict:
    sys.path.insert(0, os.path.join(plugins, "pddl-validator", "server"))
    import validator_server as V
    t = time.monotonic()
    out = V.validate_plan(domain, problem, plan, verbose=False)
    return {"valid": out.get("valid"), "seconds": round(time.monotonic() - t, 2),
            "message": str(out.get("message") or "")[-600:]}


if __name__ == "__main__":
    mode, dom, prob, plugins_dir, json_out, *rest = sys.argv[1:]
    try:
        record = solve(plugins_dir, dom, prob) if mode == "solve" \
            else validate(plugins_dir, dom, prob, rest[0])
    except Exception as e:  # noqa: BLE001  the driver must get a record for every call
        record = {"status": "worker error", "valid": None, "message": repr(e)[-1500:]}
    with open(json_out + ".tmp", "w") as f:
        json.dump(record, f)
    os.replace(json_out + ".tmp", json_out)
