# Handoff: the reviews, the 8-page text and what is left before submission

**Written at the end of 2026-12-13 for a fresh session.** Paper deadline: 2026-12-14, 23:59
UTC-12 (ICAPS 2027, main track). Read this file first, then the status doc (link below),
then `STATUS.md`.

## Start here

1. **Four pull requests are open and none is merged.** Merge in this order: 199, 200, 201,
   and 198 only after Omer has discussed it (he marked it "Discuss").
2. **Omer's answers are in a Claude Doc**, "Paper status and open items, 2026-12-13":
   https://claude.ai/artifact/SMHpJmETSJ2gqyiLdW7Kjf. Read it with the Claude Docs
   connector. It has 29 numbered rows with a decision each. Act only on rows marked
   Approve. The repo-side copy of the same items is
   `icaps_review_consolidated_2026-12-13.md`.
3. **Two rules Omer set this session.** Do not compact the 8-page text again after an
   approved fix: add the fix and report the new length. Merge a pull request only when he
   says "merge" for it.
4. **The largest open job is the results archive** (section "What is left", item 3).

## What this session did

- **Three reviews combined into one.** Omer supplied two reviews of the full draft; a third,
  independent one was made here (`reference/icaps_review_third_2026-12-13.md`). All three
  score the draft -1 and none asks for a new run. Each factual claim was checked against
  the source, the PDF and the record. Five "table errors" of the two supplied reviews are
  misreadings of the PDF. Result: `icaps_review_consolidated_2026-12-13.md`, with the
  measured page budget in its section 0b.
- **Two recounts of plan simulation** (merged, pull request 196). Block "Hosted simulate,
  two recounts" of `NUMBERS.md`, generator `tools/reanalysis/hosted_simulate_recounts.py`.
  - With the rule on length waived no model has the tools ahead, and each frontier
    difference moves toward the arm without tools.
  - In the first state no answer holds a wrong numeric value. Answers leave numeric
    fluents out, mostly under the second version of the prompt, which does not name the
    numeric part.
  - On the two versions that name it, Gemini's interval is above zero (+9.5 [+2.0, +21.0],
    a subset, no test). So "the tools help no model on plan simulation" is the registered
    statement and is not true under every reading.
- **Three simulate changes in the long text** (merged, pull request 197): RQ3, Discussion,
  Scope of the Claims. Omer approved them and accepted the three points flagged with them.
- **The 8-page text**, `paper/main_8page.tex` (pull request 198, Route B, Omer's choice).
  - One compact table of the ten models replaces the two full tables. Its rows come from
    `tools/reanalysis/hosted_compact_table_tex.py`, which reads the full tables of
    `main.tex`.
  - 45 blocks left the body and stand word for word at the end of
    `paper/supplement_source.tex`.
  - Several paragraphs are shortened drafts for Omer to revise (Introduction, Background,
    Grading and Statistics, the parking paragraph, RQ2, RQ3, Scope of the Claims).
  - The table of prompts did not fit and is out of the body.
- **Four counts after the reviews** (pull request 199). Block "Four counts after the
  reviews" of `NUMBERS.md`; four generators and tests.
  - Called and no right result: for the frontier models every such trial sent a text that
    is not the item's. Nemotron loses 1,079 trials of plan validation before a right tool
    result, more than the 688 lost after one.
  - 102 against 99 on IPC 2026: the 99 is one run of the planner alone; in the trials the
    same planner solved three more instances on their own files.
  - VAL: every wrong answer of a frontier model on an invalid item is on a file VAL
    accepts; the established frontier gains keep an interval above zero where VAL agrees.
  - Simulate and the cap: 79 problems have a right stored answer within the cap, 15 only
    over it, 6 none.
- **The approved text fixes** (rows 9, 10, 12 to 16, 18 to 25), drafted for Omer to revise:
  in the long text (pull request 200) and in the 8-page text (pull request 198). Four
  references were added after each was checked against its record.
- **The supplement**, `paper/supplement.tex` (pull request 201): 33 pages, 39 tables, built
  by a sub-agent and then checked here (branch, scan for identifying strings, several
  values). Generator `tools/reanalysis/supplement_tables_tex.py`.
- **The ICAPS 2027 call was read** (row 29). The facts are in `paper_notes_discussions.md`,
  entry "Work on the approved rows". Check a quote on the page before relying on it.
- **Previews** (local, not in git): `results/paper-preview/main_8page_2026-12-13_final_fixes.pdf`
  and `supplement_2026-12-13_with_counts.pdf` (the newest, evening of 2026-12-13);
  `compact_tables_mock_2026-12-13.png`.

## State of the files

| File | State |
|---|---|
| `paper/main.tex`, `paper/main_with_notes.tex` | On `main`: the long text with the three simulate changes. With pull request 200: plus the approved fixes. |
| `paper/main_8page.tex` | Only on branch `paper/eight-pages` (pull request 198). 8 pages of content plus 0.7 column: over the limit by that much since the fixes went in. Nothing was cut. Not in the Overleaf sync list. |
| `paper/supplement.tex` | Only on branch `paper/supplement` (pull request 201). |
| `paper/supplement_source.tex` | Raw material. Pull request 198 adds the 45 moved blocks to it. |
| `development/NUMBERS.md` | On `main`: the two recounts. With pull request 199: the four counts and a mark on the `petri-net` set. |

Pull request 198 holds the commits of 200 as well, so merge 200 first.

## Omer's decisions on the 29 rows

- **Approve:** 2 to 6, 9, 10, 12 to 16, 18 to 29.
- **Reject:** 11 (no change of the abstract for Haiku's gain on domain checking) and 17 (no
  sentence on why the open-weight models ran with thinking off and a 16,384-token window).
- **Discuss:** 1 (merging pull request 198) and 7 (putting `main_8page.tex` on Overleaf).
  Nothing was done on these.

## What is left

1. **Omer's two "Discuss" rows.** Until then pull request 198 stays open, and the 8-page
   file is not on Overleaf (adding it is one line in `development/sync_overleaf.sh` and one
   in `.github/workflows/overleaf-sync.yml`).
2. **The length of the 8-page text.** It is 0.7 column over. Omer decides what goes. For
   scale: Figure 1 is 0.24 column; the sizes of every section and table are in section 0b
   of the consolidated review.
3. **The results archive.** The paper says that the benchmark files, the prompts, the tool
   descriptions and the result of every trial are provided. No archive exists. It cannot
   be the raw folders:
   - the stored results hold the gateway's address in every run's manifest and per-trial
     records, a local path and repository names;
   - they are far over the limit of 100 MB (one model's five-task run is 194 MB);
   - the benchmark files hold an e-mail address in 50 files, and `domains/README.md` names
     the earlier study and the repository;
   - the prompt source and the tool descriptions hold the suite's name and the arXiv
     identifier, which is to be shown as "[citation]" everywhere (row 26).
   Omer has not decided what the archive holds. A reduced export per trial is one option.
4. **The call against row 18.** The call asks for these in the main paper: hardware and
   operating system, time and memory limits, software versions, model identifiers,
   decoding parameters, the prompts and the dates of the queries. The approved fix points
   to the supplement for several of them. Raised with Omer, not changed.
5. **The supplement's gaps.** Marked in the PDF: the public source of ten of the 20
   domains; the hardware; one column of the IPC 2026 table without the set that holds a
   solution. The tables for the four counts of pull request 199 were added on the evening
   of 2026-12-13 (pull request 201 now holds 199's commits; 39 pages, 46 tables).
6. **Facts only Omer can give:** which machine ran the tool server (the hardware); the
   public source of the ten domains.
7. **Three places where the record and the data differ:**
   - the `petri-net` set: corrected in pull request 200 and marked in `NUMBERS.md` (199);
   - the kinds of invalid domain: 13 unbalanced parentheses, 5 undeclared predicates, 2
     with a type dash removed, while the long text names two kinds. Not changed;
   - the first date of the frontier runs on IPC 2026: stored requests start on 2026-12-06,
     `NUMBERS.md` says 2026-12-07. Not settled.
8. **For Omer to confirm:**
   - the Setup no longer promises "the commits of the tool suite and the harness", and the
     supplement prints no commit hash, because a hash can be searched;
   - the supplement prints the open-weight models' catalog names with the gateway's prefix
     removed;
   - `main.tex` still writes the build machine's time zone into the PDF's date field; the
     8-page file and the supplement do not.
9. **Omer's revision of the drafts.** Every sentence added today is a draft: the simulate
   sentences, the shortened paragraphs of the 8-page text, the text fixes.
10. **Housekeeping after the merges.** Remove the sub-agent's worktree
    (`.claude/worktrees/agent-adfef001447ad6337`, branch `paper/supplement`) once pull
    request 201 is merged. Refresh `STATUS.md` in full: its dated sections above the new
    pointer still describe the morning of 2026-12-13.

## Traps met this session

- **A review's table "errors" may be the PDF reader's.** Check the source and the compiled
  page before believing one.
- **The paper's "a / b" in Table `tab:ipc26` meant plain / steered.** Two reviewers read it
  as a fraction. Pull request 200 gives the two their own sub-columns.
- **A cut by whole blocks saves less than the blocks measure** when definitions have to
  move with them (the task definitions and the model names moved from the Introduction to
  the Setup).
- **`refs.bib` already held Silver et al. 2024.** Check for a key before adding an entry.
- **Seven tests fail on `main` and are not from this session:** `test_frontier55_tex.py`
  and `test_open_weight_tex.py` assert rows of tables that left the paper on 2026-12-12.
- **The planner-alone list of IPC 2026 and the per-file VAL verdicts are local files**
  (the corpus manifest in the IPC worktree; `results/val-crosscheck/val_items.csv`). The
  generators take them as arguments.
