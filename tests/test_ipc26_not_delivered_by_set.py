"""The generator of the undelivered planner plans reads Table tab:ipc26 of the paper."""
import gzip
import json

import pytest

from tools.reanalysis import ipc26_not_delivered_by_set as G


def test_the_paper_table_gives_twelve_pairs():
    counts = G.paper_counts((G.REPO / "paper" / "main.tex").read_text())
    assert len(counts) == 12
    assert counts[("Sonnet", "steered")] == (102, 27) and counts[("GPT", "plain")] == (4, 0)


def write(folder, model, arm, lost_on_set):
    rows = []
    for i in range(260):
        s = "2048" if i < 20 else "other"
        valid = i < 30
        rows.append({"model": model, "arm": arm, "set": s, "instance": f"{s}/p{i}",
                     "planner_plan_valid": valid,
                     "right": not (valid and i < lost_on_set)})
    with gzip.open(folder / f"{model}__{arm}.jsonl.gz".replace(" ", "_"), "wt") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def test_the_count_splits_by_the_set(tmp_path):
    for model, _ in G.MODELS:
        for arm, _ in G.ARMS:
            write(tmp_path, model, arm, lost_on_set=5)
    rows = G.count(tmp_path)
    assert len(rows) == 12
    assert rows[0]["all"] == (30, 5) and rows[0]["without"] == (10, 0)


def test_a_missing_arm_halts(tmp_path):
    with pytest.raises(SystemExit):
        G.count(tmp_path)
