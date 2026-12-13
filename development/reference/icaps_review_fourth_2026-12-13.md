# ICAPS 2027 main-track review, fourth read (cold), 2026-12-13

Reviewed: `main_8page.pdf` (10 pages), `main_8page.tex`, `supplement.pdf` (39 pages, Tables S1 to S46), `supplement.tex`.
Method: the `icaps-reviewer` skill, full-paper mode. Read cold: no earlier review, no notes, no `NUMBERS.md`.
Every number below was checked in the tex sources, not in the PDF text. Line numbers are those of `main_8page.tex` (written "main l.N") and `supplement.tex` ("supp l.N").
Limits of this review: I made no network calls, so I could not verify any reference. I could not open the supplementary data archive (benchmark files, trial records), only the supplement PDF.

---

## 1. Verdict

- **Overall: -1 (Weak Reject).** Confidence: 4 of 5. Simulated AC recommendation: Reject as compiled (page limit); Borderline once the length is fixed. Venue fit: borderline for the main track.
- **Justification in two sentences.** The study is large, paired, carefully analysed and unusually honest, but its most striking result (the tools do not help plan simulation, and 27 to 50% of correct simulator results are lost) rests mostly on three choices of the harness itself: a length rule that the model is never told about, one prompt version that does not ask for the numeric values the grader requires, and a simulator output that the model must retype. What is left after that is close to what a reader expects (a tool helps if it is called and its result is copied), and the PDF as compiled has about one column of content on page 9, which the call says is rejected without review.

A reviewer who works on LLMs for planning could give +1 for the decomposition and the disclosure. A classical-planning reviewer could give -2 ("truism, measured on the authors' own interface"). I expect the scores to spread between -2 and +1.

## 2. Scorecard (indicative scales)

| Criterion | Score | Reason |
| --- | --- | --- |
| Overall | -1 | See above. 0 is reachable today with wording and length fixes. |
| Significance | 2/4 | The call / choice / delivery split is useful. The headline finding is near a truism, and the simulation result is about one interface. |
| Soundness | 2/4 | Statistics are careful (domain-clustered bootstrap, exact tests, Holm). The design has confounds: the tool arm also tells the model to use the tool, the length rule, the answer key that is the tool itself. |
| Novelty | 2/4 | Measuring delivery separately from calling is new for PDDL tools. No new method. |
| Clarity | 3/4 | Plain and precise. Dense with counts; Table 2 is unreadable at its printed size. |
| Reproducibility | 3/5 | Prompts, identifiers and dates are in the supplement. Hardware is missing, the gateway and host are unnamed, the weights' build is unknown, one sample per trial. |
| Reviewer confidence | 4/5 | I checked the tables against the text. I did not see the data archive. |
| Ethics | 1/5 | Not applicable. |

## 3. Summary of contributions

The paper asks whether an LLM that can call sound PDDL tools (two planners, three validators, a state simulator, over MCP) delivers better final answers than the same LLM without them. Ten models (four frontier, five Qwen, one Nemotron) answer the same 4,560 trials per arm on five tasks over 20 domains, plus PlanBench (two domains, 600 instances each) and the numeric track of IPC 2026 (260 instances, six models, three arms). The analysis separates three steps: whether the tools improve the delivered answer (RQ1), whether the model calls the right tool (RQ2), and whether a correct tool result reaches the final answer (RQ3). The claims are that the tools help the checking tasks and plan generation for weaker models, do not help frontier models on plan generation even on IPC 2026, do not help any model on plan simulation, and cost 2 to 10 times the tokens. The paper attributes lost results to the length of what the model must write out.

## 4. Strengths

- **Paired design with the right unit of analysis.** Same trials in both arms, intervals from a bootstrap over the 20 domains, exact sign-flip test over domains, Holm per model (Grading and Statistics, main l.158). On IPC 2026 the unit and the test are stated (main l.160). This meets what the call asks.
- **Disclosure is far above the norm.** Every post hoc count is marked as such. The paper reports its own faults: the parking cost counter (main l.164), the length rule regraded (main l.278), the prompt version without numeric values (main l.342), the IPC set with a solution in a comment (Table 2 caption), the three changes of the IPC plan (supp l.461 to 471).
- **Independent check of the answer key.** VAL agrees on all 1,000 plans, and the paper says where VAL is more lenient (main l.136; Tables S18, S19).
- **A real diagnosis of the simulation failures.** Tables S26, S31 and S32 show how each lost sequence ended and what differs in the first state. Few LLM-planning papers go this far.
- **A current, hard benchmark.** IPC 2026 numeric, with the planner-alone baseline stated (99 of 260 in 120 s) and the planner inputs audited (Tables S43, S44).
- **Token accounting** for every model, task and arm, with input, thinking and answer separated (Tables S34 to S37, S41).
- **The supplement matches the paper.** I checked about 150 numbers of the paper against the supplement tables and found no wrong number in Table 1 or Table 2. The inconsistencies in Section 8 are about promises, wording and two counts that differ by one.

## 5. Main rejection risks, ranked

### Fatal or major

**R1. Content on page 9: rejected without review.**
- Place: page 9 of the PDF holds Table 2 and the whole Conclusion before the references start. Measured from the PDF: Table 2 with its caption takes about 174 pt across both columns, and the Conclusion about 245 pt of the left column, of a 650 pt column. That is about 0.95 of a column of content beyond page 8.
- Why it matters: the call rejects without review a long paper with anything other than references (and an ethics statement) on page 9.
- Fix window: today, and before anything else. See F1.

**R2. The headline simulation result is mostly produced by the harness.**
- Place: Abstract, "yet 27--50\% of those trials end in a wrong answer" (main l.89); RQ3 (main l.272 to 282); Conclusion, "the tools help no model, because the sequence of states ... is long" (main l.347).
- Critique. Three choices of the authors account for most of the lost sequences of the stronger models, by the paper's own supplement:
  1. *The length rule.* A frontier answer over 6,144 tokens is graded wrong "whatever it contains" (main l.146). The prompts in Tables S9 and S10 do not tell the model about any limit, and the answers are not cut at that length (S26 separates "over the cap" from "cap or no room"). With the rule waived the lost share falls to 18.8% (GPT), 14.7% (Gemini), 40.1% (Haiku) and 38.2% (Sonnet) (main l.278, Table S28). The abstract gives only the figures under the rule.
  2. *The second prompt version.* It does not ask for numeric values and shows `"numeric": {}` in its example (Table S10), yet the grader requires them. All 30 of GPT's answers with tools that leave numeric values out, and all 11 of Gemini's, were given under this version (Table S32).
  3. *The parking counter.* The reference lacks a value that a correct answer contains (main l.164).
  For GPT with tools, 102 answers are not right: 44 are right in every state and only over the length rule, 30 leave the numeric part out under version 2, 11 add the parking counter, 15 hold no readable sequence, and 2 fail elsewhere (Tables S31, S32). So 85 of 102 fall under the three artifacts. On the two prompt versions that name the numeric part, with the length rule waived, GPT is right in 177 of 200 trials with tools and 178 without, and Gemini in 172 against 159 (Table S33).
- What survives: no model is shown to gain from the simulator, and Haiku and Sonnet lose many sequences under any grade (40.1% and 38.2%). That is a weaker and different statement from the one in the abstract.
- Why ICAPS cares: the skill's rule is that a counterintuitive headline needs a mechanism. Here the mechanism is largely the grading. A reviewer who opens Tables S28, S31 to S33 will conclude that the abstract overstates.
- Fix window: wording today (F2, F6). The clean test (an interface that returns the answer format) needs a new run, which the paper says it did not do (main l.349).

**R3. The main finding reads as a truism, and three of five tasks are graded by the tool that is being offered.**
- Place: Abstract, "a tool helps only when the model calls it and delivers its result in the final answer" (main l.89); Setup, "The answer key is the output of the tools" (main l.136); Intro, "would answer every item correctly" (main l.98).
- Critique. On domain checking, problem checking and plan validation, the right answer is defined as the validator's verdict. The gain with tools then measures only whether the model calls the validator and repeats its word, which the paper says itself (main l.136). Half of the invalid domains (10 of 20) and 44 of 100 invalid problems are invalid only under the authors' reading, which VAL does not share (main l.136). The no-tools errors of the frontier models are mostly valid domains that they reject (GPT: 81 of 300, main l.177), and the paper does not say why GPT rejects them. If GPT objects to something real (for example an undeclared requirement), the key is strict about parentheses and lenient elsewhere.
- Why ICAPS cares: "the tool agrees with itself" is not evidence that the tool helps. A planning reviewer will ask what was learned beyond call rate and copy rate.
- Fix window: wording today (state plainly that RQ1 on the three checking tasks is a measure of calling and copying; give the reason for GPT's 81 rejections from a sample of the stored answers). A second, independent key is not possible today.

**R4. The tool arm changes two things at once, and RQ2 is answered only under an instruction that names the tool.**
- Place: The Arms, "tells the model to use the available tool" (main l.152); the messages in Table S9 ("LLMs cannot reliably generate correct plans from training alone ... Use the available planner tool"); RQ2 (main l.244, l.258).
- Critique. The arm with tools differs from the arm without tools in the tool list and in a system message that (a) tells the model it is unreliable, (b) tells it to use a tool, and (c) names the kind of tool to use. So "a model that calls a tool almost always picks the right one" (main l.104) is measured after the prompt has said which tool to pick. The frontier models think far less in this arm (0.03 to 0.51 times, main l.296), which may be the message and not the tools. The only arm without the instruction is on IPC 2026, where GPT calls a planner in 17 of 260 trials (main l.256). The abstract and the introduction say only that the tools are "offered".
- Why ICAPS cares: experimental uniformity. The paper's motivation is the unscripted assistant (main l.96), and the main benchmark does not test that setting.
- Fix window: wording today (F3). A plain arm on the five-task benchmark is a new run.

**R5. Venue fit and significance for the main track.**
- Place: whole paper; Scope, "The domains are public and appear under their own names" (main l.338).
- Critique. The problems of the main benchmark are small (median plan 11.5 actions), public and not renamed, and frontier models solve 98 to 99.7% of them unaided. The planning content is thin: no new planning method, and the planner is used in one default configuration with a 120 s limit. On IPC 2026 that configuration solves 99 of 260 instances while GPT delivers 238 without tools, a surprising claim that the paper leaves as a side remark ("the planner is a limit as well", main l.329) with unmatched budgets (main l.344). A reviewer can say that the IPC result shows a weak tool, not that tools do not help.
- Why ICAPS cares: the call asks an empirical paper for a contribution beyond applying known methods to more instances. The risk is "better suited for the LM4Plan workshop".
- Fix window: framing only. Lead with what is new (delivery measured apart from calling, on the delivered answer) and state the IPC planner comparison as a limit in the abstract's own sentence.

### Moderate (a reviewer will raise them; an answer is possible in the response)

**R6. One sample per trial, at the providers' default temperature.**
- Place: Models, "Each trial is sampled once" (main l.146); Scope (main l.340).
- Critique. The call asks for results over several runs with a measure of spread when a method is random. The three prompt versions are a partial substitute, and their spread on plan simulation with tools is 16 to 23 points for the frontier models (Table S7), larger than every tools-minus-no-tools difference on that task.
- Fix window: wording (say that the spread over versions is the only measure of variation and give its size in the main text). New samples are a new run.

**R7. The open-weight results with tools are shaped by a 16,384-token window and an 8,192-token cap.**
- Place: Models (main l.146); RQ3, "Their window is the limit here" (main l.286); Scope, "190 to 232 of their 260 answers end at the cap" (main l.344).
- Critique. Each tool call must repeat the PDDL, so the window fills. On plan simulation 139 to 163 of each Qwen model's lost sequences end at the cap or with no room (Table S26). On IPC 2026 the no-tools arm of the Qwen models is cut by the cap, so the one established IPC gain in RQ1 (Qwen3.5-122B, 5 to 45 plans, main l.181) is a gain against a censored arm. RQ1 does not say so; only the Scope does.
- Fix window: wording today (F22).

**R8. "Length decides" is stated as a cause but rests on three tasks and post hoc cuts.**
- Place: Discussion, "What decides whether a tool's result reaches the answer is its length" (main l.333).
- Critique. Length is confounded with the task and with the conversion step (only the simulator's output must be rewritten). The within-task evidence is the IPC split at 50 and 150 steps, chosen after the results (main l.288), and it is strong for Haiku only (7 of 35) and weak for Sonnet (25 of 37 against 32). GPT loses 0 of 4 and 1 of 95 planner plans on the same long plans.
- Fix window: wording today (F10).

**R9. "Room to improve" on IPC 2026 is overstated for Sonnet.**
- Place: Abstract, "leave two frontier models room to improve" (main l.89); Discussion, "so both have room to gain" (main l.331).
- Critique. The room that the planner can fill is the set of instances that the planner solves and the model does not. By the paper's own counts (main l.288), Sonnet already delivers 85 of the 99 planner-solvable instances without tools, so the planner can add at most 14 instances (5.4 points; a few more with the three in-trial solves). The Wald interval of Sonnet's difference has a half-width of about 6.4 points (Table 2). The run could hardly have established the largest gain that was possible. For Haiku the room is real (39 instances, 15 points), and its drop is the finding.
- Fix window: wording today (F9).

**R10. PlanBench: the claim about calling may be induced by the prompt, and one contrary result is left out of the body.**
- Place: RQ1, "What the tools add follows the calling" (main l.183); Abstract, "four of the six open-weight models almost never call the planner" (main l.89).
- Critique. The PlanBench tool-arm message tells the model to use tools and also says "The very first characters of your answer must be [PLAN]" (Table S9 caption). A literal model can read the second instruction as forbidding a call. Nemotron's median output with tools is 6 tokens (Table S42), which looks like a serving or template fault, not a choice. Also, Qwen3.6-35B and Qwen3.5-35B gain on Mystery Blocksworld (7 to 16 and 7 to 18 of 600; Holm p 0.045 and 0.002; Table S20, supp l.914) while calling the planner in 0 and 2 trials. The body reports their Blocksworld drops and not these gains.
- Fix window: wording today (F12).

**R11. Reproducibility items that the call expects in the main paper.**
- Place: Models (main l.146 to 148).
- Critique. The main text has no model identifiers, no dates, no temperature value, no top-p, no hardware and no operating system. The supplement has identifiers and dates (Table S6) and prints "[To be added]" for the hardware. The gateway and the host are unnamed, and the host's weights are of unknown build (main l.340). No reason is given for dropping Gemini from IPC 2026 (only supp l.467 mentions it).
- Fix window: today (F4, F23).

### Minor

- The frontier and open-weight groups "are not compared" (main l.146), yet the abstract and RQ1 set them side by side in every sentence. A reader will compare.
- "People increasingly reach planners and validators through general-purpose assistants" (main l.96) has no citation.
- Table 2 mixes a Wald interval with an exact McNemar p value, so the two can disagree (the dagger row). A score or exact interval would not.
- "All of these analyses were fixed in writing before the answers were read" (main l.162) cannot be checked: the supplement does not hold the written plan for the five-task benchmark.
- RQ3 reports many IPC counts with no table anywhere: the plan-length split (main l.286), "a plan shorter than the planner's", "41 to 81 of the 260 trials", "75 and 73 ... against 85" (main l.288), "190 to 232" (main l.344).
- The Arms paragraph: "With tools, it says" (main l.152). The "it" follows a sentence about the user message but means the system message.

## 6. Supplement audit

What the paper says the supplement gives, and what is there:

| Promise in the paper | In the supplement? |
| --- | --- |
| The changes that make items invalid; VAL on domain and problem files (main l.136) | Yes: Tables S2 to S4, supp l.166 to 172 |
| Spread across the three prompt versions (main l.146) | Yes: Tables S7, S8 |
| Identifiers and dates (main l.148) | Yes: Table S6 |
| Names and sources of the 20 domains (main l.148) | Partly: source (a), ten domains, is "[To be added]" (supp l.211) |
| Versions of the planners (main l.148) | Partly: Unified Planning 1.3.0, up-fast-downward 0.5.2, up-enhsp 0.1.0 (supp l.256); not the releases of Fast Downward and ENHSP themselves |
| Hardware (main l.148) | No: "[To be added]" (supp l.262) |
| Tool descriptions (main l.148) | Not in the PDF. I could not check the archive. |
| Messages as sent (main l.152) | Yes: Tables S9, S10, with an arXiv identifier replaced by "[citation]" |
| The three changes of the IPC plan (main l.162) | Yes: supp l.461 to 471 |
| Both grades for the parking counter (main l.164) | Yes: Tables S11, S12 |
| Interval of every figure (main l.171) | Shares and differences yes (S13, S14). The "alone" and "lost" columns have no interval there. |
| Verdict directions, VAL splits, PlanBench table, RQ2 counts, lost sequences, waived rule, first-state reading, tokens, money, recount | Yes: Tables S17 to S42 |
| "All counts" without the IPC set with a solution (main l.344) | Partly: Table S45 has dashes for the three Qwen models, and the "not delivered" column is "[To be added]" (supp l.2175) |
| Qwen3.5-35B's set and the memory limit (main l.344) | Yes: Table S46, supp l.2209 |

Other findings:
- The supplement PDF prints three "[To be added: ...]" placeholders (supp l.211, l.262, l.2175). The skill asks to flag placeholders explicitly: a reviewer who sees them will think the submission is unfinished.
- The benchmark has items that may have no right answer under the paper's own rule: for 15 problems no stored answer is right while exact answers exist over the cap, and for 6 more no stored answer is exact (Tables S29, S30). Reference sequences reach 112 states.
- Instance leak in IPC 2026: one set has the solution in a comment of each problem file. The authors found it and report the counts without it. Good.
- The release 0.1.5 validator rejects a valid plan that uses the capital letters of an object's declaration, in two domains (supp l.258). The answers were not regraded. The main paper does not mention it. It needs one sentence in Setup or Scope.

## 7. Fixable today

No new runs are needed for any item below.

**F1. Length (R1).** Place: pages 8 to 9. Wrong: about 0.95 column of content on page 9. Fix: cut one column. The least costly places, in my reading: (a) the IPC paragraph of Scope (main l.344) is about a third of a column and most of it is already in the Table 2 caption and the supplement; (b) the second and third paragraphs of the Discussion (main l.331 to 333) repeat counts from RQ3; (c) the direction-of-errors paragraph of RQ1 (main l.177) can be three sentences with a pointer to S17 to S19; (d) the first paragraph of the Conclusion restates the abstract. Table 2 must then also come forward, near RQ1.

**F2. Abstract, the simulation sentence (R2).** Place: main l.89. Wrong: it gives only the figure under the length rule. Fix, for example: "For the frontier models the simulator returns the correct state sequence in 287--298 of 300 trials. Under our limit on answer length, 27--50\% of those trials end in a wrong answer, and 15--40\% when the limit is waived." Make the same change where 27.1 to 50.0% is repeated (main l.276, l.333).

**F3. Say that the tool arm instructs the model (R4).** Place: Abstract and Introduction (main l.89, l.102). Wrong: "with the PDDL planning tools offered" hides the instruction. Fix: "once with the tools offered and a system message that tells the model to use them". In RQ2 (main l.244) add: "The system message names the kind of tool, so this share measures how well the model follows it."

**F4. Remove or fill the three placeholders.** Place: supp l.211, l.262, l.2175. Fix: write the source of the ten domains and the machine, or delete the items and change the paper's sentence (main l.148) to promise only what is there. For supp l.2175, delete the placeholder and change "The supplement gives all counts without it" (main l.344) to "The supplement gives the delivered plans and the differences without it."

**F5. The quoted sentence that is not in the paper.** Place: supp l.221. Wrong: it quotes "...and the commits of the tool suite and the harness", which the 8-page paper does not say, and the supplement then prints no commits (supp l.254). Fix: quote the sentence of main l.148.

**F6. State the length rule fully in Setup (R2).** Place: main l.146. Wrong: the reader cannot tell that the model is not told the limit and is not stopped at it. Fix: add "The model is not told the limit, and a frontier answer is not cut at it."

**F7. Plan validation repeats one valid plan.** Place: Tasks, "five valid and five broken plans per problem" (main l.134). Wrong: it reads as five different valid plans; the Scope and supp l.164 say they are the same plan (in 99 of 100 problems). Fix: "the valid plan shown five times and five different broken plans per problem".

**F8. The memory limit sentence.** Place: Scope (main l.344), inside the passage on the Qwen models. Wrong: it reads as if the 14 stopped calls concern Qwen3.5-35B. Supp l.2209: all 14 were in the frontier runs, none in the Qwen runs. Fix: move the clause to the general IPC limits and add "in the runs of the frontier models".

**F9. "Room to gain" on IPC (R9).** Place: main l.89, l.104, l.181, l.331, l.347. Fix: give the room that the planner can fill. For example in the Discussion: "Of the 99 instances that the planner solves, Sonnet already delivers 85 without tools and Haiku 60, so the planner could add at most 14 and 39. Neither model delivers more with tools." In the abstract, "that leave Haiku clear room to improve" is the safe claim.

**F10. Soften the causal sentence on length (R8).** Place: main l.333. Fix: "In our data a result is delivered less often the longer it is. Length is tied to the task here, and only the simulator's output must be converted, so we cannot separate the two."

**F11. Conclusion wording.** Place: main l.347. Wrong: "gives the right verdict" (the introduction says "almost always", and in 41 GPT trials the validator judged a plan that was not the item's, main l.266); "because the sequence ... is long" states a cause. Fix: "almost always gives the right verdict"; "On plan simulation the tools help no model under our grading: the sequence is long, the model must convert it, and it often does not reach the answer."

**F12. PlanBench (R10).** Place: main l.183 to 185. Fix: add one sentence, "Qwen3.6-35B and Qwen3.5-35B also gain 1.5 and 1.8 points on Mystery Blocksworld without calling the planner", and change "What the tools add follows the calling" to "The large gains follow the calling". Add to Scope: "The PlanBench message asks for the tools and also requires the answer to start with [PLAN], which may discourage a call."

**F13. Table 2 size.** Place: main l.300 to 316. Wrong: `\resizebox` shrinks a 12-column table to about 5.5 to 6 pt. Fix: drop the two "p (Holm)" columns in favour of a bold or dagger mark as in Table 1, or drop the percentages in parentheses, and set the table without `\resizebox`.

**F14. "Interval of every figure".** Place: main l.171 and the Table 1 caption. Fix: "the interval of every share and difference".

**F15. The 29 against 28.** Place: main l.280, "29 to 44 answers ... wrong by the rule on length only". Table S27 shows that waiving the rule makes 28 of Haiku's answers right, not 29 (supp l.1302 against l.1444). Fix: say that the reading of states also reads cut answers and is not the grade, or write "28 to 44".

**F16. The fixed pipeline claim.** Place: Introduction, "would answer every item correctly" (main l.98). Wrong: for up to 21 simulation problems a right answer may not fit the length rule (main l.342). Fix: add "apart from the limit on answer length in plan simulation".

**F17. Reproducibility in the main text (R11).** Place: main l.146 to 148. Fix: one sentence with the dates (2 to 12 December 2026), a pointer to Table S6 for the identifiers, the fact that no temperature or top-p was set for the frontier models, and the machine. One clause on why Gemini is not on IPC 2026.

**F18. The validator fault.** Place: Scope or Setup. Fix: one sentence from supp l.258 (release 0.1.5 rejects a plan that writes object names with capital letters, in two domains; answers not regraded).

**F19. Qwen on IPC in RQ1 (R7).** Place: main l.181. Fix: after "Qwen3.5-122B gains" add "from an arm without tools in which most answers end at the output cap". Also note that Qwen3.5-35B's drop with the plain message is established by the paper's own rule (Table 2: -3.85, adjusted p 0.0425) and say that it rests on one set.

**F20. References.** Place: reference list. Wrong: two entries print "et al." in the author list (Chen 2024, Micheli 2025), which the AAAI style does not allow; "ArXiv:2510.11977" has a capital A. Fix the bib entries. Run the reference check on every 2026 entry (Bonassi, Göbel, Kapoor, La Malfa v2, Corrêa v2): the call desk-rejects papers with references that cannot be found.

**F21. Small wording.** main l.152: "With tools, the system message says ...". Table 2 caption: "API models" is used nowhere else; write "models".

## 8. Internal inconsistencies

All confirmed in the tex sources. Twelve confirmed, one to check.

| # | Place A | Place B | What disagrees |
| --- | --- | --- | --- |
| 1 | main l.148: the supplement gives "the names and sources of the 20 domains, the versions of the planners and the hardware" | supp l.211 and l.262 | Source (a) of ten domains and the hardware are "[To be added]". |
| 2 | main l.344: "The supplement gives all counts without it" | supp l.2175 and Table S45 (l.2193 to 2195) | The "not delivered" count without the set is "[To be added]"; the Qwen differences are dashes. |
| 3 | supp l.221 quotes the paper: "...and the commits of the tool suite and the harness" | main l.148; supp l.254 | The paper has no such sentence, and the supplement prints no commits. |
| 4 | main l.183: "What the tools add follows the calling" | Table S20 and supp l.914 | Two models that call the planner in 0 and 2 of 600 trials have established gains on Mystery Blocksworld (7 to 16, 7 to 18). |
| 5 | main l.98: a fixed pipeline "would answer every item correctly" | main l.342: "the rule on length may leave no room for a right answer" (15 problems; Tables S29, S30) | The reference point is not 100% on plan simulation under the paper's own rule. |
| 6 | main l.280: "29 to 44 answers ... wrong by the rule on length only" | Table S27 (supp l.1302): 28 of Haiku's over-cap answers with tools are the exact sequence | 29 against 28 (S31 has 29). The same gap without tools: Haiku 41 against 37, Sonnet 63 against 62. |
| 7 | main l.134: "five valid and five broken plans per problem"; main l.338: "the five valid plans of a problem are the same plan" | supp l.164: the same plan "in 99 of the 100 problems, and one problem has two different plans" | Setup implies five plans; Scope says one; the supplement says one in 99 cases. |
| 8 | main l.344: the 14 stopped tool calls, in the passage on Qwen3.5-35B | supp l.2209: "in the runs of the frontier models ... No call was stopped in the runs of the Qwen models" | The paper's placement points to the wrong models. |
| 9 | main l.171 and Table 1 caption: the supplement gives "the interval of every figure" / "every interval" | Tables S13, S14 | No interval for the "alone" and "lost" columns. |
| 10 | main l.181: among the Qwen models only "Qwen3.5-122B gains" is reported | Table 2, Qwen3.5-35B plain: -3.85, adjusted p 0.0425 | An established drop by the paper's rule is not in the RQ1 text (the Scope mentions it). |
| 11 | main l.104: "almost always gives the right verdict" | main l.347: "gives the right verdict" | The conclusion drops the qualifier. |
| 12 | Paper terms: "five-task benchmark", "answer key", "percentage points" | Table S1 caption: "single-tool-use tasks", "oracle"; S13: "+tool", "points"; Table 2 caption: "API models", "points" | Terms differ between the paper, its Table 2 and the copied supplement tables. |
| To check | Table S6 (supp l.242): `qwen/qwen3-5-397b-a17b` | the other identifiers: `qwen3.5-...`, `qwen3.6-...` | Hyphen against dot. It may be the real identifier; confirm. |

I found no disagreement between the abstract, the body and Tables 1 and 2 in any count of models, trials or percentages. The counts I recomputed (shares in Table 1 from S15, S16, S21; Holm values; Table 2 differences; the VAL totals 184 of 238, 330 and 462 pairs; the PlanBench shares from S40) all agree.

## 9. Anonymity

No author name, institution or URL of the authors appears in either PDF. The PDF metadata holds only "TeX" and "pdfTeX" (no author, no title, no date). Points to check:

1. **Repository names in the supplement.** Table S5 caption names `olam-compatible` and `patty` as sources (supp l.211). If either is a folder of the authors' own repository or group, it identifies them. If both are third-party collections, cite them instead of naming folders.
2. **The hidden citation in the prompt.** The tool-arm message cites an arXiv paper shown as "[citation]" (Table S9). If that paper is the authors' own, the trial records in the data archive hold the identifier in clear. Check the archive.
3. **The data archive in general** (I could not open it): user names in file paths, the gateway's name in the identifier prefix (Table S6 says the prefix was removed in the table, not in the records), commit identifiers in the manifests (supp l.254 says the manifests are released and that a commit "can be searched"; then the manifests leak what the PDF hides), repository names in the manifests.
4. **The tex sources.** `main_8page.tex` defines note macros named after four people (main l.70 to 74) and both sources carry comments with internal paths. They do not print. Do not upload the sources.
5. **The tool suite as a fingerprint.** "seven tools" over MCP with "a tool that saves a plan" (main l.130) and "release 0.1.5 of a validation library built on Unified Planning" (main l.148) can be searched. This is hard to avoid; I note it only.
6. "Our validator", "our own tools" are first person about software, not about a cited paper. No self-citation in the first person was found.

## 10. Format

1. **Page limit: violated.** About 0.95 column of content on page 9 (R1).
2. **Table 2 uses `\resizebox`** (main l.302) and prints at about 5.5 to 6 pt. As I recall the AAAI kit, tables must be 10 pt, or 9 pt if needed, and `\resizebox` on a table is not allowed. Check `authorkit27` to confirm.
3. **Table 1 is set in `\footnotesize`** (main l.192), below the 9 pt minimum of the same rule. It is readable. This is a lower risk than item 2.
4. **Table 2 sits on page 9**, four pages after its first mention in RQ1 (page 5).
5. **Reference list:** "et al." inside two author lists; "ArXiv" capitalised in one entry (F20).
6. Title case, anonymous author block, the kit's submission footnote, no page numbers: all as the kit asks. A limitations section is present ("Scope of the Claims"). No hidden text found in the PDF text layer.
7. Unused packages from the kit template (`algorithm`, `algorithmic`, `listings`, `newfloat`) are harmless.

## 11. Questions for the authors (for a fixed-length response)

1. Is the model told the limit on answer length, and why is a complete and correct answer above it graded wrong? What are the abstract's figures without that rule?
2. On the two prompt versions that name the numeric part, with the length rule waived and the parking counter ignored, how many simulation answers are right in each arm for each frontier model?
3. Why does GPT reject 81 of 300 valid domains without tools? What reason does it give, and is that reason wrong under PDDL?
4. Is the right-tool rate of RQ2 a result about choice when the system message names the kind of tool to use?
5. On PlanBench, did the non-calling Qwen models and Nemotron produce malformed tool calls or none, and could the "[PLAN] first" clause explain it?
6. Why was Gemini dropped from IPC 2026 after the first plan listed it, and why is the planner limited to one configuration and 120 seconds when the competition allows much more?

## 12. What a reviewer would ask for that cannot be done today

These need new runs. They are listed so that the response can say they are future work.
- A simulator interface that returns the answer format, or accepts a file path, so that nothing is retyped (the paper names this experiment itself, main l.349).
- A tool arm without the instruction on the five-task benchmark.
- More than one sample per trial for the frontier models.
- Renamed or new domains on the main benchmark.
- A stronger planner configuration and the competition's time limit on IPC 2026.
- The open-weight models with a larger window, or on local hardware with known weights.

## 13. Triage

**P0, before submission**
- Bring the content inside 8 pages (F1) and make Table 2 legible (F13).
- Remove the three "[To be added]" placeholders and align the paper's promises (F4, F5).
- Check the data archive and the two repository names for anonymity (Section 9, items 1 to 3).
- Run the reference check (F20).

**P1, high effect on the score, wording only**
- Abstract and Setup: the length rule and the figures without it (F2, F6).
- Abstract and Introduction: the tool arm instructs the model (F3).
- "Room to gain" stated as 14 and 39 instances (F9).
- Soften "length decides" and the Conclusion (F10, F11).
- PlanBench: the two omitted gains and the prompt caveat (F12).
- Reproducibility sentence in the main text and the validator fault (F17, F18).

**P2, polish**
- F7, F8, F14, F15, F16, F19, F21 and the terms of inconsistency 12.
