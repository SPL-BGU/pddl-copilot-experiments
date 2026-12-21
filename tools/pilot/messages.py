"""The messages of the three core settings, for plan generation (roadmap item 4).

One builder, with switches. Two settings of a comparison differ in one switch and in nothing
else; `tests/test_pilot.py` checks that byte by byte.

    setting   tools offered   request in the system message
    N         no              no
    T         yes             no
    T+R       yes             yes

The sentence with the paths of the files is in all three, so it cannot explain a difference.
Roadmap item 10 extends this builder to the other settings and tasks.
"""
from __future__ import annotations

from dataclasses import dataclass

ROLE = "You are a PDDL planning assistant."
REQUEST = " Use the provided tools for this task."
TASK = ("Solve this PDDL planning problem. Your final answer is the plan and nothing else: one "
        "action per line, in the order of execution, each a parenthesised PDDL action, "
        "e.g. `(pick-up a)`.")
PATHS = "The same two files are also at these paths:"


@dataclass(frozen=True)
class Setting:
    name: str
    tools: bool
    request: bool


SETTINGS = (Setting("N", False, False), Setting("T", True, False), Setting("T+R", True, True))
BY_NAME = {s.name: s for s in SETTINGS}


def messages(setting: Setting, domain: str, problem: str, domain_path: str,
             problem_path: str) -> tuple[str, str]:
    """The system and the user message of one trial."""
    system = ROLE + (REQUEST if setting.request else "")
    user = (f"{TASK}\n\nDomain:\n{domain.strip()}\n\nProblem:\n{problem.strip()}\n\n"
            f"{PATHS}\n{domain_path}\n{problem_path}")
    return system, user
