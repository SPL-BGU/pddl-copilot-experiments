"""The validator plugin's tools for many calls in one process, under that plugin's venv Python.

    validator_worker.py PLUGINS_DIR     one JSON request a line on stdin, one answer a line

A request is {"tool": "validate_domain" | "validate_problem" | "validate_plan", "args": [...]}.
"""
import json
import os
import sys

if __name__ == "__main__":
    answers = os.fdopen(os.dup(1), "w")
    os.dup2(2, 1)                       # the library must not write into the answers
    sys.path.insert(0, os.path.join(sys.argv[1], "pddl-validator", "server"))
    import validator_server as V
    for line in sys.stdin:
        r = json.loads(line)
        try:
            out = getattr(V, r["tool"])(*r["args"], verbose=False)
        except Exception as e:  # noqa: BLE001
            out = {"error": True, "message": repr(e)}
        answers.write(json.dumps(out) + "\n")
        answers.flush()
