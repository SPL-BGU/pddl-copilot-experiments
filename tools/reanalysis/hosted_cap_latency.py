#!/usr/bin/env python3
"""Post hoc: the output cap and the response time of the four frontier gateway runs.

    python -m tools.reanalysis.hosted_cap_latency [--results DIR] [--out FILE]

Descriptive and post hoc. Nothing here is a registered figure, and no answer is graded
again. It reads the stored records of the four frontier models' runs (single-task:
`results/hosted-*/<tag>_<arm>/trial_meta.jsonl`; PlanBench: `results/planbench-hub/<tag>/`
with its graded files) and prints four tables:

  A. PlanBench: the instances that are right AND whose every response would have fitted
     under an output cap (thinking and answer together), for caps of 2,048, 4,096 and
     8,192 tokens, beside the count as run. A recount of the same answers: a model given
     a smaller budget might have answered differently.
  B. PlanBench: thinking tokens per trial (median, 90th percentile).
  C. Single-task: the trials in which some response is over 4,096 or 8,192 output tokens
     (thinking and answer together), whatever the answer's grade.
  D. Model time per trial in seconds (median, 90th percentile): the gateway's own count
     of the time the provider took, summed over the trial's requests. Waiting for the
     gateway's rate limit and the time of the tools on the client are not in it.

Each model is its own corpus: nothing is pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MODELS = (("hosted-gpt62sol", "gpt-6.2-sol", "GPT 6.2 Sol"),
          ("hosted-gemini31pro", "gemini-3.1-pro-preview", "Gemini 3.1 Pro"),
          ("hosted-haiku55", "claude-haiku-5-5-hosted", "Claude Haiku 5.5"),
          ("hosted-sonnet55", "claude-sonnet-5-5-hosted", "Claude Sonnet 5.5"))
ARMS = (("no-tools", "hub-scaffold", "no tools"), ("tools", "hub-tools", "tools"))
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
DOMAINS = (("blocksworld", "Blocksworld"), ("mystery_blocksworld", "Mystery"))
CAPS = (2048, 4096, 8192)
TIMING = "x-litellm-timing-llm-api-ms"


def q(values, p: float):
    v = sorted(values)
    return v[min(len(v) - 1, int(p * len(v)))]


def out_tokens(turn: dict) -> int:
    u = turn.get("usage") or {}
    return int(u.get("output_tokens") or u.get("completion_tokens") or 0)


def model_seconds(turns: list) -> float:
    total = 0.0
    for turn in turns:
        ms = ((turn.get("gateway") or {}).get("litellm_headers") or {}).get(TIMING)
        if ms is None:
            raise SystemExit("a request has no timing figure; table D cannot be built")
        total += float(ms) / 1000
    return total


def planbench(results: Path) -> tuple[list, list, list]:
    cap_rows, think_rows, time_rows = [], [], []
    for _, tag, name in MODELS:
        root = results / "planbench-hub" / tag
        for arm, engine, arm_name in ARMS:
            grade = {}
            for dom, _ in DOMAINS:
                for cfg in (dom, dom + "_3"):
                    f = root / "graded" / cfg / f"pddl_copilot__{engine}__{tag}" / "task_1_plan_generation.json"
                    for inst in json.loads(f.read_text())["instances"]:
                        grade[(cfg, inst["instance_id"])] = inst.get("llm_correct") is True
            last = {}
            for line in (root / f"{tag}_{arm}" / "sidelog.jsonl").open():
                r = json.loads(line)
                last[(r["config"], r["instance_id"])] = r
            for dom, dom_name in DOMAINS:
                recs = [(k, r) for k, r in last.items() if k[0] in (dom, dom + "_3")]
                if len(recs) != 600:
                    raise SystemExit(f"{tag} {arm} {dom}: {len(recs)} trials, not 600")
                right = [(k, r) for k, r in recs if grade[k]]
                biggest = {k: max(out_tokens(t) for t in r["turns"]) for k, r in recs}
                cap_rows.append([name, dom_name, arm_name, len(right)]
                                + [sum(1 for k, _ in right if biggest[k] <= c) for c in reversed(CAPS)])
                think = [int(r.get("reasoning_tokens") or 0) for _, r in recs]
                think_rows.append([name, dom_name, arm_name, q(think, .5), q(think, .9), max(think)])
                secs = [model_seconds(r["turns"]) for _, r in recs]
                time_rows.append([name, "PlanBench " + dom_name, arm_name, f"{q(secs, .5):.1f}", f"{q(secs, .9):.1f}"])
    return cap_rows, think_rows, time_rows


def single_task(results: Path) -> tuple[list, list]:
    over_rows, time_rows = [], []
    for root, tag, name in MODELS:
        for arm, _, arm_name in ARMS:
            biggest, secs = defaultdict(list), defaultdict(list)
            with (results / root / f"{tag}_{arm}" / "trial_meta.jsonl").open() as fh:
                for line in fh:
                    t = json.loads(line)
                    task = t["key"][1]
                    biggest[task].append(max(out_tokens(x) for x in t["turns"]))
                    secs[task].append(model_seconds(t["turns"]))
            for task in TASKS:
                b, s = biggest[task], secs[task]
                over_rows.append([name, task, arm_name, len(b), q(b, .5), q(b, .9),
                                  sum(x > 4096 for x in b), sum(x > 8192 for x in b)])
                time_rows.append([name, task, arm_name, f"{q(s, .5):.1f}", f"{q(s, .9):.1f}"])
    return over_rows, time_rows


def table(head: list, rows: list) -> str:
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--results", type=Path, default=REPO / "results")
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent / "out" / "hosted_cap_latency.md")
    args = ap.parse_args(argv)
    cap_rows, think_rows, pb_time = planbench(args.results)
    over_rows, st_time = single_task(args.results)
    md = "\n".join([
        "*Generated by `tools/reanalysis/hosted_cap_latency.py`. Post hoc and descriptive: a "
        "recount of stored answers and stored token and timing figures of the four frontier "
        "gateway runs. Not registered. Each model is its own corpus.*\n",
        "#### A. PlanBench: right, and every response within an output cap (of 600)\n",
        "The cap counts thinking and answer together, per response. A recount of the same "
        "answers; a model given a smaller budget might have answered differently.\n",
        table(["model", "domain", "arm", "right as run", "within 8,192", "within 4,096", "within 2,048"], cap_rows),
        "#### B. PlanBench: thinking tokens per trial\n",
        table(["model", "domain", "arm", "median", "90th percentile", "largest"], think_rows),
        "#### C. Single-task: trials with a response over an output cap\n",
        "Largest response of a trial, thinking and answer together, in output tokens; "
        "whatever the answer's grade.\n",
        table(["model", "task", "arm", "trials", "median", "90th percentile", "over 4,096", "over 8,192"], over_rows),
        "#### D. Model time per trial, seconds\n",
        "The gateway's count of the provider's time, summed over the trial's requests. "
        "Rate-limit waits and the tools' own time are not in it.\n",
        table(["model", "task", "arm", "median", "90th percentile"], st_time + pb_time)])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(md)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
