# STATUS — what is actually left

*Last refreshed 2026-12-13, night (pull requests 198 to 201 merged: the 8-page text, the long text with the approved fixes, the four counts and the supplement are on `main`; a fourth peer review and a readability review were applied to the 8-page text). "State on 2026-12-13, night" is the current state; the sections below it are older.*

> **This is the single, stable entry point for project status, and it is edited in
> place.** Do not write a new dated successor doc. Before quoting any figure, check
> `NUMBERS.md`.

## Where we are

**The goal is to complete the paper.** The goals are set by the decisions of Omer and
his advisors. The paper is also Omer's thesis.

- **Venue:** ICAPS 2027, main track. Abstract 2026-12-07, paper 2026-12-14 (UTC-12).
  8 pages of main content, plus references, plus a supplementary PDF. AAAI-27 author
  kit, double-blind.
- **Two texts.** The 8-page submission, and the long text that continues as the thesis.
- **Who writes.** Since 2026-12-11 the session drafts each paragraph from the outline
  bullets in a shared working doc and Omer revises; he owns the wording. A section goes
  into `main.tex` when he says it is done (`handoff_paper_paragraphs.md`).
- **The paper asks three questions.** RQ1: do the tools help? RQ2: does the model pick
  the right tool? RQ3: does it use what the tool returns?

## State on 2026-12-13, night: everything is merged; the length and the archive are left

- **The 8-page text is the paper (Omer, 2026-12-13).** `paper/main.tex` is the submission, clean; `paper/main_with_notes.tex` is the same text with comments. The long text is legacy and has one file since 2026-12-15, `paper/main_long_with_notes.tex` (`MOVES.md`, last two sections; in older entries `main.tex` means the long text and `main_8page.tex` the 8-page text). `paper/supplement.tex` is the supplementary document (40 pages). Pull requests 198 to 202 are merged, and Overleaf holds the same five files as `main`.
- **Two more reviews of the 8-page text** (`reference/icaps_review_fourth_2026-12-13.md`, score -1; `reference/readability_review_2026-12-13.md`). Omer approved the readability changes, the repeated sentences' removal, the peer review's wording fixes and both tables at 9 point without resizing. All are in, as drafts for him to revise. The supplement uses the paper's words and quotes its sentences as they now stand.
- **Length: the paper is about 0.5 column over 8 pages.** A separate session ("Fit the paper into 8 pages", branch `paper-fit-8-pages`) proposes cuts to Omer and applies what he chooses. The fourth review names candidates (the IPC paragraph of Scope, the second and third paragraphs of the Discussion, the first paragraph of the Conclusion).
- **The results archive is built** (pull request 204, merged; rebuilt 2026-12-14 as `results/release/2026-12-14/supplement_data.zip` for the figure version of the paper, whose README names Figure 2 in place of Table 1, see the notes log of that day): `results/release/2026-12-13/supplement_data.zip`, 30.7 MB, local and not in git. Benchmark files, messages, tool descriptions, run settings and one record per trial with the paper's grade (120,880 records). Rebuild: `tools/release/build_supplement_archive.py --sources results/release/2026-12-13/sources.json --out <dir>`. The build halts unless the records reproduce Table 1, Table 2 and the PlanBench counts and a scan finds no identifying string.
- **The supplement has no marked gap.** Its last column (IPC 2026 without the one set, undelivered planner plans) comes from `tools/reanalysis/ipc26_not_delivered_by_set.py` and a block in `NUMBERS.md`.
- **Open for Omer:** the two changes of content in the abstract that the fourth review proposes (not applied, his decision "good"); the "room to gain" wording for Sonnet; the legacy long text did not receive the readability changes and still writes a creation date into its PDF.
- **Housekeeping:** the worktrees of this work are removed (Omer approved). The merged remote branches `paper/eight-pages`, `paper/supplement`, `paper/review-fixes`, `analysis/review-counts`, `chore/overleaf-sync-8page` and `release/supplement-archive` can be deleted.

## State on 2026-12-13, evening: reviewed, an 8-page text built, four pull requests open

**Start from `handoff_reviews_and_submission.md`.** The sections below this one describe
the morning of 2026-12-13 and earlier.

- **Every section of `paper/main.tex` is prose.** Three reviews of the full draft were
  combined (`icaps_review_consolidated_2026-12-13.md`); all three score it -1 and none asks
  for a new run.
- **On `main` since the morning:** two recounts of plan simulation (`NUMBERS.md`, "Hosted
  simulate, two recounts") and three simulate changes in the long text.
- **Open pull requests, to merge in this order:** 199 (four counts after the reviews), 200
  (the approved text fixes in the long text), 201 (`paper/supplement.tex`, 33 pages), and
  198 (`paper/main_8page.tex`) only after Omer has discussed it.
- **The 8-page text is 0.7 column over 8 pages** since the approved fixes went in. Omer's
  rule: an approved fix is added and the length reported; nothing is cut to make it fit
  again.
- **Omer's decisions on 29 open items** are in a Claude Doc (link in the handoff): 24
  approved, 2 rejected, 2 to discuss.
- **Left:** the two rows to discuss; the length; the results archive, which does not exist
  and cannot be the raw folders; the Setup details that the call asks for in the main
  paper; the supplement's three marked gaps and the tables of the four counts.

## State on 2026-12-13: RQ2 is approved; RQ3 is next

- **RQ2** is in `paper/main.tex` (branch `paper/rq2-approved`), approved by Omer paragraph
  by paragraph in the working doc. It was revised after a review he received: the two kinds
  of miss on plan generation, what a trial with no call costs, extra calls counted as
  "called" minus "alone" with the tools named, and the PlanBench and IPC 2026 counts in
  place of "varies in the same way".
- **Layout (Omer):** the models are told apart by short lists with the names in bold, in
  the doc and in the tex.
- **Nemotron-3-Nano-30B** has one pointer sentence in RQ2 and no figure there (Omer).
- **The new counts are post hoc** and are in `NUMBERS.md`, block "Hosted runs, RQ2: the
  classes of tool choice, by what was called and by grade", from
  `tools/reanalysis/hosted_rq2_classes.py`, which reproduces the frozen class counts and
  right counts of every cell or halts.
- **Caption of Table `tab:frontier`:** one clause added on why, on solve, the trials with a
  right tool result can outnumber the trials that called the task's tool.
- **Two files (Omer, 2026-12-13):** `paper/main.tex` carries no comments, TODO marks or
  note macros in the finished sections; `paper/main_with_notes.tex` is the same paper with
  all of them kept. A finished section goes into both. Both sync to Overleaf.
- **Structure (Omer, 2026-12-13): PlanBench and IPC 2026 get no section of their own.**
  Each RQ section states what all three benchmarks say about its question, so nothing is
  stated twice. The Setup introduces the benchmarks; tokens go to Token Consumption; the
  caveats (set `2048`, `petri-net`, the memory cap, the window) go to Scope of the Claims;
  the "reading" bullets go to the Discussion. The IPC 2026 table stays in the body and the
  PlanBench table in the supplement. On 2026-12-13 Omer had the two sections removed from
  `main.tex`. Their bullets are kept, and still printed, in `main_with_notes.tex`, between
  `NOTES-ONLY` markers. Table `tab:ipc26` stays in both files.
- **In the tex for this change (accepted by Omer, 2026-12-13; branch `paper/fold-benchmarks`):**
  Setup, a paragraph that introduces PlanBench and how it is analysed; RQ1, a PlanBench
  paragraph and a pointer to Table `tab:ipc26`; RQ2, two more calling figures and pointers to
  the tables. Both copies of the paper carry them.
- **Layout fix:** `\outlineflush` now resets the column height after its `\clearpage`. Without
  it LaTeX printed the first column of the RQ2 page stretched over a third of its height.
- **RQ3** is in the tex and on Overleaf (pull request 190, merged), five paragraphs approved by
  Omer on 2026-12-13, with the IPC 2026 material on plans lost after a valid planner result.
- **How numbers are laid out (Omer's comments and an independent reader, 2026-12-13):** a
  number stands beside its model's name; no list of numbers "in respective order" longer than
  two; one range per sentence; no with-tools range beside a without-tools range; the exact
  counts stay in the tables. Applied to RQ1, RQ2 and RQ3 through suggestions he accepted.
- **The lists in RQ1 to RQ3 are prose (Omer, 2026-12-13; branch `paper/lists-to-prose`).** A
  second reviewer's reading, with nine comparable papers read for how they report results,
  found the lists too structured: 19 bulleted lists in the three sections, while none of the
  three ICAPS papers among the nine has a list in its Results. Omer accepted 15 suggestions
  in the working doc and approved the compiled before-and-after pages. No bulleted list is
  left in RQ1 to RQ3. RQ3 keeps "Verdicts", "Plans" and "Sequences of states" as run-in
  headings, and RQ2 keeps "PlanBench" and "IPC 2026" the same way. What left the prose and
  what was added is in `paper_notes_discussions.md`.
- **Six open points from that change, decided by Omer on 2026-12-13 (branch
  `paper/rq2-order-ipc-calls`):** the supplement source now holds Table `tab:verdict-errors`
  (wrong verdicts by direction, ten models, both arms) and Table `tab:ipc26-calls`; in RQ2 the
  paragraphs on PlanBench and IPC 2026 follow the trials with no call; the IPC 2026 paragraph
  gives the planner calls of all six models (post hoc; GPT calls in 17 of 260 trials with the
  plain message, the other five in at least 166); the tab "Results: RQ3" of the doc matches
  the tex. Left as they are: the layout of the RQ2 page until the last sections are written,
  and GPT's count on problem checking (64 valid problems rejected, 3 invalid accepted and 1
  answer with no verdict make its 68 wrong answers; the new table shows it).
- **Token Consumption is in the tex (branch `paper/token-consumption`):** six paragraphs,
  approved by Omer on 2026-12-13 with no comment. The note on the output cap is folded into
  its fifth paragraph. The supplement source holds the recount under every limit since
  2026-12-13 (Tables `tab:cap-frontier`, `tab:cap-open`, `tab:cap-planbench`; branch
  `paper/supplement-cap-table`). Still for the supplement: the time per trial, the median
  thinking tokens.
- **The last three sections are in the tex (branch `paper/discussion-scope-conclusion`,
  2026-12-13).** Discussion: five paragraphs, approved by Omer. Scope of the Claims (four
  paragraphs) and Conclusion (two): first drafts, put in on his word ("sync all the
  sections, I'll revise them afterwards"); they are not approved paragraph by paragraph.
  No section of `main.tex` is bullets any more.
- **Length:** in submission settings (no forced page break) `main.tex` is 14 pages, 12 of
  them before the references, against a limit of 8.
- **Still open for these sections:** Omer's revision of Scope of the Claims and Conclusion;
  for the supplement, the spread over the prompt versions and the IPC 2026 counts without the
  set that carries a solution; before submission, the checklist at the top of `main.tex`
  (`\outlineflush` empty, the comment switch off).
  (4 sections). The PlanBench and IPC 2026 bullets for them are in `main_with_notes.tex`.
- **Next:** Token Consumption.

## State on 2026-12-12, end of day: RQ1 is approved; RQ2 is next

- **RQ1** is eight paragraphs in `paper/main.tex` and on Overleaf, each approved by Omer in
  the working doc. His note at the top of the subsection is removed.
- **Rule for the Results (Omer):** an established finding is stated plainly; Holm's
  correction is named only where it disagrees with the interval.
- **Still bullets:** RQ2, RQ3, Token Consumption, PlanBench, IPC 2026, Discussion, Scope of
  the Claims, Conclusion (8 sections).
- **RQ2** is a first draft of five paragraphs in the working doc (tab "Results: RQ2"),
  written to the plan Omer approved. He has not revised it and it is not in `main.tex`.
- **Next:** Omer revises RQ2 in the doc; then RQ3 onward, each with a paragraph plan first.
- **Decided (Omer):** the post hoc comparison of the two tool arms on IPC 2026 gets no
  sentence in the paper.

## State on 2026-12-12, late: Experimental Setup is paragraphs; RQ1 is a first draft

- **Experimental Setup** is paragraphs in `paper/main.tex` and on Overleaf, written in the
  working doc and revised with Omer paragraph by paragraph.
- **RQ1** is a first draft of seven paragraphs in `main.tex`, under an `\omer{}` note that
  says he has not revised it. It is not done.
- **Still bullets:** RQ2, RQ3, Token Consumption, PlanBench, IPC 2026, Discussion, Scope of
  the Claims, Conclusion (8 sections).
- **The roster stays at ten models** (Omer, after a check by a second model).
- **Next:** Omer revises RQ1; then RQ2 onward, each with a paragraph plan first. Start
  from `handoff_paper_paragraphs.md`. The section below is the state of this morning.

## State on 2026-12-12: the Introduction is paragraphs; every later section is still bullets

- **Done.** The Introduction of `paper/main.tex` is six paragraphs (branch
  `paper/intro-paragraphs`). Omer's notes stand next to the text. The optional schematic
  is still a bullet. The citation for the IPC 2026 numeric track is a `\todo`.
- **Findings in the Introduction are one paragraph (Omer, 2026-12-12).** The detailed
  paragraphs on checking, plan generation, plan simulation, RQ2, RQ3 and tokens are kept
  in the working doc as first drafts for the Results.
- **The cluster runs are out of the paper (Omer, 2026-12-12).** No sentence, table or
  figure of the three local models is left in `main.tex`: the subsection Local Models
  and its six tables are removed, with the local-model bullets of the other sections.
  The runs stay on record in `NUMBERS.md` and the notes log.
- **Background and Related Work is paragraphs (2026-12-12)**, with the schematic of the Introduction
  (`fig:schematic`) and a table of prompt examples (`tab:prompts`). The earlier study of
  the group is not mentioned (Omer and Yarin).
- **The tool arm's system message tells the model to use the tool** (found 2026-12-12 from
  the runs' manifests). On IPC 2026 that message is the steered arm; the plain arm sends
  the role sentence alone. The Three Arms bullets say so. Omer's call: what this means
  for the wording of RQ2.
- **Review and advisor check applied (2026-12-12).** The abstract, the Introduction and
  the Background carry the corrections Omer approved; the term is "PDDL planning tools";
  the benchmark is "the five-task benchmark". Four floats moved to
  `paper/supplement_source.tex`; the body keeps about two pages of floats.
- **Merged and on Overleaf (2026-12-12):** PR 179 (Background as paragraphs, the
  schematic, the prompt table, the approved corrections, four floats to the supplement
  file). The sync ran green and Overleaf's `main.tex` and `refs.bib` equal `main`. No PR
  is open.
- **The output-cap analysis** runs in a separate session (a recount of stored answers,
  post hoc, no new run) and reports to Omer. The sequence-of-tasks idea is dropped (Omer).
- **Next:** Experimental Setup, then the sections in the order of the tex. 14 sections
  are bullets (193 bullets). Paper deadline 2026-12-14 (UTC-12). Start from
  `handoff_paper_paragraphs.md`, rewritten on 2026-12-12.
- **Overleaf.** The Introduction was pushed to Overleaf by hand on 2026-12-12, after a
  pull that held nothing new, on Omer's word ("push to overleaf"). Pull request 178
  carries the same text to `main`.
- **The working doc** has a tab "Paper so far" (the finished sections as clean text), a
  progress bar on its Overview, a tab for Background and Related Work (first drafts of
  five paragraphs), and a tab that keeps the Introduction's detailed paragraphs as first
  drafts for the Results.

## State on 2026-12-10: the outline was reviewed as an ICAPS submission and the chosen fixes are in as bullets

- **Done.** A simulated review and a revision plan were run on `paper/main.tex`
  (`/icaps-reviewer`, `/icaps-revision-strategist`). Verdict: borderline. Omer chose items
  A to H and J to N; they are in `main.tex` as bullets marked "(review 2026-12-10)" and in
  `paper_outline.md`, section 14. No prose, nothing trimmed, no note macro touched, abstract
  and title untouched. No new run and no new analysis; one new block in `NUMBERS.md`
  ("Benchmark fixtures").
- **Days left:** the paper is due 2026-12-14 (UTC-12).
- **Omer's, before submission (the checklist is a comment at the top of `main.tex`):**
  switch the comments off (`\addcommentstrue`), keep one abstract, empty `\outlineflush`,
  decide the citation of the group's earlier study with Yarin, make an anonymous copy of
  `domains/README.md` for the supplement, compile and count the pages.
- **Omer's decisions:** which floats are in the body (a proposed map is in the same
  comment; 11 full-width tables and 4 full-width figures do not fit 8 pages); the list
  still to fill in Models (model identifiers, versions, the frontier cap's value, the
  availability statement); the three wording points of the abstract.
- **Done on Omer's machine, 2026-12-10 (evening), on the same branch (PR #174, open):**
  the "called" column in Table `tab:frontier` (item I); the table of how the lost traces
  ended, ten models (Table `tab:lost-traces`, generator
  `tools/reanalysis/hosted_lost_traces_tex.py`); the split of verdict errors by valid and
  invalid inputs for the six hosted open models (registered output of the frozen analyses,
  one bullet under RQ1). All from the two frozen outputs, none recomputed; figures in
  `NUMBERS.md`, "Added 2026-12-10" at the end of the hosted open models' block.
- **Overleaf was pulled before the edit:** no co-author edit since the sync of 2026-12-07.
  **The paper compiles:** no error, no undefined reference; 27 pages with the comments on
  and the floats flushed (26 before the two tables changed).
- **Decided by Omer the same evening and applied:** in Table `tab:frontier` "alone" is
  shown without its interval, as in Table `tab:hosted-open`, and the model names are on
  two lines, so the table fits the page at its normal size (no scaling); the lost-traces
  table has no turn-limit column, its caption says that no lost trace ended there; the
  clause on "alone" in the caption of Table `tab:hosted-open` now says both measures are
  as in Table `tab:frontier`; the float map counts 12 full-width tables.
- **Still open:** a read of what the models object to in valid files (a sample of the
  stored answers). **Omer's:** the wording of the three captions marked TODO.
- **Merged and on Overleaf (2026-12-10):** Omer allowed the merge of PR #174; the sync
  to Overleaf ran green and Overleaf's `main.tex` equals `main`. No PR is open.

## State on 2026-12-06: every hosted run is finished and in the paper

This section is the current state. The long paragraphs further down ("The frontier
models") are the record of how it was reached and say "running" or "not started" for
things that are done.

- **Runs.** Nothing is running. Through the gateway, on the same trials: four frontier
  models (GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5) and six
  hosted open-weight models (Qwen3.6-27B, Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B,
  Qwen3.5-397B, Nemotron-3-Nano-30B), each complete in both arms and read with its
  frozen analysis. PlanBench through the gateway: the same ten models, graded and read.
  The dropped models stay out (Qwen3.5-9B, Llama-3.3-70B, Gemma-4-31B, GLM-5.3-Flash,
  DeepSeek); Opus is not run.
- **One tripwire fired and was audited:** Nemotron's unaided solve arm, 88 answers no
  reader read. The registered figure stands (`NUMBERS.md`, "Hosted open models").
- **Lead data (Omer, 2026-12-05).** The Results lead with these API runs; the three
  cluster models are a supporting block (subsection Local Models).
- **Narrative, as reworded on 2026-12-05 (Omer).** A correct tool helps only as far as
  the model calls it and carries its result into the answer. Checking: when a model
  calls the validator and then answers, its verdict is right (nine of the ten API
  models; Nemotron calls and does not stop). Planning: the tools add where the model is
  weak alone and calls the planner; nothing at the frontier on problems this small, and
  nothing where the model does not call (on PlanBench four of the six open models do
  not call, and the two that call gain). Tracing: the tools do not help.
- **In `paper/main.tex` and on Overleaf (PRs #164 to #169, all merged):** the figure of
  both arms per task (ten models), Table `tab:frontier`, Table `tab:hosted-open` (six
  models), Table `tab:tokens` (token consumption, ten models, post hoc), Table
  `tab:pb-frontier` (PlanBench, ten models), the bullets in the reworded narrative, and
  each section's floats printed next to it (`\outlineflush`, to be emptied before
  submission). The filed PlanBench study (Haiku 4.5) and the published GPT-4 row are out
  of the paper. ACPBench Hard is out of the paper (Omer; another session's record).
- **Simulate grade (Omer, 2026-12-07).** The grade of simulate is the exact trace in
  every table and figure. Table rq1-simulate and its by-length figure (the cluster
  block) were rebuilt on it; the per-state scores (share of states right, strict and
  lenient) are out of the paper's tables and figures and kept as a separate analysis for
  a later discussion. That analysis was run on the ten hosted runs, post hoc
  (`tools/reanalysis/hosted_simulate_states.py`; `NUMBERS.md`, block "Hosted simulate,
  the answers that are not an exact trace"; in no tex). Open, Omer's decision: on
  parking the answer key holds no value for `(total-cost)`, which the problems set to 0,
  so an answer that writes it is wrong under the exact trace. Measured post hoc on the
  hosted runs (`hosted_simulate_total_cost.py`; `NUMBERS.md`, block "Hosted simulate with
  `total-cost` ignored"): 15 trials per arm; with the fluent ignored every difference
  moves toward the unaided arm or stays (0.0 to -4.3 points) and the interval is below
  zero for GPT and Sonnet 5.5. The registered figures stand. In the paper as one bullet
  in Grading and Statistics (Omer, 2026-12-07: "add it").
- **Generators** (they read frozen outputs kept outside the repository):
  `hosted_runs_tex.py`, `hosted_open_runs_tex.py`, `hosted_runs_figure.py`,
  `hosted_token_consumption.py` with `hosted_token_consumption_tex.py`,
  `planbench_hub_tex.py`, all under `tools/reanalysis/`. A rerun of the open-model
  analysis needs the audit options for Nemotron's tripwire (notes log, 2026-12-05).
- **Open with Omer:** which of the cluster block's tables and figures stay in the body;
  where Token Consumption finally sits; the supplement's material from the filed
  PlanBench study; the prose (his). **Open for the session:** the open models' PlanBench
  calibration record into the registration on the local runner branch (on Omer's word).
- **Check of 2026-12-06 (after the Overleaf pull of that day).** All 20 single-task arms
  hold 4,560 rows and all 40 PlanBench cells 600; no data file is newer than the analysis
  that read it. The rows of Tables `tab:frontier`, `tab:hosted-open`, `tab:tokens` and
  `tab:pb-frontier` and the figure were generated again from the frozen outputs and equal
  the paper's; every figure of the API runs in the bullets (Introduction, RQ1 to RQ3, Token
  Consumption, the output-cap note, PlanBench, Discussion) was checked against those
  outputs. The bullets of the Local Models block were not part of this check. Two token bullets were made exact (they listed part of the cells). The open
  models' PlanBench cap recount and token counts are now computed (`NUMBERS.md`, "Output
  cap and response time", added 2026-12-06): no cell changes under a 4,096-token cap. The
  abstract and title that came from Overleaf were not edited; two of the abstract's
  figures are marked for Omer in a comment under it ("2-8 times" against 2.1 to 9.7 in
  Table `tab:tokens`; "improve domain and problem validation" does not hold for Nemotron
  on problem validation). The IPC 2026 numeric run is another session's and is not
  complete; nothing of it was read. (Since 2026-12-12 it is complete, in `NUMBERS.md`, block
  "IPC 2026 numeric track", and in the paper as outline bullets and Table `tab:ipc26`.)
- **The gateway key** was due to expire on 2026-12-08; Omer said it can be extended. No
  run needs it now.

## Which data answers what

**Changed on 2026-12-05 (Omer): the Results lead with the API runs.** RQ1, RQ2 and RQ3 are
answered first from the ten models run through the gateway on the same trials (four
frontier, six hosted open-weight, all complete and read; `NUMBERS.md`,
"Hosted frontier runs" and "Hosted open models"). The cluster runs of the table below
are now a supporting block of the Results (subsection Local Models): the smaller models,
the steered prompt and the breakdown by problem size. The table is the state before this
change and still says which cluster run carries which of those analyses.

| question | data | state |
|---|---|---|
| RQ2, RQ3 | the October rerun, tool arms (`results/delivered-rerun`) | final |
| RQ1 on validate_domain, validate_problem, validate_plan | the October rerun, tool arms against its own no-tools arm | final |
| RQ1 on solve and simulate | **the matched run** (below) | complete and analysed 2026-11-26; readout with Omer |
| Frontier rows | a new Claude run (below) | Haiku 5.5 and Sonnet 5.5; complete and analysed 2026-11-26; readout with Omer (PR #155, merged 2026-11-29) |
| PlanBench | its own registered study (Haiku 4.5), and since 2026-12-05 the ten models through the gateway, four frontier and six hosted open (Table `tab:pb-frontier`) | the filed study is final and was dropped from the paper on 2026-12-05 (Omer; its tables are kept in `paper/draft_prose_2026-12-01.tex`); the hosted open models' PlanBench is complete, read and in the table since 2026-12-05 |

Supplement material, in full, with one pointer sentence in the body: the May sweep
(`sweep5v2-live`, `sweep6-live`), the corrected-prompt control, the pilots, the old
Claude runs, the prompt fault and the registered deviations. Four things stay in the
body as constraints and observed behaviour: the problems are small and the planner
always solves them; the simulate tool answers in a different notation and the context
fills up; two of the three models are quantized; the Claude models run under different
conditions.

## The matched run

Three models (Qwen3.5-9B, Gemma-26B, Qwen3.6-35B), thinking off, solve and simulate,
three arms in one job: no tools with the format-stated system message, tools plain,
tools steered. 300 trials per model, task and arm: 5,400 trials. Decided by Omer on
2026-11-25 (`reference/datasets_breakdown.md`, option 1), in place of the full unified
run approved earlier that day.

- **Registered and frozen 2026-11-25:** `reference/matched_run_prereg.md`, package hash
  `1f3d0f84…`, on `main` (PR #152). Harness flag merged: PR #151, `main` at
  `3044981`.
- **Smoke passed** 2026-11-25 (job 24499771), all seven registered checks.
- **Full run:** job **24502726**, 2026-11-26 07:09 to 12:34 IST, on Omer's word. Six
  cells, 5,400 rows, every task COMPLETED on its first start, no preemption. Copied to
  `results/matched-run/` on his go-ahead, with no results file or log opened.
- **Deviation 1 (registration, section 11):** on Omer's request Gemma-26B's two cells
  were read on 2026-11-26 while three cells were still running. The registered analysis
  on the complete run is the record.
- **Frozen analysis: run 2026-11-26**, once, with the registered hash (and once more,
  byte-identical, to write `NUMBERS.md`). No tripwire fired, no cell VOID.
  **Readout: `reference/matched_run_readout.md`**; tables in `NUMBERS.md`, section
  "Matched run"; run record in section 9 of the registration.
- **Bottom line, registered grade, tools (plain) minus no tools, same run.** Solve: tools
  ahead for all three models, +50.3 [+37.3, +63.3] (Qwen3.5-9B), +36.0 [+23.0, +49.7]
  (Gemma-26B), +11.0 [+2.3, +19.7] (Qwen3.6-35B, not after the Holm adjustment; +21.7
  with the tool named). Simulate: no model has tools ahead; for Gemma-26B the unaided
  arm is ahead, -14.0 [-25.3, -3.7], not after Holm. Unaided solve 41.3 to 68.3%; with
  tools 79.3 to 94.0% (plain), 90.0 to 94.7% (steered).
- **Tables and figures rebuilt (Omer, 2026-11-26: "Yes, rebuild"), PR #154, merged 2026-11-29.**
  Tables rq1-simulate, rq1-solve and rq1-planlen and the two by-length figures now take
  their open-model rows from this run (`tools/reanalysis/rq1_matched_metrics.py`, which
  halts unless its counts equal the frozen analysis output; `NUMBERS.md`, block
  "RQ1-MATCHED-METRICS"). New Table rq1-matched: the three arms with their paired
  differences. Claude rows unchanged. No paragraph was edited: the sentences whose
  numbers no longer match the tables carry `% TODO(Omer)` and are listed, old and new,
  in the PR's body. `paper_outline.md` 4.3 and 4.4 carry this run's numbers.

## The frontier models

Separate corpora, never pooled with or ranked against the open models. The dated record of how these runs were set up and run (2026-11-25 to 2026-12-05) was moved out of this file on 2026-12-10 and is in `paper_notes_discussions.md`, entry "2026-12-10 — STATUS: the frontier-models history moved here". Current state: "State on 2026-12-10" and "State on 2026-12-06" above. Readouts: `reference/frontier55_readout.md` (the direct-API Claude run, supplement); the gateway runs' figures are in `NUMBERS.md`, blocks "Hosted frontier runs", "Hosted open models" and "PlanBench through the gateway".

## The paper file

`paper/main.tex` is in **outline mode since 2026-12-01** (Omer): every section is a short
bullet list of what to discuss, for Omer to write in his own words, with the generated
body tables and figures in place. The prose draft that stood there is kept word for word
in `paper/draft_prose_2026-12-01.tex` (not compiled, not on Overleaf). The floats that
`paper_outline.md` sends to the supplement (task examples, prompts listing, plan length,
context pilot, funnel, PlanBench ladder, domain sizes, the technical appendix) and the
Reproducibility Checklist are only in that file now. The older material is in
`paper/supplement_source.tex`. Generators: `paper/README.md`.

## Next steps (as of 2026-12-10, finished items removed)

**For Omer**

1. PRs #154 to #158 are merged (2026-11-29). The body of #154 lists the sentences
   that quote superseded numbers; the body of #156 lists the 27 paragraphs that quote
   the earlier Claude runs.
2. Say whether a second, descriptive reading of Haiku's prose traces on simulate is
   wanted (`reference/frontier55_readout.md`, section 5).
3. Write the text. Decided 2026-11-26: the Claude results stay in a small section of
   their own for now; RQ3 quotes the registered trace-loss range with the other
   reading in one clause; PlanBench stays in the body. The `% TODO(Omer)` marks in `main.tex` show where a sentence points
   at moved material.
4. Read `thesis_literature_review.md`: its four questions and its nine "to verify"
   papers.
5. Laptop, when convenient:
   `python3 tools/checkpoints/refresh_frontier_overlays.py --write --force` (until then
   `checkpoints/e2e-overlay/derived_reports.zip` holds the July table, 456 rows).

**For the session**

1. Now that the matched run is complete: remove the four extension models
   and the gpt-oss effort flags from `cluster-experimenting/`, and correct the script
   header comments.
2. Backup zips under `checkpoints/` for `results/control-promptfix`, the pilots,
   `results/matched-run*` and `results/frontier55*`.

**Before submission:** turn off the comment switch in `main.tex`; check the final PDF's
metadata; anything attached is an anonymous copy (PR #134, closed, holds the release files).

## Rules that bind every step

- The corpora are never pooled (the May sweep, the October rerun, the control, the
  matched run, the pilots), and a figure from one never stands in for a cell of another.
  Open models and Claude are never pooled.
- A comparison that needs the full final answer uses a run that stored it, never the May
  sweep (500-character answers).
- Frozen corpora are never re-graded in place. A corrected figure goes beside the frozen
  one, marked post hoc. New analyses of old data are exploratory and are said to be so.
- `NUMBERS.md` before prose; `/verify-claims` on every paper edit with a number. Table
  rows in the tex are pasted from the generators and never edited by hand.
- **The JSON-schema constraint meant for the unaided arm never took effect**, in the May
  sweep or the rerun. Never write that unaided answers were sampled under it (the frozen
  rerun readout's E2 caveat says so and is false). The pilot's constrained cell is a
  separate condition.
- The 35B calling rate differs between the May sweep and the rerun: quote both.
- Paper edits: a short branch off `main`, a PR, Omer merges; `sync_overleaf.sh pull`
  first. A merged PR that touches the synced files pushes to Overleaf by itself.
- Ping Omer before any SSH or SLURM action. Itemize any dollar spend before making it.

## Pinned commits and the frozen check

- **Rerun:** harness tag `delivered-rerun-harness` (`4b2fe6e`), analysis tag
  `delivered-rerun-analysis-frozen` (`d558946`).
  `python -m tools.delivered_rerun.run --print-package-hash` must end `822aace9ef8a…`.
- **Control:** `python -m tools.reanalysis.control_prompt_fix --print-package-hash` must
  give `825dab63…` (`reference/control_prompt_fix_prereg.md`, section 9).
- **Matched run:** package hash `1f3d0f84…` (`reference/matched_run_prereg.md`, PR #152).
- **Steering control and budget probe:** the sha256 of each of
  `tools/ntster_{h4,factorial,f_gate,common}.py` must appear in
  `reference/ntster_h4_prereg.md`, and that of `tools/budget_probe_analysis.py` in
  `reference/frontier_budget_probe_prereg.md`.
- Files under these hashes keep old statements and old paths in their comments.
  `MOVES.md` resolves the paths. Never repair them.
- `tests/test_delivered_rerun_analysis.py` fails 1 of 428 inside the main checkout
  because the venv sits inside the repo; not a code fault. In a fresh checkout the
  corpora come from the checkpoint zips (`checkpoints/delivered-rerun/README.md`);
  `results/derived/gt_cache.json` exists only on the laptop.

## Pull requests

Merged and open PRs: run `gh pr list --state all --limit 30`. The notes log records each merge.
Closed: #132, #137 (branches kept).

Closed without merging (state checked 2026-11-26):

- **#144** "Future Work adds the restating question". Its one idea is kept as a
  future-work item in `paper_outline.md`.
- **#134** release files (licences, `CITATION.cff`), set aside while a submission is
  under anonymous review. Release terms are decided: code MIT, data CC BY 4.0, BGN
  Technologies as owner (confirm its exact legal name), Omer as author, lab SPL-BGU.

## Hygiene (Omer's to run)

Agent worktrees and merged branches; `.DS_Store` files; `checkpoints/rq-sweep5v2/`; the
old Overleaf zip; `results/derived/meeting_2026-11-01/`; two old stashes. Figure files
deleted from `paper/figures/` stay on Overleaf until removed there by hand.
