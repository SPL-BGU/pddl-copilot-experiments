# Paper outline, ICAPS 2027 version

**Written 2026-11-25 for Omer. Outline only: no prose is drafted here and nothing is
fitted to a page count.** For each section: what it has to establish, which numbers
carry it, and which figures and tables sit there. Numbers are the ones in the merged
draft and `NUMBERS.md`. Those marked **(matched run)** are from the matched run of
2026-11-26 (`reference/matched_run_readout.md`; `NUMBERS.md`, "Matched run"), filled in
on 2026-11-26. Open choices are collected in
section 12 with `> ANSWER:` lines.

How to read this file: where a section below differs from the narrative here or from `paper/main.tex`, the narrative and `main.tex` hold. The Results lead with the gateway runs (Omer, 2026-12-05). Sections 4 to 6 describe the cluster analyses as they stood when they led; they are now the supporting block.

The line the paper follows: clean results first; the earlier runs, the prompt fault and
the registered deviations in the supplement in full, with one sentence in the body that
points there.

**Narrative agreed with Omer on 2026-12-05** (after the hosted open models and the
frontier PlanBench were read; the bullets of `paper/main.tex` are revised to it):

1. The tools make checking reliable (the three validation tasks), when the model calls
   them.
2. They add to planning where the model is weak alone, and add nothing at the frontier
   on problems this small.
3. They do not help on traces: a correct tool result still has to reach the answer, and
   long results mostly do not.

**Reworded the same evening (Omer: "Reword"), after Nemotron-3-Nano-30B and the open
models' PlanBench were read.** The claim in one line: a correct tool helps only as far as
the model calls it and carries its result into the answer.

1. Checking: when a model calls the validator and then answers, its verdict is right
   (nine of the ten API models; Nemotron-3-Nano-30B calls and does not stop).
2. Planning: the tools add where the model is weak alone and calls the planner. They add
   nothing at the frontier on problems this small, and nothing where the model does not
   call (the open models on PlanBench).
3. Tracing: the tools do not help. A correct tool result still has to reach the answer,
   and long results mostly do not.

The reworded sentences are the ones the paper follows; the three above them are the
first wording.

**Lead data changed on 2026-12-05 (Omer):** the Results lead with the runs made through
the API (four frontier models, the hosted open-weight models); the three cluster models
follow as a supporting block (the smaller models, the steered prompt, problem size).
Sections 4 to 6 below describe the cluster analyses as they stood when they led.

RQ1 is answered in these three parts (checking, planning, tracing); RQ2 and RQ3 keep
their answers and hold in the hosted open and frontier blocks too. PlanBench no longer
carries "the direction of RQ1 holds on a public benchmark" for the current frontier
models, which are right on 96.0 to 100.0% alone. The output-cap recount is a statement
about effort ("the frontier models reach their unaided score by thinking a lot, and
with tools they reach the same score with little thinking"), post hoc, a count over
stored answers. It is not an RQ1 claim: no model was run under a smaller cap. The
sections below keep their numbers of 2026-11-26 and 2026-12-02; where they differ from
this narrative, the narrative and `main.tex` hold.

---

## 1. Introduction

**Has to establish**
- The setting: a language model is given PDDL tools (planners, validators, a state
  simulator) and asked to do planning-related tasks. Having a correct tool does not
  settle whether the answer the user receives is correct.
- The three questions: do the tools help (RQ1), does the model pick the right tool
  (RQ2), does it use what the tool returns (RQ3).
- What is measured: the final answer the model delivers, on five tasks, with and without
  tools, for three open-weight models, with frontier models beside them.
- One finding per question, as the contribution list.

**Numbers that carry it** (one per question)
- RQ1: with tools the models deliver a valid plan in 79 to 95% of trials, against 41 to
  68% unaided **(matched run)**; on plan verdicts both error rates fall for the two Qwen
  models (for Qwen3.5-9B, wrongly rejected valid plans −20.1 points, wrongly accepted
  broken plans −9.3).
- RQ2: when a model calls, it calls the right tool; whether it calls is the variable.
  Gemma-26B calls the plan validator in 20.0% of trials under the plain wording and
  93.1% with one added sentence.
- RQ3: verdicts reach the answer (at most 1.7% lost), plans mostly do (4.7 to 13.4%
  lost), state traces mostly do not (66 to 91% lost, depending on the reading; see
  12.3).

**Figures and tables:** none. (Optional: one small schematic of the three questions
along the path question → tool call → tool result → final answer. It would also serve
as the map of the Results.)

---

## 2. Background and related work

**Has to establish**
- Language models as planners and plan checkers: unaided plan generation is unreliable
  (Valmeekam et al.; PlanBench).
- Language models as formalizers that hand the problem to a planner (Huang and Zhang,
  ACL 2025; LLMFP; Corrêa et al.).
- Tool use and the decision to call: prior work mostly assumes the call happens.
- Positioning: this paper measures the three steps separately, on the delivered answer.
- Relation to the group's earlier study, in the third person (anonymity).

**Numbers:** none of ours.

**Figures and tables:** none.

---

## 3. Experimental setup

One section, five short parts. The four constraints you want in the body are stated
here, as facts about the setup, each once.

### 3.1 The tools
- Seven tools offered together in every with-tools trial: two planners (classical,
  numeric), three validators (domain, problem, plan), the state-transition tool, and
  plan saving.
- **Constraint (simulate tool):** the state-transition tool returns every predicate with
  a true or false value in its own notation, while the answer must list the true
  predicates. Delivering a trace is a conversion, not a copy. Stated here, used in RQ3.

### 3.2 Tasks and test items
- Five tasks: solve, validate_domain, validate_problem, validate_plan, simulate.
- 20 domains, 5 problems each; valid and broken plans per problem for validate_plan.
- **Constraint (small problems):** the planner solves every problem when called (run
  time 0.15 s to 22.3 s, two thirds under 0.32 s). So the paper says nothing about
  problems a planner cannot solve; what it measures on solve is everything around the
  planner.
- **Table (tasks):** the current Table `tab:tasks`. **Table (one example per task):**
  `tab:task-examples`, here if room in your long draft, otherwise supplement.

### 3.3 Models
- Qwen3.5-9B, Gemma-26B, Qwen3.6-35B, served locally, thinking off, 16,384-token
  window. **Constraint (quantization):** Gemma-26B and Qwen3.6-35B are 4-bit quantized.
- Frontier models: GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5 and Claude Sonnet
  5.5, reached through one inference gateway (Omer, 2026-12-01). **Constraint
  (different conditions):** one sentence listing what differs (provider-default
  temperature and thinking, hosted weights, the output cap on the visible answer), and
  that their rows are never pooled with or ranked against the open models.
- **Asked for by the call** (ICAPS 2027, Reproducibility section, read 2026-11-26):
  hardware, benchmarks and software versions stated in the main paper. One or two
  sentences here: the GPU class, the serving software and its version, the tool suite's
  commit and the validator release, the model identifiers. The AAAI Reproducibility
  Checklist is not required and leaves `main.tex`.

### 3.4 The three arms
- No tools; tools offered with the plain wordings; tools offered with one added sentence
  that names the tool (steered). Three paraphrased wordings per arm.
- The no-tools system message states the answer format in plain words.

### 3.5 Grading and statistics
- What counts: the final answer as delivered, graded the same way in every arm. On solve
  the plan must pass the validator; on simulate the trace must equal the reference;
  on the validation tasks the verdict must be right.
- Paired differences on the same trial; 95% intervals from a bootstrap over the 20
  domains; no pooling across models.
- **One known gap in the simulate reference (added 2026-12-07, Omer: "add it").** The
  five parking problems define `total-cost` (value 0, never changed) and the reference
  trace, which is the simulator's output, does not list it, so an answer that lists it is
  graded wrong (15 of 300 trials per arm). Graded with it ignored, every
  tools-minus-no-tools difference on simulate moves toward the no-tools arm or stays (0.0
  to -4.3 points, post hoc; `NUMBERS.md`, "Hosted simulate with `total-cost` ignored").
  The reported figures use the registered grade. Keep it to this one sentence.
- **Table (data):** a small table that says where each result comes from: the matched
  run (RQ1 on solve and simulate), the October run (RQ1 on the validation tasks, RQ2,
  RQ3), the frontier run. With trial counts and dates.
- **The one pointer sentence:** earlier runs, a fault in an earlier no-tools prompt and
  all registered deviations are reported in the supplement.

---

## 4. RQ1: do the tools help?

### 4.1 Plan verdicts (validate_plan)
**Has to establish:** with the tool, both kinds of verdict error fall, when the model
calls it.
**Numbers:** unaided, the open models reject 8.5 to 25.7% of valid plans and accept 7.8
to 11.1% of broken ones. With tools (plain): Qwen3.5-9B −20.1 [−31.6, −9.3] and −9.3
[−14.6, −3.5]; Qwen3.6-35B −7.5 [−12.4, −3.3] and −5.6 [−8.2, −3.1]; Gemma-26B no change
(−3.3 [−7.2, 0.3], +0.8 [−1.6, 3.3]) because it rarely calls (forward pointer to RQ2);
with the steering sentence Gemma's rates are 2.8% and 2.9%.
**Table:** `tab:rq1-verdicts`. **Figure:** `fig:rq1-verdicts`.
Source: October run, both arms in one run.

### 4.2 Domain and problem validation
**Has to establish:** the same question on the other two validation tasks.
**Numbers:** not yet computed as delivered rates (analysis to do, section 13). The
data are clean (October run, both arms).
**Table:** one row block added to the verdict table, or one small table.

### 4.3 Solve
**Has to establish:** how much the tools add to the share of problems solved, per model,
and how that depends on problem size.
**Numbers (matched run):** unaided 41.3 / 58.0 / 68.3% (Qwen3.5-9B / Gemma-26B /
Qwen3.6-35B); tools with the plain wording 91.7 / 94.0 / 79.3%; with the tool named
90.3 / 94.7 / 90.0%. Tools (plain) minus no tools: +50.3 [+37.3, +63.3], +36.0 [+23.0,
+49.7], +11.0 [+2.3, +19.7]. The last has an interval above zero and does not survive
the Holm adjustment (adjusted p = 0.105); with the tool named it is +21.7 [+11.0,
+33.7] and does. Naming the tool adds +10.7 [+4.0, +17.7] for Qwen3.6-35B (not after
Holm) and nothing for the other two: its plain arm makes no call in 36 of 300 trials
(forward pointer to RQ2). By size: on reference plans over 40 actions, unaided 19.4 /
36.1 / 41.7%, with tools (plain) 44.4 / 61.1 / 38.9%; the two smaller models stay at
93% or more with tools up to 40 actions.
**Table:** solve, three arms by three models, with the paired differences (replaces
`tab:rq1-solve` and `tab:rq1-control`). **Figure:** solved against reference plan
length (`fig:rq1-solve`, redrawn on the matched run).
**Plan length of valid plans** (`tab:rq1-planlen`): one sentence in the body (a plan
delivered with tools is the planner's plan; median ratio 1.00 unaided); table to the
supplement.

### 4.4 Simulate
**Has to establish:** on the task whose tool output is long, the tools do not raise the
share of correct answers, and both arms degrade with trace length.
**Numbers (matched run):** exact traces unaided 12.7 / 31.7 / 35.3%; tools with the
plain wording 19.7 / 17.7 / 30.3%; with the tool named 16.0 / 16.0 / 32.3%. Tools
(plain) minus no tools: +7.0 [-1.3, +15.7], -14.0 [-25.3, -3.7], -5.0 [-13.3, +3.3]. No
model has tools ahead. For Gemma-26B the unaided arm is ahead, with an interval below
zero that does not survive the Holm adjustment (adjusted p = 0.105). Beyond 40 actions
no arm of any model delivers one exact trace. With tools, 142 to 168 of 300 final turns
per cell had no room left in the window (forward pointer to RQ3); unaided, 97 to 145 of
300 answers stop at the output cap.
**Table:** simulate, three arms by three models (`tab:rq1-simulate`): exact trace, answers
with no readable trace, and the correlation of an exact trace with the trace length.
**Figure:** share of exact traces against trace length (`fig:rq1-simulate`, redrawn
2026-12-07).
**The grade is the exact trace (Omer, 2026-12-07).** Every simulate figure in the paper
is the share of exact traces; the per-state scores (share of states right, strict and
lenient) left the table and the figure. They are kept as a separate analysis for a later
discussion of how far into a trace an answer stays right (Omer: the model's "horizon"),
and since the lead data are the hosted runs that analysis was run on them
(`NUMBERS.md`, block "Hosted simulate, the answers that are not an exact trace"; post
hoc, in no tex). What it shows, for when it is discussed: a frontier answer that starts
right rarely goes wrong later (1 to 10 of 300 per cell); its misses are answers over the
visible cap with every state right (29 to 63) and answers whose initial state already
differs, mostly in the numeric values (12 to 74). The hosted Qwen models without tools
end early with every state right in 55 to 86 answers (about 8 actions covered) and go
wrong at a later state in 4 to 59 (first wrong state after 2 to 3.5 actions). No model
has tools ahead under any of the three scores.
**Open (Omer): `total-cost` on parking.** The parking problems set `(total-cost)` to 0
and the answer key holds no value for it, so an answer that writes it is wrong under the
exact trace (15 trials per arm). Post hoc check on the hosted runs (`NUMBERS.md`, block
"Hosted simulate with `total-cost` ignored"): with the fluent ignored every difference
moves toward the unaided arm or stays (0.0 to -4.3 points), and the interval is below
zero for GPT (-5.7 [-9.7, -2.0]) and Sonnet 5.5 (-11.0 [-15.3, -6.7]). The registered
figures stand. **Decided (Omer, 2026-12-07): "add it".** One bullet in Grading and
Statistics (section 3.5) names the gap and the direction of the change; the figures in
the Results stay the registered ones.

---

## 5. RQ2: does the model choose the right tool?

**Has to establish**
- On four of the five tasks a model that calls, calls the right tool and nothing else.
- What varies is whether it calls, and one sentence in the prompt moves that.
- On solve the models call more than they need.

**Numbers**
- Other tools called in at most 13.0% of trials in any open-model cell.
- Calling under the plain wording: Gemma-26B plan validator 20.0%; Qwen3.6-35B 83.1%;
  Qwen3.5-9B state-transition tool 80.7%. With the steering sentence: 93.1, 100.0,
  100.0%.
- Solve: the fitting planner is called in 82.7 to 100% of trials, but only 22.3 to 39.0%
  call it and nothing else; Gemma mostly adds a plan check (175 of 214), Qwen3.5-9B
  mostly the other planner (138 of 183).

**Table:** `tab:rq2-choice`. **Figure:** none needed; optional bar chart of calling,
plain against steered, per task and model.
Source: October run, tool arms.
To the supplement: thinking on (`tab:rq2-thinking`); the registered system-prompt
sentence result for Gemma (20.0 to 26.9%).

---

## 6. RQ3: does the model use the tool's output?

**Has to establish**
- The loss between a correct tool result and the final answer grows with the size of
  what has to be carried: a verdict, a plan, a state trace.
- For traces, two observed causes: the context window fills, and the answer needs a
  conversion of the tool's notation.

**Numbers**
- Verdicts: 76 of 20,086 correct results lost, at most 1.7% in a cell.
- Plans: 4.7 to 13.4% lost.
- Traces: 69.9 to 91.2% lost (registered); 65.9 to 80.5% when a one-object-per-line
  trace is also read (decision 12.3 on which is quoted).
- Causes, plain wording: 405 of 596 lost traces and 52 of 86 lost plans are final turns
  with no room left in the window. Of the traces with the right number of steps and a
  wrong step, 145 of 219 differ only in the converted predicates.
- Larger window (pilot, 114 to 120 trials per cell): empty answers fall from 42 to 43%
  at 16K to 6 to 11% at 64K, while the loss falls much less (for example 72.9 to 69.0%
  for Qwen3.5-9B).

**Table:** `tab:rq3-lost` (with the cause columns folded in if they fit).
**Figure:** optional, one stacked bar per task: delivered / lost to the window / lost in
conversion / other.
Source: October run, tool arms.
To the supplement: the pilot table (`tab:rq3-pilot`), the second grading
(`tab:rq3-regrade`), the reading by language-model readers.

---

## 7. Frontier models

**Has to establish:** whether the three answers hold for much stronger models, under
conditions that are stated as different.
**Numbers** (the hosted frontier runs through one gateway: GPT 6.2 Sol, Gemini 3.1 Pro,
Claude Haiku 5.5, Claude Sonnet 5.5; frozen values in `NUMBERS.md`, block "Hosted
frontier runs"; these replace the direct-API Claude run, Omer 2026-12-02)
- Size: 4,560 trials per arm and model, three plain wordings, all on 2026-12-02.
- Right without tools, solve: GPT 99.7%, Gemini 99.7%, Haiku 98.0%, Sonnet 99.3%.
  Validate_plan: 98.4%, 99.5%, 97.1%, 99.2%.
- Right without tools, validate_domain: GPT 76.4%, Gemini 92.8%, Haiku 89.4%, Sonnet
  99.7%. Validate_problem: 88.7%, 98.3%, 93.3%, 98.0%.
- Simulate, right per arm (no tools, tools): GPT 70.3%, 66.0%; Gemini 64.7%, 72.0%;
  Haiku 48.0%, 48.0%; Sonnet 56.7%, 49.3%.
- Tools minus no tools, GPT (points, 95% interval): solve -0.3 [-1.7, +0.7];
  validate_domain +22.8 [+7.8, +39.7]; validate_problem +11.2 [+4.2, +19.3];
  validate_plan +0.1 [-0.3, +0.6]; simulate -4.3 [-9.0, +0.7].
- Tools minus no tools, Gemini: solve +0.0 [-1.0, +1.0]; validate_domain +7.2
  [+0.6, +15.3]; validate_problem +1.5 [+0.0, +4.0]; validate_plan -0.1 [-0.5, +0.1];
  simulate +7.3 [-0.3, +18.0].
- Tools minus no tools, Haiku: solve -3.3 [-9.3, +1.0]; validate_domain +10.6
  [+3.1, +20.6]; validate_problem +5.8 [+3.5, +8.5]; validate_plan +0.3 [-0.8, +1.3];
  simulate +0.0 [-7.3, +9.3].
- Tools minus no tools, Sonnet: solve -1.0 [-4.3, +1.3]; validate_domain +0.3
  [+0.0, +0.8]; validate_problem +1.5 [+0.2, +2.8]; validate_plan -0.0 [-1.1, +0.9];
  simulate -7.3 [-15.0, +3.3].
- Registered readings: tools ahead, holding after Holm, on GPT validate_problem and on
  Haiku validate_domain and validate_problem; tools ahead but not after Holm on GPT
  validate_domain, Gemini validate_domain and Sonnet validate_problem; no difference
  shown on the other 14, among them solve and simulate for all four.
- Verdict errors without tools, valid inputs called invalid: GPT 81 of 300 domains and
  64 of 300 problems; Gemini 26 and 7; Haiku 31 and 16; Sonnet 1 and 0. With tools: 0
  for all four.
- Exactly the right tool: 95.6 to 100%, except solve (GPT 89.0%, Gemini 86.0%, Haiku
  71.3%, Sonnet 83.3%), Haiku validate_problem (69.0%) and Gemini validate_plan (85.0%;
  no call in 450 of 3,000 trials).
- Tool right and answer wrong, traces: GPT 33.6% [20.9, 46.1] (100 of 298); Gemini
  27.1% [15.5, 38.6] (79 of 292); Haiku 49.8% [35.1, 64.2] (143 of 287); Sonnet 50.0%
  [36.6, 63.1] (148 of 296).
- Tool right and answer wrong, plans: GPT 2 of 300; Gemini 1 of 281; Haiku 14 of 241;
  Sonnet 5 of 287. Verdicts: GPT 6 of 3,918; Gemini 1 of 3,493; Haiku 20 of 3,894;
  Sonnet 14 of 3,924.
- Simulate answers over the visible cap (wrong by the registered rule), no tools /
  tools, of 300: GPT 66 / 50; Gemini 80 / 62; Haiku 92 / 61; Sonnet 102 / 72.
- The direct-API Claude run (2026-11-26) and the old runs (Haiku 4.5, Sonnet 4.6) are
  earlier records; their figures are not compared with these in the paper.
- **For discussion (Omer, 2026-12-03): the output cap.** The frontier rows allow up to
  16,384 thinking tokens per response; the open rows run with thinking off. Post hoc
  recount of PlanBench under 4,096 output tokens, unaided Mystery, of 600: GPT 600,
  Sonnet 597, Haiku 453, Gemini 300 (as run: 600, 598, 576, 598); with tools 600, 599,
  594, 585. Consider one small table or figure of right answers against the cap. Model
  time per trial is also recorded. `NUMBERS.md`, block "Output cap and response time".
- **The six hosted open-weight models are complete and read (2026-12-05).** Their numbers
  are in Table `tab:hosted-open` and `NUMBERS.md`, block "Hosted open models"; the
  conclusion over all ten API models follows the narrative of 2026-12-05 (top of this file).

**Table:** `tab:frontier` (four models by five tasks: right per arm, the paired
difference, exactly the right tool, tool right and answer wrong).
**Placement (decided, 12.2):** one short section with one table after RQ3. No Claude
row in the RQ1 tables or the by-length figures.

---

## 8. External check on PlanBench

**Changed on 2026-12-05 (Omer).** The section now carries PlanBench with the four
frontier models through the gateway (Table `tab:pb-frontier`; `NUMBERS.md`, "PlanBench
through the gateway"): right on 96.0 to 100.0% of instances without tools, so the
benchmark gives the tools nothing to add for them. The filed study (Haiku 4.5) and the
published GPT-4 row were dropped from the paper; its tables are kept in
`paper/draft_prose_2026-12-01.tex`. The hosted open models' PlanBench runs started the
same day and join the table when read. What follows is the outline as it stood for the
filed study.

**Has to establish:** the direction of RQ1 holds on a public benchmark that was not
built by us, and the gain comes from the tools and not from the added instructions.
**Numbers:** the registered PlanBench study as filed (Haiku 4.5; 600 instances per
domain).
**Table:** one, the with-tools result (`tab:pb-wt`) with the no-tools column beside it.
To the supplement: the instruction ladder (`tab:pb-ladder`), the distortion analysis,
scope and cost.

---

## 9. Discussion

**Has to establish**
- The three answers as one picture: the planner is not the bottleneck on these
  problems; the model's decision to call and its ability to carry the result are.
- Where tools help most (short outputs: verdicts, plans) and where they do not (long
  outputs: traces).
- What a tool designer can take from it: the form and size of a tool's output decide
  whether its correctness reaches the user; a single sentence decides whether it is
  called.

**Numbers:** none new; at most three recalled.

---

## 10. Scope of the claims

Short. The four constraints, each in one sentence with what it limits: small solvable
problems; the simulate tool's notation and the 16K window; two quantized models; the
frontier models' conditions. Then: three open models from two families; thinking off;
one tool suite.

---

## 11. Conclusion, with future work folded in

**Has to establish:** the three answers in three sentences; two directions (larger
problems where the planner can fail; tools whose output is shaped for the model).
A third direction worth a sentence (from the closed PR #144): whether the model should
restate the tool's output at all, or the tool's result should go straight into the
answer while the model only chooses the tool and checks the result.

---

## Supplement (in full, pointed to once from 3.5)

1. The earlier runs: the May sweep (five models, thinking on and off, renamed domains,
   500-character storage), the October run's parity record, the corrected-prompt
   control, the continuity table of the matched run.
2. The prompt fault on solve and simulate: what it was, the control that measured it,
   both gradings.
3. All registrations, deviations and tripwire audits.
4. Every prompt verbatim; one example per task; domain sizes.
5. Thinking on; the two small models; contamination (renamed domains); cost in tokens.
6. The context-window pilot; the JSON constraint pilot; the second gradings.
7. PlanBench in full. The old Claude runs if a new frontier run replaces them.
8. Plan-length table; per-wording and per-domain tables.

---

## 12. Open choices

### 12.1 Which frontier models (section B of `unified_run_design.md`)
Lean: Haiku 5.5 and Sonnet 5, both with thinking off, same tasks and wordings as the
open models, no structured-output parameter, both arms on the same day.
> ANSWER: **Haiku 5.5 and Sonnet 5.5 (Omer, 2026-11-25).** Haiku with thinking off; Sonnet at its lowest setting (no thinking before the answer, short notes between tool calls).

### 12.2 Where the frontier results sit
Lean: their own short section (7) with one table. Inside the RQ tables they invite a
ranking against the open models that the conditions do not support.
> ANSWER: **Own section only (Omer, 2026-11-26).** The Claude rows leave the RQ1 tables
> and the by-length figures and appear only in the table of section 7, built on the
> Haiku 5.5 and Sonnet 5.5 run. Done together with that section's table, once the
> run's readout is in. The old rows (Haiku 4.5, Sonnet 4.6) go to the supplement.

### 12.3 Which trace-loss figure RQ3 quotes
The October run registered one grader (69.9 to 91.2% lost). The matched run registers a
reader that also accepts one object per line; under that reader the October figure is
65.9 to 80.5%, computed after the fact. Lean: quote the registered range in the table
and give the other in one clause, so RQ1 and RQ3 are not read with two rulers without
saying so.
> ANSWER: **ok (Omer, 2026-11-26):** the registered range in the table, the other in one clause.

### 12.4 PlanBench in the body or the supplement
Lean: body, one paragraph and one table. It is the only evidence outside our own test
items.
> ANSWER: **yes, in the body (Omer, 2026-11-26).** Since 2026-12-05 the body's PlanBench
> is the gateway run of the current models; the filed Haiku 4.5 study is dropped (Omer).

---

## 13. Analysis still to do for this outline

1. The matched run: done 2026-11-26 (`reference/matched_run_readout.md`).
2. (Not now: Omer, 2026-11-26.) Delivered rates on validate_domain and validate_problem, tools against no tools,
   from the October run (4.2).
3. The frontier run, once 12.1 is answered.
4. Tables and figures rebuilt on the matched run (solve by plan length, simulate by
   trace length, plan length, and a table of the three arms with their paired
   differences): in work on branch `paper/rq1-matched-run`, 2026-11-26.

---

## 14. Review of 2026-12-10: what was added to the outline

A simulated ICAPS review (`/icaps-reviewer`) and a revision plan
(`/icaps-revision-strategist`) were run on `paper/main.tex` on 2026-12-10. Omer chose the
items to apply: A to H and J to N; item I is his. Every bullet added to `main.tex` is
marked "(review 2026-12-10)". Nothing was removed, nothing was trimmed and no note macro
was touched. Sections 1 to 13 above keep their text; where they differ, `main.tex` and
this section hold. Numbers: `NUMBERS.md`, the blocks named with each item.

| item | what the review said | where it went in `main.tex` | numbers from |
|---|---|---|---|
| A | The tracing result is not separated from the interface (notation, cap, window) | RQ3: how the lost traces ended, per frontier model; the stored answers described (post hoc); the hosted Qwen models' answers with no readable trace (post hoc). One scope bullet each in the Introduction, RQ1, Discussion, Scope. A proposed small table (layout in a comment) | "Hosted runs: RQ3, tool right and final answer wrong"; "Hosted simulate, the answers that are not an exact trace" |
| B | The tool is also the answer key; what "valid" means | Tasks and Test Items: the definition, the VAL cross-check, the invalid items by how they were made. RQ1: which way the frontier models err alone | "VAL cross-check of the answer key"; "Hosted runs: verdict errors on the validation tasks"; "Benchmark fixtures" |
| C | Why a model in the loop | Introduction: three bullets (agents decide; prior work fixes the call; the fixed pipeline as the reference point). Discussion: one bullet | none |
| D | The floats cannot fit in 8 pages | A proposed body and supplement map, as a comment at the top. A proposal; Omer decides | row counts |
| E | Double-blind and the compile state | A checklist before submission, as a comment at the top | reference check of 2026-12-10 |
| F | One request per trial at default temperature | Models: the statement, and right answers per wording (descriptive). Scope: one bullet | "Hosted runs: how the trials ended", column "right by wording" |
| G | Repeated items | Tasks and Test Items: 101 distinct valid-plan files of 500; validate_domain is 300 valid and 60 invalid trials. A TODO for Omer at the caption of Table rq1-verdicts | "Benchmark fixtures" |
| H | The parking `total-cost` gap in the headline grade | Grading and Statistics: why the registered grade stays, and the two intervals that move (post hoc) | "Hosted simulate with `total-cost` ignored" |
| I | RQ2 is measured by two different columns in the two tables | **Omer's, not done:** add the "called" column to Table frontier (the generator's inputs are outside the repository). RQ2 has a to-do bullet and the solve classes of the frontier models | "Hosted runs: RQ2, which tool was called" |
| J | Reproducibility is one placeholder bullet | Models: what is known (dates, settings, caps, the ten-round limit) and a list still to fill | "Hosted frontier runs", "Hosted open models", "PlanBench through the gateway" |
| K | The abstract states things the body did not list | Introduction: a token bullet. Conclusion: the next experiment. A comment under the abstract on the minor-change rule. The abstract was not edited | Table tokens (2.11 to 9.65 for the frontier models) |
| L | Public domains, small problems | Scope: one bullet. Tasks: plan lengths | "Benchmark fixtures" |
| M | Conditions differ between the blocks | Models: one bullet before the tables | none |
| N | Smaller points | Local simulate: 94 of 100 problems and why. Introduction: "79 to 95%" spans both tool wordings. A note at Table pb-frontier on its label and its Wilson intervals | "RQ1 solve and simulate on the matched run" |

**One finding of the review did not hold when checked.** The review read the frontier
models' unaided misses on validate_domain as possibly a lenient reading of the injected
parenthesis faults. The frozen table shows the opposite: they are valid files called
invalid (GPT 81 of 300; invalid files let through, 4 of 60). The bullets say this.

**Left open by this pass**
- For Omer's machine (the stored answers are outside the repository): the "called" column
  in Table frontier (I); the rows of the proposed lost-traces table (A); the verdict split
  for the six hosted open models and a read of what the models object to in valid files (B).
- For Omer: the body and supplement map (D); the checklist before submission (E); the list
  still to fill in Models (J); the three wording points of the abstract (K).
- Not done in the session: a LaTeX compile (none installed) and an Overleaf pull (no token).

**Added 2026-12-10 (evening), on Omer's machine; the rows above are kept as written**
- Item I, done: Table frontier shows "called" beside "alone (exactly)"; the RQ2 to-do
  bullet says so and carries the four solve figures. Numbers: `NUMBERS.md`, "Hosted runs:
  RQ2, the right tool was called, frontier runs".
- Item A, the table, done: Table `tab:lost-traces` after the RQ3 bullets, ten rows by a
  generator. Its last column (turn limit) is zero in every row; keep or drop is Omer's.
- Item B, the split for the six hosted open models, done: one bullet under RQ1, from the
  frozen outputs (registered, not post hoc). Still open: a read of what the models object
  to in the valid files.
- Overleaf pulled (no co-author edit) and the paper compiled (27 pages, no error).
- Chosen by Omer later that evening: "alone" without its interval in Table frontier; no
  turn-limit column in Table `tab:lost-traces` (the caption says it is zero).

