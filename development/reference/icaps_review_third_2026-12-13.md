# Independent ICAPS 2027 Main Track review and revision strategy

Paper: "When Do PDDL Tools Help LLMs on Planning Tasks?" (full draft of 2026-12-13, 14 pages: about 10 pages of text, 2 pages of full-width tables, 2 pages of references).

Files read: `results/paper-preview/main_full_draft_2026-12-13.pdf` (every page, all six tables, the reference list) and its `.tex` source (used to settle PDF oddities). Nothing else in the repository was read: no earlier review, no `development/` file, no `NUMBERS.md` or `STATUS.md`. The supplement was not attached, so every statement the paper delegates to it is unchecked.

Scales are the indicative ones of the reviewer skill. ICAPS 2027 does not publish its form, so a score here ranks severity and is no forecast of the real form.

---

# Part A. Review

## 1. Overall perception and verdict

- **ICAPS verdict:** **-1 (Weak Reject), close to borderline** | **Simulated AC recommendation:** Borderline, leaning reject as the draft stands | **Venue fit:** Borderline for the Main Track (an evaluation paper whose central finding is about the tool interface more than about planning; a careful LM4Plan paper as written).

- **Overall perception.** The paper runs ten LLMs twice on the same trials, with and without seven PDDL tools, and splits the outcome into three counted steps: the model calls a tool, the tool returns the right result, the model delivers that result. The execution is careful and unusually honest. Almost every number I recomputed from the tables matches the prose, the statistics respect the domain clustering, and post hoc analyses are labelled as such. The single biggest reason to accept is the paired design with a deterministic answer key and the per-step counts, and in particular the IPC 2026 result that Sonnet and Haiku deliver fewer valid plans with a planner than without on the very instances the planner solves. The single biggest reason to reject is construct validity. The headline negative result (the tools help no model on plan simulation) and most of the "delivery" losses are produced by choices the authors made: an output cap that grades complete and correct answers wrong, a 16,384-token window for the open-weight models, a simulator whose notation differs from the required answer, and PDDL passed only as text. The "choice" question is measured under a system message that tells the model to call the tool. And the thesis sentence, that a tool helps only when it is called and its result delivered, is close to a logical identity. A planning reviewer will read this as a well-run study of one agent harness, with thin consequences for planning.

## 2. Scorecard

| Criterion | Score | Brief justification |
| --- | --- | --- |
| **Overall evaluation** (-3 to +3) | **-1** | Weak Reject, near borderline. Text changes and re-analysis of stored logs can plausibly lift it to 0 or +1; no new model run is needed for that. |
| **Significance** (1-4) | 2/4 | A useful measurement for people who expose planners to assistants. The planning-side insight is thin, and the strongest negative result is tied to one interface. |
| **Soundness** (1-4) | 2/4 | The analysis layer is sound (paired arms, domain-cluster bootstrap, exact sign-flip test, Holm). The measurement layer is weaker: three known faults stay in headline numbers, the arms differ in more than tool access, and one grading pattern (first-state numeric mismatches) looks like a possible grader artifact. Would be 3 once the cap-free grade and the prompt facts are in the body. |
| **Novelty** (1-4) | 2/4 | Counting the call step and the delivery step separately for planning tools is new as far as I know. The method is standard tool-use evaluation applied to PDDL. |
| **Clarity** (1-4) | 3/4 | Plain and precise prose. Hurt by long runs of numbers with no result figure, table vocabulary that differs from the prose, and floats that land after the Conclusion. |
| **Reproducibility** (0-5) | 3/5 | Artifacts are promised. The main text lacks items the call asks for there (domain list, planner versions and configurations, hardware, model identifiers, query dates). The open-weight host does not state build or precision. |
| **Reviewer confidence** (1-5) | 4/5 | I know the planning and the LLM-planning literature. I could not see the supplement, and several model names and 2026 citations are past what I can verify. |
| **Ethical considerations** (1-5) | 1/5 | Not applicable. |

## 3. Summary of contributions

The paper asks whether an LLM that can call sound PDDL tools (two planners, three validators, a state simulator, a plan-saving tool, offered over MCP) delivers better final answers than the same LLM without them. Ten models (four frontier, six open-weight) answer 4,560 trials per arm on a five-task benchmark over 20 domains (domain checking, problem checking, plan validation, plan generation, plan simulation); plan generation is also tested on PlanBench (two domains, 600 instances each) and on the numeric track of IPC 2026 (260 instances, six models, three arms). Three questions are separated: RQ1 benefit (paired difference in delivered-right share), RQ2 choice (does the model call, and the right tool), RQ3 use (tool result right, final answer wrong). Main claims: tools help the checking tasks for the Qwen models and partly for frontier models; they help plan generation only for weak models that call the planner, and no frontier model even on IPC 2026; they help no model on plan simulation, where 27 to 50% of correct simulator results do not reach the frontier models' answers; and a trial with tools always uses more tokens.

## 4. Strengths

- **Paired design on identical trials with a deterministic key** (Setup, "The Arms"; Tables 3, 4). Each model is its own control, which removes most model-to-model confounds from RQ1.
- **The three-step accounting is in the tables, with counts** (Tables 3 and 4: "called", "alone", "tool right, answer wrong"). I could rebuild most prose numbers from these columns (see Section 6). This level of internal consistency is rare in a draft.
- **Statistics that respect the structure of the data** (Grading and Statistics). Resampling whole domains, an exact sign-flip test over the 20 domains, Holm per model, and a dagger for differences whose interval excludes zero but that do not survive the correction. The paper declines to count those, to pool, or to rank.
- **The IPC 2026 block is the strongest evidence for the thesis** (Table 6; RQ3 last paragraphs). On the 99 instances the planner solves, Sonnet delivers 75 and 73 plans with tools against 85 without, and Haiku 47 and 48 against 60. This is not explained by a ceiling and is not about a notation conversion. The plain against steered contrast for GPT (a planner call in 17 of 260 trials against 260 of 260) is a clean demonstration that calling depends on the system message.
- **Failure-mode depth where it matters** (Table 5; the error-direction paragraph of RQ1 with the 83.3% always-"valid" line; the no-call cost paragraph of RQ2). The paper explains mechanisms and does not stop at pass rates.
- **Candour** (Scope of the Claims; the parking `total-cost` gap; the IPC 2026 set with a solution in a comment; the late addition of the Qwen models on IPC 2026; post hoc labels on every analysis made after the results). This will buy goodwill and must stay.
- **Resource accounting** (Token Consumption): total tokens per trial, the shift from thinking to input, a cost example with a stated price ratio.
- **Nemotron handled once and apart**, with its rows kept in the tables. That keeps the nine-model findings clean without hiding the outlier.

## 5. Weaknesses, ranked by severity

### Major weaknesses (likely rejection drivers)

**M1. The plan-simulation headline rests on grading and interface choices of the authors' own making, and known faults stay in the headline numbers.**
- *Location:* Abstract ("On plan simulation the tools help no model ... 27-50% of those trials end in a wrong answer"); Models paragraph ("a frontier answer that is longer than the limit is graded wrong, whatever it contains"); RQ3 paragraph on reading all 300 answers; Table 5 column "over the cap"; the parking paragraph of Grading and Statistics.
- *Critique:* (a) For each frontier model, 29 to 44 of the 300 tool-arm answers "have every state right and are complete" and are wrong "by the rule on length only". That is 10 to 15 percentage points of the tool arm, the same size as the effects under discussion, and the largest group in Table 5 for all four frontier models (50 to 70 trials). The paper does not say whether the model was told the limit, and gives no grade with the length rule waived in either arm. (b) The reference plans reach 110 actions and the simulate cap is 6,144 tokens, so some reference answers may not fit under the cap at all. If so, the ceiling is below 100% in both arms, and the Introduction's statement that a fixed pipeline "would answer every item correctly" is false under the paper's own grading rule. (c) The parking `total-cost` gap moves differences by up to 4.3 points and the corrected grade is in the supplement only. (d) For the Qwen models, 139 to 163 of the 167 to 213 lost traces per model end at the cap or with no room in a 16,384-token window that the authors chose. The paper says "this finding is about the interface that we tested" several times, which is honest, but then the finding is about this harness.
- *Why ICAPS cares:* the paper's most distinctive claim is that a correct simulator does not help. A reviewer who sees that a third of the losses are correct answers rejected for length, and most of the rest are a context window, will conclude that the claim says little about models or tools.
- *Fix window:* before submission. The cap-free grade and the count of references that fit under the cap come from stored answers; no model call is needed.

**M2. A grading pattern in simulate suggests a possible grader or format artifact that is reported as model error.**
- *Location:* RQ3, "The first state differs from the reference in 12 answers for Gemini and in 41 to 74 for each of the other three, and in most of them only the numeric values differ"; Discussion, "the numeric values of the first state are converted wrongly".
- *Critique:* The first state is the initial state, whose numeric values are written in the problem file and returned again by the simulator. Three different frontier models getting only the numeric part of the first state "wrong" in 41 to 74 of 300 answers is more easily explained by an under-specified answer format for numeric fluents (the stated format "lists only the true ones", which says nothing for fluents), by literal formatting (`0` against `0.0`), or by reference traces that omit a fluent, as the parking case already does. The paper gives no example, no statement of how numeric values are normalised, and no figure for the arm without tools.
- *Why ICAPS cares:* numeric planning people will go straight to this. One confirmed reference gap of exactly this class exists; the paper must show that the remaining mismatches are real errors.
- *Fix window:* before submission; an audit of stored answers.

**M3. The arms differ in more than tool access, and RQ2 is measured under an instruction to call.**
- *Location:* Table 2; "The Arms"; RQ2; Scope paragraph 3; Introduction paragraph 2 (the motivation by general-purpose assistants where "the model decides whether to call a tool").
- *Critique:* (a) The system message without tools states the answer format ("end your response with the plan alone in a fenced code block"). The message with tools does not state it and adds a sentence that LLMs cannot do the task reliably. For plan simulation, where the format decides the grade, the body never says whether the tool arm was told the format. Haiku's 51 answers with "no readable trace" may come from this. (b) On PlanBench the tool message says calling the tools is "the only way" to solve the task; three Qwen models then almost never call and score 4.3 to 7.0 points lower on Blocksworld. That is an effect of the message, as the paper says, and it means the arm contrast is "tools plus a different message" throughout. (c) The motivation is spontaneous choice, but on the five-task benchmark the model is told to use the tool, so the "called" shares measure compliance. The paper says so in RQ2 and in Scope, yet the abstract, RQ2's title and the Introduction present it as choice. The only arm without the request (IPC 2026) shows GPT calling in 17 of 260 trials. (d) Choosing the right tool among seven is nearly trivial here: each task maps to one tool with a matching name. Only the classical-against-numeric planner choice is informative.
- *Why ICAPS cares:* uniform prompts across conditions are a basic fairness requirement, and a research question whose answer is set by the prompt is not answered.
- *Fix window:* text before submission (state the facts per task in the body, rename what RQ2 measures on the five-task benchmark). A plain arm on the five-task benchmark would be a new run and cannot be done by the deadline.

**M4. The contribution, as framed, is close to a truism, and its planning content is thin.**
- *Location:* Abstract sentence 4; Introduction findings paragraph; first sentence of the Conclusion.
- *Critique:* "A tool helps only when the model calls it and delivers its result" follows from how a tool call works. It is also not exactly what the data show: offering tools changes behaviour without a call (the PlanBench Blocksworld drops; Qwen3.6-35B and Qwen3.5-35B going from 7 to 16 and 18 right on Mystery Blocksworld with 3 and 2 planner calls in 1,200 trials, a change the text does not mark as established or not; frontier models thinking far less). The informative content is the measured size of each loss and where it sits. On the planning side: the five-task problems have a median plan length of 11.5, the domains are public and not renamed, domain and problem checking are mostly syntax checks whose answer key is the tool's own output, and the five valid plans of a problem are one plan. The call asks an evaluation paper for "a substantive contribution beyond applying established methods to additional problem instances".
- *Why ICAPS cares:* significance and main-track fit.
- *Fix window:* framing text before submission. The abstract can only change in minor ways after the abstract deadline, so the reframing has to happen in the Introduction, Discussion and Conclusion.

**M5. The planner reference point on IPC 2026 will be attacked.**
- *Location:* Introduction paragraph 3 ("the planner solves 99 of 260 instances within its time limit, fewer than three frontier models deliver without tools"); Tasks paragraph 4; Discussion paragraph 1 ("the planner is a limit as well"); Table 6 caption.
- *Critique:* One planner, called through Unified Planning with a 120-second limit and an 8 GB cap that is mentioned only in Scope, with no version or search configuration stated. IPC runs give 30 minutes. The frontier models get 49,152 answer tokens plus thinking, with no wall-clock figure. The sentence reads as "three LLMs beat the planner", which the setup cannot support. In addition, Table 6 shows a planner returning a valid plan to Sonnet in 102 trials of the steered arm, more than the 99 instances "the planner alone solves"; this is not explained. Plan quality is never reported, and model-written numeric plans on IPC 2026 are graded by the suite's own validator, whose agreement with VAL was checked only on the 1,000 plan-validation items.
- *Why ICAPS cares:* an unfair or under-specified planner baseline is the fastest way to lose a classical or numeric planning reviewer.
- *Fix window:* wording and configuration details before submission. A planner-only rerun at IPC limits would settle it but is not required if the claim is scoped.

**M6. The 8-page version does not exist yet, and one abstract claim has no support in the body.**
- *Location:* whole draft (about 12 pages before the references; Tables 4, 5, 6 float to pages 11 and 12, after the Conclusion); Abstract, "On PlanBench, four of the six open-weight models almost never call the planner".
- *Critique:* A paper with content other than references on page 9 is rejected without review. The body says "Three Qwen models almost never call the planner" (RQ2, Discussion) and gives no PlanBench call figure for the fourth model, presumably Nemotron. The PlanBench table is in the supplement only, yet PlanBench carries an abstract sentence and an established frontier gain. Model identifiers and run dates are also supplement-only.
- *Why ICAPS cares:* desk-rejection risk, and reviewers need not open the supplement.
- *Fix window:* before submission.

### Moderate weaknesses (rebuttal-critical)

**W1. A step is missing from the accounting: the right tool is called and does not return the right result.** Table 3 and Table 4 imply it but the text never counts it. GPT calls the plan validator in all 3,000 trials and the tool is right in 2,959; Haiku about 2,997 (99.9%) against 2,939; Qwen3.5-122B on problem checking 600 against 579. For Nemotron it is the main loss: the plan validator is called in 100.0% of 3,000 trials and returns the right result in 1,920, so 1,080 trials are lost before delivery, more than the 688 lost after. The paper's explanation for Nemotron ("keeps calling tools until the limit") covers the 688 and not the 1,080. Since the model must retype the PDDL into each call, wrong arguments are the natural suspect. Figure 1 labels this step "tool runs" as if nothing could go wrong there. *Fix window:* before submission, from stored logs.

**W2. IPC 2026 statistics ignore the clustering the paper insists on elsewhere, and the headline table keeps the leaked set.** Table 6 uses McNemar's test and a Wald interval over 260 instances as if independent, although they are 13 sets of 20. The paper's own text shows why this matters: Haiku's established drop disappears without one set, and Qwen3.5-35B's drop rests on one set. The set whose problem files carry a solution in a comment contaminates the arm without tools, yet it is inside every headline count of Table 6 and the clean counts are in the supplement. The text refers to "one set" three times (the solution comment; no planner call returns a valid plan; 13 of 14 memory stops) without saying whether these are the same set. *Fix window:* before submission; re-analysis and a table swap.

**W3. Single sample per trial at default temperature for the frontier models.** "Each trial is sampled once", and the three prompt versions are different stimuli, not repetitions. The call asks for several runs and a dispersion measure where randomness is involved. The spread across prompt versions is in the supplement only. *Fix window:* put the prompt-version spread in the body before submission; repeated sampling is a new run and can only be acknowledged.

**W4. The open-weight roster is one family plus one model that does not function in this setup.** Five Qwen models and Nemotron, which without tools returns 1 valid plan in 300 and sits at chance on plan validation (53.1%). Thinking is off and the window is 16,384 tokens by the authors' choice. "Five of the six open-weight models" generalises less than it sounds. On IPC 2026, 190 to 232 of the 260 Qwen answers without tools end at the cap, so the Qwen rows of Table 6 compare tools against a truncated baseline. *Fix window:* text; say why these settings were chosen.

**W5. "Correct-by-construction" is overclaimed for the answer key.** Table 1's caption and the Introduction call the tools correct, but the simulator omits `total-cost`, and "on domain and problem files VAL is more lenient than our validator", so some items the key calls invalid are accepted by the community's reference validator. How many is not in the body. Each domain has a single invalid version, "in most cases with an unbalanced parenthesis", so the invalid side of domain checking is 20 distinct items. *Fix window:* text; give the count of items on which VAL disagrees.

**W6. Internal inconsistencies between Discussion or Scope and Results.**
- Discussion paragraph 2 uses GPT on domain checking (76.4% to 99.2%) as evidence that the tools help "strong models too"; RQ1 marks that same difference with a dagger and says "we do not count them as established".
- Scope says the arm without tools is ahead "in 14 of the 50 pairs ... against 4 as run"; RQ1 says "for two models the arm without tools is ahead". The 4 can only be reached by adding Nemotron's two daggered rows, i.e. by the interval criterion and not the established one.
- "No comparison of tools against no tools reverses" is never defined.
*Fix window:* text.

**W7. Reproducibility items missing from the main text.** The 20 domains are never named and their selection is not described; "earlier collections, among them the numeric track of IPC 2023" has no citation; no Fast Downward or ENHSP version or search configuration; no hardware or operating system; the 8 GB memory limit appears only in Scope; exact model identifiers, the thinking settings actually sent ("provider's default thinking" but "up to 16,384" thinking tokens) and query dates are in the supplement; the three prompt versions are not described. *Fix window:* before submission, text only.

**W8. Related work gaps.** See Section 7.

**W9. Token and cost section.** Input tokens are re-counted on every request with no mention of prompt caching, which changes the money comparison for input-heavy trials. The token increase is partly a product of passing PDDL as text although the tools accept file paths. Most of the section is post hoc and its table is in the supplement. *Fix window:* text.

### Minor issues and presentation nits

- Table and prose vocabulary differ: `solve`, `simulate`, `no-tools`, `+tool`, "trace", "cap", "ten-turn", "gateway", "oracle", "trajectory" in tables and captions; "plan generation", "plan simulation", "sequence of states", "limit", "ten rounds", "API route" in the prose. "Each model is its own corpus" is jargon that appears in four captions.
- Table 6 uses "a / b" for plain / steered, while Tables 3 and 4 use "a / b" for count / denominator. "4 / 95" and "0 / 1" will be misread as fractions.
- Table 6 number formats are uneven (`-12.6`, `+9.9`, `-6.9` beside two-decimal values; p-values "1" and "0.41"), and it uses two decimals where Tables 3 and 4 use one.
- Signed zeros in Table 3: "-0.0" (Sonnet, plan validation) and "+0.0".
- Tables 3 and 4 are cramped (column separation 2pt and 1.5pt): "Sonnet 5.5" touches "validate_domain", "validate_problem" touches the first number, the header reads "called alone answer wrong (%)".
- Introduction: "fewer than three frontier models deliver without tools" is ambiguous; the Discussion's "fewer than each of the three" is clear.
- Tasks: "actions dropped, removed or repeated" (two words for one change, or a missing third kind); "Problem checking is balanced as well" directly after the sentence on the unbalanced domain checking.
- Gemini and the two Qwen3.6 models are not run on IPC 2026 and no reason is given.
- Reference list: "Chen, Z.; et al." and "Micheli, A.; et al." abbreviate the author list; the Corrêa entry carries a version note inside the reference.
- No result figure at all; every comparison is read from dense tables.
- The Introduction gives a frontier-only token range (2.1 to 9.7 times) that the body never states (the body gives 1.97 to 9.65 for nine models).

## 6. Number and table audit (with verdicts)

Recomputed from the counts shown. "Artifact" means the PDF reading misled and the source is fine. "Real" means the item is in the source.

| # | Item | Verdict |
| --- | --- | --- |
| 1 | Trial counts: 300 + 300 + 600 + 3,000 + 360 = 4,560; 300 of 360 valid domains = 83.3% | Consistent. |
| 2 | Every "paired difference" in Tables 3 and 4 against (+tool minus no-tools). Fourteen cells differ by 0.1 from the difference of the printed shares (e.g. GPT solve -0.3 against 99.3 - 99.7; Haiku problem checking +5.8 against 99.2 - 93.3; Sonnet simulate -7.3 against 49.3 - 56.7; Qwen3.6-35B simulate -10.3 against 24.3 - 34.7) | Not an error. Each matches the unrounded counts (e.g. 298/300 - 299/300 = -0.33). |
| 3 | "Tool right, answer wrong" percentages (100/298 = 33.6, 79/292 = 27.1, 143/287 = 49.8, 148/296 = 50.0, and all Table 4 rows) | Consistent. |
| 4 | Table 5 row sums equal "answer wrong" for all ten models, and match Tables 3 and 4 | Consistent. |
| 5 | RQ2 shares among trials with a call: GPT 293/300 = 97.7, Gemini 269/281 = 95.7, Haiku 231/278 = 83.1, Sonnet 286/291 = 98.3; Haiku's 47 misses; solve denominators 300, 281, 241, 287 rebuilt from "called" plus other-planner misses; Qwen range 86.4 to 94.7 | Consistent. |
| 6 | Extra calls: 11 to 36 (frontier) and 135 to 245 (Qwen) from "called" minus "alone"; Qwen3.6-35B 28 of 160 plus 9 of 72 = 37 wrong, 232 - 37 = 195, matching "195 of the 232" and 227 - 32 | Consistent. |
| 7 | Haiku extra calls on plan validation: text 127 of 3,000; table 99.9 - 95.6 = 4.3% = about 129 | Within rounding of the two printed shares. Not an error. |
| 8 | Table 6 percentages and differences (e.g. -16/260 = -6.15, -29/260 = -11.15, +40/260 = +15.38); Wald intervals and Holm p-values are mutually consistent (GPT plain: 10 against 10 discordant pairs, p = 1; steered: 11 against 7) | Consistent. |
| 9 | Table 6, "2.25 x 10-10" and "2.21 x 10-4" in the extracted text | Extraction artifact. Source has `2.25\times10^{-10}`; the PDF prints the exponent correctly. |
| 10 | Abstract: "four of the six open-weight models almost never call the planner" on PlanBench; body: "Three Qwen models almost never call the planner" | **Real, in source.** Abstract line: `On PlanBench, four of the six open-weight models almost never call the planner.` RQ2 line: `Three Qwen models almost never call the planner.` No PlanBench call count for a fourth model appears in the body. |
| 11 | Table 6, Sonnet steered: planner returned a valid plan in 102 trials; caption: "The planner alone solves 99 of the 260 instances" | **Real, in source** (`$85$ / $102$`), and the prose agrees with the table ("79 to 102 trials"), so it is no typo. It is an unexplained apparent contradiction. I cannot tell from the paper whether it is retries, timing at the limit or different arguments. |
| 12 | Table 6 columns "Planner plan valid" and "Not delivered" use "plain / steered" (e.g. `4 / 95`, `0 / 1`, `73 / 72`) while Tables 3 and 4 use "count / denominator" | **Real, in source**, as the caption states. A notation clash, not a wrong number. |
| 13 | Table 6 uneven formats: `[-12.6,\,+0.29]`, `[+3.18,\,+9.9]`, `[-6.9,\,+0.75]`, `$0.41$`, `$1$` | **Real, in source.** Polish. |
| 14 | Table 3 "-0.0" for Sonnet plan validation | **Real, in source** (`$-0.0$ {\scriptsize$[-1.1,\,+0.9]$}`). Polish. |
| 15 | GPT problem checking without tools: text "rejects 64 valid problems and accepts 3 invalid ones" = 67 errors; Table 3 gives 88.7% of 600 = 532 right = 68 wrong | **Real gap of one trial in source.** Probably one answer with no verdict; the text should say so or the count is off by one. Haiku's counts are likewise partial (31 rejections of 38 wrong on domain checking; 24 acceptances of 40 wrong on problem checking), which is selective reporting and no error. |
| 16 | Discussion uses GPT domain checking (76.4% to more than 99%) as evidence of help; Table 3 marks +22.8 with a dagger and RQ1 says it is not counted | **Real inconsistency in source** (Discussion: `Without tools GPT is right in 76.4\% of the trials on domain checking ... with tools both are right in more than 99\%`). |
| 17 | Scope: arm without tools ahead "in 14 of the 50 pairs ... against 4 as run"; RQ1: "For two models the arm without tools is ahead" | **Real inconsistency of criterion in source.** 4 = the two established simulate rows plus Nemotron's two daggered rows. |
| 18 | Nemotron plan validation: "called" 100.0%, tool right in 1,920 of 3,000 | Not an arithmetic error. **Real gap in the explanation**: 1,080 calls returned no right result and the text does not account for them (W1). |
| 19 | Simulate "+tool" share against (tool right minus answer wrong): exact for seven models; Gemini 216 against 213, Qwen3.6-35B 73 against 60, Qwen3.5-35B 72 against 59 | Not an error: right answers also occur in trials without a right tool result. Worth one clause, since 13 right answers among 41 and 43 such trials is a high rate. |
| 20 | Dagger placement and count: GPT domain checking, Gemini domain checking, Sonnet problem checking (Table 3); Nemotron problem checking and simulate (Table 4); Qwen3.5-397B steered (Table 6); prose names the same three for the frontier models | Consistent. The extracted text shows the dagger after the bracket; source uses `^{\dagger}`. No artifact of substance. |
| 21 | Model names (GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5, Qwen3.6-27B, Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B, Nemotron-3-Nano-30B) across abstract, Introduction, Tables 3 to 6 | Spelled the same everywhere in PDF and source. No misspelling, no swapped column, no raw LaTeX in any cell. |
| 22 | Table 2 "[citation]" | Intended mask, explained in the caption. It reads like a placeholder and signals a self-citation; see the anonymity note in Section 8. |
| 23 | Cramped cells in Tables 3 and 4 ("Sonnet 5.5validate_domain", "validate_problem98.3") | **Real layout issue** (`\tabcolsep` of 2pt and 1.5pt), visible in the rendered page, not an extraction effect. |
| 24 | Introduction "fewer than three frontier models deliver"; Tasks "dropped, removed or repeated"; "Problem checking is balanced as well" | **Real wording slips in source.** |
| 25 | Token section: 17 + 17 + 11 = 45; 38 + 6 + 1 = 45; 11 of 12 tool arms on IPC 2026 | Consistent. The underlying table is in the supplement and was not checked. |
| 26 | Abstract counts against tables: five of six open-weight models gain on the three checking tasks; two of four frontier models on problem checking (GPT, Haiku); three open-weight models on plan generation (Qwen3.5-122B, Qwen3.6-27B, Nemotron); 287 to 298 of 300; 27 to 50% | Consistent. The abstract omits Haiku's established gain on domain checking, which is a choice and no error. |

## 7. Related work

Positioning against the formalizer line, LLM-Modulo, the frontier-model evaluations and the tool-use benchmarks is fair and not a strawman. Gaps I am sure of:

- Valmeekam, Marquez, Sreedharan, Kambhampati, "On the Planning Abilities of Large Language Models: A Critical Investigation" (NeurIPS 2023). The standard citation for unaided LLM planning beside PlanBench.
- Silver et al., "Generalized Planning in PDDL Domains with Pretrained Large Language Models" (AAAI 2024), and Silver et al., "PDDL Planning with Pretrained Large Language Models" (NeurIPS 2022 workshop). Direct precedents for plan generation from PDDL input, which is the paper's main setting.
- Katz, Kokel, Srinivas, Sohrabi, "Thought of Search: Planning with Language Models Through the Lens of Efficiency" (NeurIPS 2024). The natural anchor for the cost argument.
- Oswald et al., "Large Language Models as Planning Domain Generators" (ICAPS 2024). Relevant to domain checking and to grading generated PDDL.
- Pallagani et al., "On the Prospects of Incorporating Large Language Models in Automated Planning and Scheduling" (ICAPS 2024). Survey; an ICAPS audience expects it.
- Taitler et al., "The 2023 International Planning Competition" (AI Magazine, 2024). The paper names the IPC 2023 numeric track and cites nothing for it.
- Wang et al., "Can Language Models Serve as Text-Based World Simulators?" (ACL 2024). Closest prior result on LLMs writing state sequences, which is the plan-simulation task.

Mark as **verify** (I believe they exist but am not sure of venue or details): Gestrin, Kuhlmann, Seipp, "NL2Plan" (2024); Tantakoun, Muise, Zhu, survey "LLMs as Planning Formalizers" (2025); Stein, Fišer, Hoffmann, Koller, "AutoPlanBench".

Cited entries I could not verify because they postdate what I know, so **verify** each against its record: Bonassi et al. 2026 (arXiv:2612.01395, a December 2026 identifier; confirm it resolves); Göbel et al. 2026 (arXiv:2603.06064); La Malfa et al. (arXiv:2512.09629, "Version 2, revised 8 May 2026"); the retitled version 2 of Corrêa, Pereira and Seipp (arXiv:2511.09378); Kapoor et al. as an ICLR 2026 paper. The remaining entries match works I know (Helmert 2006; Scala et al. 2016; Howey, Long, Fox 2004; Fox and Long 2003; McDermott et al. 1998; Valmeekam et al. 2023 and the TMLR o1 study; Stechly et al. ICLR 2025; Kambhampati et al. ICML 2024; Kokel et al. AAAI 2025; Liu et al. 2023; Guan et al. NeurIPS 2023; Hao et al. ICLR 2025; Huang and Zhang ACL 2025; Zuo et al. NAACL 2025; Schick et al. NeurIPS 2023; Patil et al. ICML 2025; Luo et al. 2025; Ross et al. NAACL 2025; Huang et al. ICLR 2024; Chen et al. ACL 2024; Tam et al. EMNLP 2024 Industry; Micheli et al. SoftwareX 2025; the MCP announcement). I did not check page ranges. No entry looks invented.

## 8. Policy, reproducibility and artifact audit

- **Double-blind.** The PDF shows "Anonymous submission", carries no author metadata, and no co-author note prints (the note macros are off). "[citation]" in Table 2 hides the arXiv identifier of a paper cited inside the system message; a reviewer will guess it is the authors' own, and the supplement's prompt archive must mask it the same way. The `.tex` source holds names in comments and macros; it must not be uploaded.
- **Length.** Not compliant yet: about 12 pages before references.
- **Self-contained body.** Supplement-only at present: the PlanBench table, model identifiers and dates, prompts of four of the five tasks, the corrected simulate grade, the IPC 2026 counts without the leaked set, the token table, the spread across prompt versions, the changes to the IPC 2026 analysis plan.
- **No artifacts attached.** What would raise the reproducibility score: per-trial result files with the final answer, the tool calls and the tool results; the grader; the reference traces; the 20 domains with provenance; the exact prompts per task and arm; the tool schemas as sent.
- **Pre-registration wording.** "All of these analyses were fixed in writing before the answers were read. For IPC 2026 the plan was changed three times." The second sentence weakens the first; a reviewer cannot inspect an anonymous registration, so the claim should be modest.

## 9. Questions for the authors

1. With the length rule waived in both arms, what are the plan-simulation shares and paired differences for the four frontier models? How many of the 100 reference traces fit under 6,144 tokens in the required notation, and was the model told the limit?
2. In the answers whose first state differs from the reference "only in the numeric values", what exactly differs? Give one example, state how the grader normalises numeric literals and absent fluents, and give the same count for the arm without tools.
3. For each task, does the system message of the tool arm state the answer format, as the message without tools does? What does the tool arm of plan simulation say?
4. Which ENHSP and Fast Downward versions and search configurations were used, and how many of the 260 IPC 2026 instances does the planner solve at the competition's limits? Why did a planner return a valid plan to Sonnet in 102 trials when it solves 99 instances alone?
5. In the trials where the right tool was called and did not return the right result (for example 1,080 of Nemotron's 3,000 plan-validation trials, 41 of GPT's), what went wrong: arguments, altered PDDL text, or tool errors?
6. On IPC 2026, is the set with a solution in a comment the same set on which no planner call succeeds and on which 13 memory stops occurred? What does Table 6 look like on the other 240 instances with a test that treats the 13 sets as clusters?

## 10. Pre-submission triage snapshot

- **P0:** produce the 8-page version; reconcile the abstract's "four of the six" with the body; report plan simulation with the length rule waived and say how many references fit under the cap; audit the first-state numeric mismatches; state per task what each arm's system message says about the answer format; put the domain list, planner versions and configurations, hardware, model identifiers and dates in the body; scope the planner sentence on IPC 2026; check the anonymity of the supplement.
- **P1:** count the "called, tool not right" step and correct the Nemotron explanation; make the 240-instance IPC 2026 counts the headline with a clustered test; explain 102 against 99; fix the three internal inconsistencies; put the prompt-version spread and the PlanBench numbers in the body; reframe the contribution as measured losses; add the related work.
- **P2:** table vocabulary, the Table 6 slash notation and number formats, signed zeros, cramped columns, wording slips, reference formatting.

---

# Part B. Revision strategy

Constraints taken as given: paper deadline 2026-12-14 (one day); the abstract deadline has passed, so the abstract may change only in minor ways (a correction or clarification that keeps topic and contribution); 8 pages plus references plus a supplement; trial logs are stored. I did not read `STATUS.md` or `NUMBERS.md` (by instruction), so some items below may already be decided or done; check each against the project record before acting. Any re-analysis below is post hoc and must be labelled so in the paper, as the draft already does for its other late analyses. Page costs are estimates.

Kinds of work: **(a)** text only; **(b)** re-analysis of stored trial logs, no model call; **(c)** a new model run.

## 1. Strategic diagnosis

The paper will not be rejected for sloppy numbers; it will be rejected, if it is, because a reviewer decides that its main negative result is a product of the harness and that RQ2 was answered by the prompt. Three moves change that reading, and none needs a model run: (1) show the plan-simulation result with the length rule waived and with the first-state mismatches audited, so that what remains is a loss the reader believes; (2) say plainly in the body what each arm was told, and name the five-task "called" shares as compliance with a request; (3) lead the argument with the IPC 2026 result on the planner-solvable instances, which survives every interface objection, and present the thesis as measured losses per step. Text plus log re-analysis is sufficient for a credible submission. The one day should go first to the 8-page cut and the abstract-to-body mismatch, because those are the only ways to lose the paper without review.

## 2. Revision decision matrix

| # | Root issue (review ref.) | Severity | Kind | Direction of the fix | Page impact |
| --- | --- | --- | --- | --- | --- |
| 1 | Draft is about 12 pages of content (M6) | P0 | (a) | Decide the body floats (Tables 3, 4, 6 and a slim Table 5 or its two key columns as prose) and move whole blocks to the supplement: the extra-calls passage of RQ2, most of Token Consumption beyond its two headline facts, the recount under smaller limits, the long reading of all 300 answers. Moving blocks is preferable to tightening sentences. | Target -4 pages |
| 2 | Abstract "four of the six" has no body support (M6, audit 10) | P0 | (a) | Either state in RQ2 the PlanBench planner-call count of the fourth model, or correct the abstract's count to match the body. Both are within "minor change". | +1 sentence |
| 3 | Length rule grades correct answers wrong; ceiling under the cap unknown (M1) | P0 | (b) | Regrade plan simulation with the length rule waived in both arms and report it beside the registered grade, together with the `total-cost` regrade, in one compact body table or two sentences. Count how many reference traces fit under the cap, and qualify the "fixed pipeline answers every item" sentence if some do not. Keep the registered grade as the headline and say which conclusions survive. | +0.15 page; pays for itself by shrinking the RQ3 prose |
| 4 | First-state numeric mismatches may be a grader or format artifact (M2) | P0 | (b) | Read a sample of these answers against the reference and the prompt's format statement. If they are artifacts, regrade and report both; if they are real, say in one sentence what the models do wrong and give one example in the supplement. Do not keep the causal sentence in the Discussion until this is known. | Neutral |
| 5 | Arms differ in the system message; format statement per arm unknown (M3a, M3b) | P0 | (a) | State in "The Arms", for all five tasks and for PlanBench, whether each arm's message gives the answer format and what else differs. If the tool arm of plan simulation was not told the format, say so and attach that caveat to Table 5's "no readable trace" column. | +3 to 4 sentences |
| 6 | RQ2 on the five-task benchmark measures compliance (M3c, M3d) | P0 | (a) | In the Introduction and RQ2, name the five-task "called" share as the share that follows a request to call, and move the weight of the "choice" claim to the plain arm of IPC 2026 and to PlanBench. Say once that picking among seven tools with matching names is easy by design and that the planner choice is the informative part. | Neutral |
| 7 | Main-text reproducibility items (W7) | P0 | (a) | One compact paragraph or a small table: the 20 domain names with sources, how the five problems per domain were chosen, Fast Downward and ENHSP versions and configurations, time and memory limits, hardware and OS, exact model identifiers, thinking settings as sent, query dates. Cite the IPC 2023 report. | +0.2 page |
| 8 | Planner reference point on IPC 2026 (M5) | P0 | (a) | Scope every "the planner solves 99" sentence to its configuration and 120-second limit, remove the comparison that reads as LLMs beating the planner or say outright that budgets are not matched, and give the planner configuration. | Neutral |
| 9 | Anonymity of the supplement and prompt archive (Sec. 8) | P0 | (a) | Mask the arXiv identifier in the prompt archive as in Table 2, strip names, paths and repository links from the benchmark files and tool names, and do not upload the `.tex`. | None |
| 10 | Missing step "called, tool not right" (W1, audit 18) | P1 | (b) | Count, per model and task, the trials that called the task's tool and got no right result, with the reason (bad arguments, altered PDDL, tool error). Report it in one sentence for the nine models and correct the Nemotron passage, whose stated cause does not cover its largest loss. | +2 sentences |
| 11 | IPC 2026: leaked set in the headline, clustering ignored, "one set" unclear (W2) | P1 | (b) | Make the 240-instance counts visible in Table 6 (or make them the headline with the 260 in the supplement), add a test that treats the 13 sets as clusters as the five-task analysis does, and name the set or sets behind the three "one set" remarks. The clean counts already exist per the draft, so most of this is assembly. | Neutral to +2 columns |
| 12 | 102 planner-valid trials against 99 solved (M5, audit 11) | P1 | (b) | Look up the three or more instances in the logs and add the one-clause reason to the Table 6 caption. | +1 clause |
| 13 | Discussion relies on a non-established difference; "4 as run" against "two models"; undefined "reverses" (W6) | P1 | (a) | Use an established example for "helps strong models too" (GPT on problem checking is one); apply one criterion for "ahead" everywhere and say which; define "reverses" in a clause. | Neutral |
| 14 | Framing reads as a truism (M4) | P1 | (a) | In the Introduction and Conclusion, present the contribution as the measured loss at each step and where it concentrates, and put the IPC 2026 planner-solvable result first among the findings. Note in one sentence that offering tools changes behaviour even without a call. The abstract stays as it is apart from item 2. | Neutral |
| 15 | Single sample at default temperature (W3) | P1 | (a) | Bring the spread across the three prompt versions into the body as the dispersion measure and state that no trial was repeated. The numbers exist in the supplement. | +2 sentences |
| 16 | PlanBench support is supplement-only (M6) | P1 | (a) | Keep every PlanBench number that the abstract or Conclusion relies on in the body prose; a body table is worth it only if the cut leaves room. | Neutral |
| 17 | Answer key called correct by construction (W5) | P1 | (a) | Replace "correct-by-construction" in Table 1's caption with what is true (the key is the suite's output), and give the count of domain and problem items on which VAL disagrees. | Neutral |
| 18 | Related work (W8) | P1 | (a) | Add the seven sure citations where they attach to an existing sentence; verify the five post-2025 entries against their records before submission. | References are free |
| 19 | Open-weight settings look arbitrary (W4) | P1 | (a) | Say in one sentence why thinking is off and why the window is 16,384 tokens, and state that the Qwen rows of Table 6 compare against a baseline cut off at the cap. | +1 to 2 sentences |
| 20 | Table 6 notation and formats; table vocabulary (minor) | P2 | (a) | Give "plain" and "steered" their own sub-columns or write "4, 95"; align decimals; use the prose's task names in table rows or define the short names once in Table 1. | Neutral |
| 21 | Signed zeros, cramped columns, wording slips, reference formatting, the off-by-one in GPT's problem-checking errors (minor, audit 13 to 15, 23, 24) | P2 | (a) | Mechanical fixes. Tables are generated, so fix them in the generator and not by hand. | None |
| 22 | Token section and caching (W9) | P2 | (a) | One clause that input is counted without cache discounts and that passing PDDL as text, not as a path, raises the input. | +1 clause |

## 3. Prioritized execution plan

**Track A. Zero-compute, do first (items 1, 2, 5, 6, 7, 8, 9, 13).** The 8-page cut decides what every other item may cost, so fix the float list first: Tables 3 and 4 are the paper's spine and Table 6 carries the strongest evidence. Table 1 can become two sentences. Table 2 should stay, since it is the disclosure that answers M3. Then the abstract-to-body mismatch, the arms paragraph, the reproducibility paragraph and the planner wording. These are all sentence-level and can be done in hours.

**Track B. Re-analysis of stored logs (items 3, 4, 10, 11, 12).** Order by risk to the paper: item 4 first (if the first-state mismatches are artifacts, a headline number changes), then item 3, then 11, 10, 12. Each is a count over stored answers. Each result is post hoc and must be labelled so. If item 3 or 4 cannot be finished and checked by the deadline, the fallback is honest scoping: state the number of answers that are right and over the limit beside the headline figure (the draft already has 29 to 44), and remove the causal sentence about numeric conversion.

**Track C. New runs.** None is recommended before this deadline. See Section 5 for the ones a reviewer may ask for and why they should not be attempted now.

**Track D. Conscious deferrals with a sentence of inoculation.** No renamed-domain version (already in Scope; keep it). No repeated sampling (item 15 covers it). One tool suite and one interface (already in Scope). The pass-through interface as the next experiment (already in the Conclusion; keep that sentence, it turns M1 from a flaw into a stated limit).

## 4. Structural proposals (direction only)

- **Plan-simulation evidence block.** One small table or two sentences that give, per frontier model and arm, the registered share, the share with the length rule waived, and the share with `total-cost` ignored, followed by one sentence on which conclusions hold under all three. Numbers to be filled from the re-analysis: [INSERT SHARES]. This replaces part of the long paragraph that reads all 300 answers.
- **Arms disclosure.** A five-row, three-column layout (task; what the message without tools states; what the message with tools states) either as a compact table in the supplement with a two-sentence summary in the body, or as body sentences if there is no room. The body summary must contain the fact about the answer format for plan simulation.
- **Step accounting.** If item 10 is done, the path of Figure 1 gains a fourth counted step between "tool call" and "tool result". The figure itself need not change; one sentence in RQ3 with the counts [INSERT COUNTS] is enough.
- **Order of findings.** In the Introduction's findings paragraph and in the Conclusion, the IPC 2026 result on planner-solvable instances moves ahead of plan simulation, since it does not depend on the notation, on the 6,144-token limit, or on the open-weight window.
- **Table 6.** Columns for the 240-instance counts if they fit; "plain" and "steered" as labelled sub-columns in the last two column groups.

## 5. Items I consider not worth doing, or wrong for this paper

- **Running the pass-through interface now (c).** It is the right next experiment and the draft says so. Run in one day it would be unregistered, unchecked, and would change the paper's story at the last minute. Leave it as stated future work.
- **A plain-message arm on the five-task benchmark (c).** It would answer M3c properly, but it is a full rerun of ten models. Scoping RQ2 as compliance and leaning on the IPC 2026 plain arm is the honest fix that is available.
- **A renamed-domain rerun for contamination (c).** Mystery Blocksworld gives partial cover for plan generation and the Scope section already states the limit. Not feasible and not decisive for the claims as scoped.
- **Repeated sampling of every trial (c).** Costly, and the paired design with 20 domains and three prompt versions already gives a dispersion measure. Report that and move on.
- **A planner-only rerun at IPC time limits** (a new run with no model call, so it fits none of the three kinds cleanly; closest to (c)). Useful and cheap in principle, but it would need the 161 unsolved instances at 30 minutes each and a check of the result by tomorrow. Scoping the sentence (item 8) removes the attack without it. Worth doing afterwards for the long version.
- **Ranking or pooling the models because a reviewer asks for a leaderboard.** The refusal is methodologically right given the different settings; keep it.
- **Adding more significance tests or a global correction across all 50 model-task pairs.** The call does not ask for tests on fixed benchmark sets, and the per-model family is defensible. The only statistical change worth making is the clustered analysis on IPC 2026 (item 11), because there the paper contradicts its own stated principle.
- **Dropping plan simulation because it is "interface-specific".** That would remove the most distinctive result. Keep it, show it under the alternative grades, and scope it.
- **Dropping Nemotron.** The separate short passage is the right treatment. It only needs the corrected explanation (item 10).
- **Shortening or removing "Scope of the Claims" to save space.** It is the paper's main defence against M1 to M5. Compress other sections first; if it must shrink, keep the disclosures on the system message, the cap, the window, the leaked IPC set and the post hoc analyses.
- **A formal preliminaries section with STRIPS and numeric-planning definitions.** A purist may ask for it. In an 8-page evaluation paper two sentences naming the PDDL fragments of the 20 domains are enough.
- **Adding result figures now.** A figure of the paired differences would help readability, but with one day left and 4 pages to cut it competes with content. For the long version, yes.

## 6. Re-verification checklist

1. Every count in the abstract has a sentence or a table cell in the 8-page body that supports it (PlanBench included), and page 9 holds references only.
2. Plan simulation is reported under the registered grade and under the grade with the length rule waived, and the sentence on first-state numeric values matches what the audit found.
3. The body states what each arm's system message says about the answer format, and RQ2 calls the five-task "called" share what it is.
4. Every "the planner solves 99" sentence carries its configuration and limit, and the 102-against-99 case is explained.
5. Domain list, planner versions and configurations, hardware, model identifiers, thinking settings and query dates are in the main text; the five post-2025 references resolve; the supplement and prompt archive are anonymous.

---

# Part C. What I could not check

- The supplement: prompts of the other tasks and benchmarks, the PlanBench table, model identifiers and dates, the token table, the recount under smaller limits, the corrected simulate grade, the IPC 2026 counts without the leaked set, the list of changes to the IPC 2026 analysis plan.
- Whether the reference traces fit under the 6,144-token limit, and whether the first-state numeric mismatches are grader artifacts. Both need the stored answers.
- Any number against the trial logs or the project's frozen-values record. I checked internal consistency only (abstract, prose, tables against each other).
- The model names and the 2026-dated citations, which are later than what I can confirm from memory. I did not run the reference checker.
- The ICAPS 2027 call itself. Policy statements are taken from the reviewer skill's summary (checked there on 2026-12-10).
- Page-fit of an 8-page version, which does not exist yet.
