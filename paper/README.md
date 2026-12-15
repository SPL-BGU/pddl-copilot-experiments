# paper/ — the manuscript

This directory holds the paper.

- **Target venue:** ICAPS 2027, main track. Abstract 2026-12-07, paper 2026-12-14. The
  limit is 8 pages of main content plus references, with a supplementary PDF. A longer
  version continues as the thesis text. JAIR, TMLR and AAAI-27 are no longer targets.
- **Typesetting:** the AAAI-27 author kit (`aaai2027.sty`, `[submission]` mode), which is
  the format ICAPS 2027 asks for, and still **anonymous**. Keep author names,
  affiliations, acknowledgements and self-identifying links out of the tex.
- **Who writes:** Omer writes the prose. The session outlines the paper
  (`development/paper_outline.md`), analyses, and checks numbers. It does not rewrite
  his text.
- **Structure:** the paper asks three questions: do the tools help (RQ1), does the model
  pick the right tool (RQ2), does it use what the tool returns (RQ3). The Results answer
  them in that order.
- **The paper is the 8-page text since 2026-12-13 (Omer):** `main.tex` is the paper, with no comments, TODO marks or note macros. `main_with_notes.tex` is the same text with all of them kept, the notes of Omer and his colleagues included. A change goes into both. The long text that was `main.tex` until that day is legacy and has one file since 2026-12-15, `main_long_with_notes.tex`; the lines below that describe outline mode and the supplement's raw material are about it, and where they say `main_long.tex` or `main.tex` they mean this file. `main_roni_comments_2026-12-14.tex` is a frozen reference copy: the 8-page text as Roni and his AI helper commented on it on 2026-12-14, before the rewrites that answer them. It is not the paper and is not synced.
- **Outline mode (2026-12-01):** the long text held a bullet list per section for Omer to write; the prose draft that stood there was `draft_prose_2026-12-01.tex`, deleted on 2026-12-15 (`development/MOVES.md`).
- **`supplement_source.tex`:** raw material for the supplement. It holds the text that
  left `main.tex` on 2026-11-25, word for word: the Supporting Analyses section, the
  Methods and appendix parts that served it, the history of the unaided baseline and its
  second reading, the control's record, and thinking-on in RQ2. It is not compiled into
  `main.tex` and does not compile by itself. Sentences in `main.tex` that still point at
  this material carry a `% TODO(Omer)` comment.
- **Tables and figures are generated.** Table rows are pasted from generators and never
  edited by hand. In `tools/reanalysis/`: `rq1_tex.py`, `rq23_tex.py`,
  `rq1_matched_metrics.py --open-only` (the RQ1 solve, simulate and plan-length tables,
  Table rq1-matched and the two by-length figures, on the matched run; since 2026-12-07
  the simulate table and figure show the exact trace only, and the per-state scores are
  written apart as `rq1m_simulate_states.tex` and `rq1m_simulate_states_by_length`, which
  the paper does not use),
  `rq1_control_metrics.py`, `control_prompt_fix_tex.py`, `rq3_context_pilot.py`,
  `rq3_simulate_regrade.py`, `rq1_layout_regrade.py`, `json_constraint_pilot.py`,
  `frontier55_tex.py` (Table claude, the new Claude run, from `out/frontier55.json`),
  `hosted_runs_tex.py` (Table frontier, the four frontier models through the gateway),
  `hosted_open_runs_tex.py` (Table hosted-open, the hosted open-weight models; a model
  whose run is not complete gets a note row and no number) and `planbench_hub_tex.py`
  (Table pb-frontier, PlanBench with the four frontier and the six hosted open-weight
  models; the open models' output-cap recount and token counts quoted in that section come
  from the post hoc script `planbench_hub_open_cap_tokens.py`), with `hosted_runs_figure.py`
  (the figure of both arms per task for the frontier and hosted open models) and
  `hosted_token_consumption_tex.py` (Table tokens, from the output of the post hoc script
  `hosted_token_consumption.py`); these read frozen
  analysis outputs that are kept outside the repository and are named on the command line,
  `open_weight_tex.py` (the verdict, tool-choice and lost-result tables and the
  verdict-error figure without the earlier Claude rows), and
  `rq1_figures.py` for figures. `paper/figures/make_paper_figures.py` draws the funnel
  figure and the figures of the supplement material.
  The 8-page paper's two results figures (`rq1_by_task.pdf`, `lost_by_size.pdf`) are drawn
  by `tools/reanalysis/hosted_paper_figures.py`, and its Table 1 is written by
  `tools/reanalysis/hosted_compact_table_tex.py --layout calls`; both read the two full
  tables of `main_long.tex`.
- **`supplement.tex`** is the source of the supplementary PDF. It holds what the paper says
  "the supplement gives". Its tables stand between `%% BEGIN GENERATED` or `%% BEGIN COPIED`
  markers and are written by `tools/reanalysis/supplement_tables_tex.py --splice
  paper/supplement.tex` (rows from `development/NUMBERS.md` and the frozen outputs named on
  the command line; whole tables copied from `main.tex` and `supplement_source.tex`).
  The copied tables come from the legacy texts, which keep the earlier words; the script
  puts them in the terms decided on 2026-12-15 (validation, setting, accuracy and
  percentage, LLM) with `tools/reanalysis/paper_terms.py`. The sentences that `\supports`
  quotes from the paper follow the paper's text and are brought in line when it changes.
  `tests/test_supplement_tables_tex.py` fails when a table in the tex is not the
  generator's output. A promised item with no source in the record is printed as
  "[To be added: ...]". It does not sync to Overleaf.
- **What is left to do** is in `development/STATUS.md`. **Which value of a figure to quote**
  is in `development/NUMBERS.md`. Check both before a number goes into the text.

## Layout

```
paper/
  README.md               # this file
  main.tex                # THE manuscript. Edit this file. Never replace it with a template.
  main_with_notes.tex     # the same text with comments and note macros; keep it equal to main.tex
  main_long.tex           # legacy: the long text (main.tex until 2026-12-13); source of generated tables
  main_long_with_notes.tex  # legacy: the long text with the colleagues' notes
  supplement_source.tex   # raw material for the supplement; not compiled
  supplement.tex          # the supplementary PDF's source; compiles on its own (latexmk -pdf supplement.tex)
  refs.bib                # bibliography
  aaai2027.sty            # style file, lives next to main.tex. Do not hand-edit.
  aaai2027.bst            # bibliography style. Do not hand-edit.
  figures/                # the figure PDFs, plus make_paper_figures.py
  authorkit27/            # the original AAAI-27 author kit, kept for reference only
```

**Do not start from `authorkit27/AnonymousSubmission2027.tex` and do not copy any template
over `main.tex`.** That would overwrite the manuscript.

## What syncs to Overleaf

`main.tex`, `main_with_notes.tex`, `supplement.tex`, `main_long.tex`, `main_long_with_notes.tex`, `refs.bib`, `aaai2027.sty`, `aaai2027.bst` and `figures/*.pdf`. Nothing
else in this directory reaches Overleaf; `supplement_source.tex` does not. The sync
copies files and never deletes one, so a figure removed from `figures/` stays on Overleaf
until someone removes it there by hand.

## Build

`paper/` compiles standalone. No `TEXINPUTS` or `BSTINPUTS` setting is needed, because the
style files sit next to `main.tex`.

```bash
cd paper
latexmk -pdf main
# or: pdflatex main && bibtex main && pdflatex main && pdflatex main
```

**Fonts on a minimal TeX install.** BasicTeX lacks several fonts the style needs. Install
them into the user tree (no sudo):

```bash
tlmgr --usermode install tex-gyre newtx courier psnfss
```

This covers the usual three failures: `newtxtext.sty not found`, `ts1-qtmr` (the newtx TS1
font, pulled in by the first `itemize` bullet) and `pcrr8t` (Courier T1, used by `\texttt`
and listings). If a fresh machine still fails, rerun that command or build on Overleaf.

The AAAI style does **not** load `amsmath`, so avoid `\text{}` in math; use `\mathrm{}`.

## Workflow

1. `git checkout main && git pull`, then a short branch `paper/<topic>`.
2. `development/sync_overleaf.sh pull` first, and commit if anything came down. A push
   without a pull can overwrite a coauthor's edits made on the Overleaf website.
3. Edit, compile, commit, push the branch, open a PR. Omer merges.
4. Merging a PR that touches the synced files pushes the paper to Overleaf by itself.
   Check that the Action run is green.

Read `development/paper-git-overleaf-instructions.md` before any sync work. Never
force-push to Overleaf.
