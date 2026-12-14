#!/usr/bin/env python3
"""Builds the anonymous data archive of the paper's supplementary material.

    python tools/release/build_supplement_archive.py --sources SOURCES.json --out DIR

It writes `DIR/supplement_data/` and `DIR/supplement_data.zip`: the benchmark files, the
messages as sent, the tool list as offered, the settings of every run and one record per
trial with the paper's grade. The build halts when a count differs from the paper's
tables or from a frozen analysis output, and when the finished folder holds a string
that could identify the authors.

Nothing identifying is written into this file. The names of the folders that hold the
runs, the frozen analysis code and the tool checkout come from SOURCES.json, a local
file that is not committed. Every string that names the API server (its host, its URL,
the model identifiers it uses) is read at run time from the run manifests, masked in
everything written and searched for in the finished folder.

SOURCES.json (every path absolute):

  five_task_root        folder that holds the ten run folders of the five-task benchmark
  five_task_grades      list: per-trial grades exported from the frozen analyses
  five_task_tokens      list (optional): frozen token outputs, to check the token counts
  ipc26_root            folder with `<tag>_<arm>` folders of the IPC 2026 runs
  ipc26_code            checkout that holds the frozen analysis of the IPC 2026 runs
  ipc26_package_prefix  first characters of that analysis's package hash
  ipc26_readout         its output (readout.json)
  planbench_root        folder with one folder per model of the PlanBench runs
  planbench_frozen      list: frozen analysis outputs of the PlanBench runs
  tool_suite            checkout of the tool suite at the commit of the runs
  paper_tex             the paper's LaTeX source (for its Table 2)
  supplement_tex        optional: the supplement's LaTeX source (for the two full tables
                        of the five-task benchmark); default paper/supplement.tex
  domains               (optional) the benchmark files; default `domains/` of this repo

The frozen analysis of the IPC 2026 runs is imported unchanged and nothing is written
into its checkout. No network call is made. Standard library only.
"""
from __future__ import annotations

import argparse
import ast
import gzip
import hashlib
import importlib.util
import io
import json
import re
import shutil
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True          # an import must not write into another checkout

REPO = Path(__file__).resolve().parents[2]
ARCHIVE = "supplement_data"
ZIP_LIMIT = 100 * 2 ** 20               # the venue's limit on the supplementary file
ZIP_DATE = (2026, 12, 13, 0, 0, 0)

TASKS = ("solve", "validate_domain", "validate_problem", "validate_plan", "simulate")
TASK_TRIALS = {"solve": 300, "validate_domain": 360, "validate_problem": 600,
               "validate_plan": 3000, "simulate": 300}
VERSIONS = {11: 1, 12: 2, 13: 3}        # prompt variant in the rows -> version in the paper
ARM_WORDS = {"no-tools": "no tools", "tools": "tools", "tools-plain": "tools, plain message"}
TOOL_NAMES = ("classic_planner", "numeric_planner", "save_plan", "validate_domain",
              "validate_problem", "validate_plan", "get_state_transition")
# tools whose `verbose` parameter the harness hides from the model (pddl_eval/chat.py)
PINNED_VERBOSE = frozenset({"validate_domain", "validate_problem", "validate_plan",
                            "get_state_transition"})
TOOL_SERVERS = (("pddl-solver", "solver_server.py"), ("pddl-validator", "validator_server.py"))
# The paper does not name the validation library behind the validator and the simulator
# ("a validation library built on Unified Planning"), so its name is masked as well: in
# the tool descriptions and where a model's answer repeats it.
UNNAMED_LIBRARY = r"\b(?:pddl[-_])?pyval(?:idator)?\b"

# paper name, run letter, results folder, tag in folder names, last part of the model's
# identifier, slug of the trial files, parts of the identifier that are public (1: the
# name alone; 2: the maker and the name). The identifier itself is read from the runs.
MODELS = (
    ("GPT 6.2 Sol", "A", "hosted-gpt62sol", "gpt-6.2-sol", "gpt-6.2-sol", "gpt-6.2-sol", 1),
    ("Gemini 3.1 Pro", "C", "hosted-gemini31pro", "gemini-3.1-pro-preview",
     "gemini-3.1-pro-preview", "gemini-3.1-pro", 1),
    ("Claude Haiku 5.5", "D", "hosted-haiku55", "claude-haiku-5-5-hosted",
     "claude-haiku-5-5", "claude-haiku-5.5", 1),
    ("Claude Sonnet 5.5", "E", "hosted-sonnet55", "claude-sonnet-5-5-hosted",
     "claude-sonnet-5-5", "claude-sonnet-5.5", 1),
    ("Qwen3.6-35B", "B", "hosted-qwen36", "qwen3.6-35b-a3b-hosted",
     "qwen3.6-35b-a3b", "qwen3.6-35b", 2),
    ("Qwen3.5-35B", "I", "hosted-qwen35-35b", "qwen3.5-35b-a3b-hosted",
     "qwen3.5-35b-a3b", "qwen3.5-35b", 2),
    ("Qwen3.5-122B", "J", "hosted-qwen35-122b", "qwen3.5-122b-a10b-hosted",
     "qwen3.5-122b-a10b", "qwen3.5-122b", 2),
    ("Qwen3.5-397B", "K", "hosted-qwen35-397b", "qwen3-5-397b-a17b-hosted",
     "qwen3-5-397b-a17b", "qwen3.5-397b", 2),
    ("Qwen3.6-27B", "H", "hosted-qwen36-27b", "qwen3.6-27b-hosted",
     "qwen3.6-27b", "qwen3.6-27b", 2),
    ("Nemotron-3-Nano-30B", "N", "hosted-nemotron3-nano", "nemotron-3-nano-30b-a3b-hosted",
     "nemotron-3-nano-30b-a3b", "nemotron-3-nano-30b", 2),
)
BY_ID: dict = {}        # public identifier -> row of MODELS; filled from the runs
BY_ID_NAME: dict = {}   # paper name -> public identifier


def register_identifiers(server_ids: dict) -> None:
    """`server_ids`: paper name -> the model's identifier at the API server. The public
    identifier is its last one or two parts; the routing prefix in front is dropped."""
    BY_ID.clear()
    BY_ID_NAME.clear()
    for m in MODELS:
        parts = server_ids[m[0]].split("/")
        need(parts[-1] == m[4] and len(parts) >= m[6],
             f"{m[0]}: the run's model identifier is not the expected one")
        ident = "/".join(parts[-m[6]:])
        BY_ID[ident] = m
        BY_ID_NAME[m[0]] = ident
IPC_SHORT = {"GPT": "GPT 6.2 Sol", "Sonnet": "Claude Sonnet 5.5", "Haiku": "Claude Haiku 5.5"}
PLANBENCH_DOMAINS = {"blocksworld": "Blocksworld", "blocksworld_3": "Blocksworld",
                     "mystery_blocksworld": "Mystery Blocksworld",
                     "mystery_blocksworld_3": "Mystery Blocksworld"}
PLANBENCH_CELLS = {("Blocksworld", "no-tools"): "clean NT", ("Blocksworld", "tools"): "clean WT",
                   ("Mystery Blocksworld", "no-tools"): "mystery NT",
                   ("Mystery Blocksworld", "tools"): "mystery WT"}

FIVE_TASK_KEYS = ("benchmark", "model", "arm", "task", "domain", "kind", "problem", "plan",
                  "expected", "prompt_version", "right", "outcome", "stop", "answer",
                  "answer_over_cap", "tool_calls", "rounds", "tokens", "date")
IPC_KEYS = ("benchmark", "model", "arm", "task", "set", "instance", "file",
            "planner_alone_solved", "prompt_version", "right", "planner_plan_valid", "outcome",
            "stop", "answer", "answer_over_cap", "tool_calls", "rounds", "tokens", "date")
PLANBENCH_KEYS = ("benchmark", "model", "arm", "task", "domain", "config", "instance_id",
                  "right", "outcome", "stop", "answer", "answer_over_cap", "tool_calls",
                  "rounds", "tokens", "date")
RECORD_KEYS = {"five_task": FIVE_TASK_KEYS, "ipc2026": IPC_KEYS, "planbench": PLANBENCH_KEYS}
TOKEN_KEYS = ("input", "thinking", "answer")
# how a trial ended, as the rows say it -> as the records say it
OUTCOMES = {"answer": "answer", "loop_exhausted": "loop_exhausted", "no_room": "no_room",
            "overflow": "overflow", "refusal": "refusal", "pause_turn": "unknown_stop",
            "unknown_stop": "unknown_stop", "no_answer_gateway": "no_answer"}
DOCUMENTED_OUTCOMES = ("answer", "loop_exhausted", "no_room", "overflow")

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")


class Halt(Exception):
    pass


def need(cond, what: str) -> None:
    if not cond:
        raise Halt(what)


def read_json(path: Path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def read_jsonl(path: Path) -> list:
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


# ------------------------------------------------------------------ masking
def _walk_strings(obj, keys: tuple[str, ...], out: set) -> None:
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in keys and isinstance(v, str) and v:
                out.add(v)
            elif k in keys and isinstance(v, list):
                out.update(x for x in v if isinstance(x, str) and x)
            else:
                _walk_strings(v, keys, out)
    elif isinstance(obj, list):
        for v in obj:
            _walk_strings(v, keys, out)


class Secrets:
    """Strings that name the API server, collected from the runs at run time."""
    URL_KEYS = ("base_url",)
    HOST_KEYS = ("gateway_host", "request_host")
    MODEL_KEYS = ("gateway_model", "model_requested", "model_ids_returned", "model_returned")

    def __init__(self):
        self.urls: set[str] = set()
        self.hosts: set[str] = set()
        self.model_ids: set[str] = set()

    def feed(self, obj) -> None:
        _walk_strings(obj, self.URL_KEYS, self.urls)
        _walk_strings(obj, self.HOST_KEYS, self.hosts)
        _walk_strings(obj, self.MODEL_KEYS, self.model_ids)

    def host_domains(self) -> set[str]:
        """The registrable part of each host (its last two labels)."""
        return {".".join(h.split(".")[-2:]) for h in self.hosts if h.count(".") >= 1}

    def host_labels(self) -> set[str]:
        """The organisation label of each host (the label before the top-level one)."""
        return {h.split(".")[-2] for h in self.hosts if h.count(".") >= 1}


def public_id(server_id: str) -> str | None:
    """The public identifier inside an identifier of the API server, which is the public
    one with a routing prefix in front."""
    for ident in sorted(BY_ID, key=len, reverse=True):
        if server_id == ident or server_id.endswith("/" + ident):
            return ident
    return None


def make_masker(citation_ids=(), urls=(), hosts=(), model_ids=(), users=(), extra_paths=()):
    """One function for every string that is written. In order: the citation of the
    earlier paper, the API server's model identifiers, its URLs and hosts, local paths,
    the name of the tool suite."""
    rules: list[tuple[re.Pattern, object]] = []
    for cid in sorted(set(citation_ids), key=len, reverse=True):
        rules.append((re.compile(r"(?:arxiv\s*:\s*)?" + re.escape(cid) + r"(?:v\d+)?", re.I),
                      "[citation]"))
    for mid in sorted(set(model_ids), key=len, reverse=True):
        pub = public_id(mid)
        if pub != mid:
            rules.append((re.compile(re.escape(mid), re.I), pub or "[model identifier]"))
    for url in sorted(set(urls), key=len, reverse=True):
        rules.append((re.compile(re.escape(url.rstrip("/")) + r"[^\s\"'`<>)\]]*", re.I),
                      "[API server]"))
    for host in sorted(set(hosts), key=len, reverse=True):
        rules.append((re.compile(r"(?:https?://)?" + re.escape(host) + r"[^\s\"'`<>)\]]*",
                                 re.I), "[API server]"))
    tail = r"(?:/[^\s\"'`<>()\[\]{},;]*)?"
    for p in sorted({str(x).rstrip("/") for x in extra_paths if str(x).strip("/")},
                    key=len, reverse=True):
        rules.append((re.compile(re.escape(p) + tail), "[local path]"))
    for user in sorted(set(users), key=len, reverse=True):
        rules.append((re.compile(r"(?:/private)?/(?:Users|home)/" + re.escape(user) + tail,
                                 re.I), "[local path]"))
    rules.append((re.compile(r"pddl[-_ ]copilot", re.I), "[tool suite]"))
    rules.append((re.compile(UNNAMED_LIBRARY, re.I), "[validation library]"))

    def mask(text):
        if not isinstance(text, str) or not text:
            return text
        for pat, rep in rules:
            text = pat.sub(rep, text)
        return text
    return mask


def mask_all(obj, mask):
    if isinstance(obj, str):
        return mask(obj)
    if isinstance(obj, dict):
        return {mask(k) if isinstance(k, str) else k: mask_all(v, mask) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [mask_all(v, mask) for v in obj]
    return obj


# ------------------------------------------------------------------ records
def tool_error(result) -> bool:
    """A tool result that is an error: the text the harness writes when a call fails, or
    a JSON object whose `error` field is true (the rule of the IPC 2026 analysis)."""
    if isinstance(result, str) and result.startswith(("Tool error", "Error executing tool")):
        return True
    try:
        data = json.loads(result) if isinstance(result, str) else result
    except ValueError:
        return False
    return isinstance(data, dict) and bool(data.get("error"))


def calls_of(row_calls, meta_calls) -> list[dict]:
    """The tool calls of a trial in order: the name the model called and whether the
    tool answered with an error. No arguments and no result."""
    row_calls, meta_calls = row_calls or [], meta_calls or []
    if row_calls and meta_calls:
        need(len(row_calls) == len(meta_calls), "tool calls differ between a row and its "
             "per-request record")
    out = []
    for i in range(max(len(row_calls), len(meta_calls))):
        rc = row_calls[i] if i < len(row_calls) else None
        mc = meta_calls[i] if i < len(meta_calls) else None
        name = (rc or mc).get("name")
        err = bool(mc and mc.get("is_error")) or bool(rc and tool_error(rc.get("result")))
        out.append({"tool": name if isinstance(name, str) else str(name), "error": err})
    return out


def sent_tokens(turns) -> dict:
    """Tokens of a trial as `tools/reanalysis/hosted_token_consumption.py` counts them
    (`read_arm`): summed over the requests that were sent; a request that was not sent
    has no usage record and counts as zero."""
    req = inp = out = think = 0
    first = None
    for t in turns or []:
        when = t.get("requested_at_utc")
        if isinstance(when, str) and (first is None or when < first):
            first = when
        u = t.get("usage")
        if not u:
            continue
        req += 1
        inp += int(u.get("input_tokens") or u.get("prompt_tokens") or 0)
        out += int(u.get("output_tokens") or u.get("completion_tokens") or 0)
        think += int(t.get("reasoning_tokens") or 0)
    need(think <= out, "thinking tokens exceed output tokens in a trial")
    return {"requests": req, "input": inp, "thinking": think, "answer": out - think,
            "first": first}


def check_record(rec: dict) -> None:
    """The schema of one trial record."""
    keys = RECORD_KEYS.get(rec.get("benchmark"))
    need(keys is not None and tuple(rec) == keys, f"record keys: {list(rec)}")
    need(isinstance(rec["right"], bool), "`right` is true or false")
    need(isinstance(rec["answer"], str), "`answer` is text")
    need(rec["answer_over_cap"] in (True, False, None), "`answer_over_cap`")
    need(rec["arm"] in ARM_WORDS.values(), f"arm {rec['arm']!r}")
    need(rec["outcome"] in DOCUMENTED_OUTCOMES, f"an outcome the README does not "
         f"define: {rec['outcome']!r}")
    need(not (rec["right"] and rec["answer_over_cap"] is True), "right and over the cap")
    need(not (rec["right"] and not rec["answer"].strip()), "right without an answer")
    need(isinstance(rec["tool_calls"], list)
         and all(tuple(c) == ("tool", "error") and isinstance(c["tool"], str)
                 and isinstance(c["error"], bool) for c in rec["tool_calls"]), "`tool_calls`")
    need(rec["arm"] != "no tools" or not rec["tool_calls"], "a tool call without tools")
    need(isinstance(rec["rounds"], int) and rec["rounds"] >= 0, "`rounds`")
    need(tuple(rec["tokens"]) == TOKEN_KEYS
         and all(isinstance(v, int) and v >= 0 for v in rec["tokens"].values()), "`tokens`")
    need(isinstance(rec["date"], str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", rec["date"]),
         "`date` is a day")
    if rec["benchmark"] != "planbench":
        need(rec["prompt_version"] in (1, 2, 3), "`prompt_version`")
    if rec["benchmark"] == "ipc2026":
        need((rec["planner_plan_valid"] is None) == (rec["arm"] == "no tools"),
             "`planner_plan_valid` is given in the arms with tools only")


class Writer:
    """Writes the archive's files; every string goes through the masking function."""

    def __init__(self, root: Path, mask):
        self.root, self.mask = root, mask
        self.changed = Counter()        # strings the masking changed, per file

    def _m(self, obj, rel: str):
        out = mask_all(obj, self.mask)
        if out != obj:
            self.changed[rel] += 1
        return out

    def text(self, rel: str, text: str) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(self._m(text, rel), encoding="utf-8")

    def json(self, rel: str, obj) -> None:
        self.text(rel, json.dumps(self._m(obj, rel), indent=1, ensure_ascii=False) + "\n")

    def trials(self, rel: str, records: list[dict]) -> None:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        buf = io.BytesIO()
        with gzip.GzipFile(filename="", mode="wb", fileobj=buf, mtime=0) as gz:
            for rec in records:
                rec = self._m(rec, rel)
                check_record(rec)
                gz.write((json.dumps(rec, ensure_ascii=False) + "\n").encode("utf-8"))
        path.write_bytes(buf.getvalue())


# ------------------------------------------------------------------ the paper's tables
def table_rates(tex: str) -> dict:
    """The two full tables of the supplement (`tab:frontier`, `tab:hosted-open`):
    (model, task) -> (none, tools) as printed.

    Until 2026-12-14 the paper printed these shares in its Table 1. It now draws them
    (Figure 2, `tools/reanalysis/hosted_paper_figures.py`), and the figure and these two
    tables are set from the same rows, so the check reads the rows where they are printed.
    """
    if str(REPO) not in sys.path:
        sys.path.insert(0, str(REPO))
    from tools.reanalysis import hosted_compact_table_tex as CT   # standard library only
    out = {}
    try:
        for label, n in CT.GROUPS:
            rows = [CT.parse_row(l) for l in CT.table_rows(tex, label)]
            for m in CT.models(rows, n, label):
                name = m["name"].replace("~", " ")
                need(name in {x[0] for x in MODELS}, f"the full tables name a model not run: {name}")
                for task, r in zip(TASKS, m["cells"]):
                    out[(name, task)] = (r["no_tools"], r["tools"])
    except SystemExit as exc:
        need(False, f"the full tables of the supplement cannot be read: {exc}")
    need(len(out) == 50, f"the full tables: {len(out)} of 50 cells read")
    return out


def table_ipc26(tex: str) -> dict:
    """Table 2 (`tab:ipc26`): model -> delivered (no tools, plain, steered), planner plan
    valid (plain, steered), not delivered (plain, steered)."""
    end = tex.index("\\label{tab:ipc26}")
    start = tex.rindex("\\begin{table", 0, end)
    i = tex.index("\\begin{tabular}", start)
    j = tex.index("\\end{tabular}", i)
    out = {}
    for line in tex[i:j].split("\n"):
        cells = [c.strip() for c in line.split("&")]
        name = IPC_SHORT.get(cells[0], cells[0])
        if name not in {m[0] for m in MODELS} or len(cells) != 12:
            continue
        def num(c):
            m = re.match(r"\$(\d+)\$", c)
            need(m is not None, f"Table 2, row {name}: cell {c!r}")
            return int(m.group(1))
        out[name] = {"delivered": {"no-tools": num(cells[1]), "tools-plain": num(cells[2]),
                                   "tools": num(cells[3])},
                     "planner": {"tools-plain": num(cells[8]), "tools": num(cells[9])},
                     "lost": {"tools-plain": num(cells[10]), "tools": num(cells[11])}}
    need(len(out) == 6, f"Table 2: {len(out)} of 6 rows read")
    return out


# ------------------------------------------------------------------ the five-task benchmark
def load_grades(paths) -> dict:
    """run letter -> arm -> {(task, domain, problem, plan label, variant): right}."""
    out = {}
    for p in paths:
        for letter, arms in read_json(p).items():
            need(letter not in out, f"run {letter} is in two grade files")
            out[letter] = {arm: {(k[0], k[1], k[2], k[3], int(k[4])): bool(v) for k, v in pairs}
                           for arm, pairs in arms.items()}
    return out


def expected_of(task: str, problem: str, label: str) -> str | None:
    if task == "validate_domain":
        return "invalid" if problem == "domain_neg" else "valid"
    if task == "validate_problem":
        return "invalid" if problem.startswith("n") else "valid"
    if task == "validate_plan":
        return "invalid" if label.startswith("b") else "valid"
    return None


def five_task_arm(folder: Path, model: str, arm: str, grades: dict, kinds: dict) -> list[dict]:
    rows = {tuple(r["key"]): r["result"] for r in read_jsonl(folder / "trials.jsonl")}
    metas = read_jsonl(folder / "trial_meta.jsonl")
    need(len(rows) == len(metas) == len(grades) == sum(TASK_TRIALS.values()),
         f"{folder.name}: {len(rows)} rows, {len(metas)} per-request records, "
         f"{len(grades)} grades")
    out, seen = [], set()
    for m in metas:
        key = tuple(m["key"])
        need(key not in seen and key in rows, f"{folder.name}: a trial twice or without a row")
        seen.add(key)
        res = rows[key]
        label = res.get("plan_label") or ""
        gk = (res["task"], res["domain_name"], res["problem_name"], res.get("plan_label"),
              int(res["prompt_variant"]))
        need(gk in grades, f"{folder.name}: a trial has no grade: {gk}")
        answer = res["response"]
        if m["storage_cut"]:                     # the row holds the first part only
            full = m.get("full_answer_if_cut")
            need(isinstance(full, str) and full.startswith(answer),
                 f"{folder.name}: a cut answer without its full text")
            answer = full
        else:
            need(not res["response_truncated_by_storage"] and len(answer) == m["answer_chars"],
                 f"{folder.name}: the stored answer is not the whole answer")
        tok = sent_tokens(m["turns"])
        over = m["over_visible_cap"]
        need(not (grades[gk] and over is True), f"{folder.name}: right and over the cap")
        out.append({
            "benchmark": "five_task", "model": model, "arm": ARM_WORDS[arm],
            "task": res["task"], "domain": res["domain_name"],
            "kind": kinds[res["domain_name"]], "problem": res["problem_name"],
            "plan": label or None,
            "expected": expected_of(res["task"], res["problem_name"], label),
            "prompt_version": VERSIONS[int(res["prompt_variant"])],
            "right": grades[gk], "outcome": OUTCOMES[m["outcome"]],
            "stop": res.get("done_reason"),
            "answer": answer, "answer_over_cap": over,
            "tool_calls": calls_of(res["tool_calls"], m.get("tool_results")),
            "rounds": tok["requests"],
            "tokens": {k: tok[k] for k in TOKEN_KEYS},
            "date": (tok["first"] or m["written_at_utc"])[:10]})
    per_task = Counter(r["task"] for r in out)
    need(dict(per_task) == TASK_TRIALS, f"{folder.name}: trials per task {dict(per_task)}")
    return out


def check_five_task(counts: dict, paper: dict) -> list[str]:
    """Every cell of the two full tables: the share of right answers from the exported records."""
    diffs = []
    for name, *_ in MODELS:
        for task in TASKS:
            got = tuple(f"{100 * counts[(name, task, arm)][1] / counts[(name, task, arm)][0]:.1f}"
                        for arm in ("no-tools", "tools"))
            if got != paper[(name, task)]:
                diffs.append(f"{name} {task}: records {got}, full tables {paper[(name, task)]}")
    return diffs


def check_tokens(means: dict, paths) -> tuple[int, list[str]]:
    """The exported token counts against the frozen token outputs, where given."""
    cells, diffs = 0, []
    by_letter = {m[1]: m[0] for m in MODELS}
    for p in paths:
        for run in read_json(p):
            name = by_letter.get(run["run"])
            if name is None:
                continue
            for task in TASKS:
                for arm in ("no-tools", "tools"):
                    want, got = run["tasks"][task]["arms"][arm], means[(name, task, arm)]
                    cells += 1
                    for f in ("requests", "input", "thinking", "answer"):
                        if abs(want[f] - got[f]) > 1e-6:
                            diffs.append(f"{name} {task} {arm} {f}: {got[f]} vs {want[f]}")
    return cells, diffs


# ------------------------------------------------------------------ IPC 2026
def import_frozen(code: Path, rel: str, name: str):
    path = Path(code) / rel
    need(path.is_file(), f"the frozen analysis is not at {rel} of the given checkout")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def ipc26_export(src: dict, secrets: Secrets):
    """(records per (model, arm), counts) from the frozen analysis's own loader."""
    A = import_frozen(Path(src["ipc26_code"]), "tools/reanalysis/ipc26_numeric.py",
                      "frozen_ipc26_numeric")
    need(A.package_sha256().startswith(src["ipc26_package_prefix"]),
         "the IPC 2026 analysis is not the frozen package")
    instances = A.load_corpus_manifest()
    A.check_constants(instances)
    root = Path(src["ipc26_root"])
    records, counts, manifests = {}, {}, {}
    for model_id, tag, server_id, *_ in A.MODELS:
        need(model_id in BY_ID, f"IPC 2026: unknown model {model_id}")
        name = BY_ID[model_id][0]
        try:
            mans = A.check_setup(root, model_id, tag, server_id)
            cells = {arm: A.read_cell(root / f"{tag}_{arm}", model_id, arm, instances,
                                      mans[arm]["amendment_applied"]["rows_before"],
                                      mans[arm]["amendment2_applied"]["rows_before"])[0]
                     for arm in A.ARMS}
        except A.Fault as exc:
            raise Halt(f"IPC 2026, {name}: the frozen loader refuses the run: {exc}")
        for arm in A.ARMS:
            folder = root / f"{tag}_{arm}"
            secrets.feed(mans[arm])
            manifests[(name, arm)] = mans[arm]
            raw = {r["instance"]: r for r in read_jsonl(folder / "trials.jsonl")}
            metas = {m["instance"]: m for m in read_jsonl(folder / "trial_meta.jsonl")}
            out = []
            for inst in sorted(cells[arm]):
                row, res, m = cells[arm][inst], raw[inst]["result"], metas[inst]
                answer = res.get("response") or ""
                if m["storage_cut"]:
                    full = m.get("full_answer_if_cut")
                    need(isinstance(full, str) and full.startswith(answer),
                         f"{folder.name}: a cut answer without its full text")
                    answer = full
                tok = sent_tokens(m["turns"])
                tool_arm = arm != "no-tools"
                out.append({
                    "benchmark": "ipc2026", "model": name, "arm": ARM_WORDS[arm],
                    "task": "solve", "set": row.set, "instance": inst,
                    "file": m["instance_file"],
                    "planner_alone_solved": bool(instances[inst]["solved"]),
                    "prompt_version": VERSIONS[int(res["prompt_variant"])],
                    "right": bool(row.delivered),
                    "planner_plan_valid": bool(row.tool_grade) if tool_arm else None,
                    "outcome": OUTCOMES[row.outcome], "stop": res.get("done_reason"),
                    "answer": answer, "answer_over_cap": row.over_cap,
                    "tool_calls": calls_of(res.get("tool_calls"), m.get("tool_results")),
                    "rounds": tok["requests"], "tokens": {k: tok[k] for k in TOKEN_KEYS},
                    "date": (tok["first"] or m["written_at_utc"])[:10]})
            need(len(out) == 260, f"{folder.name}: {len(out)} trials")
            records[(name, arm)] = out
            counts[(name, arm)] = {
                "delivered": sum(r["right"] for r in out),
                "planner": sum(bool(r["planner_plan_valid"]) for r in out) if tool_arm else None,
                "lost": sum(bool(r["planner_plan_valid"]) and not r["right"] for r in out)
                if tool_arm else None,
                # the grade the harness stored; in an arm with tools it is the planner's
                "stored_differs": sum(
                    bool(raw[r["instance"]]["result"]["success"])
                    != bool(r["planner_plan_valid"] if tool_arm else r["right"]) for r in out)}
    return records, counts, manifests


def check_ipc26(counts: dict, readout: dict, paper: dict) -> list[str]:
    diffs = []
    seen = set()
    for m in readout["models"]:
        name = BY_ID[m["model"]][0]
        need(m["status"] == "read", f"IPC 2026 readout: {name} was not read")
        seen.add(name)
        for arm, cell in m["arms"].items():
            got = counts[(name, arm)]
            if got["delivered"] != cell["delivered"]["k"]:
                diffs.append(f"{name} {arm}: delivered {got['delivered']}, readout "
                             f"{cell['delivered']['k']}")
            if arm != "no-tools" and got["planner"] != cell["tool_grade"]["k"]:
                diffs.append(f"{name} {arm}: planner plan valid {got['planner']}, readout "
                             f"{cell['tool_grade']['k']}")
    need(seen == set(paper) == {n for n, _ in counts}, "IPC 2026: the models of the readout, "
         "of Table 2 and of the records are not the same six")
    for name, row in paper.items():
        for arm, want in row["delivered"].items():
            if counts[(name, arm)]["delivered"] != want:
                diffs.append(f"{name} {arm}: delivered {counts[(name, arm)]['delivered']}, "
                             f"Table 2 {want}")
        for what in ("planner", "lost"):
            for arm, want in row[what].items():
                if counts[(name, arm)][what] != want:
                    diffs.append(f"{name} {arm}: {what} {counts[(name, arm)][what]}, "
                                 f"Table 2 {want}")
    return diffs


# ------------------------------------------------------------------ PlanBench
def planbench_export(src: dict, secrets: Secrets):
    frozen = {}
    for p in src["planbench_frozen"]:
        for m in read_json(p)["models"]:
            if m.get("status") != "analysed" or m["model"] not in BY_ID:
                continue
            cells = {k: (v["correct"], v["n"]) for k, v in m["confirmatory"]["cells"].items()}
            rec = {"cells": cells, "visible_cap_rule": m["visible_cap_rule"]}
            need(frozen.get(m["model"], rec) == rec, f"two frozen PlanBench outputs disagree "
                 f"on {m['model']}")
            frozen[m["model"]] = rec
    need(set(frozen) == set(BY_ID), f"PlanBench: frozen outputs for {len(frozen)} of 10 models")
    root = Path(src["planbench_root"])
    records, counts, manifests = {}, {}, {}
    for name, _letter, _folder, tag, *_ in MODELS:
        ident = BY_ID_NAME[name]
        for arm in ("no-tools", "tools"):
            folder = root / tag / f"{tag}_{arm}"
            man = read_json(folder / "run_manifest.json")
            secrets.feed(man)
            manifests[(name, arm)] = man
            engine = man["engine"]                 # names the graded files; never written
            rows = read_jsonl(folder / "trials.jsonl")
            side = {}
            for x in read_jsonl(folder / "sidelog.jsonl"):
                side[(x["config"], x["instance_id"])] = x       # the last record counts
            grades = {}
            for cfg in PLANBENCH_DOMAINS:
                data = read_json(root / tag / "graded" / cfg / engine
                                 / "task_1_plan_generation.json")
                for inst in data["instances"]:
                    grades[(cfg, inst["instance_id"])] = inst
            need(len(rows) == len(side) == len(grades) == 1200
                 and {(r["config"], r["instance_id"]) for r in rows} == set(grades) == set(side),
                 f"PlanBench {folder.name}: rows, side records and grades are not one "
                 "per trial")
            out = []
            for r in sorted(rows, key=lambda r: (r["config"], r["instance_id"])):
                k = (r["config"], r["instance_id"])
                need(r["arm"] == arm and r["engine"] == engine, f"{folder.name}: a foreign row")
                g, s = grades[k], side[k]
                need(g["llm_raw_response"] == r["answer"].strip(),
                     f"{folder.name}: a graded answer is not the row's answer")
                over = r["over_visible_cap"]
                right = g.get("llm_correct") is True and bool(r["answer"].strip())
                if frozen[ident]["visible_cap_rule"] and over is True:
                    right = False                  # the registered rule: over the cap is wrong
                tok = sent_tokens(s["turns"])
                # the row also counts a request that was measured and not sent (no room
                # left in the window); the records count the requests that were sent
                unsent = r["outcome"] == "no_room"
                need((tok["thinking"], tok["answer"] + tok["thinking"])
                     == (r["reasoning_tokens"], r["out_tok"])
                     and (tok["requests"], tok["input"]) == (r["n_turns"], r["in_tok"]
                                                             ) if not unsent else
                     (tok["requests"] == r["n_turns"] - r["no_room_turns"]
                      and tok["input"] <= r["in_tok"]),
                     f"{folder.name}: the row's tokens are not its requests'")
                out.append({
                    "benchmark": "planbench", "model": name, "arm": ARM_WORDS[arm],
                    "task": "solve", "domain": PLANBENCH_DOMAINS[r["config"]],
                    "config": r["config"], "instance_id": r["instance_id"],
                    "right": right, "outcome": OUTCOMES[r["outcome"]],
                    "stop": s.get("done_reason"),
                    "answer": r["answer"], "answer_over_cap": over,
                    "tool_calls": calls_of(s.get("tool_calls"), s.get("tool_results")),
                    "rounds": tok["requests"], "tokens": {k2: tok[k2] for k2 in TOKEN_KEYS},
                    "date": (r.get("first_request_at_utc") or r["written_at_utc"])[:10]})
                need([c["tool"] for c in out[-1]["tool_calls"]] == list(r["tool_names"]),
                     f"{folder.name}: tool names differ between the row and the side record")
            records[(name, arm)] = out
            for dom in ("Blocksworld", "Mystery Blocksworld"):
                sub = [x for x in out if x["domain"] == dom]
                counts[(name, dom, arm)] = (sum(x["right"] for x in sub), len(sub))
    diffs = []
    for name, *_ in MODELS:
        ident = BY_ID_NAME[name]
        for (dom, arm), cell in PLANBENCH_CELLS.items():
            if counts[(name, dom, arm)] != frozen[ident]["cells"][cell]:
                diffs.append(f"{name} {dom} {arm}: records {counts[(name, dom, arm)]}, frozen "
                             f"output {frozen[ident]['cells'][cell]}")
    return records, counts, manifests, diffs


# ------------------------------------------------------------------ messages and tools
def planbench_texts() -> dict:
    """The system texts of the PlanBench runner, read without importing it."""
    tree = ast.parse((REPO / "planbench" / "engine.py").read_text(encoding="utf-8"))
    want = ("_PB_POLICY_TOOLS", "_PB_POLICY_NOTOOLS", "_PB_SHARED_T1_FORMAT")
    out = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id in want):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    need(len(out) == 3, "the PlanBench system texts were not found")
    return {"no-tools": out["_PB_POLICY_NOTOOLS"] + out["_PB_SHARED_T1_FORMAT"],
            "tools": out["_PB_POLICY_TOOLS"] + out["_PB_SHARED_T1_FORMAT"]}


def messages():
    """The messages as sent, from the harness's own texts."""
    sys.path.insert(0, str(REPO))
    from pddl_eval import control_prompts as C
    from pddl_eval import prompts as P
    no_tools = {t: (C.NO_TOOLS_SYSTEM_CONTROL["format-stated"][t] if t in C.CONTROL_TASKS
                    else P.WITHOUT_TOOLS_SYSTEM_BY_TASK[t]) for t in TASKS}
    steered = {t: P.WITH_TOOLS_SYSTEM_BY_TASK[t] for t in TASKS}
    plain = {t: P.WITH_TOOLS_SYSTEM_NEUTRAL_BY_TASK[t] for t in TASKS}
    user = {t: {str(VERSIONS[v]): P.PROMPT_TEMPLATES[t][v].format(
        domain="{domain}", problem="{problem}", plan="{plan}") for v in VERSIONS}
        for t in TASKS}
    for t in TASKS:                # the tool arm of these runs uses no override of the user text
        need(not set(VERSIONS) & set(P.PROMPT_TEMPLATES_TOOLS_OVERRIDE.get(t, {})),
             "a user message of the tool arm differs from the arm without tools")
    cites = set(re.findall(r"arXiv:\s*(\d{4}\.\d{4,5})", " ".join(steered.values())))
    return {"no-tools": no_tools, "tools": steered, "tools-plain": plain, "user": user,
            "planbench": planbench_texts()}, cites


def check_messages(msg: dict, five: dict, ipc: dict, pb: dict) -> int:
    """Every system text against the digest that each run's manifest holds."""
    n = 0
    for (name, arm), man in five.items():
        for t in TASKS:
            need(sha256_text(msg[arm][t]) == man["system_sha256"][t],
                 f"five-task {name} {arm} {t}: the system text is not the run's")
            n += 1
    for (name, arm), man in ipc.items():
        need(sha256_text(msg[arm]["solve"]) == man["system_sha256"]["solve"],
             f"IPC 2026 {name} {arm}: the system text is not the run's")
        n += 1
    for (name, arm), man in pb.items():
        need(sha256_text(msg["planbench"][arm]) == man["system_sha256"][arm],
             f"PlanBench {name} {arm}: the system text is not the run's")
        n += 1
    return n


_DUMP = ("import asyncio, importlib.util, json, sys\n"
         "spec = importlib.util.spec_from_file_location('srv', sys.argv[1])\n"
         "mod = importlib.util.module_from_spec(spec)\n"
         "spec.loader.exec_module(mod)\n"
         "tools = asyncio.run(mod.mcp.list_tools())\n"
         "print(json.dumps([{'name': t.name, 'description': t.description,"
         " 'inputSchema': t.inputSchema} for t in tools]))\n")


def tool_list(suite: Path) -> list[dict]:
    """The tool list as the harness builds it (pddl_eval/chat.py, `MCPPlanner.connect`):
    name, description and JSON schema of each tool of the two servers, read from the
    servers' own definitions in a short process (no server is started)."""
    out = []
    for plugin, server in TOOL_SERVERS:
        base = Path(suite) / "plugins" / plugin
        py, path = base / ".venv" / "bin" / "python3", base / "server" / server
        need(py.exists() and path.is_file(), f"the tool checkout has no environment for "
             f"{plugin}")
        p = subprocess.run([str(py), "-B", "-c", _DUMP, str(path)], capture_output=True,
                           text=True, cwd=str(base), timeout=120)
        need(p.returncode == 0, f"cannot read the tools of {plugin}: {p.stderr.strip()[-300:]}")
        for t in json.loads(p.stdout.strip().splitlines()[-1]):
            schema = dict(t["inputSchema"])
            if t["name"] in PINNED_VERBOSE:
                props = schema.get("properties")
                if isinstance(props, dict) and "verbose" in props:
                    schema["properties"] = {k: v for k, v in props.items() if k != "verbose"}
                if "verbose" in (schema.get("required") or []):
                    schema["required"] = [r for r in schema["required"] if r != "verbose"]
            out.append({"type": "function", "function": {
                "name": t["name"], "description": t["description"] or "",
                "parameters": schema}})
    need(tuple(t["function"]["name"] for t in out) == TOOL_NAMES, "the seven tools, in order")
    return out


def check_tools(tools: list[dict], manifests: list[dict]) -> int:
    """The digest of the tool list in every tool arm's manifest: the list in the Chat
    Completions shape, or in the Responses shape (tools/hosted_runs/responses_requests.py)."""
    chat = sha256_text(json.dumps(tools, sort_keys=True))
    resp = sha256_text(json.dumps(
        [{"type": "function", "name": t["function"]["name"],
          "description": t["function"]["description"],
          "parameters": t["function"]["parameters"], "strict": False} for t in tools],
        sort_keys=True))
    n = 0
    for man in manifests:
        if not man.get("with_tools"):
            continue
        need(man.get("tools_sha256") in (chat, resp), "the tool list read from the checkout "
             f"is not the list a run sent ({man.get('run')})")
        n += 1
    return n


# ------------------------------------------------------------------ settings
def settings_of(benchmark: str, name: str, arm: str, man: dict, records: list[dict]) -> dict:
    ps = man.get("provider_settings") or {}
    caps = man.get("caps") or {}
    if benchmark == "planbench":
        answer_cap = man.get("visible_cap") or man.get("request_cap")
        request_cap = man.get("request_cap")
        versions = None
    else:
        answer_cap = man.get("output_caps")
        request_cap = ps.get("request_caps")
        versions = [VERSIONS[v] for v in man["prompt_variants"]]
    dates = sorted({r["date"] for r in records})
    if ps.get("registered_cap_applies_to") != "the visible answer":
        need(all(r["answer_over_cap"] is False for r in records),
             f"{benchmark} {name} {arm}: over the cap where the cap is on the whole output")
    with_tools = bool(man.get("with_tools"))
    return {
        "benchmark": benchmark, "model": name, "model_identifier": BY_ID_NAME[name],
        "arm": ARM_WORDS[arm], "trials": len(records),
        "dates_utc": {"first": dates[0], "last": dates[-1]},
        "api": ps.get("api"), "temperature": man.get("temperature"),
        "thinking": man.get("think"),
        "answer_cap_tokens": answer_cap,
        "cap_applies_to": ps.get("registered_cap_applies_to"),
        "thinking_allowance_tokens": ps.get("thinking_allowance"),
        "request_cap_tokens": request_cap,
        "context_window_tokens": ps.get("window") or caps.get("window"),
        "max_rounds": man.get("max_iterations"),
        "request_time_limit_seconds": man.get("request_timeout_s") or man.get("client_timeout_s"),
        "system_message": {"no-tools": "no tools", "tools": "tools (steered)",
                           "tools-plain": "tools (plain)"}[arm],
        "prompt_versions": versions,
        "tools_offered": list(TOOL_NAMES) if with_tools else [],
        "tool_choice": ps.get("tool_choice") if with_tools else None,
    }



# ------------------------------------------------------------------ the benchmark files
def copy_benchmark(domains: Path, root: Path) -> tuple[int, dict, set]:
    n, kinds, emails = 0, {}, set()
    for kind in ("classical", "numeric"):
        for d in sorted(p for p in (domains / kind).iterdir() if p.is_dir()):
            files = sorted(f for f in d.iterdir() if f.is_file())
            need(len(files) == 62, f"{d.name}: {len(files)} files, 62 expected")
            need(d.name not in kinds, f"domain {d.name} is there twice")
            kinds[d.name] = kind
            dest = root / "benchmark" / "five_task" / kind / d.name
            dest.mkdir(parents=True, exist_ok=True)
            for f in files:
                data = f.read_bytes()
                (dest / f.name).write_bytes(data)
                emails.update(EMAIL.findall(data.decode("utf-8", "replace")))
                n += 1
    need(n == 1240 and len(kinds) == 20, f"{n} benchmark files in {len(kinds)} domains")
    return n, kinds, emails


# ------------------------------------------------------------------ the README
def readme(info: dict) -> str:
    ft, ipc, pb = info["five_task"], info["ipc2026"], info["planbench"]
    lines = f"""# Supplementary data

This archive holds the material that the paper names as supplementary: the benchmark
files, the messages as sent, the tool descriptions as offered to the models, the
settings of every run and the result of every trial. The shares of right answers that
the paper draws in its Figure 2 (printed in the two full tables of the supplementary
document, one for the four frontier models and one for the six open-weight models) and
the counts of its Table 2 can be recomputed from the trial records
(see "Checks").

The archive is anonymous. Names of people, institutions, repositories, the tool suite
and the API server are left out or masked (see "What is left out").

After the anonymous review period, whatever its outcome, the code of the experiments
and of their analysis will be released, together with the data of every run, in a
public archive with a DOI, so that others can repeat the study and build on it.

## Contents

```
README.md                 this file
benchmark/five_task/      the {ft['files']:,} files of the five-task benchmark (20 domains)
prompts/                  the system and user messages as sent
tools/tools.json          the seven tools as offered: name, description, parameters
runs/settings.json        one record per run ({info['runs']} runs)
trials/five_task/         {ft['trials']:,} trials: 10 models x 2 arms x 4,560
trials/ipc2026/           {ipc['trials']:,} trials: 6 models x 3 arms x 260
trials/planbench/         {pb['trials']:,} trials: 10 models x 2 arms x 1,200
```

A trial file is gzip-compressed JSON Lines, one trial per line, named
`<model>__<arm>.jsonl.gz`. A run is one model in one arm on one benchmark.

## Models and arms

The model names are the paper's: {", ".join(m[0] for m in MODELS[:5])},
{", ".join(m[0] for m in MODELS[5:])}.
`runs/settings.json` gives the identifier of each model as sent in the request, without
the routing prefix that the API server adds.

Arms:

- `no tools`: no tool list is sent; the system message says that tools are not available.
- `tools`: the seven tools are offered, and the system message tells the model to use
  the tool of the task (the steered message).
- `tools, plain message` (IPC 2026 only): the seven tools are offered, and the system
  message is the role sentence alone.

## The five-task benchmark (`benchmark/five_task/`)

Twenty PDDL domains, ten under `classical/` and ten under `numeric/`. Each domain folder
holds 62 files:

| File | Content |
|---|---|
| `domain.pddl` | the valid domain |
| `domain_neg.pddl` | one invalid domain |
| `p01.pddl` ... `p05.pddl` | five valid problems |
| `n01.pddl` ... `n05.pddl` | five invalid problems, each a change of `p01.pddl` |
| `p0N_v1.plan` ... `p0N_v5.plan` | five valid plans per problem (25) |
| `p0N_b1.plan` ... `p0N_b5.plan` | five invalid plans per problem (25) |

The files are copied unchanged. Some domain and problem files begin with a comment that
credits the authors of the public domain it was taken from; these comments are kept.

The five tasks and their trials per arm:

| `task` | Paper's name | Items | Trials per arm |
|---|---|---|---|
| `solve` | plan generation | 100 problems | 300 |
| `validate_domain` | domain checking | 20 valid domains, each asked five times, and 20 invalid domains | 360 |
| `validate_problem` | problem checking | 100 valid and 100 invalid problems | 600 |
| `validate_plan` | plan validation | 500 valid and 500 invalid plans | 3,000 |
| `simulate` | plan simulation | 100 problems, each with its plan `v1` | 300 |

Every item is asked under three versions of the user message, and each is one trial, so
an arm has 4,560 trials.

## IPC 2026 and PlanBench instances

The instance files of these two benchmarks are public and are not copied here.

- IPC 2026: the 260 instances of the numeric track of the International Planning
  Competition 2026 (13 sets of 20 instances). A trial names its instance by `set` and
  `file`. The task is plan generation, with the first version of the user message.
- PlanBench: the plan-generation task of PlanBench on Blocksworld and Mystery Blocksworld,
  600 instances each. A trial names its instance by `config` (PlanBench's own name of the
  instance pool: `blocksworld` with 500 instances and `blocksworld_3` with 100, and the
  same two for `mystery_blocksworld`) and `instance_id`. The two pools of a domain share
  instance ids, so an instance is named by both fields together. The user message is the
  benchmark's own prompt of the instance.

## Messages (`prompts/`)

- `five_task.json`: per task, the system message of each arm and the three versions of
  the user message. The user message is the same in both arms.
- `ipc2026.json`: the system message of the three arms and the user message.
- `planbench.json`: the system message of the two arms.

In a user message `{{domain}}`, `{{problem}}` and `{{plan}}` stand for the text of the item's
files; a plan is sent as its lines, one action per line. The steered system message of
plan generation cites one paper by its arXiv identifier. The identifier is replaced by
`[citation]` here and wherever a model's answer repeats it.

The system text of every exported message was compared with the digest that each run
recorded for the text it sent ({info['message_checks']} comparisons, all equal).

## Tools (`tools/tools.json`)

The seven tools as the tool list of a request holds them: `name`, `description` and
`parameters` (a JSON schema). The list was read from the tool servers at the version of
the runs, and its digest equals the digest that every run with tools recorded for the
list it sent ({info['tool_checks']} runs). The parameter `verbose` of the four validation
and simulation tools is not offered to the model; the harness sets it to false. The
texts are as offered, with one change: the name of the validation library, which the
paper does not give, is replaced by `[validation library]` (three places).

## Run settings (`runs/settings.json`)

One record per run:

| Field | Meaning |
|---|---|
| `benchmark`, `model`, `arm` | as in the trial records |
| `model_identifier` | the model's identifier as sent, without the API server's prefix |
| `trials`, `right` | number of trials of the run, and of them with a right answer |
| `dates_utc` | first and last day (UTC) on which a request of the run was sent |
| `api` | the request style: `responses` or `chat.completions` |
| `temperature`, `thinking` | as sent; "not sent" means the provider's default |
| `answer_cap_tokens` | the limit on the answer, per task where it differs |
| `cap_applies_to` | `the visible answer` (thinking is not counted) or `the output` |
| `thinking_allowance_tokens` | tokens allowed for thinking on top of the answer cap |
| `request_cap_tokens` | the output limit sent with a request (answer cap plus allowance) |
| `context_window_tokens` | the context window kept by the client, where one was kept |
| `max_rounds` | the most requests of one trial (1 without tools) |
| `request_time_limit_seconds` | time limit of one request |
| `system_message` | which system message was sent |
| `prompt_versions` | versions of the user message that were asked |
| `tools_offered`, `tool_choice` | the tool list of the requests, and the tool-choice setting where one was recorded |

## Trial records (`trials/`)

Fields of every record:

| Field | Meaning |
|---|---|
| `benchmark` | `five_task`, `ipc2026` or `planbench` |
| `model` | the paper's name of the model |
| `arm` | `no tools`, `tools` or `tools, plain message` |
| `task` | the task (`solve` on IPC 2026 and PlanBench) |
| `right` | the paper's grade of the final answer (see "Grades") |
| `outcome` | how the trial ended: `answer` (the model gave a final answer), `loop_exhausted` (the limit of rounds was reached while the model was still calling tools), `no_room` (the next request did not fit the context window and was not sent), `overflow` (the provider refused a request as too long) |
| `stop` | why the last response ended, as the API reported it: `stop`, `length` (the output limit was reached) or `tool_calls` |
| `answer` | the final answer text, in full |
| `answer_over_cap` | true when a response of the trial wrote more visible tokens than the answer cap; such a trial is graded wrong. Always false for the open-weight models, whose cap is on the whole output (see `stop`) |
| `tool_calls` | the tool calls in order: `tool` (the name the model called) and `error` (true when the tool answered with an error). The arguments and the results are left out |
| `rounds` | number of requests of the trial that were sent to the model |
| `tokens` | `input`: input tokens summed over the trial's requests (each request sends the whole conversation again); `thinking`: reasoning tokens as the provider reported them; `answer`: output tokens that are not thinking (text and tool calls). A request that was not sent (`no_room`) counts as zero |
| `date` | the day (UTC) of the trial's first request |

Additional fields of `five_task`:

| Field | Meaning |
|---|---|
| `domain`, `kind` | the domain folder and `classical` or `numeric` |
| `problem` | the problem file without `.pddl`. In `validate_problem`, `n01`..`n05` are the invalid problems. In `validate_domain`, `domain_neg` is the invalid domain and `p01`..`p05` are the five trials that show the valid domain |
| `plan` | `validate_plan`: the plan file's label (`v1`..`v5` valid, `b1`..`b5` invalid); otherwise null (`simulate` uses plan `v1`) |
| `expected` | the label of the item in the three checking tasks: `valid` or `invalid`; otherwise null |
| `prompt_version` | 1, 2 or 3: the version of the user message |

Additional fields of `ipc2026`:

| Field | Meaning |
|---|---|
| `set`, `instance`, `file` | the set, the instance as `set/name` and the name of its problem file |
| `planner_alone_solved` | true for the 99 instances that the numeric planner solved in one run outside any trial |
| `prompt_version` | always 1 |
| `planner_plan_valid` | arms with tools: true when a planner call of the trial returned a plan that the validator accepts (and no response is over the cap); null without tools |

Additional fields of `planbench`: `domain` (`Blocksworld` or `Mystery Blocksworld`),
`config` and `instance_id` (see above).

## Grades

`right` is the grade behind the paper's shares of right answers. It is the grade of the
final answer, made by the paper's analysis code. The grade that the harness stored while
a run was collecting is not the paper's grade and is not exported, with one exception:
on IPC 2026 the stored grade of an arm with tools reads the planner's plan and not the
answer, and it is exported as `planner_plan_valid`.

- Five-task benchmark. `solve`: the validator accepts the plan in the answer.
  `validate_domain`, `validate_problem`, `validate_plan`: the VALID or INVALID verdict of
  the answer equals the validator's (`expected`). `simulate`: the sequence of states in
  the answer equals the simulator's in full, in a standard form, with no partial credit.
- IPC 2026. `right` is "delivered": the final answer holds a plan that the validator
  accepts on the instance's own files. `planner_plan_valid` is reported beside it.
- PlanBench. `right` is the verdict of PlanBench's evaluator on the answer.
- In every benchmark a trial whose `answer_over_cap` is true is wrong whatever it holds,
  and no trial without an answer is right.

## Checks

The build of this archive recomputed, from the records in it, the following counts and
stopped on any difference:

- Five-task benchmark: the share of right answers of each model, task and arm equals
  the two full tables of the supplementary document, which Figure 2 of the paper draws,
  in all 100 cells.
- IPC 2026: the number of delivered plans of each model and arm, the trials in which a
  planner returned a valid plan and those of them that were not delivered equal Table 2
  of the paper and the output of the analysis.
- PlanBench: the number of right answers of each model, domain and arm equals the output
  of the analysis (40 cells).

## What is left out

- The arguments and the results of tool calls. The arguments repeat the PDDL text of the
  item, and the results are long; `tool_calls` gives the order of the calls and whether
  each returned an error.
- Request and response identifiers, hosts, URLs, digests, commit identifiers, times of
  day, costs and the raw run manifests. They are not needed to recompute a number, and
  several would identify the authors or the API server.
- Local paths. Where a model's answer repeats a path of the machine that ran the tools
  (the planner's tool for saving a plan returns one), the path is replaced by
  `[local path]`. The name of the validation library is replaced by
  `[validation library]` where an answer repeats it from a tool description.
- The instance files of IPC 2026 and PlanBench, which are public.
"""
    return lines


# ------------------------------------------------------------------ the scan
def scan_patterns(secrets: Secrets, users: set, cites: set, surnames: set, authors: dict,
                  allowed_emails: set) -> list[dict]:
    """(name, regex, strict, scope). A strict pattern halts the build on any hit.
    scope `outside trials`: strict outside the trial files, reported inside them."""
    pats = []

    def add(name, regex, strict=True, flags=re.I, scope="all"):
        pats.append({"name": name, "re": re.compile(regex, flags), "strict": strict,
                     "scope": scope})
    for i, v in enumerate(sorted(secrets.urls | secrets.hosts | secrets.host_domains()), 1):
        add(f"API server host or URL #{i}", re.escape(v))
    for i, v in enumerate(sorted(m for m in secrets.model_ids if public_id(m) != m), 1):
        add(f"API server model identifier #{i}", re.escape(v))
    for i, v in enumerate(sorted(secrets.host_labels()), 1):
        add(f"organisation label of the API host #{i}", r"\b" + re.escape(v) + r"\b",
            strict=False)
    add("/Users/", r"/Users/")
    add("/home/", r"/home/", strict=False)
    for i, u in enumerate(sorted(users), 1):
        add(f"user name of the machine's owner #{i}", re.escape(u))
    for i, n in enumerate(sorted(authors["names"]), 1):
        add(f"full name of a repository author #{i}", re.escape(n).replace(r"\ ", r"\s+"))
    for i, n in enumerate(sorted(authors["tokens"]), 1):
        add(f"name token of a repository author #{i}", r"\b" + re.escape(n) + r"\b",
            strict=False)
    for i, e in enumerate(sorted(authors["emails"]), 1):
        add(f"e-mail of a repository author #{i}", re.escape(e))
    add("spl-bgu", r"spl[-_ ]?bgu")
    add("bgu", r"bgu", strict=False)
    add("pddl-copilot / pddl_copilot", r"pddl[-_ ]copilot")
    add("copilot", r"copilot")
    add("name of the validation library", UNNAMED_LIBRARY)
    add("tool server names", r"pddl[-_](?:solver|validator|parser|author)",
        scope="outside trials")
    for c in sorted(cites):
        add("arXiv identifier of the earlier paper", re.escape(c))
    for i, s in enumerate(sorted(surnames), 1):
        add(f"first author's surname of the earlier study #{i}", r"\b" + re.escape(s) + r"\b")
    add("hex string of 40 or more characters", r"(?<![0-9a-f])[0-9a-f]{40,}(?![0-9a-f])")
    add("request_id", r"request_id")
    add("resp_", r"resp_", strict=False)
    add("req_", r"req_", strict=False)
    add("API key (sk-...)", r"\bsk-[A-Za-z0-9_-]{16,}", flags=0)
    add("sk-", r"sk-", strict=False, flags=0)
    add("gateway", r"gateway", scope="outside trials")
    add("time of day (ISO timestamp)", r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}")
    pats.append({"name": "e-mail address not in the benchmark files", "re": EMAIL,
                 "strict": True, "scope": "all", "allowed": {e.lower() for e in allowed_emails}})
    return pats


def scan(root: Path, pats: list[dict]) -> tuple[list[dict], set]:
    """Every file of the finished folder, the inside of every .gz included, and every
    file name. Returns the report and the e-mail addresses found."""
    report = [{"name": p["name"], "strict": p["strict"], "scope": p["scope"], "hits": 0,
               "strict_hits": 0, "files": Counter(), "example": None} for p in pats]
    emails = set()
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        rel = str(path.relative_to(root))
        data = path.read_bytes()
        if path.suffix == ".gz":
            data = gzip.decompress(data)
        text = rel + "\n" + data.decode("utf-8", "replace")
        in_trials = rel.startswith("trials/")
        for p, r in zip(pats, report):
            for m in p["re"].finditer(text):
                if "allowed" in p:
                    emails.add(m.group(0))
                    if m.group(0).lower() in p["allowed"]:
                        continue
                r["hits"] += 1
                r["files"][rel] += 1
                if p["strict"] and not (p["scope"] == "outside trials" and in_trials):
                    r["strict_hits"] += 1
                if r["example"] is None:
                    a, b = max(0, m.start() - 60), min(len(text), m.end() + 60)
                    r["example"] = (rel, text[a:b].replace("\n", " "))
    return report, emails


def repo_authors() -> dict:
    """Names and e-mail addresses of the repository's commit authors, from git, so that
    the scan can search for them without naming anyone here."""
    p = subprocess.run(["git", "-C", str(REPO), "log", "--format=%an%x09%ae"],
                       capture_output=True, text=True)
    names, emails, tokens = set(), set(), set()
    model_words = {w.lower() for m in MODELS for w in re.split(r"[^A-Za-z]+", m[0]) if w}
    for line in set(p.stdout.splitlines()):
        name, _, mail = line.partition("\t")
        words = [w for w in re.split(r"[^A-Za-z]+", name) if len(w) >= 4]
        if any(w.lower() in model_words for w in words):
            continue                              # an author entry that is a model's name
        if mail:
            emails.add(mail)
        if len(name.split()) >= 2:
            names.add(name)
        tokens.update(w for w in words)
    return {"names": names, "emails": emails, "tokens": tokens}


# ------------------------------------------------------------------ the build
def slug(name: str, arm: str) -> str:
    return f"{next(m[5] for m in MODELS if m[0] == name)}__{arm}.jsonl.gz"


def build(src: dict, out_dir: Path, log=print) -> dict:
    root = out_dir / ARCHIVE
    if root.exists():
        shutil.rmtree(root)
    root.mkdir(parents=True)
    secrets = Secrets()
    domains = Path(src.get("domains") or REPO / "domains")
    tex = Path(src["paper_tex"]).read_text(encoding="utf-8")

    # --- what must not appear: read from the runs and the machine, nothing hardcoded
    five_mans, five_dirs = {}, {}
    for name, _letter, folder, tag, *_ in MODELS:
        for arm in ("no-tools", "tools"):
            d = Path(src["five_task_root"]) / folder / f"{tag}_{arm}"
            need(d.is_dir(), f"five-task run folder missing for {name} {arm}")
            five_dirs[(name, arm)] = d
            five_mans[(name, arm)] = read_json(d / "run_manifest.json")
            secrets.feed(five_mans[(name, arm)])
    register_identifiers({n: five_mans[(n, "tools")]["gateway_model"] for n, *_ in MODELS})
    msg, cites = messages()
    users = {Path.home().name}
    for man in five_mans.values():
        for v in man.values():
            if isinstance(v, str):
                users.update(re.findall(r"/(?:Users|home)/([^/\s]+)", v))
    readme_src = (domains / "README.md").read_text(encoding="utf-8") \
        if (domains / "README.md").is_file() else ""
    surnames = set(re.findall(r"([A-Z][a-z]+) et al\.", readme_src))
    authors = repo_authors()

    log("IPC 2026: reading through the frozen analysis ...")
    ipc_records, ipc_counts, ipc_mans = ipc26_export(src, secrets)
    log("PlanBench: reading ...")
    pb_records, pb_counts, pb_mans, pb_diffs = planbench_export(src, secrets)
    need(secrets.hosts and secrets.urls and secrets.model_ids,
         "the manifests name no API server: the masking has nothing to work with")

    mask = make_masker(citation_ids=cites, urls=secrets.urls, hosts=secrets.hosts,
                       model_ids=secrets.model_ids, users=users,
                       extra_paths=[Path.home(), REPO, src["tool_suite"]])
    w = Writer(root, mask)

    # --- the benchmark files
    n_files, kinds, bench_emails = copy_benchmark(domains, root)

    # --- the five-task benchmark
    log("five-task benchmark: reading ...")
    grades = load_grades(src["five_task_grades"])
    paper = table_rates(Path(src.get("supplement_tex") or REPO / "paper" / "supplement.tex")
                        .read_text(encoding="utf-8"))
    counts, means, settings, n_five = {}, {}, [], 0
    for name, letter, *_ in MODELS:
        need(letter in grades, f"no grades for {name}")
        for arm in ("no-tools", "tools"):
            recs = five_task_arm(five_dirs[(name, arm)], name, arm, grades[letter][arm], kinds)
            for task in TASKS:
                sub = [r for r in recs if r["task"] == task]
                counts[(name, task, arm)] = (len(sub), sum(r["right"] for r in sub))
                means[(name, task, arm)] = {
                    "requests": sum(r["rounds"] for r in sub) / len(sub),
                    **{k: sum(r["tokens"][k] for r in sub) / len(sub) for k in TOKEN_KEYS}}
            w.trials(f"trials/five_task/{slug(name, arm)}", recs)
            s = settings_of("five_task", name, arm, five_mans[(name, arm)], recs)
            s["right"] = sum(r["right"] for r in recs)
            settings.append(s)
            n_five += len(recs)
    diffs1 = check_five_task(counts, paper)
    need(not diffs1, "the full tables differ in %d cells:\n  %s"
         % (len(diffs1), "\n  ".join(diffs1)))
    log("CHECK 1 passed: all 100 cells of the two full tables (the paper's Figure 2) equal "
        "the exported records")
    tok_cells, tok_diffs = check_tokens(means, src.get("five_task_tokens") or [])
    need(not tok_diffs, "token counts differ from the frozen output:\n  "
         + "\n  ".join(tok_diffs[:10]))
    log(f"token counts: {tok_cells} cells of the frozen token outputs reproduced")

    # --- IPC 2026
    diffs2 = check_ipc26(ipc_counts, read_json(src["ipc26_readout"]), table_ipc26(tex))
    need(not diffs2, "IPC 2026 differs:\n  " + "\n  ".join(diffs2))
    log("CHECK 2 passed: IPC 2026 delivered, planner plan valid and not delivered equal the "
        "readout and Table 2 (6 models, 3 arms)")
    log("  trials whose stored grade is not the exported one (planner plan valid in an arm "
        "with tools, delivered without tools): "
        + (", ".join(f"{n} {a} {c['stored_differs']}" for (n, a), c in ipc_counts.items()
                     if c["stored_differs"]) or "none"))
    n_ipc = 0
    for (name, arm), recs in ipc_records.items():
        w.trials(f"trials/ipc2026/{slug(name, arm)}", recs)
        s = settings_of("ipc2026", name, arm, ipc_mans[(name, arm)], recs)
        s["right"] = sum(r["right"] for r in recs)
        settings.append(s)
        n_ipc += len(recs)

    # --- PlanBench
    need(not pb_diffs, "PlanBench differs:\n  " + "\n  ".join(pb_diffs))
    log("CHECK 3 passed: all 40 PlanBench cells equal the frozen outputs")
    n_pb = 0
    for (name, arm), recs in pb_records.items():
        w.trials(f"trials/planbench/{slug(name, arm)}", recs)
        s = settings_of("planbench", name, arm, pb_mans[(name, arm)], recs)
        s["right"] = sum(r["right"] for r in recs)
        settings.append(s)
        n_pb += len(recs)
    w.json("runs/settings.json", settings)

    # --- messages
    n_msg = check_messages(msg, five_mans, ipc_mans, pb_mans)
    w.json("prompts/five_task.json", {
        "system": {"no tools": msg["no-tools"], "tools": msg["tools"]},
        "user": msg["user"],
        "note": "user: per task, the three versions; the same text in both arms"})
    w.json("prompts/ipc2026.json", {
        "system": {"no tools": msg["no-tools"]["solve"], "tools": msg["tools"]["solve"],
                   "tools, plain message": msg["tools-plain"]["solve"]},
        "user": msg["user"]["solve"]["1"]})
    w.json("prompts/planbench.json", {
        "system": {"no tools": msg["planbench"]["no-tools"], "tools": msg["planbench"]["tools"]},
        "user": "the benchmark's own prompt of the instance (not copied here)"})

    # --- tools
    tools = tool_list(Path(src["tool_suite"]))
    n_tool = check_tools(tools, list(five_mans.values()) + list(ipc_mans.values())
                         + list(pb_mans.values()))
    w.json("tools/tools.json", [t["function"] for t in tools])

    info = {"five_task": {"files": n_files, "trials": n_five},
            "ipc2026": {"trials": n_ipc}, "planbench": {"trials": n_pb},
            "runs": len(settings), "message_checks": n_msg, "tool_checks": n_tool}
    w.text("README.md", readme(info))

    # --- the scan
    pats = scan_patterns(secrets, users, cites, surnames, authors, bench_emails)
    report, emails = scan(root, pats)
    log("\nSCAN of the finished folder (files, and the inside of every .gz)")
    for r in report:
        kind = "strict" if r["strict"] else "report"
        if r["scope"] != "all":
            kind += ", " + r["scope"]
        line = f"  [{kind}] {r['name']}: {r['hits']} hits in {len(r['files'])} files"
        log(line)
        if r["hits"]:
            for f, c in r["files"].most_common(4):
                log(f"        {c:6d}  {f}")
            log(f"        e.g. {r['example'][0]}: ...{r['example'][1]}...")
    bad = [r for r in report if r["strict_hits"]]
    need(not bad, "the scan found strict patterns: " + "; ".join(
        f"{r['name']} ({r['strict_hits']})" for r in bad))
    log("  e-mail addresses in the archive: " + ", ".join(sorted(emails)))
    log("  strings changed by the masking, per file: "
        + (", ".join(f"{k} {v}" for k, v in sorted(w.changed.items())) or "none"))

    # --- the zip
    zpath = out_dir / (ARCHIVE + ".zip")
    files = sorted(p for p in root.rglob("*") if p.is_file())
    with zipfile.ZipFile(zpath, "w") as z:
        for p in files:
            zi = zipfile.ZipInfo(f"{ARCHIVE}/{p.relative_to(root).as_posix()}", ZIP_DATE)
            zi.external_attr = 0o644 << 16
            gz = p.suffix == ".gz"
            zi.compress_type = zipfile.ZIP_STORED if gz else zipfile.ZIP_DEFLATED
            z.writestr(zi, p.read_bytes(), compresslevel=None if gz else 9)
    size = zpath.stat().st_size
    need(size < ZIP_LIMIT, f"the zip has {size:,} bytes, over the limit")
    folder_size = sum(p.stat().st_size for p in files)
    info.update({"zip": str(zpath), "zip_bytes": size, "folder": str(root),
                 "folder_bytes": folder_size, "n_files": len(files),
                 "emails": sorted(emails), "masked": dict(w.changed),
                 "scan": [{k: (dict(v) if isinstance(v, Counter) else v) for k, v in r.items()}
                          for r in report]})
    log(f"\nwrote {root} ({len(files)} files, {folder_size:,} bytes)")
    log(f"wrote {zpath} ({size:,} bytes; limit {ZIP_LIMIT:,})")
    log(f"records: five-task {n_five:,}, IPC 2026 {n_ipc:,}, PlanBench {n_pb:,}")
    return info


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sources", required=True, type=Path,
                    help="local JSON file with the paths (see the module text)")
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args(argv)
    try:
        build(read_json(args.sources), args.out)
    except Halt as exc:
        print(f"HALT: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
