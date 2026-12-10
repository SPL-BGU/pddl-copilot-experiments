# STATUS — what is actually left

*Content last refreshed: 2026-12-10 for the review of the outline and the three items done that evening (see "State on 2026-12-10" below), 2026-12-07 for the simulate grade (exact trace only; see the bullet "Simulate grade" below), 2026-12-06 for the hosted runs and the paper file (PRs #164 to #169 and the check of the same day; see "State on 2026-12-06" below) (the rest as of 2026-11-29: PRs #154 to #158 merged, no PR open; the token
analysis is kept as an analysis and is not part of the ICAPS paper). The step-by-step record of earlier work is in
`paper_notes_discussions.md`.*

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
- **Who writes.** Omer writes the prose himself. The session outlines and analyses
  (`paper_outline.md`), and checks numbers.
- **The paper asks three questions.** RQ1: do the tools help? RQ2: does the model pick
  the right tool? RQ3: does it use what the tool returns?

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
  complete; nothing of it was read.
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

Separate corpora, never pooled with or ranked against the open models. The old runs
(Haiku 4.5, Sonnet 4.6) go to the supplement. PlanBench is left as it is.

- **Claude Haiku 5.5 and Sonnet 5.5 (Omer, 2026-11-25 and 2026-11-26).** Five tasks,
  wordings v11 to v13, two arms (no tools by Batch, tools by live calls the same day),
  18,240 trials. Haiku runs with thinking off; Sonnet at its lowest setting, which
  returned no thinking in the pilot. Registration:
  `reference/frontier55_prereg.md` on branch `frontier/claude-55-run` (not on `main`
  yet); runner `tools/frontier55/`. Pilot passed 2026-11-26 (640 trials, 11.43
  dollars). **Full run started 2026-11-26 about 07:20 UTC** from the worktree
  `.claude/worktrees/frontier55`, into `results/frontier55/`, with enforced limits of
  60 and 430 dollars. At 10:02 UTC both runners were alive and the tool arms held
  3,099 (Haiku) and 2,108 (Sonnet) of 4,560 rows; the no-tools batches are fetched
  after the tool arms end. If a process dies: start the same three commands again for
  that model (`batch-submit`, `live`, `batch-fetch --wait`, same `--out`, `--gt-cache`,
  `--marketplace-path external/pddl-copilot-5e4f9c0` and `--max-usd`); they resume and
  never resend a batch; a leftover `.lock` is removed by hand. Both arms of a model are
  meant to fall on one UTC day (registration, section 6).
  **Complete and analysed (2026-11-26), PR #155, merged 2026-11-29.** All four folders hold 4,560
  rows; every request on 2026-11-26 UTC; no refusal, no error row; spend 20.25 dollars
  (Haiku) and 294.49 (Sonnet). The analysis (`tools/reanalysis/frontier55.py`) was
  frozen at package hash `0cbb69b7…` before any row was read (freeze commit `621f07c`;
  five gates, an independent review in three passes; Omer accepted the open points).
  One tripwire fired and was audited (six notes between tool calls in Sonnet's tool
  arm; the provider counts zero thinking tokens for them). **Readout:**
  `reference/frontier55_readout.md` on that branch; tables in `NUMBERS.md`, "Claude
  run".
  **Bottom line, tools minus no tools.** Haiku 5.5: tools ahead on solve (+21.3 [+7.7,
  +36.3]; 73.7 to 95.0%), validate_domain (+17.5) and validate_problem (+8.8); no
  difference shown on validate_plan; on simulate the unaided arm is ahead (-20.3
  [-30.7, -11.0]). Sonnet 5.5: unaided 94 to 99.7% on four tasks; tools ahead only on
  validate_problem (+3.8 [+2.2, +5.7]); simulate -8.7 [-17.0, +0.0], no difference
  shown. Tool right and answer wrong: nothing on verdicts, 3.0 to 5.1% on plans, 53.0
  to 78.0% on traces. With tools, 204 of Haiku's 300 simulate answers are the trace in
  prose, which the grade does not accept (a post hoc description).
  **These are not the old runs' models:** the merged draft's "22 to 29% unaided solve"
  is Haiku 4.5 and Sonnet 4.6 and does not describe this run.
  **In the paper (Omer, 2026-11-26: "Yes, build it"), PR #156, merged 2026-11-29:** a subsection
  "Frontier Models" at the end of the Results holding Table claude (ten rows, read
  from the frozen output by `tools/reanalysis/frontier55_tex.py`) and no text yet. The
  rows of the earlier Claude runs left the six body tables that carried them and the
  three figures with Claude panels; they are in `paper/supplement_source.tex` word for
  word. Open-model rows are byte-identical. 27 paragraphs that quote the earlier Claude
  runs carry a `% TODO(Omer)` comment (listed in the PR). PlanBench and its funnel
  figure are unchanged (Haiku 4.5). `paper_outline.md` section 7 carries the new
  numbers. Still to add to the registration: the cluster's tool library versions.
- **Where the Claude rows go (Omer, 2026-11-26): their own section only.** Done in
  PR #156.
- **`gpt-6.2-sol` and hosted `Qwen/Qwen3.6-35B-A3B` (Omer, 2026-11-26).** The Qwen run
  is the same weights as the local 35B at full precision (host: Novita), as an anchor
  that measures the cost of the local 4-bit quantization. Runners, their tests (366
  checks) and a registration draft (`reference/hosted_gpt_qwen_prereg.md`) are
  committed on branch `frontier/gpt-qwen-run` (worktree
  `.claude/worktrees/hosted-models`, commits `102458f` and `33cc879`); no request was
  ever sent to either provider. Estimated cost: GPT 261 to 453 dollars (ceiling 927),
  Qwen about 56 (ceiling 158). Still to do: an independent review of the runners,
  Omer's answers (below), the itemized cost in chat, a pilot, the full run.
  **Route changed (Omer, 2026-12-01): both runs go through an inference gateway he has
  access to, not through OpenAI's and Novita's own APIs.** Budget 1,200 dollars, which
  he can raise; he offered to add a Gemini model or another relevant one. The branch is
  on GitHub since 2026-12-01. The runner refuses any address but the two registered
  ones, so the draft and the runner need a registered change of route before anything
  is sent. Not known yet: the gateway's address and request format, the model names it
  serves, its prices, whether its Qwen is full precision (the point of that run), and
  whether it offers a half-price batch route (the draft's GPT no-tools arm assumes one).
  No key and no address of the gateway is stored in the repository; both are kept in a
  private file on the laptop. For the double-blind submission the paper needs a
  wording for the access route that does not identify who operates it.
  **State on 2026-12-01:** the gateway's free listings were read (no model request
  sent): GPT at 2.00 / 10.00 with no batch route, hosted Qwen at no charge with its
  precision not stated, Gemini 3.1 Pro at 2.00 / 12.00. **Omer added Gemini 3.1 Pro as
  the third vendor.** Estimates: GPT 288 to 508 dollars, Gemini about 310 to 564. The
  runner and the draft are being adapted to the gateway for the three runs; then an
  independent review, the itemized cost, and a pilot on Omer's go-ahead.
  **Settled on 2026-12-01:** GPT and Gemini run at their default thinking setting;
  plumbing probes (half a cent) showed all three models work through the gateway; the
  output cap applies to the visible answer, with a thinking allowance on top (the
  session's choice on Omer's delegation); the hosted Qwen is read as a robustness
  check of the local result unless its build is established as FP8 or BF16.
  **The hosted Qwen (Omer, 2026-12-01):** a second run of the same model on a hosted
  deployment, stated as a fact with no apology; its precision is not stated by the host
  and is not chased further; no claim about quantization is made from it.
  **Open:** the real cost, which the pilot measures.
  **Runner reviewed (2026-12-01):** an independent review found the trials, prompts and
  grade the same as the Claude run's, and faults in the spend stops and in the cleaning
  of error text (two arms at once could double a stop; a timed-out request counted as
  free; an address could reach a log before the first good reply; the listing probe
  followed redirects). They are being fixed before any paid request. The free tool
  check passed (1,520 of 1,520 fixtures). **Pilot approved by Omer** for the three runs
  with stops of 60 dollars each (GPT, Gemini) and 1,500 requests (hosted Qwen);
  estimate 23 to 51 dollars.
  **New decisions (Omer, 2026-12-01), not started:** (1) Claude Haiku, Sonnet and Opus
  are added to the gateway runs, so that every vendor goes through one route; the
  gateway lists the 5.5 versions of all three. This is a new corpus, never pooled with
  the direct-API Claude run. (2) PlanBench is rerun through the gateway with the models
  of the single-task experiment, as a replacement for the filed PlanBench study (Haiku
  4.5); it needs its own registration. (3) He will raise the budget when needed and is
  open to a wider roster. The cluster runs stay the lead data for the open models.
  **Hold of 2026-12-01 lifted by Omer the same day.** Pilot done (23.64 dollars at list
  prices, counts only, no outcome read); the amended pilot check passes on all six
  folders. A duplicate-request test showed the gateway returns a fresh answer each
  time. Measured full-run cost: GPT about 190 dollars, Gemini about 380, hosted Qwen
  none. The full runs start just after 00:00 UTC (both arms of a model on one UTC day).
  The hosted-runs branches are kept on the laptop and are not on GitHub.
  **Claude Haiku 5.5 and Sonnet 5.5 through the gateway:** code reviewed, pilot passed
  (12.55 dollars), full runs scheduled for the same night (about 20 and 333 dollars).
  Order after that (Omer): PlanBench, then Opus. **The analysis of the five runs is frozen** (again on 2026-12-02 at
  package hash `8353f75e…`, before any row was read: identical set-up replaces the
  same-day rule, Omer). Four paid runs are being collected since 00:05 UTC on
  2026-12-02; the hosted Qwen run was paused and resumes after them. Next: when the runs end,
  the apparatus checks, the frozen analysis, the readout and a `NUMBERS.md` entry.
  **PlanBench through the gateway (state on 2026-12-02, 11:30 UTC):** the four frontier
  models' calibrations passed (counts only, 4.55 dollars); the analysis is frozen at
  package hash `5f508e9c…` (local tag `planbench-hub-analysis-frozen-20261202`) after
  two independent reviews; graded runs estimated at 136.62 dollars for the four (Haiku
  3.15, GPT 24.35, Sonnet 47.26, Gemini 61.86). Each model's graded run starts by itself
  when its single-task run is complete (Omer, 2026-12-02); the ten hosted open models'
  single-task runs start after those four PlanBench runs. Next for PlanBench: grade,
  run the frozen analysis, readout, `NUMBERS.md`; then calibrate and run the open
  models; Opus last.
  **Single-task frontier runs done and read (2026-12-02, 17:30 UTC):** GPT, Gemini,
  Haiku and Sonnet complete (4,560 rows per arm), read with the frozen analysis, no
  tripwire. In the paper as Table `tab:frontier` with results bullets (branch
  `paper/hub-frontier-table`); figures in `NUMBERS.md`, block "Hosted frontier runs".
  Left: the hosted open models (their block and rows are added when they finish), the
  conclusion of the Frontier section (Omer, after the open models), PlanBench (graded
  runs of the four started 15:24 to 17:27 UTC).
  **PlanBench, the four frontier models: done and read (2026-12-03).** Graded and read
  with the frozen analysis (`5f508e9c…`); figures in `NUMBERS.md`, block "PlanBench
  through the gateway"; at ceiling without tools (96.0 to 100.0%). Not in the paper file
  yet (the section's bullets and the two PlanBench tables still show the filed Haiku 4.5
  study). The ten hosted open models' single-task runs are running since 2026-12-02
  23:38 UTC; after them: their frozen analysis, the open models' PlanBench (calibration
  first), Opus last.
  **Hosted open group, final at eight models (Omer, 2026-12-03):** the hosted
  Qwen3.6-35B, Qwen3.5-9B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B,
  Llama-3.3-70B, Nemotron-3-Nano-30B. Gemma-4-31B and GLM-5.3-Flash were dropped on
  2026-12-03 (their partial rows stay on disk, unread); DeepSeek earlier.
  **Six models since 2026-12-03, late (Omer):** Qwen3.5-9B was cancelled (its with-tools
  arm had nearly stalled; rows kept: 4,560 without tools, 723 with) and Llama-3.3-70B is
  left out (the gateway's serving of it accepts one tool call per reply and rejected a
  with-tools request after 6 trials; 4,559 no-tools rows kept). Neither has both arms,
  so neither is in the frozen analysis. **Models that are not run to the end do not
  appear in the paper at all, not in the body and not in the supplement (Omer,
  2026-12-04):** this holds for Qwen3.5-9B, Llama-3.3-70B, Gemma-4-31B, GLM-5.3-Flash
  and DeepSeek. The record of why each was dropped stays in
  `paper_notes_discussions.md`. Left: Qwen3.6-35B, Qwen3.5-397B (running), Qwen3.6-27B,
  Qwen3.5-35B, Qwen3.5-122B, Nemotron-3-Nano (paused, they follow). The gateway key
  expires on 2026-12-08: every hosted run, the open models' PlanBench included, ends
  before that unless Omer extends it.
  **State on 2026-12-05, 13:30 UTC.** Hosted open models complete and read with the
  frozen analyses: Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B (`NUMBERS.md`,
  "Hosted open models"). Still running: Qwen3.6-27B (13 no-tools rows to fill after its
  tools arm) and Nemotron-3-Nano. Opus 5.5 is not run (Omer, 2026-12-04). The open
  models' PlanBench is not started. **Next (Omer, 2026-12-05):** the completed
  single-task results and the completed PlanBench results go into the paper today, with
  a note in the table or figure for what is not complete yet; then the narrative is
  agreed with Omer and the paper's bullets are revised to it. A new benchmark, ACPBench
  Hard (ICLR 2026), was piloted on its dev set on 4 and 5 December: with the task in
  words and the model writing its own PDDL the tools do not help (GPT 204 without and
  205 with tools of 250, Haiku 219 and 217 of 320, Qwen3.5-397B 46 and 15 of 80);
  whether it enters the paper is not decided, and its test set is unrun. Token
  consumption of the hosted runs is evaluated for six models and waits for the rest
  before it enters `NUMBERS.md`. Details: `paper_notes_discussions.md`, entries of
  2026-12-04 and 2026-12-05.
  **In the paper since 2026-12-05 (PR #164, merged by Omer).** Table `tab:hosted-open`
  in Frontier Models: the four complete hosted open models, with a note row each for
  Qwen3.6-27B and Nemotron-3-Nano-30B (generator
  `tools/reanalysis/hosted_open_runs_tex.py`; when a run completes: frozen analysis,
  generator, paste, `NUMBERS.md`). Table `tab:pb-frontier` in the PlanBench section: the
  four frontier models, with a note row that the hosted open models are not run
  (generator `tools/reanalysis/planbench_hub_tex.py`). **Narrative agreed with Omer the
  same day, and the bullets revised to it:** the tools make checking reliable when the
  model calls them; they add to planning where the model is weak alone and nothing at
  the frontier on problems this small; they do not help on traces. The output-cap
  recount is a statement about effort, post hoc, and is not an RQ1 claim (no model was
  run under a smaller cap). **On Overleaf since 14:02 UTC the same day:** the sync Action
  stopped on its guard, because the newest Overleaf commit was Omer's edit of
  2026-12-05 (which is in the merge, checked file by file); the push was then made by
  hand with the script's override, on Omer's word, and Overleaf's four paper files
  equal `main`'s. **Open with Omer:** where the hosted open models sit, the filed
  PlanBench tables and the GPT-4 row, whether the open models' PlanBench starts,
  whether token consumption (eight runs evaluated, kept locally) enters the paper.
  **Settled (Omer, 2026-12-01):** the paper's Claude rows come from the new gateway
  run, at the provider's default thinking setting; the direct-API Claude run goes to
  the supplement as a check. **Open:** facts about the gateway (limits, billing,
  caching, what the open-model builds are), sent to Omer as one list of questions;
  PlanBench's exact scope, fixed in its registration.

## The paper file

`paper/main.tex` is in **outline mode since 2026-12-01** (Omer): every section is a short
bullet list of what to discuss, for Omer to write in his own words, with the generated
body tables and figures in place. The prose draft that stood there is kept word for word
in `paper/draft_prose_2026-12-01.tex` (not compiled, not on Overleaf). The floats that
`paper_outline.md` sends to the supplement (task examples, prompts listing, plan length,
context pilot, funnel, PlanBench ladder, domain sizes, the technical appendix) and the
Reproducibility Checklist are only in that file now. The older material is in
`paper/supplement_source.tex`. Generators: `paper/README.md`.

## Next steps

**For Omer**

1. PRs #154 to #158 are merged (2026-11-29). The body of #154 lists the sentences
   that quote superseded numbers; the body of #156 lists the 27 paragraphs that quote
   the earlier Claude runs.
2. Say whether a second, descriptive reading of Haiku's prose traces on simulate is
   wanted (`reference/frontier55_readout.md`, section 5).
3. For the hosted runs (GPT, hosted Qwen, possibly one more model): give the gateway's
   address and set its key in the shell (not in chat or in a file); say yes or no to
   GPT at reasoning "low" (it cannot be turned off); answer the draft's open questions
   (GPT's output cap counts its hidden reasoning: keep 8,192 and 6,144 or raise them;
   prompt caching off for GPT; what to do if the Qwen host refuses temperature 0);
   say whether a Gemini model is added, and which.
4. Write the text. Decided 2026-11-26: the Claude results stay in a small section of
   their own for now; RQ3 quotes the registered trace-loss range with the other
   reading in one clause; PlanBench stays in the body. The `% TODO(Omer)` marks in `main.tex` show where a sentence points
   at moved material.
5. Read `thesis_literature_review.md`: its four questions and its nine "to verify"
   papers.
6. Laptop, when convenient:
   `python3 tools/checkpoints/refresh_frontier_overlays.py --write --force` (until then
   `checkpoints/e2e-overlay/derived_reports.zip` holds the July table, 456 rows).

**For the session**

1. The matched run: done; PR #154 carried the tables and figures.
2. The Claude run: done; PR #155, and its table in the paper in PR #156.
   The token-consumption analysis Omer asked for on 2026-11-26 is done: PRs #157 and
   #158 (report in `development/token_consumption/README.md`;
   descriptive and post hoc). **Not in the ICAPS paper (Omer, 2026-11-29):** it is kept
   as an analysis that was made, under its date of 2026-11-26, and may be added if a
   full thesis is written. The optional section that stood in `paper/main.tex` since
   2026-11-26 was taken out before the merge and is kept as
   `development/token_consumption/section_for_thesis.tex`; nothing in `paper/` uses the
   analysis. The two older cost claims it contradicts keep their dated marks
   (`NUMBERS.md` S2-C; the supplement source's "What the Tool Costs"). Nothing is open
   on it for the paper; before any later use, its three sources are to be verified.
   `paper_outline.md` still lists "cost in tokens" among the supplement's items; that
   line is older than this analysis and is Omer's to keep or drop.
3. The GPT and hosted Qwen runs: review the runners, itemize the cost, pilot, run,
   once the keys exist. Before any paid request the itemized cost goes to Omer; stop
   and ask if an estimate passes 500 dollars.
4. Now that the matched run is complete: remove the four extension models
   and the gpt-oss effort flags from `cluster-experimenting/`, and correct the script
   header comments.
5. (Done 2026-12-01: the checklist left `paper/main.tex` with the outline-mode change.)
6. Backup zips under `checkpoints/` for `results/control-promptfix`, the pilots,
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

Merged: #130, #133, #135, #136, #138 to #143 (2026-11-22), #145 to #148 (2026-11-23),
#149, #150 and #151 (2026-11-25), #152 (the matched run's registration and frozen
analysis) and #153 (the repository clean-up) on 2026-11-26. On 2026-11-29: #154 (the
RQ1 solve and simulate tables and figures rebuilt on the matched run), #156 (the Claude
table in a subsection of its own and the earlier Claude rows out of the body; it held
#155, the Claude run, which came in with it), and #158 (the token-consumption analysis,
kept as an analysis and out of the paper; it held #157, which came in with it).
On 2026-12-02 and 2026-12-03: #160 to #162 (the frontier table and the output-cap note). On
2026-12-05: #164 (the hosted open models, PlanBench with the frontier models, the
bullets revised to the agreed narrative).
Closed: #132, #137 (branches kept).

Closed without merging (state checked 2026-11-26):

- **#144** "Future Work adds the restating question". Its one idea is kept as a
  future-work item in `paper_outline.md`.
- **#134** release files (licences, `CITATION.cff`), set aside while a submission is
  under anonymous review. Release terms are decided: code MIT, data CC BY 4.0, BGN
  Technologies as owner (confirm its exact legal name), Omer as author, lab SPL-BGU.

Open: none (2026-11-29).

## Hygiene (Omer's to run)

Agent worktrees and merged branches; `.DS_Store` files; `checkpoints/rq-sweep5v2/`; the
old Overleaf zip; `results/derived/meeting_2026-11-01/`; two old stashes. Figure files
deleted from `paper/figures/` stay on Overleaf until removed there by hand.
