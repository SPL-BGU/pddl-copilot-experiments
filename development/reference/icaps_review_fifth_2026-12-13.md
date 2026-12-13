# ICAPS 2027 main-track review, fifth read, 2026-12-13 (after the cut to 8 pages)

Reviewed: `paper/main.tex` and `paper/main.pdf` (10 pages, content ends on page 8), `paper/supplement.tex` and `paper/supplement.pdf` (40 pages, Tables S1 to S46).
Method: the `icaps-reviewer` skill, full-paper mode. I formed my own view first and read the fourth review after.
Line numbers: "main l.N" is `paper/main.tex`, "supp l.N" is `paper/supplement.tex`.
Each fix is marked **wording today**, **recount** (a new count on stored answers, no model is run) or **needs a new run**.

## What I verified and what I did not

Verified by me:
- All 10 pages of `main.pdf` read as images. Content ends on page 8 and the references start on page 8. No "??", no placeholder, no `\resizebox` in `main.tex`.
- All of `main.tex` read. All of `supplement.tex` read, except the rows of Tables S37 to S40 (the priced ratios and the recount tables), of which I read the captions and the text only.
- Supplement PDF pages 1, 2, 20, 21 and 22 read as images. The other pages I read in the tex only.
- Table 1 of the paper against Tables S13 to S16 by script: all 300 cells, every bold mark and every dagger agree, and every share agrees with its count.
- About 120 further numbers of the paper against the supplement tables by hand (listed in Section A.5). The counts of the paper that are in no supplement table I checked against `development/NUMBERS.md` (449 of 450, 337 of 350, 347 of 363, the plan-length counts of IPC 2026, 85/75/73 and 60/47/48, 190 to 232).
- The diff of the cut commit (`3ec30f9`), sentence by sentence, for dangling references.
- PDF metadata of both PDFs, and a text search of both PDFs for names, institutions, URLs, paths and host names.
- Every `\cite` key of `main.tex` exists in `refs.bib`. `tests/test_paper_copies.py` passes.

Not checked:
- The references against Crossref or arXiv. `uvx` is not installed here, so `paper-preflight` did not run. Five entries are dated 2026 and I cannot confirm them. Run the check before submission.
- The data archive. It is not built in this worktree. I read the head of `tools/release/build_supplement_archive.py` only. It masks the arXiv identifier of the prompt and scans for names, by its own description. I did not run it.
- The stored answers themselves. I recomputed nothing from `results/`.
- Whether `olam-compatible` (supp l.212) is a folder of the authors' own group.
- The identifier `qwen/qwen3-5-397b-a17b` (supp l.245), which has a hyphen where the other identifiers have a dot.
- Sixteen of the 40 supplement pages as rendered images (tables may be cut or overlap there; the log shows one overfull page box, on page 1, which looks fine).

---

## A. Supplement checks

### A.1 Does each `\supports` line rest on the subsection under it?

All 31 lines are supported by the table or text under them. Three need a small fix.

| supp line | Quoted sentence (short) | Supported by | Verdict |
| --- | --- | --- | --- |
| 68 | lists the changes, reports VAL | Tables S2 to S4, Section 1.3 | Yes |
| 177 | 20 domains, ten and ten, five problems | Table S5 | Yes |
| 224 | identifiers, dates, names and sources, planner versions, hardware | Table S6, supp l.259, l.265; the domains are in Table S5 of Section 1 | Yes, but the text under the line never points to Table S5 (fix S5 below) |
| 269 | three versions, the spread | Tables S7, S8 | Yes, but the label says "Models". The sentence is in "Tasks and Test Items" (main l.100). Fix S1 |
| 371 | the messages as sent | Tables S9, S10 | Yes. One arXiv identifier is shown as "[citation]", and the caption says so |
| 453 | bootstrap over domains, sign-flip test | supp l.456 to 462 | Yes |
| 466 | three changes of the IPC plan | supp l.468 to 474 | Yes |
| 478 | counter ignored, at most 4.3 points | Tables S11, S12 | Yes. Largest move is Gemini, 4.3. I recomputed all four frontier rows from Table S12 |
| 551 | interval of every share and difference | Tables S13, S14 | Mostly. The "alone" and "lost" shares have no interval there |
| 781 | Qwen direction of errors, counts for all nine | Table S17 | Yes |
| 836 | VAL accepts every accepted invalid item but one; 13.9, 9.4, 3.5 | Tables S18, S19 | Yes |
| 904, 906 | PlanBench drops of 4.3 to 7.0; 34.0% and 56.2% | Table S20 | Yes |
| 980 | what varies is whether they call | Table S21 | Yes |
| 1019 | 37 of Haiku's 47 misses | Table S22 | Yes |
| 1058 | at least 166 and 179 | Table S23 | Yes |
| 1092 | 135 to 245, the plan validator, lost answers | Tables S21, S22, S24 | Yes |
| 1141, 1143 | 41, 17, 57, 10; Nemotron 1,079 | Table S25 | Yes (380 + 355 + 344 = 1,079) |
| 1228 | lost sequences by how the trial ended | Table S26 | Yes |
| 1273 | Sonnet from -7.3 to -16.3 | Tables S27, S28 | Yes |
| 1351 | 15 of the 100 problems | Tables S29, S30 | Yes (79 + 15 + 6 = 100) |
| 1415 | at most 8 answers | Table S31 | Yes (1, 8, 3, 6) |
| 1463 | second version; Gemini +9.5 | Tables S32, S33 | Yes |
| 1551 | counts, money, recount | Tables S34 to S40 | Yes |
| 1830 | long thinking, the recount | supp l.1833, Tables S38, S40 | Yes. The paragraph at supp l.1835 refers to itself (fix S4) |
| 1998 | input 2.1 to 22.4 times | Table S41 | Yes |
| 2088 | 99 from one run; three more in the trials | supp l.2092, Tables S43, S44 | Yes (8 + 11 + 3 = 22 trials, as in Table S43) |
| 2160 | without the one set the drop is not established | Table S45 | Yes (0.253 and 0.0265; Holm 0.053) |
| 2194 | 14 stopped calls; Qwen3.5-35B rests on one other set | supp l.2196 to 2198, Table S46 | Yes |

### A.2 Everything the paper says "the supplement gives"

| main line | Promise | Where in the supplement | Kept? |
| --- | --- | --- | --- |
| 100 | the spread across the versions | Tables S7, S8 | Yes |
| 102 | the changes; VAL on domain and problem files | Tables S2 to S4; supp l.167 to 173 | Yes |
| 112 | each model's identifier | Table S6 | Yes |
| 112 | the dates of the runs | Table S6 | Yes |
| 112 | names and sources of the 20 domains | Table S5, supp l.218 | Yes |
| 112 | versions of the planners | supp l.259 | Partly. Unified Planning 1.3.0 and the two wrapper packages. Not the release of Fast Downward or of ENHSP |
| 112 | the hardware | supp l.265 | Yes (new since the fourth review) |
| 112 | benchmark files, prompts, tool descriptions, result of every trial "as supplementary material" | the data archive | Not checked. The tool descriptions are not in the supplement PDF |
| 116 | the messages of every task as sent | Tables S9, S10 | Yes |
| 124 | the three changes of the IPC 2026 plan | supp l.464 to 474 | Yes |
| 126 | both grades for the cost counter | Tables S11, S12 | Yes |
| 133, 199 | the interval of every share and difference; "every interval and count" | Tables S13 to S16 | Mostly. No interval for "alone" and "lost" |
| 139 | wrong verdicts, counts for all nine models | Table S17 | Yes |
| 149 | PlanBench table | Table S20 | Yes |
| 209 | counts of the two kinds of miss | Table S22 | Yes |
| 215 | the planner-call share of every model on PlanBench | Table S20, last column | Yes |
| 217 | IPC 2026 planner calls for each model | Table S23 | Yes |
| 219 | extra calls and the answers lost in them | Tables S21, S22, S24, supp l.1101 | Yes |
| 225 | called and no right result, every model and task | Table S25 | Yes |
| 233 | lost sequences by how the trial ended | Table S26 | Yes |
| 237 | the four differences without the cap | Table S28 | Yes |
| 239 | where a sequence goes wrong | Tables S31, S32 | Yes |
| 255 | tokens per model, task and arm; money; recount | Tables S34 to S40 | Yes |
| 297 | the recount under smaller limits | supp l.1833, Tables S38 to S40 | Yes |
| 301 | Qwen3.5-35B and the one set | supp l.2196, Table S46 | Yes |

No promise is unfulfilled. No "[To be added]" is left in the PDF (the macro `\gap` is defined at supp l.45 and never used).

Counts that are in the paper and in no supplement table (not promised, so not a broken promise, but a reviewer cannot check them): the right answers in trials with no call on plan validation (main l.213); "19 and 13 of them over the cap" (main l.227); "11 of them" (main l.229); "more than half ... no room left" (main l.229); all IPC 2026 counts by plan length, "41 to 81", "85, 75, 73" and "60, 47, 48" (main l.245 to 247); "190 to 232" (main l.301); the median of 11.5 actions (main l.100). All of these that I looked up agree with `NUMBERS.md`.

### A.3 Counts that left the paper today

- **Wrong verdicts by direction, all models.** Table S17 (supp l.801 to 821) holds them for all ten models in both arms. The cut figures are there: Gemini 26, Haiku 31, Sonnet 1 valid domains rejected; GPT 64 and 3, Haiku 24, Sonnet 12 on problem checking. Kept.
- **The reading of the first state.** supp l.1418 holds the two cut sentences ("In most of these answers the predicates of the first state are right and its numeric part is not. No such answer holds a wrong numeric value."). Tables S31 and S32 hold the counts (12 for Gemini, 41 to 74 for the others; "a value differs" is 0 for the four frontier models). Kept.

### A.4 Double-blind

Nothing in either PDF names an author, an institution, a repository URL, a path, the gateway or the host. The only URL is the Model Context Protocol announcement in the reference list. Metadata: `main.pdf` holds "TeX" and "pdfTeX" only. Points to act on or check:

1. `supplement.pdf` carries the pdfTeX banner ("TeX Live 2026"). It names no one. `main.tex` suppresses it (main l.48) and the supplement does not. Fix S6.
2. Table S5 caption (supp l.212) names two folders, `olam-compatible` and `patty`. `patty` is a third-party repository. I could not tell where `olam-compatible` comes from. If it is a folder of the authors' group, it identifies them. Omer should check.
3. `paper/figures/intro_schematic.pdf` carries a creation date with the time zone "+02'00'". It does not reach `main.pdf`. It matters only if the source files are uploaded. Do not upload sources, logs or `.fls` files (the logs print a home path).
4. The steered message cites an arXiv paper, shown as "[citation]" (Table S9). The release script says it masks the identifier in the archive. Not verified.
5. The tool suite can be found by search ("seven tools", "a tool that saves a plan", "release 0.1.5 of a validation library built on Unified Planning"). Hard to avoid. Noted only.
6. First person is used for software ("our validator"), never for a cited paper.

### A.5 Numbers that differ between the paper and the supplement

I found one real difference and no other.

- **29 against 28.** main l.239 and supp l.1418 say that 29 to 44 answers "have every state right and are wrong because of the cap only". Table S31 gives 44, 36, 29, 35. Table S27 says that waiving the cap makes 44, 36, **28**, 35 answers right (supp l.1296: Haiku, tools, 28 exact sequences over the cap). So for one Haiku answer the cap is not the only thing wrong. The same gap exists without tools: Haiku 41 against 37, Sonnet 63 against 62. `NUMBERS.md` has both sets of counts, from two different readings, and does not explain the gap. The fourth review raised this (its F15). Still open. Fix S3.

Checked and equal: all of Table 1; Table 2 against Table S45 and Table S43; the abstract's 287 to 298 and 27 to 50%; 98.0 to 99.7; 13.0 and 16.7; 1.97 to 9.65; 6.7 to 26.8 (recomputed from Tables S35 and S36: 9,800 / 1,457 and 31,680 / 1,182); 0.03 to 0.51; 2.1 to 22.4; the VAL counts (10 of 20, 44 of 100, 184 of 238, 330 and 462 pairs); 83.3%; the shares of main l.207 recomputed from Table S21 (97.7, 95.7, 83.1, 98.3, 86.4 to 94.7); "all such trials but two"; 195 of 232 and 193 of 216; the PlanBench shares; 3 of 1,200 and 2 of 1,200; 17 and 260, 166 and 179; 50 to 70, 63, 51; 102 and 72; 18.8, 14.7, 40.1, 38.2; 15 of 100; +9.5; 77 to 99 (from Table S43); -4.17 and -8.33 with 0.253 and 0.053.

### A.6 Exact fixes for the supplement

| # | supp line | What is wrong | Proposed replacement |
| --- | --- | --- | --- |
| S1 | 269 | The label names the wrong section of the paper. The quoted sentence is in "Tasks and Test Items" (main l.100). | `\supports{Tasks and Test Items}{Every item is asked under three versions of the prompt, and each of these is one trial (the supplement gives the spread across the versions).}` |
| S2 | 261 | The validator fault is stated with no size. A reader cannot tell how many graded answers it touches. The paper does not mention it at all. | After "We did not grade the answers again." add either the count from a recount of the stored answers, or: "We did not count the answers that this affects. The fault can touch a plan that the model wrote itself, in its answer or in a tool call, on the problems of these two domains." (`NUMBERS.md` l.565 and l.854 describe the fault for the older corpora: it hit plan generation without tools and the plan-validation and simulation calls. I found no count for the hosted runs.) Also add one sentence to the paper (item 4 of Section C). |
| S3 | 1418 and the caption at 1457 | "29 to 44 answers have every state right ... so they are wrong because of the cap only" disagrees with Table S27, where 28 of Haiku's answers become right. | In l.1418: "For each of the four models, 29 to 44 answers have every state right and are complete and over the cap. Table~\ref{tab:rq3-waived-arms} counts 28 to 44 of them as the exact sequence." In the caption add: "This reading compares the states only, so its counts can be above the exact sequences of Table~\ref{tab:rq3-waived-arms} (Haiku 41 against 37 without tools and 29 against 28 with tools; Sonnet 63 against 62 without tools)." Confirm the reason for the gap in the stored answers first. Change main l.239 in step (item 12 of Section C). |
| S4 | 1835 | The paragraph is inside the section on token consumption and says "as the recount in the section on token consumption shows". It also repeats the Scope sentence. It uses "50 pairs" where the rest of the section uses "45 pairs", with no word on why. | "Under a limit of 1{,}024 tokens a call that carries the PDDL often does not fit. The arm without tools is then ahead in 14 of the 50 pairs of a model and a task, against 4 as run (ten models; the counts of 45 pairs above leave out Nemotron-3-Nano-30B)." Check that 45 is indeed the nine models. |
| S5 | 255 | The `\supports` line above promises the names and sources of the domains, and the text does not say where they are. | Start the paragraph with: "Table~\ref{tab:domains} gives the names and sources of the 20 domains." |
| S6 | 34 | The PDF carries the pdfTeX banner. | Add `\pdfsuppressptexinfo=-1` after `\pdfinfoomitdate=1`, as in main l.48. |
| S7 | 212 | Folder names `olam-compatible` and `patty` as sources. | If third-party: cite the collections. If `olam-compatible` is the group's own folder: write "a public collection of classical benchmark domains" and drop the name. |
| S8 | 483 | Not wrong. It says that with the counter ignored the interval lies below zero for GPT and Sonnet. The paper (main l.126) says only that no model is reliably better with tools. | No change in the supplement. Optional in the paper: "and for GPT and Sonnet the interval then lies below zero". |
| S9 | 544, 973, 1134, 1546 (`\clearpage`) | Page 21 of the PDF holds two lines of text and is otherwise empty. Table S1 prints above the opening paragraph on page 1. | Cosmetic. Remove the `\clearpage` at l.1546 or let the two lines join the next page. |

---

## B. The review

### B.1 Verdict

- **Overall: 0 (Borderline).** Confidence 4 of 5. Simulated AC recommendation: Borderline, more likely reject than accept at a selective main track. Venue fit: borderline between the main track and a workshop.
- I expect the scores to spread from -2 to +1. A reviewer from LLM-for-planning can give +1 for the split into calling and delivery and for the disclosure. A classical-planning reviewer can give -1 or -2: the main finding is close to a truism, three tasks are graded by the tool that is offered, and the simulation result is about one interface and one grading rule.
- One point above the fourth review, because the page limit now holds, the placeholders are gone, and several wording fixes are in. The scientific risks are unchanged.

**Overall perception.** The paper measures something real that prior work fixed by design: whether a model calls a sound planning tool and whether the tool's result reaches the delivered answer. The design is paired, the unit of analysis is right, and the paper reports its own faults. The strongest reason to accept is this decomposition on a large, carefully analysed set of trials, with IPC 2026 as a hard case. The strongest reason to reject is that the most striking result (27 to 50% of correct simulator results lost) is produced largely by the authors' own choices: a length cap that the model is not told about, one prompt version that does not ask for the numeric part, and a simulator output that must be retyped. What survives those choices is a weaker and less surprising statement.

### B.2 Scorecard (indicative)

| Criterion | Score | Reason |
| --- | --- | --- |
| Overall | 0 | Solid and honest. The headline is partly an artifact and the framing is thin for the main track. |
| Significance | 2/4 | The calling and delivery split is useful. Small public domains; one tool suite; one interface. |
| Soundness | 3/4 | Careful statistics and disclosure. Confounds remain: the steered message, the cap, the key that is the tool, one sample per trial. |
| Novelty | 2/4 | Delivery measured apart from calling is new for PDDL tools. No new method. |
| Clarity | 3/4 | Plain and precise. Very dense in counts. A few sentences lost their antecedent in the cut. |
| Reproducibility | 3/5 | Prompts, identifiers, dates and hardware are in the supplement, little of it in the main text. The gateway and the host are not named. One sample per trial. |
| Confidence | 4/5 | I checked the tables against the text. I did not see the archive. |
| Ethics | 1/5 | Not applicable. |

### B.3 Summary of contributions

The paper asks whether an LLM that is given sound PDDL tools (two planners, three validators, a state simulator, a plan-saving tool, over MCP) delivers better final answers than the same LLM without them. Ten models answer the same 4,560 trials per arm on five tasks over 20 domains. Plan generation is also tested on PlanBench and on the numeric track of IPC 2026. Three questions are separated: does the delivered answer improve, does the model call the right tool, and does a correct tool result reach the answer. The claims: the tools help the checking tasks and, for weaker models, plan generation; they do not help the frontier models on plan generation, also on IPC 2026; they help no model on plan simulation; and a trial with tools uses 2 to 10 times the tokens.

### B.4 Strengths

- Paired trials, a bootstrap over whole domains, an exact sign-flip test over domains and Holm's correction per model (main l.120). The unit of analysis is stated for each benchmark (main l.122).
- Disclosure well above the norm: the cost counter (main l.126), the cap regraded (main l.237), the prompt version without the numeric part (main l.299), the IPC set with a solution in a comment (main l.145, Table 2), the three plan changes (supp l.464).
- The answer key is checked against VAL, and the paper says where VAL is more lenient and shows that the three established frontier gains hold where both agree (main l.141).
- A real diagnosis of the simulation failures (Tables S26, S31, S32). Few papers in this area go so far.
- A current, hard benchmark with the planner-alone count stated and the planner inputs audited (Tables S43, S44).
- The paper and the supplement agree. I found one count that differs by one.

### B.5 Weaknesses

**Major (can drive a reject)**

W1. *The simulation headline is shaped by the harness.* Abstract (main l.55), RQ3 (main l.231 to 241). The cap grades a complete and correct frontier answer wrong (main l.110). The prompts do not tell the model the cap (Tables S9, S10). Without the cap the lost share is 14.7 to 40.1% (main l.237). All of GPT's and Gemini's answers with tools that leave numeric values out came under the one prompt version that does not ask for them (Table S32). The abstract gives only the figure under the cap and one cause. The body is honest about it; the abstract is not yet. Fix window: wording today. The clean test (an interface that returns the answer format) needs a new run.

W2. *Three of five tasks are graded by the tool that is offered, and the main finding is near a truism.* Setup (main l.102) now says so plainly, which helps. Still, "a tool helps only when the model calls it and delivers its result" (main l.55, l.304) is what a reader expects. Half of the invalid domains and 44 of 100 invalid problems are invalid only under the authors' reading (main l.102). The paper does not say why GPT rejects 81 of 300 valid domains (main l.139). Fix window: framing today; the reason for GPT's rejections is a reading of stored answers (recount).

W3. *The arm with tools also instructs the model.* The Arms (main l.116). The system message says that LLMs cannot do the task reliably and tells the model to use the tool, by kind. The abstract and the introduction say "offered" (main l.55, l.68). RQ2 admits it in one sentence (main l.217). The only arm without the instruction is on IPC 2026, where GPT calls a planner in 17 of 260 trials. The fall in thinking tokens with tools (main l.255) may come from the message. Fix window: wording today; a plain arm on the five-task benchmark needs a new run.

W4. *Venue fit.* Small, public, unrenamed domains that the frontier models solve at 98 to 99.7% without tools (main l.295). One planner configuration with 120 seconds, which solves 99 of 260 IPC instances while GPT delivers 238 with no tool. A reviewer can read the IPC result as "a weak tool" and not as "tools do not help". Fix window: framing today.

**Moderate (will be raised; answerable in a response)**

W5. *A known fault of the grader is in the supplement only.* supp l.261: the validator rejects a valid plan that keeps the capital letters of a declared name, in two domains; answers were not regraded. The main paper says nothing, and no size is given. It can lower a grade wherever the model writes the plan itself, which is mostly the arm without tools on plan generation. Fix window: one sentence today; the size is a recount.

W6. *One sample per trial at provider default temperature* (main l.110, l.297). The call asks for several runs and a measure of spread. The spread across the three prompt versions is the only measure, and it is in the supplement only. On plan simulation with tools it is 16 to 23 points for three frontier models (Table S7), larger than every difference between the arms on that task. Fix window: one sentence today; more samples need a new run.

W7. *IPC 2026 statements that outrun the data.*
  - "Room to improve" for two frontier models (main l.55, l.70). Sonnet already delivers 85 of the 99 instances that the planner solves (main l.247), so the planner can add about 14 instances, and the interval's half-width is about 6.4 points. The room is real for Haiku only.
  - The counts by plan length (main l.245) include the set whose files hold a solution. On that set the planner returns a valid plan in all 20 trials of each arm for Haiku and Sonnet (Table 2 against Table S45), Haiku delivers 10 without tools and 2 and 1 with tools. If these plans are among the long ones, part of "22 without tools against 7 with tools" is copying from the comment. The paper does not say.
  - Qwen3.5-122B's gain (main l.145) is against an arm in which most answers end at the cap. Only the Scope says so (main l.301).
  - Qwen3.5-35B's drop with the plain message is established by the paper's own rule (Table 2, 0.0425) and RQ1 does not mention it.
  - No reason is given for running six of the ten models (main l.104). The call asks for stated selection criteria.
  Fix window: wording today; the plan-length counts without the set are a recount.

W8. *"Length decides" is stated as a cause.* Discussion (main l.290). Length is tied to the task and to the conversion step. Inside plan generation the evidence is post hoc bins, strong for Haiku, weak for Sonnet, absent for GPT (1 of 95 lost). "The long plans of IPC 2026 are the ones that are lost" is not true of GPT. Fix window: wording today.

W9. *Open-weight results with tools are shaped by the 16,384-token window* (main l.110, l.233, l.245). Disclosed. A reviewer will still say that the Qwen losses measure the window. Fix window: none needed beyond what is there; a larger window needs a new run.

W10. *PlanBench.* "The large gains follow the calling" (main l.147) is now correct. The body still leaves out that Qwen3.6-35B and Qwen3.5-35B gain on Mystery Blocksworld with almost no call (Table S20, adjusted p 0.045 and 0.002). The tool-arm message says both "call the tools" and "the very first characters of your answer must be [PLAN]" (Table S9), which may itself suppress calls. Fix window: wording today.

W11. *Reproducibility in the main paper.* The call expects identifiers, dates, hardware and operating system in the main text. They are in the supplement (Table S6, supp l.265). The gateway and the host are not named anywhere, and the host's build of the weights is unknown (main l.297). Fix window: one sentence today for the dates and the machine.

**Sentences that lost their support or antecedent in today's cut**

C1. main l.301, "rests on one other set". "Other" pointed to the Scope sentence on the set with a solution in a comment, which was cut. Nothing in the paragraph is the first set now.
C2. main l.299, "one way of offering it, the steered message". The next sentence ("The plain arm was run on IPC 2026 only") was cut. As it stands the sentence contradicts the plain arm of Table 2.
C3. main l.239, "it is usually the first one, and what is wrong in it is the numeric part". The cut removed "In most of these answers". The statement is now absolute. Table S31: the first state differs in the numeric part only in 29 of 47 answers for Haiku and 53 of 74 for Sonnet.
C4. main l.145, "the one set whose problem files hold a solution in a comment". This is now the only explanation of the set in the text, with a definite article and no pointer. The Scope sentence that explained it and pointed to the supplement was cut.
C5. main l.139, "an answer of ``valid'' every time scores 83.3%". The sentence with 300 valid and 60 invalid trials was cut. The figure can be derived from main l.100 but is not stated.
C6. main l.295, "we did not run a version with renamed domains for these models". "For these models" implies that such a version exists for other models, which are no longer in the paper.

No dangling `\ref`, no "??" and no orphan citation: the two cut Background sentences took their citations with them, and every remaining key resolves.

**Minor**

- main l.64: "would answer every item correctly". Scope (main l.299) says that for 15 problems the cap may leave no room for a right answer. The two disagree.
- main l.70: "a model that calls a tool almost always picks the right one". On plan generation the share is 83.1% for Haiku and 86.4% for one Qwen model (main l.207).
- main l.100: "one invalid problem for each valid one" reads as a twin of each problem. The five invalid problems of a domain are all made from its first problem (supp l.96).
- main l.133 and the caption of Table 1: "every interval". The "alone" and "lost" columns have none.
- Table 2 pairs a Wald interval with an exact test, so they can disagree (the dagger row).
- main l.124: "fixed in writing before the answers were read" cannot be checked from the submission.
- The two groups "are not compared" (main l.110), yet every paragraph sets them side by side.
- Thought of Search (Katz et al.) is no longer cited. A reviewer from that group may notice.

### B.6 Questions for the authors

1. Is the model told the cap on the answer? What are the abstract's simulation figures without it?
2. On the two prompt versions that name the numeric part, with the cap waived and the cost counter ignored, how many simulation answers are right in each arm for each frontier model?
3. Why does GPT reject 81 of 300 valid domains without tools? Is its reason wrong under PDDL?
4. How many graded plans does the capital-letter fault of the validator touch, per model and arm?
5. Do the IPC 2026 counts by plan length hold without the set whose files hold a solution?
6. Why six of the ten models on IPC 2026, and why not Gemini?

### B.7 What cannot be done before the deadline (needs a new run)

An interface that returns the answer format; a tool arm without the instruction on the five-task benchmark; more than one sample per trial; renamed domains for these models; a stronger planner configuration or the competition's time limit on IPC 2026; a larger window for the open-weight models.

---

## C. Top issues of the paper, ranked by risk of rejection

| # | Place | Problem | Fix | Kind |
| --- | --- | --- | --- | --- |
| 1 | main l.55 (abstract), l.110 | The simulation figure is given only under the cap, with one cause; the reader is not told that the model does not know the cap. | Abstract: "Still, 27--50\% of those trials end in a wrong answer under our cap on the answer's length, and 15--40\% without it, because the model must convert the sequence and write it out in full." Setup, after "Such an answer is graded wrong, whatever it contains.": "The model is not told the cap." | wording today |
| 2 | main l.55, l.304 | The main finding reads as a truism, and three tasks are graded by the offered tool. | Lead with what is measured for the first time (calling and delivery, each on the delivered answer, when the call is left to the model). Give GPT's reason for rejecting valid domains from a sample of stored answers. | wording today; the reason is a recount |
| 3 | main l.55, l.68 | "Offered" hides that the system message tells the model to use the tool. | Introduction: "once with the PDDL planning tools offered and a system message that tells the model to use them". One clause in the abstract if room allows. | wording today (a plain arm needs a new run) |
| 4 | main l.295 to 299 (Scope); supp l.261 | The validator's capital-letter fault is in the supplement only, with no size. | Scope: "The validator rejects a plan that writes an object name with the capital letters of its declaration, which can happen in two of the 20 domains; we did not grade the answers again (supplement)." Add the count if a recount is made. | wording today; the count is a recount |
| 5 | main l.297 | One sample per trial; the only measure of variation is in the supplement. | After "from run to run.": "Across the three versions of the prompt, the share of right answers on plan simulation with tools differs by 3 to 23 percentage points for the frontier models (supplement)." | wording today (more samples need a new run) |
| 6 | main l.55, l.70 | "Room to improve" for two frontier models overstates Sonnet's room. | Abstract: "even on harder IPC 2026 instances, which two frontier models do not all solve". Or name Haiku only. | wording today |
| 7 | main l.245 | The plan-length counts may include the set with a solution in a comment. | State whether they do. If they do, give the counts without it or add "these counts include the set whose files hold a solution". | recount, then wording |
| 8 | main l.301 | "one other set" has no antecedent (cut C1). | "The lower count of Qwen3.5-35B with the plain message in Table~\ref{tab:ipc26} rests on a single set of 20 instances (in the supplement)." Then update the quote at supp l.2194. | wording today |
| 9 | main l.299 | "one way of offering it, the steered message" contradicts the plain arm (cut C2). | "We tested one suite of tools. Outside IPC 2026 we tested one way of offering it, the steered message." | wording today |
| 10 | main l.239 | "what is wrong in it is the numeric part" is absolute after the cut (C3). | "When a state is wrong, it is usually the first one, and in most of these answers only its numeric part is wrong." | wording today |
| 11 | main l.290 | Length stated as the cause; "the long plans of IPC 2026 are the ones that are lost" is not true of GPT. | "In our data a result reaches the answer less often the longer it is. Length is tied to the task here, so we cannot separate the two. For Haiku and Sonnet the order also holds inside plan generation, on the long plans of IPC 2026." | wording today |
| 12 | main l.239; supp l.1418 | 29 against 28 (Section A.5). | "For each of the four models, 28 to 44 answers are the exact sequence and are wrong because of the cap only." (Table S27.) Change supp l.1418 in step, fix S3. | wording today |
| 13 | main l.145 | The set with a solution is introduced with no explanation or pointer (C4); Qwen3.5-122B's gain is against a capped arm; Qwen3.5-35B's established drop is not mentioned. | "One of the 13 sets has problem files that begin with a comment giving a solution. Without it, this drop is no longer established (supplement)." After "Qwen3.5-122B gains.": "Its arm without tools is limited by the cap (see Scope)." | wording today |
| 14 | main l.147 to 149 | PlanBench: two established gains without calls are left out; the "[PLAN] first" clause may suppress calls. | Add: "Qwen3.6-35B and Qwen3.5-35B also gain 1.5 and 1.8 points on Mystery Blocksworld with almost no call." Scope: one sentence on the clause. | wording today |
| 15 | main l.104 | No reason for the six models on IPC 2026. | One clause with the criterion, if it can be stated without naming a dropped model's results. | wording today |
| 16 | main l.112 | Dates, machine and operating system are in the supplement only. | "The requests were sent between 2 and 12 December 2026 from one laptop, on which the tools also ran." | wording today |
| 17 | main l.64 | "would answer every item correctly" against the 15 problems of main l.299. | Add "apart from the cap on the answer's length in plan simulation". | wording today |
| 18 | main l.295 | "for these models" (C6). | Drop the three words. | wording today |
| 19 | main l.139 | 83.3% without its base (C5). | "On domain checking 300 of the 360 trials show a valid domain, so an answer of ``valid'' every time scores 83.3\%". | wording today |
| 20 | main l.133, l.199 | "every interval". | "the interval of every share of right answers and of every difference". | wording today |

Page 8 has room for these: the Conclusion ends about two thirds down the right column, and the references follow it. Each added sentence should still be checked in the compiled PDF.

---

## D. Status of R1 to R11 of the fourth review

| Point | Status | Why |
| --- | --- | --- |
| R1 page limit | **Resolved** | Content ends on page 8. Table 2 is on page 8, without `\resizebox`. |
| R2 simulation headline shaped by the harness | **Partly** | The body gives the grade without the cap, the prompt version and the counter. The abstract still gives only the figure under the cap. The Setup still does not say that the model is not told the cap. |
| R3 truism; the tool is the key | **Partly** | The Setup now says that the three checking tasks measure calling and delivering the verdict (main l.102). The reason for GPT's 81 rejections is still missing. The framing is unchanged. |
| R4 the arm with tools also instructs | **Partly** | RQ2 and the Scope say it (main l.217, l.299). The abstract and the introduction still say "offered". |
| R5 venue fit | **Open** | Framing unchanged. "The planner is a limit as well" is still a side remark (main l.288). |
| R6 one sample per trial | **Open** | Stated in the Scope. The spread across versions is still not in the main text. |
| R7 open-weight window and cap | **Partly** | The Scope says it. RQ1 still reports Qwen3.5-122B's IPC gain with no word on the capped arm, and still omits Qwen3.5-35B's established drop. |
| R8 "length decides" as a cause | **Partly** | The Conclusion is softer ("depends on the task and on the length"). RQ3 adds "a statement about the interface that we tested". The Discussion (main l.290) still states it as a cause and generalises to all IPC plans. |
| R9 "room to improve" for Sonnet | **Open** | Abstract and introduction unchanged. The 85 of 99 is in RQ3 but not tied to the claim. |
| R10 PlanBench | **Partly** | "The large gains follow the calling" is in. The two omitted gains and the prompt clause are not. |
| R11 reproducibility in the main paper | **Partly** | The three placeholders are gone and the hardware is in the supplement. The main text still has no dates or machine, and no reason for the six IPC models. |

Smaller items of the fourth review: F5 (the wrong quote), F7 (the valid plan shown five times), F8 (the memory limit placed with the frontier runs), F13 (Table 2 size) and F20 (author lists, "arXiv") are done. F15 (29 against 28), F16 (the fixed pipeline), F17, F18 (the validator fault) and F19 are open.

## E. Triage

**P0, before submission**
- The four cut repairs (items 8, 9, 10, 13 of Section C) and supplement fixes S1 and S3.
- The abstract's simulation sentence and "the model is not told the cap" (item 1).
- The validator fault in the paper (item 4).
- Run the reference check. Build the archive and read its scan report. Check `olam-compatible`.

**P1, wording with a high effect**
- Items 3, 5, 6, 11, 14, 16, 17.
- The plan-length recount without the set with a solution (item 7).

**P2, polish**
- Items 12, 15, 18, 19, 20; supplement fixes S4 to S9.
