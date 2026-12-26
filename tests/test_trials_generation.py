"""Plan generation on the benchmark, offline: no gateway, no tool server."""
import json
from pathlib import Path

from tools.trials import generation as GEN
from tools.trials import run as RUN
from tools.trials import settings as S


def test_the_numeric_manifest_holds_the_track():
    ids = json.loads(GEN.NUMERIC.read_text())
    assert len(ids) == 260 and len({i.split("_")[1] for i in ids}) == 13
    assert all(len(v) == 2 and all(len(x) == 64 for x in v) for v in ids.values())
    # the instances of the validation items are among them, with the same text
    items = json.loads(GEN.B.MANIFEST.read_text())["items"]
    for i in items:
        if i["track"] == "numeric" and i["valid"] and i["task"] == "problem validation":
            assert ids["n_" + i["from"].replace("/", "_")][1] == i["sha256"]


def test_the_benchmark_has_folders_of_its_own_and_the_pilots_stay():
    d = lambda **k: RUN.cell_dir(Path("r"), "abcdef0", 1, "llm", S.BY_NAME["T+R"], **k)  # noqa: E731
    assert d() == Path("r/results/trials/abcdef0/sample1/llm_T_R")
    assert d(items="benchmark") == Path("r/results/trials/abcdef0/sample1/benchmark/plan-generation/llm_T_R")


def test_report_splits_the_sizes_and_the_tracks():
    row = {"llm": "l", "setting": "T", "delivered_valid": True, "planner_called": True,
           "planner_plan_valid": True, "llm_validated": False, "ending": "answer", "n_requests": 2,
           "output_tokens": 5}
    lines = GEN.report_lines([{**row, "track": "numeric", "size": None, "delivered_valid": False},
                              {**row, "track": "classical", "size": "large"},
                              {**row, "track": "classical", "size": "small"}])
    assert [x.split(" | ")[0] for x in lines] == ["classical, small", "classical, large", "numeric"]
    assert lines[2].split(" | ")[3:8] == ["1", "0", "1", "1", "1"]
