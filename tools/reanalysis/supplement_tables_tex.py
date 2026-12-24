#!/usr/bin/env python3
"""LaTeX rows of the tables of `paper/supplement.tex` that no other generator writes.

    python -m tools.reanalysis.supplement_tables_tex \
        --hosted-logs  <main checkout>/results/hosted-logs \
        --ipc-readout  <main checkout>/results/ipc26-numeric-readout/final-six-models-20261212/readout.json \
        [--results <main checkout>/results]   # optional: check the run dates on the stored rows
        [--splice paper/supplement.tex]       # write the rows between the markers of the tex
        [--only NAME[,NAME...]] [--list]

Nothing is graded and no trial is analysed again. Every cell is copied from one of:

  * a markdown table of `development/NUMBERS.md`, found by its heading (the tables there
    are copies of the frozen analyses' outputs or the output of a post hoc script, each
    named in its block);
  * the frozen outputs of the two analyses of the hosted runs (`hosted_runs.json` of
    package 8353f75e..., `hosted_open_runs.json` of package 729e7e61...) and of the IPC
    2026 analysis (`readout.json`, package 64e3cb13...). They are local and git-ignored,
    so they are named on the command line. They are read for what NUMBERS.md does not
    hold: the right answers per version of the prompt of the open-weight models, the
    discordant pairs of the open-weight models, the dates of the runs, and the IPC 2026
    counts per set. Every figure that both sources hold is compared, and the script
    halts on a difference;
  * the benchmark files under `domains/` (the changes that make an item invalid) and
    `pddl_eval/prompts.py` (the three versions of the user message).

A block is the rows of one table, between \\midrule and \\bottomrule. With --splice the
rows replace what stands between

    %% BEGIN GENERATED: <name> ...
    %% END GENERATED: <name>

in the tex file. Without it they are written to tools/reanalysis/out/tex/supplement/.
Never edit a number in the tex by hand: change the source and run this again.

Each model is its own corpus. No row is pooled, ranked or tested against another model.
"""
from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from tools.reanalysis.paper_terms import agreed_terms  # noqa: E402
NUMBERS = REPO / "development" / "NUMBERS.md"
OUT_DIR = REPO / "tools" / "reanalysis" / "out" / "tex" / "supplement"

# key, name in the tex, name in NUMBERS.md, run letter, model id in the frozen outputs.
MODELS = [
    ("gpt", "GPT~6.2 Sol", "GPT 6.2 Sol", "A", "gpt-6.2-sol"),
    ("gemini", "Gemini~3.1 Pro", "Gemini 3.1 Pro", "C", "gemini-3.1-pro-preview"),
    ("haiku", "Claude Haiku~5.5", "Claude Haiku 5.5", "D", "claude-haiku-5-5"),
    ("sonnet", "Claude Sonnet~5.5", "Claude Sonnet 5.5", "E", "claude-sonnet-5-5"),
    ("q36-35", "Qwen3.6-35B", "Qwen3.6-35B", "B", "qwen/qwen3.6-35b-a3b"),
    ("q35-35", "Qwen3.5-35B", "Qwen3.5-35B", "I", "qwen/qwen3.5-35b-a3b"),
    ("q35-122", "Qwen3.5-122B", "Qwen3.5-122B", "J", "qwen/qwen3.5-122b-a10b"),
    ("q35-397", "Qwen3.5-397B", "Qwen3.5-397B", "K", "qwen/qwen3-5-397b-a17b"),
    ("q36-27", "Qwen3.6-27B", "Qwen3.6-27B", "H", "qwen/qwen3.6-27b"),
    ("nemotron", "Nemotron-3-Nano-30B", "Nemotron-3-Nano-30B", "N",
     "nvidia/nemotron-3-nano-30b-a3b"),
]
KEYS = [m[0] for m in MODELS]
TEX = {m[0]: m[1] for m in MODELS}
BY_NAME = {m[2]: m[0] for m in MODELS}
BY_RUN = {m[3]: m[0] for m in MODELS}
BY_ID = {m[4]: m[0] for m in MODELS}
RUN = {m[0]: m[3] for m in MODELS}
MODEL_ID = {m[0]: m[4] for m in MODELS}
FRONTIER = KEYS[:4]
OPEN = KEYS[4:]
IPC = ["gpt", "sonnet", "haiku", "q35-397", "q35-122", "q35-35"]  # order of the paper's table

TASKS = ["solve", "validate_domain", "validate_problem", "validate_plan", "simulate"]
TRIALS = {"solve": 300, "validate_domain": 360, "validate_problem": 600,
          "validate_plan": 3000, "simulate": 300}
ARMS = ["no tools", "tools"]


class Halt(Exception):
    pass


def need(cond: bool, what: str) -> None:
    if not cond:
        raise Halt(what)


# ----------------------------------------------------------------------------- sources

_NUMBERS_LINES: list[str] | None = None


def numbers_lines() -> list[str]:
    global _NUMBERS_LINES
    if _NUMBERS_LINES is None:
        _NUMBERS_LINES = NUMBERS.read_text(encoding="utf-8").split("\n")
    return _NUMBERS_LINES


def md_table(heading: str) -> tuple[list[str], list[list[str]]]:
    """Header and rows of the first markdown table after the one line `heading`."""
    lines = numbers_lines()
    hits = [i for i, line in enumerate(lines) if line.strip() == heading]
    need(len(hits) == 1, f"{len(hits)} headings {heading!r} in NUMBERS.md, expected 1")
    i = hits[0] + 1
    while i < len(lines) and not lines[i].startswith("|"):
        need(not lines[i].startswith("#"), f"no table under {heading!r}")
        i += 1
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
        i += 1
    need(len(rows) >= 3, f"empty table under {heading!r}")
    return rows[0], rows[2:]


def col(header: list[str], name: str) -> int:
    hits = [i for i, h in enumerate(header) if h == name]
    need(len(hits) == 1, f"column {name!r}: {len(hits)} matches in {header}")
    return hits[0]


class Sources:
    def __init__(self, hosted_logs: Path | None, ipc_readout: Path | None,
                 results: Path | None):
        self.hosted_logs = hosted_logs
        self.ipc_readout = ipc_readout
        self.results = results
        self._frozen: dict | None = None
        self._ipc: dict | None = None

    def frozen(self) -> dict:
        """The two frozen outputs of the hosted runs, as {section: {key: row}}."""
        if self._frozen is None:
            need(self.hosted_logs is not None, "this block needs --hosted-logs")
            a = json.loads((self.hosted_logs / "analysis_2026-12-04_runB"
                            / "hosted_runs.json").read_text())
            b = json.loads((self.hosted_logs / "analysis_2026-12-05_open_6"
                            / "hosted_open_runs.json").read_text())
            need(a["package_sha256"].startswith("8353f75e"), "hosted_runs.json: package hash")
            need(b["package_sha256"].startswith("729e7e61"),
                 "hosted_open_runs.json: package hash")
            out: dict = {"rates": {}, "contrasts": {}, "descriptive": {}, "analysed": {}}
            for d in (a, b):
                for r in d["rates"]:
                    if r["model"] in BY_ID:
                        out["rates"][(BY_ID[r["model"]], r["task"], r["arm"])] = r
                for r in d["contrasts"]:
                    if r["model"] in BY_ID:
                        out["contrasts"][(BY_ID[r["model"]], r["task"])] = r
                for r in d["descriptive"]:
                    if r["model"] in BY_ID:
                        out["descriptive"][(BY_ID[r["model"]], r["task"], r["arm"])] = r
                for r in d["analysed"]:
                    if r["model"] in BY_ID:
                        out["analysed"][BY_ID[r["model"]]] = r
            for k in KEYS:
                need(k in out["analysed"], f"frozen outputs: model {k} was not analysed")
                for t in TASKS:
                    need((k, t) in out["contrasts"], f"frozen outputs: no contrast {k} {t}")
                    for arm in ("no-tools", "tools"):
                        need((k, t, arm) in out["rates"], f"frozen outputs: no rate {k} {t}")
                        need((k, t, arm) in out["descriptive"],
                             f"frozen outputs: no descriptive row {k} {t} {arm}")
            self._frozen = out
        return self._frozen

    def ipc(self) -> dict:
        if self._ipc is None:
            need(self.ipc_readout is not None, "this block needs --ipc-readout")
            d = json.loads(self.ipc_readout.read_text())
            need(d["package_sha256"].startswith("64e3cb13"), "IPC readout: package hash")
            need(d["n_per_arm"] == 260, "IPC readout: 260 instances per arm")
            out = {}
            for m in d["models"]:
                if m["model"] in BY_ID:
                    need(m["status"] == "read", f"IPC readout: {m['model']} not read")
                    out[BY_ID[m["model"]]] = m
            need(sorted(out) == sorted(IPC), f"IPC readout: models {sorted(out)}")
            self._ipc = out
        return self._ipc


# ----------------------------------------------------------------------------- formats

def num(s: str | int | float) -> str:
    """A number in math mode; thousands separators become {,}."""
    s = str(s).strip()
    if s in ("-", "–", ""):
        return "--"
    return "$" + s.replace(",", "{,}") + "$"


def thousands(n: int) -> str:
    return num(f"{n:,}")


_CI = re.compile(r"^(?P<v>[+\-]?[\d.,]+|none)\s*\[(?P<lo>[^,\]]+),\s*(?P<hi>[^\]]+)\]$")


def ci(s: str) -> str:
    """'70.3 [56.0, 83.3]' -> $70.3$ {\\scriptsize$[56.0,\\,83.3]$}."""
    m = _CI.match(s.strip())
    need(m is not None, f"not a value with an interval: {s!r}")
    return (f"${m['v']}$ {{\\scriptsize$[{m['lo'].strip()},\\,{m['hi'].strip()}]$}}")


def pval(s: str | float) -> str:
    if isinstance(s, float):
        s = f"{s:.2g}"
    s = s.strip()
    m = re.match(r"^([\d.]+)e-0*(\d+)$", s)
    if m:
        return f"${m[1]}\\times10^{{-{m[2]}}}$"
    return f"${s}$"


def task_tex(task: str) -> str:
    return "\\emph{" + task.replace("_", "\\_") + "}"


def model_rows(rows_by_model: dict[str, list[str]], order: list[str]) -> str:
    """Rows in the paper's order, a gap before the first open-weight model."""
    out = []
    for k in order:
        if k == "q36-35" and out:
            out.append("\\addlinespace")
        if k == "q35-397" and order is IPC:
            out.append("\\addlinespace")
        out.extend(rows_by_model[k])
    return "\n".join(out) + "\n"


def grouped(rows_by_model: dict[str, list[str]], order: list[str]) -> str:
    """Several rows per model, a gap between models."""
    out = []
    for i, k in enumerate(order):
        if i:
            out.append("\\addlinespace")
        out.extend(rows_by_model[k])
    return "\n".join(out) + "\n"


def name_cell(k: str, first: bool) -> str:
    return TEX[k] if first else ""


# ----------------------------------------------------------------------------- RQ1

def _frontier_rq1() -> dict:
    h, rows = md_table("#### Hosted runs: RQ1, right answers per arm")
    need(h == ["run", "model", "task", "arm", "right / trials, rate [95% interval]"],
         f"RQ1 rates: columns {h}")
    right = {}
    for r in rows:
        m = re.match(r"^(\d+)/(\d+), ", r[4])
        need(m is not None, f"RQ1 rates: cell {r[4]!r}")
        need(int(m[2]) == TRIALS[r[2]], f"RQ1 rates: trials {r}")
        right[(BY_RUN[r[0]], r[2], r[3])] = int(m[1])
    h, rows = md_table("#### Hosted runs: RQ1, tools minus no tools")
    c = {n: col(h, n) for n in ("run", "task", "pairs", "difference [95% interval]",
                                "sign-flip p", "Holm-adjusted p",
                                "no tools wrong, tools right", "no tools right, tools wrong")}
    test = {}
    for r in rows:
        test[(BY_RUN[r[c["run"]]], r[c["task"]])] = {
            "pairs": int(r[c["pairs"]]), "diff": r[c["difference [95% interval]"]],
            "p": r[c["sign-flip p"]], "p_holm": r[c["Holm-adjusted p"]],
            "gained": int(r[c["no tools wrong, tools right"]]),
            "lost": int(r[c["no tools right, tools wrong"]])}
    return {"right": right, "test": test}


def _open_rq1() -> dict:
    h, rows = md_table("#### Right answers per arm and the paired difference (95% intervals "
                       "over 20 domains; exact sign-flip test; Holm over the five tasks of "
                       "a model)")
    need(h == ["model", "task", "trials", "no tools", "tools", "tools minus no tools", "p",
               "p (Holm)", "reading"], f"open RQ1: columns {h}")
    right, test = {}, {}
    for r in rows:
        k = BY_NAME[r[0]]
        need(int(r[2].replace(",", "")) == TRIALS[r[1]], f"open RQ1: trials {r}")
        for arm, cell in (("no tools", r[3]), ("tools", r[4])):
            m = re.search(r"\((\d+)\)$", cell)
            need(m is not None, f"open RQ1: cell {cell!r}")
            right[(k, r[1], arm)] = int(m[1])
        test[(k, r[1])] = {"diff": r[5], "p": r[6], "p_holm": r[7]}
    return {"right": right, "test": test}


def block_rq1_counts(src: Sources, group: list[str]) -> str:
    """Right answers of each arm, the discordant pairs and the two p-values."""
    fr, op, fz = _frontier_rq1(), _open_rq1(), src.frozen()
    out = {}
    for k in group:
        rows = []
        for i, t in enumerate(TASKS):
            con = fz["contrasts"][(k, t)]
            rnt = fz["rates"][(k, t, "no-tools")]["right"]
            rt = fz["rates"][(k, t, "tools")]["right"]
            need(con["n_pairs"] == TRIALS[t], f"{k} {t}: pairs")
            need(rt - rnt == con["gained"] - con["lost"], f"{k} {t}: discordant pairs")
            if k in FRONTIER:
                need(fr["right"][(k, t, "no tools")] == rnt and fr["right"][(k, t, "tools")] == rt,
                     f"{k} {t}: right counts differ between NUMBERS.md and the frozen output")
                tt = fr["test"][(k, t)]
                need((tt["gained"], tt["lost"]) == (con["gained"], con["lost"]),
                     f"{k} {t}: discordant pairs differ between NUMBERS.md and frozen output")
                p, ph = tt["p"], tt["p_holm"]
                need(abs(float(p) - con["p"]) <= 0.006 * max(con["p"], 1e-12) + 1e-12
                     or f"{con['p']:.3g}" == p, f"{k} {t}: p {p} against {con['p']}")
            else:
                need(op["right"][(k, t, "no tools")] == rnt and op["right"][(k, t, "tools")] == rt,
                     f"{k} {t}: right counts differ between NUMBERS.md and the frozen output")
                p, ph = op["test"][(k, t)]["p"], op["test"][(k, t)]["p_holm"]
                need(f"{con['p']:.2g}" == f"{float(p):.2g}", f"{k} {t}: p {p} / {con['p']}")
                need(f"{con['p_holm']:.2g}" == f"{float(ph):.2g}",
                     f"{k} {t}: Holm p {ph} / {con['p_holm']}")
            rows.append(" & ".join([
                name_cell(k, i == 0), task_tex(t), thousands(TRIALS[t]), num(rnt), num(rt),
                num(con["gained"]), num(con["lost"]), pval(p), pval(ph)]) + " \\\\")
        out[k] = rows
    return grouped(out, group)


def block_versions(src: Sources, group: list[str]) -> str:
    """Right answers under each of the three versions of the prompt, both arms."""
    fz = src.frozen()
    # NUMBERS.md holds the same counts for the frontier models; compare all of them.
    h, rows = md_table("#### Hosted runs: how the trials ended (descriptive)")
    c_run, c_arm, c_task, c_w = (col(h, "run"), col(h, "arm"), col(h, "task"),
                                 col(h, "right by wording"))
    numbers = {}
    for r in rows:
        m = re.match(r"^v11 (\d+)/(\d+); v12 (\d+)/(\d+); v13 (\d+)/(\d+)$", r[c_w])
        need(m is not None, f"right by wording: {r[c_w]!r}")
        numbers[(BY_RUN[r[c_run]], r[c_task], r[c_arm])] = (int(m[1]), int(m[3]), int(m[5]))
    out = {}
    for k in group:
        rows_k = []
        for i, t in enumerate(TASKS):
            cells = [name_cell(k, i == 0), task_tex(t)]
            n_version = None
            for arm_json, arm in (("no-tools", "no tools"), ("tools", "tools")):
                d = fz["descriptive"][(k, t, arm_json)]["right_by_wording"]
                need(sorted(d) == ["11", "12", "13"], f"{k} {t}: versions {sorted(d)}")
                right = [d[v]["right"] for v in ("11", "12", "13")]
                ns = {d[v]["n"] for v in ("11", "12", "13")}
                need(ns == {TRIALS[t] // 3}, f"{k} {t}: trials per version {ns}")
                n_version = TRIALS[t] // 3
                need(sum(right) == fz["rates"][(k, t, arm_json)]["right"],
                     f"{k} {t} {arm}: the versions do not sum to the arm's right answers")
                if k in FRONTIER:
                    need(numbers[(k, t, arm)] == tuple(right),
                         f"{k} {t} {arm}: versions differ between NUMBERS.md and frozen output")
                rates = [100.0 * x / n_version for x in right]
                cells += [num(x) for x in right] + [num(f"{max(rates) - min(rates):.1f}")]
            cells.insert(2, thousands(n_version))
            rows_k.append(" & ".join(cells) + " \\\\")
        out[k] = rows_k
    return grouped(out, group)


# ----------------------------------------------------------------------------- total-cost

def block_totalcost_trials() -> str:
    h, rows = md_table("#### Hosted simulate: the trials on those problems (counts)")
    need(h == ["model", "arm", "trials", "right, registered", "answer writes the fluent",
               "right, fluent ignored"], f"total-cost trials: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    out = {}
    for k in KEYS:
        a, b = cells[(k, "no tools")], cells[(k, "tools")]
        need(a[2] == b[2] == "15", f"total-cost trials: {k}")
        out[k] = [" & ".join([TEX[k], num(a[3]), num(b[3]), num(a[4]), num(b[4]),
                              num(a[5]), num(b[5])]) + " \\\\"]
    return model_rows(out, KEYS)


def block_totalcost_all() -> str:
    h, rows = md_table("#### Hosted simulate: all 300 trials per arm, registered and with "
                       "the fluent ignored")
    need(h == ["model", "no tools, registered", "tools, registered", "difference, registered",
               "no tools, ignored", "tools, ignored", "difference, ignored",
               "change in the difference"], f"total-cost all: columns {h}")
    out = {}
    for r in rows:
        k = BY_NAME[r[0]]
        out[k] = [" & ".join([TEX[k]] + [ci(x) for x in r[1:7]] + [num(r[7])]) + " \\\\"]
    return model_rows(out, KEYS)


# ----------------------------------------------------------------------------- RQ2

def _classes() -> dict:
    h, rows = md_table("#### Hosted runs, RQ2: the final answer by class of tool choice "
                       "(tool arm)")
    need(h == ["model", "task", "class", "trials", "right with tools", "wrong",
               "of the wrong, stopped for length", "right on the same trials without tools"],
         f"RQ2 classes: columns {h}")
    out = defaultdict(lambda: {"trials": 0, "right": 0, "wrong": 0, "length": 0})
    for r in rows:
        key = (BY_NAME[r[0]], r[1], r[2])
        need(r[2] in ("no call", "right only", "right + other", "other only"), f"class {r[2]}")
        out[key] = {"trials": int(r[3]), "right": int(r[4]), "wrong": int(r[5]),
                    "length": int(r[6])}
        need(out[key]["right"] + out[key]["wrong"] == out[key]["trials"], f"RQ2 class {key}")
    for k in KEYS:
        for t in TASKS:
            n = sum(out[(k, t, c)]["trials"] for c in
                    ("no call", "right only", "right + other", "other only"))
            need(n == TRIALS[t], f"RQ2 classes: {k} {t} sums to {n}")
    return out


def block_rq2_classes() -> str:
    """Trials of the tool arm by class of tool choice, all five tasks."""
    cl = _classes()
    out = {}
    for k in KEYS:
        cells = [TEX[k]]
        for t in TASKS:
            for c in ("no call", "right only", "right + other", "other only"):
                cells.append(num(cl[(k, t, c)]["trials"]))
        out[k] = [" & ".join(cells) + " \\\\"]
    return model_rows(out, KEYS)


def _other_tools() -> dict:
    h, rows = md_table("#### Hosted runs, RQ2: the other tools that were called")
    need(h == ["model", "task", "class", "trials", "tools"], f"RQ2 other tools: columns {h}")
    out = {}
    for r in rows:
        items = []
        for part in r[4].split(";"):
            m = re.match(r"^\s*`([^`]+)`\s+(\d+)\s*$", part)
            need(m is not None, f"RQ2 other tools: {part!r}")
            items.append((m[1], int(m[2])))
        out[(BY_NAME[r[0]], r[1], r[2])] = (int(r[3]), items)
    return out


def block_rq2_solve() -> str:
    """Plan generation: the final answer by class, and the two kinds of miss."""
    cl, ot = _classes(), _other_tools()
    out = {}
    for k in KEYS:
        nc, ro, rp, oo = (cl[(k, "solve", c)] for c in
                          ("no call", "right only", "right + other", "other only"))
        n_oo, sets = ot.get((k, "solve", "other only"), (0, []))
        need(n_oo == oo["trials"], f"{k}: other only {n_oo} against {oo['trials']}")
        need(sum(n for _, n in sets) == oo["trials"], f"{k}: sets of other only")
        planner = sum(n for s, n in sets if "planner" in s)
        no_planner = oo["trials"] - planner

        def frac(d):
            return "--" if d["trials"] == 0 else f"${d['right']}$ / ${d['trials']}$"
        out[k] = [" & ".join([TEX[k], frac(nc), frac(ro), frac(rp), num(rp["wrong"]),
                              num(rp["length"]), frac(oo), num(planner), num(no_planner)])
                  + " \\\\"]
    # The counts that the paper's RQ2 paragraphs state.
    stated = {"gpt": (7, 0), "gemini": (12, 0), "haiku": (10, 37), "sonnet": (1, 4),
              "q36-35": (0, 28), "q35-35": (0, 34), "q35-122": (19, 0), "q35-397": (16, 0),
              "q36-27": (19, 0)}
    for k, (a, b) in stated.items():
        got = out[k][0].split(" & ")
        need((got[-2], got[-1].replace(" \\\\", "")) == (num(a), num(b)),
             f"{k}: misses {got[-2:]}, the paper states {(a, b)}")
    return model_rows(out, KEYS)


def block_rq2_solve_others() -> str:
    """Plan generation: the other tools called beside the right planner."""
    cl, ot = _classes(), _other_tools()
    cols = ["validate_plan", "validate_domain", "validate_problem", "save_plan",
            "get_state_transition"]
    out = {}
    for k in KEYS:
        n, items = ot.get((k, "solve", "right + other"), (0, []))
        need(n == cl[(k, "solve", "right + other")]["trials"], f"{k}: right + other trials")
        d = defaultdict(int)
        for name, c in items:
            need(name in cols or name in ("classic_planner", "numeric_planner"),
                 f"{k}: unknown tool {name}")
            d["planner" if name.endswith("_planner") else name] += c
        out[k] = [" & ".join([TEX[k], num(n)] + [num(d[c]) for c in cols]
                             + [num(d["planner"])]) + " \\\\"]
    return model_rows(out, KEYS)


# ----------------------------------------------------------------------------- RQ3

def block_rq3_waived_arms() -> str:
    h, rows = md_table("#### Hosted simulate, rule on length waived: right answers per arm "
                       "(of 300)")
    need(h[:6] == ["model", "arm", "right, registered", "answers over the cap",
                   "of those, the exact trace", "right, rule waived"],
         f"rule waived, arms: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}

    def count_ci(s):
        m = re.match(r"^(\d+) \(([^)]+)\)$", s)
        need(m is not None, f"rule waived: {s!r}")
        return f"${m[1]}$", ci(m[2])
    out = {}
    for k in KEYS:
        rows_k = []
        for i, arm in enumerate(ARMS):
            r = cells[(k, arm)]
            reg_n, reg_ci = count_ci(r[2])
            w_n, w_ci = count_ci(r[5])
            rows_k.append(" & ".join([name_cell(k, i == 0), arm, reg_n, reg_ci, num(r[3]),
                                      num(r[4]), w_n, w_ci]) + " \\\\")
        out[k] = rows_k
    return model_rows(out, KEYS)


def block_rq3_waived_diff() -> str:
    h, rows = md_table("#### Hosted simulate, rule on length waived: tools minus no tools "
                       "(points)")
    need(h[:4] == ["model", "pairs", "registered", "rule waived"], f"rule waived diff: {h}")
    diff = {BY_NAME[r[0]]: r for r in rows}
    h, rows = md_table("#### Hosted simulate, rule on length waived: tool right and final "
                       "answer wrong (tool arm)")
    need(h[:6] == ["model", "tool right", "answer wrong, registered", "share, registered",
                   "answer wrong, rule waived", "share, rule waived"], f"rule waived lost: {h}")
    lost = {BY_NAME[r[0]]: r for r in rows}
    out = {}
    for k in KEYS:
        d, lo = diff[k], lost[k]
        need(d[1] == "300", f"rule waived diff: pairs of {k}")
        out[k] = [" & ".join([TEX[k], ci(d[2]), ci(d[3]), num(lo[1]), num(lo[2]), ci(lo[3]),
                              num(lo[4]), ci(lo[5])]) + " \\\\"]
    return model_rows(out, KEYS)


def block_rq3_ends() -> str:
    h, rows = md_table("#### Hosted simulate: how the answers end (lenient read; trials)")
    names = ["exact", "all right, over cap", "all right, other", "ends early, right so far",
             "initial state differs", "initial state: numeric only", "wrong state later",
             "no trace"]
    c = [col(h, n) for n in names]
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    out = {}
    for k in KEYS:
        rows_k = []
        for i, arm in enumerate(ARMS):
            r = cells[(k, arm)]
            need(r[2] == "300", f"how the answers end: trials of {k}")
            parts = [int(r[j]) for j in c]
            need(sum(parts) - parts[5] == 300, f"how the answers end: {k} {arm} sums")
            rows_k.append(" & ".join([name_cell(k, i == 0), arm] + [num(x) for x in parts])
                          + " \\\\")
        out[k] = rows_k
    return model_rows(out, KEYS)


def block_rq3_first_state() -> str:
    h, rows = md_table("#### Hosted simulate: what differs when the first state differs in "
                       "the numeric part (trials)")
    names = ["initial state differs", "numeric only", "leaves out (by version of the prompt)",
             "of those, only constants", "of those, no numeric value written", "adds",
             "a value differs", "leaves out and adds"]
    c = [col(h, n) for n in names]
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    out = {}
    for k in KEYS:
        rows_k = []
        for i, arm in enumerate(ARMS):
            r = cells[(k, arm)]
            m = re.match(r"^(\d+) \((\d+) / (\d+) / (\d+)\)$", r[c[2]])
            need(m is not None, f"first state: {r[c[2]]!r}")
            need(int(m[1]) == int(m[2]) + int(m[3]) + int(m[4]), f"first state: {k} versions")
            rows_k.append(" & ".join(
                [name_cell(k, i == 0), arm, num(r[c[0]]), num(r[c[1]]), num(m[1]),
                 f"${m[2]}$ / ${m[3]}$ / ${m[4]}$", num(r[c[3]]), num(r[c[4]]), num(r[c[5]]),
                 num(r[c[7]]), num(r[c[6]])]) + " \\\\")
        out[k] = rows_k
    return model_rows(out, KEYS)


def block_rq3_by_version() -> str:
    h, rows = md_table("#### Hosted simulate: by whether the version of the prompt names the "
                       "numeric part (right answers, and tools minus no tools in points)")
    need(h == ["model", "versions of the prompt", "pairs", "right, no tools / tools",
               "difference, registered", "right with the rule waived, no tools / tools",
               "difference, rule waived"], f"by version: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    out = {}
    for k in KEYS:
        rows_k = []
        for i, (label, shown, pairs) in enumerate(
                (("names the numeric part", "first and third", "200"),
                 ("does not", "second", "100"))):
            r = cells[(k, label)]
            need(r[2] == pairs, f"by version: pairs of {k} {label}")

            def pair(s):
                a, b = s.split(" / ")
                return f"${a}$ / ${b}$"
            rows_k.append(" & ".join([name_cell(k, i == 0), shown, num(r[2]), pair(r[3]),
                                      ci(r[4]), pair(r[5]), ci(r[6])]) + " \\\\")
        out[k] = rows_k
    return model_rows(out, KEYS)


LENGTH_BINS = (("1–5", "63"), ("6–10", "81"), ("11–20", "63"), ("21–40", "57"), ("41+", "36"))


def block_simulate_by_length() -> str:
    """Exact sequences by the number of actions of the simulated plan, both settings."""
    h, rows = md_table("#### Hosted simulate: by trace length")
    c = {n: col(h, n) for n in ("model", "arm", "bin (actions)", "trials", "exact trace")}
    cells = {(BY_NAME[r[c["model"]]], r[c["arm"]], r[c["bin (actions)"]]): r for r in rows}
    need(len(cells) == len(rows) == len(KEYS) * len(ARMS) * len(LENGTH_BINS),
         f"by trace length: {len(rows)} rows")
    out = {}
    for k in KEYS:
        rows_k = []
        for i, arm in enumerate(ARMS):
            parts = []
            for lab, trials in LENGTH_BINS:
                r = cells[(k, arm, lab)]
                need(r[c["trials"]] == trials, f"by trace length: trials of {k} {arm} {lab}")
                parts.append(ci(r[c["exact trace"]]))
            rows_k.append(" & ".join([name_cell(k, i == 0), arm] + parts) + " \\\\")
        out[k] = rows_k
    return model_rows(out, KEYS)


# ----------------------------------------------------------------------------- tokens

def block_tokens_arms(group: list[str]) -> str:
    h, rows = md_table("#### 1. Tokens per trial (means)")
    need(h == ["model", "task", "arm", "trials", "right", "requests", "input",
               "of it cached", "thinking", "answer"], f"tokens per trial: columns {h}")
    cells = {(BY_NAME[r[0]], r[1], r[2]): r for r in rows}
    out = {}
    for k in group:
        rows_k = []
        for i, t in enumerate(TASKS):
            a, b = cells[(k, t, "no tools")], cells[(k, t, "tools")]
            need(int(a[3]) == int(b[3]) == TRIALS[t], f"tokens per trial: trials {k} {t}")
            row = [name_cell(k, i == 0), task_tex(t)]
            for r in (a, b):
                think = "--" if k in OPEN else num(r[8])
                if k in OPEN:
                    need(r[8] == "0", f"tokens per trial: thinking of {k} {t} is {r[8]}")
                row += [num(r[5]), num(r[6]), think, num(r[9])]
            rows_k.append(" & ".join(row) + " \\\\")
        out[k] = rows_k
    return grouped(out, group)


def block_tokens_priced() -> str:
    h, rows = md_table("#### 2. Tools over no tools, per trial")
    need(h == ["model", "task", "input", "thinking", "generated", "all tokens", "priced 5:1"],
         f"tokens ratios: columns {h}")
    per_trial = {(BY_NAME[r[0]], r[1]): r for r in rows}
    h, rows = md_table("#### 3. Per right answer, and the break-even output price")
    need(h[:4] == ["model", "task", "all tokens per right", "priced 5:1 per right"],
         f"tokens per right: columns {h}")
    per_right = {(BY_NAME[r[0]], r[1]): r for r in rows}
    out = {}
    for k in KEYS:
        rows_k = []
        for i, t in enumerate(TASKS):
            a, b = per_trial[(k, t)], per_right[(k, t)]
            rows_k.append(" & ".join([name_cell(k, i == 0), task_tex(t), ci(a[2]), ci(a[6]),
                                      ci(b[2]), ci(b[3])]) + " \\\\")
        out[k] = rows_k
    return grouped(out, KEYS)


def block_ipc26_tokens() -> str:
    h, rows = md_table("#### Tokens per trial (stored counts; input summed over the requests "
                       "of a trial)")
    need(h[:8] == ["model", "arm", "input, mean (median)", "output, mean (median)",
                   "input, times no tools", "output, times no tools", "all tokens per trial",
                   "all tokens per delivered plan"], f"IPC tokens: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    arms = (("no tools", "no tools"), ("tools, plain", "plain"), ("tools, steered", "steered"))
    out = {}
    for k in IPC:
        rows_k = []
        for i, (arm, shown) in enumerate(arms):
            r = cells[(k, arm)]

            def mean_median(s):
                m = re.match(r"^([\d,]+) \(([\d,]+)\)$", s)
                need(m is not None, f"IPC tokens: {s!r}")
                return f"{num(m[1])} {{\\scriptsize$({m[2].replace(',', '{,}')})$}}"
            rows_k.append(" & ".join([name_cell(k, i == 0), shown, mean_median(r[2]),
                                      mean_median(r[3]), num(r[4]), num(r[5]), num(r[6]),
                                      num(r[7])]) + " \\\\")
        out[k] = rows_k
    return grouped(out, IPC)


def block_planbench_tokens_open() -> str:
    h, rows = md_table("#### B. PlanBench, hosted open models: tokens per trial")
    need(h == ["model", "domain", "arm", "output tokens, median",
               "output tokens, 90th percentile", "requests per trial (mean)",
               "all tokens per trial (mean)", "tools over no tools"],
         f"PlanBench tokens: columns {h}")
    cells = {(BY_NAME[r[0]], r[1], r[2]): r for r in rows}
    out = {}
    for k in OPEN:
        rows_k = []
        for i, dom in enumerate(("Blocksworld", "Mystery")):
            a, b = cells[(k, dom, "no tools")], cells[(k, dom, "tools")]
            shown = "Blocksworld" if dom == "Blocksworld" else "Mystery Blocksworld"
            rows_k.append(" & ".join([name_cell(k, i == 0), shown, num(a[3]), num(b[3]),
                                      num(b[5]), num(a[6]), num(b[6]), num(b[7])]) + " \\\\")
        out[k] = rows_k
    return grouped(out, OPEN)


# ----------------------------------------------------------------------------- IPC 2026

def _ipc_without(src: Sources, k: str, arm: str, drop: str) -> tuple[int, int | None]:
    a = src.ipc()[k]["arms"][arm]
    need(len(a["by_set"]) == 13, f"IPC readout: {k} {arm} has {len(a['by_set'])} sets")
    need(all(v["delivered"][1] == 20 for v in a["by_set"].values()), "IPC: 20 per set")
    need(sum(v["delivered"][0] for v in a["by_set"].values()) == a["delivered"]["k"],
         f"IPC readout: sets of {k} {arm} do not sum to the arm")
    delivered = a["delivered"]["k"] - a["by_set"][drop]["delivered"][0]
    tool = None
    if arm != "no-tools":
        need(sum(v["tool_grade"][0] for v in a["by_set"].values()) == a["tool_grade"]["k"],
             f"IPC readout: tool grade of {k} {arm} does not sum")
        tool = a["tool_grade"]["k"] - a["by_set"][drop]["tool_grade"][0]
    return delivered, tool


def _ipc_paired() -> dict:
    h, rows = md_table("#### Paired test without one set (exact McNemar; Wald 95%; not "
                       "corrected)")
    need(h == ["model", "set left out", "arm", "no tools", "arm", "of", "difference, points",
               "Wald 95%", "arm only right", "no tools only right", "exact p"],
         f"IPC paired without a set: columns {h}")
    return {(BY_NAME[r[0]], r[1], r[2]): r for r in rows}


def block_ipc26_without_2048(src: Sources) -> str:
    paired = _ipc_paired()
    h, rows = md_table("#### IPC 2026: valid planner plans that were not delivered, with and "
                       "without the set that holds a solution (trials)")
    c_valid = col(h, "planner plan valid, without the set")
    c_lost = col(h, "not delivered, without the set")
    undelivered = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(undelivered) == 12, "IPC without 2048: 12 rows of undelivered planner plans")
    out = {}
    for k in IPC:
        d = {arm: _ipc_without(src, k, arm, "2048") for arm in ("no-tools", "tools-plain",
                                                                 "tools")}
        cells = [TEX[k], num(d["no-tools"][0]), num(d["tools-plain"][0]), num(d["tools"][0])]
        for arm_json, arm in (("tools-plain", "tools, plain"), ("tools", "tools, steered")):
            r = paired.get((k, "2048", arm))
            if r is None:
                # NUMBERS.md gives no paired test for this model without the set. Its counts
                # must then be the counts of all 260 instances (no plan on the set).
                need(k in ("q35-397", "q35-122", "q35-35"), f"no paired row for {k} {arm}")
                for a in ("no-tools", "tools-plain", "tools"):
                    need(src.ipc()[k]["arms"][a]["by_set"]["2048"]["delivered"][0] == 0,
                         f"{k} {a}: a plan delivered on set 2048")
                cells += ["--", "--", "--"]
            else:
                need(r[5] == "240", f"IPC without 2048: {r}")
                need((int(r[3]), int(r[4])) == (d["no-tools"][0], d[arm_json][0]),
                     f"IPC without 2048, {k} {arm}: NUMBERS.md {r[3:5]} against the frozen "
                     f"readout {(d['no-tools'][0], d[arm_json][0])}")
                wald = re.match(r"^\[([^,]+), ([^\]]+)\]$", r[7])
                need(wald is not None, f"IPC without 2048: {r[7]!r}")
                cells += [f"${r[6]}$ {{\\scriptsize$[{wald[1]},\\,{wald[2]}]$}}",
                          f"${r[8]}$ / ${r[9]}$", pval(r[10])]
        cells.append(f"${d['tools-plain'][1]}$ / ${d['tools'][1]}$")
        lost = {}
        for arm_json, arm in (("tools-plain", "plain"), ("tools", "steered")):
            r = undelivered[(k, arm)]
            need(int(r[c_valid]) == d[arm_json][1],
                 f"IPC without 2048, {k} {arm}: planner plans in NUMBERS.md {r[c_valid]} "
                 f"against the frozen readout {d[arm_json][1]}")
            lost[arm] = int(r[c_lost])
        cells.append(f"${lost['plain']}$ / ${lost['steered']}$")
        out[k] = [" & ".join(cells) + " \\\\"]
    return model_rows(out, IPC)


def block_ipc26_petri(src: Sources) -> str:
    """Qwen3.5-35B on the one set with no valid planner plan, and on the other 240."""
    paired = _ipc_paired()
    ipc = src.ipc()
    # The statement of the caption: on this set a planner call returned a valid plan in no
    # trial of five models, and in 4 of the 20 trials of GPT 6.2 Sol's steered arm.
    valid = {(k, arm): ipc[k]["arms"][arm]["by_set"]["petri-net"]["tool_grade"][0]
             for k in IPC for arm in ("tools-plain", "tools")}
    need({key: n for key, n in valid.items() if n} == {("gpt", "tools"): 4},
         f"valid planner plans on petri-net: {valid}")
    k = "q35-35"
    on = [ipc[k]["arms"][a]["by_set"]["petri-net"]["delivered"][0]
          for a in ("no-tools", "tools-plain", "tools")]
    off = [_ipc_without(src, k, a, "petri-net")[0] for a in ("no-tools", "tools-plain", "tools")]
    need(on == [12, 3, 0] and off == [7, 6, 11], f"petri-net: {on} {off} (NUMBERS.md states "
         "12 / 3 / 0 and 7 / 6 / 11)")
    rows = [" & ".join(["The one set", "$20$"] + [num(x) for x in on]
                       + ["--", "--", "--", "--"]) + " \\\\"]
    cells = ["The other twelve sets", "$240$"] + [num(x) for x in off]
    for arm in ("tools, plain", "tools, steered"):
        r = paired[(k, "petri-net", arm)]
        need(r[5] == "240" and int(r[3]) == off[0], f"petri-net paired: {r}")
        wald = re.match(r"^\[([^,]+), ([^\]]+)\]$", r[7])
        cells += [f"${r[6]}$ {{\\scriptsize$[{wald[1]},\\,{wald[2]}]$}}", pval(r[10])]
    rows.append(" & ".join(cells) + " \\\\")
    return "\n".join(rows) + "\n"


def ipc26_facts(src: Sources) -> dict:
    """Counts of the IPC 2026 readout that the text of the supplement states."""
    ipc = src.ipc()
    mem = Counter()
    fallback = Counter()
    for k in IPC:
        for arm, a in ipc[k]["arms"].items():
            grp = "frontier" if k in FRONTIER else "open"
            mem[grp] += a["memory_cap"]["tool_calls_ended_for_memory"]
            for s, n in a["memory_cap"]["trials_with_a_tool_call_ended_for_memory_by_set"].items():
                mem[(grp, "trials", s)] += n
            for tool, n in a["memory_cap"]["tool_calls_ended_for_memory_by_tool"].items():
                mem[(grp, "tool", tool)] += n
            fallback[grp] += a["grading"]["delivered_graded_by_the_fallback"]
            fallback[(grp, "ungraded")] += a["grading"]["delivered_ungraded_counted_wrong"]
    return {"memory": dict(mem), "fallback": dict(fallback)}


# ----------------------------------------------------------------------------- messages

def block_user_messages() -> str:
    from pddl_eval import prompts as P
    from tools.reanalysis import prompt_examples_tex as X
    names = {t: agreed_terms(name) for t, name in X.TASKS}  # the legacy names say "checking"
    rows = []
    for t in TASKS:
        for i, v in enumerate((11, 12, 13)):
            text = P.PROMPT_TEMPLATES[t][v].format(domain="<<domain>>", problem="<<problem>>",
                                                   plan="<<plan>>")
            rows.append(f"{names[t] if i == 0 else ''} & {i + 1} & {X.tex(text)} \\\\")
        rows.append("\\addlinespace")
    return "\n".join(rows[:-1]) + "\n"


# ----------------------------------------------------------------------------- models

# Dates of the PlanBench and IPC 2026 runs: first and last day (UTC) on which a request of
# the run was sent, read from the stored rows on 2026-12-13 (check: --results). NUMBERS.md
# gives 2026-12-02 for the frontier models' PlanBench runs, 2026-12-05 as the day the open
# models' PlanBench runs were read, 2026-12-07 to 2026-12-09 for the frontier models on IPC
# 2026 (the rows written on 2026-12-06, before the first change of the plan, are kept and
# analysed, so the first day here is 2026-12-06) and 2026-12-10 to 2026-12-12 for the open
# models.
PLANBENCH_DATES = {"frontier": ("2026-12-02", "2026-12-02"), "open": ("2026-12-05", "2026-12-05")}
IPC_DATES = {"frontier": ("2026-12-06", "2026-12-09"), "open": ("2026-12-10", "2026-12-12")}
FOLDER = {"gpt": "gpt-6.2-sol", "gemini": "gemini-3.1-pro-preview",
          "haiku": "claude-haiku-5-5-hosted", "sonnet": "claude-sonnet-5-5-hosted",
          "q36-35": "qwen3.6-35b-a3b-hosted", "q35-35": "qwen3.5-35b-a3b-hosted",
          "q35-122": "qwen3.5-122b-a10b-hosted", "q35-397": "qwen3-5-397b-a17b-hosted",
          "q36-27": "qwen3.6-27b-hosted", "nemotron": "nemotron-3-nano-30b-a3b-hosted"}
_STAMP = re.compile(r'"[a-z_]*at_utc": "(\d{4}-\d{2}-\d{2})T')


def _span(files: list[Path]) -> tuple[str, str]:
    days = set()
    for f in files:
        need(f.exists(), f"missing {f}")
        with f.open(errors="replace") as fh:
            for line in fh:
                days.update(_STAMP.findall(line))
    need(bool(days), f"no request time in {files}")
    return min(days), max(days)


def check_dates(results: Path) -> None:
    for grp, keys in (("frontier", FRONTIER), ("open", OPEN)):
        lo, hi = [], []
        for k in keys:
            root = results / "planbench-hub" / FOLDER[k]
            a, b = _span([root / f"{FOLDER[k]}_{arm}" / name for arm in ("no-tools", "tools")
                          for name in ("trials.jsonl", "sidelog.jsonl")])
            lo.append(a), hi.append(b)
        need((min(lo), max(hi)) == PLANBENCH_DATES[grp],
             f"PlanBench dates of the {grp} models: {(min(lo), max(hi))}")
        lo, hi = [], []
        for k in keys:
            if k not in IPC:
                continue
            a, b = _span([results / "ipc26-numeric" / f"{FOLDER[k]}_{arm}" / "trial_meta.jsonl"
                          for arm in ("no-tools", "tools-plain", "tools")])
            lo.append(a), hi.append(b)
        need((min(lo), max(hi)) == IPC_DATES[grp],
             f"IPC 2026 dates of the {grp} models: {(min(lo), max(hi))}")


def _dates(lo: str, hi: str) -> str:
    return lo if lo == hi else f"{lo} to {hi}"


def block_models(src: Sources) -> str:
    fz = src.frozen()
    if src.results is not None:
        check_dates(src.results)
    out = {}
    for k in KEYS:
        grp = "frontier" if k in FRONTIER else "open"
        five = fz["analysed"][k]["dates"]
        need(re.match(r"^\d{4}-\d{2}-\d{2}( to \d{4}-\d{2}-\d{2})?$", five) is not None,
             f"dates of {k}: {five!r}")
        ident = MODEL_ID[k].replace("_", "\\_")
        out[k] = [" & ".join([TEX[k], f"\\texttt{{{ident}}}", five,
                              _dates(*PLANBENCH_DATES[grp]),
                              _dates(*IPC_DATES[grp]) if k in IPC else "--"]) + " \\\\"]
    return model_rows(out, KEYS)


# ----------------------------------------------------------------------------- fixtures

def _strip(text: str) -> str:
    return re.sub(r";[^\n]*", "", text)


def _domain_dirs() -> list[Path]:
    dirs = sorted(p for p in (REPO / "domains").glob("*/*/") if (p / "domain.pddl").exists())
    need(len(dirs) == 20, f"{len(dirs)} domain folders")
    return dirs


def _tex_name(name: str) -> str:
    return name.replace("_", "\\_")


def block_fixture_domains() -> str:
    """The 20 invalid domains by the change that makes them invalid."""
    kinds = defaultdict(list)
    for d in _domain_dirs():
        v, n = _strip((d / "domain.pddl").read_text()), _strip((d / "domain_neg.pddl").read_text())
        bal = n.count("(") - n.count(")")
        squeeze = lambda s: re.sub(r"\s+", "", s)  # noqa: E731
        changed = [line[1:] for line in difflib.unified_diff(v.splitlines(), n.splitlines(),
                                                             lineterm="", n=0)
                   if line[:1] == "+" and not line.startswith("+++")]
        if bal < 0:
            need(squeeze(n) == squeeze(v) + ")", f"{d.name}: extra parenthesis not at the end")
            kind = "One closing parenthesis added at the end of the file"
        elif bal > 0:
            kind = "A closing parenthesis removed inside an action"
        elif any(":parameters" in line for line in changed):
            kind = "The dash before the type of one parameter removed"
        else:
            words = lambda s: set(re.findall(r"[a-z_][a-z0-9_\-]*", s.lower()))  # noqa: E731
            need(bool(words("\n".join(changed)) - words(v)),
                 f"{d.name}: no new name in the changed lines")
            kind = "A predicate that is not declared used in an action"
        kinds[kind].append(d.name)
    need(sum(len(v) for v in kinds.values()) == 20, "invalid domains do not sum to 20")
    order = ["One closing parenthesis added at the end of the file",
             "A closing parenthesis removed inside an action",
             "A predicate that is not declared used in an action",
             "The dash before the type of one parameter removed"]
    need(set(kinds) <= set(order), f"invalid domains: kinds {set(kinds)}")
    return "\n".join(f"{k} & ${len(kinds[k])}$ & {', '.join(_tex_name(x) for x in kinds[k])} \\\\"
                     for k in order if kinds[k]) + "\n"


# The seven older first invalid problems were read by hand for the check with VAL
# (development/reference/val_crosscheck.md); the description is that reading.
HAND_MADE = ("Older files written by hand: objects that are not declared, a predicate used "
             "with arguments of the wrong type, or a parenthesis removed")


def block_fixture_problems() -> str:
    """The 100 invalid problems by the change that makes them invalid."""
    kinds = Counter()
    for d in _domain_dirs():
        for i in range(1, 6):
            low = _strip((d / f"n0{i}.pddl").read_text()).lower()
            bal = low.count("(") - low.count(")")
            no_goal, no_init, no_obj = (":goal" not in low, ":init" not in low,
                                        ":objects" not in low)
            if no_goal and bal < 0:
                kind = "The goal removed, and one closing parenthesis added at the end"
            elif no_goal:
                kind = "The goal removed"
            elif no_init:
                kind = "The initial state removed"
            elif no_obj:
                kind = "The declaration of the objects removed"
            elif bal < 0:
                kind = "One closing parenthesis added at the end of the file"
            elif i == 2:
                kind = "An object in the initial state that is not declared"
            elif i == 3:
                kind = "A predicate in the goal that is not defined"
            else:
                need(i == 1, f"{d.name}/n0{i}: change not recognised")
                kind = HAND_MADE
            kinds[kind] += 1
    need(sum(kinds.values()) == 100, "invalid problems do not sum to 100")
    order = ["An object in the initial state that is not declared",
             "A predicate in the goal that is not defined",
             "One closing parenthesis added at the end of the file",
             "The goal removed",
             "The goal removed, and one closing parenthesis added at the end",
             "The declaration of the objects removed",
             "The initial state removed",
             HAND_MADE]
    need(set(kinds) == set(order), f"invalid problems: kinds {set(kinds)}")
    return "\n".join(f"{k} & ${kinds[k]}$ \\\\" for k in order) + "\n"


def block_fixture_plans() -> str:
    """The 500 broken plans by how they differ from the reference plan of the problem."""
    def steps(p: Path) -> list[str]:
        return [x.strip().lower() for x in p.read_text().splitlines()
                if x.strip() and not x.strip().startswith(";")]
    kinds = Counter()
    for d in _domain_dirs():
        for p in range(1, 6):
            v = steps(d / f"p0{p}_v1.plan")
            for b in range(1, 6):
                x = steps(d / f"p0{p}_b{b}.plan")
                kind = "Another change (older files written by hand)"
                if len(x) < len(v) and x == v[:len(x)]:
                    kind = "The last actions dropped"
                elif len(x) == len(v) - 1 and any(v[:i] + v[i + 1:] == x for i in range(len(v))):
                    kind = "One earlier action removed"
                elif len(x) == len(v) + 1 and any(x[:i] + x[i + 1:] == v and x[i] in v
                                                  for i in range(len(x))):
                    kind = "One action repeated"
                elif len(x) == len(v):
                    diff = [i for i in range(len(v)) if v[i] != x[i]]
                    if len(diff) == 1:
                        a = v[diff[0]].strip("()").split()
                        c = x[diff[0]].strip("()").split()
                        if (len(a) >= 3 and len(c) == len(a) and c[0] == a[0]
                                and c[1] == a[2] and c[2] == a[1] and c[3:] == a[3:]):
                            kind = "The first two arguments of one action swapped"
                kinds[kind] += 1
    need(sum(kinds.values()) == 500, "broken plans do not sum to 500")
    order = ["The last actions dropped", "One earlier action removed",
             "The first two arguments of one action swapped", "One action repeated",
             "Another change (older files written by hand)"]
    need(set(kinds) <= set(order), f"broken plans: kinds {set(kinds)}")
    return "\n".join(f"{k} & ${kinds[k]}$ \\\\" for k in order if kinds[k]) + "\n"


def block_domains() -> str:
    """The 20 domains: name, kind, and the length of the reference plans."""
    rows = []
    for track in ("classical", "numeric"):
        for d in sorted((REPO / "domains" / track).iterdir()):
            if not (d / "domain.pddl").exists():
                continue
            lengths = []
            for p in range(1, 6):
                lengths.append(len([x for x in (d / f"p0{p}_v1.plan").read_text().splitlines()
                                    if x.strip() and not x.strip().startswith(";")]))
            rows.append((track, d.name, min(lengths), max(lengths)))
    need(len(rows) == 20, f"{len(rows)} domains")
    need(min(r[2] for r in rows) == 2 and max(r[3] for r in rows) == 110,
         "reference plans: NUMBERS.md states 2 to 110 actions")
    out = []
    for i, (track, name, lo, hi) in enumerate(rows):
        if i == 10:
            out.append("\\addlinespace")
        out.append(f"{_tex_name(name)} & {track} & ${lo}$ to ${hi}$ & "
                   f"({DOMAIN_SOURCE[name].lower()}) \\\\")
    return "\n".join(out) + "\n"


# Source of each domain's files, as `domains/README.md` records it. A: the first ten
# domains, whose source the README gives only as an earlier data set (not named in an
# anonymous submission; the tex prints a marked gap). B: a public collection of classical
# benchmark domains. C: a public copy of the numeric benchmarks, its IPC 2023 folder.
# D: the same copy, its other files. E: as C, with four smaller problems written by hand.
DOMAIN_SOURCE = {
    "barman": "A", "blocksworld": "A", "depots": "A", "rovers": "A", "satellite": "A",
    "gripper": "B", "miconic": "B", "parking": "B", "tpp": "B", "zenotravel": "B",
    "counters": "A", "depot": "A", "farmland": "A", "pogo_stick": "A", "sailing": "A",
    "block-grouping": "D", "gardening": "D", "delivery": "C", "drone": "C",
    "zenotravel-numeric": "E",
}


# ----------------------------------------------------------------------------- the four counts

def block_called_not_right() -> str:
    h, rows = md_table("#### Hosted runs: the task's tool called and no right result "
                       "(tool arm, trials)")
    names = ["trials", "called the task's tool", "tool right", "called, no right result",
             "no argument", "other error", "plan differs", "PDDL differs", "as given"]
    c = [col(h, n) for n in names]
    case = col(h, "of the differing, case only")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(KEYS) * len(TASKS), "called, no right result: 50 rows")
    out = {}
    for k in KEYS:
        rows_k = []
        for i, t in enumerate(TASKS):
            r = cells[(k, t)]
            v = [int(r[j]) for j in c]
            need(v[0] == TRIALS[t], f"called, no right result: trials of {k} {t}")
            need(v[1] - v[2] == v[3], f"called, no right result: {k} {t} called - right")
            need(sum(v[4:]) == v[3], f"called, no right result: {k} {t} reasons")
            # the caption says that no differing text is the item's with case ignored
            need(r[case] == "0", f"called, no right result: {k} {t} case only")
            rows_k.append(" & ".join([name_cell(k, i == 0), task_tex(t)]
                                     + [thousands(x) for x in v]) + " \\\\")
        out[k] = rows_k
    # the paragraph above the table states Nemotron's reasons on plan validation
    r = cells[("nemotron", "validate_plan")]
    need([int(r[j]) for j in c[3:]] == [1079, 380, 0, 355, 344, 0],
         "called, no right result: Nemotron on plan validation is not as the text states")
    return grouped(out, KEYS)


VAL_TASKS = ["validate_domain", "validate_problem"]


def block_val_wrong() -> str:
    h, rows = md_table("#### Hosted runs: wrong answers without tools on domain and problem "
                       "checking, by what VAL says of the file (trials)")
    names = ["wrong on valid files", "wrong on invalid files that VAL rejects too",
             "wrong on invalid files that VAL accepts", "wrong on invalid files VAL cannot read"]
    c = [col(h, n) for n in names]
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(KEYS) * 2, "wrong answers by VAL: 20 rows")
    out = {}
    for k in KEYS:
        cellsk = []
        for t in VAL_TASKS:
            cellsk += [num(cells[(k, t)][j]) for j in c]
        out[k] = [" & ".join([TEX[k]] + cellsk) + " \\\\"]
    # the text says: no frontier answer is wrong on an invalid file that VAL rejects too
    for k in FRONTIER:
        for t in VAL_TASKS:
            need(cells[(k, t)][c[1]] == "0", f"wrong answers by VAL: {k} {t} on rejected files")
    return model_rows(out, KEYS)


def block_val_agree() -> str:
    h, rows = md_table("#### Hosted runs: tools minus no tools on all trials and on the "
                       "trials where VAL agrees with the answer key (points)")
    need(h == ["model", "task", "pairs", "difference, all trials (registered)",
               "pairs where VAL agrees", "difference where VAL agrees"],
         f"where VAL agrees: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(KEYS) * 2, "where VAL agrees: 20 rows")
    pairs = {"validate_domain": ("360", "330"), "validate_problem": ("600", "462")}
    out = {}
    for k in KEYS:
        cellsk = []
        for t in VAL_TASKS:
            r = cells[(k, t)]
            need((r[2], r[4]) == pairs[t], f"where VAL agrees: pairs of {k} {t}")
            cellsk += [ci(r[3]), ci(r[5])]
        out[k] = [" & ".join([TEX[k]] + cellsk) + " \\\\"]
    return model_rows(out, KEYS)


IPC_INSTANCES_LINE = (
    "Instances that the planner alone does not solve and on which a planner call with the "
    "instance's own files returned a valid plan, over the six models and both arms: 3 "
    "(`coins/pfile08` in 8 trials, 51.3 to 59.1 s; `expedition/pfile3` in 11 trials, 81.3 "
    "to 94.8 s; `line-exchange-snp/4_5_25_50` in 3 trials, 111.3 to 116.9 s).")


def block_ipc26_planner_inputs() -> str:
    h, rows = md_table("#### IPC 2026: valid planner plans by what the planner was given "
                       "(trials)")
    need(h == ["model", "arm", "valid planner plans",
               "planner solves the instance alone: own files / changed PDDL",
               "planner alone reaches its limit: own files / changed PDDL"],
         f"planner inputs: columns {h}")
    # the paragraph above the table states these three instances, word for word
    need(numbers_lines().count(IPC_INSTANCES_LINE) == 1,
         "planner inputs: the line on the three instances changed in NUMBERS.md")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(IPC) * 2, "planner inputs: 12 rows")
    out = {}
    counts = {}
    for k in IPC:
        rows_k = []
        for i, arm in enumerate(("plain", "steered")):
            r = cells[(k, arm)]
            a, b = (int(x) for x in r[3].split(" / "))
            c_, d = (int(x) for x in r[4].split(" / "))
            need(a + b + c_ + d == int(r[2]), f"planner inputs: {k} {arm} sums")
            counts[(k, arm)] = (int(r[2]), b + d, d, a, c_)
            rows_k.append(" & ".join([name_cell(k, i == 0), arm]
                                     + [num(x) for x in (r[2], a, b, c_, d)]) + " \\\\")
        out[k] = rows_k
    # the text above the table states these counts
    need(counts[("gpt", "steered")][:3] == (95, 83, 22),
         "planner inputs: GPT with the steered message is not as the text states")
    need(max(v[1] for (k, _), v in counts.items() if k != "gpt") == 7,
         "planner inputs: the most plans from changed PDDL, without GPT, is not 7")
    need(counts[("sonnet", "steered")] == (102, 2, 0, 97, 3),
         "planner inputs: Sonnet with the steered message is not as the text states")
    return grouped(out, IPC)


def block_ipc26_planner_claude() -> str:
    h, rows = md_table("#### IPC 2026: the Claude trials with a valid planner plan on an "
                       "instance the planner alone does not solve")
    need(h == ["model", "arm", "instance", "planner was given", "planner time (s)"],
         f"planner inputs, Claude: columns {h}")
    need(len(rows) == 10, "planner inputs, Claude: 10 rows")
    out, last = [], None
    for r in rows:
        k = BY_NAME[r[0]]
        need(k in ("sonnet", "haiku"), f"planner inputs, Claude: model {r[0]}")
        need(r[3] in ("own files", "changed PDDL"), f"planner inputs, Claude: {r[3]!r}")
        if last is not None and k != last:
            out.append("\\addlinespace")
        out.append(" & ".join([TEX[k] if k != last else "", r[1],
                               "\\texttt{" + _tex_name(r[2]) + "}", r[3], num(r[4])])
                   + " \\\\")
        last = k
    return "\n".join(out) + "\n"


def block_simulate_cap_groups() -> str:
    h, rows = md_table("#### Hosted simulate: problems by whether a stored answer reaches "
                       "the exact trace within the cap")
    need(h == ["group", "problems (of 100)", "of them numeric",
               "states in the trace, smallest to largest"], f"cap groups: columns {h}")
    shown = {"within the cap": "Right", "only over": "Over the cap only",
             "neither": "No exact sequence"}
    need([r[0] for r in rows] == list(shown), f"cap groups: rows {[r[0] for r in rows]}")
    need(sum(int(r[1]) for r in rows) == 100, "cap groups: 100 problems")
    out = []
    for r in rows:
        m = re.match(r"^(\d+) to (\d+)$", r[3])
        need(m is not None, f"cap groups: {r[3]!r}")
        out.append(" & ".join([shown[r[0]], num(r[1]), num(r[2]), f"${m[1]}$--${m[2]}$"])
                   + " \\\\")
    return "\n".join(out) + "\n"


def block_simulate_cap_problems() -> str:
    h, rows = md_table("#### Hosted simulate: the problems with no right answer in any "
                       "stored trial")
    need(h == ["problem", "states in the trace", "numeric fluents", "answers",
               "exact trace over the cap"], f"cap problems: columns {h}")
    need(len(rows) == 21, "cap problems: 21 rows")
    over = [r for r in rows if int(r[4]) > 0]
    none = [r for r in rows if int(r[4]) == 0]
    need(len(over) == 15 and len(none) == 6 and rows == over + none,
         "cap problems: 15 with an exact sequence over the cap, then 6 without")
    out = []
    for group in (over, none):
        if out:
            out.append("\\addlinespace")
        for r in group:
            need(r[3] == "60" and r[2] in ("yes", "no"), f"cap problems: row {r}")
            out.append(" & ".join(["\\texttt{" + _tex_name(r[0]) + "}", num(r[1]), r[2],
                                   num(r[4])]) + " \\\\")
    return "\n".join(out) + "\n"


def block_capital_bound() -> str:
    h, rows = md_table("#### Hosted runs: plan generation in the two domains with capital "
                       "letters in their names (trials)")
    need(h == ["model", "arm", "trials in the two domains", "wrong",
               "wrong, and the plan writes a capital"], f"capital bound: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(KEYS) * 2, "capital bound: 20 rows")
    out = {}
    for k in KEYS:
        row = [TEX[k]]
        for arm in ARMS:
            r = cells[(k, arm)]
            need(r[2] == "30" and int(r[4]) <= int(r[3]), f"capital bound: {k} {arm}")
            row += [num(r[3]), num(r[4])]
        out[k] = [" & ".join(row) + " \\\\"]
    # the paragraph above the table states these two facts
    need(all(cells[(k, a)][4] == "0" for k in FRONTIER for a in ARMS),
         "capital bound: a frontier model has a wrong plan with a capital letter")
    need(max(int(cells[(k, a)][4]) for k in OPEN if k != "nemotron" for a in ARMS) == 6,
         "capital bound: the largest count of a Qwen model is not 6")
    return model_rows(out, KEYS)


def block_repeated_requests() -> str:
    h, rows = md_table("#### Hosted runs: identical requests inside an arm and the spread of "
                       "their grades")
    need(h == ["model", "arm", "task", "groups", "split", "trials in the groups",
               "lowest run (%)", "highest run (%)", "range over the five runs (points)"],
         f"repeated requests: columns {h}")
    cells = {(BY_NAME[r[0]], r[1], r[2]): r for r in rows}
    need(len(cells) == len(KEYS) * 4, "repeated requests: 40 rows")
    groups = {"validate_plan": ("300", "1,497"), "validate_domain": ("60", "300")}
    out = {}
    for k in KEYS:
        row = [TEX[k]]
        for task in ("validate_plan", "validate_domain"):
            for col in (4, 8):
                for arm in ARMS:
                    r = cells[(k, arm, task)]
                    need((r[3], r[5]) == groups[task], f"repeated requests: {k} {arm} {task}")
                    row.append(num(r[col]))
        out[k] = [" & ".join(row) + " \\\\"]
    # the paragraph above the table states these facts
    qwen = [k for k in OPEN if k != "nemotron"]

    def top(models, task, col, arms=ARMS):
        return [float(cells[(k, a, task)][col]) for k in models for a in arms]
    need(max(top(FRONTIER, "validate_plan", 8)) == 2.3, "repeated requests: frontier, 2.3")
    need(max(top(qwen, "validate_plan", 8)) == 3.7, "repeated requests: Qwen, 3.7")
    need(max(top(FRONTIER, "validate_domain", 8)) == 6.7, "repeated requests: frontier, 6.7")
    need(max(top(qwen, "validate_domain", 8)) == 11.7, "repeated requests: Qwen, 11.7")
    split = top(qwen, "validate_plan", 4, ["no tools"])
    need((min(split), max(split)) == (17.0, 53.0), "repeated requests: Qwen, 17 to 53")
    return model_rows(out, KEYS)


# ----------------------------------------------------------------------------- main

def block_ipc26_planner_time() -> str:
    """The planner alone on IPC 2026: instances solved within each time."""
    h, rows = md_table("#### IPC 2026: instances that the planner alone solves within each time")
    need(h == ["within (s)", "1", "5", "10", "30", "60", "90", "120"], f"planner time: columns {h}")
    need(len(rows) == 1 and rows[0][0] == "instances solved", "planner time: one row")
    need(rows[0][-1] == "99", "planner time: 99 within 120 s")
    return " & ".join(["\\textbf{Instances solved}"] + [num(x) for x in rows[0][1:]]) + " \\\\\n"


def block_ipc26_val() -> str:
    """VAL on every plan that the IPC 2026 analysis counts as delivered."""
    h, rows = md_table("#### IPC 2026: VAL on the delivered plans (plans)")
    need(h == ["model", "arm", "delivered (paper)", "delivered on the 12 sets VAL reads",
               "VAL accepts", "VAL rejects", "VAL no verdict or time-out"], f"VAL: columns {h}")
    cells = {(BY_NAME[r[0]], r[1]): r for r in rows}
    need(len(cells) == len(IPC) * 3, "VAL: 18 rows")
    need(all(r[6] == "0" for r in rows), "VAL: a plan without a verdict; the table has no column")
    out = {}
    for k in IPC:
        out[k] = [" & ".join([name_cell(k, i == 0), arm] + [num(x) for x in cells[(k, arm)][2:6]])
                  + " \\\\" for i, arm in enumerate(("no tools", "plain", "steered"))]
    return grouped(out, IPC)


def blocks(src: Sources) -> dict:
    return {
        "fixture-domains": block_fixture_domains,
        "fixture-problems": block_fixture_problems,
        "fixture-plans": block_fixture_plans,
        "domains": block_domains,
        "models": lambda: block_models(src),
        "user-messages": block_user_messages,
        "totalcost-trials": block_totalcost_trials,
        "totalcost-all": block_totalcost_all,
        "rq1-counts-frontier": lambda: block_rq1_counts(src, FRONTIER),
        "rq1-counts-open": lambda: block_rq1_counts(src, OPEN),
        "versions-frontier": lambda: block_versions(src, FRONTIER),
        "versions-open": lambda: block_versions(src, OPEN),
        "ipc26-without-2048": lambda: block_ipc26_without_2048(src),
        "ipc26-petri": lambda: block_ipc26_petri(src),
        "rq2-classes": block_rq2_classes,
        "rq2-solve": block_rq2_solve,
        "rq2-solve-others": block_rq2_solve_others,
        "rq3-waived-arms": block_rq3_waived_arms,
        "rq3-waived-diff": block_rq3_waived_diff,
        "rq3-ends": block_rq3_ends,
        "rq3-first-state": block_rq3_first_state,
        "rq3-by-version": block_rq3_by_version,
        "simulate-by-length": block_simulate_by_length,
        "tokens-arms-frontier": lambda: block_tokens_arms(FRONTIER),
        "tokens-arms-open": lambda: block_tokens_arms(OPEN),
        "tokens-priced": block_tokens_priced,
        "ipc26-tokens": block_ipc26_tokens,
        "planbench-tokens-open": block_planbench_tokens_open,
        "called-not-right": block_called_not_right,
        "val-wrong": block_val_wrong,
        "val-agree": block_val_agree,
        "ipc26-planner-inputs": block_ipc26_planner_inputs,
        "ipc26-planner-claude": block_ipc26_planner_claude,
        "simulate-cap-groups": block_simulate_cap_groups,
        "simulate-cap-problems": block_simulate_cap_problems,
        "capital-bound": block_capital_bound,
        "repeated-requests": block_repeated_requests,
        "ipc26-planner-time": block_ipc26_planner_time,
        "ipc26-val": block_ipc26_val,
    }


def splice(tex: Path, made: dict[str, str]) -> list[str]:
    text = tex.read_text(encoding="utf-8")
    done = []
    for name, rows in made.items():
        pat = re.compile(r"(%% BEGIN GENERATED: " + re.escape(name) + r"\b[^\n]*\n)(.*?)"
                         r"(%% END GENERATED: " + re.escape(name) + r"\n)", re.S)
        hits = pat.findall(text)
        need(len(hits) <= 1, f"{tex.name}: {len(hits)} blocks named {name}")
        if hits:
            text = pat.sub(lambda m: m.group(1) + rows + m.group(3), text)
            done.append(name)
    tex.write_text(text, encoding="utf-8")
    return done


# Tables that already stand in another tex file are copied, never retyped. A block
#     %% BEGIN COPIED: <label> from <path>
#     %% END COPIED: <label>
# is filled with the float of <path> (relative to the repository) that holds
# \\label{<label>}. Comment lines are left out. The edits below are applied, each of which
# must match: "versions of the prompt" is the paper's word for the three user messages.
# The other edits put the headers and captions in the words of the 8-page paper (the cap,
# sequence of states, post hoc, the API server); the statement that the rows are not
# ranked stands once, in the opening paragraph of the supplement. After these edits the
# terms decided on 2026-12-15 are applied to the whole table (`paper_terms.agreed_terms`:
# validation, setting, accuracy and percentage, LLM), so the strings below keep the
# earlier words.
_NOT_RANKED = " Each model is its own corpus: the rows are not ranked\nagainst each other."
_TOOL_HEADS = [(r"""\multicolumn{2}{c}{\textbf{Delivered right (\%)}} & \textbf{Paired difference} &
\multicolumn{2}{c}{\textbf{Right tool (\%)}}""",
                r"""\multicolumn{2}{c}{\textbf{Right (\%)}} & \textbf{Paired difference} &
\multicolumn{2}{c}{\textbf{Task's tool (\%)}}"""),
               (r"""\textbf{no-tools} & \textbf{+tool} &
\textbf{+tool $-$ no-tools}""",
                r"""\textbf{no tools} & \textbf{tools} &
\textbf{tools $-$ no tools}""")]
COPY_EDITS = {
    "tab:prompts-full": [("the first of three wordings", "the first of three versions"),
                         ("the first wording only", "the first version only"),
                         # at \\footnotesize the table and its caption are taller than a page
                         ("\\footnotesize\n", "\\scriptsize\n"),
                         ("message of the tool arm,", "message of the arm with tools,"),
                         ("Plain arm:", "Plain message:"),
                         ("Steered arm:", "Steered message:"),
                         ("there are two tool arms:", "there are two arms with tools:"),
                         ("sends the tool-arm message of plan generation.",
                          "sends the plan-generation message of the arm with tools.")],
    "tab:tasks": [(r"""\textbf{Task} & \textbf{Graded correct iff (vs.\ deterministic oracle)} \\
\midrule
solve            & returned plan is certified valid (goal reached, all preconditions hold) \\
validate\_domain & VALID/INVALID verdict matches the oracle \\
validate\_problem & verdict matches the oracle \\
validate\_plan   & verdict matches the oracle \\
simulate         & full state trajectory equals the oracle's (canonical form; no partial credit) \\""",
                   r"""\textbf{Task} & \textbf{The answer is right when} \\
\midrule
solve            & the validator accepts the plan (the goal is reached and every precondition holds) \\
validate\_domain & the VALID or INVALID verdict matches the validator's \\
validate\_problem & the verdict matches the validator's \\
validate\_plan   & the verdict matches the validator's \\
simulate         & the sequence of states equals the simulator's in full (in a standard form; no partial credit) \\"""),
                  (r"""\caption{The five single-tool-use tasks and their strict success criteria. Each
task has a single relevant tool per instance, and its output is the answer key
(\emph{solve} selects the classical or numeric planner).}""",
                   r"""\caption{The five tasks and when an answer is right. Each task has one tool
that fits it (in plan generation, the classical or the numeric planner, whichever fits
the domain).}""")],
    "tab:frontier": _TOOL_HEADS + [
        (r"""\caption{GPT~6.2 Sol, Gemini~3.1 Pro, Claude Haiku~5.5 and Claude Sonnet~5.5 on the five
tasks (delivered final answers). Each model was run in two arms, without tools and with
the seven tools offered under the three versions of the prompt, on the same $4{,}560$ trials in
each arm: $300$ on \emph{solve}, $360$ on \emph{validate\_domain}, $600$ on
\emph{validate\_problem}, $3{,}000$ on \emph{validate\_plan} and $300$ on \emph{simulate}.
\emph{Delivered right}: share of an arm's trials whose final answer is right. \emph{Paired
difference}: tools minus no tools, paired on the trial, in points. \emph{Right tool,
called}: share of the tool-arm trials that called the task's tool, alone or with others.
\emph{Alone}: share that called the task's tool and no other. On \emph{solve}
the task's tool is the planner that fits the domain; a call to the other planner can also
return a valid plan, so on \emph{solve} the trials with a right tool result can outnumber the
trials that called the task's tool. \emph{Tool right, answer wrong}: the
tool-arm trials whose final answer is wrong, out of those in which a tool call returned
the right result, and that share in percent. Brackets are 95\% domain-cluster bootstrap
intervals. $\dagger$: the interval excludes zero, and the $p$-value of the exact sign-flip
test over the domains, Holm-adjusted across the five tasks of a model, is $0.05$ or more.
These rows were collected under conditions that differ from those of the open-weight
models: the four models were reached through one inference gateway, as live requests in
both arms; the temperature and the thinking setting are each provider's default; the
weights are hosted; and the output cap applies to the visible answer, an answer over it
being counted wrong. Each model is its own corpus: the rows are not ranked against each
other or against the open-weight models.}""",
         r"""\caption{GPT~6.2 Sol, Gemini~3.1 Pro, Claude Haiku~5.5 and Claude Sonnet~5.5 on the five
tasks. The final answer is graded. Each model answered the same $4{,}560$ trials in two
arms, without tools and with the seven tools offered, under the three versions of the
prompt: $300$ in plan generation, $360$ in domain checking, $600$ in problem checking,
$3{,}000$ in plan validation and $300$ in plan simulation. \emph{Right}: the share of an
arm's trials whose final answer is right. \emph{Paired difference}: tools minus no tools in
percentage points, paired on the trial. \emph{Task's tool, called}: the share of the trials
with tools that called the task's tool, alone or with others. \emph{Alone}: the share that
called the task's tool and no other. In plan generation the task's tool is the planner that
fits the domain. A call to the other planner can also return a valid plan, so there the
trials with a right tool result can outnumber the trials that called the task's tool.
\emph{Tool right, answer wrong}: of the trials with tools in which a tool call returned the
right result, those whose final answer is wrong, and that share in percent. Brackets are
95\% intervals from a bootstrap that resamples whole domains. $\dagger$: the interval
excludes zero, and the $p$-value of the exact sign-flip test over the domains, after Holm's
correction over the five tasks of a model, is $0.05$ or more. These models ran under
a configuration that differs from that of the open-weight models. They were reached through the API server, as live
requests in both arms. The temperature and the thinking setting are each provider's
default, and the models run at their providers. The cap applies to the visible answer, and
an answer over the cap is graded wrong.}""")],
    "tab:hosted-open": _TOOL_HEADS + [
        (r"""\caption{Open-weight models served by a host, on the five tasks (delivered final
answers). Each model was run in two arms, without tools and with the seven tools offered
under the three versions of the prompt, on the same $4{,}560$ trials in each arm as in
Table~\ref{tab:frontier}. \emph{Delivered right}, \emph{Paired difference} and \emph{Tool
right, answer wrong} are as in Table~\ref{tab:frontier}. \emph{Right tool, called}: share
of the tool-arm trials that called the task's tool, alone or with others; \emph{alone}:
share that called it and no other; both as in Table~\ref{tab:frontier}. Brackets
are 95\% domain-cluster bootstrap intervals. $\dagger$ is as in Table~\ref{tab:frontier}.
The models were reached through the same inference gateway, at these settings:
thinking off, temperature 0, a $16{,}384$-token
window, and an answer cap of $8{,}192$ tokens on \emph{solve} and $6{,}144$ on the other
tasks. The host does not state the build or the precision of the weights. Each model
is its own corpus: the rows are not ranked against each other or against the frontier
models.}""",
         r"""\caption{Open-weight models served by a host, on the five tasks. The final answer is
graded. Each model answered the same $4{,}560$ trials in two arms as in
Table~\ref{tab:frontier}, without tools and with the seven tools offered, under the three
versions of the prompt. \emph{Right}, \emph{Paired difference} and \emph{Tool right, answer
wrong} are as in Table~\ref{tab:frontier}. \emph{Task's tool, called}: the share of the
trials with tools that called the task's tool, alone or with others; \emph{alone}: the
share that called it and no other; both as in Table~\ref{tab:frontier}. Brackets are 95\%
intervals from a bootstrap that resamples whole domains. $\dagger$ is as in
Table~\ref{tab:frontier}. The models were reached through the same API server, with this
configuration: thinking off, temperature 0, a $16{,}384$-token window, and a cap of $8{,}192$
tokens in plan generation and $6{,}144$ in the other tasks. The host does not state the
build or the precision of the weights.}""")],
    "tab:verdict-errors": [(" Each\nmodel is its own corpus: the rows are not ranked against "
                            "each other.}", "}")],
    "tab:pb-frontier": [
        # "One setting only" is wider than the header it replaces
        ("\\setlength{\\tabcolsep}{3pt}\n", "\\setlength{\\tabcolsep}{2.6pt}\n"),
        (r"""\textbf{no-tools} & \textbf{+tool} &
\textbf{+tool $-$ no-tools} & \textbf{+tool / no-tools}""",
         r"""\textbf{no tools} & \textbf{tools} &
\textbf{tools $-$ no tools} & \textbf{tools / no tools}"""),
        (r"""\caption{PlanBench plan generation with the four frontier models and the hosted
open-weight models, tools against matched
no tools \citep{valmeekam2023planbench}. Cells are the percentage of the $600$ instances
of a domain whose delivered plan validates, with Wilson 95\% intervals, graded by the
benchmark's script using VAL \citep{howey2004val}. \emph{Paired difference}: tools minus
no tools, paired on the instance, in points, with a 95\% interval. \emph{One arm only}:
instances right with tools and wrong without, and the reverse. \emph{$p$ (Holm)}:
exact McNemar test, Holm-adjusted across the two domains of a model. $\dagger$: the
interval excludes zero and the adjusted $p$ is $0.05$ or more. \emph{Planner called}:
share of the tool-arm trials that called the planner. Each model ran at its single-task
settings, through the same gateway, and is its own corpus: the rows are not ranked
against each other.}""",
         r"""\caption{PlanBench plan generation, all ten models, with tools and without
\citep{valmeekam2023planbench}. Cells are the percentage of the $600$ instances of a domain
whose final answer holds a valid plan, with Wilson 95\% intervals, graded by the
benchmark's script, which checks the plan with VAL \citep{howey2004val}. \emph{Paired
difference}: tools minus no tools in percentage points, paired on the instance, with a
95\% interval. \emph{One arm only}: instances right with tools and wrong without, and the
reverse. \emph{$p$ (Holm)}: exact McNemar test, after Holm's correction over the two
domains of a model. $\dagger$: the interval excludes zero and the corrected $p$ is $0.05$
or more. \emph{Planner called}: the share of the trials with tools that called the planner.
Each model ran at its configuration of the five-task benchmark, through the same API server.}""")],
    # a full-width float, so that it shares a page with the tables around it
    "tab:ipc26-calls": [("\\begin{table}[t]", "\\begin{table*}[t]"),
                        ("\\end{table}", "\\end{table*}"),
                        ("The counts were made after the results were\nseen. Each model is "
                         "its own corpus: the rows are not ranked against each other.}",
                         "The counts are post hoc.}")],
    "tab:lost-traces": [
        (r"\textbf{trace differs} & \textbf{no readable trace}",
         r"\textbf{sequence differs} & \textbf{no readable sequence}"),
        (r"""\caption{How the lost traces ended on \emph{simulate}, tool arm, one row per model.
\emph{Tool right}: trials in which a tool call returned the right trace. \emph{Answer
wrong}: of those, the trials whose final answer is wrong, and that share in percent, as in
Tables~\ref{tab:frontier} and~\ref{tab:hosted-open}. The other columns split those trials by
how they ended. \emph{Over the cap}: the visible answer is over the output cap.
\emph{Trace differs}: a trace was read and differs from the reference. \emph{No readable
trace}: the grader read no trace in the answer. \emph{Cap or no room}: the response stopped
at the output cap, or the context window had no room left for it. No lost trace of any
model ended at the ten-turn limit. Each model is its own corpus: the rows are not
ranked against each other.}""",
         r"""\caption{How the lost sequences ended in plan simulation, in the arm with tools, one row
per model. \emph{Tool right}: trials in which a tool call returned the right sequence of
states. \emph{Answer wrong}: of those, the trials whose final answer is wrong, and that
share in percent, as in Tables~\ref{tab:frontier} and~\ref{tab:hosted-open}. The other
columns split those trials by how they ended. \emph{Over the cap}: the visible answer is
over the cap. \emph{Sequence differs}: a sequence was read and differs from the reference.
\emph{No readable sequence}: the grader read no sequence in the answer. \emph{Cap or no
room}: the response stopped at the cap, or the context window had no room left for it. No
lost sequence of any model ended at the limit of ten rounds.}""")],
    # 50 rows and a long caption: a little less space between the rows, to fit a page
    "tab:tokens": [("\\setlength{\\tabcolsep}{2.5pt}\n",
                    "\\setlength{\\tabcolsep}{2.5pt}\n\\renewcommand{\\arraystretch}{0.94}\n"),
                   (r"\textbf{+tool over no-tools (ratio)}", r"\textbf{tools over no tools (ratio)}"),
                   (r"\textbf{no-tools} & \textbf{+tool} & \textbf{all tokens}",
                    r"\textbf{no tools} & \textbf{tools} & \textbf{all tokens}"),
                   (r"\textbf{generated} & \textbf{no-tools} & \textbf{+tool}",
                    r"\textbf{generated} & \textbf{no tools} & \textbf{tools}"),
                   ("offered (post hoc,\ndescriptive).", "offered (post hoc)."),
                   ("the with-tools mean over the\nno-tools mean.",
                    "the mean with tools over the\nmean without tools."),
                   ("a run under that cap.", "a run under that limit."),
                   (" Each model is its own corpus:\nthe rows are not ranked against each other.}",
                    "}")],
    "tab:cap-frontier": [("on \\emph{solve} and $6{,}144$ on the other",
                          "in plan generation and $6{,}144$ in the other"),
                         (_NOT_RANKED + "}", "}")],
    "tab:cap-open": [("a limit of $8{,}192$ tokens on \\emph{solve} and $6{,}144$ on the other tasks",
                      "a cap of $8{,}192$ tokens in plan generation and $6{,}144$ in the other tasks"),
                     (_NOT_RANKED + "}", "}")],
    "tab:cap-planbench": [(" Each\nmodel is its own corpus: the rows are not ranked against "
                           "each other.}", "}")],
}


def float_with_label(path: Path, label: str) -> str:
    lines = path.read_text(encoding="utf-8").split("\n")
    hits = [i for i, line in enumerate(lines) if f"\\label{{{label}}}" in line]
    need(len(hits) == 1, f"{path.name}: {len(hits)} labels {label}")
    a = hits[0]
    while a >= 0 and not re.match(r"^\\begin\{(table|figure)\*?\}", lines[a]):
        a -= 1
    need(a >= 0, f"{path.name}: no float starts before {label}")
    b = hits[0]
    while b < len(lines) and not re.match(r"^\\end\{(table|figure)\*?\}", lines[b]):
        b += 1
    need(b < len(lines), f"{path.name}: no float ends after {label}")
    kept = [line for line in lines[a:b + 1] if not line.lstrip().startswith("%")]
    text = "\n".join(kept) + "\n"
    for old, new in COPY_EDITS.get(label, []):
        need(text.count(old) == 1, f"{label}: {old!r} occurs {text.count(old)} times")
        text = text.replace(old, new)
    need("wording" not in text, f"{label}: 'wording' is left")
    # the copied tables come from the legacy long text, which keeps the earlier words
    text = agreed_terms(text)
    for old in ("checking", " arm", "share"):
        need(old not in text, f"{label}: {old.strip()!r} is left after the terms were applied")
    return text


def copy_tables(tex: Path) -> list[str]:
    text = tex.read_text(encoding="utf-8")
    pat = re.compile(r"(%% BEGIN COPIED: (\S+) from (\S+)[^\n]*\n)(.*?)(%% END COPIED: \2\n)", re.S)
    done = []

    def fill(m):
        done.append(m.group(2))
        return m.group(1) + float_with_label(REPO / m.group(3), m.group(2)) + m.group(5)
    text = pat.sub(fill, text)
    tex.write_text(text, encoding="utf-8")
    return done


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hosted-logs", type=Path,
                    help="folder that holds analysis_2026-12-04_runB/hosted_runs.json and "
                         "analysis_2026-12-05_open_6/hosted_open_runs.json")
    ap.add_argument("--ipc-readout", type=Path, help="readout.json of the IPC 2026 analysis")
    ap.add_argument("--results", type=Path,
                    help="results folder; when given, the dates of the PlanBench and IPC "
                         "2026 runs are checked on the stored rows")
    ap.add_argument("--splice", type=Path, help="tex file whose marked blocks are replaced")
    ap.add_argument("--only", help="comma-separated block names")
    ap.add_argument("--list", action="store_true", help="print the block names and stop")
    ap.add_argument("--facts", action="store_true",
                    help="print the counts of the IPC 2026 readout that the text states")
    a = ap.parse_args(argv)
    src = Sources(a.hosted_logs, a.ipc_readout, a.results)
    table = blocks(src)
    if a.list:
        print("\n".join(table))
        return 0
    try:
        if a.facts:
            print(json.dumps({str(k): v for k, v in ipc26_facts(src)["memory"].items()},
                             indent=1))
            print(json.dumps({str(k): v for k, v in ipc26_facts(src)["fallback"].items()},
                             indent=1))
            return 0
        names = a.only.split(",") if a.only else list(table)
        for n in names:
            need(n in table, f"no block named {n}")
        made = {n: table[n]() for n in names}
    except Halt as e:
        print(f"HALT: {e}", file=sys.stderr)
        return 2
    if a.splice:
        try:
            copied = copy_tables(a.splice)
        except Halt as e:
            print(f"HALT: {e}", file=sys.stderr)
            return 2
        print(f"copied {len(copied)} tables into {a.splice}: " + ", ".join(copied))
        done = splice(a.splice, made)
        missing = [n for n in made if n not in done]
        print(f"spliced {len(done)} blocks into {a.splice}")
        if missing:
            print("no marker in the tex for: " + ", ".join(missing))
    else:
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        for n, rows in made.items():
            (OUT_DIR / f"{n}.tex").write_text(rows, encoding="utf-8")
        print(f"wrote {len(made)} files to {OUT_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
