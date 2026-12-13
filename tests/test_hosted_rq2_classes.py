"""Pure helpers of tools/reanalysis/hosted_rq2_classes.py (no data needed)."""
from collections import Counter

from tools.reanalysis import hosted_rq2_classes as H


def test_tool_names_reads_a_list_and_a_stored_string():
    calls = [{"name": "classic_planner", "arguments": {}}, {"name": "validate_plan"}]
    assert H.tool_names({"tool_calls": calls}) == ["classic_planner", "validate_plan"]
    assert H.tool_names({"tool_calls": str(calls)}) == ["classic_planner", "validate_plan"]
    assert H.tool_names({"tool_calls": None}) == []
    assert H.tool_names({}) == []


def test_trial_key_uses_an_empty_plan_label_when_none_is_stored():
    res = {"task": "solve", "domain_name": "barman", "problem_name": "p01",
           "prompt_variant": 12}
    assert H.trial_key(res) == ("solve", "barman", "p01", "", 12)
    assert H.trial_key({**res, "plan_label": "v1"}) == ("solve", "barman", "p01", "v1", 12)


def test_listed_orders_by_count_and_shows_a_dash_for_nothing():
    assert H.listed(Counter({"validate_plan": 3, "save_plan": 1})) == "`validate_plan` 3; `save_plan` 1"
    assert H.listed(Counter()) == "–"


def test_render_gives_one_row_per_class_and_names_the_other_tools():
    cells = {("solve", "right_plus"): {"n": 4, "right": 3, "wrong_length": 1, "right_no_tools": 2,
                                       "added": Counter({"validate_plan": 4}), "sets": Counter()},
             ("solve", "other_only"): {"n": 2, "right": 2, "wrong_length": 0, "right_no_tools": 1,
                                       "added": Counter({"numeric_planner": 2}),
                                       "sets": Counter({"numeric_planner": 2})}}
    md = H.render([{"run": "A", "model": "GPT 6.2 Sol", "cells": cells}])
    assert "| GPT 6.2 Sol | solve | right + other | 4 | 3 | 1 | 1 | 2 |" in md
    assert "| GPT 6.2 Sol | solve | right + other | 4 | `validate_plan` 4 |" in md
    assert "| GPT 6.2 Sol | solve | other only | 2 | `numeric_planner` 2 |" in md
