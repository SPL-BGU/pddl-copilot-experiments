#!/usr/bin/env python3
"""The classical track of the benchmark (roadmap item 6): 150 fresh problems, ten domains.

    python -m tools.benchmark.classical fetch      # the source, at the pinned commit
    python -m tools.benchmark.classical write      # generate; writes the manifest (once)
    python -m tools.benchmark.classical build      # generate; checks against the manifest
    python -m tools.benchmark.classical planner    # the planner alone, 300 s, 8 GB, two at a time
    python -m tools.benchmark.classical report

The problems come from the generators of the IPC 2023 learning track, with parameters and seeds
of our own. The source has no licence file, so its files and the generated ones are not
committed: `manifest_classical.json` holds the parameters, the seeds and a sha256 of every file,
and `build` makes the same files on another machine and halts on any difference.

Three sizes, five problems each. They were set on 2026-12-23 from a sweep of 111 growing problems
with seeds 9001 and up, solved by the planner alone within 120 s. No LLM was asked.
  small   the planner needs about a second or less, and plans have at most a few dozen actions
  medium  the planner mostly solves them, and plans are longer
  large   the sizes at which the planner starts to fail, or, where it does not fail below the
          limit on text, long plans
What the planner alone then did on the 150 problems (300 s, 8 GB, tools eb39bb8): small 49, medium
48 and large 32 of 50. It solved no large problem of childsnack and floortile, one of spanner,
three of ferry, four of blocksworld and of rovers, and all of miconic, satellite, sokoban and
transport. `known_plans.py` gives a plan for each of the 21 that it did not solve.
Floortile has two robots or more: with one, a small problem can equal one of the source's.
No file is larger than 60 KB (`MAX_BYTES`): the LLM has to read it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.pilot.problems import main_checkout, strip_comments

SOURCE = "https://github.com/ipc2023-learning/benchmarks"
COMMIT = "19d6a8ad4b354328154a2cc1f1a95f7c09fa9db6"
MANIFEST = Path(__file__).with_name("manifest_classical.json")
MAX_BYTES = 60_000
SIZES = ("small", "medium", "large")
PLANNER_LIMIT_S, JAVA_HEAP = 300, "8g"

# The parameters in the order of the generator's flags; five problems a size.
SPEC = {
    "blocksworld": ("-b", {
        "small": [(4,), (5,), (6,), (8,), (10,)],
        "medium": [(15,), (20,), (25,), (30,), (35,)],
        "large": [(50,), (80,), (100,), (120,), (140,)]}),
    "childsnack": ("-c -a -t -s", {
        "small": [(4, 2, 1, 5), (5, 2, 1, 6), (6, 3, 2, 8), (7, 3, 2, 9), (8, 4, 2, 10)],
        "medium": [(9, 4, 2, 11), (10, 5, 2, 12), (11, 5, 3, 14), (12, 6, 3, 15), (14, 7, 3, 17)],
        "large": [(15, 7, 3, 19), (17, 8, 3, 21), (20, 10, 3, 25), (25, 12, 4, 31), (30, 15, 4, 38)]}),
    "ferry": ("-c -l", {
        "small": [(3, 5), (4, 6), (5, 7), (6, 8), (8, 9)],
        "medium": [(10, 10), (12, 11), (15, 12), (18, 14), (20, 15)],
        "large": [(30, 20), (40, 25), (50, 28), (60, 30), (80, 40)]}),
    "floortile": ("-r -c -p", {
        "small": [(2, 2, 2), (2, 3, 2), (3, 2, 2), (2, 4, 2), (3, 3, 2)],
        "medium": [(4, 2, 2), (5, 2, 2), (4, 3, 2), (3, 4, 2), (4, 4, 2)],
        "large": [(5, 4, 2), (5, 5, 2), (6, 5, 2), (6, 6, 3), (8, 6, 3)]}),
    "miconic": ("-p -f", {
        "small": [(3, 5), (4, 6), (5, 8), (6, 9), (8, 12)],
        "medium": [(10, 15), (12, 18), (15, 20), (18, 25), (20, 30)],
        "large": [(30, 30), (40, 40), (50, 50), (60, 60), (80, 60)]}),
    "rovers": ("-r -w -c -o", {
        "small": [(1, 4, 1, 2), (1, 5, 2, 3), (2, 5, 2, 3), (2, 6, 2, 4), (2, 7, 3, 5)],
        "medium": [(3, 8, 3, 6), (3, 9, 3, 8), (4, 10, 4, 8), (4, 10, 4, 10), (4, 12, 5, 10)],
        "large": [(4, 13, 5, 11), (4, 14, 5, 12), (4, 15, 5, 12), (5, 15, 5, 13), (5, 16, 6, 14)]}),
    "satellite": ("-s -i -m -d", {
        "small": [(3, 3, 1, 4), (3, 5, 2, 5), (4, 6, 2, 6), (5, 8, 2, 6), (6, 9, 3, 7)],
        "medium": [(8, 12, 3, 8), (10, 20, 3, 10), (12, 20, 3, 12), (15, 20, 3, 15), (20, 30, 4, 20)],
        "large": [(30, 50, 5, 25), (40, 80, 5, 30), (50, 100, 6, 40), (60, 120, 7, 50), (70, 140, 8, 60)]}),
    "sokoban": ("-g -b", {
        "small": [(8, 1), (8, 2), (9, 1), (9, 2), (10, 2)],
        "medium": [(11, 2), (11, 3), (12, 3), (13, 3), (13, 4)],
        "large": [(15, 4), (17, 4), (18, 5), (20, 5), (21, 6)]}),
    "spanner": ("-s -n -l", {
        "small": [(3, 2, 4), (4, 2, 5), (5, 3, 5), (6, 4, 6), (8, 5, 8)],
        "medium": [(9, 6, 8), (10, 7, 9), (11, 7, 10), (12, 8, 10), (13, 9, 11)],
        "large": [(15, 10, 12), (17, 11, 13), (20, 12, 15), (25, 16, 18), (30, 20, 20)]}),
    "transport": ("-v -p -l -m", {
        "small": [(2, 2, 5, 2), (3, 2, 5, 2), (3, 3, 6, 2), (3, 4, 6, 3), (3, 5, 8, 3)],
        "medium": [(4, 6, 10, 3), (4, 8, 15, 3), (5, 10, 20, 3), (5, 12, 22, 3), (6, 15, 25, 4)],
        "large": [(8, 20, 30, 4), (9, 22, 35, 4), (10, 25, 40, 4), (11, 28, 45, 4), (12, 30, 50, 5)]}),
}
OUT_ID = {"blocksworld": ("-out", "-id"), "childsnack": ("-o", "-id"), "ferry": ("-o", "-i"),
          "floortile": ("-o", "-id"), "miconic": ("-o", "-i"), "rovers": ("-out", "-id"),
          "satellite": ("-o", "-id"), "sokoban": ("-out", "-id"), "spanner": ("-o", "-i"),
          "transport": ("-o", "-i")}


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def plan_of_build() -> list[dict]:
    """Every problem with its parameters and its seed. Seeds 6001 to 6945: not the source's
    (42 to 141, 1007 to 1036), not those of tools/d5b (5001 to 5210), not the sweep's (9001 up)."""
    out = []
    for d, (domain, (flags, sizes)) in enumerate(SPEC.items()):
        for s, size in enumerate(SIZES):
            for i, params in enumerate(sizes[size], 1):
                out.append({"id": f"c_{domain}_{size}_{i}", "domain": domain, "size": size,
                            "params": dict(zip((f.lstrip("-") for f in flags.split()), params)),
                            "seed": 6000 + 100 * d + 20 * s + i})
    return out


def source_dir(root: Path) -> Path:
    return root / "external" / "ipc2023-learning"


def out_dir(root: Path) -> Path:
    return root / "results" / "benchmark" / "classical"


def check_source(root: Path) -> Path:
    src = source_dir(root)
    head = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"], capture_output=True, text=True)
    if head.stdout.strip() != COMMIT:
        raise SystemExit(f"HALT: {src} is not at {COMMIT[:12]}; run `fetch`")
    changed = subprocess.run(["git", "-C", str(src), "status", "--porcelain", "--untracked-files=no"],
                             capture_output=True, text=True).stdout.strip()
    if changed:
        raise SystemExit(f"HALT: {src} has changed files")
    return src


def fetch(root: Path) -> None:
    src = source_dir(root)
    if not (src / ".git").exists():
        subprocess.run(["git", "clone", "-q", SOURCE, str(src)], check=True)
    subprocess.run(["git", "-C", str(src), "checkout", "-q", "--detach", COMMIT], check=True)
    print(f"source ready: {check_source(root)}")


def body(problem: str) -> str:
    """A problem without its name and its spacing, to find the same problem twice."""
    text = re.sub(r"\(\s*problem\s+[^)]*\)", "(problem)", strip_comments(problem).lower())
    return " ".join(text.replace("(", " ( ").replace(")", " ) ").split())


def without_stray_types(domain: str, problem: str) -> str:
    """The source's blocksworld problems write `- object` although the domain declares no types,
    which VAL's strict parser calls an error. An LLM asked whether such a problem is valid could
    rightly say no, so the two words are removed. The other nine domains are clean."""
    return problem.replace(" - object)", ")") if domain == "blocksworld" else problem


def generate_one(src: Path, p: dict) -> str:
    domain = p["domain"]
    flags, (out_flag, id_flag) = SPEC[domain][0].split(), OUT_ID[domain]
    with tempfile.TemporaryDirectory(prefix="benchmark-") as td:
        cmd = [sys.executable, f"{domain}.py"]
        for f in flags:
            cmd += [f, str(p["params"][f.lstrip("-")])]
        cmd += [out_flag, td, id_flag, "1", "--seed", str(p["seed"])]
        r = subprocess.run(cmd, cwd=src / domain, capture_output=True, text=True, timeout=600,
                           env=dict(os.environ, PYTHONPATH=str(src), PYTHONHASHSEED="0",
                                    PYTHONDONTWRITEBYTECODE="1"))
        made = sorted(Path(td).glob("*.pddl"))
        if r.returncode or len(made) != 1:
            raise SystemExit(f"HALT: {p['id']}: the generator failed: {(r.stderr or r.stdout)[-400:]}")
        return without_stray_types(domain, strip_comments(made[0].read_text()))


def generate(root: Path) -> list[dict]:
    """Make every file under results/benchmark/classical/, and return the records."""
    src, out = check_source(root), out_dir(root)
    public = {sha(body(f.read_text())): str(f.relative_to(src))
              for d in SPEC for f in (src / d).glob("**/*.pddl") if f.name != "domain.pddl"}
    records, seen, bad = [], {}, []
    for domain in SPEC:
        (out / domain).mkdir(parents=True, exist_ok=True)
        (out / domain / "domain.pddl").write_text(strip_comments((src / domain / "domain.pddl").read_text()))
    for p in plan_of_build():
        text = generate_one(src, p)
        same = sha(body(text))
        if len(text.encode()) > MAX_BYTES:
            bad.append(f"{p['id']}: {len(text.encode())} bytes, over {MAX_BYTES}")
        if same in public:
            bad.append(f"{p['id']}: the same problem as the source's {public[same]}")
        if same in seen:
            bad.append(f"{p['id']}: the same problem as {seen[same]}")
        seen[same] = p["id"]
        path = out / p["domain"] / f"{p['size']}_{p['id'][-1]}.pddl"
        path.write_text(text)
        records.append({**p, "file": str(path.relative_to(out)), "bytes": len(text.encode()),
                        "sha256": sha(text),
                        "domain_sha256": sha((out / domain_file(p)).read_text())})
    if bad:
        raise SystemExit("HALT: " + "\n  ".join(bad))
    return records


def domain_file(p: dict) -> str:
    return f"{p['domain']}/domain.pddl"


def manifest_of(records: list[dict]) -> dict:
    return {"source": SOURCE, "commit": COMMIT, "max_bytes": MAX_BYTES, "problems": records}


def load(root: Path | None = None) -> list[dict]:
    """The problems with their texts. Halts on a file that is missing or not the manifest's."""
    root = root or main_checkout()
    out, bad = [], []
    for p in json.loads(MANIFEST.read_text())["problems"]:
        prob, dom = out_dir(root) / p["file"], out_dir(root) / domain_file(p)
        if not (prob.is_file() and dom.is_file()):
            bad.append(f"{p['id']}: no file; run `build`")
            continue
        rec = {**p, "problem_text": prob.read_text(), "domain_text": dom.read_text(),
               "problem_path": str(prob), "domain_path": str(dom)}
        if sha(rec["problem_text"]) != p["sha256"] or sha(rec["domain_text"]) != p["domain_sha256"]:
            bad.append(f"{p['id']}: differs from the manifest")
        out.append(rec)
    if bad:
        raise SystemExit("HALT: " + "\n  ".join(bad))
    return out


def planner(root: Path, commit: str, only: str | None) -> None:
    """The planner alone on every problem; each plan checked by the validator and by VAL."""
    from tools.pilot.planner_alone import call
    from tools.trials import toolbox
    from tools.trials.grade import Grader
    plugins = toolbox.check(root, commit)
    path = out_dir(root) / f"planner_alone_{PLANNER_LIMIT_S}s_{commit[:7]}.jsonl"
    have = {(r["id"], r["sha256"]) for r in map(json.loads, path.read_text().splitlines())} \
        if path.exists() else set()
    grader = Grader(root, plugins, out_dir(root) / "planner-plans")
    if grader.val_cmd is None:
        raise SystemExit("HALT: VAL is not on this machine; a plan needs two programs")

    def one(p: dict) -> dict:
        r = call(plugins, "pddl-solver", ["solve", "classic_planner", p["domain_path"], p["problem_path"]],
                 {"PDDL_TIMEOUT": str(PLANNER_LIMIT_S), "JAVA_TOOL_OPTIONS": f"-Xmx{JAVA_HEAP}"},
                 PLANNER_LIMIT_S + 120)
        if r.get("status") == "solved":
            r.update(grader.valid(p, r["plan"]))
        return {k: p[k] for k in ("id", "domain", "size", "sha256")} | r

    todo = [p for p in load(root) if (p["id"], p["sha256"]) not in have and only in (None, p["domain"])]
    with ThreadPoolExecutor(2) as ex, open(path, "a") as f:
        for rec in ex.map(one, todo):
            f.write(json.dumps(rec) + "\n")
            f.flush()
    print(f"{path}: {len(path.read_text().splitlines())} rows")


def current(root: Path, path: Path) -> list[dict]:
    """The rows of a file under results/ that belong to the problems as the manifest has them."""
    now = {p["id"]: p["sha256"] for p in json.loads(MANIFEST.read_text())["problems"]}
    return [r for r in map(json.loads, path.read_text().splitlines()) if now.get(r["id"]) == r["sha256"]]


def report(root: Path) -> None:
    for path in sorted(out_dir(root).glob("planner_alone_*.jsonl")):
        rows = current(root, path)
        print(f"{path.name}: {len(rows)} rows\n\ndomain | small | medium | large | plan lengths")
        for d in SPEC:
            cells = []
            for s in SIZES:
                r = [x for x in rows if x["domain"] == d and x["size"] == s]
                cells.append(f"{sum(x['status'] == 'solved' for x in r)}/{len(r)}")
            n = sorted(len(x["plan"]) for x in rows if x["domain"] == d and x.get("plan"))
            print(" | ".join([d, *cells, f"{n[0]} to {n[-1]}" if n else "-"]))
        plans = [x for x in rows if x.get("plan")]
        print("\nstatus:", dict(Counter(x["status"] for x in rows)))
        print("plans:", len(plans), "| validator accepts", sum(x["valid"] is True for x in plans),
              "| VAL accepts", sum(x["val"] == "accepts" for x in plans))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("fetch", "write", "build", "planner", "report"))
    ap.add_argument("--tools-commit", default="eb39bb8")
    ap.add_argument("--only", choices=tuple(SPEC), help="planner: one domain")
    a = ap.parse_args()
    root = main_checkout()
    if a.command == "fetch":
        fetch(root)
    elif a.command == "write":
        if MANIFEST.exists():
            raise SystemExit("HALT: the manifest exists; the problems are fixed. Use `build`")
        MANIFEST.write_text(json.dumps(manifest_of(generate(root)), indent=1) + "\n")
        print(f"wrote {MANIFEST.name}")
    elif a.command == "build":
        if manifest_of(generate(root)) != json.loads(MANIFEST.read_text()):
            raise SystemExit("HALT: the generated files differ from the manifest")
        print(f"{len(load(root))} problems, equal to the manifest: {out_dir(root)}")
    elif a.command == "planner":
        planner(root, a.tools_commit, a.only)
    else:
        report(root)


if __name__ == "__main__":
    main()
