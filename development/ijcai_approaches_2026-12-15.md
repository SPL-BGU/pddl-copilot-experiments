# Four ways to an IJCAI paper, and what each would take

*Written 2026-12-15 on Omer's request. This is a plan and an analysis. Nothing was run,
no model was called, no code was changed, and nothing here is decided. Every cost and
every duration below is an estimate, and each one says how it was reached.*

Answer in the `> ANSWER:` lines. The decisions are numbered Q1 to Q17.

**Update of the same day:** Omer said that cost is not the constraint. Section 12 says
what that changes. Sections 4 to 10 are left as first written.

**Second update of the same day:** Omer put method and a benchmark first and took the
budget out. The recommendation of section 10 is replaced by
`ijcai_run_design_2026-12-15.md`.

## 0. How to read this

**Terms used below.**

- *Corpus*: the answers of one run under one setup. Two corpora are never put in one
  figure or one table.
- *Cell*: one setting of one experiment for one LLM.
- *Request*: a sentence in the system message that tells the LLM to use the tool. Today's
  setting with tools has it on the five-task benchmark and on PlanBench.
- *Answer form*: the notation that the final answer must have.
- *By reference*: the tool writes its result to a file, and the final answer may name
  that file in place of repeating its content.
- *Sample*: one more answer of the same LLM to the same question in the same setting.
- *Layers*: the harness (this repository), the tools (`SPL-BGU/pddl-copilot`) and the
  validation library (`SPL-BGU/pyvalidator`).

**What I read.** The six documents of your list in full, except `NUMBERS.md`, of which I
read the blocks of the hosted runs, the token counts, IPC 2026 and the renamed-domain
run. Code read in full: `validator_server.py`, `solver_server.py`, the library's
`plan_simulator.py`, `numeric_tracker.py`, `models.py` and `syntax_checker.py`, and
`pddl_eval/prompts.py`. Read in part: `pddl_eval/chat.py`, `scoring.py`, `runner.py`,
and the parser plugin's `get_trajectory`. **Not read in full:** the runner of the
gateway runs (`tools/hosted_runs/`, about 5,900 lines of code and 4,700 of tests, on the
local branches). I searched it for the settings, the caps and the window. My sizes for
changes to it are therefore rougher than the others.

**A count.** The issue list has 26 rows by my count (A 3, B 5, C 3, D 5, E 6, F 4). The
notes log says 24. I use the ids as they stand.

---

## 1. Three facts from the IJCAI call that come before any approach

I opened the official pages on 2026-12-15:
`2027.ijcai.org/ijcai-2027-call-for-papers-main-track/`,
`2027.ijcai.org/ijcai-2027-submission-process/`, `2027.ijcai.org/reproducibility/`,
`ijcai.org/generative_ai_policy/` (last updated 2026-12-09) and `ijcai.org/authors_kit`.

**The call in short** (IJCAI 2027, Kyoto, 7 to 13 August 2027):

| Point | What the call says |
|---|---|
| Abstract | 4 January 2027, 23:59 anywhere on Earth. That is 20 days from today. |
| Full paper, with the appendix | 11 January 2027, same hour. 27 days from today. |
| Later dates | Summary rejections 25 February, author response 30 March to 2 April, decision 21 April, final copy 7 May. |
| Length | 7 pages of body with all figures and tables, plus up to 2 pages of references. A longer paper is rejected without review. |
| Format | The IJCAI 2027 kit (`ijcai27.sty`). Not the AAAI kit we use now. |
| Anonymity | Double-blind, the supplement and the code included. |
| Preprints | A non-anonymous preprint (arXiv included) is not a reason for rejection. Reviewers are told not to look for one. |
| Supplement | Up to 50 MB, PDF or ZIP, anonymous. Reviewers are not required to read it, and the paper must be self-contained. |
| Dual submission | No paper that, at the time of the full-paper submission, is under review at a venue with formal proceedings. |
| Limits and duties | At most 8 submissions per author. One author of each paper must serve as a reviewer. A fee of 100 dollars per paper, waived for a "primary" paper (as I read it, one whose authors have no other submission). ORCID is required. One author must attend. |
| Reproducibility | A checklist: code in an appendix, the final parameters, the computing set-up. |
| Review criteria | Novelty, correctness, clarity, significance, impact, presentation. |

Not on the pages I read: whether the abstract may change between 4 and 11 January, and
the text of the "resubmission policy" that the call mentions by name. I did not guess
either.

### Fact 1. The deadline is in 27 days, and the body is 7 pages

Today's paper is 8 pages and about a third of a page in the AAAI format. An IJCAI
version has one page less, in another style. Only the first two approaches below can be
ready by 11 January, and the second one only with little slack.

> ANSWER (Q1: is the target IJCAI 2027, with the paper due 11 January? If a later venue
> is acceptable, say so, because it changes my recommendation):

### Fact 2. IJCAI does not allow a text that an AI drafted

The policy lets authors use an LLM to polish grammar and style of text they wrote. It
does not let an LLM generate the text, "even as a first draft that they then revise".
AI help in the research itself (code, experiments, analyses) is allowed. It must be
marked where it appears and described in a "Use of AI statement", which stays in the
published paper.

What this means here:

- Since 2026-12-11 the session has drafted the paragraphs of the paper and you have
  revised them, and the 50 rewrites of 2026-12-15 went in as a whole. That text cannot
  be the IJCAI text. **You would write the IJCAI paper yourself.** The session can give
  outlines, numbers, tables, figures and checks, and can polish what you wrote.
- The analyses and the code of this project were made with AI help. The statement has
  to say so and say how the results were checked.
- This costs calendar time in every approach: about 7 pages of your own writing inside
  the 27 days.

I am not the judge of what the policy covers. This is my reading of its words, and the
safe one.

> ANSWER (Q2: do you accept this reading, and will you write the IJCAI text yourself?):

### Fact 3. The paper may not be under review elsewhere on 11 January

The record does not tell me whether the paper was uploaded to ICAPS 2027 on 2026-12-14.
If it was, it has to be withdrawn there before 11 January. The call does not say what
holds for a paper that is under review on the abstract date and withdrawn before the
paper date. The call gives an address for such questions (the programme chairs).

> ANSWER (Q3: was the paper submitted to ICAPS? If yes, will you withdraw it?):

---

## 2. What the stored answers can still be used for

The stored answers were produced by the old harness and the old tools. Under the rule
that corpora are never combined, this follows:

- **They stay one valid corpus of their own.** Every recount of them is post hoc and is
  marked so.
- **No stored answer can stand in one table or figure with a new answer.** A new run
  that wants to compare the old interface with a new one must run the old interface
  again, as one of its own cells.
- **They are still useful in four ways that are not results:** as the first study of a
  two-study paper; as planning data (sizes of answers for the caps, token counts for
  the cost estimate, spread for the number of samples); as material for items (the
  1,546 delivered IPC 2026 plans, of which VAL accepts 1,544, can serve as valid plans
  for harder plan-validation and plan-simulation items); and as the source of the
  hypotheses that a new run registers.

What each kind of change makes unusable:

| Change | Layer | Stored answers that can no longer be compared with new ones |
|---|---|---|
| The system messages (the request, the answer format) | harness | All of them, both settings. |
| The cap on the answer, the window of the open-weight models | harness | All plan-simulation answers, and every open-weight answer that was cut. The frontier answers over the cap were stored in full, so they can be recounted. The open-weight ones stopped at the cap and cannot. |
| The simulate prompt (one statement of what a state holds) | harness | All plan-simulation answers, both settings. |
| The simulator's output, the tools' inputs | tools | The answers with tools of the tasks that use the changed tool. |
| The parking cost counter in the reference | library | 15 of 300 plan-simulation trials per setting. Already recounted. |
| Library release 0.1.6 in place of 0.1.5 | library | Nothing is lost. Plan generation can be graded again from the stored answers (at most 6 of 300 trials move for a Qwen model, 18 for Nemotron). |
| New or rebalanced items | harness | The answers to items that leave. The others stay in the old corpus only. |

One more consequence. Several files of the old harness are under frozen hashes. A
redesign should go into new files beside them, and the old analyses are then reproduced
from their tags.

---

## 3. The building blocks, by layer

Each approach below picks from this list. "Days" are working days of development with
tests, as I estimate them from the size of the code I read. They do not include your
review.

### Tools (`pddl-copilot`)

| Id | Change | What I found in the code | Size (estimate) | Test before a run |
|---|---|---|---|---|
| T1 | The simulator returns the sequence in the answer form. | `get_state_transition` returns, for each state, every predicate with true or false, written as `on(a, b)`. The answer must list the true ones as `(on a b)`. The parser plugin's `get_trajectory` is no substitute: it returns each state as one string and was not among the seven tools. | 60 to 100 lines in `validator_server.py`, 60 lines of tests, a version bump. 1 to 1.5 days. | The new output, passed through the harness's grader, equals the reference on all 100 problems. |
| T2 | Results by reference. | The planner returns the plan as a list. `save_plan` exists, but the LLM must send the whole plan to it, which repeats the plan. | 60 lines in each of the two servers, tests. 1 to 1.5 days. | The file holds exactly what the tool computed. A second call does not overwrite it. |
| T3 | Inputs by file path, inside one allowed folder. | The tools already accept a path in place of the text (`_ensure_file`). There is no limit on which path: any file on the machine can be read. The helper is copied in all three plugins, and the plugin rule says to fix it in each. | 30 lines in each plugin, tests. 0.5 to 1 day. | A path outside the folder is refused. A path inside gives the same result as the text. |
| T4 | Shorter tool descriptions (optional). | The seven descriptions are long. The numeric planner's holds a paragraph on finding Java. By my arithmetic from the token table they cost about 2,500 to 3,000 input tokens in every request. This is an estimate. Paths (T3) do not remove this cost. | 0.5 day. It changes the tools as published. | The call percentages of a small check do not collapse. |
| T5 | Planner limits. | The time limit is an environment variable (`PDDL_TIMEOUT`, 120 s by default). | No code. | The limit that the run states is the one in force. |

### Validation library (`pyvalidator`)

| Id | Change | What I found | Size (estimate) | Test |
|---|---|---|---|---|
| L1 | The cost counter on parking (B4). | The simulator lists the fluents of `problem.initial_values`. I did not trace why the counter is missing there. My guess is that Unified Planning's reader turns it into a cost metric. | 0.5 to 1.5 days, uncertain until the cause is found. A release 0.1.7. | The five parking problems show the counter in every state. |
| L2 | A helper that writes a state as PDDL atoms (serves T1). | Not there today. | 30 lines and tests. 0.5 day. | Round trip on the 100 problems. |
| L3 | The capital-letter fault (E5). | Already fixed in 0.1.6 (2026-11-09) and in the validator plugin 3.1.1. The December runs used 0.1.5. | Nothing to write. Pin 0.1.6 or later. | The existing regression test. |
| L4 | What "valid" means for a domain and a problem (E4). | Valid means that Unified Planning's reader parses the file. That is the whole check (`syntax_checker.py`, 83 lines). | A decision, then perhaps a document. | See Q16. |

### Harness (this repository)

| Id | Change | What I found | Size (estimate) | Test |
|---|---|---|---|---|
| H0 | One runner for the gateway on one branch. | The runner is on local branches that have grown apart (five-task, PlanBench and IPC 2026 each have their own). | 0.5 to 1 day. | The old tests pass on the joined branch. |
| H1 | Settings as a list of cells built by one message builder: the same system message everywhere, with the request, the paths and the by-reference sentence as switches. | The base harness already has a plain system text for all five tasks (`--prompt-style neutral`). The gateway runner uses it for plan generation on IPC 2026 only, by replacing one function. The system message without tools still repeats the answer format, and the one with tools does not. | 300 to 500 lines and tests. 3 to 4 days. | For every pair of cells, the messages differ in exactly the switched sentence. A test checks this byte by byte. |
| H2 | Caps and window: a cap that leaves room for the reference answer of every item, and the open-weight window no longer held at 16,384 tokens. | The 16,384 window is emulated by the harness. It is our choice and not the host's limit. The host's real window has to be probed. | 100 lines and one probe. 1 day. | For every item, the reference answer fits under the cap with a stated margin. |
| H3 | One statement of what a state holds, the same in every version of the simulate prompt (B3). | The second version does not name the numeric part, and its example shows an empty map. New versions are appended, because the old ones are kept byte for byte. | 50 lines. 0.5 day. | A test that every version names both parts of a state. |
| H4 | Grading: an answer by reference is read from its file; a complete answer is never wrong for its length; "the input sent equals the item's input" is recorded per call (C2). | The grader compares normalised sequences. It has no notion of a file. | 200 lines and tests. 1.5 to 2 days. | Hand-built cases of each kind. |
| H5 | New items: balanced validation items with several kinds of fault and no repeated request, harder items for all five tasks, plan-simulation items chosen by plan length. | A builder for new validation items exists on the branch `fixtures/d1b-harder-items` (six kinds of fault, distinct valid plans). It was never run in a study. `tools/anon_rename.py`, which renames domains, is on `main`. | 4 to 6 days with the checks. | Every invalid item is rejected by our validator and by VAL. Every valid item is accepted by both. |
| H6 | Several samples per question (D5). | A trial has one answer today. | 50 lines. 0.5 day. | Resume does not ask a finished sample again. |
| H7 | The registration and the frozen analysis. | The `freeze-protocol` gate applies. | 3 to 5 days. | The gate itself. |

---

## 4. Approach 1: the stored answers, reframed, with recounts only

**Claim.** When an LLM is offered correct PDDL tools and is asked to use them, its
answers improve where the tool's result is short, and we count the three places where a
correct result is lost: before the call, in the input that the LLM writes into the call,
and between the tool's result and the final answer.

**How it differs from today's paper.** The data are the same. The claims are cut to
what the design supports. On the five-task benchmark RQ2 is stated as how often an LLM
follows the request. The plan-simulation result is stated as a result about one
interface. The recounts that now sit in the supplement move into the main analysis, and
the miscopied input becomes a counted place of its own.

**Issues.**

- Answered by recounts that exist: B2 for the frontier models (the cap waived), B4, C2,
  F2.
- Answerable by new recounts, all post hoc: F3 (a test over the 13 sets), E5 (plan
  generation graded with release 0.1.6), B5 in part (plan simulation by plan length; the
  items were not chosen by length), C3 (the cached input tokens are stored, so a stated
  cost model can be applied), E6 in part (each prompt version reported apart).
- Answerable without a model call: F1 in part. The planner alone can be run at the
  competition's limits (5 and 30 minutes). The tool calls inside the stored trials
  still had 120 seconds.
- Left: A1, A2, A3, B1, B3, C1, D1 to D5, E1 to E4, F4. The paper states them as it does
  now, in "Scope of the Claims", and names the missing experiments.

**Code changes.** Harness: none. Tools: none. Library: none. Analysis only: four or five
generators under `tools/reanalysis/`, 200 to 400 lines each, each of which reproduces
the registered counts or halts. 4 to 6 days.

**Experiment.** None. All stored answers are used. The planner-only run is CPU time: at
most 161 instances times 30 minutes, about 80 hours one after the other, about 40 hours
with two at a time under 8 GB each (estimate).

**Cost.** No model call and no token. Calendar: about one week of analysis, and your
writing beside it. It fits 11 January.

**What it needs first.** No cost estimate. The answers are already read, so no analysis
can be registered ahead. I would still write the list of recounts before computing
them, so that none is added after its result is seen.

**Main risk.** The three mock reviews already judged this paper, and their main attacks
were the request (A1) and the notation and cap on plan simulation (B1, B2). A recount
answers B2 and leaves the other two. I expect the same verdict.

**What an IJCAI reviewer would object to.** One prompt, one interface, one tool suite,
written by the authors. The frontier models are at the ceiling, so the benchmark looks
too easy. Almost every interesting number is post hoc. To a reader outside planning,
the finding can sound like a truism: a tool helps when the LLM is wrong, calls it and
repeats its result.

---

## 5. Approach 2: the stored study, plus a small new study that tests the causes

**Claim.** A correct tool result is lost when the LLM has to rewrite it. Study 1 (the
stored answers) measures the loss. Study 2 (new) tests the cause: it changes the form in
which the result comes back, the way the input goes in, and whether the LLM is asked to
call, and it measures what each change does.

**How it differs from today's paper.** The negative result on plan simulation becomes a
tested cause. RQ2 gets, on two tasks, a setting in which the LLM is not asked to call.
The two studies are separate corpora with separate tables.

**Study 2 in detail.** One new harness, one fixed roster, one registration. The user
message is the same in every cell of an experiment. The system message is the same too,
except for the one switched sentence.

*Experiment S, plan simulation.* The 100 problems of the five-task benchmark, with the
length groups fixed from the reference plans before the run (B5). Two samples per
problem. Seven settings:

- without tools;
- with tools, the simulator's output in one of three forms: as it is now, in the answer
  form (T1), or by reference (T2);
- each of the three with and without the request.

That is 7 x 100 x 2 = 1,400 trials for one LLM.

*Experiment P, plan generation on IPC 2026.* The 260 instances, or 240 if the set with a
solution in a comment is removed before the run (F2). One sample. Five settings:

- without tools;
- with tools as they are now (the PDDL as text, the plan back as a list);
- with tools in the new form (the files by path, the plan also written to a file that
  the answer may name);
- each of the two with and without the request.

That is 5 x 260 = 1,300 trials for one LLM. The new form changes the input and the
output together, so this experiment cannot say which of the two did the work. Telling
them apart needs four more settings (see the option under Q5).

*Roster (my proposal, see Q7).* GPT, Sonnet, Haiku, Qwen3.5-397B, Qwen3.5-122B and one
small Qwen. Six LLMs, 16,200 trials. Gemini on experiment S only is an option.

**Issues.**

- Fixed inside Study 2: A1 and A2 (on these two tasks), B1, B2, B3, B4, B5, C1, C2, C3,
  D2 and D3 (a window and caps that fit), D5 (two samples in S), E5, F1 (limits stated
  ahead, and the planner alone at the competition's limits), F2, F3, F4.
- Left: A1 and A2 for the three validation tasks and for plan generation on the small
  problems, which stay Study 1 only. Also A3, D4, E1 to E4, E6, and D1 unless Q8 changes it.
- How the paper states what is left: Study 1 carries its own scope paragraph. Its call
  percentages are named as percentages under the request. The validation results are
  named as what they are with tools: whether the LLM relays the validator's verdict.

**Code changes.**

- Tools: T1, T2, T3, T5. About 3 to 4 days.
- Library: L1, L2, pin L3. About 1 to 2 days.
- Harness: H0, H1, H2, H3, H4, H6, H7. About 10 to 14 days of work.
- These are 14 to 20 days of work in all. They fit 7 to 9 calendar days only if three
  lines of work run side by side: the tools with the library, the runner (H0 to H4,
  H6), and the registration with the analysis (H7).
- To test before the run: the tests named in section 3, and one small check run that
  looks only at whether the responses are non-empty and the tools answer. Its answers
  are not read for results.

**What it needs first.**

- An itemised cost estimate from the runner's own cost tool, after H1 and H2 exist. My
  figure below is above 500 dollars, so the run needs your word.
- A registration and a frozen analysis before any answer is read: the settings, the
  roster, the items, the caps, the length groups, the tests (a domain-level test for S, a
  set-level test for P), and the planned contrasts. The contrasts are: answer form
  against the present form, by reference against the answer form, request against no
  request, and each setting with tools against the setting without.

**Cost (estimate).**

- *Trials and model calls.* 2,700 trials for one LLM. With about two requests in a
  simulate trial with tools and an assumed two to four in an IPC trial with tools, that
  is about 6,000 requests for one LLM and about 36,000 for six.
- *Tokens.* 80 to 200 million for one LLM. I took the stored tokens per trial of the old
  cells (39,000 to 59,000 for a simulate trial with tools, 30,000 to 116,000 for an IPC
  trial with tools) for every new cell. The new cells should use fewer, so this is an
  upper figure.
- *Dollars at list prices, the same way:* GPT about 260, Sonnet about 565, Haiku about
  36. Gemini on S alone about 230. In all about 860 without Gemini and about 1,090 with
  it. The per-trial prices are my arithmetic from the token table of `NUMBERS.md`. That
  arithmetic gives the recorded totals of the five-task runs to within 1% for three
  LLMs and 6% for GPT. The gateway's own cost figures for those runs were 49 to 75% of
  the list figures. The Qwen models are listed at zero price by the gateway. Their limit
  is the number of requests.
- *Calendar.* Development 7 to 9 calendar days, in three parallel lines of work. Freeze, check run and your go-ahead, 2
  days. Runs 3 to 5 days (the four frontier five-task runs, 36,480 trials, went through
  in one day; the open-weight models took two to three). Analysis 4 to 5 days. Your
  writing runs beside all of it. Together 24 to 26 of the 27 days.

**Main risk.** Time. There are one to three days of slack, over the holidays, for new
tools, a new runner, a registration and a paper written by hand. A fault found late
has no room.

**What is the paper under each result?**

- *The answer form removes most of the loss.* The old negative result was caused by the
  notation. The paper shows the loss and its cause, and gives a design rule.
- *The loss stays with the answer form and goes with the file.* The cause is rewriting a
  long result. The rule is to pass long results by reference. This is the result I
  expect from the stored answers, where length and missing numeric values explain more
  than notation does. It is an expectation and would be registered as a hypothesis.
- *The LLMs call without being asked.* RQ2 gets a clean answer in their favour.
- *They do not call without being asked* (GPT called a planner in 17 of 260 trials with
  the plain message). Then the benefit depends on asking, and the paper says so.

Each result is a finding, because each new cell has its control in the same corpus. The
weak spot is Study 1, which keeps its confounds.

**What an IJCAI reviewer would object to.** Two studies under two setups read less
cleanly than one. By reference may look obvious: if the tool writes the file, nothing
can be lost. The answer is that the experiment also shows whether an LLM uses the file
when it may, and the answer-form cell is the informative one. The interventions cover
two of five tasks. One open-weight family. 100 problems in 20 domains give wide
intervals. Seven pages are few for two studies.

---

## 6. Approach 3: one clean rerun, with no interface factor

**Claim.** Under one fair setup, PDDL tools raise the accuracy of an LLM on the tasks
and LLMs where the run shows it, both when the LLM is asked to call and when it is not.
"Fair" means the same messages in every setting, tools that take file paths and return
their result in the answer form, harder and balanced items, and caps that fit.

**How it differs from today's paper.** The three questions stay and the measurement is
clean. The stored corpus leaves the body of the paper. The paper makes no claim about
why the old result arose, because it never runs the old interface.

**Experiment.**

- *Factors.* Three settings: without tools, with tools, with tools and the request.
- *Items for one setting* (a proposal; the counts are rough): domain validation about
  300 trials (33 domains, valid and invalid, with samples), problem validation about
  460, plan validation about 600 (one valid and two invalid plans per problem, the
  repeats gone), plan generation 360 (100 small problems and 260 IPC 2026 instances),
  plan simulation about 160 (the 100 problems and 60 longer plans in length groups).
  About 1,880 questions.
- *Samples.* Two, fixed ahead (Q9).
- *Trials.* 1,880 x 3 x 2 = 11,280 for one LLM. The old corpus has 9,120.
- *Stored answers.* None in the results. They serve for planning and as item material.

**Issues.** Fixed: A1, A2, B1 to B5, C1 to C3, D2, D3, D5, E1, E3, E4, E5, E6, F1 to F4,
and D1 in part (one rule for all LLMs, see Q8). Left: A3, D4, E2. B1 is fixed by
replacing the interface and not by testing it. The paper may not set the new
plan-simulation result beside the old one, so it cannot say that the notation caused
the old result. It would say that the old interface is not tested here.

**Code changes.** Tools: T1, T3, T5, perhaps T4. Library: L1, L2, L3, and the decision
L4. Harness: all of H0 to H7, with the new items (H5) as the largest part. 12 to 15
calendar days with the work in parallel lines.

**What it needs first.** The itemised cost estimate, the registration and the frozen
analysis, as in Approach 2. Also a check of every new item against two validators
before the items are frozen.

**Cost (estimate).**

- *Model calls.* About 10,150 requests for one LLM and one sample (1,880 without tools,
  and 2 x 1,880 x about 2.2 with tools). About 20,300 with two samples.
- *Tokens.* Roughly 150 to 250 million for one LLM and one sample.
- *Dollars at list prices, one sample:* GPT about 205, Sonnet about 435, Haiku about 27,
  Gemini about 450. Gemini's figure is the weakest: it never ran on IPC 2026. With two
  samples, about 1,330 without Gemini and about 2,230 with it. The method is the same
  as in Approach 2: stored per-trial cost by task, times the new counts.
- *Calendar.* 6 to 8 weeks: development about 3, runs about 1, analysis about 1, your
  writing about 2, with some overlap. **It does not fit 11 January.**

**Main risk: the result decides whether there is a paper.**

- If the tools now help almost everywhere, the paper says that PDDL tools help LLMs.
  The earlier study of the group already said that, so the novelty is low.
- If no difference is left for the frontier models, the paper rests on the harder
  items and on the request factor.
- The request factor gives a new answer to RQ2 in either case. That is the part of this
  approach that cannot fail.

**What an IJCAI reviewer would object to.** It reads as a benchmark of one tool suite.
The reviewer will ask why the old result changed, and this design cannot answer. One
open-weight family. No test of whether the domains were seen in training.

---

## 7. Approach 4: the interface as the object of the study

**Claim.** Whether a correct tool helps an LLM depends on the tool's interface and on
whether the LLM is asked to use it. We vary both on all five tasks and measure each step
from the question to the answer.

**How it differs from today's paper.** The interface, which today is a limitation named
in the Conclusion, becomes the main factor. The paper speaks to people who design tools
for LLMs in general, with planning as the test bed.

**Experiment.** Approach 3, and in addition:

- the old interface as cells of the same run, so five settings: without tools, and two
  interfaces each with and without the request;
- questions on which no tool gives the answer asked for (A3), about 200, so that
  calling is sometimes the wrong choice;
- a renamed copy of the domains (E2), in two of the settings.

About 14,500 trials for one LLM and one sample. No stored answer is in the results.

**Issues.** All of A to F except D4, which needs a host that states its build or weights
that we serve ourselves.

**Code changes.** Everything in section 3, with T2 and the A3 items in addition. The
A3 items are a design task of their own: what counts as a right answer when no tool
applies has to be fixed first. 18 to 25 calendar days with the work in parallel lines.

**Cost (estimate).** About 2.2 times Approach 3, from the count of settings: for one
sample, GPT about 450 dollars, Sonnet about 950, Haiku about 60. With two samples about
2,900 dollars without Gemini. Tokens roughly 350 to 550 million for one LLM and one
sample. Calendar 9 to 12 weeks. **It does not fit 11 January.**

**What it needs first.** As Approach 3. In addition a written definition of the A3
items and their answers before any item is built.

**Main risk.** Size. Seven pages cannot hold five settings on five tasks for seven
LLMs, so most of it would sit in a supplement that reviewers need not read. The result
is safe: each outcome of the interface factor is a finding. If the tools help once the
interface is fixed, the paper says which change did it. If nothing changes, the paper
says that the loss is the LLM's own.

**What an IJCAI reviewer would object to.** Too much for one paper. The reviewer may
ask whether the new interface is anything more than good engineering. The fit is
better with a journal or with the thesis than with seven pages.

---

## 8. The four approaches side by side

| | 1. Recount | 2. Stored study and a new test of causes | 3. Clean rerun | 4. Interface as the object |
|---|---|---|---|---|
| New model calls (estimate) | none | about 36,000 requests, six LLMs | about 120,000, six LLMs, two samples | about 160,000, six LLMs, one sample |
| Dollars at list prices (estimate) | 0 | 860 to 1,090 | 1,330 to 2,230 | about 1,500 for one sample, 2,900 for two |
| Development (calendar days, with the work in parallel lines) | 4 to 6, analysis only | 7 to 9 | 12 to 15 | 18 to 25 |
| Calendar | 2 to 3 weeks | 24 to 26 days | 6 to 8 weeks | 9 to 12 weeks |
| Ready by 11 January | yes | yes, with 1 to 3 days of slack | no | no |
| The request as a factor (A1) | no | on two tasks | on every task | on every task |
| The interface as a tested cause (B1, C1) | no | yes, on two tasks | no, it is replaced | yes, on every task |
| Benchmark faults (E1, E3, E4) | no | no | yes | yes |
| Role of the stored answers | all of the results | Study 1 | planning and items | planning and items |
| Main risk | the same reviews again | time | the result may be dull | size |

---

## 9. The three questions you asked

### Should the paper add an intervention?

**Yes.** Three reasons:

- It is the only way to turn the negative result into a cause. A new run with a fixed
  interface (Approach 3) cannot do it, because its answers may not be set beside the old
  ones. Only a run that holds both interfaces as its own cells can.
- All three reviews attacked this point, and the paper's own Conclusion names the
  experiment and says that we did not run it.
- The tools are yours, so the change is small. The path input is already in the code,
  and the answer form is about a day of work.

I would give the output three levels, not two: as it is now, in the answer form, and by
reference. The first step tests the notation. The second tests the rewriting of a long
result. The stored answers point to the second: answers over the cap and missing
numeric values explain more of the loss than the conversion does.

> ANSWER (Q5: an intervention at all? With the by-reference level? For plan generation,
> the two-setting bundle of experiment P, or the four settings that separate the input
> from the output, which cost about twice as much for that experiment?):

One point needs your and the advisors' view: by reference changes what a final answer
is. The user receives a file name. I think that is how agents with tools deliver long
results today, but it is a choice about the task.

### Should the request become its own factor on every benchmark?

**Yes in a new design. It cannot be added to the stored corpus.**

- Without it RQ2 has no answer. With the request, a call percentage measures how often
  the LLM does what it was told.
- It costs. On the five-task runs the setting with tools cost 1.2 times (Gemini) to
  5.3 times (GPT) the setting without, in dollars at list prices (my arithmetic from
  the token table). A second setting with tools therefore adds most of a run again. The way to pay for it is plan validation: 3,000 of the 4,560 trials, more than
  half of the cost, at the ceiling for the frontier models, with every valid plan shown
  five times.
- A plain setting run now under the old harness would be a corpus of its own. It could
  not stand beside the stored setting with the request.
- For 11 January it is possible only on the two tasks of Approach 2.

Two details to settle:

> ANSWER (Q6: the wording of the request. The old text says that LLMs cannot do the
> task reliably, cites our own arXiv paper and then says to use the tool. I recommend
> one bare sentence, "Use the provided tools for this task.", so that the factor is the
> request alone and the citation is gone):

> ANSWER (Q11: PlanBench in a new design. Its message says the tools are the only way,
> and the LLM must first write the task as PDDL, which is another question. Keep it with
> the same two levels of the request, or leave it out of a new run):

### Which LLMs are worth their cost?

From the recorded cost of the five-task runs at list prices (GPT 196.87 dollars, Gemini
423.24, Haiku 21.56, Sonnet 347.37) and from what each LLM showed:

| LLM | Keep? | Reason |
|---|---|---|
| Haiku 5.5 | yes | About 2% of the frontier spend. It has room to gain on domain validation, plan simulation and IPC 2026. |
| GPT 6.2 Sol | yes | The largest effect of the request (17 against 260 calls). Middle cost. |
| Sonnet 5.5 | yes | The clearest loss of long plans on IPC 2026. It is the costliest LLM in a new design, because IPC trials with tools cost about 0.30 dollars each. |
| Gemini 3.1 Pro | leave out, or plan simulation only | The costliest of the four on the five-task runs. At the ceiling on most tasks. It could not run IPC 2026. Its identifier is a preview. |
| Qwen3.5-122B, Qwen3.5-397B | yes | The LLMs that gain, and the two largest. Zero list price. |
| One of Qwen3.6-27B, Qwen3.5-35B, Qwen3.6-35B | one of the three | The two 35B models give nearly the same numbers on every task. |
| Nemotron-3-Nano-30B | leave out of a new run | It often reaches the limit of ten rounds with no answer. By my arithmetic it used 266 million tokens with tools, against 55 to 107 million for each of the other nine. Roni asked twice why it is reported apart. |

A reviewer will note that the open-weight models are one family. A second family would
answer that. The earlier candidates did not run to the end, so I do not propose one.

> ANSWER (Q7: the roster for a new run):

> ANSWER (Q8: the configuration of the open-weight models. I recommend one rule for all
> LLMs: each at its provider's default for thinking, with the same budgets for the
> answer, and a window as large as the host gives. This removes D2 and D3 and gives D1 a
> rule in place of two set-ups. It needs a probe of the host first. The other choice is
> to keep thinking off and state it):

---

## 10. Recommendation

**Approach 2, built as the first stage of Approach 4.**

- It is the only approach that answers the three attacks that recur in every review
  (the request, the notation, the cost of text inputs) and can be ready by 11 January.
- Nothing in it is wasted if the deadline is missed. The tools, the runner and the
  registration are the ones that Approaches 3 and 4 need, and the thesis can grow into
  Approach 4 afterwards.
- Every result of Study 2 is a finding, because each new cell has its control.

I recommend it with gates, because the time is short:

| Date | Gate |
|---|---|
| 17 December | Your answers to Q1 to Q9. Later than this, I would not start. |
| 23 December | Tools and runner pass their tests. The registration is frozen. The check run passed. The itemised cost is with you. |
| 29 December | Every cell is complete. |
| 2 January | The frozen analysis has run, and the tables exist. |
| 4 and 11 January | Abstract, then paper. |

If a gate fails, I would not send Approach 1 to IJCAI in its place and expect a
different verdict from the mock reviews. I would finish the experiment and take it to a
later venue. I did not check any other venue's call.

> ANSWER (Q4: which approach):

> ANSWER (Q15: the gates, and what happens if one fails: submit Approach 1 anyway, or
> wait for a later venue):

Smaller decisions that any new run needs:

> ANSWER (Q9: samples per question. I recommend two, fixed ahead, where the cost allows:
> experiment S in Approach 2, everything in Approach 3):

> ANSWER (Q12: may the planner alone be run at 5 and 30 minutes on your laptop? No model
> is called. It serves every approach, Approach 1 included):

> ANSWER (Q13: a ceiling for the spend, so that the itemised estimate is judged against
> a number you chose):

> ANSWER (Q14: shorten the tool descriptions (T4) before a new run, or keep the tools as
> published):

> ANSWER (Q16: for domain and problem validation, what "valid" means. Either keep our
> stricter reading and use only invalid items that VAL rejects too, or define validity
> by agreement of two validators. Approach 2 does not need this; Approaches 3 and 4 do):

### A suggestion on the research questions (yours and the advisors' to decide)

*The version that keeps them.* RQ1, RQ2 and RQ3 stay as they are. The interventions are
reported inside them: the request under RQ2, the form of the result under RQ3, the cost
of inputs under the token section.

*The suggestion.* Split RQ2 into "does the LLM call a tool when it is not asked to?"
and "is it the right tool?", which answers Roni's "when needed?". And add a fourth
question for Approaches 2 and 4: "does the form of a tool's input and output change
the answers to RQ1 to RQ3?".

> ANSWER (Q10: keep the three questions as they are, or take the suggestion to the
> advisors):

---

## 11. What I am unsure about

- **The gateway.** Whether the key is valid, whether the prices of 2026-12-01 still
  hold, what the request limits for the Qwen models are, whether the host's real window
  is larger than 16,384 tokens, and whether thinking can be turned on there. A probe
  answers these. It is a request to the gateway, so it needs your word.
- **The model identifiers.** Whether the same four frontier identifiers are still
  served. A changed model is a new corpus in any case.
- **The cost of the new cells.** I priced them as the old cells. Paths and files should
  make them cheaper, and I do not know by how much. Rounds per IPC trial are assumed,
  not looked up.
- **The parking counter (L1).** I did not find the cause in the code I read.
- **The new validation items.** Whether VAL rejects the six kinds of fault of the
  existing builder is not known.
- **The gateway runner.** I did not read it in full. H1 could be larger than I say,
  because its functions are under frozen hashes and a new package has to stand beside
  them.
- **Power.** The unit is the domain (20) or the set (13). I did not compute what
  difference a design can detect. The stored answers allow this, and it belongs in the
  registration.
- **Seven pages.** Approach 2 holds more than today's paper in one page less. What
  leaves the body is your choice. I did not plan any cut.
- **The reading of the AI policy** (Fact 2) and **the ICAPS status** (Fact 3).

---

## 12. Update, 2026-12-15: cost is not the constraint (Omer)

Omer showed the gateway's usage page and said that the whole spend so far "is nothing".
The page bills about 528 dollars on the Gemini line, 333 on the Claude line and 217 on
the GPT line, about 1,080 in the lines I could see (Omer's figure is about 800). The
open-weight models show 1.71 billion tokens at no charge, and the page says that they do
not count toward the account's cap. These lines hold all work through the gateway, the
pilots and the runs that left the paper included, so they are not a clean check of any
one run.

**How the bill compares with my list-price figures** (the runs on record: five-task,
PlanBench, IPC 2026; the IPC sums are my arithmetic from the dollars per trial):

| Line | List price of the runs on record | Billed, all work |
|---|---|---|
| Claude (Haiku and Sonnet) | about 618 | 333 |
| GPT | about 267 | 217 |
| Gemini | about 522 | 528 |

So the list-price estimates of sections 5 to 8 are upper figures for Claude and GPT,
and about right for Gemini.

**What this changes.**

- **Dollars no longer separate the approaches.** Time and the 7 pages do. The
  recommendation stays Approach 2, now in its fuller form.
- **Experiment P takes the nine settings** that separate the input from the output
  (Q5). I had offered the five-setting bundle to save money.
- **Two samples in experiment P as well** (Q9).
- **Gemini.** Cost was one of three reasons to leave it out. The other two stand: it is
  at the ceiling on most tasks, and it could not run IPC 2026. I would now keep it on
  experiment S. Nemotron stays out, because its reason was never the cost.
- **The request on all five tasks by 11 January becomes possible** (the second of your
  three questions). A third experiment, F, would run the five-task benchmark's present
  items under the new harness in three settings: without tools, with tools, with tools
  and the request. It needs no code beyond what Approach 2 builds. At list prices it is
  about 1,670 dollars for the four frontier LLMs (the recorded 989, plus the setting
  with tools once more, about 678 by my arithmetic). At the old pace the requests take
  about a day. It would fix A1 and A2 on every task, and the new corpus could then
  carry the whole paper, with the stored answers in the supplement. Its price is time:
  a larger frozen analysis, and more to write and to fit into 7 pages. The items stay
  as they are, so E1, E3 and E4 stay open.
- **What is not changed:** a new run still gets an itemised estimate and a registered
  analysis first.

> ANSWER (Q17: experiment F, the five-task benchmark again under the new harness with
> the request as a factor? I would build Approach 2 so that F can be added, and decide
> at the gate of 23 December whether the time allows it):

**Q13 is now a different question.** The limit to know is how much of the account's cap
is left, not what a run costs. With F, the frontier requests of the fuller Approach 2
come to roughly 3,000 to 4,100 dollars at list prices (estimate: about 1,670 for F;
about 380 for S with two samples, or 610 with Gemini; and about 930 for P with nine
settings and one sample, or 1,860 with two).

