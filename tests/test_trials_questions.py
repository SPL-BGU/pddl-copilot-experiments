"""The questions that no tool answers, offline: answers from the text, messages, grading."""
import json
from collections import Counter

import pytest

from tools.benchmark import questions as B
from tools.trials import questions as Q
from tools.trials import settings as S

DOMAIN = """(define (domain d) (:requirements :typing) (:types car truck - vehicle vehicle place)
(:constants depot - place) (:predicates (at ?v - vehicle ?p - place) (free ?v - vehicle))
(:action go :parameters (?v - vehicle ?a ?b - place) :precondition (and (at ?v ?a) (free ?v)) :effect (and (not (at ?v ?a)) (at ?v ?b)))
(:action lock :parameters (?v - vehicle) :precondition (free ?v) :effect (not (free ?v))))"""
PROBLEM = """(define (problem p) (:domain d) (:objects c1 c2 - car T1 - truck p1 - place)
(:init (at c1 p1) (free c1)) (:goal (and (at c1 depot) (at t1 p1))))"""


def test_answers_from_the_text():
    ask = lambda k, n: B.by_text(k, n, DOMAIN, PROBLEM)  # noqa: E731
    assert (ask("count", "car"), ask("count", "vehicle"), ask("count", "place")) == (2, 3, 2)
    assert ask("effects", "at") == ["go"] and ask("effects", "free") == ["lock"]
    assert ask("goal", "vehicle") == ["c1", "t1"] and ask("goal", "place") == ["depot", "p1"]


@pytest.mark.parametrize("answer,kind,said", [
    ("ANSWER: 7", "count", 7), ("I count 6.\n**ANSWER: 7.**", "count", 7), ("ANSWER: seven", "count", None),
    ("7", "count", None), ("Final answer: ANSWER: 7", "count", 7),
    ("**Final answer:** `ANSWER: go lock`", "names", ["go", "lock"]), ("ANSWER: Go lock", "names", ["go", "lock"]),
    ("`ANSWER: lock, go`", "names", ["go", "lock"]), ("ANSWER:", "names", None), (None, "names", None)])
def test_answered(answer, kind, said):
    assert Q.answered(answer, kind) == said


def test_grade_and_messages():
    p = {"id": "question_x", "kind": "goal", "reference": ["c1", "t1"], "question": B.question("goal", "vehicle"),
         "domain_text": DOMAIN, "problem_text": PROBLEM, "domain_path": "/f/d", "problem_path": "/f/p"}
    g = Q.grade(p, {"answer": "ANSWER: t1 c1", "tool_calls": [{"name": "validate_problem"}] * 2})
    assert g["right"] and g["n_tool_calls"] == 2 and g["tools_called"] == ["validate_problem"]
    assert not Q.grade(p, {"answer": "ANSWER: t1", "tool_calls": []})["right"]
    n, t, r = (Q.messages(S.BY_NAME[x], p) for x in S.CORE)
    assert n == t and r[1] == n[1] and r[0] == n[0] + Q.M.REQUEST and "tool" not in n[1]
    only = {k: v for k, v in p.items() if not k.startswith("problem")} | {"kind": "effects"}
    assert "Problem:" not in Q.messages(S.BY_NAME["N"], only)[1]


def test_the_manifests():
    bench, check = (json.loads(B.MANIFEST[w].read_text())["items"] for w in ("benchmark", "check"))
    assert Counter(i["kind"] for i in bench) == dict.fromkeys(B.KINDS, 50) and len({i["id"] for i in bench}) == 150
    assert not {i["from"] for i in bench} & {i["from"] for i in check}
    assert all(i["answer"] for i in bench)
