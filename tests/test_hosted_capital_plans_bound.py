"""The bound on the validator's capital-letter fault counts wrong plans with a capital."""
import gzip
import json

import pytest

from tools.reanalysis import hosted_capital_plans_bound as G


def test_a_capital_inside_an_action_is_seen():
    assert G.writes_a_capital("(turn_to satellite0 Star0 phenomenon1)")
    assert not G.writes_a_capital("The plan is:\n(turn_to satellite0 star0 phenomenon1)")
    assert not G.writes_a_capital(None)


def test_the_count_keeps_to_the_two_domains(tmp_path):
    for m in G.MODELS:
        for a in G.ARMS:
            with gzip.open(tmp_path / f"{m}__{a}.jsonl.gz".replace(" ", "_"), "wt") as fh:
                for i in range(300):
                    dom = "satellite" if i < 30 else "barman"
                    fh.write(json.dumps({"model": m, "arm": a, "task": "solve", "domain": dom,
                                         "right": i >= 4, "answer": "(go A)" if i < 2 else "(go a)"}) + "\n")
    rows = G.count(tmp_path)
    assert len(rows) == 20 and (rows[0]["n"], rows[0]["wrong"], rows[0]["capital"]) == (30, 4, 2)


def test_a_missing_arm_halts(tmp_path):
    with pytest.raises(SystemExit):
        G.count(tmp_path)
