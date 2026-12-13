# Consolidated review and revision strategy, full draft of 2026-12-13

*Written 2026-12-13. Draft reviewed: `results/paper-preview/main_full_draft_2026-12-13.pdf`
(14 pages: about 10 of text, 2 of full-width tables, 2 of references).*

Three reviews are combined here:

- **R1** and **R2**: the two reviews with revision plans that Omer supplied.
- **R3**: a third review made in this session by a reviewer that saw only the PDF and its
  source and none of the other reviews or the project records. Its full text is in
  `development/reference/icaps_review_third_2026-12-13.md`.

Every factual claim of a review was then checked against the source of the draft, the
compiled PDF, `NUMBERS.md`, the tool code, and in four cases the stored trial rows. The
section "What the checks found" says which claims are true.

Answer in the `> ANSWER:` lines where a decision is yours.

---

## 0. Update, 2026-12-13 evening: the two recounts are run

Omer asked for items 3 and 4. Both are now in `NUMBERS.md`, block "Hosted simulate, two
recounts", from `tools/reanalysis/hosted_simulate_recounts.py` (pull request 196). The
script reproduces every registered count or halts. Where this section and F1 or F3 below
differ, this section is right: F1 and F3 were quick counts.

- **Item 3, the rule on length waived.** No model has the tools ahead. Tools minus no
  tools: GPT -5.3 [-10.7, +0.0], Gemini +4.0 [-5.0, +16.0], Haiku -3.0 [-13.0, +7.7],
  Sonnet -16.3 [-28.0, -3.0]. Right simulator results that are lost: GPT 18.8%, Gemini
  14.7%, Haiku 40.1%, Sonnet 38.2% (registered 33.6, 27.1, 49.8, 50.0).
- **Item 4, the first state.** No frontier or Qwen answer changes a numeric value in the
  first state. The answers leave fluents out or add `total-cost` on parking. GPT and Gemini
  leave out the whole numeric part; Haiku and Sonnet mostly leave out constants.
- **New, and it matters.** The second of the three versions of the simulate prompt does not
  name the numeric part. Every such answer of GPT and Gemini is under that version, and
  most of Haiku's and Sonnet's. It hits the arm with tools harder for GPT (30 answers
  against 12) and Sonnet (33 against 16).
- **A limit on the headline.** On the two versions that name the numeric part, Gemini's
  interval is above zero: +9.5 [+2.0, +21.0], a subset of 200 pairs with no test. The
  other three frontier intervals include zero (GPT -1.5, Haiku +3.5, Sonnet -2.5). "The
  tools help no model on plan simulation" holds as the registered statement over all 300
  trials. It should not be written as true under every reading.
- **What this asks of the paper** (wording is Omer's): correct the two sentences on values
  "converted wrongly" (RQ3, Discussion); one sentence in Scope of the Claims on the prompt
  version; the waived figures beside the registered ones in RQ3.

---

## 0b. The page count, measured (2026-12-13, late)

Measured by compiling `paper/main.tex` in submission settings (notes off, no forced page
breaks) and variants of it with blocks taken out. A column is half a page; the limit of 8
pages is 16.0 columns. Paragraph sizes are scaled from the measured length of their
section.

**Where the 22.2 columns are now** (the PDF shows 12 pages because the last tables sit on
pages of their own):

| Part | Columns |
|---|---|
| Title and abstract | 0.66 |
| Introduction | 2.17 |
| Background and Related Work | 1.17 |
| Experimental Setup (Tools 0.27, Tasks 1.14, Models 0.56, Arms 0.32, Grading 1.08) | 3.40 |
| RQ1 | 2.11 |
| RQ2 | 2.03 |
| RQ3 | 1.82 |
| Token Consumption | 1.21 |
| Discussion | 0.99 |
| Scope of the Claims | 1.16 |
| Conclusion | 0.45 |
| **Text in all** | **17.19** |
| Figure 1 | 0.24 |
| Table 1, tasks | 0.28 |
| Table 2, prompts | 0.42 |
| Table 3, frontier | 1.33 |
| Table 4, open-weight | 1.47 |
| Table 5, lost traces | 0.71 |
| Table 6, IPC 2026 | 0.57 |
| **Tables and figure in all** | **5.02** |

- **The text alone is over the limit**: 17.19 columns against 16.0, before any table.
- **To cut: about 6.7 columns.** 6.2 to reach 16.0, and about 0.5 for what the reviews ask
  to add (planner settings, the VAL count, the recount sentences, the prompt version,
  Nemotron on PlanBench).

**What each move saves** (the first four need no new sentence):

| Move | Saves |
|---|---|
| Table 5 to the supplement (its paragraph in RQ3 stays) | 0.71 |
| Table 1 becomes two sentences | 0.23 |
| RQ2, the four paragraphs on extra calls, to the supplement | 0.55 |
| Token Consumption keeps its first two paragraphs; thinking, price, the recount and the other benchmarks go to the supplement | 0.94 |
| RQ3, the reading of all 300 answers, becomes two sentences (it changes anyway, item 4) | 0.31 |
| Grading and Statistics, the two explanatory paragraphs become three sentences | 0.32 |
| The parking paragraph becomes two sentences, details to the supplement | 0.20 |
| Tasks, the paragraph on repeated items becomes one sentence | 0.14 |
| Introduction, the paragraph that lists tasks and models again becomes two sentences | 0.44 |
| Introduction, the findings paragraph shortened | 0.26 |
| Background shortened | 0.32 |
| Discussion and Conclusion, the overlap removed | 0.34 |
| Scope, the IPC 2026 paragraph halved, details to the supplement | 0.19 |
| **Sum** | **4.95** |

**This is 1.7 columns short, so the tables decide.** Two routes:

- **Route A, Tables 3 and 4 stay as they are.** Halving their captions gives 0.40. The
  remaining 1.3 would have to come from Table 2 (0.42), the two RQ2 paragraphs on the kinds
  of miss and the cost of no call (0.40), the paragraph on the direction of the errors
  (0.30) and the PlanBench paragraphs of RQ1 (0.20). These are things the third review says
  to protect.
- **Route B, one compact pair of tables in the body, Tables 3 and 4 in full in the
  supplement.** One row per model and one column group per task: on top the share right
  without tools, with tools and the difference (bold when it holds after the correction, a
  dagger as now); below it the share that called the tool, called it alone, and lost a right
  result. Measured at 1.09 columns against 2.80 now, so it saves 1.71. Every headline
  number stays in the body; the intervals and the counts move to the supplement. A mock
  built from the present numbers: `results/paper-preview/compact_tables_mock_2026-12-13.png`.
  With the 4.95 above this gives 6.66, which reaches the limit with Table 2, Table 6,
  Figure 1 and every protected paragraph kept.

**Recommendation: Route B.** It is the only route that reaches 8 pages without removing
something the reviews call the paper's strength.

> ANSWER (route A or B; and whether I draft the shortened paragraphs for you to revise):

---

## 1. Bottom line

- **All three reviews give the same score: -1 (weak reject), close to borderline.** All
  three say the paper can reach 0 or +1 with text changes and recounts of stored answers.
  None asks for a new model run before the deadline.
- **The numbers are sound.** R3 recomputed every table against the prose and found no
  wrong figure. The five "table errors" that R1 and R2 report are misreadings of the PDF
  (section 3).
- **The risk is elsewhere.** A reviewer may decide that the result on plan simulation is a
  product of our grading and interface, and that the planner on IPC 2026 is an unfair
  reference. Both can be answered with facts we already hold.
- **Two things can lose the paper without review:** the 8-page version does not exist yet,
  and the supplement source does not hold several items that the paper says it gives.
- **The checks turned up three facts that change sentences in the paper** (section 2,
  items F1 to F3). One of them corrects a causal statement in RQ3 and in the Discussion.

Scores side by side:

| | R1 | R2 | R3 |
|---|---|---|---|
| Overall (-3 to +3) | -1 | -1 | -1 |
| Significance (1 to 4) | 3 | 3 | 2 |
| Soundness (1 to 4) | 2 | 2 | 2 |
| Novelty (1 to 4) | 2 | 2 | 2 |
| Clarity (1 to 4) | 2 | 2 | 3 |
| Reproducibility (0 to 5) | 2 | 3 | 3 |

---

## 2. What the checks found (new facts)

These were found while checking the reviews. **The counts marked "quick count" were made in
this session with a short script on the stored rows. They are not in `NUMBERS.md` and are
not from a frozen analysis. None may enter the paper before a proper generator reproduces
it.**

### F1. The "numeric values of the first state" are left out, they are not converted wrongly

- **The paper says** (RQ3 and Discussion) that when the first state differs from the
  reference, mostly "only the numeric values differ", and that the conversion "goes wrong
  most often in the numeric values of the first state".
- **R3 suspected** a grading or format effect, because the first state is the initial state
  and its values are in the problem file.
- **Quick count, arm with tools, answers whose first state has the right predicates and a
  different numeric part:** GPT 41, of which 30 leave out numeric fluents and 11 are the
  parking `total-cost` case. Sonnet 51 in the answers my reader could parse, of which 41
  leave out fluents. Haiku 21, all of which leave out fluents. No answer of GPT or Haiku has
  the same fluents with different values.
- **What is left out** is mostly constants that no action changes: `max_x`, `min_x`,
  `max_int`, `load_limit`, `weight`.
- **The prompt does not ask for them.** It says that `state.boolean` lists every predicate
  that holds. For the numeric part it says only "`state.numeric` is the fluents map", and
  its example shows an empty map (`pddl_eval/prompts.py`, the three simulate versions).
- **Consequence.** The sentence about conversion is wrong as written. The grade itself is
  the registered exact trace and stays. The rule is the same in both arms, so the paired
  comparison is not biased by it. But a numeric-planning reviewer will find this, so the
  paper should say it first.

### F2. "Right tool called, no right result" is the model miscopying the plan into the call

- **R2 and R3 noticed** that on plan validation GPT calls the validator in all 3,000 trials
  and the tool is right in 2,959. The paper does not explain the 41.
- **Quick count:** in every such trial the plan that the model sent to the validator is not
  the plan of the item. GPT 41 of 41, Gemini 17 of 17, Haiku 57 of 57, Sonnet 10 of 10. The
  plans are long and repetitive numeric plans (counters, sailing, block-grouping,
  gardening), and the copy has one to four actions more or fewer (33 sent as 31 or 32, 100
  as 96 to 101).
- **Consequence.** This is a third place where a result is lost, between the call and the
  tool's result: the model has to write the input into the call. It fits the paper's story
  (length decides) on the input side. Figure 1 shows this step as if nothing can go wrong.
- **Not yet counted:** Nemotron, where the gap is 1,080 of 3,000 trials and larger than its
  loss after the tool result. The paper's stated cause for Nemotron (it keeps calling until
  the limit) does not cover these trials.

### F3. Without the rule on length, every frontier difference on simulate moves toward no tools

- **All three reviews ask** what the simulate result is when a complete and right answer
  that is over the cap is not graded wrong.
- **The record already holds the counts** (`NUMBERS.md`, "Hosted simulate: how the answers
  end", column "all right, over cap", both arms). Sums of two columns, my arithmetic, no
  interval:

| model | no tools: exact + right over cap | tools: exact + right over cap | difference (points) | registered difference |
|---|---|---|---|---|
| GPT | 211 + 47 = 258 (86.0%) | 198 + 44 = 242 (80.7%) | -5.3 | -4.3 |
| Gemini | 194 + 46 = 240 (80.0%) | 216 + 36 = 252 (84.0%) | +4.0 | +7.3 |
| Haiku | 144 + 41 = 185 (61.7%) | 144 + 29 = 173 (57.7%) | -4.0 | +0.0 |
| Sonnet | 170 + 63 = 233 (77.7%) | 148 + 35 = 183 (61.0%) | -16.7 | -7.3 |

- **Consequence.** The cap is not what keeps the tools from helping. The arm without tools
  has more right answers over the cap, so waiving the rule makes the tools look worse. This
  is the strongest single answer to the main attack of all three reviews.

### F4. 102 against 99 on IPC 2026

- **All three reviews ask** how a planner returned a valid plan to Sonnet in 102 trials when
  the planner alone solves 99 instances.
- **From the record:** 99 of the 102 are on the instances the planner solves alone, and 3
  are on instances where the planner alone reached its time limit (one each in `coins`,
  `expedition` and `line-exchange-snp`). For GPT with the steered message the count on such
  instances is 22, and the record says GPT never sent the instance's own files (it rewrote
  the PDDL).
- **Not yet known** for Sonnet's 3: whether the model changed the PDDL or the run finished
  just inside the limit.

### F5. The planner settings are in the tool code

- Numeric planner: ENHSP through Unified Planning, its default engine, greedy best-first
  search with the additive heuristic (`-h hadd -s gbfs`).
- Classical planner: Fast Downward, lazy greedy search with the context-enhanced additive
  heuristic by default. The model may choose A* with LM-cut or lazy greedy search with FF.
- Limit 120 seconds per call. Read from the current checkout of the tool suite. Confirm
  against the commit pinned for the runs before it goes in the paper.

### F6. The prompt difference between the arms is smaller than the reviews say

- R1 and R2 say the arm with tools is never told the answer format. **The user message
  states the format in both arms**, on every task. The system message without tools repeats
  it on plan generation and plan simulation. The system message with tools does not.
- The paper already says that more answers are over the cap without tools than with tools,
  which is the opposite of what the reviews fear.

### F7. VAL against our validator on domain and problem files

- The record holds a check on 238 files: VAL agrees on 184. VAL accepts all 120 valid
  files. The 54 disagreements are all invalid files that VAL accepts (a stray parenthesis
  after the define, a missing goal). Confirm that this is the file set of the hosted runs.
- **Consequence.** The frontier gains that the paper reports rest mostly on valid files that
  the model rejects without tools (GPT: 81 of its 85 errors on domain checking, 64 of 68 on
  problem checking). VAL agrees with us on every valid file, so these gains do not depend
  on our stricter reading. Haiku on problem checking is the open case: 24 of its 40 errors
  are invalid problems it accepts.

---

## 3. Review claims that are wrong (no change to the paper)

Checked against the source and the compiled PDF:

| Claim | From | Finding |
|---|---|---|
| Table 6: Sonnet's "plain" and "steered" columns are swapped | R1, R2 | Wrong. Sonnet delivers 159 with the plain message and 167 with the steered one, and the differences -6.15 and -3.08 sit under the right headings. The reviewers read the two counts in the wrong order. |
| Table 6 prints raw LaTeX in a cell | R1 | Wrong. The PDF prints 2.21 × 10⁻⁴. |
| Table 5: the Qwen columns are shifted | R1 | Wrong. "Over the cap" is 0 for the five Qwen models, as the prose says. |
| Table 3: missing signs and brackets | R2 | Wrong. The source and the PDF are correct. |
| "Owen" for Qwen, "ol" for o1 | R1, R2 | Wrong. Both are spelled correctly. |
| Table 6 "85 / 102" means 85 of 102 | R1, R2 | Misread. It means 85 trials with the plain message and 102 with the steered one. **But two reviewers misread it, so the notation should change** (item 15 below). |
| GPT's errors on problem checking: 64 + 3 = 67, the table gives 68 | R3 | Known. One answer has no verdict. Omer decided on 2026-12-13 to leave the sentence; the supplement table shows it. |

---

## 4. Settled findings and fixes

Kind of work: **text** (wording only), **recount** (a count over stored answers, no model
call, post hoc and labelled so), **run** (a new model run).

### P0: must be done before submission

| # | Finding | Raised by | Fix | Kind |
|---|---|---|---|---|
| 1 | The 8-page version does not exist. The draft has about 12 pages of content, and Tables 4 to 6 land after the Conclusion. | R1, R2, R3 | Decide what stays in the body and move whole blocks to the supplement. See decision D1. | text |
| 2 | The supplement source does not hold what the paper promises. The draft points to the supplement 20 times. Not found in `paper/supplement_source.tex` today (searched by keyword): both parking grades, the IPC 2026 counts without the set `2048`, the three changes of the IPC 2026 plan, the spread over the three prompt versions for these runs, each model's identifier and run dates, VAL on the domain and problem files, the list of changes that make an item invalid. It also still holds the cluster material that left the paper on 2026-12-12. | this check | Go through the 20 pointers one by one. Each must have its table or paragraph, or the pointer goes. | text, and tables from the record |
| 3 | Simulate: complete and right answers are graded wrong for length. This is the main attack of all three. | R1, R2, R3 | Report F3 beside the registered grade: one sentence or a small table in RQ3, with the parking check next to it. The registered grade stays the headline. Needs a generator with intervals. | recount |
| 4 | The sentence on numeric values of the first state is wrong as written (F1). | R3 | Reword in RQ3 and in the Discussion: the answers leave out numeric fluents, mostly constants. Say in the Setup or in Scope that the prompt asks for every predicate and does not say the same for numeric fluents. Needs a proper count. | recount, then text |
| 5 | Planner on IPC 2026: no settings stated, and the sentence reads as "three LLMs beat the planner". | R1, R2, R3 | State the settings (F5), the 120 seconds and the 8 GB in the Setup. Write "the planner, in this configuration and within 120 seconds, solves 99" where the count appears, and say once that the budgets of planner and model are not matched. | text |
| 6 | 102 against 99 is unexplained (F4). | R1, R2, R3 | One clause in the caption of Table 6. The cause of Sonnet's 3 needs a look at the stored calls. | recount, small |
| 7 | Abstract: "four of the six open-weight models almost never call the planner" on PlanBench. The body says "three Qwen models". The fourth is Nemotron (0 calls in 1,200 trials, in the record), and the body gives no figure for it. | R3 | Add Nemotron's count to the PlanBench paragraph of RQ2 in one clause. The abstract is then supported. | text |
| 8 | Abstract: it says the tools improve problem checking for two frontier models. It leaves out Haiku's established gain on domain checking (+10.6). | R1 | Add it, if the abstract may still change. See decision D5. | text |
| 9 | The Discussion uses a difference that RQ1 does not count. "This helps strong models too" cites GPT on domain checking (76.4% to over 99%), which Table 3 marks with a dagger. | R3 | Use an established case (GPT on problem checking, 88.7% to 99.8%), or state the two rates without the word "helps". | text |
| 10 | Scope: "ahead in 14 of the 50 pairs, against 4 as run". RQ1 says the arm without tools is ahead for two models. The 4 counts Nemotron's two rows with a dagger. | R3 | Use one criterion in both places and say which. | text |
| 11 | Anonymity of the supplement. The system message of the tool arm cites arXiv:2509.12987, which is our own paper. Table 2 masks it. The prompt files, the trial results, the tool names and the commits in the supplement would show it and the repositories. | R1, R2, R3 | Mask the identifier wherever a prompt is printed or stored, and remove repository names, paths and commit links from everything uploaded. See decision D4. | text |

### P1: raises the score

| # | Finding | Raised by | Fix | Kind |
|---|---|---|---|---|
| 12 | The step "right tool called, no right result" is not counted (F2). | R2, R3 | One sentence in RQ3 for the nine models. Correct the Nemotron passage once its 1,080 trials are counted. | recount |
| 13 | VAL is more lenient than our validator on domain and problem files, and the count is only promised for the supplement. | R1, R2, R3 | Put F7 in the body in two sentences: the count, and that the frontier gains rest on valid files where VAL agrees. Count how many of Haiku's 24 accepted invalid problems are files that VAL also accepts. | text, small recount |
| 14 | What each arm is told. | R1, R2, R3 | One sentence in "The Arms": the user message states the answer format in both arms on every task; the system message without tools repeats it (F6). | text |
| 15 | Table 6 uses "a / b" for plain / steered. Tables 3 and 4 use "a / b" for count / total. Two reviewers misread it. | R3, and the misreadings of R1 and R2 | Give "plain" and "steered" their own sub-columns in the last two column groups. | text |
| 16 | IPC 2026: the three mentions of "one set" are two different sets (`2048` holds the solution comment; `petri-net` has no valid planner call and 13 of the 14 memory stops). | R3 | Say "a second set" where the set changes. | text |
| 17 | IPC 2026: the test treats 260 instances as independent, while they are 13 sets, and the paper resamples whole domains everywhere else. | R3 | Either one sentence in Scope that says so, or a post hoc test over the 13 sets beside the registered one. See decision D3. | text or recount |
| 18 | The set with a solution in a comment stays in every count of Table 6. | R1, R2, R3 | Keep the registered 260 as the headline. Put Haiku's figures without the set in the caption: -4.17 (p = 0.253) and -8.33 (p = 0.0265; 0.053 after Holm). They are in `NUMBERS.md`. | text |
| 19 | Main-text details a planning reviewer looks for: the names of the 20 domains and their sources, the versions of the planners, the hardware. Model identifiers and dates are in the supplement only. | R1, R2, R3 | One short paragraph, or a pointer that the supplement really fulfils (item 2). Cite the IPC 2023 report where the numeric track is named. | text |
| 20 | Open-weight settings look arbitrary: thinking off, a window of 16,384 tokens. | R1, R2, R3 | One sentence on why these settings were chosen. The reason is yours to state. | text |
| 21 | "Correct-by-construction" in the caption of Table 1 says more than is true, given VAL and the parking counter. | R3 | Say what is true: the key is the output of the suite. | text |
| 22 | Related work. | R1, R2, R3 | Candidates all three or two name: Katz et al., Thought of Search (NeurIPS 2024); Silver et al., generalized planning with LLMs (AAAI 2024); Oswald et al., LLMs as planning domain generators (ICAPS 2024). R3 adds Valmeekam et al., critical investigation (NeurIPS 2023); Pallagani et al. (ICAPS 2024); Taitler et al., the IPC 2023 report; Wang et al., LLMs as text-based world simulators (ACL 2024), the closest prior work on writing state sequences. Each attaches to an existing sentence. Check every entry against its record before citing. | text |

### P2: polish

| # | Finding | Raised by | Fix |
|---|---|---|---|
| 23 | Tables name the tasks `solve`, `validate_domain` and so on; the prose says plan generation, domain checking. Also trace / sequence of states, cap / limit, turn / round, gateway / API route. | R1, R2, R3 | Define the short names once in Table 1, or use the prose names in the tables. |
| 24 | Table 6: uneven decimals (`-12.6` beside `+0.29`), p-values "1" and "0.41". Table 3: "-0.0" and "+0.0". Tables 3 and 4: columns touch. | R3 | Fix in the generators. |
| 25 | Wording: "fewer than three frontier models deliver" (ambiguous; the Discussion's "fewer than each of the three" is clear); "actions dropped, removed or repeated"; "Problem checking is balanced as well" right after the unbalanced task. "No comparison reverses" is not defined. | R3 | Yours to reword. |
| 26 | The Introduction gives 2.1 to 9.7 times the tokens for the frontier models. The body gives 1.97 to 9.65 for nine models and never states the frontier range. | R3 | State one of the two in both places. |
| 27 | Token section: input tokens are counted without any discount for cached input. | R3 | One clause. |
| 28 | "All of these analyses were fixed in writing before the answers were read. For IPC 2026 the plan was changed three times." The second sentence weakens the first. | R3 | Yours to reword. |

---

## 5. Your decisions

**D1. The 8-page cut.** All three reviews say to move whole blocks and not to shorten
sentences. Their proposals agree on these moves to the supplement: the passage on extra
calls in RQ2; the recount under smaller limits and most of Token Consumption beyond its two
main facts; the reading of all 300 simulate answers (replaced by the two sentences of items
3 and 4); the textbook part of Grading and Statistics. They disagree on Table 2 (R2 moves
it out, R3 keeps it because it is the disclosure that answers the prompt attack) and on
Table 4 (R2 replaces it with a summary, R3 calls Tables 3 and 4 the spine). My
recommendation: keep Tables 3, 4 and 6 and Table 2; turn Table 1 into two sentences; move
Table 5 to the supplement with its two main facts kept as prose. I do not cut anything
until you say so.

> ANSWER:

**D2. Which recounts to run tonight.** Each is post hoc and needs a generator and a block
in `NUMBERS.md` before a number enters the paper. In my order of value: item 4 (first
state, because a sentence in the paper is wrong without it), item 3 (simulate without the
rule on length), item 12 (the miscopied plans, with Nemotron), item 6 (Sonnet's 3
instances), item 13 (Haiku's 24 problems against VAL). If there is time for two only, I
would do items 4 and 3.

> ANSWER:

**D3. IPC 2026 and the 13 sets (item 17).** One sentence in Scope, or a post hoc test over
the sets beside the registered one. I recommend the sentence. The paper already says that
two results rest on single sets.

> ANSWER:

**D4. The cited arXiv paper in the tool arm's prompt (item 11).** The mask in Table 2 tells
a reviewer that the paper is ours. The alternative is to print the identifier and cite the
paper in the third person, as any author could. Either way the supplement must match the
body.

> ANSWER:

**D5. Changing the abstract after the abstract deadline (items 7 and 8).** R3 assumes a
minor correction is allowed. I have not checked the ICAPS 2027 call on this. Item 7 needs
no change of the abstract if the body gets Nemotron's count.

> ANSWER:

**D6. Points that the reviews raise and that you have already decided.** I list them so the
record is complete. I am not reopening them.

- *RQ2 is measured under a message that asks for the call.* All three reviews rank this
  high. Your decision stands that RQ2 stands and that the model can still ignore the
  message. The paper says it in RQ2 and in Scope. The one addition all three converge on is
  a clause in the findings paragraph of the Introduction that the five-task shares show how
  often a model follows the request, and that the plain arm of IPC 2026 shows the choice
  without it (GPT: 17 of 260 against 260 of 260).
- *The thesis sentence reads as a truism* (R3 only: a tool helps only when it is called and
  its result is delivered). The narrative is yours and the advisors'. R3's suggestion is to
  keep it and put the measured sizes first, with the IPC 2026 result on the instances the
  planner solves (Sonnet 75 and 73 with tools against 85 without) ahead of plan simulation,
  because it depends on no notation, cap or window.
- *Name the host of the open-weight models* (R1). Not done: the gateway and its operator
  are never named in anything pushed or on Overleaf.
- *Report the clean 240 instances and the corrected parking grade as the headline* (R1,
  R2). Not done: the registered figures stay the record and the corrected figure stands
  beside them (items 3 and 18).
- *Add tables or figures for PlanBench and tokens in the body* (R1, R2, R3). You decided on
  2026-12-13 that the PlanBench table is in the supplement. With four pages to cut there is
  no room. The body must then carry in prose every PlanBench number that the abstract
  relies on (item 7).

> ANSWER (only if you want to reopen one):

---

## 6. Not recommended

No review asks for these before the deadline, and I agree:

- **The experiment in which the interface converts the simulator's output** (a new run).
  The Conclusion names it as the next experiment. That sentence should stay.
- **A plain arm on the five-task benchmark, a version with renamed domains, repeated
  sampling, thinking on for the Qwen models** (new runs).
- **A planner-only rerun at the competition's 30 minutes.** Item 5 removes the attack by
  wording. R3 suggests it for the long version.
- **Ranking or pooling the models, more tests, a correction across all 50 pairs.**
- **Dropping plan simulation or Nemotron, or shrinking "Scope of the Claims" first.** R3
  calls Scope the paper's main defence.

## 7. What the reviews say to protect

- The paired design on the same trials, with the counts of each step in Tables 3 and 4.
- The statistics over whole domains, with the dagger for differences that do not hold after
  the correction, and the refusal to pool or rank.
- The IPC 2026 block: the result on the instances the planner solves, the plan-length
  split for Haiku, and GPT's 17 against 260 calls.
- Table 5 and the paragraph on the direction of the errors (the 83.3% line).
- Scope of the Claims and the "post hoc" labels.
- Nemotron reported once and apart.

## 8. Order of work for the remaining time

The paper deadline is 2026-12-14, anywhere on Earth.

1. D1 and item 2 first. They are the two ways to lose the paper without review.
2. The text fixes that need no number: items 5, 7, 9, 10, 14, 15, 16, 18, 21.
3. The recounts you approve in D2, each with its generator and its block in `NUMBERS.md`,
   then their sentences (items 3, 4, 6, 12, 13).
4. Item 11 on everything that is uploaded.
5. Items 19, 20, 22, then the polish.

If a recount cannot be finished and checked in time, the fallback for item 3 is the count
the draft already has (29 to 44 right answers over the cap) with the no-tools counts beside
it, and the fallback for item 4 is to remove the causal sentence about conversion.

## 9. Where each quick count of this session came from

| Count | Source | Status |
|---|---|---|
| F1, first-state numeric differences | Stored tool-arm answers of GPT, Gemini, Sonnet and Haiku on simulate, compared with the simulator's own result in the same trial, with the grader's normaliser. My reader of the answers is rougher than the frozen one (it parsed 284, 30, 260 and 164 of 300 answers), so the counts are lower bounds. GPT's 41 equals the record's 41. Script: session scratchpad, not in the repository. | not in `NUMBERS.md` |
| F2, plan sent against plan of the item | Stored tool-arm rows on plan validation where the tool was called and the run-time grade is not right; the `plan` argument of the last validator call compared, action by action, with `domains/*/<domain>/<problem>_<label>.plan`. | not in `NUMBERS.md` |
| F3, simulate without the rule on length | `NUMBERS.md`, "Hosted simulate: how the answers end", columns "exact" and "all right, over cap". Sums only; no interval. | counts are in the record; the sums are mine |
| F4, the 3 instances | The planner-only list of the IPC 2026 manifest and the stored rows of the Sonnet arms. It reproduces the record's split of 99 and 3. | the split is in `NUMBERS.md`; the cause is not known |
| F5, planner settings | The solver server of the tool suite and the installed ENHSP wrapper, current checkout. | confirm against the pinned commit |
| F7, VAL on 238 files | `NUMBERS.md`, the VAL cross-check block. | confirm the file set |
