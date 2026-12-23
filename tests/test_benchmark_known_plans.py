"""The simple planners of tools/benchmark/known_plans.py, on small problems written here."""
import pytest

from tools.benchmark import known_plans as K


def plan(domain, problem):
    return K.METHODS[domain](*K.facts(problem))


def test_blocksworld_takes_all_down_and_builds_from_below():
    p = """(define (problem p) (:domain blocksworld) (:objects b1 b2 b3 - object)
      (:init (arm-empty) (on b1 b2) (on-table b2) (clear b1) (on-table b3) (clear b3))
      (:goal (and (on b3 b2) (on b2 b1))))"""
    assert plan("blocksworld", p) == ["(unstack b1 b2)", "(putdown b1)", "(pickup b2)",
                                      "(stack b2 b1)", "(pickup b3)", "(stack b3 b2)"]


def test_ferry_skips_a_car_that_is_there():
    p = """(define (problem p) (:domain ferry) (:objects car1 car2 - car loc1 loc2 - location)
      (:init (empty-ferry) (at-ferry loc1) (at car1 loc2) (at car2 loc2))
      (:goal (and (at car1 loc1) (at car2 loc2))))"""
    assert plan("ferry", p) == ["(sail loc1 loc2)", "(board car1 loc2)", "(sail loc2 loc1)",
                                "(debark car1 loc1)"]


def sokoban_row(box, goal):
    cells = [f"l{i}" for i in range(1, 6)]
    adj = " ".join(f"(adjacent {a} {b} right) (adjacent {b} {a} left)" for a, b in zip(cells, cells[1:]))
    clear = " ".join(f"(clear {c})" for c in cells if c != box)
    return f"""(define (problem p) (:domain sokoban) (:objects {' '.join(cells)} - location b - box)
      (:init (at-robot l1) (at b {box}) {clear} {adj}) (:goal (and (at b {goal}))))"""


def test_sokoban_finds_a_plan_or_shows_that_there_is_none():
    assert plan("sokoban", sokoban_row("l3", "l4")) == ["(move l1 l2 right)", "(push l2 l3 l4 right b)"]
    with pytest.raises(ValueError, match="no solution"):
        plan("sokoban", sokoban_row("l3", "l2"))       # the robot cannot get behind the box


def test_floortile_robots_can_pass_each_other():
    """Two robots in the unpainted row, which is one tile wide, and one column each to paint."""
    near = ["(up tile_1_1 tile_0_1) (down tile_0_1 tile_1_1)",
            "(up tile_1_2 tile_0_2) (down tile_0_2 tile_1_2)",
            "(right tile_0_2 tile_0_1) (left tile_0_1 tile_0_2)",
            "(right tile_1_2 tile_1_1) (left tile_1_1 tile_1_2)"]
    p = f"""(define (problem p) (:domain floortile)
      (:objects tile_0_1 tile_0_2 tile_1_1 tile_1_2 - tile robot1 robot2 - robot white black - color)
      (:init (robot-at robot1 tile_0_1) (robot-at robot2 tile_1_1) (robot-has robot1 white)
       (robot-has robot2 black) (available-color white) (available-color black) {' '.join(near)})
      (:goal (and (painted tile_1_1 white) (painted tile_1_2 black))))"""
    out = plan("floortile", p)
    painted = [a.split()[2] for a in out if a.startswith("(paint")]
    assert painted == ["tile_1_1", "tile_1_2"]
