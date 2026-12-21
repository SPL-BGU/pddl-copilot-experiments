"""The private details of the gateway, and one trial's conversation with an LLM.

Nothing about the gateway is in this repository. Its address, the name of the environment
variable that holds the key, and its name for each LLM are read from a file on the machine
that runs: `~/.config/pddl-copilot/gateway.json`, or the path in PDDL_GATEWAY_CONFIG. The
shape is in `gateway.example.json`. The key itself is read from the environment and is never
written anywhere.
"""
from __future__ import annotations

import json
import os
import time
from pathlib import Path

DEFAULT_CONFIG = "~/.config/pddl-copilot/gateway.json"
MAX_TURNS = 12                    # requests in one trial; the trial ends unanswered after them
KEPT_TOOL_RESULT_CHARS = 200_000  # in the stored row; the LLM always gets the whole result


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
    return AsyncOpenAI(base_url=cfg["base_url"], api_key=key, timeout=1800.0, max_retries=2)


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
    result, the tokens, and how the trial ended: "answer", "cut" (the output cap) or "turns".
    """
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    kwargs = {"model": llm["route"], "max_tokens": llm["max_tokens"]}
    if llm.get("extra_body"):
        kwargs["extra_body"] = llm["extra_body"]
    if toolbox is not None:
        kwargs["tools"] = toolbox.tools
    calls, turns, tokens = [], [], {"input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0}
    t0, answer, ending, served = time.monotonic(), "", "turns", set()
    for _ in range(MAX_TURNS):
        t = time.monotonic()
        resp = await client.chat.completions.create(messages=msgs, **kwargs)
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
            except Exception as e:  # noqa: BLE001  a bad call is an answer to the LLM, and data
                args = {"_unparsed": c.function.arguments}
                result = json.dumps({"error": True, "message": f"{type(e).__name__}: {e}"[:500]})
            msgs.append({"role": "tool", "tool_call_id": c.id, "content": result})
            calls.append({"turn": len(turns), "name": c.function.name, "arguments": args,
                          "result": result[:KEPT_TOOL_RESULT_CHARS],
                          "result_chars": len(result)})
    return {"answer": answer, "ending": ending, "tool_calls": calls, "turns": turns,
            "n_requests": len(turns), "seconds": round(time.monotonic() - t0, 1),
            "served_as": sorted(str(s) for s in served if s), **tokens}
