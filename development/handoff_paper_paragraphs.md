# Handoff: turning the paper's outline bullets into paragraphs

**Rewritten at the end of 2026-12-12 for a fresh session; state updated 2026-12-13.** Paper deadline: 2026-12-14
(ICAPS 2027, UTC-12). Read this file, then `STATUS.md`, then open the working doc.

## Start here (written 2026-12-13 for the next session)

Omer continues in a fresh session with two jobs: **refine the finished sections** and
**write the next ones**. Everything below this block is still valid; this block is the
short version.

**State.** In `paper/main.tex` and on Overleaf, approved: abstract, Introduction, Background,
Experimental Setup, RQ1, RQ2, RQ3 (pull request 190, merged 2026-12-13; Overleaf equals
`main`). Still bullets in `main.tex`: Token Consumption, Discussion, Scope of the Claims,
Conclusion. The PlanBench and IPC 2026 sections are gone from `main.tex`; their bullets are
in `main_with_notes.tex` between NOTES-ONLY markers and feed the four sections left.

**Job 1: the lists in RQ1 to RQ3 (open decision of Omer).** He approved the bulleted layout
on the condition that a reviewer's reading finds it not "too structured", and after seeing
the PDF. A subagent read the PDF as an ICAPS reviewer on 2026-12-13. Verdict: acceptable with
changes; RQ1 fine; RQ2 (about 65% lists, 8 lists) and the middle of RQ3 read like a lab
report; it would mark clarity down, not change its vote. The gateway's reviewer model could
not be asked that day (403 on every request, the model list included); Omer may refresh the
access and ask again (skill `paper-review`, with a `--focus` that says the lists are
finished text). Its recommendation per list, to lay as suggestions in the doc if Omer agrees:

| List (first words) | Recommendation |
|---|---|
| RQ1 "GPT rejects 81 valid domains" | a 4 by 4 table (frontier model by valid/invalid domains and problems), in the supplement if space is short; one sentence with the GPT case stays |
| RQ1 "Qwen3.5-397B and Qwen3.6-27B call the planner" (PlanBench) | two short paragraphs, no nesting; "lower by 4.3 to 7.0 percentage points" and the supplement table for the rest |
| RQ2 "Domain checking, problem checking..." / "Plan generation." | sentences (two items are no list) |
| RQ2 "The numeric planner on a classical domain." / "No planner." | sentences with "first" and "second" |
| RQ2 "GPT, Qwen3.5-122B and Qwen3.6-27B call a tool" and "Gemini, Haiku and Sonnet lose almost nothing" | one table: nine models; plan generation, no call of 300 and valid plans among those; plan-validation counts stay as single-model sentences |
| RQ2 "Haiku adds a call in 186 of 600" | two sentences; the Gemini note belongs in the caption of Table `tab:frontier` |
| RQ2 "The frontier models call the right planner with another tool" | one sentence plus the table |
| RQ2 "Qwen3.6-35B: wrong in 28 of 160" | table (five Qwen models; with another tool and with no other tool, wrong and trials); can be two more columns of the table above |
| RQ2 "PlanBench." / "IPC 2026." | two paragraphs with run-in bold headings |
| RQ3 "Verdicts." / "Plans." / "Sequences of states." | keep as three paragraphs with run-in headings, no bullets |
| RQ3 "GPT, Gemini, Haiku and Sonnet lose 27.1-50.0%" | two or three sentences; it repeats Table `tab:lost-traces` |
| RQ3 "Every state right, and the answer complete" | keep as the one list (kinds of outcome) |
| RQ3 "GPT loses almost none: 0 of 4" (IPC 2026) | sentences plus a supplement table (model by plan-length bin) |

Other points of form from the same reading: no nested lists; one style of bold label; drop
"are as follows" and "the list below gives"; state a denominator once per paragraph; the
text says "plan generation" and "sequence of states" while the tables say `solve`, "trace"
and "oracle"; the Nemotron pointer is repeated in RQ2 and RQ3; the RQ2 opening explains two
table columns that the caption already explains. It estimates that the lists cost three
quarters of a column to one column against prose, and that the finished part with Tables 3
to 6 already fills about nine pages.

**Small gaps found on 2026-12-13, not fixed yet.** (1) The RQ2 list on whether models call
covers eight of nine models: Qwen3.5-397B makes no call in 2 trials, both on plan simulation
(`NUMBERS.md`, "Tool choice and use of the tool's result"). (2) GPT's error counts on problem
checking in RQ1 add to 67 while 88.7% implies 68 wrong answers; check the verdict-errors
table of `NUMBERS.md` for a trial with no verdict before a reviewer asks. (3) Table
`tab:lost-traces` says "over the cap" and "cap or no room"; the RQ3 text now says "complete
and longer than the cap" and "cut off, or no room left". Omer was offered a rename of the
two headers and has not answered. (4) The tab "Paper so far" is behind the tex for RQ1 to
RQ3 (a note at its end says so); refresh it once the lists are settled.

**Job 2: the next sections,** in this order: Token Consumption, Scope of the Claims,
Discussion, Conclusion. For each: read its bullets in `main.tex` and the matching PlanBench
and IPC 2026 bullets in `main_with_notes.tex`; give Omer a paragraph plan or, if he asks, a
draft in a new tab; follow the number rules below and the reviewer's advice on form (lead
sentence, few lists, a table for a grid).

**How Omer works with the doc (confirmed again on 2026-12-13).** Changes to a draft go in as
suggestions (`"suggest":true`), one card per paragraph or list; he accepts on the card. A
comment sent to Claude arrives as its own turn: answer in that thread, one line in chat. He
merges some pull requests himself; otherwise ask "merge?" for each one. After a merge, check
that the Overleaf sync ran and that Overleaf equals `main` for `main.tex`,
`main_with_notes.tex` and `refs.bib`. Look at the rendered PDF page of every section brought
into the tex. A compiled preview can be sent to him with SendUserFile from
`results/paper-preview/`.

## Where things stand

- **Written and approved, in `paper/main.tex` and on Overleaf:** the abstract, the
  Introduction, Background and Related Work, Experimental Setup, **RQ1** (eight paragraphs,
  approved 2026-12-12), **RQ2** and **RQ3** (both approved 2026-12-13; pull requests 186 and 190).
- **Still bullets, 4 sections in `main.tex`:** Token Consumption 14, Discussion 12,
  Scope of the Claims 19, Conclusion 9. The bullets of PlanBench (20) and IPC 2026 (18) are
  in `main_with_notes.tex` only (see "Structure" below).
- **RQ2, how it ended (2026-12-13).** The first draft was revised after a review Omer
  received, laid as suggestions in the tab "Results: RQ2" (tab `0ab7dcd9-f704`, body
  `42030c5c-c78d`), and accepted by him card by card. He asked for the models to be told
  apart by bullets and bold, so the tex has short itemized lists with bold labels. The cost
  of an extra call is its own paragraph and opens with the claim (his comment). Nemotron has
  one pointer sentence. The post hoc counts are in `NUMBERS.md`, block "Hosted runs, RQ2: the
  classes of tool choice, by what was called and by grade" (`tools/reanalysis/hosted_rq2_classes.py`).
  The caption of Table `tab:frontier` has one new clause on solve.
- **How Omer wants changes to an existing draft (2026-12-13):** as suggestions in the doc
  first (`"suggest":true`), not written in. An in-page link works only inside its own tab,
  so each Results tab carries its own copies of the tables it cites.
- **Two files since 2026-12-13 (Omer).** `paper/main.tex` is clean in the finished sections:
  no comments, no TODO marks, no note macros (the title, the abstract, Introduction to RQ2).
  `paper/main_with_notes.tex` is the same paper with all of them kept, and with the earlier
  abstract that carries Roni's notes. When a section is finished, its clean text goes into
  `main.tex` and the same text into `main_with_notes.tex`, where the header comment of the
  section and the old bullets' record stay. `tests/test_paper_copies.py` fails when the two
  drift apart. Both files sync to Overleaf. The planning block before the abstract and the
  sections still in bullets keep their comments in `main.tex` for now.
- **Structure decided by Omer on 2026-12-13: no separate sections for PlanBench and IPC
  2026.** Their content is folded by question: benefit into RQ1, calling into RQ2, plans
  lost after a valid tool result into RQ3, tokens into Token Consumption, design into the
  Setup, caveats into Scope of the Claims, "reading" bullets into the Discussion. Detail
  with no question to sit under (the output-cap recount, the audit of the 78 planner calls)
  goes to the supplement on his word. Five sections are left to write: RQ3, Token
  Consumption, Discussion, Scope of the Claims, Conclusion.
- **The two sections are out of `main.tex` (Omer, 2026-12-13; branch
  `paper/drop-benchmark-sections`).** Their bullets are kept, and still printed, in
  `main_with_notes.tex`, between the comment lines `% BEGIN NOTES-ONLY: <name>` and
  `% END NOTES-ONLY: <name>`. `tests/test_paper_copies.py` drops what lies between such
  markers before it compares the two files. Table `tab:ipc26` stays in both files, at the
  same place, between Token Consumption and the Discussion. **When planning RQ3, Token
  Consumption, Scope of the Claims and the Discussion, read the PlanBench and IPC 2026
  bullets from `main_with_notes.tex`: they are no longer in `main.tex`.** The bullets of
  those sections in `main.tex` still say "the section on IPC 2026" in a few places; that
  wording goes when the sections are written.
- **The suggestions for this change were accepted by Omer on 2026-12-13 and are in both tex
  files** (branch `paper/fold-benchmarks`): the PlanBench paragraph and the sentence on its
  analysis in the Setup, the PlanBench paragraph in RQ1, the two calling figures and the table
  pointers in RQ2. The `\\section` of each benchmark was dropped from `main.tex` later that
  day on his word (the item above); in `main_with_notes.tex` both stay.
- **Layout trap (2026-12-13):** `\\outlineflush` is `\\clearpage` plus a reset of the column
  height. A bare `\\clearpage` before a subsection left the first column of the next page with
  about a third of its height, and the text was printed stretched. Look at the rendered page
  of a section after bringing it into the tex.
- **RQ3 is written and approved (2026-12-13)** and is in both tex files (pull request
  190, merged). Its tab is "Results: RQ3" (tab `6df73b54-8a48`, body
  `78718d85-6595`). Omer asked for the draft directly, with no separate plan step.
- **Rules for laying out numbers, to follow in every section from now on** (Omer's comments
  on RQ2 and RQ3 and an independent reader's sweep, 2026-12-13): a number beside its model's
  name; no "respective order" list longer than two; one range per sentence, with "at least"
  or "at most" when one end carries the point; no with-tools range beside a without-tools
  range; "percentage points" for a difference, never bare "points"; a model is named only
  where it stands out and the table holds the exact counts; no "x ± delta" across models.
  State the base of a share first ("When the tool returns the right verdict, the final answer
  is wrong in ...").
- **Open: are the lists too structured for ICAPS?** Omer approved the lists on the condition
  that a reviewer reads them for this and that he sees the PDF. A subagent reviewer was asked;
  the gateway's reviewer model could not be reached on 2026-12-13 (403 on every request, the
  model list included). If he decides against the lists, fold them back into sentences that
  keep the rules above, or move the per-model counts into small tables.
- **Next: Token Consumption.** Its bullets are in `main.tex`; the PlanBench and IPC 2026
  bullets on tokens are in `main_with_notes.tex` between the NOTES-ONLY markers.

## The RQ2 plan, approved by Omer on 2026-12-12 (about 490 words, five paragraphs)

1. **The question and the two things we measure (about 80 words).** All seven tools are
   offered in every trial and each task has one tool that fits it. Two quantities are kept
   apart: how often a model calls at all, and which tool it calls when it does. Points to
   the columns "called" and "alone" of Tables `tab:frontier` and `tab:hosted-open`.
2. **When a model calls, it calls the right tool (about 110 words).** Among trials with a
   call, the nine models call the task's tool in every trial on four tasks. On plan
   generation, where two planners exist and one fits the domain: GPT 97.7%, Gemini 95.7%,
   Haiku 83.1%, Sonnet 98.3% (293/300, 269/281, 231/278, 286/291), the Qwen models 86.4 to
   94.7% (recompute from counts before writing: called share times 300, over 300 minus the
   trials with no call). Trials that called the other planner: 19, 14, 14 and 4.
3. **What varies is whether it calls (about 120 words).** Stated as a plain fact in one
   clause: the system message tells the model to use the tool. No call on plan validation:
   350 and 363 of 3,000 (Qwen3.6-35B, Qwen3.5-35B), 450 (Gemini). On plan generation: 40
   and 50 of 300 for the two 35B models; 19, 22 and 9 for Gemini, Haiku and Sonnet.
   Without a call the answer is the model's own.
4. **Models call more than they need (about 130 words).** The share that called the right
   tool and no other. Frontier 95.6 to 100% outside plan generation, except Haiku on problem
   checking (69.0%, 186 of 600 add another tool) and Gemini on plan validation (85.0%, its
   trials with no call). Plan generation, Qwen models: right planner called in 72.0 to
   94.7% of trials, alone in 12.0 to 27.0%. Frontier classes on plan generation, of 300:
   right planner alone 267, 258, 214, 250; with another tool 26, 11, 17, 36; only another
   tool 7, 12, 47, 5. An extra call is not an error; it costs tokens (Token Consumption).
5. **The other two benchmarks (about 50 words).** PlanBench Blocksworld: Gemini calls the
   planner in 47.0% of trials and Sonnet in 65.0%, both at 100.0% right. One sentence
   points to the sections on PlanBench and IPC 2026 for calling there.

Body: all five paragraphs. Supplement: the four-class counts per model and task, the
intervals of "alone", the per-model Qwen figures. Open with Omer: (a) Nemotron's three RQ2
bullets get no sentence (table only), under his rule; (b) the right tool called without a
right result (for example Qwen3.6-35B on plan validation, 2,650 calls and 2,610 right
results) was never explained; recommended as "not determined" in the supplement; (c) the
first bullet mixes "exactly the right tool" (frontier) with "called" (Qwen); paragraphs 2
and 4 separate them.

## Decisions of the evening session of 2026-12-12 (Omer)

1. **Established findings are stated plainly.** The Setup says once that a difference
   counts as established only after Holm's correction. In the Results the correction is
   named only where it disagrees with the interval, with "so we do not count them as
   established". Never write "holds after Holm's adjustment" beside a finding.
2. **A method is not named before Grading and Statistics explains it** (the bootstrap
   sentence in Tasks and Test Items now says "computed over the 20 domains").
3. **The sentence "We do not test the two tool arms against each other" is removed** from
   Grading and Statistics. The paragraph says that each tool arm is tested against the arm
   without tools.
4. **Plan generation in RQ1 is two consecutive paragraphs:** the five-task benchmark, then
   IPC 2026 with its counts. The section on IPC 2026 keeps the details.
5. **Nemotron's paragraph is short:** where it gains, where it does not, one sentence on
   why. Its numbers are in the table. "0% success" holds on two tasks only (1 of 300 plans,
   7 of 300 traces without tools); never write it as a general statement.
6. **No figure of the error directions in the body** (figures count toward the 8 pages).
   For the supplement: one panel per checking task, two bars per model (valid called
   invalid, invalid called valid), without and with tools, ten models.
7. **"Corpus"** stays in RQ1 paragraph 1; Omer asked what it means and kept the sentence.
8. **How Omer approves:** a checkmark comment on a paragraph's heading in the working doc.
   A comment that he has not sent to Claude is still his to send; mention it, do not act.

## Post hoc check made on 2026-12-12, NOT in the paper and NOT in NUMBERS.md

IPC 2026, steered against plain, paired by instance, same delivered rule and exact McNemar
as the registered analysis (it reproduces the registered counts first). Script and output:
`results/ipc26-numeric-readout/steered-vs-plain-20261212/` (local, git-ignored).

- Delivered of 260, plain / steered; only steered / only plain; difference [Wald 95%]; p:
  GPT 238 / 242; 9 / 5; +1.5 [-1.3, +4.4]; 0.42. Sonnet 159 / 167; 32 / 24; +3.1 [-2.6,
  +8.7]; 0.35. Haiku 108 / 97; 16 / 27; -4.2 [-9.2, +0.7]; 0.13. Qwen3.5-397B 20 / 25;
  7 / 2; +1.9 [-0.3, +4.2]; 0.18. Qwen3.5-122B 45 / 22; 2 / 25; -8.9 [-12.6, -5.1];
  5.6e-06. Qwen3.5-35B 9 / 11; 9 / 7; +0.8 [-2.2, +3.8]; 0.80. Without set `2048` nothing
  changes in direction or reading.
- Why Qwen3.5-122B is lower when told to use the tool: of the 25 instances only the plain
  arm delivers, the planner returned a valid plan in the steered arm in 20. With the plain
  message the model calls the planner once and writes the plan (two rounds). With the
  steered message it also calls validate_domain, validate_problem and validate_plan; every
  call repeats the PDDL; 16 of the 20 end with no room in the window and 19 hold no plan.
- **Decided by Omer, 2026-12-12: no sentence on Qwen3.5-122B.** The check stays out of the
  paper and out of `NUMBERS.md`. Do not raise it again. The draft that was offered, for the
  record only:
  "Compared after the fact, the two tool arms differ for one model only. Qwen3.5-122B
  delivers 45 plans with the plain message and 22 with the steered one. With the steered
  message it also checks the domain, the problem and the plan, each call repeats the PDDL
  text, and in most of the lost instances the window has no room left for the answer."
  Do not explain it by the model's architecture (not testable from our data).

## Decisions of the late session of 2026-12-12 (Omer)

1. **All ten models stay** in the body's tables and the abstract (a second model checked
   it: only Qwen3.6-35B shows nothing of its own, and dropping it saves 0.1 page). Prose
   states findings on nine models; Nemotron-3-Nano-30B has one passage, the last
   paragraph of RQ1.
2. **"Versions of the prompt"**, never "wordings", in prose and captions.
3. **No dates in the body.** The supplement gives the dates beside the model identifiers.
4. **The host's build and precision** is a limitation: it goes to Scope of the Claims,
   not the Setup. A draft sentence is in a resolved comment thread of the Setup tab.
5. **Statistics in plain words.** Omer does not accept a method named without its
   reason ("95% bootstrap interval", "Holm-adjusted", "Wald", "McNemar"). Say what a
   step is for, then how it is done. Short examples are welcome.
6. **Validator release 0.1.5** is what the runs used (every manifest; tool-suite commit
   `5e4f9c0`). `main` of the tool suite is at 0.1.6, which accepts capitalised names
   that 0.1.5 rejects on two domains. Omer: no recount, it does not change a
   conclusion. One line for the supplement's list of known faults.
7. **Every with-tools trial offers all seven tools**, in every corpus on disk (checked).
8. **Facts confirmed from the manifests:** answer cap 8,192 (plan generation) and 6,144
   (other tasks) for both groups, counted on the visible answer for the frontier models;
   on IPC 2026 the frontier answer cap is 49,152; at most ten rounds of tool calls; an
   open-weight trial also ends with no answer when the window has no room.

## For the supplement, collected while writing the Setup and RQ1

VAL on the domain and problem files (184 of 238); the counts of invalid items by fault;
the 101 different valid plans among 500 files; the right answers per version of the
prompt; the model identifiers, run dates and commits; the names of the tests (Wald
interval, exact McNemar, exact sign-flip) and the number of bootstrap repetitions (not
confirmed for the hosted analysis; a sibling analysis uses 10,000); the three IPC 2026
amendments and the 80 rows graded by the VAL fallback; both grades of the `total-cost`
check with the GPT and Sonnet intervals; the validator's capitalised-name fault; the
error counts by class for the six open-weight models; the audit of Nemotron's 88
answers; the frontier answers over the cap on plan simulation (or RQ3).

## The job

Each section's bullets are turned into paragraphs, one section at a time.

- **Who writes (Omer, 2026-12-11):** the session writes a first paragraph from each
  bullet or run of bullets, Omer revises, and he owns the wording.
- **Where:** in the shared Claude Doc, in a tab of its own per section. Not in the tex and
  not on Overleaf while a section is being worked on.
- **When the tex changes:** when Omer says a section is done. Short branch off
  `origin/main` in a temporary worktree, PR, and merge only on his word for that PR.

## The working doc

- Title "Paper: bullets to paragraphs", https://claude.ai/artifact/6htmTc9qNkMQhXL71ebHoS,
  doc id `2e3358aa-e0fd-4ea5-89b2-438eddf64065`. Use the Claude Docs connector only (load
  the `docs` skill first).
- Tabs:
  - **Overview** (tab `bab7d6f0-a23e`, body `d54d557a-9496`): the rules, the Sections
    table (`m7m7qc2mfm8.1417`) and the progress bar (widget `5ae58fdc-5e5c`).
  - **Paper so far** (tab `db369da3-2896`, body `0be41406-6b67`): the finished sections
    as clean text with no bullets. Citations as `[key]`, pointers as `[fig:x]`.
  - **Results: drafts from the Introduction** (tab `078f8228-a379`, body
    `8346856e-d547`): the detailed paragraphs 6.1 to 6.7 that were cut from the
    Introduction, kept as first drafts for RQ1, RQ2, RQ3 and Token Consumption.
  - **Figures** (tab `64a70872-acc8`, body `cb5659e9-b001`): `fig:hosted-by-task` and its
    drafts, and a list of tables.
  - **Experimental Setup** (tab `a57323ae-94f3`, body `0950de9b-cbc6`): the ten
    paragraphs under their bullets, with Omer's comment threads. In the tex since
    2026-12-12; the tab is kept until Omer says to delete it.
  - **Results: RQ2** (tab `0ab7dcd9-f704`, body `42030c5c-c78d`): the five first-draft
    paragraphs under their bullets.
  - **Results: RQ1** (tab `bba4bd32-ce92`, body `9a89917f-6940`): the eight approved
    paragraphs under their bullets, with copies of the three tables. In the tex since
    2026-12-12; the tab is kept until Omer says to delete it.
- The doc cannot be shown in a session's side pane unless that session made it; give
  Omer the link.
- Omer comments in the doc. Read the threads with the comments query on the tab's body,
  change the text, and reply in each thread. Another session may answer `@Claude`
  comments in the same threads; read a thread to its end before acting.
- Omer edits the doc between turns. Start every turn that touches a tab with
  `{"kind":"view","sinceRev":<last rev>}`.

### How to do a section

1. Read its bullets in `paper/main.tex` on an up-to-date `main`.
2. Add a tab for it (docs guide, topic `tabs`): each bullet in a quote box, word for
   word, and a paragraph under it.
3. Check every number against `development/NUMBERS.md` before writing it.
4. Tell Omer in chat what to look at, and revise with him.
5. When he says it is done: put the paragraphs into `main.tex` (see the sync steps),
   append them to "Paper so far", delete the section's tab, and update the Sections table
   and the progress bar.

### How to update the progress bar

`update` on the widget with `engine: "widget"` and
`{"kind":"draft-edit","edits":[{"quote":{"exact":"…"},"replacement":"…"}]}`, and then
`{"kind":"publish"}`. The states are one array, `const st = ['d','d','d','b',…]` (`d`
done, `w` being written, `b` bullets), one entry per section in the order of the paper.
Change the entry, the title (twice: `aria-label` and the first `<text>`), the section's
count label and the note's total. Each quote must match exactly once.

## Decisions of 2026-12-12 that bind the writing

1. **Framing sections are brief.** Introduction, Discussion and Conclusion state each
   finding in a sentence or two. Per-model and per-task numbers belong in the Results.
2. **The cluster runs are out of the paper.** No sentence, table or figure of the three
   local models. Skip any bullet that needs them and tell Omer.
3. **The roster is narrowed in the prose.** State each finding on the nine models that
   behave alike (four frontier, five Qwen). Nemotron-3-Nano-30B is reported once, in one
   short passage. Tables and the abstract keep all ten.
4. **Names.** "PDDL planning tools". The benchmarks are "the five-task benchmark",
   PlanBench and IPC 2026. Task names in prose: domain checking, problem checking, plan
   validation, plan generation, plan simulation.
5. **System messages.** On the five-task benchmark and on PlanBench the tool arm's system
   message tells the model to use the tools (the "steered" message). A plain arm, with the
   role sentence alone, exists on IPC 2026 only. Omer: the model may still ignore the
   instruction, so RQ2 stands as written; do not re-raise it. State each arm's message
   once in the Setup. Never call the five-task benchmark's tool arm "plain".
6. **Floats.** The body keeps `fig:schematic`, `tab:tasks`, `tab:prompts` (three rows,
   plan generation), `tab:frontier`, `tab:hosted-open`, `tab:lost-traces`, `tab:ipc26`.
   The full prompt table, `fig:hosted-by-task`, the token table and the PlanBench table
   are in `paper/supplement_source.tex` (not compiled, not synced). Bullets that used to
   point to them now say "the supplement". About four pages are left for the text of the
   14 sections; nothing is trimmed without Omer's word.
7. **The group's earlier study is not mentioned or cited.** Its arXiv identifier inside
   the plan-generation prompt prints as "[citation]".
8. **Style.** No em-dashes, no "X, not Y", no lists of three, no parentheses inside a
   sentence, "without tools" and never "alone", and Omer is wary of "although". Several
   outline bullets hold "X, not Y" phrases; do not carry them into prose.
9. **Dropped:** the sequence-of-tasks idea. **Not decided:** the experiment in which the
   simulator's output arrives in the notation of the answer (Omer asked its cost; see the
   notes log).

## To build in when the later sections are written

From the review by the gateway model and the advisor's check (notes log, 2026-12-12):

- **The Tools:** the tools accept the PDDL as text or as a file path; in these runs the
  model has it only as text, so its call carries the text.
- **RQ2:** keep apart how often a model calls and which tool it picks when it calls.
  Among trials with a call, the right tool is called in 100% of trials on four tasks for
  nine models; on plan generation GPT 97.7, Gemini 95.7, Haiku 83.1, Sonnet 98.3, the Qwen
  models 86.4 to 94.7 (the open-weight shares are from rounded percentages; recompute
  before quoting). A third quantity is not yet explained: the right tool was called and
  did not return the right result.
- **RQ3:** two bases must stay apart (trials with a right tool result against all 300
  answers). Answers over the visible cap are the largest class of lost frontier traces.
- **Discussion and Conclusion:** write them with IPC 2026 in from the first sentence.
  The older bullets say the planner solves every problem and list as future work what
  IPC 2026 now reports. Say "Sonnet and Haiku", not "the frontier models", for the claim
  that the missing gain is not only a ceiling effect. State Haiku's drop with its caveat
  (without set `2048` the Holm p is 0.053).
- **Section references print nothing** because the sections are unnumbered. Name the
  section in words.
- **A drafting subagent works well for a first draft** (RQ1 was written that way): give
  it the approved plan, the style rules of this file and `NUMBERS.md` as the only source
  of numbers, have it write to a scratch file with a list of checks, then read the draft
  and put it in a new tab. Three RQ1 bullets disagreed with `NUMBERS.md`; expect the
  same in the later sections.
- **The drafts tab:** its IPC 2026 sentence quotes 45 for Qwen3.5-122B. That is the plain
  arm; the steered arm gives 22, and both gains hold.

## How to sync a finished section into the tex

1. `git status` in the main checkout first: another session may hold uncommitted records.
2. Temporary worktree on a short branch off `origin/main`
   (`git worktree add -b paper/<topic> .claude/worktrees/<topic> origin/main`).
3. Check Overleaf: `git -C ../pddl-copilot-paper-overleaf fetch` and confirm that the
   newest commit is "Update paper from monorepo" and that its `main.tex` equals `main`'s.
4. Replace the section's `itemize` with the paragraphs. Convert `%` to `\%`, ranges to
   `--`, `[key]` to `\citep{key}`, `[fig:x]` to `~\ref{fig:x}`.
5. Notes: Omer had his notes removed from the Introduction and the Background when those
   were done. Ask him for each later section; do not assume.
6. Compile: `cd paper && latexmk -pdf -interaction=nonstopmode -outdir=<scratch> main.tex`
   with `/Library/TeX/texbin` on the PATH. No error, no undefined reference. Look at any
   new float in the PDF.
7. Commit with the records (notes log entry, STATUS). No Claude credit line.
8. Push, open the PR, merge only on Omer's word. The merge starts the Overleaf sync
   Action; check that it ends green and that Overleaf equals `main`.
9. Remove the worktree and the branch, and pull the main checkout.

## Tools made on 2026-12-12

- **Prompt tables:** `tools/reanalysis/prompt_examples_tex.py` (`--excerpt` for the body's
  three rows). It reads each message from the code and halts unless its hash equals the
  one in the runs' manifests.
- **Schematic:** `paper/figures/intro_schematic_src.tex` builds
  `paper/figures/intro_schematic.pdf` (no `standalone` or `preview` class is installed;
  the source cuts the page to the drawing by hand).
- **Review by the gateway model (private skill `paper-review`):** run it with
  `--stream --reasoning-effort high --max-tokens 64000`; without `--stream` the gateway
  ends a long request with HTTP 504. The last review is in `.local/reviews/`.

## Still open with Omer

- His note on the cap analysis above the abstract stays until that analysis is read.
- The list "BEFORE SUBMISSION" in the comments of `main.tex`: the second abstract,
  `\addcommentstrue`, `\outlineflush`, the frontier cap value, the model identifiers, the
  anonymous archive (mask the arXiv identifier in the prompts).
- The abstract field of the submission system: Omer edits it once, before the
  submission. Each edit there alerts the reviewers, so do not suggest repeated edits.
- The abstract says "deterministic tools"; the body says "PDDL planning tools". His wording.

## Things that are easy to get wrong

- The gateway and its operator are never named in anything pushed or on Overleaf.
- No two corpora are pooled. Each model is its own corpus.
- Never propose a new run. New runs happen on Omer's decision only.
- A number goes into the text only after it is checked in `NUMBERS.md`.
