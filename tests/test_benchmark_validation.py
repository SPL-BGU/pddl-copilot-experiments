"""The validation items of the benchmark (roadmap item 6), without a validator or VAL."""
import json
from collections import Counter

from tools.benchmark import classical as C
from tools.benchmark import mutations as H
from tools.benchmark import validation as B

DOMAIN = """(define (domain mini)
  (:requirements :strips :typing :fluents)
  (:types truck crate - object place)
  (:predicates (at ?x - truck ?p - place) (loaded ?c - crate ?t - truck) (ready))
  (:functions (fuel ?t - truck))
  (:action drive
    :parameters (?t - truck ?from ?to - place ?c - crate)
    :precondition (and (at ?t ?from) (ready) (>= (fuel ?t) 1))
    :effect (and (not (at ?t ?from)) (at ?t ?to) (decrease (fuel ?t) 1))))
"""
PROBLEM = """(define (problem m1) (:domain mini)
  (:objects t1 - truck c1 - crate p1 p2 - place)
  (:init (at t1 p1) (ready) (= (fuel t1) 3))
  (:goal (at t1 p2)))
"""


def test_a_patch_gives_the_new_text_and_touches_only_the_edit():
    for old, new in (("abcdef", "abXdef"), ("aaaa", "aaa"), ("ab", "ab1b"), ("x", "x"), ("(a)\n(b)\n", "(a)\n")):
        assert B.apply(old, B.patch(old, new)) == new
    assert B.patch("one two three", "one 2 three") == [4, 7, "2"]


def test_every_mutator_makes_one_local_edit():
    dom = H.read_domain(DOMAIN)
    prob = H.read_problem(PROBLEM, dom)
    for kind, f in H.DOMAIN_MUTATORS.items():
        m = f(dom, B.rng_of("d", kind))
        assert m is not None and m.kind == kind and m.text != DOMAIN
        assert B.apply(DOMAIN, B.patch(DOMAIN, m.text)) == m.text
        assert abs(len(m.text) - len(DOMAIN)) < 20
    for kind, f in H.PROBLEM_MUTATORS.items():
        m = f(dom, prob, B.rng_of("p", kind))
        assert m is not None and m.kind == kind and m.text != PROBLEM
        assert abs(len(m.text) - len(PROBLEM)) < 20


def test_edited_plans_change_the_second_half_only():
    x = {"id": "x", "domain": DOMAIN, "problem": PROBLEM,
         "plan": [f"(drive t1 p{1 + i % 2} p{2 - i % 2} c1)" for i in range(10)]}
    first = B.plan_text(x["plan"]).split("\n")[:5]
    for kind in B.PLAN_EDITS:
        for text, _ in B.edited_plans(x, kind):
            assert text.split("\n")[:5] == first and text != B.plan_text(x["plan"])
    assert list(B.edited_plans(x, "delete"))


def test_val_gets_a_typed_copy_of_an_untyped_domain_only():
    assert B.Val.typed(DOMAIN, PROBLEM) == (DOMAIN, PROBLEM)
    d, p = B.Val.typed("(define (domain u) (:requirements :strips)\n(:predicates (on ?x ?y) (free))\n"
                       "(:action a :parameters (?x ?y) :precondition (on ?x ?y) :effect (free)))",
                       "(define (problem q) (:domain u) (:objects b1 b2) (:init (on b1 b2)) (:goal (free)))")
    assert "(on ?x ?y - thing) (free)" in d and ":parameters (?x ?y - thing)" in d
    assert ":precondition (on ?x ?y)" in d and "(:types thing)" in d and "(:objects b1 b2 - thing)" in p


def test_spread_takes_the_ends():
    assert B.spread(list(range(20)), 5) == [0, 5, 10, 14, 19] and B.spread([1, 2], 5) == [1, 2]


def test_the_manifest():
    items = json.loads(B.MANIFEST.read_text())["items"]
    assert len({i["id"] for i in items}) == len(items)
    # no question twice: the same task on the same file with the same text
    assert len({(i["task"], i["group"], i["from"] if i["task"] != "domain validation" else "", i["sha256"])
                for i in items}) == len(items)
    plans = [i for i in items if i["task"] == "plan validation"]
    assert all(i["steps"] / 2 < i["fails_at"] <= i["steps"] for i in plans if not i["valid"])
    n = Counter((i["task"], i["track"], i["valid"]) for i in items)
    assert n["plan validation", "classical", True] == 150 == n["problem validation", "classical", True]
    texts = json.loads(B.PLANS.read_text())
    assert all(B.sha(texts[i["from"]]) == i["sha256"] for i in plans if i["valid"])
    assert {p["id"] for p in C.plan_of_build()} <= set(texts)
