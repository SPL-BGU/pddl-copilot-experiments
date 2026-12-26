"""What a row records of its setup, so that two compared rows can be shown to share it.

Every row carries the tools commit, a checksum of the runner's own code, one of the packages
installed for the tools, one of the LLM's settings (its route, cap and extra parameters; nothing of
them can be read from it), the machine and the time. `halt_on_change` stops a cell before it mixes
two setups. A row from before 26 December has none of these and is not compared.
"""
from __future__ import annotations

import hashlib
import json
import platform
import re
import subprocess
import time
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
CODE = ("tools/trials/*.py", "tools/pilot/*.py", "tools/benchmark/simulation.py",
        "tools/reanalysis/ipc26_val_delivered.py", "pddl_eval/scoring.py")
FIXED = ("tools_commit", "runner_sha256", "packages_sha256", "llm_sha256", "machine")


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def packages(plugins: Path) -> list[str]:
    """`name-version` of every package in the environments of the two plugins."""
    return sorted(f"{d.parents[4].name}: {d.name.removesuffix('.dist-info')}"
                  for p in ("pddl-solver", "pddl-validator")
                  for d in (plugins / p / ".venv").glob("lib/python*/site-packages/*.dist-info"))


# Read once, when the program starts: a pull during a run does not change the code that is running.
RUNNER = _sha("".join(f"{p.name}\n{p.read_text()}" for g in CODE for p in sorted(REPO.glob(g))))


@lru_cache
def machine() -> str:
    """The same for one machine whatever its network: macOS can change the host name with it."""
    name = ""
    try:
        if platform.system() == "Darwin":
            out = subprocess.run(["/usr/sbin/ioreg", "-rd1", "-c", "IOPlatformExpertDevice"],
                                 capture_output=True, text=True, timeout=20).stdout
            name = (re.search(r'"IOPlatformUUID" = "([^"]+)"', out) or [""])[0]
        else:
            name = Path("/etc/machine-id").read_text().strip()
    except (OSError, subprocess.SubprocessError):
        pass
    return f"{platform.system()} {platform.machine()} {_sha(name or platform.node())[:8]}"


def stamp(tools_commit: str, plugins: Path, llm: dict) -> dict:
    return {"tools_commit": tools_commit, "runner_sha256": RUNNER,
            "packages_sha256": _sha("\n".join(packages(plugins))),
            "llm_sha256": _sha(json.dumps({k: llm.get(k) or None for k in
                                           ("route", "max_tokens", "extra_body")}, sort_keys=True)),
            "machine": machine()}


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def halt_on_change(where: Path, rows: list[dict], stamped: dict) -> None:
    for k in FIXED:
        old = {r[k] for r in rows if k in r}
        if old - {stamped[k]}:
            raise SystemExit(f"HALT: {where} holds rows with another {k}; the settings and samples of a "
                             "task have one setup. Go on with the setup they were started with")


def halt_on_two_versions(llm: str, rows: list[dict]) -> set:
    """The names under which the gateway served this LLM so far; more than one stops the run."""
    served = {s for r in rows for s in r.get("served_as") or []}
    if len(served) > 1:
        raise SystemExit(f"HALT: the gateway has served {llm} under {len(served)} names; its rows may "
                         "come from two versions of the LLM")
    return served
