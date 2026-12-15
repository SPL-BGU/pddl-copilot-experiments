"""Each text of the paper is kept in two files that must hold the same LaTeX.

Since 2026-12-13 the paper is the 8-page text: `paper/main.tex` carries no comments and no
note macros, and `paper/main_with_notes.tex` is the same text with them. The long text is
kept as a legacy pair, `paper/main_long.tex` and `paper/main_long_with_notes.tex`, under
the rule it had while it was the paper: two kinds of text are in its notes copy only,

- the earlier abstract (the one that carries Roni's notes);
- whatever lies between a pair of marker lines
  ``% BEGIN NOTES-ONLY: <name>`` and ``% END NOTES-ONLY: <name>``.

With the comments, the note macros and these notes-only parts taken out, the two files of
a pair must hold the same LaTeX. A test fails when a paragraph was changed in one file of
a pair and not in the other.
"""
import re
from pathlib import Path

import pytest

PAPER = Path(__file__).resolve().parents[1] / "paper"
NOTE_MACROS = ("todo", "roni", "yarin", "shahaf", "omer", "aihelper")
NOTES_ONLY_MARKER = re.compile(r"^[ \t]*%[ \t]*(BEGIN|END) NOTES-ONLY:[ \t]*(\S+)[ \t]*$")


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


def notes_only_blocks(text: str) -> list[str]:
    """Names of the NOTES-ONLY blocks of a file, in order."""
    return [m.group(2) for l in text.split("\n")
            if (m := NOTES_ONLY_MARKER.match(l)) and m.group(1) == "BEGIN"]


def drop_notes_only(text: str) -> str:
    """Remove every block from ``% BEGIN NOTES-ONLY: <name>`` to ``% END NOTES-ONLY: <name>``.

    The two marker lines go with the block. A block must be closed by the END line of
    the same name before another block opens; anything else is an error, so that a
    lost or misspelt marker cannot hide text from the comparison.
    """
    kept, open_name = [], None
    for number, line in enumerate(text.split("\n"), 1):
        m = NOTES_ONLY_MARKER.match(line)
        if m is None:
            if open_name is None:
                kept.append(line)
            continue
        kind, name = m.groups()
        if kind == "BEGIN" and open_name is None:
            open_name = name
        elif kind == "END" and open_name == name:
            open_name = None
        else:
            raise ValueError(f"line {number}: {kind} NOTES-ONLY: {name} does not pair "
                             f"(open block: {open_name})")
    if open_name is not None:
        raise ValueError(f"NOTES-ONLY block {open_name} is never closed")
    return "\n".join(kept)


def body(text: str) -> str:
    start = text.index(r"\begin{document}")
    text = "\n".join(l for l in text[start:].split("\n") if not l.lstrip().startswith("%"))
    return re.sub(r"\s+", "", drop_note_macros(text))


def test_drop_note_macros_handles_nested_braces():
    assert drop_note_macros(r"a \roni{x \textbf{y} z} b") == "a  b"
    assert drop_note_macros(r"a \omer{50\% {q}} b \todo{t}") == "a  b "


def test_drop_notes_only_removes_the_marked_blocks_and_nothing_else():
    text = "\n".join([
        "kept 1",
        "% BEGIN NOTES-ONLY: first",
        r"\section{Only in the notes copy}",
        "% a comment inside",
        "% END NOTES-ONLY: first",
        "kept 2",
        "  % BEGIN NOTES-ONLY: second",
        "gone",
        "  % END NOTES-ONLY: second",
        "% NOTES-ONLY is named in this comment, which is no marker",
        "kept 3",
    ])
    assert notes_only_blocks(text) == ["first", "second"]
    assert drop_notes_only(text) == "\n".join([
        "kept 1", "kept 2", "% NOTES-ONLY is named in this comment, which is no marker", "kept 3"])
    assert drop_notes_only("no marker here\n") == "no marker here\n"


@pytest.mark.parametrize("lines", [
    ["% BEGIN NOTES-ONLY: a", "x"],                                  # never closed
    ["x", "% END NOTES-ONLY: a"],                                    # closed, never opened
    ["% BEGIN NOTES-ONLY: a", "x", "% END NOTES-ONLY: b"],           # names differ
    ["% BEGIN NOTES-ONLY: a", "% BEGIN NOTES-ONLY: b", "% END NOTES-ONLY: b",
     "% END NOTES-ONLY: a"],                                         # nested
])
def test_drop_notes_only_refuses_markers_that_do_not_pair(lines):
    with pytest.raises(ValueError):
        drop_notes_only("\n".join(lines))


def test_the_paper_and_its_notes_copy_hold_the_same_text():
    main = (PAPER / "main.tex").read_text()
    notes = (PAPER / "main_with_notes.tex").read_text()
    head = main[:main.index(r"\begin{document}")]
    assert not any(l.lstrip().startswith("%") and l.strip() != "%" for l in main.split("\n"))
    for macro in NOTE_MACROS:
        assert "\\" + macro + "{" not in main and "newcommand{\\" + macro + "}" not in head
    assert notes_only_blocks(main) == notes_only_blocks(notes) == []
    assert body(notes) == body(main)


def test_the_two_copies_of_the_long_text_hold_the_same_text():
    main = (PAPER / "main_long.tex").read_text()
    notes = (PAPER / "main_long_with_notes.tex").read_text()
    # the earlier abstract, kept in the notes copy only because it carries Roni's notes
    first = notes.index(r"\end{abstract}") + len(r"\end{abstract}")
    second_end = notes.index(r"\end{abstract}", first) + len(r"\end{abstract}")
    assert r"\roni{" in notes[first:second_end]
    notes = notes[:first] + notes[second_end:]
    # the blocks between NOTES-ONLY markers; main.tex has none
    assert notes_only_blocks(main) == []
    assert drop_notes_only(main) == main
    assert body(drop_notes_only(notes)) == body(main)
