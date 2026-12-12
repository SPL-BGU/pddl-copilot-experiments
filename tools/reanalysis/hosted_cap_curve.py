#!/usr/bin/env python3
"""Post hoc: right answers of the ten hosted runs, recounted under a ladder of output caps.

    python -m tools.reanalysis.hosted_cap_curve --results DIR [--out-dir DIR] [--figure PNG]

Descriptive and post hoc. Nothing here is a registered figure and no answer is graded
again. The question (Omer, 2026-12-12): how do the right answers of each model, task and
arm change as the cap on output tokens per response gets smaller, and does the comparison
of tools against no tools change with it.

The recount is the one of `hosted_token_consumption.py` (table 4) and of
`hosted_cap_latency.py` (table A), on a longer ladder: an answer counts under a cap when
it is right (the registered grade of the frozen analyses, exported per trial) and every
response of its trial is within the cap, thinking and answer together. The functions that
read a run and join the grades are imported from those scripts; no second definition is
made here. It is a recount of the same answers: a model given a smaller budget might
have answered differently, so this is not the result of a capped run. Say "recounted
under a cap of", never "at a cap of".

What it reads, under `--results`:
  the ten complete hosted runs of the five-task benchmark (`hosted-*/<model>_<arm>/`,
  `trials.jsonl` and `trial_meta.jsonl`), the outputs of the frozen analyses and the
  per-trial registered grades (`hosted-logs/`), and the PlanBench runs through the gateway
  (`planbench-hub/<tag>/`). It also reads `development/NUMBERS.md`, for the checks.

What it checks, and halts on any difference, before anything is written:
  1. the counts as run equal the frozen analyses' trial and right counts in all 100
     cells, and the column "right as run" of NUMBERS.md;
  2. the counts under 8,192, 4,096 and 2,048 equal table 4 of the NUMBERS.md block
     "Token consumption of the hosted runs" in all 100 cells;
  3. the trials with a response over 4,096 and over 8,192 equal table C of the block
     "Output cap and response time" (four frontier models);
  4. the difference tools minus no tools as run equals the frozen analyses' estimate in
     all 50 cells (the interval is compared too and the result printed);
  5. PlanBench: the counts as run and under 8,192, 4,096 and 2,048 equal the two tables
     A of NUMBERS.md (frontier models; hosted open models);
  6. no count rises as the cap shrinks.

Tables:
  1. Right answers recounted under each cap, per model, task and arm.
  2. Tools minus no tools in percentage points under each cap, with a 95% percentile
     bootstrap interval over the 20 domains (10,000 draws, seed 20261002, the same domain
     draw for both arms). Descriptive: no test and no adjustment.
  3. The cells of table 2 whose reading changes along the ladder (the sign of the
     difference, or whether the interval excludes zero).
  4. PlanBench: right answers recounted under each cap (of 600).
  5. The tools arm: in how many trials the largest response is one that calls a tool (a
     response before the trial's last one; the model writes the PDDL text into the call),
     and the size of those responses.

The caps of the runs themselves: the hosted open models ran with thinking off and an
output cap of 8,192 tokens on solve and 6,144 on the other tasks, so their rungs at or
above those values are the run. The frontier models ran with the same caps on the visible
answer and a thinking allowance of 16,384 tokens on top (22,528 or 24,576 per response).
The two groups ran under different settings and are not compared. Each model is its own
corpus: nothing is pooled, ranked or tested.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

from tools.reanalysis import hosted_cap_latency as F
from tools.reanalysis import hosted_token_consumption as T
from tools.reanalysis import planbench_hub_open_cap_tokens as O

REPO = Path(__file__).resolve().parents[2]
LADDER = (1024, 2048, 4096, 6144, 8192, 16384)
RUNG_NAMES = [f"{c:,}" for c in LADDER] + ["as run"]
ROOTS = {"A": "hosted-gpt62sol", "C": "hosted-gemini31pro", "D": "hosted-haiku55",
         "E": "hosted-sonnet55", "B": "hosted-qwen36", "H": "hosted-qwen36-27b",
         "I": "hosted-qwen35-35b", "J": "hosted-qwen35-122b", "K": "hosted-qwen35-397b",
         "N": "hosted-nemotron3-nano"}
FRONTIER = ("A", "C", "D", "E")
FROZEN = ("hosted-logs/analysis_2026-12-04_runB/hosted_runs.json",
          "hosted-logs/analysis_2026-12-05_open_6/hosted_open_runs.json")
GRADES = ("hosted-logs/token_consumption_2026-12-04/frozen_grades_AtoF.json",
          "hosted-logs/token_consumption_2026-12-05/frozen_grades_open.json",
          "hosted-logs/token_consumption_2026-12-05/frozen_grades_open_H.json",
          "hosted-logs/token_consumption_2026-12-05/frozen_grades_open_N.json")
H_TOKENS = "#### 4. Right, and every response within an output cap"
H_OVER = "#### C. Single-task: trials with a response over an output cap"
H_PB_FRONTIER = "#### A. PlanBench: right, and every response within an output cap (of 600)"
H_PB_OPEN = ("#### A. PlanBench, hosted open models: right, and every response within an "
             "output cap (of 600)")
WORD_ARM = {v: k for k, v in T.ARM_WORDS.items()}


def within(biggest: int, cap: int | None) -> bool:
    return cap is None or biggest <= cap


def numbers_table(text: str, heading: str) -> list[list[str]]:
    """The rows of the first table after the first line equal to `heading`."""
    lines = text.splitlines()
    if heading not in lines:
        T.halt(f"NUMBERS.md has no heading {heading!r}")
    rows, started = [], False
    for line in lines[lines.index(heading) + 1:]:
        if line.startswith("|"):
            started = True
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if not set(cells[0]) <= set("-"):
                rows.append(cells)
        elif started:
            break
    return rows[1:]                                   # without the header row


def frozen_contrasts(paths: list[Path]) -> dict:
    out = {}
    for p in paths:
        for c in json.loads(p.read_text())["contrasts"]:
            out[(c["run"], c["task"])] = (c["est"], c["lo"], c["hi"])
    return out


def analyse(letter: str, root: Path, rates: dict, grades: dict) -> dict:
    if letter not in grades:
        T.halt(f"run {letter} ({T.NAMES[letter]}) has no exported registered grades")
    arms = {arm: T.read_arm(T.arm_dir(root, arm), grades[letter][arm]) for arm in T.ARMS}
    domains = sorted({tr["domain"] for a in arms.values() for tr in a})
    idx = {d: i for i, d in enumerate(domains)}
    k = len(domains)
    res = {"run": letter, "model": T.NAMES[letter], "domains": k, "tasks": {}}
    for task in T.TASKS:
        entry = {"n": {}, "right": {}, "over": {}, "diff": {}}
        per_dom = {}
        for arm in T.ARMS:
            trials = [tr for tr in arms[arm] if tr["task"] == task]
            n = np.zeros(k)
            for tr in trials:
                n[idx[tr["domain"]]] += 1
            entry["n"][arm] = len(trials)
            entry["over"][arm] = {str(c): sum(tr["biggest"] > c for tr in trials)
                                  for c in LADDER}
            entry["right"][arm] = {}
            for cap, name in zip(LADDER + (None,), RUNG_NAMES):
                r = np.zeros(k)
                for tr in trials:
                    if tr["right"] and within(tr["biggest"], cap):
                        r[idx[tr["domain"]]] += 1
                per_dom[(arm, name)] = (r, n)
                entry["right"][arm][name] = int(r.sum())
            got = (len(trials), entry["right"][arm]["as run"])
            if got != rates.get((letter, task, arm)):
                T.halt(f"run {letter} {task} {arm}: rows give n, right = {got}, the frozen "
                       f"analysis {rates.get((letter, task, arm))}")
        for name in RUNG_NAMES:
            (rt, nt), (rn, nn) = per_dom[("tools", name)], per_dom[("no-tools", name)]

            def fn(d, rt=rt, nt=nt, rn=rn, nn=nn):
                s = (lambda x: x.sum()) if d is None else (lambda x: x[d].sum())
                return 100.0 * (s(rt) / s(nt) - s(rn) / s(nn))
            entry["diff"][name] = T.boot(fn, k)
        res["tasks"][task] = entry
    for task, (n, early, sizes) in tool_call_sizes(T.arm_dir(root, "tools")).items():
        if n != res["tasks"][task]["n"]["tools"]:
            T.halt(f"run {letter} {task}: the per-request records hold {n} tool-arm trials")
        res["tasks"][task]["tool_call"] = {
            "trials": n, "largest_is_a_call": early,
            "median": F.q(sizes, .5) if sizes else None,
            "p90": F.q(sizes, .9) if sizes else None}
    return res


def tool_call_sizes(folder: Path) -> dict:
    """task -> (trials, trials whose largest response is before the last one, the output
    tokens of those responses). A response before the last one called a tool: the
    conversation went on only because of the call."""
    out = {t: [0, 0, []] for t in T.TASKS}
    for line in (folder / "trial_meta.jsonl").open():
        m = json.loads(line)
        sizes = [F.out_tokens(t) for t in m["turns"] if t.get("usage")]
        cell = out[m["key"][1]]
        cell[0] += 1
        if sizes and sizes.index(max(sizes)) < len(sizes) - 1:
            cell[1] += 1
            cell[2].append(max(sizes))
    return out


def planbench(results: Path) -> list[dict]:
    """The recount of `hosted_cap_latency.planbench` and of
    `planbench_hub_open_cap_tokens.read`, on the ladder."""
    rows = []
    models = [(tag, name, False) for _, tag, name in F.MODELS] + \
             [(tag, name, True) for tag, name in O.MODELS]
    for tag, name, thinking_off in models:
        root = results / "planbench-hub" / tag
        for arm, engine, arm_name in F.ARMS:
            grade = {}
            for dom, _ in F.DOMAINS:
                for cfg in (dom, dom + "_3"):
                    f = (root / "graded" / cfg / f"pddl_copilot__{engine}__{tag}"
                         / "task_1_plan_generation.json")
                    for inst in json.loads(f.read_text())["instances"]:
                        grade[(cfg, inst["instance_id"])] = inst.get("llm_correct") is True
            last = {}
            for line in (root / f"{tag}_{arm}" / "sidelog.jsonl").open():
                r = json.loads(line)
                last[(r["config"], r["instance_id"])] = r
            for dom, dom_name in F.DOMAINS:
                recs = [(key, r) for key, r in last.items() if key[0] in (dom, dom + "_3")]
                if len(recs) != 600:
                    T.halt(f"PlanBench {tag} {arm} {dom}: {len(recs)} trials, not 600")
                if thinking_off and any(int(r.get("reasoning_tokens") or 0) for _, r in recs):
                    T.halt(f"PlanBench {tag} {arm} {dom}: a trial reports thinking tokens")
                big = [max(F.out_tokens(t) for t in r["turns"]) for key, r in recs if grade[key]]
                rows.append({"model": name, "domain": dom_name, "arm": arm_name,
                             "open": thinking_off,
                             "right": {n: sum(within(b, c) for b in big)
                                       for c, n in zip(LADDER + (None,), RUNG_NAMES)}})
    return rows


def check(results: list[dict], pb: list[dict] | None, numbers: str,
          contrasts: dict) -> list[str]:
    notes = []
    by_model = {r["model"]: r for r in results}
    seen = 0
    for model, task, arm_word, n, as_run, c8, c4, c2 in numbers_table(numbers, H_TOKENS):
        if model not in by_model:
            continue
        e, arm = by_model[model]["tasks"][task], WORD_ARM[arm_word]
        got = (e["n"][arm], e["right"][arm]["as run"], e["right"][arm]["8,192"],
               e["right"][arm]["4,096"], e["right"][arm]["2,048"])
        if got != tuple(int(x) for x in (n, as_run, c8, c4, c2)):
            T.halt(f"{model} {task} {arm}: the recount gives {got}, NUMBERS.md table 4 "
                   f"{(n, as_run, c8, c4, c2)}")
        seen += 1
    if seen != len(results) * len(T.TASKS) * len(T.ARMS):
        T.halt(f"NUMBERS.md table 4 covers {seen} of the cells read")
    notes.append(f"counts as run and under 8,192, 4,096 and 2,048 equal NUMBERS.md "
                 f"(Token consumption, table 4) in all {seen} cells")
    seen = 0
    for model, task, arm_word, n, _, _, o4, o8 in numbers_table(numbers, H_OVER):
        if model not in by_model:
            continue
        e, arm = by_model[model]["tasks"][task], WORD_ARM[arm_word]
        got = (e["n"][arm], e["over"][arm]["4096"], e["over"][arm]["8192"])
        if got != (int(n), int(o4), int(o8)):
            T.halt(f"{model} {task} {arm}: trials over 4,096 and 8,192 are {got}, "
                   f"NUMBERS.md table C {(n, o4, o8)}")
        seen += 1
    want = sum(r["run"] in FRONTIER for r in results) * len(T.TASKS) * len(T.ARMS)
    if seen != want:
        T.halt(f"NUMBERS.md table C covers {seen} of the {want} frontier cells read")
    notes.append(f"trials over 4,096 and over 8,192 equal NUMBERS.md (Output cap and "
                 f"response time, table C) in all {seen} frontier cells")
    same = 0
    for r in results:
        for task in T.TASKS:
            est, lo, hi = r["tasks"][task]["diff"]["as run"]
            f = contrasts.get((r["run"], task))
            if f is None or abs(f[0] - est) > 1e-9:
                T.halt(f"{r['model']} {task}: tools minus no tools as run is {est}, the "
                       f"frozen analysis {f}")
            same += abs(f[1] - lo) < 0.005 and abs(f[2] - hi) < 0.005
            for arm in T.ARMS:
                c = [r["tasks"][task]["right"][arm][n] for n in RUNG_NAMES]
                if any(a > b for a, b in zip(c, c[1:])):
                    T.halt(f"{r['model']} {task} {arm}: a count rises as the cap shrinks")
    cells = len(results) * len(T.TASKS)
    notes.append(f"tools minus no tools as run equals the frozen analyses' estimate in "
                 f"all {cells} cells; the interval as run equals the frozen interval to "
                 f"0.01 point in {same} of {cells}")
    if pb is not None:
        want = {}
        for heading in (H_PB_FRONTIER, H_PB_OPEN):
            for model, dom, arm, as_run, c8, c4, c2 in numbers_table(numbers, heading):
                want[(model, dom, arm)] = tuple(int(x) for x in (as_run, c8, c4, c2))
        for row in pb:
            got = tuple(row["right"][n] for n in ("as run", "8,192", "4,096", "2,048"))
            key = (row["model"], row["domain"], row["arm"])
            if got != want.get(key):
                T.halt(f"PlanBench {key}: the recount gives {got}, NUMBERS.md {want.get(key)}")
        if len(want) != len(pb):
            T.halt(f"PlanBench: NUMBERS.md holds {len(want)} cells, {len(pb)} were read")
        notes.append(f"PlanBench counts as run and under 8,192, 4,096 and 2,048 equal the "
                     f"two tables A of NUMBERS.md in all {len(pb)} cells")
    return notes


def reading(t: tuple) -> str:
    est, lo, hi = t
    if lo > 0:
        return "tools ahead"
    if hi < 0:
        return "no tools ahead"
    return "interval includes zero"


def render(results: list[dict], pb: list[dict] | None, notes: list[str]) -> str:
    L = ["*Generated by `tools/reanalysis/hosted_cap_curve.py`. Post hoc and descriptive: "
         "a recount of the stored answers of the ten hosted runs, joined to the grades of "
         "the frozen analyses. Not registered; nothing is graded again. An answer counts "
         "under a cap when it is right and every response of its trial is within the cap, "
         "thinking and answer together. A model given a smaller budget might have answered "
         "differently, so no column is the result of a capped run. Each model is its own "
         "corpus. The frontier models (thinking on) and the hosted open models (thinking "
         "off, own cap 8,192 on solve and 6,144 elsewhere) ran under different settings "
         "and are not compared.*", "", "Checks passed:", ""]
    L += [f"- {n}." for n in notes]
    L += ["", "#### 1. Right answers, recounted under each output cap", "",
          "| model | task | arm | trials | " + " | ".join(RUNG_NAMES) + " |",
          "|---|---|---|---|" + "---|" * len(RUNG_NAMES)]
    for r in results:
        for task in T.TASKS:
            e = r["tasks"][task]
            for arm in T.ARMS:
                L.append(f"| {r['model']} | {task} | {T.ARM_WORDS[arm]} | {e['n'][arm]} | "
                         + " | ".join(str(e["right"][arm][n]) for n in RUNG_NAMES) + " |")
    L += ["", "#### 2. Tools minus no tools, percentage points, recounted under each "
          "output cap", "",
          "Above zero = more right answers with tools. 95% intervals over domains. "
          "Descriptive: no test and no adjustment.", "",
          "| model | task | " + " | ".join(RUNG_NAMES) + " |",
          "|---|---|" + "---|" * len(RUNG_NAMES)]
    for r in results:
        for task in T.TASKS:
            d = r["tasks"][task]["diff"]
            L.append(f"| {r['model']} | {task} | "
                     + " | ".join(T.ci(d[n], 1) for n in RUNG_NAMES) + " |")
    L += ["", "#### 3. Cells whose reading changes along the ladder", "",
          "Reading of the interval of table 2 under each cap. Only the model and task "
          "pairs whose reading is not the same under every cap are listed.", "",
          "| model | task | " + " | ".join(RUNG_NAMES) + " |",
          "|---|---|" + "---|" * len(RUNG_NAMES)]
    stable = 0
    for r in results:
        for task in T.TASKS:
            d = r["tasks"][task]["diff"]
            words = [reading(d[n]) for n in RUNG_NAMES]
            if len(set(words)) == 1:
                stable += 1
                continue
            L.append(f"| {r['model']} | {task} | " + " | ".join(words) + " |")
    pairs = len(results) * len(T.TASKS)
    L += ["", f"The reading is the same under every cap in {stable} of {pairs} model and "
          "task pairs."]
    for first in ("2,048", "4,096"):
        names = RUNG_NAMES[RUNG_NAMES.index(first):]
        words = [{reading(r["tasks"][t]["diff"][n]) for n in names}
                 for r in results for t in T.TASKS]
        L.append(f"From {first} up to the run: the same in {sum(len(w) == 1 for w in words)} "
                 f"of {pairs}; tools ahead under one cap and no tools ahead under another "
                 f"in {sum({'tools ahead', 'no tools ahead'} <= w for w in words)}.")
    if pb is not None:
        L += ["", "#### 4. PlanBench: right answers, recounted under each output cap "
              "(of 600)", "",
              "| model | domain | arm | " + " | ".join(RUNG_NAMES) + " |",
              "|---|---|---|" + "---|" * len(RUNG_NAMES)]
        for row in pb:
            L.append(f"| {row['model']} | {row['domain']} | {row['arm']} | "
                     + " | ".join(str(row["right"][n]) for n in RUNG_NAMES) + " |")
    L += ["", "#### 5. The tools arm: trials whose largest response calls a tool", "",
          "A response before the trial's last one called a tool, and the model writes the "
          "PDDL text into the call. Output tokens of those responses, thinking and answer "
          "together.", "",
          "| model | task | trials | largest response calls a tool | its output tokens, "
          "median | 90th percentile |", "|---|---|---|---|---|---|"]
    for r in results:
        for task in T.TASKS:
            c = r["tasks"][task]["tool_call"]
            L.append(f"| {r['model']} | {task} | {c['trials']} | {c['largest_is_a_call']} | "
                     f"{'–' if c['median'] is None else format(c['median'], ',')} | "
                     f"{'–' if c['p90'] is None else format(c['p90'], ',')} |")
    return "\n".join(L) + "\n"


def figure(results: list[dict], path: Path, task: str = "solve") -> None:
    """Draft for Omer: right answers against the cap, one panel per model."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 5, figsize=(15, 6.2), sharex=True, sharey=True)
    x = list(range(len(RUNG_NAMES)))
    for ax, r in zip(axes.flat, results):
        e = r["tasks"][task]
        for arm, colour, marker in (("no-tools", "#b3541e", "o"), ("tools", "#1f5fa8", "s")):
            y = [e["right"][arm][n] for n in RUNG_NAMES]
            ax.plot(x, y, color=colour, marker=marker, linewidth=1.8, markersize=5,
                    label=T.ARM_WORDS[arm])
        own = 8192 if r["run"] not in FRONTIER else None
        if own:                                # the run's own cap: thinking is off
            ax.axvline(LADDER.index(own), color="0.6", linestyle=":", linewidth=1)
        ax.set_title(r["model"], fontsize=11)
        ax.set_ylim(0, e["n"]["tools"] * 1.03)
        ax.set_xticks(x)
        ax.set_xticklabels(RUNG_NAMES, rotation=45, ha="right", fontsize=8)
        ax.grid(axis="y", color="0.9")
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    for ax in axes[:, 0]:
        ax.set_ylabel(f"right answers, of {results[0]['tasks'][task]['n']['tools']}\n"
                      "(higher is better)")
    axes[0, 0].legend(frameon=False, fontsize=9, loc="lower right")
    fig.supxlabel("cap on output tokens per response, thinking and answer together "
                  "(smaller cap to the left)", fontsize=10)
    fig.suptitle("Plan generation: right answers recounted under an output cap "
                 "(post hoc recount of the stored answers, not capped runs; dotted line = "
                 "the run's own cap, open models)", fontsize=10.5)
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--results", type=Path, default=REPO / "results")
    ap.add_argument("--numbers", type=Path, default=REPO / "development" / "NUMBERS.md")
    ap.add_argument("--out-dir", type=Path,
                    default=Path(__file__).resolve().parent / "out")
    ap.add_argument("--figure", type=Path, help="write the draft figure (plan generation)")
    ap.add_argument("--no-planbench", action="store_true")
    args = ap.parse_args(argv)
    frozen = [args.results / f for f in FROZEN]
    rates = T.frozen_rates(frozen)
    grades = T.load_grades([args.results / g for g in GRADES])
    results = [analyse(l, args.results / ROOTS[l], rates, grades) for l in T.ORDER]
    pb = None if args.no_planbench else planbench(args.results)
    notes = check(results, pb, args.numbers.read_text(), frozen_contrasts(frozen))
    for n in notes:
        print("check passed: " + n)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    (args.out_dir / "hosted_cap_curve.md").write_text(render(results, pb, notes))
    (args.out_dir / "hosted_cap_curve.json").write_text(
        json.dumps({"runs": results, "planbench": pb}, indent=1, sort_keys=True) + "\n")
    print(f"wrote {args.out_dir}/hosted_cap_curve.md and .json ({len(results)} runs)")
    if args.figure:
        figure(results, args.figure)
        print(f"wrote {args.figure}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
