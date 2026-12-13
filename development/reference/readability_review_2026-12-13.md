# Readability review of the 8-page paper and the supplement (2026-12-13)

Reviewed files: `main_8page.pdf`, `main_8page.tex`, `supplement.pdf`, `supplement.tex` (the copies in the review folder).
Reader: a first-time reader from a neighbouring field. The review judges the text only: clarity, simple writing, and whether it sounds machine-written. It does not judge the science.
Line numbers are lines of `main_8page.tex` (one paragraph per line), written as L104. Supplement lines are written as S467.

No number, model name or count is changed in any rewrite below. Where I could not tell what a sentence claims, I say so and give no rewrite.

## Three things to know before the sections

1. **The body runs onto page 9.** In the compiled PDF, Scope of the Claims ends at the bottom of page 8. Table 2 and the whole Conclusion are on page 9, before the references. This is outside my brief, but it matters for tomorrow. I do not recommend cuts. Section 3 marks the sentences that repeat another sentence (tag **[repeats]**); those are the natural candidates if space is needed.
2. **The supplement PDF shows three placeholders in bold**: "[To be added: the public source of these ten domains]" (S211), "[To be added: the machine on which the harness and the tool server ran]" (S262), and "[To be added: the trials in which a valid planner plan was not delivered, without this set ...]" (S2175). The paper promises the first two at L148 ("the names and sources of the 20 domains ... and the hardware") and the third at L344 ("The supplement gives all counts without it").
3. **The supplement quotes sentences of the paper word for word** (the "Supports (...)" lines). Many rewrites below touch a quoted sentence. After any edit, the quote in the supplement has to be changed too. One quote is already wrong: S221 quotes "...the dates of the runs, and the commits of the tool suite and the harness", while L148 says "...the dates of the runs, the names and sources of the 20 domains, the versions of the planners and the hardware".

---

## 1. First-read reaction

- What I understood: giving an LLM correct planning tools helps only if the model calls the tool and then carries the result into its answer. Verdicts get through, plans mostly get through, long state sequences often do not. Strong models gain little because they are already right. Tools cost more tokens.
- The Abstract, Introduction, the Tools subsection and the openings of RQ2 and RQ3 read easily. I knew the point of each paragraph after one reading.
- I first slowed down in the Setup: "arm" is used before it is explained, the trial counts are a run of "which gives" sentences, and I did not understand how an answer can be "longer than the limit".
- I lost the thread three times in the Results: the paragraph on the direction of errors (L177), the paragraph on trials with no call (L250), and the IPC 2026 paragraph with pairs of counts (L286). In each one the numbers hide the point.
- In RQ3 I had to stop and work out that "the cap on the answer", "the rule on length" and the "length limit" of the Setup are one thing.
- Scope of the Claims is honest and specific, but it reads as a wall, and several of its sentences were already said earlier.
- **Readability: 3 of 5.** The framing sections are clear and plain; the Results have several paragraphs that are lists of numbers, and one key mechanism (the cap) has three names and no explanation.
- **How human it sounds: 4 of 5.** It has none of the usual machine tells (no em-dashes, no hype, no "X, not Y"). It sounds like a careful author who follows strict rules. The remaining risk is the opposite one: regular, stiff patterns (20 sentences that begin "The supplement gives", no "but" anywhere, short announcing sentences).

---

## 2. The fifteen changes that would help a reader most

### 1. One name and one explanation for the cap on the answer
- **Where:** Models, L146. Then L268, L274, L276, L278, L280, L333, L342.
- **Original (L146):** "Every answer has a length limit: 8{,}192 tokens in plan generation and 6{,}144 in the other tasks. A frontier model also writes thinking tokens, which the user does not see. These do not count toward the limit, and the model may use up to 16{,}384 of them. Only the answer shown to the user counts, and a frontier answer that is longer than the limit is graded wrong, whatever it contains."
- **Problem:** The same thing is called "length limit" (L146), "the cap on the answer" (L268, L274, L276, L342), "the cap" (L274, L278, L280, L333) and "the rule on length" (L278, L280, L342). The reader also cannot see how an answer can be "complete and longer than" its limit. L274 and L344 imply that an open-weight answer stops at the cap while a frontier answer can run past it and is then graded wrong, but the Setup never says so.
- **Rewrite (L146):** "Every answer has a cap on its length: 8,192 tokens in plan generation and 6,144 in the other tasks. A frontier model also writes thinking tokens, which the user does not see. They do not count toward the cap, and the model may use up to 16,384 of them. A frontier answer that is over the cap is graded wrong, whatever it contains." Then add one sentence that says how the cap is applied in each group (I cannot write it from the text). After that use "the cap" everywhere:
  - L268 "the answer is over the cap on the answer" becomes "the answer is over the cap".
  - L278 "The rule on length is ours, so we also graded..." becomes "The cap is our choice, so we also graded...".
  - L278 "Under it, as under the rule, no model is better with tools." becomes "With the cap or without it, no model is better with tools."
  - L280 "so they are wrong by the rule on length only" becomes "so they are wrong because of the cap only".
  - L342 "the rule on length may leave no room" becomes "the cap may leave no room".

### 2. A pronoun that points to the wrong message
- **Where:** The Arms, L152.
- **Original:** "The user message states that format as well, in both arms. With tools, it says that LLMs cannot reliably do the task from their training and tells the model to use the available tool."
- **Problem:** "it" reads as the user message, but the system message is meant. This is the definition of the steered message, so it must be exact.
- **Rewrite:** "The user message states that format as well, in both arms. With tools, the system message says that LLMs cannot reliably do the task from their training and tells the model to use the available tool."

### 3. The IPC 2026 pairs of counts in RQ3
- **Where:** RQ3, L284 (last sentence), L286, L288.
- **Original (L284, L286):** "Each pair of counts below is for the plain message and the steered message." ... "When the planner's plan has at most 50 steps, Haiku delivers more with tools, 19 of 22 instances and 24 of 25, against 13 and 16 without tools. When it has more than 150 steps, Haiku delivers 7 of 35 instances with the plain message and 6 of 38 with the steered one, and without tools it delivers 22 and 23 of the same instances. For Sonnet the loss on these long plans is smaller, 25 of 37 instances and 29 of 43, against 32 and 39 without tools."
- **Problem:** The reader has to pair numbers by position across two lists with different bases. This is the layout the author himself had to read twice. The point (tools help Haiku on short plans and hurt on long ones) is buried.
- **Rewrite:** Delete the sentence "Each pair of counts below..." and write: "The loss comes with long plans. When the planner's plan has at most 50 steps, Haiku delivers more with tools. With the plain message it delivers a valid plan for 19 of 22 such instances, against 13 without tools. With the steered message it delivers 24 of 25, against 16. When the planner's plan has more than 150 steps, the direction turns. With the plain message Haiku delivers 7 of 35 such instances, against 22 without tools, and with the steered message 6 of 38, against 23. For Sonnet the loss on these long plans is smaller. It delivers 25 of 37 with the plain message, against 32 without tools, and 29 of 43 with the steered one, against 39."
- **L288 original:** "Sonnet still delivers 75 and 73 plans with tools against 85 without, and Haiku 47 and 48 against 60."
- **L288 rewrite:** "Sonnet delivers 85 of them without tools, 75 with the plain message and 73 with the steered one. Haiku delivers 60 without tools, 47 with the plain message and 48 with the steered one."

### 4. The paragraph on the direction of errors
- **Where:** RQ1, L177 (17 sentences, about 20 numbers).
- **Original (parts):** "The frontier models' errors on this task are mostly valid domains that they call invalid. Without tools, GPT rejects 81 valid domains and accepts 4 invalid ones. Gemini rejects 26 valid domains, Haiku 31 and Sonnet 1." ... "With tools, none of the four calls a valid domain or a valid problem invalid." ... "These two counts were made after the results were seen."
- **Problem:** Four things go wrong in one paragraph. (a) "81 valid domains" cannot be right as worded, because the benchmark has 20 domains; these are trials. (b) "calls" means "labels" here, in a paper where "calls" means a tool call everywhere else. (c) "These two counts" has no clear referent: three figures were just given. I cannot tell which two analyses are meant. (d) The paragraph holds two topics, the direction of the errors and the check against VAL.
- **Rewrite:** "The frontier models err on this task mostly by rejecting valid domains. Without tools, GPT rejects a valid domain in 81 trials and accepts an invalid one in 4. Gemini rejects a valid domain in 26 trials, Haiku in 31 and Sonnet in 1." And: "With tools, none of the four rejects a valid domain or a valid problem." Use "trials" for the problem-checking counts too (64, 3, 24, 12). Start a new paragraph at "Every invalid item that one of the four accepts...". Name the two analyses that "These two counts" refers to.

### 5. The Abstract: three small repairs
- **Where:** L89.
- **Original (a):** "The tools improve plan validation and both checking tasks for five of the six open-weight models"
- **Problem (a):** Here "checking tasks" are two. In the body "the checking tasks" are three (L171, L175, L347).
- **Rewrite (a):** "The tools improve the answers on domain checking, problem checking and plan validation for five of the six open-weight models, and on problem checking for two of the four frontier models."
- **Original (b):** "On PlanBench, four of the six open-weight models almost never call the planner."
- **Problem (b):** PlanBench is not introduced, and the sentence has no visible reason to be there.
- **Rewrite (b):** "On PlanBench, where the task is stated in natural language, four of the six open-weight models almost never call the planner."
- **Original (c):** "For the frontier models the simulator returns the correct state sequence in 287--298 of 300 trials, yet 27--50\% of those trials end in a wrong answer. The model must convert the sequence into the required notation and write it out in full."
- **Problem (c):** Two ranges in one sentence, and the last sentence is the cause but is not linked to the result. "state sequence" and "correct" are also not the words of the body ("sequence of states", "right").
- **Rewrite (c):** "For the frontier models the simulator returns the right sequence in 287--298 of 300 trials. Still, 27--50\% of those trials end in a wrong answer, because the model must convert the sequence into the required notation and write it out in full."

### 6. The Introduction never names the five tasks, the arms or a trial
- **Where:** L102, with effects at L104, L134.
- **Original:** "Each model answers the same trials twice, once without tools and once with the PDDL planning tools offered: planners, validators and a state simulator. Ten models are reached through one API route."
- **Problem:** The five tasks are named in the Abstract only. L104 then speaks of "domain checking, problem checking and plan validation" as known. "arm" is first used at L134 and defined at L152. "trial" is never defined (it is an item under one version of the prompt). "Ten models are reached through one API route" is machinery in the Introduction, and "API route" is not a known term.
- **Rewrite:** "Each model answers the same trials in two arms, once without tools and once with the PDDL planning tools offered: planners, validators and a state simulator. The trials cover five tasks: domain checking, problem checking, plan validation, plan generation and plan simulation. We test ten models." Then at L134: "Every item is asked under three versions of the prompt, and each of these is one trial."

### 7. The paragraph on trials with no call
- **Where:** RQ2, L250.
- **Original (end):** "Qwen3.6-35B and Qwen3.5-35B also lose little on plan validation, where their verdicts are right in 337 of 350 and in 347 of 363 trials with no call. On plan generation they lose more. Qwen3.6-35B delivers a valid plan in 13 of its 40 trials with no call, against 195 of the 232 trials that called the right planner. For Qwen3.5-35B the counts are 13 of 50 against 193 of 216."
- **Problem:** Counts with different bases are paired in one clause, and two models share one "respectively" list. Also "lose" here means the price of not calling, while "lost" is the RQ3 term for a right tool result that does not reach the answer.
- **Rewrite (whole paragraph):** "In a trial with no call the answer is the model's own, and what this costs depends on how good the model is without tools. For Gemini, Haiku and Sonnet it costs almost nothing. Gemini's verdict is right in 449 of its 450 such trials on plan validation. On plan generation Gemini's plan is valid in all 19 such trials, Haiku's in 21 of 22 and Sonnet's in all 9. For Qwen3.6-35B and Qwen3.5-35B it also costs little on plan validation. With no call, the verdict of Qwen3.6-35B is right in 337 of 350 trials and that of Qwen3.5-35B in 347 of 363. On plan generation it costs them more. With no call, Qwen3.6-35B delivers a valid plan in 13 of 40 trials. When it calls the right planner, it delivers one in 195 of 232. For Qwen3.5-35B the counts are 13 of 50 and 193 of 216."

### 8. Use the names "plain" and "steered" where they were defined for
- **Where:** RQ2, L256. Also L258 and L342.
- **Original:** "One arm with tools has a system message that does not ask for the tool. With it GPT calls a planner in 17 of 260 trials, and with the message that asks for the tool it calls in all 260. Each of the other five models calls in at least 166 of the 260 trials when the message does not ask for the tool, and in at least 179 when it does."
- **Problem:** L152 defines "the steered message" and "the plain message". Here, where they matter most, the paragraph describes them again in other words, and the reader has to map them back. RQ1 (L181) and RQ3 (L286) use the names.
- **Rewrite:** "With the plain message GPT calls a planner in 17 of 260 trials, and with the steered message in all 260. Each of the other five models calls a planner in at least 166 of the 260 trials with the plain message, and in at least 179 with the steered one."

### 9. Twenty sentences that begin "The supplement gives"
- **Where:** L136, L146, L148, L152, L164, L171, L177, L185, L246, L256, L258, L260, L266, L274, L278, L280, L296, L340, L344 (twice), plus the caption at L236.
- **Original (example, L246):** "...and for every miss of Qwen3.6-35B and Qwen3.5-35B. The supplement gives the counts."
- **Problem:** About every third paragraph ends with the same short sentence. It is the most visible mechanical pattern in the paper, and RQ3 alone has four of them.
- **Rewrite:** Fold the pointer into the sentence it belongs to: "...and for every miss of Qwen3.6-35B and Qwen3.5-35B (counts in the supplement)." Where one subsection has several pointers, one sentence at its start is enough: "The supplement gives the counts behind every figure of this subsection."

### 10. One short name for "made after the results were seen"
- **Where:** L162 for the definition. Uses at L177, L266, L278, L280, L288, L342, with variants at L292 and L344.
- **Original (L280):** "This description was made after the results were seen, and it is no score."
- **Problem:** The same caveat appears eight times in full. It is correct each time, but the reader starts to hear it as a refrain, and "it is no score" is not idiomatic.
- **Rewrite:** At L162 add: "Every analysis that was added later is marked post hoc." Then: L266 "In a post hoc count, every such trial..."; L278 "in a post hoc analysis"; L280 "This description is post hoc and is not a score."; L288 "The counts by plan length and by what the answer holds are post hoc, and so are the thresholds of 50 and 150 steps."; L342 "on a post hoc subset that we did not test". The supplement already uses "post hoc" in one caption (S1643). If the author prefers plain words, keep the long form at L162 and L278 only and use "this later count" elsewhere.

### 11. The caveat on the tested interface is stated five times
- **Where:** L187, L282, L333, L342, L349.
- **Original (L187):** "This finding is about the interface that we tested, in which the model converts the simulator's states into the notation of the answer and writes the whole sequence out." **(L282):** "This is a statement about the interface that we tested, in which the model converts the simulator's states itself." **(L333):** "The result on plan simulation is therefore a result about the interface that we tested."
- **Problem:** The fact is set up at L130 and then repeated as a caveat in RQ1, RQ3, the Discussion, the Scope and the Conclusion. This goes against the author's own rule that a caveat stays small.
- **Rewrite:** Keep it at L282 (where the evidence is) and at L342 (Scope). The sentences at L187 and L333 are **[repeats]**. L349 is future work and can stay.

### 12. The first Results paragraph is choppy
- **Where:** RQ1, L173.
- **Original:** "Their gain with tools is 20.8 to 61.7 percentage points on domain checking. It is 18.5 to 30.0 percentage points on problem checking. It is smallest on plan validation, 4.1 to 8.4 percentage points, where the five models are already right in 90.0--94.8\% of trials without tools. With tools, the five models are right in at least 94.8\% of trials on each of the three tasks."
- **Problem:** Three sentences in a row with the same shape ("It is ... It is ..."). The one-range-per-sentence rule is kept, but the plainness has become stiff. The figure 94.8% also appears twice in a row with two meanings.
- **Rewrite:** "The gain is 20.8 to 61.7 percentage points on domain checking. On problem checking it is 18.5 to 30.0 percentage points. On plan validation it is smaller, 4.1 to 8.4 percentage points, where the five models are already right in 90.0--94.8\% of trials without tools. With tools, each of the five is right in at least 94.8\% of trials on all three tasks."

### 13. PlanBench in RQ1: an awkward lead and a sentence said twice
- **Where:** RQ1, L183 (last sentence) and L185.
- **Original (L183):** "What the tools add follows the calling." **(L185):** "Qwen3.6-35B, Qwen3.5-35B and Qwen3.5-122B almost never call the planner, so their two arms differ in the system message and the list of tools and hardly in tool use. With the tools offered, each of the three is right less often on Blocksworld, by 4.3 to 7.0 percentage points. These drops come with the offer of the tools, because the planner was almost never called."
- **Problem:** "follows the calling" is not English that a reader gets at once. The last sentence of L185 says again what the sentence two before it said.
- **Rewrite (L183):** "The models that gain are the ones that call the planner." At L185 the sentence "These drops come with the offer of the tools, because the planner was almost never called." is **[repeats]**; if it stays, drop ", so their two arms differ in the system message and the list of tools and hardly in tool use" from the earlier one.

### 14. "the plan was changed three times"
- **Where:** Grading and Statistics, L162.
- **Original:** "For IPC 2026 the plan was changed three times, and the supplement lists the changes."
- **Problem:** Everywhere else in the paper a "plan" is a PDDL plan. A reader of a planning paper stops here.
- **Rewrite:** "For IPC 2026 the analysis plan was changed three times, and the supplement lists the changes."

### 15. The central paragraph of the Discussion
- **Where:** L333.
- **Original:** "What decides whether a tool's result reaches the answer is its length." ... "For the frontier models a skipped call costs almost nothing, because their own answer is usually right, and still a right sequence of states is lost in 27.1--50.0\% of the trials."
- **Problem:** The first sentence is a "What ... is ..." reveal, a shape the paper uses six times. The second joins two facts that do not follow from each other with "and still", so the reader has to guess the link (the frontier models lose at delivery, and hardly at the call).
- **Rewrite:** "Whether a tool's result reaches the answer depends on its length." And: "For the frontier models a skipped call costs almost nothing, because their own answer is usually right. Their loss comes at delivery. When the simulator returns the right sequence, 27.1--50.0\% of the trials end in a wrong answer."

---

## 3. Section by section

Format of each finding: line, quote, problem, rewrite. The tag **[repeats]** marks a sentence that says again what another sentence says. Findings already given in Section 2 are listed by number only.

### Patterns across the whole paper

- **P-a. The word "but" is never used as a conjunction, and "however" never appears.** (The only "but" is in "all such trials but two" and "all but 2".) Contrast is written as "and still" (L104, L276, L333), "yet" (L89) and "and it is not enough" (L335). This is the main source of the stiff sound. A plain "but" where two facts pull in different directions is good, human English and is not one of the author's banned patterns.
- **P-b. "The supplement gives ..."**: 20 sentences. See change 9.
- **P-c. "made after the results were seen"**: 8 times. See change 10.
- **P-d. "hold / holds" for "contain"**: about 20 uses ("the final answer holds a plan", "300 of the 360 trials hold a valid domain", "a plain message that holds only the sentence", "what it holds"). It is consistent, so it is not confusing, but it is not idiomatic. "contains" or "has" is plainer. The same word also carries a second meaning: "holds after the correction" (L158, L175, L236).
- **P-e. Tense.** Results are mostly in the present, with slips into the past inside one paragraph: L244 "the nine models called the task's tool" after "it almost always calls"; L246 "the model calls the numeric planner ... it returned a valid plan"; L140 "Six of the ten models are run"; L146 "run under different settings" against L236 and L340 "ran under different settings".
- **P-f. Spelling.** British "analysed" (L160, L344) beside American "formalizer" (L120). Choose one.
- **P-g. Trials as actors.** "the share of trials that called the task's tool" (L242, L236), "1,079 of its 3,000 trials call the validator" (L189). The model calls; a trial does not. It is a consistent shorthand and can stay, but "trials in which the model called" is exact.

### Abstract (L89)

Verdict: clear and plain; a reader knows the result. It reads as written by a person. Three repairs are in change 5. Further:

- L89, "On plan generation from PDDL they help three open-weight models and no frontier model, even on harder IPC 2026 instances that leave two frontier models room to improve." Problem: "even on ..." belongs to "no frontier model" only, but it reads as belonging to both halves. Rewrite: "On plan generation from PDDL they help three open-weight models. They help no frontier model, also on the harder IPC 2026 instances, where two frontier models have room to improve."
- L89, "three open-weight models" against L104 "two of the five Qwen models". Problem: a reader who compares the Abstract with the Introduction sees three and then two. The third is Nemotron, which the Introduction reports apart. No rewrite needed in the Abstract; see the Introduction finding on L104.
- L89, four of the six result sentences begin with "On ...". It is acceptable in an abstract. No change needed.

### Introduction (L94 to L104)

Verdict: the first two paragraphs are the best prose in the paper. The third paragraph comes before the reader knows the design, and the findings paragraph is dense but readable. Reads as written by a person. Change 6 covers L102.

- L94, "Large language models (LLMs) are now asked the same questions directly." Problem: no questions were mentioned; the sentences before speak of generating, checking and simulating. Rewrite: "Large language models (LLMs) are now asked to do the same tasks directly."
- L96, "Having a correct tool does not by itself make the answer that the user receives correct." Problem: "make ... correct" is split by a long object, so it needs a second reading. Rewrite: "A correct tool does not by itself give the user a correct answer."
- L96, "Most prior work that combines LLMs with planners fixes the call inside the flow." Problem: "the flow" is not introduced, and "fixes the call inside the flow" is not clear at first reading. Rewrite: "In most prior work that combines LLMs with planners, the call is a fixed step."
- L98, "A fixed pipeline that always calls the right tool on the given PDDL and returns its result in the format of the answer would answer every item correctly, because the planner solves all 100 of its planning problems within seconds, and the validator and the simulator define the answer key." Problem: 49 words, and "its" reads as the planner's or the pipeline's; the benchmark's is meant. Rewrite: "A fixed pipeline that always calls the right tool on the given PDDL and returns its result in the format of the answer would answer every item correctly. The planner solves all 100 planning problems of the benchmark within seconds, and the validator and the simulator define the answer key."
- L98, "Our main benchmark, with five tasks over 20 PDDL domains, has a clear reference point." Problem: flow. The reader meets "our main benchmark" before the paragraph that says what is done (L102). Option with no new words: move the paragraph L102 before L98. The name also changes later to "the five-task benchmark" (L134); see the terminology table.
- L100, "Figure~\ref{fig:schematic} places the three questions on the path from a question to the final answer." Problem: "questions" are the research questions and "a question" is the user's. Rewrite: "...on the path from the user's question to the final answer."
- L102, "Six are open-weight models served by a host". Problem: "served by a host" is not idiomatic; also L146 and L340. Rewrite: "served by a hosting provider" (if that is accurate).
- L104, "We find the following." Problem: an announcing sentence with no content. Rewrite: delete it and start with "For RQ1, ...".
- L104, "On the harder IPC 2026 instances, Sonnet and Haiku leave room for a gain, and still no gain is established for any of the three frontier models tested there." Problem: models do not "leave room"; "and still" stands in for "but"; "established" is a defined term (L158) that the reader has not met. Rewrite: "On the harder IPC 2026 instances Sonnet and Haiku have room to gain, but no reliable gain is found for any of the three frontier models tested there."
- L104, "A state trace often is not." Problem: "state trace" appears only here; everywhere else it is "sequence of states". Rewrite: "A sequence of states often is not."
- L104, "while two of the five Qwen models gain 13.0 and 16.7 percentage points". Problem: see the Abstract note on "three". Optional rewrite, same length: move "One model, Nemotron-3-Nano-30B, differs from the other nine throughout, and we report it separately." to the start of the paragraph, so that "the five Qwen models" is understood from the first use.
- L104, the paragraph has 13 sentences and covers RQ1, RQ2, RQ3, Nemotron and tokens. Problem: the reader cannot find RQ2 and RQ3 at a glance. Rewrite: no words change; start a new paragraph at "For RQ2".
- L104 and L98, "lost" (L98 "how much of that correctness is lost") is used before it becomes the RQ3 term. Low priority.

### Background and Related Work (L116 to L124)

Verdict: clear, well organised, plain. It reads as written by a person. The last paragraph is the weak one.

- L118 and L120, five citations print the authors twice: "Katz et al. compare ... (Katz et al. 2024)", "La~Malfa et al. build agents ... (La Malfa et al. 2025)", "Silver et al. ask ... (Silver et al. 2024)", "Oswald et al. measure ... (Oswald et al. 2024)", "G\"obel et al., who give ... (G\"obel et al. 2026)". Problem: the name appears in the sentence and again in the parenthesis. Rewrite: use `\citet` or `\citeyearpar`, for example "\citet{katz2024thought} compare methods ...". This also saves a few words per sentence.
- L118, "Recent frontier models change the picture." Problem: a stock phrase, and the Introduction already says "Recent frontier models do much better". Rewrite: "Recent frontier models do better."
- L118, "The gain has a price in inference cost". Problem: "a price in cost" says the same thing twice. Rewrite: "The gain comes at a higher inference cost".
- L118, the paragraph holds two topics (LLMs are unreliable without tools; recent models are better at a cost). Rewrite: no words change; start a new paragraph at "Recent frontier models".
- L118, "Language models are also unreliable when they act as the simulator of a text-based world" and "methods that plan with language models". Problem: "language models" and "LLMs" are both used. Low priority.
- L120, "over MCP". Problem: the abbreviation is used before the name is given (L130 gives the full name and never the abbreviation). Rewrite: L120 "over the Model Context Protocol (MCP)" and L130 "through MCP \citep{anthropic2024mcp}".
- L120, "In the formalizer systems the planner or the solver is always run, as a fixed step of the flow." **[repeats]** L96 and the second sentence of its own paragraph ("a planner or a solver computes the plan").
- L122, "In those the right choice is fixed in advance, and the call itself is scored. In our tasks a sound tool is always relevant and the model can still answer without it." Problem: the contrast is left to the reader, and "sound" appears only here and at L347; the rest of the paper says "correct". Rewrite: "In those benchmarks the right choice is fixed in advance, and the call itself is scored. In our tasks a correct tool is always relevant, and the model can still answer without it."
- L124, "This paper measures three steps separately, each on the answer that the model delivers." Problem: I cannot tell which three steps are meant (Figure 1 shows a call, a tool run and a use; RQ1 is a comparison and no step), or what "on the answer" means for the choice of a tool, which is measured on calls. No rewrite.
- L124, "We state the answer format in words and put no constraint on the decoder, because format restrictions can lower a model's reasoning". Problem: this is a design choice and belongs in the Setup (The Arms); "lower a model's reasoning" is not idiomatic. Rewrite: "...because format restrictions can lower a model's reasoning performance".

### Experimental Setup: The Tools (L130)

Verdict: clear. The last two sentences prepare the reader well for RQ3. Reads as written by a person.

- L130, "it rules out a call when the files nearly fill the context window". Problem: the sentence before says that the model has the PDDL only as text, so "the files" is the wrong word. Rewrite: "...when the PDDL nearly fills the context window".

### Experimental Setup: Tasks and Test Items (L134 to L142)

Verdict: all the information is there, but the first paragraph is a list of counts, and several words are used before they are explained.

- L134, "trial" and "arm": see change 6.
- L134, "Plan generation and plan simulation have one item per problem, which gives 300 trials per arm in each. Problem checking has one invalid problem for each valid one, which gives 600 trials. Plan validation has five valid and five broken plans per problem, which gives 3{,}000 trials. Domain checking shows the valid domain once per problem and adds one invalid domain per domain, which gives 360 trials." Problem: four sentences with the same ending ("which gives"). The reader also cannot tell why a domain is shown once per problem. Rewrite, same content: "Plan generation and plan simulation have one item per problem, 300 trials per arm each. Problem checking has one invalid problem for each valid one, 600 trials. Plan validation has five valid and five broken plans per problem, 3,000 trials. Domain checking has 360 trials, as described below." Then L138 carries the detail once.
- L134 and L138, the make-up of domain checking is given twice: L134 "Domain checking shows the valid domain once per problem and adds one invalid domain per domain" and L138 "the same valid domain is shown with each of its five problems, so 300 of the 360 trials hold a valid domain and 60 hold an invalid one". **[repeats]**
- L134, "five broken plans". Problem: plans are "broken" here and "invalid" or "not valid" everywhere else in the paper (L136, L270). The supplement uses "broken plans" throughout, so if the word stays, add two words at first use: "five broken (invalid) plans".
- L136, "a domain, a problem or a plan is valid when the suite's validator accepts it." Problem: "the suite" has not been introduced; the same paragraph says "our validator" twice. Rewrite: "...is valid when our validator accepts it."
- L136, "Each invalid item is a small change of a valid one, such as an unbalanced parenthesis, a missing goal, or an action dropped from a plan." Problem: this sentence says how the items are made, but it comes after the comparison with VAL, which needs it. Rewrite: move it to follow the first sentence of the paragraph, as "Each invalid item is a valid one with a small change, such as ...".
- L138, "Our intervals are computed over the 20 domains, so repeated items do not narrow them." Problem: intervals are first explained at L158. Rewrite: "The intervals that we report (see Grading and Statistics) are computed over the 20 domains, so repeated items do not narrow them."
- L140, "The planner shows the difference. In this configuration it solves 99 of the 260 IPC 2026 instances within a limit of 120 seconds." Problem: the first sentence only announces; "this configuration" has not been described (the planners are described at L148). Rewrite: "These instances are harder for the planner as well. In the configuration of our tools it solves 99 of the 260 instances within a limit of 120 seconds." (Check that the configuration of the tools is the one meant.)
- L140, "13 sets of 20 instances". Problem: a planning reader expects "domains". If a set is a domain, say "13 domains". If it is something else, one clause should say what. The word "set" returns at L181, L344 and in Table 2.
- L140, "which return a valid plan in 98.0--99.7\% of its trials without tools". The figure is also at L104 and L179. It is a result inside the Setup, but it motivates the second benchmark. No change needed; noted as a third occurrence.
- L142, "All ten models answer both domains." Rewrite: "All ten models are run on both domains."

### Experimental Setup: Models (L146, L148)

Verdict: the hardest Setup paragraph. L146 has 16 sentences on six topics, and the cap is not explained (change 1).

- L146, "All ten models are reached through one API route, a unified API server that routes requests, and they answer the same trials." Problem: "route" and "routes" in one clause, and "API route" is not a term a reader knows. Rewrite: "All ten models are reached through one unified API server that routes requests, and they answer the same trials."
- L146, "Only the answer shown to the user counts". **[repeats]** "These do not count toward the limit" in the sentence before.
- L146, "With tools, a model may make up to ten rounds of tool calls, and a trial that reaches the limit has no answer." Problem: for five sentences "the limit" was the limit on length; here it is the limit on rounds. Rewrite: "...and a trial that reaches ten rounds has no answer."
- L146, "A request that failed in transit was sent again, and no answer was drawn twice." Problem: I cannot tell what "no answer was drawn twice" claims (that an answer which arrived was never asked for again?). No rewrite.
- L146, "The supplement gives the spread across the three versions of the prompt." Problem: it stands between the retry rule and the rule on comparing groups, and belongs to neither. Rewrite: move it to L134, after "Every item is asked under three versions of the prompt."
- L146, "in a 16{,}384-token window". Problem: from here on "the window" means the context window (L270, L274, L276, L286, L342, L344), but the short name is never introduced. Rewrite: "in a context window of 16,384 tokens, which we call the window".
- L146, paragraph length. Rewrite: no words change; start new paragraphs at "Every answer has a length limit" and at "Each trial is sampled once."
- L146, "Because the two groups run under different settings, we do not compare models across them, and we do not pool or rank models." This is said four times: here, in the caption of Table 1 (L236), in the caption of Table 2 (L324), and at L340. The two captions need it. L340 is **[repeats]**.
- L148, "The planners are Fast Downward and ENHSP, called through Unified Planning 1.3.0". **[repeats]** L116 ("The planners are Fast Downward for classical problems and ENHSP for numeric ones. Our validator and simulator are built on the Unified Planning library"). One of the two places can carry the citations and the other only the versions.

### Experimental Setup: The Arms (L152)

Verdict: short and clear once the pronoun is fixed (change 2).

- L152, "With tools, it says that LLMs cannot reliably do the task from their training". Problem besides the pronoun: "from their training" is odd English. If it mirrors the wording of the prompt, keep it. Otherwise: "from what they learned in training".
- L152, "the tool arm's message". Problem: the paper has "the arm with tools" (L160, L248, L342, L236), "the tool arm" (L152, L160, Table 2) and "with the tools offered" (L152, L185). Choose one. "the tool arm" is the shortest.
- L152, "a plain message that holds only the sentence stating the model's role". Rewrite: "a plain message that contains only the sentence stating the model's role".
- L152, "The plain arm exists on IPC 2026 only." **[repeats]** at L342 ("An arm whose message does not ask for the tool was run on IPC 2026 only.").

### Experimental Setup: Grading and Statistics (L156 to L164)

Verdict: the statistics are explained in plain words and a non-specialist can follow them. Two wording traps: "plan" (change 14) and "rule".

- L156, "We grade the final answer that the model delivers, and the rule is the same in every arm." Problem: a paragraph of one sentence, and the fourth time this is said (L102, L120, L124). Rewrite: join it to the next paragraph.
- L158, "The analysis asks one question for each model and task: is the share of right answers different with tools than without them?" Problem: a question inside the text, which the author's style avoids. Rewrite: "For each model and task the analysis asks whether the share of right answers differs between the two arms."
- L158, "Beside a difference we give a 95\% interval". Rewrite: "Beside each difference we give a 95\% interval".
- L158, "we call a difference established only when it holds after the correction." Problem: "holds" is not defined; the level is never stated in the text (the caption of Table 2 implies 0.05). Rewrite: "we call a difference established only when its corrected p-value is below 0.05." (If 0.05 is the level.)
- L162: see changes 10 and 14.
- L164, "The reference traces of plan simulation have one known gap." Problem: "traces" for "sequences of states". Rewrite: "The reference sequences of plan simulation have one known gap."
- L164, "and no model is reliably better with tools". Problem: "reliably better" is a second word beside "established". The supplement says no test was run on this grade, so a different word may be intended, but the reader cannot know what "reliably" means here. Say what it rests on, for example "and no interval lies above zero", if that is the fact.
- L156, L164, L278, "the rule". Problem: "the rule is the same in every arm" (L156) and "the grading rule" (L164) mean the grading rule; "the rule on length" and "as under the rule" (L278) mean the cap. Change 1 removes the second meaning.

### Results: RQ1 (L171 to L189)

Verdict: correct and complete, but the hardest section to read. It has no run-in headings, while RQ2 and RQ3 have them. L177 is the least readable paragraph of the paper (change 4). Changes 12 and 13 cover L173 and L183 to L185.

- L171, "Table~\ref{tab:rates} reports the ten models, and the supplement gives the interval of every figure. We report the result in three parts: the checking tasks, plan generation and plan simulation." Problem: a table reports results, and "the checking tasks" is used as a group name without saying which tasks. Rewrite: "Table~\ref{tab:rates} gives the results, and the supplement gives the interval of every figure. We report them in three parts: the three checking tasks (domain checking, problem checking and plan validation), plan generation and plan simulation."
- L171 to L189, structure. Problem: the section announces three parts and has ten paragraphs. Rewrite: add bold run-in headings as in RQ2 and RQ3: "Checking tasks." at L173, "Plan generation." at L179, "IPC 2026." at L181, "PlanBench." at L183, "Plan simulation." at L187, "Nemotron-3-Nano-30B." at L189.
- L175, no change needed. The paragraph states its point first and each number stands beside its model.
- L177: change 4. Also "so the direction of the errors matters" follows from the 83.3% line only loosely; the sentence is fine if the reader has L138 in mind.
- L177, optional lead for the VAL part, so that the point comes first: "The three established gains do not rest on the files that VAL accepts." This adds one sentence; the next sentence then gives the evidence.
- L179, "The frontier models have almost no room to gain on these problems." Problem: it comes after three sentences on the Qwen models and reads as out of place. Rewrite: no words change; move it to open the next paragraph, before "The IPC 2026 instances are harder and leave that room."
- L181, "With tools, no gain is established for any of the three, with either system message. For GPT and Sonnet no difference is established. Haiku delivers fewer plans with tools, 108 with the plain message and 97 with the steered one." Problem: two sentences say nearly the same. Rewrite: "With tools, no difference is established for GPT or Sonnet, with either system message. Haiku delivers fewer plans with tools, 108 with the plain message and 97 with the steered one."
- L181, "Without the one set whose problem files hold a solution in a comment, this drop is no longer established." Problem: the text never said that the drop is established, and the reader meets "the one set whose problem files hold a solution in a comment" with no explanation (it comes at L344). Rewrite: "One of the 13 sets has problem files that begin with a comment giving a solution. Haiku's drop is established on all 260 instances and is no longer established without this set." (Check the first half against Table 2.)
- L181, flow. The paragraph says that Sonnet and Haiku do not gain, and the reason comes only at L288 ("They explain a result of RQ1"). L187 has a pointer forward for plan simulation; add the same here: "RQ3 gives the reason."
- L183, "Without tools they are right on 25.8--61.7\% of the Blocksworld instances and on 1.2--4.8\% of the Mystery Blocksworld instances." Two ranges in one sentence. They are parallel, so it reads well; to keep the author's rule, split at "and".
- L185, "Qwen3.5-397B rises from 3.7\% to 43.2\% ... Qwen3.6-27B gains 5.5 percentage points". Problem: one model is given as two levels and the next as a difference. Low priority.
- L187, "On plan simulation, no model has the tools ahead." Problem: not idiomatic, and the Abstract and Conclusion say it better. Rewrite: "On plan simulation the tools help no model."
- L187, "For two models the arm without tools is ahead." Rewrite: "Two models are better without tools."
- L187, "We count the causes of the lost sequences in RQ3." Problem: "lost" is defined only in RQ3. Rewrite: "RQ3 counts why right sequences do not reach the answer."
- L187: the interface sentence, see change 11.
- L189, "The reason is in how its trials end." Rewrite: "The reason is how its trials end."
- L189, "Many of its calls also fail earlier." Problem: earlier than what? Rewrite: "Many of its calls also fail."
- L189 and L266, "get no right result". Rewrite: "do not get the right result".

### Results: RQ2 (L242 to L260)

Verdict: the opening paragraph is a model of the author's style: two questions, kept apart, in plain words. The middle is clear. The paragraph on trials with no call (change 7) and the IPC paragraph (change 8) need work.

- L242, "We state the findings for nine models. The tenth, Nemotron-3-Nano-30B, is reported in its own passage under RQ1." The same notice is at L264, and the rule is given at L104 and L189. It is short and can stay; one of L242 and L264 could become "As in RQ2, the findings are for nine models."
- L244, "the nine models called the task's tool in all such trials but two." Problem: tense, and "all such trials but two" is not idiomatic. Rewrite: "the nine models call the task's tool in all but two of these trials."
- L246, "The misses on plan generation are of two kinds." Problem: "miss" is not defined. Rewrite: "A miss is a trial with a call in which the model did not call the planner that fits the domain. The misses on plan generation are of two kinds."
- L246, "the model calls the numeric planner on a classical domain, and in each of these trials it returned a valid plan." Problem: "it" can be the model or the planner, and the tense changes. Rewrite: "...and in each of these trials the planner returns a valid plan."
- L246, "the model calls no planner and delivers its own plan, which holds for 37 of Haiku's 47 misses". Problem: "which holds for" is stiff, and the reader may confuse this with a trial with no call at all (L250). The supplement says that these trials call only the plan validator or the tool that saves a plan. Rewrite: "the model calls other tools but no planner, and delivers its own plan. This is the case in 37 of Haiku's 47 misses and in every miss of Qwen3.6-35B and Qwen3.5-35B."
- L248, "What varies is whether they call." Problem: "they" has no noun in this paragraph, and the sentence is one of the six "What ... is ..." reveals. Rewrite: "The models differ in whether they call a tool at all."
- L248, "The system message of the arm with tools tells the model to use the tool, and the model can still answer without a call." **[repeats]** L152 ("tells the model to use the available tool ... The model can still answer without a call.").
- L254, "The task is stated in natural language." **[repeats]** L102 and L142. A more useful sentence in the same place, from L142: "The task is stated in natural language, so a call needs the model to write the PDDL first."
- L254, the paragraph is a list of call rates with no stated point. The point seems to be: on plain Blocksworld two frontier models skip the planner often and lose nothing, and three Qwen models never call it. If that is the point, the lead sentence at L252 ("On the other two benchmarks calling varies more.") could carry it.
- L258, "The shares on the five-task benchmark above were measured with a message that asks for the call, so they show how often a model follows that request. The supplement gives the share of trials that called the planner for every model on PlanBench." Problem: the paragraph has two sentences on two benchmarks. The first is the conclusion of the IPC paragraph before it; the second belongs to the PlanBench paragraph. Rewrite: join the first sentence to L256 as "The shares on the five-task benchmark were measured with the steered message, so they show how often a model follows that request." Move the pointer to the end of L254. The first sentence also **[repeats]** at L342, almost word for word.
- L260, "The supplement gives the counts and the answers that are lost in these trials." Problem: "lost" here is looser than the RQ3 term. Low priority.

### Results: RQ3 (L264 to L288)

Verdict: the opening (L264) and the summary (L282) are clear and well put. The three run-in parts (Verdicts, Plans, Sequences of states) work. The section is hard where the cap comes in (change 1) and in the IPC paragraphs (change 3).

- L266, "A trial can call the task's tool and get no right result, because the model writes the plan and the PDDL text into the call itself." Problem: the "because" does not explain by itself; the reason is that the text the model writes can differ from the item's. Rewrite: "A trial can call the task's tool and still not get the right result. The model writes the plan and the PDDL text into the call itself, and the text it writes is not always the item's."
- L266, "One step comes before delivery." An announcing sentence. It can stay; it is short and tells the reader where the paragraph sits.
- L268, "the final answer is wrong in 0.0--0.8\% of the trials for the frontier models and in 0.0--2.6\% for the five Qwen models." Two ranges in one sentence. Rewrite by the author's own rule for a range where one end carries the point: "...is wrong in at most 0.8\% of the trials for the frontier models and in at most 2.6\% for the five Qwen models."
- L268, "the largest counts are those of Haiku and Sonnet on plan validation, 20 and 14 trials, and in 19 and 13 of them the answer is over the cap on the answer." Problem: two "respectively" pairs, and "the answer is over the cap on the answer". Rewrite: "the largest counts are on plan validation: 20 trials for Haiku, 19 of them with an answer over the cap, and 14 for Sonnet, 13 of them over the cap."
- L272 and L278, order of the models. L272 gives Gemini, GPT, Haiku, Sonnet; L278 gives the same quantity under the other grade as GPT, Gemini, Haiku, Sonnet. Use one order so that the reader can compare.
- L274, "The supplement splits the lost sequences of each model by how the trial ended, with one reason for each trial." Problem: a Results paragraph that starts with the supplement. Rewrite: start with the finding: "For each of the four frontier models, the largest group of lost sequences is an answer that is complete and over the cap, 50 to 70 trials (the supplement gives the full split, with one reason for each trial)."
- L274, "50 to 70 trials" and L280, "29 to 44 answers have every state right and are complete and longer than the cap". Problem: the reader meets two counts of what looks like the same group. The supplement explains the difference (S1424: one counts lost sequences by one reason each, the other reads all answers). One clause at L280 would do it: "These counts are over all 300 answers, so they differ from the split above."
- L276, "where more answers are longer than it". Rewrite: "where more answers are over it".
- L278, "so each of the four differences moves toward it". Problem: "it" is the arm without tools, two sentences back for a careful reader. Rewrite: "so each of the four differences moves in favour of the arm without tools".
- L280, "it is no score": see change 10.
- L282, "A sequence is rarely lost in the middle." Rewrite: "A sequence rarely goes wrong in the middle."
- L284, structure. Problem: the IPC 2026 paragraphs (L284 to L288) are about plans but stand under the run-in heading "Sequences of states." Rewrite: add the run-in heading "IPC 2026." at L284, as RQ2 has.
- L286, "Haiku delivers 7 of 35 instances". Problem: a model delivers a plan for an instance. Covered in the rewrite of change 3.
- L286, "Their window is the limit here." Rewrite: "Their window is what limits them here."
- L288, "They explain a result of RQ1." Problem: which result? Rewrite: "They explain why Sonnet and Haiku do not gain on IPC 2026 (RQ1)."
- L288, "the limits of 50 and 150 steps". Problem: one more meaning of "limit". Rewrite: "the thresholds of 50 and 150 steps".

### Results: Token Consumption (L292 to L296)

Verdict: the clearest Results subsection. The second paragraph (L294) gives the finding, the size and the reason in five plain sentences. Reads as written by a person.

- L296, "On IPC 2026 the input of a trial with tools is 2.1 to 22.4 times the input of a trial without tools." Problem: it stands in the paragraph on thinking tokens. Rewrite: no words change; move it to the end of L294.
- L296, "their thinking tokens with tools are 0.03 to 0.51 times those without tools". Problem: a ratio below one written as "times" is slow to read. Optional rewrite: "their thinking tokens with tools are 3\% to 51\% of those without tools".
- L296, "a recount of the stored answers under smaller limits on the output". Problem: a first-time reader cannot tell what is recounted; the phrase returns at L340. Rewrite: "and a recount of how many stored answers stay right under smaller limits on the output".
- L296, "a comparison in money". Rewrite: "a comparison in cost".

### Discussion (L329 to L335)

Verdict: short and to the point. It adds little that RQ3 has not said, and its third paragraph repeats L282 and L286. Change 15 covers L333.

- L329, "The three answers fit one picture." Problem: an announcing sentence with a stock image; the next sentence says the thing itself. Rewrite: delete it and start with "A model that is given the tools falls short of the fixed pipeline in two places: ...".
- L329, "so the planner is a limit as well." Problem: unclear at first reading. Rewrite: "so the planner itself limits what the tools can add."
- L331, "A ceiling does not fully explain the missing gain". Rewrite: "The ceiling does not fully explain the missing gain".
- L331, "A planner returned a valid plan to them in 79 to 102 trials of an arm, and in 21 to 45 of those trials the plan did not reach the answer." Problem: two ranges whose ends do not belong to the same arm (in Table 2, 79 goes with 37 and 102 with 27). Rewrite: "A planner returned a valid plan to them in at least 79 trials of an arm, and in at least 21 of those trials the plan did not reach the answer."
- L333, "The lost sequences fail where the model writes them out. The answer is longer than the cap, or it leaves numeric values out of the first state, and a later state is rarely the first to go wrong. The result on plan simulation is therefore a result about the interface that we tested." **[repeats]** L282 in other words. Also L333 "On IPC 2026, when the planner's plan has more than 150 steps, Haiku delivers a valid plan for 7 of the 35 such instances with the plain message, against 22 without tools." repeats L286; this one is a fair example for a Discussion and reads better than the original at L286.
- L335, "the correctness of a tool is necessary and it is not enough." Problem: a workaround for "but" that reads stiff. Rewrite: "a correct tool is necessary but it is not enough."

### Scope of the Claims (L338 to L344)

Verdict: honest and specific. Each limit is concrete ("we did not run a version with renamed domains"), which is the kind of hedging the author wants. But it is four long paragraphs, the last one has 16 sentences on a secondary benchmark, and at least five sentences repeat the Setup or the Results.

- L338, "The answer key is the output of our own tools. For the plans it agrees with VAL on all 1{,}000 items. On domain and problem files VAL is more lenient than our validator". **[repeats]** L136. The new part is "so ``invalid'' in those two tasks follows the stricter reading" and the Qwen figure; a short lead is enough: "As the Setup says, VAL is more lenient than our validator on domain and problem files, so ...".
- L338, "we did not run a version with renamed domains for these models". Problem: "for these models" suggests that it was run for others. If it was not, delete the three words.
- L340, "The two groups of models ran under different settings, which the Setup gives, so we do not compare the groups." **[repeats]** L146.
- L340, "as a recount of the stored answers under smaller limits shows. The supplement gives it." Problem: "it" is far from "a recount". Rewrite: "as a recount of the stored answers under smaller limits shows (in the supplement)."
- L342, "In the arm with tools the system message tells the model to use the tool, so the shares of trials with a call show how often a model follows that request. An arm whose message does not ask for the tool was run on IPC 2026 only." **[repeats]** L258 and L152. If both stay, use the names: "The plain arm was run on IPC 2026 only."
- L342, "For 15 of the 100 problems no stored answer of any model is right, while at least one answer of a frontier model is the exact sequence and longer than the cap, so on these problems the rule on length may leave no room for a right answer." Problem: 43 words with three clauses, and "stored answer" is new. Rewrite: "On 15 of the 100 problems no answer of any model is right, and at least one answer of a frontier model is the exact sequence but over the cap. On these problems the cap may leave no room for a right answer."
- L342, "On the other two versions Gemini's difference is $+9.5$ percentage points, with an interval from $+2.0$ to $+21.0$, on a subset that we chose after the results were seen and did not test." Problem: the reader cannot tell why this figure is here. It seems to say that under these two versions the tools may help Gemini on plan simulation. If so, say it in a few words before the number.
- L344, "Several limits apply to IPC 2026." Rewrite: "Several limitations apply to IPC 2026."
- L344, "and we looked twice at finished arms of these models before the final run." Problem: I cannot tell what was looked at (results of earlier runs?) or why it matters. No rewrite.
- L344, "The lower count of Qwen3.5-35B with the plain message in Table~\ref{tab:ipc26} rests on one other set, and a memory limit of 8\,GB on the tool server stopped 14 tool calls." Problem: two facts that have nothing to do with each other in one sentence. Rewrite: split at "and": "...rests on one other set. A memory limit of 8\,GB on the tool server stopped 14 tool calls."
- L344, paragraph length. Rewrite: no words change; start a new paragraph at "The three Qwen models were added".

### Conclusion (L347 to L349)

Verdict: clear, and at the right level (no per-model numbers). Reads as written by a person.

- L347, "On the checking tasks, a model that calls the validator and then answers gives the right verdict." Problem: the Introduction says "almost always gives the right verdict" (L104). Here the hedge is gone. Rewrite: "...and then answers almost always gives the right verdict."
- L347, "On plan generation, the tools add where the model is weak without them and calls the planner." Problem: "the tools add" with no object is not idiomatic (also L183, L338; "the tools add nothing" at L104 and L347 is fine). Rewrite: "On plan generation, the tools help where the model is weak without them and calls the planner."
- L349, "The next experiment is one in which the interface converts the simulator's output into the notation of the answer and returns the sequence itself, so that the model does not rewrite it. We did not run it." Problem: the paper ends on a four-word sentence that states the obvious for future work. Rewrite: "The next experiment, which we did not run, is one in which the interface converts the simulator's output into the notation of the answer and returns the sequence itself, so that the model does not rewrite it."

---

## 4. Terminology table

| Thing | Where defined | Variants found (lines) | Suggestion |
|---|---|---|---|
| The main benchmark | L134 (by use, no "we call it") | "Our main benchmark" (L98); "the five-task benchmark" (L134 on); "the benchmark" (L338) | Introduce the name at L98: "Our main benchmark, the five-task benchmark, ..." |
| The three verdict tasks | Never as a group | "both checking tasks" = two (L89); "the checking tasks" = three (L171, L175, L347); "the checking items" (L338) | Define once at L171 as three tasks; fix L89 |
| Item, trial, instance, problem | "item" L134 by use; "trial" never; "instance" by use for IPC and PlanBench | "item" (L98, L134, L136, L177, L266); "trial" (from L89); "instance" (L140 on); "such trials" 10 times | One sentence at L134: an item under one version of the prompt is a trial |
| Arm | L152 | used at L134 before the definition; "arm with tools" (L160, L236, L248, L342); "tool arm" (L152, L160, L324); "with the tools offered" (L152, L185, L236); column heads "none / tools" (Table 1) and "no tools / plain / steered" (Table 2) | Introduce "arm" at L102; one name for the arm with tools |
| Steered and plain message | L152 | "steered", "plain" (L181, L284, L286, L333, Table 2); "a system message that does not ask for the tool", "the message that asks for the tool" (L256); "a message that asks for the call" (L258); "an arm whose message does not ask for the tool" (L342); "plain and steered wording" (L318) | Use the two names everywhere |
| Sequence of states | L89, L94, L134 | "state sequence" (L89); "state trace" (L104); "reference traces" (L164); "the reference" (L274, L280); supplement: "trace", "state trajectory" | "sequence of states" and "reference sequence" only |
| The cap on the answer | L146 as "length limit" | "the limit" (L146); "the cap on the answer" (L268, L274, L276, L342, L344); "the cap" (L274, L278, L280, L333, L342); "the rule on length" (L278, L280, L342); "limits on the output" (L296); "smaller limits" (L340) | "the cap", defined at L146 (change 1) |
| The context window | L130 ("context window"), L146 ("16,384-token window") | "the window" (L146, L270, L274, L276, L286, L342, L344) | Say once that "the window" is the context window |
| "limit" | several | answer length (L146); ten rounds (L146, L189, L276); 120 seconds (L140, L148, L344); thresholds of 50 and 150 steps (L288); "Their window is the limit here" (L286); "the planner is a limit" (L329); "Several limits apply" = limitations (L344) | Keep "limit" for time and rounds; use "cap", "threshold", "limitation" for the others |
| Lost | L264 and caption L236 | RQ3 sense (L264 on); "correctness is lost" (L98); "lose almost nothing", "lose little", "lose more" for the price of not calling (L250); "answers that are lost in these trials" (L260); "lost sequences" before the definition (L187) | Keep "lost" for the RQ3 sense; "costs" at L250 |
| Right, correct, sound, valid | by use | answers and results are "right" (the word appears 44 times in all); tools and results are also "correct" (L89, L94, L96, L100, L104, L120, L124, L335, L347); "sound" tool (L122, L347); "correct result" (L100) against "right result" (L236, L264, L266) | "right" for answers and results; "correct" for a tool; drop "sound" |
| Established | L158 | "established" (14 times); used before the definition at L104; "reliably better" (L164); "no model is better with tools" (L278); "is ahead", "has the tools ahead" (L187) | "established" after L158; plain words at L104; one phrase at L187 |
| The task's tool | L242 ("one tool that fits it") | "the task's tool" (L242, L244, L260, L266, L236); "the right one" (L100, L104, L244); "the right planner" (L250); "the planner that fits the domain" (L244); "the right validator" (L189); "miss" undefined (L246) | Fine as it is; define "miss" |
| Carrying the result | L264 ("carry the result into its final answer") | "deliver its result in the final answer" (L89, L104, L347); "carry" (L264); "reach the answer" (L120, L331, L333, L335, L347); "written out" (L282, L333); "an instance counts as delivered" (L160); "Haiku delivers 7 of 35 instances" (L286) | Acceptable variety; avoid "delivers instances" |
| How the models are reached | L146 | "one API route" (L102, L146); "a unified API server that routes requests" (L146); "served by a host" (L102, L146); "The host" (L340); "the provider" (L146, L292); supplement: "the gateway", "one inference gateway" | One phrase in the paper; the same phrase in the supplement |
| IPC 2026 groups of instances | L140 ("13 sets of 20 instances") | "set" (L140, L181, L344, Table 2) | Say whether a set is a domain |
| Plan | by use | PDDL plan everywhere; "the plan was changed three times" = analysis plan (L162) | "the analysis plan" |
| Question | by use | research question; "a question" of the user (L100, caption L109) | "the user's question" |
| Calls | by use | tool call everywhere; "valid domains that they call invalid", "none of the four calls a valid domain ... invalid" (L177) | "rejects" at L177 |
| The tools as a whole | L130 | "the PDDL planning tools" (L94, L100, L102, L171, L347); "the tools"; "the suite's validator" (L136); "one suite of tools" (L342); "our own tools" (L338) | Fine; replace "the suite's" at L136 |
| Broken, invalid | by use | "broken plans" (L134); "invalid" items (L136); "not valid" (L270); "no valid plan" (L270, L284) | One gloss at first use |
| The rule | L156 | "the rule is the same in every arm" (L156); "the grading rule" (L164); "the rule on length", "the rule" (L278, L280, L342) | "the grading rule" and "the cap" |
| Interval | L158 | "95\% interval" (L158, L179, L236); "95\% confidence interval" (L160); "Wald 95\% interval" (L320) | Fine |
| Points | L158 ("percentage points") | "percentage points" 19 times in the text; bare "points" in Table 2 (column heads and caption L320); supplement captions "in points" | "percentage points" in Table 2 as well |
| PDDL as input | L130 | "PDDL as text", "the files" (L130); "the PDDL text" (L189, L260, L266); "a text that is not the item's" (L266); "the same files" (L344) | "the PDDL text" when the model writes it |

---

## 5. AI-tell inventory

Overall: the paper has very few of the usual tells. I searched the body for em-dashes (none), "X, not Y" reversals (none), "however" (none) and promotional words (none found). What remains is mild and is listed below. The stronger impression is of over-regular plain prose, which is listed last.

**Em-dashes.** Clean in the paper. The supplement has one, inside a prompt that is quoted as sent (S404); it should stay as sent.

**"X, not Y" and "not X but Y" reversals.** Clean.

**Inflated or promotional words.** Clean. The nearest cases are harmless: "a clear reference point" (L98), "far less" (L335), "much better" (L94).

**Lists of three for rhythm.** Clean. The lists of three in the paper carry three real things: "small for a verdict, larger for a plan and largest for a sequence of states" (L264), "follows the PDDL syntax, has every required part, and uses only names that are declared" (L134), "an unbalanced parenthesis, a missing goal, or an action dropped from a plan" (L136). The verdict, plan, sequence pattern is said three times (L104, L264, L333), which is repetition and no tell.

**"What ... is ..." reveals (pseudo-clefts).** Six. Each one alone is fine; six make a pattern.
- L104 "and what varies is whether it calls at all"
- L183 "What the tools add follows the calling."
- L248 "What varies is whether they call."
- L250 "what this costs depends on how good the model is without tools"
- L329 "The gap between the model and the pipeline is what this paper measures."
- L333 "What decides whether a tool's result reaches the answer is its length."

**Short sentences that only announce the next ones.** Keep those that state a finding; the ones below state nothing by themselves.
- L104 "We find the following."
- L118 "Recent frontier models change the picture."
- L140 "The planner shows the difference."
- L189 "The reason is in how its trials end."
- L266 "One step comes before delivery."
- L329 "The three answers fit one picture."
- L349 "Two directions follow."
(For contrast, these short sentences do carry a finding and are good: L264 "A right tool result is not yet a right answer.", L294 "The increase is in the input.", L286 "The loss comes with long plans.")

**Contrast staged with "yet" or "and still".**
- L89 "yet 27--50\% of those trials end in a wrong answer"
- L104 "and still no gain is established"
- L276 "and still lose 27.1--50.0\% of the right sequences"
- L333 "and still a right sequence of states is lost"

**A question inside the text.**
- L158 "is the share of right answers different with tools than without them?"

**Stock words.**
- "increasingly" twice (L89, L96); "A natural response" (L94). Both are ordinary; no change needed unless the author wants them out.

**Signposting.** Light and useful: L171 "We report the result in three parts", L242 "We ask two questions and keep them apart." Keep both.

**Over-regular plainness (the opposite risk).** These are the places where the text sounds mechanical because a rule is applied too evenly.
- No "but" in the whole paper (pattern P-a).
- "The supplement gives ..." 20 times (change 9).
- "made after the results were seen" 8 times (change 10).
- "which gives N trials" four times in a row (L134).
- "It is ... It is ..." (L173).
- "no difference is established" six times and "established" 14 times. This is the defined term and should stay, but two uses in one sentence (L179) can be one.
- "of"-chains in place of a short name: "the cap on the answer", "the rule on length", "the limit of ten rounds", "the trials of an arm", "the 300 trials of an arm", "the states of all 300 answers".
- "necessary and it is not enough" (L335).

**Per section: does it read as written by a person?** Abstract: yes. Introduction: yes. Background: yes. Setup: yes, with the stiffness of L134 and L146. RQ1: yes, but mechanical in L173 and overloaded in L177. RQ2: yes; L242 is the most natural paragraph of the Results. RQ3: yes. Token Consumption: yes. Discussion: mostly; L329 and L333 open with the two most machine-like sentences of the paper. Scope: yes. Conclusion: yes.

---

## 6. Captions and tables

**Title (L53).** "When Do PDDL Tools Help LLMs on Planning Tasks?" Plain, and it states the question of the paper. Keep.

**Figure 1 (L109).** Reads on its own. One fix: "The path from a question to the final answer" has two kinds of question beside "the three research questions". Rewrite: "The path from the user's question to the final answer when tools are offered, and the three research questions. The dashed path is a trial without tools."

**Table 1 (L236).** It can be read on its own for the most part. The caption defines "called", "alone" and "lost" well. Fixes:
- The caption does not give the number of trials per task (300, 360, 600, 3,000, 300). A reader of the table alone cannot judge a share. Add them, for example after "The ten models on the five tasks".
- "Bold: the difference holds after Holm's correction" does not name the test or the level. Rewrite: "Bold: the difference is established (exact sign-flip test over the 20 domains, Holm's correction over the five tasks of a model)."
- "$\dagger$: its 95\% interval excludes zero and it does not hold after the correction." Rewrite: "$\dagger$: the 95\% interval of the difference excludes zero and the difference is not established."
- Column order. The table starts with plan generation. The text always gives the tasks as domain checking, problem checking, plan validation, plan generation, plan simulation (L89, L171). A reader who goes from the text to the table has to search. Same order in both, if the generator allows it.
- Column head "none" means "no tools". Table 2 says "no tools". In the lower half the reader may take "none" for "no call". If the width allows: "no tools".
- "paired on the trial" is clear to a statistician only. It can stay.
- "The frontier and the open-weight models ran under different settings; the rows are not ranked." Needed here. Keep.

**Table 2 (L317 to L324).** It cannot be read easily on its own: the caption has 11 sentences and the table lands on page 9, four pages after its first mention (L181). Fixes:
- "six of the ten API models". "API models" is used nowhere else. Rewrite: "six of the ten models".
- "no tools against two tool arms (plain and steered wording)". Rewrite: "no tools against two tool arms (the plain and the steered message)".
- "in points" and the column heads "points". The author's rule is "percentage points". Rewrite the caption: "in percentage points"; the heads can say "pp" if the width is short, with "pp" explained in the caption.
- Table 1 marks an established difference in bold. Table 2 marks nothing in bold, and the reader has to read the p-values. Use the same marking in both tables.
- p-values are printed as "1", "0.961", "0.0414", "0.00386", "$2.25\times10^{-10}$". Print "1" as "1.000" so that it does not look like a count.
- "Planner plan valid" is a chain of three nouns. Column head: "Planner returned a valid plan".
- "and in some trials it solved up to three more on the instance's own files". Problem: "on the instance's own files" is not clear without the supplement. Rewrite: "and inside the trials, given the same files, it solved three more".
- The caption states "One trial per instance" at the very end, after the reader has needed it. Move it to the first sentence: "...(260 instances, one trial per instance)".
- "The rows are not ranked." Needed here. Keep.

---

## 7. Supplement prose

The supplement is mostly tables, and the short paragraphs between them are plain and clear. The problems are of a different kind from the paper's: it mixes two vocabularies. Passages written new for the supplement use the paper's words. Passages and captions copied from older files ("BEGIN COPIED") use an older vocabulary. The ten worst points, then the list of wording that disagrees with the paper.

1. **Three visible placeholders** (S211, S262, S2175), listed at the top of this report. They print in bold in the PDF.
2. **A wrong quote of the paper** at S221: "...and the commits of the tool suite and the harness." The paper's sentence (L148) ends differently. The first paragraph of the supplement (S59) promises that each section starts with "the sentence of the paper that it supports".
3. **Table S1 (S75 to S86)** uses none of the paper's words: "single-tool-use tasks", "strict success criteria", "correct-by-construction tool", "Graded correct iff (vs. deterministic oracle)", "certified valid", "full state trajectory", "canonical form; no partial credit", "per instance". This is the first table a reader sees. Rewrite of the caption in the paper's words: "The five tasks and when an answer is right. Each task has one tool that fits it (in plan generation, the classical or the numeric planner)."
4. **The caption of the frontier table (S591 to S612)** is about 200 words and carries the old words: "delivered final answers", "Delivered right", "in points", "Right tool, called", "the tool-arm trials", "domain-cluster bootstrap intervals", "one inference gateway, as live requests in both arms", "the weights are hosted", "the output cap applies to the visible answer, an answer over it being counted wrong", "Each model is its own corpus". The same holds for S668 to S681.
5. **"Each model is its own corpus"** appears 11 times (S61 and ten captions). "corpus" is a word of the harness; the paper says "the rows are not ranked". One statement at S61 is enough, in the paper's words.
6. **"trace" against "sequence" inside one subsection.** The subsection is titled "How the Lost Sequences Ended" (S1231) and its caption begins "How the lost traces ended on simulate, tool arm" (S1263), with "Trace differs", "No readable trace", and "the ten-turn limit" (the paper: "the limit of ten rounds"). S478 also has "the reference trace".
7. **The recount paragraphs (S1841, S1843).** S1843 says "as the recount in the section on token consumption shows" inside the section on token consumption, and repeats the quoted sentence above it. The count of pairs changes without a word of explanation: "17 of the 45 pairs" (S1566), "38 of the 45 pairs" (S1755), "14 of the 50 pairs" (S1843).
8. **S1150:** "No differing text is the item's once case is ignored." Hard to parse. Rewrite: "Ignoring the case of the letters does not make any of the differing texts equal to the item's."
9. **The first change of the analysis plan (S467)** packs seven rules into one paragraph. "On long answers the validator of the tool suite did not end." Rewrite: "On long answers the validator of the tool suite did not finish." The sentence "Gemini, which the first plan listed, is not analysed on this benchmark." raises a question (why?) that nothing answers.
10. **The PlanBench caption (S961 to S972):** "tools against matched no tools", "whose delivered plan validates", "in points", "Each model ran at its single-task settings". Rewrite of the first sentence: "PlanBench plan generation, all ten models, with tools and without."

Smaller points: S164 "101 are different" should be "101 are distinct". S1106 "An extra call is no error in itself" should be "An extra call is not an error in itself". S913 and S914 are two unconnected sentences set as one paragraph. S1102 says "the simulation tool" where the paper says "the state simulator". S254 "a commit identifier can be searched" is clear but tells the reader that something is being held back; "to keep the submission anonymous" says the same more simply.

**Wording that disagrees with the paper for the same thing**

| Paper | Supplement |
|---|---|
| "sequence of states", "reference" | "trace", "lost traces", "reference trace", "state trajectory" (S86, S478, S1263 to S1272) |
| "the limit of ten rounds" | "the ten-turn limit" (S1271) |
| "length limit", "the cap on the answer", "the rule on length" | "output cap" (S610, S1267), "answer cap" (S471, S678), "limits on the output" (S1836), "the rule on length waived" (S1321) |
| "one API route, a unified API server that routes requests" | "the gateway" (S248, S467), "one inference gateway" (S608), "the same inference gateway" (S676) |
| "the arm with tools", "with the tools offered" | "tool arm", "tool-arm trials", "+tool", "no-tools" (S591 to S612, column heads) |
| "percentage points" | "in points" (S597, S966), "Points" (S2199, S2227) |
| "made after the results were seen" | "post hoc, descriptive" (S1643) beside the long form elsewhere |
| "the rows are not ranked" | "Each model is its own corpus: the rows are not ranked against each other" |
| "right", "the validator accepts it" | "Delivered right", "certified valid", "matches the oracle", "plan validates" |
| "open-weight models served by a host" | "hosted open-weight models" (S961); and for the frontier models "the weights are hosted" (S610) |
| "the five-task benchmark" settings | "single-task settings" (S970) |
| task names in words | "solve", "validate\_domain", "validate\_problem", "validate\_plan", "simulate" (explained at S61; captions mix both, for example S1017 "On solve the task's tool is the planner") |
| "the state simulator" | "the simulation tool" (S1102) |
| "a bootstrap that resamples whole domains" | "domain-cluster bootstrap" (S604, S675) |

---

## 8. What is already good and should not be touched

- **The title** and the three research questions as worded at L100.
- **Introduction, first two paragraphs (L94, L96).** They move from the tools to the models to the gap in six plain steps. Only the two small rewrites above.
- **The Tools subsection (L130).** Its last two sentences ("returns every predicate ... The model therefore has to convert the simulator's output and cannot copy it.") set up RQ3 exactly.
- **The opening of RQ2 (L242)** and **the opening of RQ3 (L264).** "We ask two questions and keep them apart." and "A right tool result is not yet a right answer. The model still has to carry the result into its final answer." These sound like the author and say the science first.
- **L244**, where the method is explained before the number ("To see this we set aside the trials with no call...").
- **Token Consumption, second paragraph (L294).** Finding, size, reason, in that order.
- **The summary of RQ3 (L282).** Keep it as the one place that draws the conclusion on plan simulation.
- **The statistics in plain words (L158, L160).** A reader from another field can follow the bootstrap, the test and the correction.
- **The specific hedges in the Scope** ("we did not run a version with renamed domains", "Each trial was sampled once, so we do not measure how much a result changes from run to run", "We did not test an interface that does the conversion"). They are concrete and short. The section needs fewer repeats; its wording does not need to be softer.
- **The run-in headings of RQ2 and RQ3** (PlanBench., IPC 2026., Verdicts., Plans., Sequences of states.). RQ1 should get the same.
- **The plain register as a whole.** Do not replace it with standard academic phrasing. The fixes above are about names, pronouns, the order of sentences and the layout of numbers.
