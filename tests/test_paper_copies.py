"""paper/main.tex and paper/main_with_notes.tex are the same paper (since 2026-12-13).

main.tex carries no comments, TODO marks or note macros in its finished sections;
main_with_notes.tex keeps them. With the comments, the note macros and the earlier
abstract (the one that carries Roni's notes) taken out, the two files must hold the same
LaTeX. This test fails when a paragraph was changed in one file and not in the other.
"""
import re
from pathlib import Path

PAPER = Path(__file__).resolve().parents[1] / "paper"
NOTE_MACROS = ("todo", "roni", "yarin", "shahaf", "omer")


def drop_note_macros(text: str) -> str:
    """Remove every \\roni{...}, \\omer{...} and so on, with nested braces."""
    out, i = [], 0
    starts = re.compile(r"\\(?:%s)\s*\{" % "|".join(NOTE_MACROS))
    while True:
        m = starts.search(text, i)
        if not m:
            return "".join(out) + text[i:]
        out.append(text[i:m.start()])
        depth, j = 1, m.end()
        while depth and j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0) if text[j - 1] != "\\" else 0
            j += 1
        i = j


def body(text: str) -> str:
    start = text.index(r"\begin{document}")
    text = "\n".join(l for l in text[start:].split("\n") if not l.lstrip().startswith("%"))
    return re.sub(r"\s+", "", drop_note_macros(text))


def test_drop_note_macros_handles_nested_braces():
    assert drop_note_macros(r"a \roni{x \textbf{y} z} b") == "a  b"
    assert drop_note_macros(r"a \omer{50\% {q}} b \todo{t}") == "a  b "


def test_the_two_copies_hold_the_same_paper():
    notes = (PAPER / "main_with_notes.tex").read_text()
    # the earlier abstract, kept in the notes copy only because it carries Roni's notes
    first = notes.index(r"\end{abstract}") + len(r"\end{abstract}")
    second_end = notes.index(r"\end{abstract}", first) + len(r"\end{abstract}")
    assert r"\roni{" in notes[first:second_end]
    notes = notes[:first] + notes[second_end:]
    assert body(notes) == body((PAPER / "main.tex").read_text())
