#!/usr/bin/env python3
"""Post hoc: the output cap and the tokens of the six hosted open models' PlanBench runs.

    python -m tools.reanalysis.planbench_hub_open_cap_tokens --results DIR [--out FILE]

Descriptive and post hoc. Nothing here is a registered figure, and no answer is graded
again. It reads the stored records of the six hosted open-weight models' PlanBench runs
(`<results>/planbench-hub/<tag>/`: the graded files and each arm's `sidelog.jsonl`) and
prints two tables, the open models' counterpart of tables A and B of
`hosted_cap_latency.py` (which covers the four frontier models):

  A. The instances that are right AND whose every response would have fitted under an
     output cap, for caps of 2,048, 4,096 and 8,192 tokens, beside the count as run. A
     recount of the same answers: a model given a smaller budget might have answered
     differently. These models run with thinking off, so a response is its answer.
  B. Tokens per trial: output tokens (median, 90th percentile), requests, and input and
     output tokens together, with the ratio of the tools arm to the no-tools arm. The
     token sums are the rows' own `in_tok` and `out_tok`, the figures the frozen analysis
     of PlanBench through the gateway totals.

Each model is its own corpus: nothing is pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MODELS = (("qwen3.6-35b-a3b-hosted", "Qwen3.6-35B"),
          ("qwen3.5-35b-a3b-hosted", "Qwen3.5-35B"),
          ("qwen3.5-122b-a10b-hosted", "Qwen3.5-122B"),
          ("qwen3-5-397b-a17b-hosted", "Qwen3.5-397B"),
          ("qwen3.6-27b-hosted", "Qwen3.6-27B"),
          ("nemotron-3-nano-30b-a3b-hosted", "Nemotron-3-Nano-30B"))
ARMS = (("no-tools", "hub-scaffold", "no tools"), ("tools", "hub-tools", "tools"))
DOMAINS = (("blocksworld", "Blocksworld"), ("mystery_blocksworld", "Mystery"))
CAPS = (2048, 4096, 8192)


def q(values, p: float):
    v = sorted(values)
    return v[min(len(v) - 1, int(p * len(v)))]


def out_tokens(turn: dict) -> int:
    u = turn.get("usage") or {}
    return int(u.get("output_tokens") or u.get("completion_tokens") or 0)


def read(results: Path) -> tuple[list, list]:
    cap_rows, tok_rows = [], []
    for tag, name in MODELS:
        root = results / "planbench-hub" / tag
        mean_all = {}
        per_arm = {}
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
                if any(int(r.get("reasoning_tokens") or 0) for _, r in recs):
                    raise SystemExit(f"{tag} {arm} {dom}: a trial reports thinking tokens")
                right = [k for k, _ in recs if grade[k]]
                biggest = {k: max(out_tokens(t) for t in r["turns"]) for k, r in recs}
                cap_rows.append([name, dom_name, arm_name, len(right)]
                                + [sum(1 for k in right if biggest[k] <= c) for c in reversed(CAPS)])
                outs = [int(r["out_tok"]) for _, r in recs]
                alls = [int(r["in_tok"]) + int(r["out_tok"]) for _, r in recs]
                reqs = [len(r["turns"]) for _, r in recs]
                mean_all[(dom, arm)] = sum(alls) / 600
                per_arm[(dom, arm)] = [name, dom_name, arm_name, q(outs, .5), q(outs, .9),
                                       f"{sum(reqs) / 600:.2f}", f"{sum(alls) / 600:,.0f}"]
        for dom, _ in DOMAINS:
            ratio = mean_all[(dom, "tools")] / mean_all[(dom, "no-tools")]
            tok_rows.append(per_arm[(dom, "no-tools")] + [""])
            tok_rows.append(per_arm[(dom, "tools")] + [f"{ratio:.2f}"])
    return cap_rows, tok_rows


def table(head: list, rows: list) -> str:
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    lines += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--results", type=Path, default=REPO / "results")
    ap.add_argument("--out", type=Path,
                    default=Path(__file__).resolve().parent / "out" / "planbench_hub_open_cap_tokens.md")
    args = ap.parse_args(argv)
    cap_rows, tok_rows = read(args.results)
    md = "\n".join([
        "*Generated by `tools/reanalysis/planbench_hub_open_cap_tokens.py`. Post hoc and "
        "descriptive: a recount of stored answers and stored token figures of the six hosted "
        "open-weight models' PlanBench runs. Not registered. Each model is its own corpus.*\n",
        "#### A. PlanBench, hosted open models: right, and every response within an output cap (of 600)\n",
        "Thinking is off, so a response is its answer. A recount of the same answers; a model "
        "given a smaller budget might have answered differently.\n",
        table(["model", "domain", "arm", "right as run", "within 8,192", "within 4,096", "within 2,048"], cap_rows),
        "#### B. PlanBench, hosted open models: tokens per trial\n",
        "Output tokens of a trial summed over its requests; all tokens are input and output "
        "together, the input summed over the trial's requests. The ratio is the tools arm's "
        "mean over the no-tools arm's mean.\n",
        table(["model", "domain", "arm", "output tokens, median", "output tokens, 90th percentile",
               "requests per trial (mean)", "all tokens per trial (mean)", "tools over no tools"], tok_rows)])
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(md)
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
