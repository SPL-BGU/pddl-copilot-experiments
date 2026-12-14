"""Requests that an arm sends more than once: the groups, the split groups, the five runs."""
import pytest

from tools.reanalysis import hosted_repeated_requests as G


def arm(split_plan: int = 0, wrong_domain_p01: int = 0):
    """One arm of 4,560 trials with the repeated requests of the benchmark.

    `split_plan` problems have one wrong answer among the five copies of their valid plan
    (label v1); `wrong_domain_p01` valid domains are graded wrong with problem p01."""
    first, grades, n = {}, {}, 0

    def add(key, h, right=True):
        nonlocal n
        n += 1
        first[key] = (h, f"resp{n}")
        grades[key] = right

    doms = [f"d{i:02d}" for i in range(20)]
    probs = [f"p{i:02d}" for i in range(1, 6)]
    for v in (11, 12, 13):
        for di, d in enumerate(doms):
            add(("validate_domain", d, "domain_neg", "", v), f"neg-{d}-{v}")
            for p in probs:
                wrong = p == "p01" and di < wrong_domain_p01 and v == 11
                add(("validate_domain", d, p, "", v), f"dom-{d}-{v}", not wrong)
                add(("solve", d, p, "", v), f"solve-{d}-{p}-{v}")
                add(("simulate", d, p, "", v), f"sim-{d}-{p}-{v}")
                add(("validate_problem", d, p, "", v), f"prob-{d}-{p}-{v}")
                add(("validate_problem", d, p + "_neg", "", v), f"probneg-{d}-{p}-{v}")
                i = di * 5 + probs.index(p)
                for j in range(1, 6):
                    # one problem has two valid plans: its fifth copy is another request
                    other = d == "d00" and p == "p01" and j == 5
                    h = f"plan-{d}-{p}-{v}" + ("-other" if other else "")
                    add(("validate_plan", d, p, f"v{j}", v), h,
                        not (j == 1 and i < split_plan and v == 11))
                    add(("validate_plan", d, p, f"b{j}", v), f"broken-{d}-{p}-{j}-{v}")
    return first, grades


def test_the_groups_and_the_split_groups_are_counted():
    first, grades = arm(split_plan=7, wrong_domain_p01=3)
    res = G.analyse(first, grades, "test")
    assert (res["validate_plan"]["groups"], res["validate_plan"]["trials"]) == (300, 1497)
    assert (res["validate_domain"]["groups"], res["validate_domain"]["trials"]) == (60, 300)
    assert res["validate_plan"]["split"] == 7 and res["validate_domain"]["split"] == 3


def test_the_copies_are_read_as_five_runs():
    first, grades = arm(split_plan=6, wrong_domain_p01=3)
    res = G.analyse(first, grades, "test")
    # run v1 has 6 wrong of 300, the other runs none; run p01 has 3 wrong of 60
    assert res["validate_plan"]["low"] == pytest.approx(98.0)
    assert res["validate_plan"]["range"] == pytest.approx(2.0)
    assert res["validate_domain"]["range"] == pytest.approx(5.0)


def test_a_shared_response_halts():
    first, grades = arm()
    a = ("validate_domain", "d00", "p01", "", 11)
    b = ("validate_domain", "d00", "p02", "", 11)
    first[b] = (first[b][0], first[a][1])
    with pytest.raises(SystemExit):
        G.analyse(first, grades, "test")


def test_a_repeat_in_another_task_halts():
    first, grades = arm()
    a = ("solve", "d00", "p01", "", 11)
    b = ("solve", "d00", "p02", "", 11)
    first[b] = (first[a][0], first[b][1])
    with pytest.raises(SystemExit):
        G.analyse(first, grades, "test")
