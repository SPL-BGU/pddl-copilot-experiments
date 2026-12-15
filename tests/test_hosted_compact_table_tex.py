"""Unit tests for tools/reanalysis/hosted_compact_table_tex.py (no results/ data read)."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.reanalysis import hosted_compact_table_tex as CT  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
ROW = (r"GPT & \emph{validate\_problem} & $88.7$ {\scriptsize$[80.7,\,95.7]$} & $99.8$ "
       r"{\scriptsize$[99.5,\,100.0]$} & $+11.2$ {\scriptsize$[+4.2,\,+19.3]$} & $100.0$ "
       r"{\scriptsize$[100.0,\,100.0]$} & $99.8$ & $0$ / $599$ & $0.0$ \\")


def test_a_row_is_read_as_printed():
    r = CT.parse_row(ROW)
    assert (r["no_tools"], r["tools"], r["diff"], r["called"], r["alone"], r["lost"]) == (
        "88.7", "99.8", "+11.2", "100.0", "99.8", "0.0")
    assert r["holds"] is True and r["dagger"] is False
    assert CT.diff_cell(r) == r"$\mathbf{+11.2}$"


def test_a_dagger_or_an_interval_over_zero_is_not_bold():
    dag = CT.parse_row(ROW.replace(r"+19.3]$}", r"+19.3]$}$^{\dagger}$"))
    assert dag["holds"] is False and CT.diff_cell(dag) == r"$+11.2$$^{\dagger}$"
    zero = CT.parse_row(ROW.replace("[+4.2", "[-4.2"))
    assert zero["holds"] is False and CT.diff_cell(zero) == "$+11.2$"


def test_the_paper_tables_give_ten_models_and_every_figure_of_the_full_tables():
    tex = (REPO / "paper" / "main_long_with_notes.tex").read_text()
    out = CT.render(tex)
    assert out.count("\\begin{tabular}") == 2
    rows = [CT.parse_row(l) for label, _ in CT.GROUPS for l in CT.table_rows(tex, label)]
    assert len(rows) == 50
    for r in rows:
        for key in ("no_tools", "tools", "called", "alone", "lost"):
            assert f"${r[key]}$" in out
    assert out.count("\\mathbf") == sum(r["holds"] for r in rows) == 24
    for name in ("GPT~6.2 Sol", "Claude Haiku~5.5", "Qwen3.5-122B", "Nemotron-3-Nano-30B"):
        assert out.count(name + " &") == 2


def test_a_table_with_a_missing_row_halts():
    tex = (REPO / "paper" / "main_long_with_notes.tex").read_text()
    first = CT.table_rows(tex, "tab:frontier")[0]
    with pytest.raises(SystemExit):
        CT.render(tex.replace(first, ""))


def test_the_table_of_calls_is_the_one_the_paper_prints():
    out = CT.render_calls((REPO / "paper" / "main_long_with_notes.tex").read_text())
    rows = [l for l in out.split("\n") if l.endswith("\\\\") and "$" in l]
    assert len(rows) == 10 and all(l.count("$") == 12 for l in rows)
    assert rows[2] == r"Haiku~5.5 & $77.0$ & $71.3$ & $100.0$ & $100.0$ & $99.9$ & $100.0$ \\"
    for name in ("main.tex", "main_with_notes.tex"):
        assert out in (REPO / "paper" / name).read_text(), name


def test_the_figures_read_the_same_rows():
    from tools.reanalysis import hosted_paper_figures as PF
    models = PF.read((REPO / "paper" / "main_long_with_notes.tex").read_text())
    assert [m["short"] for m in models][:4] == ["GPT", "Gemini", "Haiku", "Sonnet"]
    assert models[-1]["short"] == "Nemotron" and sum(m["frontier"] for m in models) == 4
    held = [(m["short"], k) for m in models for k, c in m["cells"].items() if c["holds"]]
    assert len(held) == 24
    # an established difference can be a loss: the figure's legend and caption say so
    losses = [(m["short"], k) for m in models for k, c in m["cells"].items()
              if c["holds"] and c["tools"] < c["none"]]
    assert losses == [("Qwen3.6-35B", "simulate"), ("Qwen3.5-35B", "simulate")]
    assert PF.lost_labels(models) == ("GPT 34, Gemini 27,\nHaiku 50, Sonnet 50",
                                      "five Qwen\nmodels, 57\u201377")
    for name in ("rq1_by_task.pdf", "lost_by_size.pdf"):
        assert (REPO / "paper" / "figures" / name).is_file()
        assert "figures/" + name in (REPO / "paper" / "main.tex").read_text()
