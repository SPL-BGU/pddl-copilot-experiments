# Handoff: turning the paper's outline bullets into paragraphs

**Written 2026-12-12 for a fresh session.** Paper deadline: 2026-12-14 (ICAPS 2027).
Read this file, then open the working doc, then ask Omer which paragraph he is on.

## Update, later on 2026-12-12 (read this first)

- **The Introduction is done.** It is in `main.tex` as six paragraphs (pull request 178)
  and on Overleaf. Its findings are one paragraph: Omer found the seven detailed
  paragraphs (6.1 to 6.7) to be "the analysis itself rather then introduction". The
  state table below is the state before this.
- **The doc was rebuilt.** Tabs now: Overview (with a progress bar, widget
  `5ae58fdc-5e5c`, redrawn when a section changes state); Paper so far (tab
  `db369da3-2896`, body `0be41406-6b67`; finished sections as clean text, no bullets);
  2 Background and Related Work (tab `a24aab43-45d0`, body `54653e5e-3654`; first drafts
  of five paragraphs, the sixth bullet waits for a decision of Omer and Yarin); Results:
  drafts from the Introduction (the old tab `078f8228-a379`; 6.1 to 6.7 kept as first
  drafts for RQ1, RQ2, RQ3 and Token Consumption); Figures.
- **When a section is finished:** its paragraphs go into `main.tex` and into Paper so
  far, its tab is removed, and the progress bar and the Sections table are updated.
- **The cluster runs are out of the paper (Omer, 2026-12-12).** The subsection Local
  Models, its six tables and three figures, and every local-model bullet are removed
  from `main.tex`. No paragraph mentions the three local models. The section order
  further down still lists "Local Models"; skip it.
- **Background and Related Work is done** (five paragraphs; the earlier study is not
  mentioned), with the schematic `fig:schematic` and Table `tab:prompts` (prompt
  examples; generator `tools/reanalysis/prompt_examples_tex.py`).
- **Missing from `refs.bib`:** the IPC 2026 numeric track only.
- **System messages (2026-12-12):** the tool arm of the main benchmark tells the model to
  use the tool; on IPC 2026 that message is the steered arm and the plain arm sends the
  role sentence alone. Never write that the main benchmark's tool arm is "plain" in the
  IPC sense. Details: notes log, 2026-12-12.
- **Review by the gateway model:** `.local/reviews/review_20261212-125017_*.md`. Its
  points on the Introduction are proposed to Omer as suggestions in the doc.

## The job

`paper/main.tex` is an outline: bullets in every section. Each section is turned into
paragraphs, one section at a time.

- **Who writes (Omer, 2026-12-11: "you write a bullet or sequence of bullets into a
  paragraph and i revise").** The session writes a first paragraph from each bullet or
  run of bullets. Omer revises. He owns the final wording.
- **Where.** In a shared Claude Doc, not in the tex and not on Overleaf. Omer does not
  want an Overleaf sync per edit.
- **When the tex changes.** A section goes into `main.tex` when Omer says it is done.
  Then the next section gets a tab.

## The working doc

- Title: "Paper: bullets to paragraphs".
- Link: https://claude.ai/artifact/6htmTc9qNkMQhXL71ebHoS
- Read and edit it with the Claude Docs connector only (load the `docs` skill first).
  Doc id for tool calls: `2e3358aa-e0fd-4ea5-89b2-438eddf64065`.
- Tabs:
  - **Overview**: the working rules and a table of sections with their state.
  - **1 Introduction** (tab `078f8228-a379`, body `8346856e-d547`): each bullet in a quote
    box, the paragraph under it.
  - **Figures** (tab `64a70872-acc8`, body `cb5659e9-b001`): the paper's four figures by
    label, the figure drafts, and a list of tables by label.
- Omer edits the doc between turns. Start every turn with a read of what changed
  (`{"kind":"view","sinceRev":<last rev>}`), and quote his words as they stand.
- A comment of his is attached to the word "GPT" in paragraph 6.2 ("which gpt?"). The doc
  refuses an edit that removes commented words; edit around them.

## Conventions in the doc

- Plain text. Numbers as read (94.8–100.0%).
- A citation is its key in square brackets: `[valmeekam2023planbench]`.
- A figure or table pointer is its label in square brackets: `Figure [fig:hosted-by-task]`.
- The conversion to LaTeX happens at the sync.
- One placeholder is open: `[CITE: IPC 2026 numeric track, to add to refs.bib]` in
  paragraph 5.

## State of the Introduction (2026-12-12)

| Item | Topic | State |
|---|---|---|
| 1 | The setting | Approved. His suggestion that defines "planning PDDL tools" is still pending in the doc. |
| 2 | The gap | Approved. |
| 3 | The reference point | Edited by him. An IPC 2026 sentence was added on 2026-12-12; not yet read by him. |
| 4 | The three questions | Edited by him. |
| 5 | What is measured | Revised together. Sentences on PlanBench and IPC 2026 added on 2026-12-12; not yet read by him. |
| 6.1 | RQ1, the claim | Edited by him. |
| 6.2 | Checking | Settled after a critical read. One open point: the Qwen sentence gives no no-tools rate. |
| 6.3 | Plan generation | Draft. IPC 2026 sentences added. Not reviewed. |
| 6.4 | Plan simulation and its scope | Draft. Not reviewed. |
| 6.5 | RQ2 | Draft. Not reviewed. |
| 6.6 | RQ3 | Draft. A post hoc IPC 2026 sentence added. Not reviewed. |
| 6.7 | Cost in tokens | Draft. Not reviewed. |
| 7 | Schematic | Empty. Omer has not said whether he wants it. |

Open small decisions (ask, do not decide):

1. "Verdict" in 6.2 and 6.6: Roni found the word unclear in the abstract. Keep, define in
   paragraph 5, or replace with "decision".
2. "The three groups" in 6.4 and 6.6 is not introduced in paragraph 5.
3. 6.2, the Qwen sentence: add "while without tools their rates go as low as 38.1%"?
4. The two notes of Omer in the tex Introduction (the cap evaluation; "Not up to date" on
   the RQ1 bullets) stay until he says they are settled. The RQ1 numbers were checked
   against `NUMBERS.md` on 2026-12-11 and agree.
5. The abstract does not mention IPC 2026. It was submitted on 2026-12-07; adding a
   benchmark may be more than the minor change ICAPS allows. Omer's call.

## What Omer asked for in the wording (from his revisions)

- No brackets (parentheses) inside sentences. Make it a sentence of its own.
- "Without tools", never "alone".
- Where the tools do not help, say so in that sentence; a bare "without tools" hints at a
  gain.
- "Deliver" for RQ3 (the model delivers the tool's result in its final answer).
- Task names as in his abstract: domain checking, problem checking, plan validation, plan
  generation, plan simulation. Domain and problem checking test whether a file is
  well-formed: "it follows the PDDL syntax, has every required part, and uses only names
  that are declared".
- Name a test result exactly: "holds after correction for multiple tests" against "the
  interval excludes zero". GPT on domain checking (76.4% to 99.2%) does not survive the
  correction.
- The style rules of the memory notes hold: no em-dashes, no "X, not Y", few semicolons,
  science before machinery, nothing trimmed for length.
- For a doubtful paragraph he may ask for a second read by a subagent with the skill
  `scientific-critical-thinking` (in `~/.claude/skills/`). Give it the paragraph and the
  data, not your conclusion.

## How to do a section (after the Introduction)

Order in the tex: Background and Related Work; Experimental Setup (The Tools; Tasks and
Test Items; Models; The Three Arms; Grading and Statistics); Results (RQ1; RQ2; RQ3; Token
Consumption; Local Models); External Check on PlanBench; A Second Benchmark: the IPC 2026
Numeric Track; Discussion; Scope of the Claims; Conclusion. Omer picks the next one.

1. Read the section's bullets and notes in `paper/main.tex` on an up-to-date `main`.
   Check Overleaf first: `git -C ../pddl-copilot-paper-overleaf fetch` and compare its
   `main.tex` with the repo's.
2. Add a tab to the doc (see the docs guide, topic `tabs`): each bullet in a quote box
   with its notes word for word, an empty paragraph under it.
3. Check every number against `development/NUMBERS.md` before writing it.
4. Write the paragraphs into the slots. Tell Omer in chat what to look at.
5. Revise with him, paragraph by paragraph.
6. Update the Sections table on the Overview tab.

## How to sync a finished section into the tex

1. Temporary worktree on a short branch off `origin/main`
   (`git worktree add -b paper/<topic> .claude/worktrees/<topic> origin/main`). Other
   sessions use the main checkout.
2. Replace the section's `itemize` with the paragraphs. Convert: `%` to `\%`, ranges to
   `--`, `[key]` to `\citep{key}`, `[fig:x]` to `~\ref{fig:x}`, model names with `~`
   where the tables have it.
3. Keep the `\omer{}`, `\roni{}`, `\yarin{}` notes next to the new text unless Omer said
   a note is settled. Keep the tex comments.
4. Compile: `cd paper && latexmk -pdf -interaction=nonstopmode -outdir=<scratch> main.tex`
   (LaTeX is installed at `/Library/TeX/texbin`). No error, no undefined reference.
5. Commit with the records (notes log entry, STATUS line, a NUMBERS mark if a figure
   enters the tex). No Claude credit line.
6. Push, open the PR, and merge only when Omer says "merge" for that PR.
7. The merge starts the Overleaf sync Action. If it fails with "newest Overleaf commit is
   not a monorepo sync", fetch the bridge clone and compare. If Overleaf's files equal
   the repo's files from before the merge, nothing is unmerged; on Omer's word run
   `FORCE_OVERWRITE=1 development/sync_overleaf.sh push` from an up-to-date main checkout.
   If they differ, run `pull`, reconcile, commit, then push.
8. Remove the worktree and the branch.

## Figures: drafts, nothing in the generator yet

Omer found `fig:hosted-by-task` hard to read. After several drafts he said "use both a
and b for now":

- **Part A**: the share of right answers, an open circle without tools and a filled
  circle with tools, five task panels by ten model rows.
- **Part B**: a grid, ten models by five tasks. Each tile holds the change in percentage
  points and its interval. Colour is the test outcome after correction: blue better with
  tools, orange worse with tools, pale no difference established. (He chose a grid over a
  dot-and-interval panel because that looked too much like part A. Confirm that "b" means
  the grid.)
- A third draft, not decided: bars of what happens to the tool's result (right and in the
  answer; right and the answer wrong; no right result), six hosted open-weight models
  only.

The drafts are in the doc's Figures tab and, with their scripts, in
`results/paper-drafts-20261212/` (local, git-ignored; the scripts read paths of a scratch
folder that no longer exists, so fix the paths before running). They were drawn from the
tables of `NUMBERS.md`, not by `tools/reanalysis/hosted_runs_figure.py`. To make them the
paper's figures: change the generator on a short branch, PR, Omer's go-ahead first. The
pointers in 6.2 and 6.4 then split: "the share of right answers" goes to part A, "no
model does better" to part B.

His rules for figures are in the memory note `feedback_figure_readability.md`: one metric
per group of panels, few visual codes, direction words on the axis, "percentage points"
spelled out, a draft image shown to him before any generator change.

## IPC 2026 numeric track: in the paper since 2026-12-12

- Merged as PR 177 and on Overleaf: section `sec:ipc26` with bullets and Table
  `tab:ipc26`, and pointer bullets in the other sections, each marked
  "(IPC 2026, 2026-12-12)".
- Figures: `development/NUMBERS.md`, block "IPC 2026 numeric track" and its post hoc
  sub-block. State the limits listed there wherever a figure is used (set `2048`, the
  open models added after the frontier result, one trial per instance, post hoc items).
- Left to Omer, as comments in the tex: the section's title and place, a citation, and
  whether the analysis code and rows are published.
- Gemini was not run on this benchmark and is not mentioned.

## Things that are easy to get wrong

- The gateway and its operator are never named in anything pushed or on Overleaf. Say
  "the gateway" or "one API route".
- No two corpora are pooled. The hosted runs, the local runs, PlanBench and IPC 2026 are
  each their own block, and each model is its own corpus.
- Nothing is trimmed for the 8 pages unless Omer asks.
- Check `git status` in the main checkout before any pull: another session may have
  uncommitted records there.
