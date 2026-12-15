"""The paper's terms as decided on 2026-12-15, applied to text that was written before.

    domain checking, problem checking   ->  domain validation, problem validation
    arm                                 ->  setting
    share (of right answers, of trials) ->  accuracy, percentage, proportion
    model, standing alone               ->  LLM ("frontier models", "open-weight models"
                                            and "Qwen models" stay)

`agreed_terms(text)` is used by `supplement_tables_tex.py` on the tables that it copies
from the legacy long text, which keeps the old words. Labels, references, citations and
the lines of the block markers are left as they are.
"""
from __future__ import annotations

import re

# \label{...}, \ref{...}, \cite...{...} and the marker lines keep their words, and so do
# the groups of models that keep the word "models", "language model", "reasoning model"
# and the name of the Model Context Protocol.
_KEEP = re.compile(r"\\(?:label|ref|citep?|citet)\{[^}]*\}|^%%[^\n]*$"
                   r"|\b(?:[Ff]rontier|[Oo]pen-weight|Qwen|open|[Ll]anguage|reasoning)\s+models?\b"
                   r"|\bModel\s+Context\s+Protocol\b", re.M)

_RULES: list[tuple[str, str]] = [
    # the two tasks
    (r"\b([Dd]omain|[Pp]roblem)\s+checking\b", r"\1 validation"),
    (r"\bchecking\s+(tasks?|items?)\b", r"validation \1"),
    # share
    (r"\b(highest|lowest)\s+share\s+of\s+right\s+answers\b", r"\1 accuracy"),
    (r"\bthe\s+share\s+of\s+right\s+answers\b", "the accuracy"),
    (r"\bsubtract\s+the\s+two\s+shares\b", "subtract the two accuracies"),
    (r"\bshare\s+of\s+combinations\b", "fraction of combinations"),
    (r"\bA\s+small\s+share\s+means\b", "A small fraction means"),
    (r"\btwo\s+paired\s+shares\b", "two paired proportions"),
    (r"\ba\s+single\s+share\b", "a single proportion"),
    (r"\bthat\s+share\s+in\s+percent\b", "that percentage"),
    (r"\bthe\s+share\s+of\s+an\s+arm's\s+trials\s+whose\s+final\s+answer\s+is\s+right\b",
     "the accuracy, which is the percentage of a setting's trials whose final answer is right"),
    (r"\b([Tt]he|that|every|two)\s+shares\b", r"\1 percentages"),
    (r"\b([Tt]he|that|every)\s+share\b", r"\1 percentage"),
    (r"\bare\s+shares\s+of\b", "are percentages of"),
    # arm
    (r"\bAn\s+arm\b", "A setting"), (r"\ban\s+arm\b", "a setting"),
    (r"\bArms\b", "Settings"), (r"\bArm\b", "Setting"),
    (r"\barms\b", "settings"), (r"\barm\b", "setting"),
    # model, standing alone
    (r"\bA\s+model\b", "An LLM"), (r"\ba\s+model\b", "an LLM"),
    (r"\b[Mm]odels\b", "LLMs"), (r"\b[Mm]odel\b", "LLM"),
]


def agreed_terms(text: str) -> str:
    kept: list[str] = []

    def hide(m):
        kept.append(m.group(0))
        return f"\x00{len(kept) - 1}\x00"

    text = _KEEP.sub(hide, text)
    for pat, new in _RULES:
        text = re.sub(pat, new, text)
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)
