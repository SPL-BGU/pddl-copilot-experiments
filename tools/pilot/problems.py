#!/usr/bin/env python3
"""The 24 problems of the pilot (roadmap item 4), none of them in the benchmark.

    python -m tools.pilot.problems write   # the manifest, from the files on disk
    python -m tools.pilot.problems check   # the files on disk against the manifest

Classical, 12: four domains of the IPC 2023 learning track, three of IPC's own testing problems
each. The benchmark uses newly generated problems of these domains, never IPC's own.
Numeric, 12: four problems of each of two `-opt` sets of IPC 2026, which the benchmark leaves
out, and the fifth problem of four small domains that leave the benchmark. The set
`onlycraft-opt` is not used: its small problems are close variants of benchmark problems.

The picks are by position in each set. The planner's earlier times on the `-opt` sets were known
when they were made: it solved p12, p17 and p22 within 120 s, and neither p27 nor any problem of
`sailing-wind-opt`, so the pilot holds instances on which a planner call fails.

Comments are removed from every file, as in the benchmark. The manifest holds the sha256 of the
original file and of the text that is used. The IPC files are not in git (the 2023 source has no
licence file); they are looked up in the main checkout.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
MANIFEST = Path(__file__).with_name("problems.json")
IPC23_DOMAINS = "external/ipc2023-learning/{d}/domain.pddl"
IPC23_PROBLEMS = "results/d5b-ground-truth/ipc_repro"
IPC26 = "external/ipc2026-numeric/dataset"
LADDER = REPO / "tools" / "d5b" / "manifest.json"       # the sha256 of the four domain files

CLASSICAL = {d: ("easy/p10", "easy/p25", "medium/p05")
             for d in ("blocksworld", "miconic", "rovers", "satellite")}
NUMERIC = {"rainbowttles-opt": ("p12", "p17", "p22", "p27"),
           "sailing-wind-opt": ("problem_0", "problem_5", "problem_10", "problem_15")}
SMALL = ("counters", "delivery", "drone", "farmland")


def strip_comments(text: str) -> str:
    lines = (re.sub(r";.*", "", line).rstrip() for line in text.splitlines())
    return "\n".join(line for line in lines if line.strip()) + "\n"


def sha(text: str | bytes) -> str:
    return hashlib.sha256(text.encode() if isinstance(text, str) else text).hexdigest()


def main_checkout() -> Path:
    out = subprocess.run(["git", "-C", str(REPO), "rev-parse", "--path-format=absolute",
                          "--git-common-dir"], capture_output=True, text=True, check=True)
    return Path(out.stdout.strip()).parent


def picks(root: Path) -> list[dict]:
    """id, track, set, name and the two source files of each problem, in a fixed order."""
    out = []
    for d, names in CLASSICAL.items():
        for n in names:
            hits = sorted((root / IPC23_PROBLEMS).glob(f"**/{d}/{n}.pddl"))
            out.append(("classical", d, n.replace("/", "-"), root / IPC23_DOMAINS.format(d=d),
                        hits[0] if len(hits) == 1 else root / IPC23_PROBLEMS / d / f"{n}.pddl"))
    for s, names in NUMERIC.items():
        domains = sorted((root / IPC26 / s).glob("domain*.pddl"))
        for n in names:
            out.append(("numeric", s, n, domains[0] if domains else root / IPC26 / s / "domain.pddl",
                        root / IPC26 / s / "instances" / f"{n}.pddl"))
    for d in SMALL:
        folder = REPO / "domains" / "numeric" / d
        out.append(("numeric", d, "p05", folder / "domain.pddl", folder / "p05.pddl"))
    return [dict(id=f"q{i:02}", track=t, set=s, name=n, domain=dom, problem=prob)
            for i, (t, s, n, dom, prob) in enumerate(out, 1)]


def halt(root: Path) -> None:
    missing = sorted({str(p[k].relative_to(root)) for p in picks(root)
                      for k in ("domain", "problem") if not p[k].is_file()})
    raise SystemExit(f"HALT: no {MANIFEST.name}; run `write` first. Files not on disk: "
                     + (", ".join(missing) or "none"))


def load(root: Path | None = None, check: bool = True,
         tracks=("classical", "numeric")) -> list[dict]:
    """The problems with their texts, comments removed. Halts on a missing or changed file."""
    root = root or main_checkout()
    check = check and (MANIFEST.exists() or halt(root))
    listed = {p["id"]: p for p in json.loads(MANIFEST.read_text())} if check else {}
    ladder = {k: v["sha256"] if isinstance(v, dict) else v
              for k, v in json.loads(LADDER.read_text())["domain_files"].items()}
    out, bad = [], []
    for p in picks(root):
        if p["track"] not in tracks:
            continue
        rec = {k: p[k] for k in ("id", "track", "set", "name")}
        for part in ("domain", "problem"):
            path: Path = p[part]
            if not path.is_file():
                bad.append(f"{p['id']}: no file {path}")
                continue
            raw = path.read_bytes()
            text = strip_comments(raw.decode("utf-8"))
            rec.update({f"{part}_text": text, f"{part}_source_sha256": sha(raw),
                        f"{part}_sha256": sha(text)})
            if part == "domain" and p["track"] == "classical" and sha(raw) != ladder[p["set"]]:
                bad.append(f"{p['id']}: {path} is not the recorded domain file")
        if check and any(listed.get(p["id"], {}).get(k) != v for k, v in rec.items()
                         if not k.endswith("_text")):
            bad.append(f"{p['id']}: differs from the manifest")
        out.append(rec)
    if bad:
        raise SystemExit("HALT: " + "\n  ".join(bad))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("write", "check"))
    if ap.parse_args().command == "write":
        rows = [{k: v for k, v in p.items() if not k.endswith("_text")} for p in load(check=False)]
        MANIFEST.write_text(json.dumps(rows, indent=1) + "\n")
        print(f"{len(rows)} problems written to {MANIFEST.name}")
    else:
        print(f"{len(load())} problems, all as listed")


if __name__ == "__main__":
    sys.exit(main())
