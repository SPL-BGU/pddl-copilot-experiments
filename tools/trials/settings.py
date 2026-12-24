"""The settings of plan generation, as data (roadmap item 10).

A setting is a row of switches. The system message is the role plus one sentence for each
switch that is on, in a fixed order, so two settings differ in the sentences of the switches
in which they differ and in nothing else. The user message is the pilot's; `by reference` also
changes its sentence on the form of the answer, and nothing else of it.

    setting    tools  request  by reference  validate first
    N          no     no       no            no
    T          yes    no       no            no
    T+R        yes    yes      no            no
    T+R+file   yes    yes      yes           no       test, outside the core
    T+R+val    yes    yes      no            yes      test, outside the core

`by reference` also starts the tool servers with PDDL_PLAN_BY_REFERENCE=1: a planner then
writes its plan to a file and returns the file's path, and the final answer is that path.
The pilots of 21 and 22 December ran it as `T+R+ref`, with a sentence that only allowed the
path as the answer. The check run of 24 December ran it as `T+R+path`: the system message asked
for the path, while the user message still asked for the plan, one action per line. The two
contradicted each other, and the LLMs differed in which one they followed. A changed sentence is
another setting and gets another name. This wording was fixed before any answer to it was read,
and it is the last one.
"""
from __future__ import annotations

from dataclasses import dataclass

from tools.pilot import messages as M

BY_REFERENCE = (" A planner tool writes its plan to a file and returns the file's path. When you "
                "deliver a plan that is in such a file, your final answer is the file's path alone, "
                "on one line, and you do not write the plan out. When you deliver a plan of your "
                "own, your final answer is the plan.")
ANSWER_FORM = "Your final answer is the plan and nothing else: one action per line,"
ANSWER_FORM_BY_REFERENCE = ("Your final answer is the plan and nothing else: the path of the file a "
                            "planner tool wrote it to, alone on one line, or, for a plan of your "
                            "own, one action per line,")
VALIDATE_FIRST = (" Before you answer, check your plan with the validate_plan tool, and answer "
                  "only with a plan that it accepts.")


@dataclass(frozen=True)
class Setting:
    name: str
    tools: bool
    request: bool = False
    by_reference: bool = False
    validate_first: bool = False

    @property
    def folder(self) -> str:
        return self.name.replace("+", "_")


SETTINGS = (
    Setting("N", tools=False),
    Setting("T", tools=True),
    Setting("T+R", tools=True, request=True),
    Setting("T+R+file", tools=True, request=True, by_reference=True),
    Setting("T+R+val", tools=True, request=True, validate_first=True),
)
BY_NAME = {s.name: s for s in SETTINGS}
CORE = ("N", "T", "T+R")


def messages(setting: Setting, domain: str, problem: str, domain_path: str,
             problem_path: str) -> tuple[str, str]:
    """The system and the user message of one trial."""
    core = M.Setting(setting.name, setting.tools, setting.request)
    system, user = M.messages(core, domain, problem, domain_path, problem_path)
    system += (BY_REFERENCE if setting.by_reference else "") \
        + (VALIDATE_FIRST if setting.validate_first else "")
    if setting.by_reference:
        assert user.startswith(M.TASK) and M.TASK.count(ANSWER_FORM) == 1
        user = user.replace(ANSWER_FORM, ANSWER_FORM_BY_REFERENCE, 1)
    return system, user
