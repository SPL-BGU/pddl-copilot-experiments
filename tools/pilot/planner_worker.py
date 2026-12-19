"""One planner call, or one plan validation, in its own process under the plugin's venv Python.

    planner_worker.py solve    TOOL DOMAIN PROBLEM PLUGINS_DIR JSON_OUT
    planner_worker.py validate -    DOMAIN PROBLEM PLUGINS_DIR JSON_OUT PLAN

TOOL is `classic_planner` or `numeric_planner`, the function the MCP server offers, called with
file paths. The limits come from the environment: PDDL_TIMEOUT and JAVA_TOOL_OPTIONS.
"""
from __future__ import annotations

import json
import os
import resource
import sys
import time

if __name__ == "__main__":
    mode, tool, dom, prob, plugins, json_out, *rest = sys.argv[1:]
    try:
        if mode == "solve":
            sys.path.insert(0, os.path.join(plugins, "pddl-solver", "server"))
            import solver_server as S
            t = time.monotonic()
            out = getattr(S, tool)(dom, prob)
            rec = {"limit_s": S.DEFAULT_TIMEOUT, "wall_s": round(time.monotonic() - t, 2)}
            try:                    # a planner stopped at its limit is killed and not waited for
                while True:
                    os.wait()
            except ChildProcessError:
                pass
            used = resource.getrusage(resource.RUSAGE_CHILDREN)
            rec["peak_mem_gb"] = round(used.ru_maxrss / (
                2 ** 30 if sys.platform == "darwin" else 2 ** 20), 2)
            message = str(out.get("message", "")) + str(out.get("log", ""))
            if out.get("plan"):
                rec.update(status="solved", solve_time=out["solve_time"], plan=out["plan"])
            elif "OutOfMemoryError" in message or "out of memory" in message:
                rec.update(status="memory")
            elif "timed out" in message:
                rec.update(status="time")
            elif out.get("note"):
                rec.update(status="says unsolvable")
            else:
                rec.update(status="failed", message=message[-1500:])
        else:
            sys.path.insert(0, os.path.join(plugins, "pddl-validator", "server"))
            import validator_server as V
            t = time.monotonic()
            out = V.validate_plan(dom, prob, rest[0], verbose=False)
            rec = {"valid": out.get("valid"), "seconds": round(time.monotonic() - t, 2)}
    except Exception as e:  # noqa: BLE001  the caller must get a record for every call
        rec = {"status": "worker error", "valid": None, "message": repr(e)[-1500:]}
    with open(json_out, "w") as f:
        json.dump(rec, f)
