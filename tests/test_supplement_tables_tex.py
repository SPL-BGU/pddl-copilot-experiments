"""The tables of paper/supplement.tex are the generator's output, not hand-typed rows.

Checked here for every block that needs only files of the repository (NUMBERS.md, the
benchmark files, the prompts). The blocks that read the frozen outputs of the analyses,
which are local and git-ignored, are checked when the script is run with --splice.
"""
import re
from pathlib import Path

import pytest

from tools.reanalysis import supplement_tables_tex as S

TEX = S.REPO / "paper" / "supplement.tex"
NEEDS_LOCAL_DATA = {"models", "rq1-counts-frontier", "rq1-counts-open", "versions-frontier",
                    "versions-open", "ipc26-without-2048", "ipc26-petri"}


def spliced(kind: str) -> dict:
    text = TEX.read_text(encoding="utf-8")
    pat = re.compile(r"%% BEGIN " + kind + r": (\S+)[^\n]*\n(.*?)%% END " + kind + r": \1\n",
                     re.S)
    return {m.group(1): (m.group(0).split("\n", 1)[0], m.group(2)) for m in pat.finditer(text)}


def test_every_block_has_its_marker_in_the_tex():
    assert set(spliced("GENERATED")) == set(S.blocks(S.Sources(None, None, None)))


@pytest.mark.parametrize("name", sorted(set(S.blocks(S.Sources(None, None, None)))
                                        - NEEDS_LOCAL_DATA))
def test_generated_rows_are_the_generators(name):
    made = S.blocks(S.Sources(None, None, None))[name]()
    assert spliced("GENERATED")[name][1] == made


def test_copied_tables_are_copies():
    blocks = spliced("COPIED")
    assert len(blocks) == 12
    for label, (head, body) in blocks.items():
        path = re.search(r" from (\S+)", head).group(1)
        assert body == S.float_with_label(S.REPO / path, label)


def test_no_number_cell_outside_a_block_in_a_tabular():
    """A row of numbers in a tabular must stand inside a generated or copied block."""
    text = TEX.read_text(encoding="utf-8")
    text = re.sub(r"%% BEGIN (GENERATED|COPIED): .*?%% END \1: [^\n]*\n", "", text, flags=re.S)
    for body in re.findall(r"\\midrule\n(.*?)\\bottomrule", text, flags=re.S):
        assert body.strip() == "", body
