"""The private details of the gateway, and one trial's conversation with an LLM.

Nothing about the gateway is in this repository. Its address, the name of the environment
variable that holds the key, and its name for each LLM are read from a file on the machine
that runs: `~/.config/pddl-copilot/gateway.json`, or the path in PDDL_GATEWAY_CONFIG. The
shape is in `gateway.example.json`. The key itself is read from the environment and is never
written anywhere.
"""
from __future__ import annotations

import asyncio
import json
import os
import re
import time
from pathlib import Path

from tools.trials.toolbox import ToolsGone

DEFAULT_CONFIG = "~/.config/pddl-copilot/gateway.json"
MAX_TURNS = 12                    # requests in one trial; the trial ends unanswered after them
KEPT_TOOL_RESULT_CHARS = 200_000  # in the stored row; the LLM always gets the whole result
WAITS = (5, 20, 60, 120)           # seconds before a request is sent again after an outside fault
GATEWAY_CUT_S = 60                 # a 408 or 504 after this long: the LLM was cut while it worked
TOO_LONG = re.compile(r"context|too long|too many tokens|maximum .{0,40}tokens|token limit", re.I)


def refusal(e: Exception) -> str | None:
    """How a trial ends when the gateway refuses a request as it stands: "too_long" when the
    conversation no longer fits the LLM's window, else "refused". None for any other failure
    (a network fault, a rate limit, a server error): those are not the trial's doing.

    A refused request is refused again when it is sent again, so the trial is over and gets a
    row. It is an outcome of the setting, as an answer cut at the output cap is.
    """
    if getattr(e, "status_code", None) not in (400, 413, 422):
        return None
    return "too_long" if TOO_LONG.search(str(e)) else "refused"


def fault(e: Exception, seconds: float = 0.0) -> str:
    """"timeout" when the LLM did not finish within the client's limit, "outside" for a fault that
    is not the trial's doing (the network, a rate limit, a server error), else "error".

    A time-out is an outcome of the trial. To ask again until an answer happens to be short enough
    would choose among the LLM's answers. The same holds when the gateway gives up on a request that
    ran for `seconds`. An outside fault is sent again, WAITS apart.
    """
    if type(e).__name__ in ("APITimeoutError", "TimeoutError"):
        return "timeout"
    status = getattr(e, "status_code", None)
    if status in (408, 504) and seconds >= GATEWAY_CUT_S:
        return "timeout"
    if type(e).__name__ == "APIConnectionError" or status in (408, 409, 429) or (status or 0) >= 500:
        return "outside"
    return "error"


async def send(client, retries: list, turn: int, **kw):
    """One request, sent again after an outside fault; every fault is kept in `retries`."""
    for wait in (*WAITS, None):
        t = time.monotonic()
        try:
            return await client.chat.completions.create(**kw)
        except Exception as e:  # noqa: BLE001
            took = time.monotonic() - t
            e.fault = fault(e, took)
            retries.append({"turn": turn, "error": type(e).__name__, "fault": e.fault,
                            "status": getattr(e, "status_code", None), "seconds": round(took, 1)})
            if e.fault != "outside" or wait is None:
                raise
        await asyncio.sleep(wait)


async def works(client, llm: dict) -> bool:
    """Whether the gateway answers a short request to this LLM now. No part of any trial."""
    try:
        await client.chat.completions.create(
            model=llm["route"], max_tokens=llm["max_tokens"], timeout=300.0,
            messages=[{"role": "user", "content": "Reply with the word OK."}],
            **({"extra_body": llm["extra_body"]} if llm.get("extra_body") else {}))
    except Exception:  # noqa: BLE001
        return False
    return True


def load_config(path: str | None = None) -> dict:
    p = Path(os.path.expanduser(path or os.environ.get("PDDL_GATEWAY_CONFIG") or DEFAULT_CONFIG))
    if not p.is_file():
        raise SystemExit(f"HALT: no gateway file at {p}; its shape is in "
                         "tools/trials/gateway.example.json")
    cfg = json.loads(p.read_text())
    for k in ("base_url", "key_env", "llms"):
        if k not in cfg:
            raise SystemExit(f"HALT: {p} has no `{k}`")
    return cfg


def client_of(cfg: dict):
    from openai import AsyncOpenAI
    key = (os.environ.get(cfg["key_env"]) or "").strip()
    if not key:
        raise SystemExit("HALT: the key's environment variable, named in the gateway file, is not set")
    return AsyncOpenAI(base_url=cfg["base_url"], api_key=key, timeout=1800.0, max_retries=0)


def _usage(resp) -> dict:
    u = getattr(resp, "usage", None)
    if u is None:
        return {}
    d = u.model_dump() if hasattr(u, "model_dump") else dict(u)
    det = d.get("completion_tokens_details") or {}
    return {"input_tokens": d.get("prompt_tokens") or 0,
            "output_tokens": d.get("completion_tokens") or 0,
            "reasoning_tokens": det.get("reasoning_tokens") or 0}


async def converse(client, llm: dict, system: str, user: str, toolbox=None) -> dict:
    """One trial: requests until the LLM answers without a tool call.

    `toolbox` has `.tools` (the functions offered) and `async .call(name, arguments) -> str`;
    None offers no tools. Returns the final answer, every tool call with its arguments and
    result, the tokens, and how the trial ended: "answer", "cut" (the output cap), "turns"
    (no answer within MAX_TURNS requests), "timeout" (see `fault`), or "too_long" / "refused" (see
    `refusal`). An outside fault that does not pass is raised, with its record in `.retries`.
    """
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    kwargs = {"model": llm["route"], "max_tokens": llm["max_tokens"]}
    if llm.get("extra_body"):
        kwargs["extra_body"] = llm["extra_body"]
    if toolbox is not None:
        kwargs["tools"] = toolbox.tools
    calls, turns, retries, tokens = [], [], [], {"input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0}
    t0, answer, ending, served = time.monotonic(), "", "turns", set()
    for _ in range(MAX_TURNS):
        t = time.monotonic()
        try:
            resp = await send(client, retries, len(turns) + 1, messages=msgs, **kwargs)
        except Exception as e:  # noqa: BLE001
            ending = refusal(e) or ("timeout" if e.fault == "timeout" else None)
            if ending is None:
                e.retries = retries
                raise
            turns.append({"finish_reason": ending, "seconds": round(time.monotonic() - t, 1),
                          "request_id": None, "refusal": str(e)[:400],
                          "chars_sent": sum(len(str(m.get("content") or "")) for m in msgs)})
            break
        choice = resp.choices[0]
        msg, use = choice.message, _usage(resp)
        for k in tokens:
            tokens[k] += use.get(k, 0)
        served.add(getattr(resp, "model", None))
        turns.append({"finish_reason": choice.finish_reason, "seconds": round(time.monotonic() - t, 1),
                      "request_id": getattr(resp, "id", None), **use})
        tool_calls = list(msg.tool_calls or []) if toolbox is not None else []
        if not tool_calls:
            answer = msg.content or ""
            ending = "cut" if choice.finish_reason == "length" else "answer"
            break
        msgs.append({"role": "assistant", "content": msg.content or "",
                     "tool_calls": [{"id": c.id, "type": "function",
                                     "function": {"name": c.function.name,
                                                  "arguments": c.function.arguments}}
                                    for c in tool_calls]})
        for c in tool_calls:
            try:
                args = json.loads(c.function.arguments or "{}")
                result = await toolbox.call(c.function.name, args)
            except ToolsGone as e:
                e.retries = retries
                raise
            except Exception as e:  # noqa: BLE001  a bad call is an answer to the LLM, and data
                args = {"_unparsed": c.function.arguments}
                result = json.dumps({"error": True, "message": f"{type(e).__name__}: {e}"[:500]})
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": result})
            calls.append({"turn": len(turns), "name": c.function.name, "arguments": args,
                          "result": result,
                          "result_chars": len(result)})
    return {"answer": answer, "ending": ending, "tool_calls": calls, "turns": turns,
            "retries": retries, "n_requests": len(turns), "seconds": round(time.monotonic() - t0, 1),
            "served_as": sorted(str(s) for s in served if s), **tokens}
