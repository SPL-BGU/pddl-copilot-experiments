#!/usr/bin/env python3
"""The items of plan, problem and domain validation (roadmap item 6), on both tracks.

    python -m tools.benchmark.validation write [--tools-commit C]   # once; needs VAL
    python -m tools.benchmark.validation build                      # from the manifest; no validator
    python -m tools.benchmark.validation report

An invalid item is a valid one with ONE edit. An item enters only when two programs agree on it,
the validator of the tools copy and KCL VAL:
  valid     both accept it
  file      both reject the edited file, and the validator's report names what was edited
  plan      both stop at the same step of the edited plan, on an unmet precondition, in the
            second half of the plan
For blocksworld, which has no types, VAL checks a copy with one type for everything (`Val.typed`).
The kinds of edit are spread evenly. What two programs could not confirm is left out and listed.

Items. Classical: every one of the 150 problems, with one valid and one invalid file and one valid
and one invalid plan. Numeric: up to five instances of each set of IPC 2026, spread over the
lengths of the planner's plans; plans only where the planner alone solved the instance and both
programs accept its plan; no set that VAL cannot read. Domains: each once valid, twice invalid.
Each valid plan appears once.

`manifest_validation.json` holds for each item the file it comes from, the edit as a patch, and
checksums; `reference_plans.json` holds the valid plans, which our own programs made. `build`
needs only these and the two sources.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import random
import re
import subprocess
import tempfile
import threading
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from tools.benchmark import classical as C
from tools.benchmark import mutations as H
from tools.pilot.problems import main_checkout, strip_comments
from tools.reanalysis.ipc26_val_delivered import VAL_REL, VAL_SHA256

HERE = Path(__file__).parent
MANIFEST = HERE / "manifest_validation.json"
PLANS = HERE / "reference_plans.json"
IPC26 = Path("external/ipc2026-numeric")
NOT_READ_BY_VAL = ("factory-robot",)
PER_SET = 5
PLAN_EDITS = ("delete", "swap", "replace_object", "replace_action")
PLACES = 40                       # places tried for one kind of edit on one plan
TRIES = 12                        # seeds tried for one kind of edit on one file


def sha(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def rng_of(*parts) -> random.Random:
    return random.Random(int(sha(":".join(map(str, parts)))[:12], 16))


def patch(old: str, new: str) -> list:
    """[start, end, text]: `new` is `old` with old[start:end] replaced by the text."""
    a = 0
    while a < min(len(old), len(new)) and old[a] == new[a]:
        a += 1
    b = 0
    while b < min(len(old), len(new)) - a and old[-1 - b] == new[-1 - b]:
        b += 1
    return [a, len(old) - b, new[a:len(new) - b]]


def apply(old: str, p: list) -> str:
    return old[:p[0]] + p[2] + old[p[1]:]


# --- the two programs ---------------------------------------------------------------------

class Validator:
    """The plugin's own tools, one process a thread."""
    def __init__(self, plugins: Path):
        self.plugins, self.local, self.all = plugins, threading.local(), []

    def ask(self, tool: str, *args: str) -> dict:
        p = getattr(self.local, "p", None)
        if p is None:
            p = self.local.p = subprocess.Popen(
                [str(self.plugins / "pddl-validator/.venv/bin/python"),
                 str(HERE / "validator_worker.py"), str(self.plugins)],
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
            self.all.append(p)
        p.stdin.write(json.dumps({"tool": tool, "args": args}) + "\n")
        p.stdin.flush()
        return json.loads(p.stdout.readline())

    def file(self, domain: str, problem: str | None = None) -> dict:
        return self.ask("validate_domain", domain) if problem is None else \
            self.ask("validate_problem", domain, problem)

    def plan(self, domain: str, problem: str, plan: str) -> dict:
        """{"valid", "step"}: the step at which an unmet precondition stops the plan, or None."""
        out = self.ask("validate_plan", domain, problem, plan)
        m = re.search(r"Step (\d+): \([^\n]*\)\s*✗ PRECONDITION FAILURE", str(out.get("report")))
        return {"valid": out.get("valid"), "step": int(m.group(1)) if m else None}

    def close(self):
        for p in self.all:
            p.stdin.close()
            p.wait()


class Val:
    ERRORS = ("Problem in domain definition!", "Type problem in domain description!",
              "Type problem in problem specification!", "Parser failed to read file!",
              "Error in type-checking!")

    def __init__(self, root: Path):
        binary = root / VAL_REL
        if not binary.is_file() or hashlib.sha256(binary.read_bytes()).hexdigest() != VAL_SHA256:
            raise SystemExit("HALT: VAL is not on this machine; an item needs two programs")
        self.cmd = (["arch", "-x86_64"] if platform.machine() == "arm64" else []) + [str(binary)]

    def run(self, *texts: str) -> str:
        with tempfile.TemporaryDirectory(prefix="benchmark-val-") as td:
            files = []
            for k, t in enumerate(texts):
                files.append(Path(td) / f"{k}.pddl")
                files[-1].write_text(t)
            r = subprocess.run([*self.cmd, "-v", *map(str, files)], capture_output=True, text=True,
                               errors="replace", timeout=600)
            crashed = r.returncode < 0 or r.returncode >= 128
            return r.stdout + r.stderr + ("\nCRASHED" if crashed else "")

    @staticmethod
    def typed(domain: str, problem: str) -> tuple[str, str]:
        """VAL checks names, arities and objects only in a domain with types; in blocksworld,
        which has none, it accepts any of these faults. It is given a copy in which everything
        is of the one type `thing`. The copy means the same, and the item is not changed."""
        if re.search(r":typing|:adl|:types", domain, re.I):
            return domain, problem
        head, k, actions = domain.partition("(:action")
        start = head.lower().index("(:predicates")
        reqs = re.sub(r"(\(:requirements[^)]*)\)", r"\1 :typing)\n(:types thing)", head[:start])
        atoms = re.sub(r"(\?[\w-]+)\s*\)", r"\1 - thing)", head[start:])
        actions = re.sub(r"(:parameters\s*\(\s*\?[^)]*)\)", r"\1 - thing)", actions)
        return reqs + atoms + k + actions, re.sub(r"(\(:objects[^)]*)\)", r"\1 - thing)", problem)

    def file(self, domain: str, problem: str) -> bool | None:
        out = self.run(*self.typed(domain, problem))
        if any(e in out for e in self.ERRORS) or re.search(r"\b[Ee]rror", out):
            return False
        return None if "CRASHED" in out else True

    def plan(self, domain: str, problem: str, plan: str) -> dict:
        out = self.run(domain, problem, plan)
        after = out.split("Checking plan:", 1)[1] if "Checking plan:" in out else ""
        if re.search(r"^Plan valid\s*$", after, re.M):
            return {"valid": True, "step": None}
        m = re.search(r"Checking next happening \(time (\d+)\)\s*\n"
                      r"Plan failed because of unsatisfied precondition", after)
        return {"valid": False if after else None, "step": int(m.group(1)) if m else None}


# --- the valid files and plans ------------------------------------------------------------

def classical(root: Path) -> list[dict]:
    """Every problem with its plan: the planner's, else the known one."""
    out_dir = C.out_dir(root)
    plans = {}
    for name in ("known_plans.jsonl", f"planner_alone_{C.PLANNER_LIMIT_S}s_eb39bb8.jsonl"):
        for r in C.current(root, out_dir / name):
            if r.get("plan"):
                plans[r["id"]] = (r["plan"], "known plan" if name.startswith("known") else "planner")
    return [{"id": p["id"], "track": "classical", "group": p["domain"], "domain": p["domain_text"],
             "problem": p["problem_text"], "plan": plans[p["id"]][0], "plan_by": plans[p["id"]][1]}
            for p in C.load(root)]


def numeric_base(root: Path) -> dict[str, tuple[str, str, str]]:
    """key -> (set, domain text, problem text), comments removed, of the 13 sets."""
    from tools.planner_alone import ipc26
    return {x["key"]: (x["set"], strip_comments(Path(x["domain"]).read_text()),
                       strip_comments(Path(x["problem"]).read_text()))
            for x in ipc26.instances(root)}


def spread(xs: list, n: int) -> list:
    """`n` of the sorted `xs`, evenly spread, the first and the last among them."""
    if len(xs) <= n:
        return list(xs)
    return [xs[round(i * (len(xs) - 1) / (n - 1))] for i in range(n)]


def numeric(root: Path) -> list[dict]:
    run = root / "results/planner-alone/ipc26_300s"
    solved = {r["key"]: r["plan"] for r in map(json.loads, (run / "solve.jsonl").read_text().splitlines())
              if r["status"] == "solved"}
    sets: dict[str, list] = {}
    for key, (s, dom, prob) in numeric_base(root).items():
        if s not in NOT_READ_BY_VAL:
            sets.setdefault(s, []).append((key, dom, prob))
    out = []
    for s, xs in sets.items():
        with_plan = sorted((x for x in xs if x[0] in solved), key=lambda x: (len(solved[x[0]]), x[0]))
        chosen = spread(with_plan, PER_SET)
        rest = sorted(x for x in xs if x not in with_plan)
        chosen += spread(rest, PER_SET - len(chosen)) if len(chosen) < PER_SET - 1 else \
            rest[:PER_SET - len(chosen)]
        out += [{"id": "n_" + k.replace("/", "_"), "track": "numeric", "group": s, "key": k,
                 "domain": d, "problem": p, "plan": solved.get(k), "plan_by": "planner"}
                for k, d, p in chosen]
    return out


# --- the edits ----------------------------------------------------------------------------

def plan_text(steps: list[str]) -> str:
    return H.plan_text(H.plan_steps("\n".join(steps)))


def edited_plans(x: dict, kind: str):
    """Edited plans of one kind, the edit in the second half, in a fixed random order."""
    steps, rng = H.plan_steps("\n".join(x["plan"])), rng_of(x["id"], "plan", kind)
    places = list(range(max(2, math.ceil(len(steps) / 2) + 1), len(steps) + 1))
    rng.shuffle(places)
    if kind.startswith("replace"):
        dom = H.read_domain(x["domain"])
        types = H.read_problem(x["problem"], dom).object_types(dom)
    for k in places[:PLACES]:
        if kind == "delete":
            found = [H.plan_delete(steps, k)]
        elif kind == "swap":
            found = [H.plan_swap(steps, k)]
        else:
            how = "sibling_grounding" if kind == "replace_object" else "other_action"
            found = [f for f in H.plan_replacements(steps, k, dom, types) if f[1]["how"] == how]
            rng.shuffle(found)
        for f in found[:3]:
            if f is not None:
                yield H.plan_text(f[0]), f[1]


def invalid_plan(x: dict, first: int, validator: Validator, val: Val) -> dict | None:
    for j in range(len(PLAN_EDITS)):
        kind = PLAN_EDITS[(first + j) % len(PLAN_EDITS)]
        for text, detail in edited_plans(x, kind):
            n = text.count("\n")
            v = val.plan(x["domain"], x["problem"], text)
            if v["valid"] is not False or v["step"] is None or not n / 2 < v["step"] <= n:
                continue
            o = validator.plan(x["domain"], x["problem"], text)
            if o["valid"] is False and o["step"] == v["step"]:
                return {"text": text, "kind": kind, "detail": detail, "fails_at": v["step"], "steps": n}
    return None


def invalid_file(what: str, x: dict, first: int, validator: Validator, val: Val,
                 not_these: tuple = ()) -> dict | None:
    dom = H.read_domain(x["domain"])
    prob = H.read_problem(x["problem"], dom)
    mutators = H.DOMAIN_MUTATORS if what == "domain" else H.PROBLEM_MUTATORS
    kinds = [k for k in mutators if k != "undeclared_function" or x["track"] == "numeric"]
    for j in range(len(kinds)):
        kind = kinds[(first + j) % len(kinds)]
        if kind in not_these:
            continue
        for t in range(TRIES):
            rng = rng_of(x["group"] if what == "domain" else x["id"], what, kind, t)
            m = mutators[kind](dom, rng) if what == "domain" else mutators[kind](dom, prob, rng)
            if m is None:
                break
            d, p = (m.text, x["problem"]) if what == "domain" else (x["domain"], m.text)
            o = validator.file(d) if what == "domain" else validator.file(d, p)
            named = [str(m.detail[k]).lower() for k in ("used", "symbol", "used_object", "used_variable")
                     if m.detail.get(k)]
            if o.get("valid") is False and any(n in str(o.get("report")).lower() for n in named) \
                    and val.file(d, p) is False:
                return {"text": m.text, "kind": kind, "detail": m.detail}
    return None


# --- write, build, report -------------------------------------------------------------------

def make(root: Path, commit: str, base: list[dict] | None = None,
         domains: tuple | None = None) -> tuple[dict, dict]:
    """The items of the problems in `base` (the benchmark's own unless given), with domain items
    of the groups in `domains` (all unless given)."""
    from tools.trials import toolbox
    validator, val = Validator(toolbox.check(root, commit)), Val(root)
    base = base or classical(root) + numeric(root)
    items, left_out, plans = [], [], {}

    def item(task, x, valid, text, **more):
        name = x["group"] if task == "domain" else x["id"]
        n = more.pop("n", None)
        return {"id": f"{task}_{name}_{'valid' if valid else 'invalid'}{'_' + str(n) if n else ''}",
                "task": f"{task} validation", "track": x["track"], "group": x["group"],
                "from": x.get("key") or x["id"], "valid": valid, "sha256": sha(text), **more}

    def one(arg):
        i, x = arg
        got, missed = [], []
        ok = validator.file(x["domain"], x["problem"]).get("valid") is True \
            and val.file(x["domain"], x["problem"]) is True
        if not ok:
            return got, [f"{x['id']}: the valid problem is not accepted by both"], None
        got.append(item("problem", x, True, x["problem"]))
        bad = invalid_file("problem", x, i, validator, val)
        if bad:
            got.append(item("problem", x, False, bad["text"], kind=bad["kind"], detail=bad["detail"],
                            patch=patch(x["problem"], bad["text"])))
        else:
            missed.append(f"{x['id']}: no invalid problem that both reject")
        if not x["plan"]:
            return got, missed, None
        text = plan_text(x["plan"])
        if not (validator.plan(x["domain"], x["problem"], text)["valid"] is True
                and val.plan(x["domain"], x["problem"], text)["valid"] is True):
            return got, missed + [f"{x['id']}: the valid plan is not accepted by both"], None
        got.append(item("plan", x, True, text, steps=text.count("\n"), plan_by=x["plan_by"]))
        bad = invalid_plan(x, i, validator, val)
        if bad:
            got.append(item("plan", x, False, bad["text"], kind=bad["kind"], detail=bad["detail"],
                            fails_at=bad["fails_at"], steps=bad["steps"],
                            patch=patch(text, bad["text"])))
        else:
            missed.append(f"{x['id']}: no invalid plan that both stop at the same step")
        return got, missed, text

    with ThreadPoolExecutor(5) as ex:
        for (got, missed, text), x in zip(ex.map(one, enumerate(base)), base):
            items += got
            left_out += missed
            if text:
                plans[x.get("key") or x["id"]] = text
            print(f"{x['id']}: {len(got)} items{'; ' + '; '.join(missed) if missed else ''}", flush=True)
    groups: dict[str, dict] = {}
    for x in base:
        if domains is None or x["group"] in domains:
            groups.setdefault(x["track"] + x["group"], x)
    for i, x in enumerate(groups.values()):
        if validator.file(x["domain"]).get("valid") is not True:
            left_out.append(f"{x['group']}: the valid domain is not accepted")
            continue
        items.append(item("domain", x, True, x["domain"]))
        used: tuple = ()
        for n in (1, 2):
            bad = invalid_file("domain", x, 2 * i + n - 1, validator, val, used)
            if bad is None:
                left_out.append(f"{x['group']}: no invalid domain {n} that both reject")
                continue
            used += (bad["kind"],)
            items.append(item("domain", x, False, bad["text"], n=n, kind=bad["kind"],
                              detail=bad["detail"], patch=patch(x["domain"], bad["text"])))
    validator.close()
    head = subprocess.run(["git", "-C", str(root / IPC26), "rev-parse", "HEAD"], capture_output=True,
                          text=True).stdout.strip()
    return {"tools_commit": commit, "val_sha256": VAL_SHA256, "ipc2026_commit": head,
            "items": items, "left_out": left_out}, plans


def load(root: Path | None = None) -> list[dict]:
    """Every item with the texts it asks about: `domain`, `problem`, `plan` (None when absent)."""
    root = root or main_checkout()
    man, plans = json.loads(MANIFEST.read_text()), json.loads(PLANS.read_text())
    base = {p["id"]: (p["domain_text"], p["problem_text"]) for p in C.load(root)}
    base |= {k: (d, p) for k, (_, d, p) in numeric_base(root).items()}
    return with_texts(man, plans, base)


def with_texts(man: dict, plans: dict, base: dict) -> list[dict]:
    """The items of a manifest with their texts. Halts when one differs from its checksum."""
    out, bad = [], []
    for it in man["items"]:
        dom, prob = base[it["from"]]
        what = it["task"].split()[0]
        text = {"domain": dom, "problem": prob, "plan": plans.get(it["from"])}[what]
        text = text if it["valid"] else apply(text, it["patch"])
        if sha(text) != it["sha256"]:
            bad.append(f"{it['id']}: differs from the manifest")
        out.append({**it, "domain": text if what == "domain" else dom,
                    "problem": None if what == "domain" else text if what == "problem" else prob,
                    "plan": text if what == "plan" else None})
    if bad:
        raise SystemExit("HALT: " + "\n  ".join(bad))
    return out


def report(manifest: Path = MANIFEST) -> None:
    man = json.loads(manifest.read_text())
    n = Counter((i["task"], i["track"], i["valid"]) for i in man["items"])
    print("task | track | valid | invalid")
    for t, r in sorted({k[:2] for k in n}):
        print(f"{t} | {r} | {n[t, r, True]} | {n[t, r, False]}")
    for t in sorted({i["task"] for i in man["items"]}):
        print(f"{t}: kinds", dict(Counter(i["kind"] for i in man["items"]
                                          if i["task"] == t and not i["valid"])))
    print("left out:", *(man["left_out"] or ["nothing"]), sep="\n  ")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=("write", "build", "report"))
    ap.add_argument("--tools-commit", default="d585ddb")
    a = ap.parse_args()
    if a.command == "write":
        if MANIFEST.exists():
            raise SystemExit("HALT: the manifest exists; the items are fixed. Use `build`")
        man, plans = make(main_checkout(), a.tools_commit)
        MANIFEST.write_text(json.dumps(man, indent=1) + "\n")
        PLANS.write_text(json.dumps(plans, indent=0) + "\n")
        report()
    elif a.command == "build":
        items = load()
        print(f"{len(items)} items, equal to the manifest")
    else:
        report()


if __name__ == "__main__":
    main()
