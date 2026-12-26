"""The copy of the tools a run uses, and the connection to its servers.

A run names a commit of the tools repository. `setup` fetches that commit into a folder of its
own under `external/` and builds the two plugins' environments by running their own tests.
`check` refuses a folder that is not at the named commit, so a run cannot use another version
of the tools than the one it states.
"""
from __future__ import annotations

import asyncio
import fcntl
import os
import subprocess
import sys
import time
from contextlib import AsyncExitStack
from pathlib import Path

TOOLS_REPO = "https://github.com/SPL-BGU/pddl-copilot"
PLUGINS = ("pddl-solver", "pddl-validator")
PLANNERS = ("classic_planner", "numeric_planner")
PLANNER_LOCK = Path("/tmp/pddl-planner.lock")


def tools_dir(root: Path, commit: str) -> Path:
    return root / "external" / f"pddl-copilot-{commit[:7]}"


def _git(folder: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True,
                          check=True).stdout.strip()


def check(root: Path, commit: str) -> Path:
    """The plugins folder of the tools copy at `commit`. Halts when it is not exactly that."""
    folder = tools_dir(root, commit)
    if not (folder / ".git").exists():
        raise SystemExit(f"HALT: no tools copy at {folder}; run `setup --tools-commit {commit}`")
    head = _git(folder, "rev-parse", "HEAD")
    if len(commit) < 7 or not head.startswith(commit):
        raise SystemExit(f"HALT: {folder} is at {head[:12]}, the run names {commit}")
    if _git(folder, "status", "--porcelain", "--untracked-files=no"):
        raise SystemExit(f"HALT: {folder} has changed files; a run needs the commit as it is")
    for p in PLUGINS:
        if not (folder / "plugins" / p / ".venv" / "bin" / "python").exists():
            raise SystemExit(f"HALT: {p} has no environment in {folder}; run `setup` again")
    return folder / "plugins"


def setup(root: Path, commit: str) -> Path:
    """Fetch the tools at `commit` and build the plugins' environments. Safe to repeat."""
    folder = tools_dir(root, commit)
    if not (folder / ".git").exists():
        folder.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "-q", TOOLS_REPO, str(folder)], check=True)
    subprocess.run(["git", "-C", str(folder), "fetch", "-q", "origin"], check=True)
    subprocess.run(["git", "-C", str(folder), "checkout", "-q", "--detach", commit], check=True)
    for p in PLUGINS:       # a plugin's own test builds its environment and then tests it
        print(f"{p}: building the environment and running its tests", flush=True)
        r = subprocess.run([sys.executable, str(folder / "plugins" / p / "tests" / "verify.py")],
                           capture_output=True, text=True)
        tail = (r.stdout or r.stderr).strip().splitlines()[-3:]
        print("  " + "\n  ".join(tail))
        if r.returncode != 0:
            raise SystemExit(f"HALT: the tests of {p} failed at {commit}")
    return check(root, commit)


class ToolsGone(Exception):
    """The connection to a tool server is lost: a fault of the run, and not an answer to the LLM."""


def _lost(e: Exception) -> bool:
    return type(e).__name__ in ("ClosedResourceError", "BrokenResourceError", "EndOfStream") \
        or (type(e).__name__ == "McpError" and "connection closed" in str(e).lower())


class PlannerLock:
    """One planner at a time on this machine, whichever process asks: the planner has a time limit,
    so another planner beside it could decide a result. The wait is outside the planner's limit."""
    def __enter__(self):
        t = time.monotonic()
        self.file = open(PLANNER_LOCK, "w")
        fcntl.flock(self.file, fcntl.LOCK_EX)
        self.waited = time.monotonic() - t
        return self

    def __exit__(self, *_):
        self.file.close()


class Toolbox:
    """The tools of the two plugins, over MCP, as an LLM is offered them.

    As in the earlier runs, the `verbose` switch of the validator's tools is not offered and
    is sent as False, so that a tool's answer stays short.
    """
    PINNED_VERBOSE_FALSE = {"validate_domain", "validate_problem", "validate_plan",
                            "get_state_transition"}

    def __init__(self):
        self.stack = AsyncExitStack()
        self.tools: list[dict] = []
        self._session = {}
        self.planner_wait_s = 0.0

    async def connect(self, plugins: Path, env: dict):
        from mcp import ClientSession, StdioServerParameters
        from mcp.client.stdio import stdio_client
        for p in PLUGINS:
            params = StdioServerParameters(
                command="bash", args=[str(plugins / p / "scripts" / "launch-server.sh")],
                env={**os.environ, **env})
            read, write = await self.stack.enter_async_context(stdio_client(params))
            session = await self.stack.enter_async_context(ClientSession(read, write))
            await session.initialize()
            for t in (await session.list_tools()).tools:
                schema = dict(t.inputSchema)
                if t.name in self.PINNED_VERBOSE_FALSE and "verbose" in schema.get("properties", {}):
                    schema["properties"] = {k: v for k, v in schema["properties"].items()
                                            if k != "verbose"}
                    schema["required"] = [r for r in schema.get("required", []) if r != "verbose"]
                self.tools.append({"type": "function", "function": {
                    "name": t.name, "description": t.description or "", "parameters": schema}})
                self._session[t.name] = session
        return self

    async def call(self, name: str, arguments: dict) -> str:
        try:
            return await self._call(name, arguments)
        except Exception as e:  # noqa: BLE001
            if _lost(e):
                raise ToolsGone(f"{name}: {type(e).__name__}") from e
            raise

    async def _call(self, name: str, arguments: dict) -> str:
        session = self._session.get(name)
        if session is None:
            raise ValueError(f"no tool named {name}")
        if name in self.PINNED_VERBOSE_FALSE:
            arguments = {**(arguments or {}), "verbose": False}
        if name in PLANNERS:
            lock = PlannerLock()
            await asyncio.to_thread(lock.__enter__)
            self.planner_wait_s += lock.waited
            try:
                result = await session.call_tool(name, arguments=arguments)
            finally:
                lock.__exit__()
        else:
            result = await session.call_tool(name, arguments=arguments)
        return result.content[0].text if result.content else ""

    async def close(self):
        await self.stack.aclose()
