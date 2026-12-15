# What to run: one new experiment on a rebuilt benchmark

*Written 2026-12-15, after Omer's three points: budget is not a constraint; methodology
and complete answers that we can back come first; a benchmark is important. This is a
proposal. Nothing was run, no model was called and no code was changed. Every count,
cost and duration is an estimate and says how it was reached.*

It replaces the recommendation of `ijcai_approaches_2026-12-15.md` (Approach 2). That
recommendation was shaped by cost and by 11 January. With cost gone and method first,
the right run is close to that document's Approach 4. The building blocks T1 to T5, L1
to L4 and H0 to H7 are the ones of its section 3.

Answer in the `> ANSWER:` lines. The decisions are numbered R1 to R12.

## 0. The answer in short

Run **one experiment, as one corpus, under one registration**:

- on a **rebuilt benchmark** with three levels of difficulty, five tasks, balanced
  validation items, designed plan lengths, and reference answers that two independent
  programs agree on;
- with **three core settings on every task** (without tools, with tools, with tools and
  the request), plus settings that vary **how the input goes into a tool** and **how the
  result comes back**;
- with **every LLM under one configuration rule**, three samples per question, and a
  roster fixed before the first answer.

The stored answers leave the results. They become planning data, material for items and
the source of the registered hypotheses.

**How I read "a benchmark is important":** the experiment must rest on a set of items
that we can release and defend as a benchmark, and the public benchmarks (IPC 2026,
PlanBench) stay as outside anchors. If you meant something else, say so.

> ANSWER (R2: is this reading right?):

**The date.** This design is not ready by 11 January 2027. My estimate is results in
five to eight weeks and a paper two to three weeks after that (section 9). A cut-down version
could meet 11 January, and it would leave out most of the benchmark, which is the part
you just called important. I advise against it.

> ANSWER (R1: the full design on its own schedule, or a cut-down version for 11
> January):

---

## 1. The claims the run has to back

The design follows from six comparisons. Each compares two cells that differ in one
thing, on the same questions.

| # | Claim to test | The two cells | Research question |
|---|---|---|---|
| 1 | Offering the tools changes accuracy. | without tools, with tools | RQ1 |
| 2 | Asking the LLM to use the tools changes how often it calls, and its accuracy. | with tools, with tools and the request | RQ2 |
| 3 | The LLM does not call when no tool gives the answer. | the same two cells, on questions that no tool answers | RQ2 ("when needed?") |
| 4 | Passing the files by path, in place of the text, changes tokens, miscopied inputs and accuracy. | input as text, input by path | RQ3, token cost |
| 5 | The notation of the simulator's result causes loss. | result as it is now, result in the answer form | RQ3 |
| 6 | Rewriting a long result causes loss, and more of it the longer the result. | result in the answer form, result by reference; each by designed length | RQ3 |

Today's paper can state none of the six cleanly. Claims 2 to 6 have no pair of cells in
the stored corpus, except claim 2 on IPC 2026. Claim 1 has its pair, with messages that
differ in more than the tools.

---

## 2. The benchmark

### 2.1 Three levels of difficulty

| Level | Problems | Why | State today |
|---|---|---|---|
| A, small | The present 100 problems, 20 domains. The planner solves each within seconds. | Continuity, and room to gain for the open-weight models. | In `domains/`. |
| B, classical ladder | Fresh problems made by the generators of the IPC 2023 learning track, in three sizes. 150 problems if ten domains are used (15 each). | A controlled rise in size on problems that no LLM has seen. Room to gain for the frontier models on classical problems. | 120 problems in four domains exist with planner results (`NUMBERS.md`, block D5b). Fast Downward's default solves 40, 31 and 15 of 40 per size within 120 s. I believe the source has ten domains; the record holds four. Check before counting on ten. |
| C, numeric competition | The numeric track of IPC 2026: 13 sets of 20, 260 instances. | A public, recent, hard benchmark. | Files, planner run and 1,546 delivered plans are on disk. |

> ANSWER (R3: these three levels? Level B with four domains as built, or extended to
> ten?):

### 2.2 The five tasks at every level, and two additions

Counts are for one setting. They are a proposal, sized by the rule in 2.4.

| Task | Items | Level A | Level B | Level C |
|---|---|---|---|---|
| Plan generation | every problem | 100 | 150 | 260 |
| Plan validation | per problem one valid plan and one invalid plan; the invalid one is one edit of a valid plan that fails in its second half; four kinds of edit | about 200 | about 240 | 130 (5 instances per set) |
| Problem validation | per problem the valid file and one invalid file; six kinds of fault | 200 | 300 | 130 |
| Domain validation | each valid domain once, two invalid files per domain; five kinds of fault | 60 | 30 | 39 |
| Plan simulation, natural length | the reference plan of each level-A problem | 100 | | |
| Plan simulation, designed length | 40 problems with long plans, each asked for the first 5, 10, 20 and 40 actions | | 160, drawn from all levels | |
| Questions that no tool answers | three kinds of question about the given PDDL, 50 problems each | | 150, drawn from level A | |
| Renamed copy | level A with every name replaced | 660 | | |

About 2,250 questions, and 660 more in the renamed copy.

- **The builder for the new validation items exists** on the branch
  `fixtures/d1b-harder-items` (78 valid and 78 invalid plans, 40 and 40 problems, 40
  invalid domains, for two problems per domain). It has to be brought to `main`,
  extended to all problems and to levels B and C, and checked again.
- **Designed length** is what backs claim 6. Today "the longer the result, the more is
  lost" compares three different tasks. A prefix of one plan, at four lengths, on the
  same problem, varies the length and nothing else.
- **Questions that no tool answers** (issue A3). For example: how many objects of a
  given type the problem declares, or which actions have a given predicate in their
  effects. The reference comes from the parser plugin, which is not offered to the LLM.
  What these questions are must be written down before any is built.

> ANSWER (R10: the questions that no tool answers: include them, and are these kinds
> acceptable?):

> ANSWER (R11: the renamed copy: level A only, in the three core settings, as proposed?):

### 2.3 Rules that make the benchmark defensible

| Rule | Issue it closes |
|---|---|
| Every reference answer is confirmed by two independent programs. Validity: our validator and VAL. Plans: both. State sequences: our simulator and a second one (the parser plugin's other backend, or VAL's trace). An item on which they disagree is left out and listed. | E4, B4 |
| A state is defined once, in the benchmark's own document and in the prompt: every true atom, and every numeric fluent with its value, constants included. | B3 |
| Every comment is stripped from every PDDL file. | F2 |
| No request is sent twice in a setting. Each valid plan appears once. | E3 |
| Validation results are reported for valid and for invalid items apart, beside accuracy. Answering "valid" every time then scores 100% and 0%. | E3 (the 83.3% line) |
| The cap on an answer is set per item: at least twice the size of its reference answer. No complete answer is wrong for its length. | B2, D3 |
| The planner's limits are stated ahead: 300 s per call and 8 GB, the competition's short limit. The planner alone is also run at 300 s and at 1,800 s as reference points. Planner calls run one or two at a time, so that load does not decide a result. | F1 |
| One prompt per task is part of the benchmark. Two paraphrases are run as a side check on level A (section 5). | E6 |

---

## 3. The settings

The message has fixed parts and three switches. Two cells of a comparison differ in one
switch only, and a test checks that byte by byte.

- *Base*: the role, the task, the answer format and the PDDL text. The same in every
  cell.
- *Paths*: one sentence that gives the paths of the same files.
- *Request*: one sentence, "Use the provided tools for this task."
- *By reference*: the tools write long results to a file, and one sentence says that
  the answer may name such a file.

| Setting | Tools | Paths | Request | Result comes back | On which tasks |
|---|---|---|---|---|---|
| N | no | yes | no | | all |
| N0 | no | no | no | | all (a control: shows that the paths sentence alone changes nothing) |
| T | yes | yes | no | answer form | all |
| T+R | yes | yes | yes | answer form | all |
| T+R, text | yes | no | yes | answer form | all |
| T+R, by reference | yes | yes | yes | file | plan generation, plan simulation |
| T+R, text, by reference | yes | no | yes | file | plan generation, plan simulation |
| T+R, as now | yes | yes | yes | today's notation | plan simulation |
| T+R, text, as now | yes | no | yes | today's notation | plan simulation |

- **Core** (claims 1 to 3): N, T and T+R. In all three the LLM writes the final answer
  itself, and it is graded by one rule. This keeps the principle of today's paper.
- **Input form** (claim 4): T+R against "T+R, text", on every task.
- **Output form** (claims 5 and 6): the cells of plan simulation and plan generation.
  They all carry the request, so that nearly every trial has a call and the step after
  the call can be observed.
- "T+R, text, as now" is today's setting with tools, run again under the new messages
  and caps. It shows whether the stored findings repeat. It is never set in one table
  with the stored answers.

That is 5 settings for the validation tasks and the no-tool questions, 7 for plan
generation and 9 for plan simulation.

> ANSWER (R4: these settings?):

> ANSWER (R5: by reference changes what a final answer is: the user receives a file
> name. I keep it out of the core for that reason and use it as a test only. Agreed?):

---

## 4. The LLMs

**One configuration rule for all (issues D1, D2, D3):** each LLM runs at its provider's
documented default for thinking and sampling, with the same answer budgets, in the
largest window its host gives. The 16,384-token window was our own setting and goes.
Under one rule the two groups of LLMs may stand side by side, which today's paper has to
refuse.

> ANSWER (R6: this rule? Thinking would then be on for the Qwen models. A side run with
> thinking off, on level A in the core settings, would show what the old setting did):

**Roster, fixed before the first answer (issue F4):**

| LLM | Proposal |
|---|---|
| GPT 6.2 Sol, Claude Sonnet 5.5, Claude Haiku 5.5 | in |
| Gemini 3.1 Pro | in, if the gateway no longer cuts its longest requests. A probe tells. Otherwise out, before any answer. |
| Qwen3.5-397B, Qwen3.5-122B, and one of the three smaller Qwen models | in |
| Nemotron-3-Nano-30B and any second open-weight family | by a stated entry rule, see below |

**An entry rule (a suggestion; the roster is yours).** Before the run, each candidate
answers a fixed set of 50 questions that are not in the benchmark. It enters if it ends
at least a stated percentage of these trials with an answer. The rule answers Roni's
question about Nemotron, and it lets a second open-weight family in on a stated ground.
Earlier candidates did not run to the end; whether to try them again is your decision.

> ANSWER (R7: the roster, and the entry rule):

**Not fixable here (issue D4):** the host does not state the build or the precision of
the weights. The run records every identifier the host returns, and the paper states
the limit. The alternative is to serve one open-weight model ourselves from stated
weights.

---

## 5. Samples, wording and limits

- **Three samples** of every question in every cell, fixed ahead (issue D5).
- **One wording per task** in the main run. As a side check, two paraphrases on level A
  in the three core settings, one sample each (issue E6).
- **Rounds of tool calls:** a limit that the entry rule has shown not to decide results
  (10, or 15), with the trials that reach it reported.
- **PlanBench** as an outside check, in the three core settings, at its own one sample
  per instance. Its task starts from natural language, so the input and output forms do
  not apply.

> ANSWER (R8: three samples and one wording?):

> ANSWER (R9: PlanBench in or out?):

---

## 6. What is recorded and how it is analysed

**Per trial**, as now and more: whether a tool was called, which one, whether its input
equals the item's input (issue C2), whether its result was right, whether the final
answer is right, how the trial ended, and every token count with the cached part
(issue C3).

**Analysis, registered and frozen before any answer is read:**

- The unit is the domain (level A, 20; level B, 4 or 10) or the set (level C, 13), in
  every test (issue F3). Questions are paired across cells.
- For each of the six comparisons: the paired difference with a bootstrap interval over
  whole units and an exact sign-flip test, corrected by Holm's method within an LLM.
  The family of tests is listed in the registration.
- Claim 6 is tested as a trend over the four designed lengths.
- A check for power comes first, from the stored answers: what difference each
  comparison can detect with these units and three samples. If it is too coarse, the
  item counts change before the freeze, not after.
- The `freeze-protocol` gate applies. Anything added later is marked post hoc.

---

## 7. Code changes, by layer

All of section 3 of `ijcai_approaches_2026-12-15.md`, and four more:

| Id | Layer | Change | Size (estimate) |
|---|---|---|---|
| T1 to T3, T5 | tools | answer form, by reference, paths inside one folder, planner limits | 3 to 4 days |
| T6 | tools | the simulator says "every action could be applied" apart from "the goal is reached", so that a plan prefix is not reported as a failure | 0.5 day |
| L1 to L3 | library | the parking cost counter, the atom helper, release 0.1.6 or later | 1 to 2 days |
| H0 to H4, H6 | harness | one runner, the message switches, caps and window, the state definition, grading | 7 to 9 days |
| H5 | harness | the benchmark: the builder brought to `main` and extended, level B extended, the two-program check of every reference | 7 to 9 days |
| H8 | harness | the questions that no tool answers, with their references | 2 to 3 days |
| H9 | harness | the designed-length simulation items | 1 to 2 days |
| H7 | harness | registration, power check, frozen analysis | 6 to 8 days |

To test before the run: every test named in that section; the two-program agreement
on every item; the byte-by-byte check of the messages; and a check run on questions
outside the benchmark that looks only at whether responses are non-empty and the tools
answer.

---

## 8. Size and cost

All estimates. Method: the question counts of section 2, times the settings of section
3, times three samples; costs from the stored per-trial figures of `NUMBERS.md` at list
prices, by task and setting, doubled for validation items of levels B and C, for which
nothing is stored.

| | For one LLM | For seven LLMs |
|---|---|---|
| Question-cells | about 15,000 | |
| Trials (three samples) | about 45,000 | about 315,000 |
| Requests | about 85,000 | about 600,000 |
| Tokens | about 1.2 to 1.6 billion | |

- **Dollars at list prices, frontier LLMs:** Sonnet about 4,000, Gemini about 4,000 if
  it runs everything, GPT about 1,900, Haiku about 250. About 6,000 without Gemini and
  about 10,000 with it. The bill so far was about 54% of list for Claude, 81% for GPT
  and about list for Gemini.
- This is about six to nine times all that was spent so far. You said that budget is not a
  constraint, so I did not shrink the design for it. The account's cap is the number to
  check. The itemised estimate from the runner's cost tool still comes before the run.
- The open-weight models are free and outside the cap. Their limit is the pace of
  requests, which I do not know.
- For scale: the stored corpus has about 12,300 trials for one LLM over the three
  benchmarks.

---

## 9. Order of work and calendar

| Step | What | Model calls | Days (estimate) |
|---|---|---|---|
| 1 | Your answers R1 to R12. | none | |
| 2 | Build the benchmark and check every reference with two programs. Run the planner alone at 300 s and 1,800 s on levels B and C. | none | 7 to 9 |
| 3 | Tools, library and runner, beside step 2. | none | 8 to 10 |
| 4 | A probe of the gateway: windows, thinking, identifiers, pace. The entry rule on the candidates. | a few hundred requests | 1 to 2 |
| 5 | Power check, registration, frozen analysis, the freeze gate, the check run, the itemised cost. Your go-ahead. | a few hundred requests | 4 to 6 |
| 6 | The run. | all | 7 to 14 |
| 7 | The frozen analysis, tables and figures. | none | 5 to 7 |
| 8 | Your writing, from step 2 onward for the parts that need no result. | | |

Steps 2 and 3 run side by side. The steps add up to 25 to 39 working days, so results
come between late January and mid February 2027. A paper two to three weeks later.

**If 11 January is fixed.** What fits is level A with the validation items of the
existing builder, level C for plan generation, and the settings of section 3. Level B,
the questions that no tool answers, the designed lengths, the renamed copy and the
two-program check of every reference would be left out. That is the experiment without
the benchmark.

> ANSWER (R12: may steps 2 and 3 start? They call no model. Step 4 sends requests to the
> gateway and needs your word of its own):

---

## 10. What this run still cannot answer

- One suite of tools, written by us, offered through one loop of our harness.
- PDDL planning tasks only. A claim about tools for LLMs in general stays an
  extrapolation.
- The frontier models are snapshots. A later version is another LLM.
- The host's build of the open-weight models (issue D4).
- Whether an LLM has seen a domain in training is tested for level A only. Level B is
  freshly generated, and level C is recent.
