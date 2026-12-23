#!/usr/bin/env python3
"""A known plan for every classical problem that the planner alone did not solve.

    python -m tools.benchmark.known_plans

A planner that runs out of time does not show that a problem has a solution, and the benchmark
may not ask for a plan that does not exist. Each function below builds a plan for one domain by
a simple method (no search, or a search over a small space); the plan counts only when both the
validator and VAL accept it. The plans are written beside the planner's and are not short.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import deque

from tools.benchmark import classical as C
from tools.pilot.problems import main_checkout


def facts(problem: str) -> tuple[list[tuple], list[tuple], dict]:
    """The initial atoms, the goal atoms, and the objects of each type."""
    text = problem.lower()
    i, g = text.index("(:init"), text.index("(:goal")
    atoms = lambda s: [tuple(a.split()) for a in re.findall(r"\(([^()]+)\)", s)]  # noqa: E731
    types, names = {}, []
    words = re.search(r"\(:objects([^()]*)\)", text).group(1).split()
    k = 0
    while k < len(words):
        if words[k] == "-":
            types.setdefault(words[k + 1], []).extend(names)
            names, k = [], k + 2
        else:
            names.append(words[k])
            k += 1
    return atoms(text[i + 6:g]), atoms(text[g + 6:]), types


def pairs(atoms: list[tuple], name: str) -> dict:
    return {a[1]: a[2] for a in atoms if a[0] == name}


def path(start, goals, near) -> list:
    """Shortest path from `start` to one of `goals`; `near(x)` gives the next places."""
    before, queue = {start: None}, deque([start])
    while queue:
        x = queue.popleft()
        if x in goals:
            out = [x]
            while before[out[-1]] is not None:
                out.append(before[out[-1]])
            return out[::-1]
        for y in near(x):
            if y not in before:
                before[y] = x
                queue.append(y)
    raise ValueError("no path")


def blocksworld(init, goal, _):
    """Everything on the table, then the goal's towers from below."""
    on, want, plan = pairs(init, "on"), pairs(goal, "on"), []
    while on:
        for b in sorted(set(on) - set(on.values())):
            plan += [f"(unstack {b} {on.pop(b)})", f"(putdown {b})"]
    done = {a[1] for a in goal if a[0] == "on-table"} | (set(want.values()) - set(want))
    while want:
        for b in sorted(b for b, u in want.items() if u in done):
            plan += [f"(pickup {b})", f"(stack {b} {want.pop(b)})"]
            done.add(b)
    return plan


def childsnack(init, goal, types):
    """One tray, a sandwich at a time, the children who cannot eat gluten first."""
    has = lambda n: [a[1] for a in init if a[0] == n]  # noqa: E731
    waiting, allergic = pairs(init, "waiting"), set(has("allergic_gluten"))
    free_b, free_c = has("no_gluten_bread"), has("no_gluten_content")
    bread = free_b + [b for b in has("at_kitchen_bread") if b not in free_b]
    content = free_c + [c for c in has("at_kitchen_content") if c not in free_c]
    sandwiches, tray, plan = has("notexist"), types["tray"][0], []
    for child in sorted((a[1] for a in goal), key=lambda c: (c not in allergic, c)):
        kind = "_no_gluten" if child in allergic else ""
        s, b, c, p = sandwiches.pop(0), bread.pop(0), content.pop(0), waiting[child]
        plan += [f"(make_sandwich{kind} {s} {b} {c})", f"(put_on_tray {s} {tray})",
                 f"(move_tray {tray} kitchen {p})",
                 f"(serve_sandwich{kind} {s} {child} {tray} {p})", f"(move_tray {tray} {p} kitchen)"]
    return plan


def ferry(init, goal, _):
    """The cars one after another."""
    at, want, plan = pairs(init, "at"), pairs(goal, "at"), []
    here = next(a[1] for a in init if a[0] == "at-ferry")
    for car, to in sorted(want.items()):
        if at[car] == to:
            continue
        if here != at[car]:
            plan.append(f"(sail {here} {at[car]})")
        plan += [f"(board {car} {at[car]})", f"(sail {at[car]} {to})", f"(debark {car} {to})"]
        here = to
    return plan


def spanner(init, goal, types):
    """Along the one-way path, taking every spanner; the nuts are at its end."""
    man, at = types["man"][0], pairs(init, "at")
    nuts = [a[1] for a in goal if a[0] == "tightened"]
    links = {}
    for a in init:
        if a[0] == "link":
            links.setdefault(a[1], []).append(a[2])
    way, plan, carried = path(at[man], {at[nuts[0]]}, lambda x: links.get(x, [])), [], []
    for k, place in enumerate(way):
        if k:
            plan.append(f"(walk {way[k - 1]} {place} {man})")
        for s in types["spanner"]:
            if at[s] == place:
                plan.append(f"(pickup_spanner {place} {s} {man})")
                carried.append(s)
    return plan + [f"(tighten_nut {at[n]} {s} {man} {n})" for n, s in zip(nuts, carried)]


def floortile(init, goal, types):
    """Column after column, each from the row farthest from the one that stays unpainted, so that
    no robot is ever shut in. Before each stroke all
    robots move together, by a search over their joint places: one stands beside the tile and
    none stands on it."""
    want = pairs(goal, "painted")
    near = {}          # tile -> {neighbour: the action's direction}
    for a in init:
        if a[0] in ("up", "down", "left", "right"):
            near.setdefault(a[2], {})[a[1]] = a[0]
    at, colour = pairs(init, "robot-at"), pairs(init, "robot-has")
    robots, plan, painted = sorted(at), [], set()
    place = tuple(at[r] for r in robots)
    rc = lambda t: tuple(int(x) for x in t.split("_")[1:])  # noqa: E731
    tile = {rc(t): t for t in types["tile"]}
    rows, columns = sorted({r for r, _ in tile}), sorted({c for _, c in tile})
    base = next(r for r in rows if all(tile[r, c] not in want for c in columns))

    def together(ready):
        before, queue = {place: None}, deque([place])
        while queue:
            now = queue.popleft()
            if ready(now):
                acts = []
                while before[now]:
                    now, act = before[now]
                    acts.append(act)
                return acts[::-1]
            for k, here in enumerate(now):
                for to, way in near[here].items():
                    new = now[:k] + (to,) + now[k + 1:]
                    if to not in painted and to not in now and new not in before:
                        before[new] = (now, (k, here, to, way))
                        queue.append(new)
        raise ValueError("no joint path")

    for c in columns:
        for r in sorted((r for r in rows if tile[r, c] in want), key=lambda r: -abs(r - base)):
            t, stand = tile[r, c], tile[r + (1 if base > r else -1), c]
            for k, here, to, way in together(lambda now: stand in now and t not in now):
                plan.append(f"(move_{way} {robots[k]} {here} {to})")
                place = place[:k] + (to,) + place[k + 1:]
            robot = robots[place.index(stand)]
            if colour[robot] != want[t]:
                plan.append(f"(change_color {robot} {colour[robot]} {want[t]})")
                colour[robot] = want[t]
            plan.append(f"(paint_{near[stand][t]} {robot} {t} {stand} {want[t]})")
            painted.add(t)
    return plan


def rovers(init, goal, _):
    """The goals one after another, each by the first rover that can do all of it."""
    S = set(init)
    of = lambda n: [a[1:] for a in init if a[0] == n]  # noqa: E731
    at, store = pairs(init, "at"), {r: s for s, r in of("store_of")}
    moves, seen, plan, full = {}, set(of("visible")), [], set()
    for r, a, b in of("can_traverse"):
        if (a, b) in seen:
            moves.setdefault((r, a), []).append(b)
    lander, base = of("at_lander")[0]
    report = {x for x, y in seen if y == base}

    def way(r, start, goals):
        return path(start, set(goals), lambda x: moves.get((r, x), []))

    def options(g):
        """Lists of (places to reach, action to do there) for a goal, one per rover and camera."""
        if g[0] in ("communicated_soil_data", "communicated_rock_data"):
            kind = g[0].split("_")[1]
            for (r,) in of(f"equipped_for_{kind}_analysis"):
                yield r, [({g[1]}, lambda x, r=r: f"(sample_{kind} {r} {store[r]} {x})"),
                          (report, lambda x, r=r: f"(communicate_{kind}_data {r} {lander} {g[1]} {x} {base})")]
        else:
            _, o, mode = g
            for cam, r in of("on_board"):
                if ("supports", cam, mode) in S and ("equipped_for_imaging", r) in S:
                    for t in (t for c, t in of("calibration_target") if c == cam):
                        sees = lambda x: {w for q, w in of("visible_from") if q == x}  # noqa: E731
                        yield r, [(sees(t), lambda x, r=r, c=cam, t=t: f"(calibrate {r} {c} {t} {x})"),
                                  (sees(o), lambda x, r=r, c=cam: f"(take_image {r} {x} {o} {c} {mode})"),
                                  (report, lambda x, r=r: f"(communicate_image_data {r} {lander} {o} {mode} {x} {base})")]

    for g in goal:
        if g[0] == "and":
            continue
        for r, stages in options(g):
            here, steps = at[r], []
            try:
                for places, act in stages:
                    w = way(r, here, places)
                    steps += [f"(navigate {r} {a} {b})" for a, b in zip(w, w[1:])]
                    here = w[-1]
                    if act(here).startswith("(sample") and r in full:
                        steps.append(f"(drop {r} {store[r]})")
                    steps.append(act(here))
            except ValueError:
                continue
            if any(s.startswith("(sample") for s in steps):
                full.add(r)
            at[r] = here
            plan += steps
            break
        else:
            raise ValueError(f"no rover can do {g}")
    return plan


def sokoban(init, goal, _):
    """A complete search over the robot's and the boxes' places."""
    beside = {}
    for a in init:
        if a[0] == "adjacent":
            beside.setdefault(a[1], {})[a[3]] = a[2]
    boxes = tuple(sorted((a[1], a[2]) for a in init if a[0] == "at"))
    free = {a[1] for a in init if a[0] == "clear"} | {p for _, p in boxes}
    want = {(a[1], a[2]) for a in goal if a[0] == "at"}
    first = (next(a[1] for a in init if a[0] == "at-robot"), boxes)
    before, queue = {first: None}, deque([first])
    while queue:
        state = queue.popleft()
        robot, boxes = state
        if want <= set(boxes):
            plan = []
            while before[state]:
                state, act = before[state]
                plan.append(act)
            return plan[::-1]
        where = {p: b for b, p in boxes}
        for d, to in beside.get(robot, {}).items():
            if to in where:
                far = beside.get(to, {}).get(d)
                if far not in free or far in where:
                    continue
                new = (to, tuple(sorted((b, far if p == to else p) for b, p in boxes)))
                act = f"(push {robot} {to} {far} {d} {where[to]})"
            elif to in free:
                new, act = (to, boxes), f"(move {robot} {to} {d})"
            else:
                continue
            if new not in before:
                before[new] = (state, act)
                queue.append(new)
    raise ValueError("no solution: the whole space was searched")


METHODS = {f.__name__: f for f in (blocksworld, childsnack, ferry, spanner, floortile, rovers, sokoban)}


def main() -> None:
    from tools.trials import toolbox
    from tools.trials.grade import Grader
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tools-commit", default="eb39bb8")
    ap.add_argument("--every", action="store_true", help="also the problems that the planner solved")
    a = ap.parse_args()
    root = main_checkout()
    grader = Grader(root, toolbox.check(root, a.tools_commit), C.out_dir(root) / "known-plans")
    if grader.val_cmd is None:
        raise SystemExit("HALT: VAL is not on this machine; a plan needs two programs")
    runs = C.out_dir(root) / f"planner_alone_{C.PLANNER_LIMIT_S}s_{a.tools_commit[:7]}.jsonl"
    solved = {r["id"] for r in map(json.loads, runs.read_text().splitlines()) if r["status"] == "solved"}
    out, bad = [], []
    for p in C.load(root):
        if (p["id"] in solved and not a.every) or p["domain"] not in METHODS:
            if p["id"] not in solved:
                bad.append(f"{p['id']}: no method for {p['domain']}")
            continue
        try:
            plan = METHODS[p["domain"]](*facts(p["problem_text"]))
            verdict = grader.valid(p, plan)
        except (ValueError, KeyError, IndexError, StopIteration) as e:
            plan, verdict = [], {"valid": None, "val": f"{type(e).__name__}: {e}"}
        ok = verdict["valid"] is True and verdict["val"] == "accepts"
        print(f"{p['id']}: {len(plan)} actions, {verdict}", flush=True)
        if ok:
            out.append({"id": p["id"], "sha256": p["sha256"], "plan": plan, **verdict})
        else:
            bad.append(f"{p['id']}: {verdict}")
    path_ = C.out_dir(root) / ("known_plans_every.jsonl" if a.every else "known_plans.jsonl")
    path_.write_text("".join(json.dumps(r) + "\n" for r in out))
    print(f"{len(out)} plans accepted by both programs: {path_}")
    if bad:
        raise SystemExit("HALT: no accepted plan for\n  " + "\n  ".join(bad))


if __name__ == "__main__":
    main()
