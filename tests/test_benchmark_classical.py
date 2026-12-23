"""The classical track of the benchmark (roadmap item 6), without the source or a planner."""
import json

import pytest

from tools.benchmark import classical as C


def test_the_plan_of_the_build():
    plan = C.plan_of_build()
    assert len(plan) == 150 and len({p["id"] for p in plan}) == 150
    seeds = {p["seed"] for p in plan}
    assert len(seeds) == 150
    # not the source's seeds, not those of tools/d5b, not the sweep's
    assert not seeds & (set(range(42, 142)) | set(range(1007, 1037)) | set(range(5001, 5211)))
    assert max(seeds) < 9001
    for flags, sizes in C.SPEC.values():
        assert tuple(sizes) == C.SIZES
        assert all(len(v) == 5 and len(set(v)) == 5 for v in sizes.values())
        assert all(len(x) == len(flags.split()) for v in sizes.values() for x in v)


def test_the_manifest_is_the_plan_and_holds_no_problem_twice():
    m = json.loads(C.MANIFEST.read_text())
    assert m["commit"] == C.COMMIT
    keys = ("id", "domain", "size", "params", "seed")
    assert [{k: p[k] for k in keys} for p in m["problems"]] == C.plan_of_build()
    assert len({p["sha256"] for p in m["problems"]}) == 150
    assert max(p["bytes"] for p in m["problems"]) <= C.MAX_BYTES == m["max_bytes"]


def test_body_ignores_name_comments_and_spacing_only():
    a = "(define (problem p-1) ; a comment\n (:domain d) (:init (on a b)))"
    b = "(define (problem other)\n(:domain d)\n  (:init   (ON a b)))"
    assert C.body(a) == C.body(b)
    assert C.body(a) != C.body(b.replace("ON a b", "on b a"))


def test_load_halts_on_a_missing_or_changed_file(tmp_path, monkeypatch):
    man = tmp_path / "m.json"
    monkeypatch.setattr(C, "MANIFEST", man)
    folder = C.out_dir(tmp_path) / "d"
    folder.mkdir(parents=True)
    (folder / "domain.pddl").write_text("D")
    (folder / "small_1.pddl").write_text("P")
    man.write_text(json.dumps({"problems": [{"id": "x", "domain": "d", "file": "d/small_1.pddl",
                                             "sha256": C.sha("P"), "domain_sha256": C.sha("D")}]}))
    assert C.load(tmp_path)[0]["problem_text"] == "P"
    (folder / "small_1.pddl").write_text("changed")
    with pytest.raises(SystemExit, match="differs"):
        C.load(tmp_path)
    (folder / "small_1.pddl").unlink()
    with pytest.raises(SystemExit, match="no file"):
        C.load(tmp_path)
