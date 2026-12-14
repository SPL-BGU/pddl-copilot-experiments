#!/usr/bin/env python3
"""IPC 2026 numeric: KCL VAL on every plan the frozen readout counts as delivered.

    python -m tools.reanalysis.ipc26_val_delivered --out-dir DIR [--root DIR] [--jobs 5] [--numbers]

Post hoc and descriptive (2026-12-14); not registered. Calls no model and changes no
grade: the paper's delivered counts stay the frozen ones. The script reads the stored rows
of the six models (`results/ipc26-numeric`, one folder per model and arm, local and
git-ignored), takes every trial that the frozen analysis counts as delivered, and runs KCL
VAL on the very plan text that was graded, against the instance's own domain and problem.

What is reused, unchanged, from the frozen code (the frozen IPC 2026 code, kept local):
  * delivered: `delivered_valid is True` and the sidecar's `over_visible_cap is not True`
    (`tools/reanalysis/ipc26_numeric.py`, `Row.delivered`);
  * the answer: the row's `result.response`, or the sidecar's `full_answer_if_cut` when the
    stored copy was cut (`storage_cut`); the plan lines: `final_plan_lines` of
    `tools/hosted_runs/ipc26.py`, i.e. `pddl_eval.scoring._safe_pydantic_validate`
    (`SolveResponse`) else `pddl_eval.scoring.extract_plan_lines` (both unchanged on main);
    the plan text: the lines joined by newlines, with one final newline, as `Grader.validate`
    writes `answer.plan`;
  * VAL: the registered binary (`VAL_REL`, sha256 `VAL_SHA256`), started as the fallback
    started it: `arch -x86_64 validate domain.pddl problem.pddl answer.plan`, no flags (so
    VAL's default tolerance), 600 s limit, the process group killed at the limit or past
    8 GB of memory; the verdict read by `val_verdict` (copied below, unchanged).

The set `factory-robot` is counted but not sent to VAL: VAL does not parse its domain (the
frozen code's `NO_FALLBACK_SETS`). Halts unless the delivered counts equal Table 2 of the
paper and the frozen readout, unless each re-extracted plan has the row's
`delivered_plan_len` lines, and unless each domain and problem file has the sha256 the
sidecar recorded. Each model is its own corpus: nothing is pooled.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import re
import signal
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from pddl_eval.schemas import SolveResponse  # noqa: E402
from pddl_eval.scoring import _safe_pydantic_validate, extract_plan_lines  # noqa: E402
from tools.reanalysis.gen_common import md_table, write_numbers  # noqa: E402

TAG = "IPC26-VAL-DELIVERED"
DATASET = REPO / "external" / "ipc2026-numeric" / "dataset"
READOUT = REPO / "results" / "ipc26-numeric-readout" / "final-six-models-20261212" / "readout.json"
# frozen values (tools/hosted_runs/ipc26.py, frozen IPC 2026 code, kept local)
VAL_REL = "external/LLMs-Planning/planner_tools/VAL/bin/MacOSExecutables/validate"
VAL_SHA256 = "44a07d6d3b2917c7c3df8e3932a3b895a8062b4e0f5fa0343f9f1ad409c4a9fe"
GRADING_LIMIT_S = 600.0
MEMORY_CAP_BYTES = 8 * 2 ** 30
NO_FALLBACK_SETS = ("factory-robot",)
N = 260
# paper name, folder prefix, readout id, Table 2 delivered (no tools, plain, steered)
MODELS = (
    ("GPT 6.2 Sol", "gpt-6.2-sol", "gpt-6.2-sol", (238, 238, 242)),
    ("Claude Sonnet 5.5", "claude-sonnet-5-5-hosted", "claude-sonnet-5-5", (175, 159, 167)),
    ("Claude Haiku 5.5", "claude-haiku-5-5-hosted", "claude-haiku-5-5", (126, 108, 97)),
    ("Qwen3.5-397B", "qwen3-5-397b-a17b-hosted", "qwen/qwen3-5-397b-a17b", (14, 20, 25)),
    ("Qwen3.5-122B", "qwen3.5-122b-a10b-hosted", "qwen/qwen3.5-122b-a10b", (5, 45, 22)),
    ("Qwen3.5-35B", "qwen3.5-35b-a3b-hosted", "qwen/qwen3.5-35b-a3b", (19, 9, 11)),
)
# arm name here, folder suffix, readout arm
ARMS = (("no tools", "_no-tools", "no-tools"), ("plain", "_tools-plain", "tools-plain"),
        ("steered", "_tools", "tools"))
ACCEPT, REJECT, NONE_ = "accepts", "rejects", "no verdict"


def halt(msg: str) -> None:
    sys.exit(f"HALT: {msg}")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def final_plan_lines(text: str) -> list[str]:
    """Frozen `ipc26.final_plan_lines`: a JSON plan, else the action lines."""
    parsed = _safe_pydantic_validate(SolveResponse, text or "")
    return list(parsed.plan) if parsed else extract_plan_lines(text or "")


def val_verdict(out: str) -> bool | None:
    """Frozen `ipc26.val_verdict`: None when VAL checked no plan or said neither."""
    if "Checking plan:" not in out:
        return None
    after = out.split("Checking plan:", 1)[1]
    if re.search(r"^Plan valid\s*$", after, re.M):
        return True
    if any(m in after for m in ("Bad plan description!", "Plan failed to execute",
                                "Goal not satisfied")) \
            or re.search(r"^Plan invalid\s*$", after, re.M):
        return False
    return None


def reason_of(out: str) -> str:
    """VAL's lines after `Checking plan:`, without blank lines and the advice header."""
    after = out.split("Checking plan:", 1)[1] if "Checking plan:" in out else out
    lines = [ln.strip() for ln in after.splitlines() if ln.strip()]
    lines = [ln for ln in lines if not ln.startswith(("Plan Validation details",
                                                      "-----------", "Failed plans:"))
             and not ln.endswith("answer.plan")]      # the temporary file's path
    return " | ".join(lines)[:400]


def rss_bytes(pid: int) -> int:
    p = subprocess.run(["ps", "-o", "rss=", "-g", str(pid)], capture_output=True, text=True)
    return sum(int(x) for x in p.stdout.split() if x.isdigit()) * 1024


def run_val(val_cmd: list[str], domain: str, problem: str, plan_lines: list[str]) -> dict:
    t0 = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="ipc26-val-") as td:
        files = []
        for name, text in (("domain.pddl", domain), ("problem.pddl", problem),
                           ("answer.plan", "\n".join(plan_lines).rstrip("\n") + "\n")):
            path = Path(td) / name
            path.write_text(text, encoding="utf-8")
            files.append(str(path))
        proc = subprocess.Popen(val_cmd + files, stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, start_new_session=True,
                                env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        out, stop = None, None
        try:
            while True:
                left = GRADING_LIMIT_S - (time.monotonic() - t0)
                if left <= 0:
                    stop = "time limit"
                    break
                try:
                    out = proc.communicate(timeout=min(2.0, left))[0]
                    break
                except subprocess.TimeoutExpired:
                    if rss_bytes(proc.pid) > MEMORY_CAP_BYTES:
                        stop = "memory cap"
                        break
        finally:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass
            proc.wait()
    secs = round(time.monotonic() - t0, 2)
    text = None if out is None else out.decode("utf-8", "replace")
    v = val_verdict(text or "")
    verdict = ACCEPT if v is True else REJECT if v is False else NONE_
    reason = stop or ("" if v is True else reason_of(text or ""))
    return {"verdict": verdict, "seconds": secs, "reason": reason}


def domain_file(set_name: str) -> Path:
    found = sorted((DATASET / set_name).glob("domain*.pddl"))
    if len(found) != 1:
        halt(f"{set_name}: {len(found)} domain files")
    return found[0]


def file_text(path: Path, sha: str) -> str:
    data = path.read_bytes()
    if sha256_bytes(data) != sha:
        halt(f"{path}: sha256 is not the one the sidecar recorded")
    return data.decode("utf-8")


def delivered_trials(root: Path) -> list[dict]:
    readout = {m["model"]: m for m in json.loads(READOUT.read_text())["models"]}
    trials = []
    for name, prefix, rid, table in MODELS:
        for k, (arm, suffix, rarm) in enumerate(ARMS):
            folder = root / f"{prefix}{suffix}"
            rows = read_jsonl(folder / "trials.jsonl")
            metas = {json.dumps(m["key"]): m for m in read_jsonl(folder / "trial_meta.jsonl")}
            if len(rows) != N or len({r["instance"] for r in rows}) != N:
                halt(f"{folder.name}: {len(rows)} rows, {N} instances expected once each")
            got = []
            for r in rows:
                meta = metas[json.dumps(r["key"])]
                if not (r["delivered_valid"] is True and meta["over_visible_cap"] is not True):
                    continue
                if meta["storage_cut"] != r["result"]["response_truncated_by_storage"]:
                    halt(f"{folder.name} {r['instance']}: storage_cut differs")
                text = meta["full_answer_if_cut"] if meta["storage_cut"] else r["result"]["response"]
                if not isinstance(text, str):
                    halt(f"{folder.name} {r['instance']}: no full answer text")
                lines = final_plan_lines(text)
                if len(lines) != r["delivered_plan_len"] or not lines:
                    halt(f"{folder.name} {r['instance']}: {len(lines)} plan lines, the row "
                         f"says {r['delivered_plan_len']}")
                got.append({"model": name, "arm": arm, "set": r["set"],
                            "instance": r["instance"], "instance_file": meta["instance_file"],
                            "instance_sha256": meta["instance_sha256"],
                            "domain_sha256": meta["domain_sha256"],
                            "graded_by": r.get("delivered_graded_by") or "tool validator (MCP)",
                            "plan_lines": lines})
            frozen = readout[rid]["arms"][rarm]["delivered"]["k"]
            if len(got) != table[k] or frozen != table[k]:
                halt(f"{name} {arm}: {len(got)} delivered here, readout {frozen}, "
                     f"Table 2 {table[k]}")
            trials += got
    return trials


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--root", type=Path, default=REPO / "results" / "ipc26-numeric")
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--jobs", type=int, default=5)
    ap.add_argument("--numbers", action="store_true")
    args = ap.parse_args(argv)
    if not 1 <= args.jobs <= 5:
        halt("at most 5 VAL processes at once")
    val = REPO / VAL_REL
    if sha256_bytes(val.read_bytes()) != VAL_SHA256:
        halt(f"{val} is not the registered KCL VAL")
    val_cmd = (["arch", "-x86_64"] if platform.machine() == "arm64" else []) + [str(val)]

    t0 = time.monotonic()
    trials = delivered_trials(args.root)
    print(f"{len(trials)} delivered trials; counts equal Table 2 and the frozen readout",
          flush=True)
    todo = [t for t in trials if t["set"] not in NO_FALLBACK_SETS]

    def one(t: dict) -> dict:
        dom = file_text(domain_file(t["set"]), t["domain_sha256"])
        prob = file_text(DATASET / t["set"] / "instances" / t["instance_file"],
                         t["instance_sha256"])
        return run_val(val_cmd, dom, prob, t["plan_lines"])

    done = 0
    with ThreadPoolExecutor(max_workers=args.jobs) as ex:
        for t, res in zip(todo, ex.map(one, todo)):
            t.update(res)
            done += 1
            if done % 100 == 0:
                print(f"  {done}/{len(todo)} ({time.monotonic() - t0:.0f} s)", flush=True)
    wall = time.monotonic() - t0

    args.out_dir.mkdir(parents=True, exist_ok=True)
    with open(args.out_dir / "ipc26_val_delivered.jsonl", "w") as f:
        for t in trials:
            f.write(json.dumps({k: v for k, v in t.items() if k != "plan_lines"}
                               | {"plan_len": len(t["plan_lines"])}) + "\n")

    rows, rejects = [], []
    for name, _, _, table in MODELS:
        for k, (arm, _, _) in enumerate(ARMS):
            cell = [t for t in trials if t["model"] == name and t["arm"] == arm]
            read = [t for t in cell if t["set"] not in NO_FALLBACK_SETS]
            c = {v: sum(t["verdict"] == v for t in read) for v in (ACCEPT, REJECT, NONE_)}
            rows.append([name, arm, table[k], len(read), c[ACCEPT], c[REJECT], c[NONE_]])
            rejects += [t for t in read if t["verdict"] == REJECT]
    nones = [t for t in todo if t["verdict"] == NONE_]
    secs = sorted(t["seconds"] for t in todo)
    md = (
        "Post hoc and descriptive (2026-12-14); not registered; no model called and no grade "
        "changed. KCL VAL (the registered fallback binary, sha256 "
        f"`{VAL_SHA256[:12]}…`, run as the frozen fallback ran it: `arch -x86_64 validate "
        "domain.pddl problem.pddl answer.plan`, no flags, so VAL's default tolerance; 600 s and "
        "8 GB per plan) on the plan text of every trial that the frozen readout counts as "
        "delivered, re-extracted with the frozen code. `factory-robot` is not sent: VAL does "
        "not parse its domain. Each model is its own corpus.\n\n"
        "#### IPC 2026: VAL on the delivered plans (plans)\n\n"
        + md_table(["model", "arm", "delivered (paper)", "delivered on the 12 sets VAL reads",
                    "VAL accepts", "VAL rejects", "VAL no verdict or time-out"], rows)
        + f"\n\nPlans sent to VAL: {len(todo)}; seconds per plan: median "
        f"{secs[len(secs) // 2]:.2f}, longest {secs[-1]:.1f}. Wall time {wall:.0f} s with "
        f"{args.jobs} VAL processes.\n"
    )
    if rejects:
        md += "\n**Rejected by VAL** (model, arm, set, instance, graded by, VAL's lines):\n\n"
        md += "\n".join(f"- {t['model']}, {t['arm']}, `{t['set']}`, `{t['instance']}`, "
                        f"{t['graded_by']}: {t['reason']}" for t in rejects) + "\n"
    if nones:
        md += "\n**No verdict from VAL** (model, arm, set, instance, VAL's lines):\n\n"
        md += "\n".join(f"- {t['model']}, {t['arm']}, `{t['set']}`, `{t['instance']}`: "
                        f"{t['reason']}" for t in nones) + "\n"
    (args.out_dir / "ipc26_val_delivered.md").write_text(md)
    print(md)
    if args.numbers:
        changed = write_numbers(REPO / "development" / "NUMBERS.md", TAG, md)
        print("NUMBERS.md " + ("updated" if changed else "unchanged"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
