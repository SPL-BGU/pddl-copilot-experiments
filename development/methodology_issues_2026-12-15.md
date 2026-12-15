# Methodology issues that a revised experiment would have to fix

*Written 2026-12-15 on Omer's request ("list the methodology issues"), while he looks into
a submission to IJCAI with revised experiments. This is a list of problems and of what
each would require. It is not a run plan, and it proposes no run: which issues to fix, and
whether to run anything, is Omer's and the advisors' decision.*

**Sources:** Roni's two rounds of comments (`roni_comments_2026-12-15.md`, and the earlier
abstract in `paper/main_long_with_notes.tex`), the three reviews and the checks of
`icaps_review_consolidated_2026-12-13.md`, the paper's own "Scope of the Claims", and
`paper_notes_discussions.md`. Every count below is quoted from one of these or from the
paper. None is new.

**How to read the last column.** *Run*: needs new model calls. *Recount*: can be answered
from the stored answers, and in most cases already was, post hoc. *Design*: a choice to
make before any run, with no cost of its own.

## A. The setting with tools differs from the setting without tools in more than the tools

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| A1 | The system message of the setting with tools tells the LLM that LLMs cannot do the task reliably and to use the tool (the "steered" message). On PlanBench it says the tools are the only way. A plain message exists on IPC 2026 only. | RQ2. The call rates measure how often an LLM follows a request, not whether it chooses to call. On IPC 2026 GPT calls a planner in 17 of 260 trials with the plain message and in all 260 with the steered one. All three reviews rank this high. | The plain and the steered message on every benchmark, so that the tools and the request are separate factors. | Run |
| A2 | The system message without tools repeats the answer format on plan generation and plan simulation. The one with tools does not. | RQ1 and RQ3. A difference between the settings can come from the message. On PlanBench three Qwen models never call the planner and are still right less often on Blocksworld with the tools offered, by 4.3 to 7.0 percentage points. | The same messages in both settings, with the list of tools as the only difference. | Run |
| A3 | Every task has a tool that fits it, so calling is always the right choice. | RQ2 (Roni: "when needed?"). The design cannot show an LLM that calls when it should not. | Items on which no tool applies, or on which the tool's answer is not the answer asked for. | Design, then run |

## B. Plan simulation: the result depends on our interface and our grading

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| B1 | The simulator returns every predicate of each state, marked true or false, in its own notation. The required answer lists only the true ones. The LLM has to convert a long output by hand. | RQ1 and RQ3 on plan simulation. "The tools help no LLM" is a statement about this interface. The paper says so in the Conclusion and names the missing experiment. | A simulator that returns the sequence in the notation of the answer. | Run |
| B2 | A complete answer over the cap on length is graded wrong. For 15 of the 100 problems no stored answer of any LLM is right within the cap. | RQ3. Of the right simulator results, 27 to 50% are lost under the cap and 15 to 40% without it. This was the main attack of all three reviews. | A cap that leaves room for the reference answer of every item, or no cap. | Recount done; a clean fix needs a run |
| B3 | The second of the three versions of the simulate prompt does not name the numeric part of a state, and its example shows an empty map. Most answers that leave numeric values out were given under it. | RQ1 on plan simulation. On the other two versions Gemini's difference is +9.5 percentage points with an interval above zero (post hoc, no test). | One statement of what a state must contain, the same in every version. | Run |
| B4 | On the five parking problems the reference sequence lacks a cost counter that a correct answer writes (15 of 300 trials of a setting). | The plan-simulation grade, by up to 4.3 percentage points. | A corrected reference. | Recount done |
| B5 | Plan simulation was not broken down by plan length in the hosted runs. Roni asked for it in both rounds ("Were the simulations long?"). | The explanation of the result. The paper gives only the median plan length (11.5 actions). | Items chosen in advance by length, enough at each length to compare. | Design, then run or recount |

## C. The tools take the PDDL as text

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| C1 | The LLM has the PDDL only as text, so each call repeats it. | Token cost (Roni: "so using tools cost more tokens?!"): a trial with tools uses 1.97 to 9.65 times the tokens. A call is impossible when the files nearly fill the context window. | Tools that take a file path or a handle. | Run |
| C2 | The LLM miscopies the input into the call. On plan validation the plan sent is not the item's plan in 41 (GPT), 17 (Gemini), 57 (Haiku) and 10 (Sonnet) trials, For Nemotron, 1,079 of 3,000 trials call the validator and get no right result (an argument is missing, or the text sent is not the item's). On IPC 2026 GPT rewrote the PDDL before calling the planner. | RQ3. A third place where a result is lost, before the tool runs, which the design does not separate. | The same change as C1, or this step counted as its own outcome. | Recount done; fix needs a run |
| C3 | Input tokens are counted with no discount for cached input. | The cost comparison. | A cost model stated before the run. | Design |

## D. The two groups of LLMs ran under different configurations

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| D1 | The frontier models ran at their providers' defaults, with up to 16,384 thinking tokens. The open-weight models ran with thinking off, at temperature 0, in a 16,384-token window. | Any reading across the two groups. The paper refuses to compare them, which costs it its most natural comparison. | One configuration for all, or the open-weight models run both ways. | Run |
| D2 | The 16,384-token window ends trials. On the five-task benchmark more than half of each Qwen model's lost plans end with no room left in the window. On IPC 2026 a trial with tools ends with no room in 41 to 81 of the 260 trials of a setting. | RQ3 for the open-weight models. The loss is partly the window and not the LLM. | A window large enough for every item with its tool calls. | Run |
| D3 | On IPC 2026 the Qwen models' answers without tools end at the cap in 190 to 232 of 260 trials. | RQ1 for these models. Their counts without tools do not measure what they can plan. | A cap fitted to the plan lengths of the benchmark. | Run |
| D4 | The host does not state the build or the numeric precision of the weights. | Reproducibility. | A host that states them, or weights served by us. | Run |
| D5 | Each trial was sampled once. The Qwen models at temperature 0 are not deterministic: 17 to 53 of their 300 groups of identical plan-validation requests split. | The width of every interval. | Repeated samples, with the number fixed in advance. | Run |

## E. The benchmark

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| E1 | The problems are small. Without tools the frontier models are right in 97.1 to 99.5% of plan-validation trials and return a valid plan in 98.0 to 99.7% of plan-generation trials. | RQ1 for the frontier models: there is no room for a tool to help. IPC 2026 covers plan generation only. | Harder items for all five tasks. | Design, then run |
| E2 | The domains are public and appear under their own names. | Whether an LLM solves or recalls. | A version with renamed domains for these LLMs. | Run |
| E3 | The validation items are narrow. Each domain has one invalid version, mostly an unbalanced parenthesis. The five valid plans of a problem are the same plan. Domain validation is 83.3% valid, so "valid" every time scores 83.3%. | RQ1 on the validation tasks. 360 groups of trials in a setting send the same request. | Several kinds of fault per item, balanced classes, no repeated request. | Design, then run |
| E4 | The reference answer is the output of the suite's own validator. VAL accepts 10 of the 20 invalid domains and 44 of the 100 invalid problems. | With tools, the validation tasks measure whether the LLM relays the tool's verdict. "Invalid" follows our stricter reading. | Invalid items that every validator rejects, or a reference that does not come from the tool under test. | Design |
| E5 | The validator has a known fault: it rejects a plan that writes an object name with a capital letter. | Plan generation, by at most 6 of 300 trials for a Qwen model and 18 for Nemotron (an upper bound). | The fixed release. | Run or recount |
| E6 | The three versions of the prompt are counted as three trials of an item. | They are not independent, and one version changed a result (B3). | Versions as a factor of the design, reported apart. | Design |

## F. IPC 2026

| # | Issue | What it distorts | What a revised experiment needs | Kind |
|---|---|---|---|---|
| F1 | The planner ran in one configuration with a limit of 120 seconds and solves 99 of 260. The competition allows 30 minutes. The budgets of the planner and of the LLM are not matched. A memory limit of 8 GB stopped 14 tool calls. | The reference point. "Three frontier models deliver more than the planner solves" reads as LLMs beating planners. | A planner budget stated in advance and matched to the LLM's, or the competition's. | Run (planner only for the baseline) |
| F2 | The problem files of the set 2048 hold a solution in a comment. | Haiku's drop with tools is no longer established without this set. | The set removed or cleaned before the run. | Recount done |
| F3 | The test treats the 260 instances as independent. They come in 13 sets of 20. | The intervals and p-values. Everywhere else the paper resamples whole domains. | A test over the sets, registered. | Recount |
| F4 | Gemini was left out. The three Qwen models were added after the frontier result was seen. The analysis plan was changed three times, and finished settings were read twice before the final analysis. | The strength of "registered in advance". | One plan and one roster, fixed before the first answer. | Design |

## G. What recurs across the reviewers

- **The steered message (A1)** and **the cap and notation on plan simulation (B1, B2)** were raised by all three reviews and stand behind several of Roni's questions.
- **The surprise at the plan-simulation result (B5)** is in both of Roni's rounds.
- **The cost in tokens (C1)** surprised Roni. Its cause is our interface, so the result may not hold for tools in general.
- **Nemotron** ends many trials at the limit of ten rounds with no answer. Roni asked twice why it is reported apart. A revised roster could leave out an LLM that cannot run the loop, or the loop limit could be chosen so that it does not decide a result.

## H. What needs no new run

- Already answered from the stored answers, post hoc: B2 (the cap waived), B4 (parking), C2 (miscopied inputs), F2 (without 2048), and E4 in part (the gains where VAL agrees).
- Answerable the same way: F3, and E5 on plan generation.
- Everything else in the tables needs new model calls, so it stands or falls with the decision on revised experiments.
