#!/usr/bin/env python3
"""Post hoc: token consumption with and without the tools, the hosted runs.

    python -m tools.reanalysis.hosted_token_consumption \
        --frozen-json FILE [--frozen-json FILE ...] --grades FILE [--grades FILE ...] \
        --root A=DIR [--root C=DIR ...] --out-dir DIR

Descriptive and post hoc. Nothing here is a registered figure and no answer is graded
again. "Right" is the registered grade of the frozen analyses, per trial, as exported
from the frozen code (`--grades`; the row's stored `success` field is not that grade). A
run is read only if a frozen analysis output (`--frozen-json`) holds its rates: the
script reproduces the trial count and the right count of every cell and halts on any
difference, so a run that was not analysed cannot be read.

What is counted, per trial, from the per-request records (`trial_meta.jsonl`):

  input     the provider's input (prompt) tokens, summed over the trial's requests. Every
            request sends the whole conversation again, so the system text, the tool list
            and every earlier call and result are counted once per later request.
  cached    the part of that input the provider reported as read from its cache.
  thinking  the reasoning tokens the provider reported (zero where thinking is off).
  answer    the output tokens that are not thinking: the visible text and the tool calls
            the model wrote.
  A request that the client did not send because no room was left in the window has no
  usage record and counts as zero tokens.

Tables:
  1. Mean tokens per trial, per model, task and arm.
  2. Tools over no tools, per trial: input, thinking, generated (thinking + answer), all
     tokens, and the cost with output priced at five times input.
  3. The same per right answer, and the break-even output price: how many times the price
     of an input token an output token must cost for the two arms to cost the same.
     "none" = the tools arm also generates more, so no output price makes it cheaper.

  4. Right, and every response of the trial within an output cap (thinking and answer
     together), for caps of 8,192, 4,096 and 2,048 tokens. A recount of the same answers:
     a model given a smaller budget might have answered differently, so this is not the
     result of a capped run. Say "recounted under a cap of", never "at a cap of".

Intervals: 95% percentile bootstrap over the 20 domains (10,000 draws, seed 20261002),
the same domain draw for both arms. Each model is its own corpus: nothing is pooled,
ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

SEED = 20261002
DRAWS = 10_000
PRICE = 5.0
CAPS = (8192, 4096, 2048)
TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
ARMS = ("no-tools", "tools")
ARM_WORDS = {"no-tools": "no tools", "tools": "tools"}
NAMES = {"A": "GPT 6.2 Sol", "C": "Gemini 3.1 Pro", "D": "Claude Haiku 5.5",
         "E": "Claude Sonnet 5.5", "B": "Qwen3.6-35B", "K": "Qwen3.5-397B",
         "H": "Qwen3.6-27B", "I": "Qwen3.5-35B", "J": "Qwen3.5-122B",
         "N": "Nemotron-3-Nano-30B"}
ORDER = ("A", "C", "D", "E", "B", "H", "I", "J", "K", "N")
FIELDS = ("n", "right", "requests", "input", "cached", "thinking", "answer")


def halt(msg: str) -> None:
    raise SystemExit("HALT: " + msg)


def frozen_rates(paths: list[Path]) -> dict:
    """(run letter, task, arm) -> (n, right). Later files win; they must not disagree."""
    out = {}
    for p in paths:
        for r in json.loads(p.read_text())["rates"]:
            k = (r["run"], r["task"], r["arm"])
            v = (int(r["n"]), int(r["right"]))
            if k in out and out[k] != v:
                halt(f"two frozen outputs disagree on {k}: {out[k]} and {v}")
            out[k] = v
    return out


def arm_dir(root: Path, arm: str) -> Path:
    hits = sorted(d for d in root.iterdir() if d.is_dir() and d.name.endswith("_" + arm))
    if len(hits) != 1:
        halt(f"{root.name}: expected one folder ending _{arm}, found {len(hits)}")
    return hits[0]


def load_grades(paths: list[Path]) -> dict:
    """run letter -> arm -> {(task, domain, problem, plan label, variant): right}."""
    out = {}
    for p in paths:
        for letter, arms in json.loads(p.read_text()).items():
            if letter in out:
                halt(f"run {letter} is in two grade files")
            out[letter] = {arm: {(k[0], k[1], k[2], k[3], int(k[4])): bool(v)
                                 for k, v in pairs} for arm, pairs in arms.items()}
    return out


def read_arm(folder: Path, grades: dict) -> list[dict]:
    rows = {}
    for line in (folder / "trials.jsonl").open():
        r = json.loads(line)
        rows[tuple(r["key"])] = r["result"]
    trials = []
    seen = set()
    for line in (folder / "trial_meta.jsonl").open():
        m = json.loads(line)
        key = tuple(m["key"])
        if key in seen:
            halt(f"{folder.name}: a trial appears twice in the per-request records")
        seen.add(key)
        res = rows.get(key)
        if res is None:
            halt(f"{folder.name}: a per-request record has no row")
        inp = out = think = cached = req = biggest = 0
        for t in m["turns"]:
            u = t.get("usage")
            if not u:
                continue                      # not sent: no room left in the window
            req += 1
            inp += int(u.get("input_tokens") or u.get("prompt_tokens") or 0)
            o = int(u.get("output_tokens") or u.get("completion_tokens") or 0)
            out += o
            biggest = max(biggest, o)
            think += int(t.get("reasoning_tokens") or 0)
            cached += int(t.get("cached_input_tokens") or 0)
        if think > out:
            halt(f"{folder.name}: thinking tokens exceed output tokens in a trial")
        gk = (res["task"], res["domain_name"], res["problem_name"],
              res.get("plan_label"), int(res["prompt_variant"]))
        if gk not in grades:
            halt(f"{folder.name}: a trial has no registered grade: {gk}")
        trials.append({"task": res["task"], "domain": res["domain_name"],
                       "right": grades[gk], "requests": req, "input": inp,
                       "cached": cached, "thinking": think, "answer": out - think,
                       "biggest": biggest})
    if len(seen) != len(rows) or len(seen) != len(grades):
        halt(f"{folder.name}: {len(rows)} rows, {len(seen)} per-request records and "
             f"{len(grades)} registered grades")
    return trials


def cell_arrays(trials: list[dict], domains: list[str]) -> dict:
    """task -> field -> per-domain sums, in the given domain order."""
    idx = {d: i for i, d in enumerate(domains)}
    out = {t: {f: np.zeros(len(domains)) for f in FIELDS} for t in TASKS}
    for tr in trials:
        a = out[tr["task"]]
        i = idx[tr["domain"]]
        a["n"][i] += 1
        for f in FIELDS[1:]:
            a[f][i] += tr[f]
    return out


def boot(fn, k: int) -> tuple[float, float, float]:
    """fn(index array or None) -> value (may be inf or nan). Percentile interval."""
    est = fn(None)
    rng = np.random.default_rng(SEED)
    draws = rng.integers(0, k, size=(DRAWS, k))
    vals = np.array([fn(d) for d in draws], float)
    vals = vals[~np.isnan(vals)]
    if not len(vals):
        return est, math.nan, math.nan
    # method="lower" picks observed values, so a draw with no break-even (inf) stays inf
    lo, hi = np.quantile(vals, [0.025, 0.975], method="lower")
    return est, float(lo), float(hi)


def ratio(num_t, den_t, num_n, den_n):
    """(num_t/den_t) / (num_n/den_n) as a function of a domain draw."""
    def fn(d):
        s = (lambda x: x.sum()) if d is None else (lambda x: x[d].sum())
        a, b, c, e = s(num_t), s(den_t), s(num_n), s(den_n)
        if b <= 0 or e <= 0 or c <= 0:
            return math.nan
        return (a / b) / (c / e)
    return fn


def break_even(in_t, out_t, den_t, in_n, out_n, den_n):
    """Output price (in input tokens) at which the arms cost the same per `den`."""
    def fn(d):
        s = (lambda x: x.sum()) if d is None else (lambda x: x[d].sum())
        if s(den_t) <= 0 or s(den_n) <= 0:
            return math.nan
        extra_in = s(in_t) / s(den_t) - s(in_n) / s(den_n)
        saved_out = s(out_n) / s(den_n) - s(out_t) / s(den_t)
        if extra_in <= 0:
            return 0.0
        if saved_out <= 0:
            return math.inf
        return extra_in / saved_out
    return fn


def fmt(x: float, nd: int = 2) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "–"
    if math.isinf(x):
        return "none"
    return f"{x:.{nd}f}"


def ci(t: tuple, nd: int = 2) -> str:
    est, lo, hi = t
    if isinstance(est, float) and math.isnan(est):
        return "–"
    return f"{fmt(est, nd)} [{fmt(lo, nd)}, {fmt(hi, nd)}]"


def analyse(letter: str, root: Path, rates: dict, grades: dict) -> dict:
    if letter not in grades:
        halt(f"run {letter} ({NAMES[letter]}) has no exported registered grades")
    arms = {arm: read_arm(arm_dir(root, arm), grades[letter][arm]) for arm in ARMS}
    domains = sorted({tr["domain"] for a in arms.values() for tr in a})
    cells = {arm: cell_arrays(arms[arm], domains) for arm in ARMS}
    k = len(domains)
    res = {"run": letter, "model": NAMES[letter], "domains": k, "tasks": {}}
    for task in TASKS:
        for arm in ARMS:
            c = cells[arm][task]
            got = (int(c["n"].sum()), int(c["right"].sum()))
            want = rates.get((letter, task, arm))
            if want is None:
                halt(f"run {letter} ({NAMES[letter]}) {task} {arm}: no frozen rate; the "
                     "run was not analysed and is not read")
            if got != want:
                halt(f"run {letter} {task} {arm}: rows give n, right = {got}, the frozen "
                     f"analysis {want}")
        t, n = cells["tools"][task], cells["no-tools"][task]
        gen_t, gen_n = t["thinking"] + t["answer"], n["thinking"] + n["answer"]
        all_t, all_n = t["input"] + gen_t, n["input"] + gen_n
        p_t, p_n = t["input"] + PRICE * gen_t, n["input"] + PRICE * gen_n
        entry = {"arms": {}, "caps": {
            arm: {str(cap): sum(tr["right"] and tr["biggest"] <= cap
                                for tr in arms[arm] if tr["task"] == task) for cap in CAPS}
            for arm in ARMS}}
        for arm, c in (("no-tools", n), ("tools", t)):
            tot = c["n"].sum()
            entry["arms"][arm] = {f: (int(c[f].sum()) if f in ("n", "right")
                                      else c[f].sum() / tot) for f in FIELDS}
        entry["per_trial"] = {
            "input": boot(ratio(t["input"], t["n"], n["input"], n["n"]), k),
            "thinking": boot(ratio(t["thinking"], t["n"], n["thinking"], n["n"]), k),
            "generated": boot(ratio(gen_t, t["n"], gen_n, n["n"]), k),
            "all": boot(ratio(all_t, t["n"], all_n, n["n"]), k),
            "priced": boot(ratio(p_t, t["n"], p_n, n["n"]), k),
            "break_even": boot(break_even(t["input"], gen_t, t["n"],
                                          n["input"], gen_n, n["n"]), k),
        }
        entry["per_right"] = {
            "all": boot(ratio(all_t, t["right"], all_n, n["right"]), k),
            "priced": boot(ratio(p_t, t["right"], p_n, n["right"]), k),
            "break_even": boot(break_even(t["input"], gen_t, t["right"],
                                          n["input"], gen_n, n["right"]), k),
        }
        res["tasks"][task] = entry
    return res


def render(results: list[dict]) -> str:
    L = ["*Generated by `tools/reanalysis/hosted_token_consumption.py`. Post hoc and "
         "descriptive: stored token counts of the hosted runs, joined to the grades of "
         "the frozen analyses (every cell's trial and right counts reproduced). Not "
         "registered. Each model is its own corpus; tokens of different models are "
         "different units.*", "",
         "#### 1. Tokens per trial (means)", "",
         "Input is summed over the trial's requests. Answer = output that is not "
         "thinking (text and tool calls).", "",
         "| model | task | arm | trials | right | requests | input | of it cached | "
         "thinking | answer |", "|---|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        for task in TASKS:
            for arm in ARMS:
                a = r["tasks"][task]["arms"][arm]
                L.append(f"| {r['model']} | {task} | {ARM_WORDS[arm]} | {a['n']} | "
                         f"{a['right']} | {a['requests']:.2f} | {a['input']:,.0f} | "
                         f"{a['cached']:,.0f} | {a['thinking']:,.0f} | {a['answer']:,.0f} |")
    L += ["", "#### 2. Tools over no tools, per trial", "",
          f"Generated = thinking + answer. Priced = input + {PRICE:g} x generated. "
          "95% intervals over domains.", "",
          "| model | task | input | thinking | generated | all tokens | priced "
          f"{PRICE:g}:1 |", "|---|---|---|---|---|---|---|"]
    for r in results:
        for task in TASKS:
            p = r["tasks"][task]["per_trial"]
            L.append(f"| {r['model']} | {task} | {ci(p['input'])} | {ci(p['thinking'])} | "
                     f"{ci(p['generated'])} | {ci(p['all'])} | {ci(p['priced'])} |")
    L += ["", "#### 3. Per right answer, and the break-even output price", "",
          "Break-even = the price of an output token, in input tokens, at which the two "
          "arms cost the same. Above it the tools arm is cheaper. \"none\" = the tools "
          "arm generates at least as much, so no output price makes it cheaper. No "
          "caching discount is applied.", "",
          f"| model | task | all tokens per right | priced {PRICE:g}:1 per right | "
          "break-even per trial | break-even per right |", "|---|---|---|---|---|---|"]
    for r in results:
        for task in TASKS:
            e = r["tasks"][task]
            L.append(f"| {r['model']} | {task} | {ci(e['per_right']['all'])} | "
                     f"{ci(e['per_right']['priced'])} | "
                     f"{ci(e['per_trial']['break_even'], 1)} | "
                     f"{ci(e['per_right']['break_even'], 1)} |")
    L += ["", "#### 4. Right, and every response within an output cap", "",
          "The cap counts thinking and answer together, per response. A recount of the "
          "same answers; a model given a smaller budget might have answered differently.",
          "", "| model | task | arm | trials | right as run | "
          + " | ".join(f"within {c:,}" for c in CAPS) + " |", "|---|---|---|---|---|"
          + "---|" * len(CAPS)]
    for r in results:
        for task in TASKS:
            for arm in ARMS:
                a = r["tasks"][task]["arms"][arm]
                c = r["tasks"][task]["caps"][arm]
                L.append(f"| {r['model']} | {task} | {ARM_WORDS[arm]} | {a['n']} | "
                         f"{a['right']} | " + " | ".join(str(c[str(x)]) for x in CAPS) + " |")
    return "\n".join(L) + "\n"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--frozen-json", action="append", required=True, type=Path)
    ap.add_argument("--grades", action="append", required=True, type=Path,
                    help="registered per-trial grades exported from the frozen code")
    ap.add_argument("--root", action="append", required=True, metavar="LETTER=DIR")
    ap.add_argument("--out-dir", required=True, type=Path)
    args = ap.parse_args(argv)
    rates = frozen_rates(args.frozen_json)
    grades = load_grades(args.grades)
    roots = {}
    for item in args.root:
        letter, _, d = item.partition("=")
        if letter not in NAMES:
            halt(f"unknown run letter {letter!r}")
        roots[letter] = Path(d)
    results = [analyse(l, roots[l], rates, grades) for l in ORDER if l in roots]
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_token_consumption.md").write_text(render(results))

    def clean(o):
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items()}
        if isinstance(o, (tuple, list)):
            return [clean(v) for v in o]
        if isinstance(o, float) and (math.isnan(o) or math.isinf(o)):
            return None if math.isnan(o) else "none"
        return o
    (args.out_dir / "hosted_token_consumption.json").write_text(
        json.dumps(clean(results), indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_token_consumption.md and .json "
          f"({len(results)} runs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
