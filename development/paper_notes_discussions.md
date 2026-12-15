
- **Decided (Omer, 2026-11-22):** the material that none of the three questions asks for
  (cost, the contamination control, PlanBench, the steering control, the output-budget
  probe) stays, as supporting sections after the three questions.
- **Second commit on PR #139:** RQ2 and RQ3 sections from generated tables
  (`tools/reanalysis/rq23_tex.py`); the older task-by-task results moved under a new
  "Supporting Analyses" section with their reading rules and vocabulary; Methods takes
  the drafted test-data and prompts paragraphs (B3.2), a table with one test item per
  task, and the appendix with every prompt verbatim (B3.4). Front and back matter are
  not touched yet, and the title is still the retired one.

## 2026-11-22 (end of day) — The paper rewrite is merged; development/ cut to what is left

- **Instruction (Omer):** complete the open items of the paper branch where the facts are
  on hand, leave placeholders otherwise, commit everything to main, and clean
  `development/` of anything we no longer act on.
- **Merged, PR #139 (now on Overleaf):** the three research questions with their Results
  subsections; a Supporting Analyses section for the older results; the rewritten
  abstract, introduction, discussion, limitations opening, future work and conclusion; the
  verified related-work draft with 19 new bibliography entries, Corrêa et al. among them;
  the test-data, prompts, tool-suite and answer-key paragraphs; one test item per task;
  every prompt verbatim in the appendix. The two claims marked for removal on 2026-10-10
  ("direct empirical support for the LLM-Modulo thesis", "capability boundary") are gone.
- **Placeholders left for Omer in the tex:** the title (a working title is in place), the
  run and query dates, the list of future-work directions.
- **Known and not done:** the Supporting Analyses text still reports main-sweep delivered
  bounds that the rerun retired, in the older vocabulary; it needs a pass. None of the
  new prose has had Omer's read.
- **The track question (Omer asked):** the main track fits the paper. The decision not to
  fix a track stands.
- **Cleanup:** four drafts whose text is in the paper moved to `reference/`; the C4
  transcripts draft and the journal memo deleted (`MOVES.md`). `STATUS.md` is rewritten as
  a short list of next steps.

## 2026-11-22 (night) — Second agent's paper pass: PR #140, checked, waiting for Omer

- **Instruction (Omer):** send another agent to do the Supporting Analyses pass and the
  consistency read, and have it remove the usual machine-writing habits so the text is
  easier for him to refine.
- **Done on PR #140** (three commits by the agent, one by the main session): the retired
  open-weight delivered bounds and their verdicts are out of the Supporting Analyses,
  Methods, Limitations and the appendix; retired vocabulary removed (robust floor,
  realizable benefit, sole-source, mechanism layer, claim-adverse, invocation rate);
  section references that printed empty are replaced by section names; prose pass over
  the whole paper (no em-dashes, colon reveals, rhetorical questions, emphasis words).
- **Checked by the main session:** clean compile; generated table rows identical to the
  generators; the only numbers new to the file trace to `NUMBERS.md`; placeholders intact.
  One sentence of the main session's own was corrected: the prompt-only answer format
  holds for the open-weight runs, while the Claude solve runs used the provider's
  structured output.
- **Not checked:** the 21 dropped or altered claims as content (listed in the PR body with
  old and new text); figures that still draw retired bounds; float order.
- **Outside facts found the same evening:** no rule on LLM-written text on the ICAPS 2027
  call page or in the AAAI-27 kit in the repo (AAAI has one for its own conferences);
  the call lists Shahaf Shperberg (BGU) as a program chair.
- **Decided (Omer, 2026-11-22): merge PR #140; his edits come after.** Merged as `5f1feae`.

## 2026-11-22 (late night) — Two placeholders filled: run dates, and the 0.8B on the validation tasks

- **Run and query dates** are in the paper (Models and Serving) and in `NUMBERS.md` ("Run
  and query dates") with their sources: main sweep jobs 2026-05-24 to 06-02; rerun
  2026-10-03 to 10-09; Claude queried 06-25 and 07-12 (the 07-15 stamp is a re-grade, not a
  query), 08-01 to 08-06 for PlanBench, 09-12 for the output-budget probe.
- **Qwen3.5-0.8B, main sweep, think=off** (`tools/reanalysis/s1_small_model_validation.py`,
  `NUMBERS.md` T1b): validate_domain 80.8% unaided, 87.5% tool-verified plain;
  validate_problem 51.2% unaided, 26.2% tool-verified plain, with a missing required
  argument in 375 of 600 plain trials (470 of 600 steered). **The earlier sentence said the
  model omits arguments on both tasks; that holds for validate_problem only**, and the
  paper now says so.
- Two placeholders remain, both Omer's choices: the title and the future-work list.

## 2026-11-22 (late night) — The context-window pilot, graded for RQ3: room removes empty answers, not most of the loss

- **Omer's position:** the October smoke is enough to establish the context-window point
  if compared on the same trials; no further compute is needed. He invited argument.
- **What the same data show once graded for RQ3** (`tools/reanalysis/rq3_context_pilot.py`,
  `NUMBERS.md` "RQ3 pilot"; 16K rerun against the 32K and 64K smoke runs, matched trials,
  frozen delivered grader): on simulate, empty final answers fall from 42 to 43% at 16K to
  6 to 11% at 64K, but the share of correct tool results that are lost falls only from
  92.5 to 83.8% (Gemma), 72.9 to 69.0% (9B) and 64.5 to 49.1% (35B). At 64K the lost
  answers are mostly unreadable or mismatched traces.
- **Bottom line:** agreed that no further compute is needed for this point. The point
  itself is different from what the smoke table suggested and from what the session told
  Omer earlier the same day: room in the window explains the empty answers and a part of
  the loss, and most lost traces stay lost with room.
- **Paper (PR #141):** a pilot paragraph and table in RQ3; the abstract, introduction,
  discussion, future work and conclusion no longer say the window is the main cause of
  the loss. The frontier APIs were not used: a window of 16K is a property of the
  open-weight serving setup, and the Claude runs have the output-budget probe.
- **Title (Omer):** keep the working title for now.

## 2026-11-22 (late night) — Planner failures checked; a new future direction; the advisor list

- **Omer's question:** in Corrêa et al. the model succeeds where the planner fails, which
  looks odd; did we validate the planner failures?
- **Ours, checked on the run records of the 120 larger problems:** all 231 unsolved runs
  ended in a timeout (no memory limit hit, peak 6.0 GiB under an 8 GiB cap; no error).
  Six problems unsolved at 120 s are solved at 1800 s. Nineteen are solved by no strategy
  so far, and the 1800 s pass on the hard tier is unfinished. Plans found: all VAL-valid.
  Not checked: that the nineteen are solvable. **Theirs:** we never ran their benchmark
  (it is not released), so we validated nothing about their planners' failures.
- **New direction (Omer), not for the current paper:** learning domains and action models
  with an LLM, by giving it action-model learning tools or scripts and comparing against
  such an algorithm. Recorded in `roadmap.md` §9; nothing planned or built.
- **To discuss with the advisors (Omer):** the larger-problems experiment, with the other
  items of `roadmap.md` §8.

## 2026-11-22 (late night) — Omer's challenge to the pilot: is a technical fault hiding the recovery?

- **Omer's point:** a larger window should also raise success; perhaps the pilot's setup
  was faulty or outdated, and its metrics should be discarded.
- **Checked:** no fault in the pilot's setup (same harness line, matched trials, frozen
  grader, the 2026-10-27 runs). Delivered success does rise with the window (Gemma 7.0 to
  14.9%, 35B 33.3 to 50.0%, 9B 20.2 to 22.8%). His suspicion is right about the measure:
  on simulate the "lost" share mixes three things.
  1. *No room* in the window: what the larger window removes.
  2. *Layout:* the grader reads a single JSON value; a trace written one object per line
     fails whatever its content. Reading those too lowers Gemma's loss at 64K from 83.8 to
     72.4% and the 35B's from 49.1 to 46.4%. The rerun's hand read judged 154 of 244
     undecided simulate answers right.
  3. *Conversion:* the state tool returns each state as a map of every predicate to true
     or false in functional notation, and the answer must list the true predicates only.
     Delivering a trace is a conversion, not a copy; a model got a five-state trace wrong.
- **Kept:** the pilot's figures (they are right for the frozen grader). **Changed:** the
  paper's explanation of them (RQ3 pilot paragraph, Discussion) and `NUMBERS.md` "RQ3
  pilot". **Consequence for RQ3 in general:** the simulate loss should not be described as
  the model failing to copy the tool's output.

## 2026-11-22 (late night) — PR #141 merged

- **Decided (Omer):** merge PR #141. Merged as `05ab4e5`; the paper on `main` and on
  Overleaf now has the run dates, the corrected 0.8B sentence and the context-window pilot
  of RQ3 with its explanation.
- **Still open, for discussion:** whether the abstract, introduction and conclusion qualify
  the "70 to 91% lost" figure (`STATUS.md`, item 0).

## 2026-11-22 (late night) — Figures redrawn, future-work list written and reviewed

- **Decided (Omer):** the future-work list is the four extensions plus learning action
  models with a language model (he may trim later); the smaller items PR #140 left open
  are approved as written; the five older figures are to be redrawn by a subagent and the
  Future Work section reviewed by another.
- **Figures (subagent, checked by the main session by eye and by compile):** funnel bottom
  row, solve, simulate, failure taxonomy and the token figure no longer draw the retired
  open-weight delivered bounds. Open-weight tool bars are now tool-verified rates; the
  failure figure shows the no-tools arm only, with simulate from the run-time grade; the
  token figure shows tokens only.
- **Future Work (review subagent, fixes applied):** each item now says what would be
  learned; the fifth direction names the comparison (the learning algorithm with and
  without a language model) and cites four references checked on Crossref.
- **Also corrected:** the Methods sentence that said the schema enforces required
  arguments; a Methods sentence now gives the planner's 120-second limit.
- **Not decided:** the layout-tolerant re-grade of RQ3 simulate on the full rerun.

## 2026-11-22 (late night) — PR #142 merged; Omer's read of the roadmap

- **Decided (Omer):** merge PR #142 (merged as `c4ab052`).
- **Aim (Omer):** do the best research we can for ICAPS. The track is not a concern: a
  paper written for the fuller track has what a shorter submission needs, unless
  finishing one gets in the way of the other. A thesis document is not a concern for now.
- **RQ1 metric definitions (roadmap §6):** (a) "excellent", (d) "nice"; (b), (e) and (f)
  explained to him in chat. Nothing changed.

## 2026-11-22 (late night) — RQ3 simulate graded a second time on the full rerun (Omer: yes)

- **Decided (Omer):** run the layout-tolerant re-grade; metric definitions (b), (e), (f)
  are fine after the explanation.
- **Result** (`tools/reanalysis/rq3_simulate_regrade.py`, `NUMBERS.md` "RQ3 simulate —
  layout-tolerant re-grade (post hoc)"; frozen figures stay the record): reading a trace
  written one JSON object per line lowers the lost share from 69.9-91.2% to 65.9-80.5%.
  The change is large for Gemma (about 12 points), 7 points for the 35B under the steered
  prompt, and at most 1 point in the other three cells.
- **What is still lost (1,174 answers):** 843 have no room or are empty; 219 give a
  full-length trace with a wrong step, 145 of them with only the true/false conversion
  wrong; 112 have another length or no readable trace.
- **Bottom line:** layout does not explain the finding (at most 13 points in one model).
  At 16K most lost traces have no room, and the pilot shows that room alone does not
  recover most of them. Conversion errors are real but cannot be given as a share of all
  losses.
- **Two corrections that came out of it:** the October "hand read" was made by two
  language-model readers with a third reading, not by people (paper and `NUMBERS.md` note
  corrected); 99 of the lost answers sit on the six problems whose prompt plan differs
  from the answer key's (now said in the paper).

## 2026-11-22 (late night) — The six mismatched problems stay out of the RQ3 text

- **Checked:** the six problems whose prompt plan differs from the answer key's hold 99 of
  the lost simulate answers. All 99 are empty answers, so the mismatch changed no grade;
  without them the lost share moves by at most 2 points (`NUMBERS.md`, re-grade block,
  "Sensitivity").
- **Decided (Omer):** do not mention this in the RQ3 results. It is not relevant enough to
  the result and would confuse; simplicity comes first. The one Methods sentence that says
  RQ1 leaves the six problems out stays.

## 2026-11-22 (late night) — PR #143 merged

- **Decided (Omer):** shorten the mentions of the six left-out simulate problems, push and
  merge. Methods and RQ1 now each say it in one short clause; RQ3 does not discuss it.
- PR #143 (the RQ3 simulate re-grade) is merged and on Overleaf.

## 2026-11-22 (late night) — Track view; the program-chair item dropped

- **Session's recommendation (not a decision):** the main track, as an empirical and
  evaluation paper; a demo of the tool stays possible later. The decision not to fix a
  track stands.
- **Decided (Omer):** the program-chair conflict is not an item for us. The co-author who
  chairs the program handles the conference's rule himself, as for any paper by his
  students. Removed from `roadmap.md` §8.
- **Decided (Omer):** keep the harness attachment and the anonymity sweep open until the
  submission is near; the comment switch in the tex stays on; the arXiv number in the
  appendix prompt stays as it is.

## 2026-11-23 — The JSON constraint: what the synced data holds; pilot built

- **Omer's question:** the cluster trials are all on the laptop now; is there anything in
  them to replace the JSON mistake (the format constraint on the unaided arm that never
  took effect), and should the arm be rerun?
- **What the data holds.** One run has a constraint that takes effect: the D1d probe of
  2026-10-27 (Qwen3.5-9B, 480 unaided trials, run with and without it). Nothing else.
- **Session's recommendation (not a decision): no rerun.** The unaided data is a valid
  measurement of "format asked in the prompt"; the error was in how it was described,
  and the paper already says so. A constrained arm is a new condition that cannot replace
  or be pooled with Part C, and in the probe it lowers the baseline on two tasks. In the rerun's
  unaided answers the validation tasks have no format failures at all, and solve is
  already reported under the delivered grader, which reads a plan in any layout.
  *(The last clause is wrong; see "The grader does not read the commonest solve layout"
  below.)*
- **Decided (Omer):** build the pilot. Done in PR #145: the probe graded with the frozen
  delivered grader (`tools/reanalysis/json_constraint_pilot.py`), `NUMBERS.md` ("JSON
  constraint pilot"), a table and a paragraph in the Technical Appendix, and the
  Limitations sentence.
- **Bottom line of the pilot.** Solve 25.0% to 5.0% (-20.0 points [-31.7, -10.0]);
  validate_plan 83.3% to 57.5% (-25.8 [-39.2, -13.3]), all on valid plans; the other three
  tasks within their intervals. The first tally given in chat used the strict run-time
  grade (solve 10.0% to 5.0%, simulate +6.7); the frozen delivered grade replaces it.
- **Left open:** unaided simulate in the rerun has 12 to 29% format failures by the run-time grade and no
  layout-tolerant reading yet (the RQ3 line reader covers the tool arms only).
- **Corrected the same day, on Omer's challenge** (is a wrong description not misleading,
  and how did it not misguide the models?). "The error was only in how it was described"
  is too strong. There are two wrong descriptions. The one to the reader is fixed by the
  paper's text. The one to the model is inside the data: on solve and simulate the
  no-tools system prompt says "conform to the JSON schema provided by the format
  constraint", a schema the model never received, and the simulate user prompt shows one
  example step without the outer `{"trajectory": [...]}` wrapper
  (`pddl_eval/prompts.py`, `WITHOUT_TOOLS_SYSTEM_BY_TASK`). The three validation tasks are
  untouched: their prompts ask for a `VERDICT:` line and never mention a schema.
- **What is and is not shown.** It cannot be shown that the pointer did not hold the
  unaided solve and simulate scores down. The pilot bounds it for one model on simulate
  only (shape forced: +3.3 points [-5.0, +11.7]); the constraint itself is a different
  condition, so the pilot does not test the prompt. Gemma and the 35B are unmeasured.
- **Session's recommendation (not a decision):** the run that would answer it is a small
  control, not the constrained rerun: unaided solve and simulate with a corrected system
  prompt and no constraint, three headline models, beside Part C and never in its place.
  It goes against the no-new-runs line of `roadmap.md` (2026-11-22). Omer asked for the
  plan to be drafted in a separate worktree (`development/control_prompt_fix_plan.md`,
  branch of that worktree; a proposal until he rules).

- **Decided (Omer), same day:** Limitations points to the pilot's table and quotes none
  of its figures (one model; the figures stay in the Technical Appendix). The appendix
  paragraph also says that the pilot cannot separate the prompt's reference to a schema
  from the constraint.
- **The grader does not read the commonest solve layout (found by the plan draft, checked
  by the main session with its own script, same day).** The frozen delivered grader reads
  a JSON plan only when the whole answer is the JSON object
  (`tools/delivered_rerun/grade.py`, `solve_plan`). Most unaided solve answers of the
  rerun reason first and end with the plan as JSON in a code block (198 to 259 of 300 per
  model), the layout the flawed system prompt asks for. For those the grader finds no
  plan or grades action-shaped lines picked from the reasoning text. Scoping count, Part
  C, n = 300 per model: frozen 21.3 / 24.3 / 25.3% (Gemma / 9B / 35B, equal to the
  readout); with the plan of the last code block read, 48.7 / 40.0 / 51.7%; frozen wrong
  and block right 83 / 50 / 80, the reverse 1 / 3 / 1. Both counts validated about 300
  uncached plans with the laptop's validator (pyvalidator 0.1.6; the readout used 0.1.5),
  so the two counts are not independent on that point.
- **Standing of these figures: scoping counts. Not in `NUMBERS.md`, not to be quoted in
  the paper.** The tool arms were not read the same way, so the RQ1 contrast under this
  reading is unknown. A filed figure needs a reviewed post hoc script that keeps every
  frozen grade and adds the reading beside it, for both arms.
- **What it touches, for Omer:** the abstract and RQ1 quote unaided solve at 21 to 29%.
  For the open models that is the frozen grade. The earlier statement in this entry and
  in chat that the format loss on solve was already neutralised is withdrawn.
- **Decided (Omer), same day: do the re-grade of the stored answers (no run).** Done in
  PR #146: `tools/reanalysis/rq1_layout_regrade.py`, with `NUMBERS.md` ("RQ1 solve
  and simulate — layout-tolerant re-grade of both arms"). It replaces the scoping counts
  above. The rule: on solve, the plan in the last code block of the answer, when that
  block holds a plan, replaces the frozen reading in both directions; on simulate, the RQ3
  line reader beside the frozen grade. The same reader on all three arms. New plans were
  validated with pyvalidator 0.1.5, the readout's release, after that route returned the
  stored verdict for all 740 plans of the frozen grade.
- **Bottom line of the re-grade.** Unaided solve 21.3 / 24.3 / 25.3% frozen against 48.0 /
  38.3 / 48.0% layout-tolerant (Gemma-26B / Qwen3.5-9B / Qwen3.6-35B); with case folded
  48.7 / 40.0 / 51.7%, which are the scoping counts. Tool arms +0.0 to +3.3 points. The
  solve contrast shrinks by 11 to 27 points and stays far above zero (+44.3 / +53.7 /
  +30.3). Simulate: Gemma rises 10 to 12 points in every arm, so its contrast holds
  (-15.7 to -16.3); the two Qwen contrasts move by 3 points or less.
- **The review** (a second agent; code and 76 answers read in full): no defect that
  changes a figure; the last block is the model's final plan in 40 of 41 unaided answers
  read and in all 20 tool-arm answers that turn right. It also found that the
  layout-tolerant figure is still a lower bound: a final plan given as a prose list is
  not rescued (at least 11 more unaided answers by its count, 9 for the 35B).
- **Also checked:** the JSON constraint pilot's solve grades (15 of 60 and 3 of 60) are
  the same when its plans are validated with 0.1.5; its 62 live verdicts had come from
  the plugin's 0.1.6.
- **Open, Omer's decision:** how the paper states the unaided solve baseline. The six
  "21 to 29%" sentences quote the frozen grade for the open models. The session's view:
  the frozen figure stays the record and the second reading is stated beside it, as was
  done for the RQ3 "70 to 91% lost" figure. Nothing in the paper is changed.
- **Decided (Omer), same day: add the second reading to the paper.** Done in PR #146.
  The frozen range stays in every sentence and "22 to 48%" stands beside it (abstract,
  introduction, discussion, related work, conclusion). The range is over the five
  models: the Claude rates are unchanged (0 of 200 unaided Claude solve answers hold a
  plan in a code block), so the low end is Haiku's 22.0%. RQ1 has a new paragraph and
  Table rq1-regrade with rows pasted from the generator; Limitations points to it. The
  paper's words: "registered" for the frozen grade, "second reading" for the other.
  The paragraph says the second reading may still understate the unaided rate and
  gives one sentence on simulate (no contrast moves by more than 3.0 points). Overleaf
  was checked before the edit: its copy equals `main` (no co-author edits).
- **PRs #145 and #146 merged (Omer: "merge all", 2026-11-23).** Both Overleaf sync runs
  passed and Overleaf's `main.tex` equals `main`. The new paper text has not had his read.
- **Decided (Omer), same day: run the control** of `control_prompt_fix_plan.md` (an
  exception to "No new runs"). The plan is still on branch
  `claude/plan-prompt-fix-control-186fe9`, not on `main`; its remaining questions
  (cells, wording, margin) are open.
- **Raised by Omer, not decided:** he does not want the paper to mention the JSON
  mistake, because reviewers will weigh it above the rest of the work. The session's
  position: the paper cannot leave it out while it reports cells run under that prompt,
  and it must note the departure from the registration; it can be made small. If the
  control runs and its registration says beforehand that the corrected-prompt cell is
  the unaided baseline the paper reports on solve and simulate, the abstract and the
  body quote one baseline with no second range, and the earlier cells go to the
  appendix with a short note. To be settled before the control's registration is frozen.
- **Decided (Omer), same day: a short note, in place of no mention.** The control's
  registration states beforehand that the corrected-prompt cell (cell B, format stated)
  is the unaided baseline the paper reports on solve and simulate. Once its readout is
  in: the abstract and the body quote that one baseline; the "22 to 48%" qualifiers and
  the second-grading paragraph of RQ1 leave the body; Part C and the earlier cells go
  to the appendix as the registered record with a two-sentence note (run with a system
  message that referred to a schema the server did not deliver, then run again); the
  long Limitations paragraph shrinks to a pointer to that note. Until the readout
  exists the paper stays as merged today, because the bare "21 to 29%" is known to be
  too low. The kickoff prompt for the run was given to Omer in chat (cells O, A and B,
  three models, 5-point margin, validation tasks left out; his to change).

## 2026-11-23 (later) — The corrected-prompt control: decisions, harness change built

- **Decided (Omer):** run the control of `control_prompt_fix_plan.md`, as an exception
  to "No new runs". His answers are written into the plan's section 9.
- **Cells:** O (today's system message, run again in the same window), A (the schema
  reference removed), B (the answer format stated), wording as in the plan's section 2.
  Qwen3.5-9B, Gemma-26B and Qwen3.6-35B, thinking off, solve and simulate only. 5,400
  trials. Margin for "criterion met": 5 points.
- **Reporting rule (Omer), to be written into the registration before any data is
  read:** cell B is the no-tools baseline the paper reports on solve and simulate. Cell
  O is the anchor for the paired contrasts and for the drift check against Part C.
  Part C stays in the appendix as the registered record, with a short note on why it
  was run again. Both the frozen grade and the layout-tolerant reading are registered
  for every contrast.
- **Never pooled.** The control is a new condition. Its rows are not pooled with Part C
  or with the main sweep.
- **Order of work (Omer):** harness change; registration and the freeze gate; smoke;
  full run; sync, frozen analysis, readout and a `NUMBERS.md` entry. The registration
  now comes before the smoke (the plan had it after). One explicit go-ahead before
  every SSH or SLURM action, the smoke and the full run separately.
- **No paper edit in this task.** When the readout exists it is reported and the work
  stops; the paper change is a separate step after Omer reads it.
- **Dates:** go-ahead for the full run by 2026-11-30 for the paper of 2026-12-14; by
  2026-11-25 if the abstract of 2026-12-07 is to quote the new baseline.
- **The second reading reuses the filed re-grade:** the `block_plan` reader of
  `tools/reanalysis/rq1_layout_regrade.py` and its in-process validator route on
  pddl-pyvalidator 0.1.5, the readout's release. The plan's section 0 and step 0 now
  say that step 0 is done (PR #146).
- **Harness change built (branch `harness/control-prompt-cells`, PR for Omer's merge).**
  The system message is swapped in the client, only when `$PDDL_NO_TOOLS_SYSTEM` is
  set, and only when the message is exactly the registered solve or simulate text;
  anything else is refused. No file of the frozen hash changed; the package hash still
  ends `822aace9`. Each cell records the system text it sent in
  `system_prompt_audit.jsonl`, which is what the smoke will check. sha256 of the six
  texts (solve / simulate): O `dd835ea2…` / `dfd6bead…`, A `1cf4b9b6…` / `c99db112…`,
  B `15673b12…` / `79cb3435…`; the full digests are in `pddl_eval/control_prompts.py`.
  Nothing was run on a model and the cluster was not contacted.

## 2026-11-23 (evening) — The control: harness merged, cell B reworded, analysis frozen

- **PR #147 merged (Omer: "consider it as my approval").** An independent review of the
  diff found no blocker. One gap fixed first: the registered cell keeps the plain
  `no-tools` folder token, so a control cell now refuses a folder that holds trials but
  no audit log.
- **Found by the freeze review of the analysis: cell B's first wording could go unread.**
  "End your response with the plan alone, one action per line" invites reasoning that
  lists steps and then a plan with no code block. The frozen solve reader collects every
  action-shaped line, so it grades reasoning and plan together; the second reading only
  reads code blocks. On simulate neither reader reads an object given after prose
  without a code block (checked on 25 stored Part C traces that are right as a
  whole-JSON answer: 25 of 25 still read when fenced after prose, 0 of 25 unfenced).
- **Decided (Omer): change cell B to ask for the final answer in a fenced code block.**
  PR #148, merged on his word. The first wording was never run. New sha256: solve
  `3dbc1baf…`, simulate `7ccf5d9d…` (full digests in the registration).
- **Registration written and the analysis frozen** before any row of the control
  exists: `reference/control_prompt_fix_prereg.md`, package hash `825dab63…` at
  `3b355c3`. Gates: typed loader, constants as raised checks, clause map, synthetic
  fixture (441 checks), independent review with a verification pass.
- **Registered beyond the plan (session's additions, told to Omer in chat):** a fourth
  contrast, tools (plain wording, Part A of the rerun) minus cell B, because the paper's
  RQ1 comparison will use the reported baseline and crosses two runs; Holm-adjusted
  sign-flip p-values beside every contrast, with the readings on the unadjusted 95%
  interval as in the rerun; a count of unread final answers per cell, with a tripwire
  on cell B at 5%.
- **Known in advance and written into the registration:** on solve the frozen grade can
  stay low in every cell for the grader's own reason, so the second reading is the one
  that follows the answer the model gave.
- **Open, Omer's decision (to be fixed before the full run is submitted):** which
  figure of cell B the text quotes. Written as the frozen grade, with both figures
  where they differ by more than 5 points. The session's recommendation: the second
  reading on solve and simulate, for the unaided arm and for the tool arm in the same
  comparison, with the frozen grade in the appendix. It gives one baseline and leans
  toward the unaided arm; it changes the reading RQ1 quotes on these two tasks.
- **Nothing was run on a model and the cluster was not contacted.**
- **Decided (Omer), same evening: the paper quotes the second reading for cell B**, on
  solve and simulate, and quotes the tool arm in the same comparison under the second
  reading too. The frozen grade stays in the appendix table as the registered record.
  Written into the registration (section 6, rule 5) after the code was frozen and
  before any trial; the package hash `825dab63…` is unchanged. What it means for the
  paper step, not done now: RQ1's solve and simulate figures for the open models change
  reading (the tool arms move by 0.0 to 3.3 points on solve; Gemma's simulate levels
  rise by 10 to 12 points in every arm, its contrast does not move); the paper must say
  in one sentence that the reading was added after the rerun's data were seen and
  before the control's; how the Claude rates stand beside these figures is to be
  settled then.
- **Smoke passed (2026-11-23, job 24432950; Omer's go-ahead).** Nine cells, 120 rows
  each, all seven registered checks PASS, vLLM 0.20.2. Five tasks were preempted and
  requeued and resumed in place with no bad row. The cluster's tools repo was kept at
  `5e4f9c0` (validator 0.1.5), as for Part C, so the preflight script was not run. No
  smoke rate was read. **Preemption is active on the cluster**, so the full run's cells
  (1.2 to 3.1 hours each) will likely be stopped and resumed too; the design resumes in
  place and the registration allows it. The full run waits for Omer's separate
  go-ahead.
- **Full run submitted (2026-11-23 19:40 IST, job 24445482; Omer: "Yes, submit it").**
  The smoke's command without `--partial 1`, run tag `control-promptfix`, nine cells in
  one array so O, A and B share a window; `--time=12:00:00` read back from the queue.
  Cluster at `9109179`, tools repo at `5e4f9c0`; the preflight script was not run.
  During the run only job states and row counts are read. A requeued task writes its
  serve log again from the start, so the earlier starts' logs are lost; the watcher
  notes each serve log's vLLM version line at every check to keep them on record.

## 2026-11-24 — The corrected-prompt control: run complete, analysed, readout written

- **Run complete** (job 24445482): nine cells, 600 rows each, no exception row; six
  starts preempted and resumed in place; vLLM 0.20.2.
- **Frozen analysis run once, with the registered hash.** It halted on one tripwire
  (Gemma-26B, cell B, simulate: 52 unread final answers). Audit: all 52 are the fenced
  JSON block the text asks for; 47 have unbalanced brackets and 5 use a nested form
  for numeric values. A model syntax slip, counted wrong by both readings. Audit only:
  25 of the 47 equal the answer key once the bracket is mended. Released with that
  note.
- **Bottom line (second reading, cell B beside the tool arm of Part A):** solve: tools
  ahead for Qwen3.5-9B (+49.3 [+36.0, +63.0]) and Gemma-26B (+38.3 [+23.7, +53.7]);
  Qwen3.6-35B +9.3 [+0.0, +19.7], no difference shown. Simulate: no model shows tools
  ahead (+7.7, -7.3, -4.0, all intervals cross zero). Cell B, second reading: solve
  42.7 / 54.0 / 69.0; simulate 12.7 / 27.3 / 33.3.
- **What the wrong reference did:** it lowered the frozen grade on solve by 15 to 28
  points in all three models, mostly through layout for Gemma-26B and Qwen3.6-35B; for
  Qwen3.5-9B it also cost 12.7 points on simulate under both readings.
- **Open, Omer's decisions:** the figure for Gemma-26B on simulate (rule: cell B, 27.3;
  cell O under the second reading is 36.3, because the format-stated text moved Gemma
  to a single JSON object that it often writes with a bracket slip); how RQ1 words
  solve for Qwen3.6-35B. No paper edit made.
- Readout: `reference/control_prompt_fix_readout.md`; tables: `NUMBERS.md`.
- **Decided (Omer, 2026-11-24): Gemma-26B on simulate keeps cell B (27.3)**, as the
  registered rule says; cell O (36.3) is not quoted as the baseline. The paper states
  the JSON bracket slip in one sentence. Still open: the wording of RQ1 on solve for
  Qwen3.6-35B. No paper edit yet.
- **Decided (Omer, 2026-11-25): RQ1 on solve gives all three figures** (tools minus
  cell B, second reading: +49.3 [+36.0, +63.0], +38.3 [+23.7, +53.7], +9.3 [+0.0,
  +19.7]) and says the third is not shown. Not "two of three". No paper edit yet.
- **Paper edit drafted (2026-11-25, branch `paper/control-baseline`, PR for Omer's read;
  Omer: "Yes, start it").** Headline sentences (abstract, Introduction, Discussion,
  Conclusion): 21 to 29% is named as the registered grade; the open models reach 43 to
  69% in the control; tools ahead by 49, 38 and 9 points, the last with an interval that
  reaches zero. RQ1: one paragraph and Table rq1-control (cell B beside the plain tool
  arm, second reading), with the sentence on when the reading was adopted, the Gemma
  JSON slip, and the cross-run caveat. Limitations: "unmeasured" replaced by the
  measured statement and what was not rerun. Appendix: the control's record, the cells
  table, the contrasts table, the two new system messages.
- **Session's choice, for Omer to confirm:** the Claude unaided rates are not set beside
  the control's rates (different request on solve, one wording, 100 trials); one
  sentence says so.
- **Open (Omer):** whether the detailed RQ1 solve and simulate tables, the plan-length
  table and the two by-length figures are rebuilt with cell B as the no-tools rows and
  Part C moved to the appendix, as the reporting rule's point 3 reads. The draft keeps
  them on Part C as the registered record and adds the control beside them.
- **Detailed RQ1 tables and figures rebuilt on the control baseline (Omer, 2026-11-25:
  "Yes, rebuild them").** New generator `tools/reanalysis/rq1_control_metrics.py`: the
  no-tools rows of the three open models are cell B, every open-model row is under the
  second reading, Claude rows are as filed. Its counts are checked against the frozen
  analysis output before anything is written. The rerun's rows under the registered
  grade and the post hoc re-grade table are now in the Technical Appendix.
- **What the rebuilt tables say.** Solve: unaided 42.7 / 54.0 / 69.0; with tools 78.3 to
  95.3. On plans over 40 actions the unaided open models solve 22.2 to 38.9% and the
  plain tool arm 36.1 to 58.3%. Simulate (94 problems): exact traces unaided 13.5 /
  29.1 / 35.5 against 21.6 / 21.3 / 31.2 with the plain tool arm; every interval
  overlaps. The lenient score of the unaided arm is far above the strict one for
  Gemma-26B and Qwen3.6-35B (54.0 and 54.6 against 35.1 and 40.4): many unaided
  answers are right as far as they go and are cut off.
- **Wording changes that follow, for Omer's read:** "with tools 77 to 95%" is now 78 to
  95% (second reading); "the tools make one model worse on simulate" is now "the tools
  show no gain on simulate for any open model"; the abstract gives the open models'
  43 to 69% and the frontier models' 22 to 29% in two separate sentences.
- **Independent check of the paper edit (2026-11-25, a reviewer that did not write the
  text).** About 95 figures in the prose and 138 table rows recomputed from the
  generated outputs: no numeric mismatch; the prompt listing equals the code character
  for character. Fixed after it: four stale passages outside RQ1 (the preliminary-study
  paragraph still gave the rerun's +51.7 to +71.0 and Gemma's -15.7 on simulate; two
  notes in the Supporting Analyses; the re-grade caption's table reference); the
  sentence on the setup now names the registered label (criterion met in three of six
  cases, the other three read "across a setup that moved"); "has a cost of its own" for
  Gemma softened, since the registered contrast does not show a cost; wording slips
  (one array job of nine tasks; four control messages).
- **Left for Omer:** the abstract quotes 43 to 69% without saying it is the second
  reading; the registration asks for that where the figure is first quoted. The
  Introduction now says it. Adding it to the abstract is his call.
- **Decided (Omer, 2026-11-25): the abstract stays as it is.** It quotes 43 to 69%
  without naming the second reading; the Introduction and RQ1 say when that reading was
  adopted. This is a known, accepted departure from the letter of the registration's
  section 6, rule 5 ("where it first quotes the figure").
- **Merged (Omer, 2026-11-25: "Merge ill refine later").** PR #149 (the control's
  registration, analysis, readout) and PR #150 (the paper on the corrected baseline) are
  on `main` at `314239c`; the Overleaf sync ran green. Omer will refine the wording
  later. The paper text added here has passed an independent check of its numbers but
  not his line-by-line read.

## 2026-11-25 (later) — A fresh unified run approved; ICAPS main-track length; an outside review

- **Decided (Omer, 2026-11-25): a fresh unified run is approved** ("I approve the fresh
  unified run. It might take 5-7 days total"). One clean run of the open models with full
  answer storage, the corrected system message and one serving version, to become the
  primary open-weight dataset. This is a second exception to the "No new runs" line of
  `roadmap.md` (the first was the corrected-prompt control). **Not designed, not
  registered, not submitted:** its scope (models, tasks, arms, wordings, thinking), the
  registration and freeze, and every cluster action still need Omer's word, each
  separately.
- **Why:** an outside review of the merged draft (a model review Omer pasted) argued
  that the number of separate corpora, and the comparison of a tool arm with a baseline
  run seven weeks later, would cost the paper its credibility with reviewers. The facts
  it cites were checked against the tex and are right; its list of table typos (Owen,
  mismatched brackets, a dotted Delta) is not in the source and comes from its reading
  of the PDF.
- **ICAPS 2027 main track (checked 2026-11-25, call for papers):** 8 pages of main
  content plus references; rejected without review if other content reaches page 9;
  supplementary PDF allowed, anonymised, not in the proceedings. The merged draft has
  about 28 pages of main content. Omer raised the cut himself; an 8-page version is a
  new piece of work and replaces the "no word cap" way of writing for the submission.
  The long version stays as the thesis text.
- **Open (Omer):** the scope of the unified run; whether and how the Claude runs are
  redone (the session's suggestion is in chat); the 8-page structure (a blueprint from
  the same outside review, with the session's accept / revise / push-back in chat).
- **Unified run: design form written (2026-11-25), `development/unified_run_design.md`,
  open for Omer's answers.** Omer on the frontier models: use the opportunity to run the
  newer and cheaper Claude 5 and 5.5 models. Two facts found while writing the form and
  put in it: the new models do not accept a temperature setting, and Sonnet 5.5 and
  Opus 5.5 cannot run with thinking off (Haiku 5.5 and Sonnet 5 can). The session's
  recommendation there is Haiku 5.5 and Sonnet 5 with thinking off. Omer said he noted
  the session's replies to the outside review and to its 8-page structure; the rest
  follows after this form.
- **Datasets breakdown written (2026-11-25), `development/datasets_breakdown.md`**, on
  Omer's request, to see whether a full rerun can be avoided. Finding: RQ2, RQ3 and RQ1
  on the three validation tasks are already clean inside the October rerun. The one
  comparison that crosses two runs is RQ1 on solve and simulate. The session's
  recommendation: a small matched run of 5,400 trials (format-stated no-tools, tools
  plain, tools steered; solve and simulate; three models) in place of the 41,040-trial
  unified run. Omer's choice is open; his approval of the full run stands until he
  changes it.
- **Decided (Omer, 2026-11-25): option 1, the small matched run, replaces the full
  unified run.** 5,400 trials: three models, solve and simulate, no tools (format
  stated), tools plain and tools steered, all in one job. An outside review Omer
  consulted reached the same view that a full rerun can be avoided. Omer's aim: clean
  data in the body and fewer apologies. Agreed line: the body leads with clean results;
  the earlier runs, the fault and the registered deviations go to the supplement in
  full with one pointer sentence, and are never left out. **Omer accepted that the four
  items left in the body are constraints and observed behaviour, not defects:** small
  problems the planner always solves; the simulate tool's notation and the context
  limit; quantization; the Claude models' different conditions.
- **Points held against the outside review's wording advice:** the sentence on when the
  second reading was adopted is not dropped (in the new run the reader is registered
  before the run, so the question does not arise there); "within 4.0 points" is quoted
  with the registered criterion (met in three of six); the original grader does not
  give the same direction for Gemma on simulate.
- **How the work is split from here (Omer, 2026-11-25).** The session outlines the
  paper (sections, figures and tables in place, what each section must establish) and
  analyses; Omer writes the text himself, long, and shortens it later. No aiming at
  eight pages. The next session runs on Fable 5.2 at medium effort as orchestrator, with
  cluster work handed to an Opus agent at medium effort. The repository is to be cleaned
  of everything misleading, stale or irrelevant, and the paper sections that will not
  survive are to be removed. Language: as a colleague would say it, science before
  machinery. Handoff: `development/next_session_prompt.md`.


## 2026-11-25 (evening) — The matched run: registered and frozen

- **Decided (Omer, 2026-11-25: "Yes, accept all"): the matched run's open settings**, as
  the session recommended. A5: the no-tools message is the control's format-stated one.
  A6: the simulate tool stays as it is. A7: 16K context. A8: one grade fixed before the
  run (plan in the last code block on solve; a one-object-per-line trace also read on
  simulate), the same in every arm. A9: validator 0.1.5 with plans sent in lower case.
  A10: other settings as in October. ISS-029: the simulate answer key stays the cached
  trace; on six problems (barman p01 to p05, gripper p03) the prompt's plan can differ
  from the key's, 18 of 300 trials per arm, and the count is reported.
- **Registered and frozen the same day, before any trial.** Registration
  `reference/matched_run_prereg.md`; analysis `tools/reanalysis/matched_run.py`; package
  hash `1f3d0f84…`; PR #152. Five freeze gates passed; the independent review found no
  blocker in two passes.
- **Reporting rule fixed in the registration:** the body of the paper reports this run
  for RQ1 on solve and simulate whatever it shows; the October figures and the control's
  figures on these two tasks go to the supplement with a continuity table; RQ2 and RQ3
  stay on the October tool arms.
- **Known before the run, from old data:** the registered grade moves the tool arms on
  simulate well above October's grader (Gemma, plain wording: 60 of 300 against 25 of
  300). Lower-casing changed no trial on the old data.
- **Not done:** PR #151 (the submit flag for one job) is open; the harness commit is
  recorded in the registration when it is merged. No cluster step has been taken; the
  smoke and the full run each need Omer's word.
- **Also written for Omer the same day, open:** `cleanup_list.md` (nothing removed yet),
  `paper_outline.md` (four open choices), section B of `unified_run_design.md` (Claude
  models).

## 2026-11-25 (night) — The repository clean-up, carried out

- **Approved (Omer, 2026-11-25: "clean up approved").** The list was
  `development/cleanup_list.md` (deleted in the same change; `MOVES.md` records it). It
  goes in as one pull request.
- **Deleted**, each with a `MOVES.md` row and the commit where it last existed
  (`3044981`): the hit list `draft_C5_E1a.md`, the handoff prompt, the advisor outline
  on Corrêa et al. and its two Word files, five scripts of dropped or finished work,
  `submit_with_resume.sh`, the local smoke agent, five June PNGs, and the three
  `domains-hard*` fixture trees with their build scripts and test. The record of those
  fixtures stays in `reference/d1b_harder_items.md`.
- **Moved to `reference/`:** `control_prompt_fix_plan.md`, `datasets_breakdown.md`,
  `roadmap.md`. The plan is now `STATUS.md` and `paper_outline.md`.
- **Rewritten to the current line:** `STATUS.md` (short), the top-level `README.md`,
  `EXPERIMENTS_FLOW.md` (cut to a reference of the test setup), the cluster README, five
  skills, `paper/README.md`. Every statement that the unaided answers were sampled under
  a JSON schema is corrected in these documents. The same statement remains in comments
  of files under a pinned hash; those are not touched.
- **`unified_run_design.md` is cut to the Claude run.** Omer's answers of 2026-11-25:
  the same design as the open models (B2), no steered arm (B3), the Batch API (B4),
  PlanBench left as it is (B5). The models (B1) are being confirmed. The questions A5 to
  A10 were accepted as recommended and live in the matched run's registration.
- **The paper.** The Supporting Analyses section, the Methods and appendix parts that
  served it, the repair history of the Results with its appendix record, and thinking-on
  in RQ2 moved word for word to `paper/supplement_source.tex`, which is not compiled and
  does not sync to Overleaf. No sentence that stays was rewritten. Thirty sentences that
  point at moved parts carry a `% TODO(Omer)` comment, and five table references that
  would have been undefined now read "the supplement". The funnel figure stays with the
  PlanBench section. `main.tex` compiles with no undefined reference: 27 pages, down
  from 44.
- **Left in the body on purpose, each marked:** the sentence that the four RQ1 measures
  were defined after the data were collected; the caption sentences that say the
  no-tools rows are the control's format-stated cell under the second reading (they
  describe the rows as they are until the matched run replaces them).
- **`NUMBERS.md`:** seven marks added and no line rewritten: six headers that said "in
  no tex yet", and the September abstract block, marked as replaced.
- **Deferred:** the extension models and the gpt-oss effort flags in
  `cluster-experimenting/` and the script header comments (after the matched run is
  submitted); `tools/d5a_pilot.py` (after the Claude models are fixed); the
  Reproducibility Checklist (after the call is checked); backup zips for the control and
  the pilots; worktrees and merged branches. `CLAUDE.md` was not edited by the agent
  that did this work; its venue and data-rule lines are still the ones of 2026-11-22.
- **Decided (Omer, 2026-11-25): the Claude models are Haiku 5.5 and Sonnet 5.5** ("no
  reason for sonnet 5"). Haiku 5.5 runs with thinking off. Sonnet 5.5 cannot; it runs at
  its closest setting and is labelled in the paper as a model that thinks. The session
  had recommended Sonnet 5 for the matching setting and said what the choice costs
  before he chose. Neither model accepts a temperature setting. The run is not designed
  or registered yet.
- **Correction to the entry above:** `CLAUDE.md` was edited afterwards by the main
  session, in the same PR (#153), on Omer's approval of the clean-up list: venue, who
  writes what, and the lead data.
- **Correction (2026-11-25), Sonnet 5.5 and thinking.** The entry above says Sonnet 5.5
  cannot run without thinking. The API reference says otherwise in practice: the plain
  "off" setting is refused, but its lowest setting (`between_tools`, at effort `high` or
  lower) does no thinking before the answer and returns only the short notes the model
  writes between tool calls. So the no-tools arm runs without thinking, and the tool arm
  has notes between calls. This is close to the open models' setting and is what the run
  will use; the paper states it. Not yet checked on a live request.

## 2026-11-26 — The matched run is running; outline choices; the Claude run

- **The matched run's smoke passed (2026-11-25, job 24499771)** on all seven registered
  checks, and **the full run was submitted on Omer's word ("Yes, run it") as job
  24502726, 2026-11-26 07:09 IST.** The record is in `reference/matched_run_prereg.md`,
  sections 9 and 10 (PR #152).
- **Decided (Omer, 2026-11-26), outline choices.** The Claude results stay in their own
  small section for now, with the placement decision deferred; Haiku's result may be
  brought out. RQ3 quotes the registered trace-loss range in the table and the other
  reading in one clause. PlanBench stays in the body. The delivered rates on
  validate_domain and validate_problem are not computed now.
- **Omer's aim for this stage:** have every run submitted, open models and Claude, so
  that the waiting happens in parallel. He raised adding models of other providers
  (ChatGPT, Gemini, hosted Qwen); the session's view is in chat, and nothing is decided.
- **The Claude run, in work:** the runner and the registration draft are being written
  (no paid request before Omer has seen an itemized cost). Written in as the session
  recommends and open for him: the no-tools arm by Batch and the tool arm by live calls
  on the same day; each model's default effort, sent explicitly; a small paid pilot
  first.
- **Noted, not in work (Omer, 2026-11-26):** he wants to add one GPT model (his words:
  "gpt sol 6.2"; the exact model id is not checked) and one hosted Qwen model as an
  anchor to the open roster. He said to note it and not to develop it until he says so.
  The session's suggestion for the anchor, for when it is taken up: the same weights
  that run locally, hosted at full precision, so that quantization is measured; to be
  checked then, since hosts often quantize too. Keys for those providers are not set in
  his shell. Nothing is designed or built.
- **The Claude run (2026-11-26).** Omer: "launch the claude run", with the session's
  three recommendations in front of him. The runner (`tools/frontier55/`, branch
  `frontier/claude-55-run`) was reviewed by a second agent in two passes before any paid
  request. Pilot, 07:00 to 07:15 UTC: 640 trials, all checks passed, 11.43 dollars.
  Both models ran without thinking in both arms; Sonnet 5.5 wrote no note between tool
  calls in 160 tool trials. The full run (18,240 trials) started about 07:20 UTC with
  enforced limits of 60 dollars (Haiku 5.5) and 430 dollars (Sonnet 5.5). Registration:
  `reference/frontier55_prereg.md` on that branch. No answer is read before the analysis
  is written and frozen.
- **Decided (Omer, 2026-11-26): go on with the GPT and hosted Qwen models**, after he had
  first said to only note them. **The Qwen anchor is the same 35B weights at full
  precision** (his choice between that and Alibaba's flagship). Checked on the
  providers' pages the same day: the GPT model he named exists as `gpt-6.2-sol`; its
  reasoning cannot be turned off (lowest setting "low"), temperature is not to be sent,
  and its output cap counts hidden reasoning. `Qwen/Qwen3.6-35B-A3B` is served at bf16,
  as stated by the host, by Novita; most other hosts quantize it. Open: his word on
  `gpt-6.2-sol` at reasoning "low"; API keys for OpenAI and for the Qwen host, which
  are not set in his shell. Nothing paid can run before the keys exist.
- **Merged (Omer, 2026-11-26: "can we merge the open prs? i aint gonna review those").**
  PR #152 (the matched run's registration and frozen analysis) is on `main` at
  `a5682cd`, and PR #153 (the repository clean-up) after it. Not merged: #144 (Future
  Work wording from 2026-11-22; it edits files this clean-up moved or rewrote, and Omer
  now writes the prose; its one idea, whether the model should restate the tool's output
  at all, is kept as a future-work item in `paper_outline.md`) and #134 (release files,
  on hold while the submission is anonymous).

## 2026-11-26 (later) — Pick-up from the handoff; the ICAPS call and the checklist

- **State at 10:02 UTC, read without opening any outcome.** Matched run: three of six
  cells on the laptop (600, 1,200 and 600 rows); the cluster was not contacted. Claude
  run: both runners alive, tool arms at 3,099 (Haiku 5.5) and 2,108 (Sonnet 5.5) of
  4,560 rows.
- **The Claude analysis is being written** in a new worktree
  (`.claude/worktrees/frontier55-analysis`, branch `analysis/frontier55`: the run's
  branch with `main` merged in), from synthetic fixtures only, so that the running
  job's worktree is not touched. It stops before the freeze; points the registration
  leaves open go to Omer first.
- **ICAPS 2027 call, read 2026-11-26** (`icaps27.icaps-conference.org/calls/cfp`): the
  AAAI reproducibility checklist is not required, so it leaves `paper/main.tex` in the
  next paper PR. The call has its own Reproducibility section asking for hardware,
  benchmarks and software versions in the main paper; added to `paper_outline.md`,
  3.3. Supplementary material is optional, anonymised, at most 100 MB, and reviewers
  need not read it; the main paper must stand alone. The call gives the author
  response period as 2027-02-04 to 02-08.
- **PRs #144 and #134 are closed on GitHub**, not open as `STATUS.md` said.
- **The handoff file of 2026-11-26 is deleted**; its tasks are in `STATUS.md`
  (`MOVES.md`).

## 2026-11-26 (afternoon) — The matched run is complete and read out; the Claude analysis is a freeze candidate

- **The matched run ended 2026-11-26 12:34 IST** (job 24502726): six cells, 5,400 rows,
  every task on its first start, no preemption. Omer's go-ahead for the check and the
  copy: "Yes, check and copy". An Opus cluster agent copied the folders and logs with no
  results file or job log opened; it reported no outcome on its screen.
- **The frozen analysis was run once** with the package hash `1f3d0f84…`, and once more
  unchanged to write `NUMBERS.md` (byte-identical). No tripwire fired. Readout:
  `reference/matched_run_readout.md`.
- **What it says for RQ1, tools (plain) minus no tools, inside one run.** Solve: tools
  ahead for all three models: +50.3 [+37.3, +63.3] (Qwen3.5-9B), +36.0 [+23.0, +49.7]
  (Gemma-26B), +11.0 [+2.3, +19.7] (Qwen3.6-35B; adjusted p = 0.105, so "not after
  Holm"; with the tool named +21.7 [+11.0, +33.7]). Simulate: no model has tools ahead;
  for Gemma-26B the unaided arm is ahead (-14.0 [-25.3, -3.7], not after Holm).
- **One sentence of the merged draft changes:** the 35B's solve gap was "not shown"
  across two runs (+9.3 [+0.0, +19.7]); inside one run its interval is above zero. The
  rest keeps its direction and its size to within a few points.
- **Continuity (supplement):** the tool arms reproduce the October rerun within the
  5-point margin in 9 of 12 checks, the other 3 unresolved, largest estimate 2.7 points.
  The no-tools arm against the control: 2 of 6 met, 3 unresolved, one difference shown
  (Gemma-26B simulate, +4.3 [+1.0, +8.0], not after Holm).
- **Nothing goes near the paper before Omer has read the readout.**
- **The Claude analysis is written as a freeze candidate** (branch `analysis/frontier55`,
  commit `6f30ffe`, local): 846 fixture checks pass, no row of the run read. Seven
  points the registration leaves open are for Omer; an independent review is running.
  Not frozen.

## 2026-11-26 (evening) — RQ1 tables and figures rebuilt on the matched run; review of the Claude analysis

- **Decided (Omer, 2026-11-26): "Yes, rebuild".** The RQ1 solve, simulate and
  plan-length tables and the two by-length figures are rebuilt on the matched run, with
  a new table of the three arms and their paired differences (PR #154). Overleaf was
  pulled first (no co-author change). No paragraph was edited; the PR's body lists
  every sentence that quotes a superseded number, with the old and the new value.
- **What a reader of the new tables should know:** Table rq1-matched uses all 300
  trials of a cell and the simulate table 94 problems (282 trials), so one cell reads
  12.7 in one and 13.5 in the other. The planner-runtime column uses this run's planner
  calls for the open rows and the October run's for the Claude rows.
- **Review of the Claude analysis (gate 5), by an agent that did not write it:** no
  wrong number in the grade, the denominators or the statistics; three contrasts
  recomputed independently from the fixture rows matched exactly. One blocker: the
  registration's rule on failed batch items (section 6) had no code. Other fixes: halt
  per model, a tripwire for two arms answered by different model versions, the same-day
  rule counting later dates only. The fixes are in work. Not frozen.
- **Open for Omer, before the freeze:** the seven points listed in chat. On the first
  (a trial where the grading step failed) the reviewer's reading was implemented:
  wrong under the grade, classed for tool choice by its stored calls, and counted
  toward the error threshold only where the open models' rule counts it.
- **Omer accepted the open points of the Claude analysis ("Ok, all seven", 2026-11-26),
  and the analysis was frozen** the same day at package hash `0cbb69b7…` (branch
  `analysis/frontier55`, commit `621f07c`, pushed; registration, section 10), with no
  row of the run read. An eighth point (what "the first batch expired as a whole"
  means) is kept as implemented; it is checked against Sonnet's batch counts before
  the analysis runs.
- **Raised by Omer (2026-11-26):** the figures name Haiku and Sonnet by their earlier
  versions. They do so correctly today: those rows are still the old runs (Haiku 4.5,
  Sonnet 4.6). **Decided (Omer, 2026-11-26): "Own section only".** When the new run's
  readout is in, the Claude rows leave the RQ1 tables and the by-length figures and
  appear only in the table of the Claude section, under the names Haiku 5.5 and Sonnet
  5.5; the old rows go to the supplement.

## 2026-11-26 (later) — The Claude run is complete and read out

- **The run ended 2026-11-26 12:14 UTC:** four folders of 4,560 rows, every request on
  one UTC day, one batch per model with every item succeeded, no refusal and no error
  row; 20.25 dollars (Haiku 5.5) and 294.49 (Sonnet 5.5). Omer sent the console download
  of Sonnet's batch while the tool arm was still running; it was not opened or used, the
  runner fetched the batch itself.
- **The frozen analysis halted on one tripwire, which was audited before any reading:**
  six notes between tool calls in Sonnet's tool arm, with the provider's thinking-token
  count at zero on every turn. Reported as not separable. Then the analysis ran, and
  once more unchanged (byte-identical). PR #155.
- **What it says.** Haiku 5.5: tools ahead on solve (+21.3 [+7.7, +36.3]), domain
  validation (+17.5 [+7.8, +29.4]) and problem validation (+8.8 [+4.2, +14.0]); no
  difference shown on plan validation; on simulate the unaided arm is ahead (-20.3
  [-30.7, -11.0]). Sonnet 5.5 is right unaided in 94 to 99.7% of trials on four tasks,
  so only problem validation shows a gain (+3.8 [+2.2, +5.7]); simulate -8.7 [-17.0,
  +0.0]. The right tool is called (Sonnet 91.3 to 100% exactly right). Traces are lost
  between a right tool result and the answer in 78.0% (Haiku) and 53.0% (Sonnet) of
  trials, with a window of about a million tokens.
- **For the paper's story:** the draft's frontier sentences rest on Haiku 4.5 and
  Sonnet 4.6 (unaided solve 22 to 29%). The new models solve 73.7 and 94.0% unaided.
  These are different models under different conditions, so the change is not a
  measured effect; the sentences have to be rewritten on this run. The simulate result
  now holds for five models, and for the two with no window limit.
- **Post hoc, not registered:** with tools, 204 of Haiku's 300 simulate answers are the
  trace written as prose, which the grade does not accept. Open for Omer: whether a
  second, descriptive reading of those answers is wanted.
- **Found after the freeze:** one test checked that the clause map still said "not
  frozen" and failed from the freeze commit on. It was updated after the analysis had
  run; the test file is not under the package hash (registration, section 10).
- **Decided (Omer, 2026-11-26): "Yes, build it".** The paper gets a subsection
  "Frontier Models" with Table claude on the new run, and the rows of the earlier
  Claude runs (Haiku 4.5, Sonnet 4.6) leave every body table and figure for the
  supplement source (PR #156). No paragraph was edited; 27 paragraphs that quote the
  earlier runs are marked for Omer. The table's last column gives the share without an
  interval, for width; the intervals are in `NUMBERS.md`.
- **Asked by Omer (2026-11-26): an analysis of token consumption**, as possible
  material for a section or the Discussion, in the light of models getting better at
  formal planning tasks unaided. In work by a separate agent on branch
  `analysis/token-consumption`: descriptive and post hoc, total tokens and cost per
  right answer reported together, no ranking of the Claude models against the open
  ones on tokens (different tokenizers).

## 2026-11-26 (night) — Token consumption: the analysis, a second metric, and caching

- **The analysis is done (PR #157), descriptive and post hoc.** A tool trial uses 2.6 to
  6.4 times the tokens of an unaided trial for the open models and 7.6 to 10.3 for the
  Claude models, about 90% of it input. Per right answer on solve: 2.2 / 3.1 / 4.7
  (Qwen3.5-9B / Gemma-26B / Qwen3.6-35B) and 5.9 / 7.8 (Haiku 5.5 / Sonnet 5.5).
- **How to read that ordering (the session's note):** the per-trial overhead is about
  flat within each group (4.8 to 5.4; 7.6 to 8.0). What shrinks with a stronger unaided
  model is the number of extra right answers the overhead buys. Five models at one
  time, not a trend over time.
- **Asked by Omer: a metric that shows tokens against the success rate.** Chosen:
  coverage at a token budget (share of trials right within B tokens, the budget applied
  after the fact), with the break-even budget where the tools arm passes the unaided
  one. Solve: about 20,000 tokens for Qwen3.5-9B, Gemma-26B and Haiku 5.5; about 39,000
  for Qwen3.6-35B; about 41,000 for Sonnet 5.5 (never in 18% of draws). Simulate: no
  break-even for four of five models.
- **Asked by Omer: how to treat prompt caching so the arms compare fairly.** No figure
  carries a cache discount (Claude: caching not enabled, zero cached tokens reported;
  open models: every prompt token counted). Practice adopted, after Yang et al.,
  arXiv:2611.22238: uncached input, cacheable input and output reported apart; only a
  trial's own reuse counted; every conclusion stated over a cache price from 1 (as
  measured) to 0. Result: the ordering holds at every price; a right plan with tools
  costs no more than an unaided one only for Qwen3.5-9B and only near price 0;
  simulate barely moves. Claude dollars are given as billed, at list price for both
  arms, and as an estimate with the provider's cache prices (not billed).
- **Two older cost claims are contradicted and still unmarked:** the supplement
  source's "a right plan is cheaper with tools" (0.3 to 0.4 times; it counted the
  tool's result, on the May sweep) and the solve and simulate rows of `NUMBERS.md`
  S2-C (they divide by the October no-tools arm with the faulty message).
- **Sources to verify before citing:** Erol et al., arXiv:2504.13359 (cost of a correct
  answer); Kapoor et al., arXiv:2407.01502 (cost-controlled agent evaluation); Yang et
  al., arXiv:2611.22238 (cost accounting under prefix caching). The cache prices used
  for the estimate are from the API reference dated 2026-11-03.
- **Decided (Omer, 2026-11-26): the token material is not added to the outline;** it is
  placed for now as an optional section before the appendix. Done on the branch of PR
  #157: `\section{Token Consumption}` immediately before the Technical Appendix (which
  puts it after the references), with Table tokens (25 rows, generated by
  `tools/reanalysis/token_consumption_tex.py`) and three figures, factual captions and
  no body text. No other paragraph or caption changed, and no other part of the paper
  cites it, so it can be removed in one cut. The branch now sits on top of PR #156.
- **Decided (Omer, 2026-11-26): the optional token section stays where it is**, after
  the references and before the Technical Appendix.
- **Dated marks added** on the two older cost claims the token analysis contradicts: a
  mark on `NUMBERS.md` S2-C (its solve and simulate rows) and a comment above "What the
  Tool Costs" in `paper/supplement_source.tex`. Neither text was rewritten.

## 2026-11-29 — The token analysis is kept as an analysis, not in the ICAPS paper; the open PRs are merged

- **Decided (Omer, 2026-11-29): the token-consumption material does not enter the ICAPS
  2027 paper.** It is kept as an analysis that was made, under the date it was made
  (2026-11-26), and may be added if a full thesis is written. This replaces the two
  decisions of 2026-11-26 above that placed it as an optional section before the
  appendix.
- **Done:** the optional section "Token Consumption" is out of `paper/main.tex` (the
  file is byte-identical to the one of PR #156) and its three figures are out of
  `paper/figures/`; they were never on `main`, so nothing reached Overleaf. The section
  is kept as it was, table, figures and captions, in
  `development/token_consumption/section_for_thesis.tex`. The analysis, its script,
  output, tests and report are unchanged; the report has a status line.
- **The two dated marks stay** (`NUMBERS.md` S2-C, solve and simulate rows; the comment
  above "What the Tool Costs" in `paper/supplement_source.tex`): they warn against the
  older figures and hold whether or not the token analysis is in the paper.
- **Merged on 2026-11-29 (Omer: merge what is open):** #154, then #156, which held #155,
  then #158, which is #157 plus the change above. #155 alone conflicted with #154 in
  `tests/verify.sh`; #156 already held that resolution, so #155 came in with it. No PR
  is open.
- **Left open, Omer's:** `paper_outline.md` lists "cost in tokens" among the
  supplement's items; the line is older than this analysis and was not changed.


## 2026-12-01 — The paper file becomes an outline for Omer to write

- **Decided (Omer, 2026-12-01):** the Overleaf PDF should show, per section, a simple
  item list of what to discuss, not filled-in prose; Omer writes the text himself.
- `paper/main.tex` now follows the section order of `development/paper_outline.md`
  (Introduction, Background, Experimental Setup, Results RQ1 to RQ3 and Frontier,
  PlanBench, Discussion, Scope, Conclusion), each section a bullet list, the abstract too.
  The generated body tables and figures stay in place.
- The prose draft is kept word for word in `paper/draft_prose_2026-12-01.tex` (not on
  Overleaf). Supplement-bound floats, the technical appendix and the Reproducibility
  Checklist are only there now.

## 2026-12-01 (later) — The hosted runs go through a gateway; more models offered

- **The branch `frontier/gpt-qwen-run` is on GitHub** (pushed on Omer's request,
  2026-12-01). No pull request; it merges cleanly with `main`.
- **Decided (Omer, 2026-12-01): both hosted runs, GPT and Qwen, go through an inference
  gateway he has access to**, with a budget of 1,200 dollars that he can raise. He
  offered to add a Gemini model or any other relevant model. He pasted the gateway's key
  in chat; the session did not use it, store it or repeat it, and asked for it to be
  set in the shell and rotated.
- **The session's answer on the budget:** on the draft's estimate the two runs with
  their pilots cost 330 to 529 dollars, 1,127 in the worst case; without the half-price
  batch route the worst case is about 1,280. The runner's enforced spend limit holds
  either way. These are the public providers' prices; the gateway's are not known.
- **Raised by the session, open:** the Qwen run exists to measure the cost of the local
  4-bit quantization, so the gateway's Qwen must be full precision or that comparison is
  lost; a gateway can change a request on the way (it has to be checked that the model
  name returned, the usage counts, the reasoning setting and the tool calls pass
  through unchanged); the paper must say how the models were reached without naming the
  gateway's operator; each added model is its own corpus with its own registration, pilot
  and frozen analysis, and the deadline (abstract 2026-12-07, paper 2026-12-14) limits
  how many fit, not the budget. Recommendation: at most one more model, from a third
  vendor.
- **Decided (Omer, 2026-12-01): Gemini 3.1 Pro is the third vendor** in the frontier
  runs, beside GPT and the hosted Qwen, all through the gateway. He rotated the
  gateway key; the session saved it to a private file outside the repository
  (readable by him only) and never to the repo.
- **What the gateway's free listings show (2026-12-01, no model request sent):** it
  serves `gpt-6.2-sol` at 2.00 / 10.00 dollars per million tokens with no half-price
  batch route, `qwen3.6-35b-a3b` at no charge with its precision not stated, and
  Gemini 3.1 Pro at 2.00 / 12.00. Estimates: GPT 288 to 508 dollars, Qwen none, Gemini
  3.1 Pro 310 to 564 (rough: it reuses GPT's token volumes). It also serves
  `qwen3.5-9b` and a Gemma 26B build; whether full-precision twins of all three local
  models are wanted is Omer's to decide, and nothing was done about it.
- **In work:** the runner and the registration draft are being adapted to the gateway
  (three runs: GPT, hosted Qwen, Gemini 3.1 Pro), with no network call. Then an
  independent review, the itemized cost to Omer, and a pilot on his go-ahead.
- **Decided (Omer, 2026-12-01): GPT and Gemini 3.1 Pro run at their default thinking
  setting.** No thinking field is sent; what each provider reports is recorded.
- **Plumbing probes (Omer's go-ahead: "Yes, even 10$"; about a dozen tiny requests,
  half a cent, not part of any dataset).** GPT's native request form works through the
  gateway and echoes a default effort of "medium"; the hosted Qwen runs with thinking
  off and temperature 0 and is served by a newer vLLM (0.29.0, against 0.20.2 locally)
  that thinks by default unless told otherwise; Gemini thinks by default and its tool
  calls round-trip when its whole reply is passed back. No retry or switch of
  deployment was reported by the gateway on any request.
- **Found by the probes: for Gemini the output cap counts hidden thinking** (a cap of 40
  tokens gave 34 of thinking and 2 of answer); the provider documents the same for GPT.
- **Decided by the session on Omer's delegation ("what fits best the experiments we
  made or what will produce the most honest and methodologically correct results;
  choose whichever complies"): the output cap applies to the visible answer.** In every
  other run thinking was off, so the cap of 8,192 and 6,144 tokens was room for the
  answer. For GPT and Gemini the request's cap is the registered cap plus a thinking
  allowance (16,384 tokens for the pilot; doubled once, by a rule written before the
  pilot, if more than 1% of a run's pilot responses use it up). An answer whose visible
  part exceeds the registered cap is counted and graded wrong, the conservative mirror
  of an open model's answer being cut there.
- **The hosted Qwen's precision is not established.** The host's documentation that Omer
  passed on describes several quantized builds and serving variants of this model,
  and does not say which the gateway hosts. Registered
  reading unless the gateway's catalogue card establishes FP8 or BF16 before the
  freeze: the same model in a hosted build of unstated precision on another serving
  stack, a robustness check of the local result, and not the cost of quantization. A
  full-precision twin would need the original host (Novita); not pursued.
- **Cost:** with default thinking and a thinking allowance the earlier worst-case
  figures no longer hold; the estimate is unknown until the pilot measures the thinking
  per request. The enforced spend limit per run stands.
- **Decided (Omer, 2026-12-01): the hosted Qwen run stays on the gateway and its
  precision is not chased further.** His words: "just note that it wasn't ran on bf16,
  no apology. just another run with a single different setting than the one we ran on
  the cluster... I'm okay with it." It is a second run of the same model on a hosted
  deployment, stated as a fact. **How the session will have it written, since two parts
  of that sentence are not established:** the host does not state the precision of its
  build, so the paper says "precision not stated by the host" and not "not BF16"; and
  more than one thing differs from the cluster run (the build, the server version,
  the hardware, a gateway in between, the date), so it is not described as differing in
  one setting. One factual sentence in the setup; the list of differences in the
  supplement. No claim about quantization is made from it.

- **Independent review of the hosted runner (2026-12-01).** Sound: the trials, the
  three wordings, the prompts, the tools and the grade are those of the Claude run,
  imported and not rewritten; the key reaches no file and no printed line; no request
  can go to another host; no printout shows a success rate. Faults, all in the guards
  and all sent back for fixing before the pilot: a spend stop could be passed about
  twofold when both arms of a model ran at once; the dollar stop was checked only after
  a reply; a request that failed after it was sent was counted as free; error text was
  cleaned of the backend's address only after a first good reply; the listing probe
  followed redirects; the "answer over the cap" label guessed when the provider gave no
  thinking count. Decided by the session before the pilot: Gemini caches repeated input
  by itself and has no switch for it, so its cached-token count is reported and does
  not fail the pilot check; for GPT the provider's no-caching setting is sent, and
  cached tokens there go to Omer.
- **Pilot approved (Omer, 2026-12-01: "Yes, run pilot")** for GPT, Gemini 3.1 Pro and
  the hosted Qwen: 160 trials per cell, estimate 23 to 51 dollars, stops of 60 dollars
  each for GPT and Gemini and 1,500 requests for the hosted Qwen. It starts after the
  fixes.
- **Asked by Omer: replace the cluster runs with the gateway's roster? The session's
  advice: no, add to them.** On the cluster the weights, the server version and the
  settings are known and anyone can repeat the run; on the gateway the build's
  precision is not stated, the server can change, and nobody outside can rerun it. The
  cluster runs stay the lead data for the open models.
- **Decided (Omer, 2026-12-01): Claude Haiku, Sonnet and Opus are added to the gateway
  runs** ("so that the comparison is identical by provider"). The gateway lists Haiku
  5.5, Sonnet 5.5 and Opus 5.5, each through two cloud hosts. A new corpus, never
  pooled with the direct-API Claude run of 2026-11-26. Open: which of the two Claude
  runs the paper's rows come from, and the thinking setting.
- **Decided (Omer, 2026-12-01): PlanBench is rerun through the gateway as a replacement
  for the filed PlanBench study**, with the models of the single-task experiment. The
  filed study (Haiku 4.5; two domains, 600 instances a cell, 2,400 trials, about 40
  dollars) stays as filed and is not pooled with the new one. The new one needs its own
  registration. For the open models the gateway's builds are not the cluster's builds;
  that is stated wherever the two are shown together.
- **Budget and roster (Omer, 2026-12-01):** he will raise the cap when needed; the
  gateway serves many more models and the roster can grow. No model beyond those named
  above is added yet.
- **Asked by Omer: were harder problems added to the single-task experiment? No.** The
  problem set is the same 100 problems (20 domains, five each) in every run. It matters
  for the strong models: Sonnet 5.5 unaided is right in 94 to 99.7% of trials on four
  of the five tasks, so there is little room for a tool effect to show, and stronger
  models leave less. No decision taken.
- **Decided (Omer, 2026-12-01): the paper's Claude rows come from the new gateway run**
  ("a new hub run is definitely the superior choice"), so that all three vendors go
  through one route. The direct-API Claude run of 2026-11-26 stays as filed and moves
  to the supplement as a check beside it; the two are never pooled. **The Claude models
  on the gateway run at the provider's default thinking setting**, the rule of GPT and
  Gemini (nothing sent). The run of 2026-11-26 had Haiku's thinking off and Sonnet at
  its lowest setting, so the two Claude runs differ in that as well as in the route.
- **Open facts about the gateway go to Omer as one list of questions** (2026-12-01); he
  looks them up in the gateway's documentation and returns the answers as a file. The
  answers are used for the registrations; the documentation's text is not copied into
  the repository.
- **Pilot of the three hosted runs, 2026-12-01 (counts only; no answer was read as
  right or wrong).** 160 trials per cell, 960 in all, runner commit `11502ba`, after a
  second review pass found no blocker. Spend at list prices: GPT 7.90 dollars, Gemini
  3.1 Pro 15.74, hosted Qwen none. No failed try, no lost trial; every refused request
  was a capacity 429 that the runner waited out. The hosted Qwen passes its check. GPT's
  and Gemini's folders fail on three rules that the counts show were too strict, and
  the session amends them before any outcome is read: (a) a row cut by the storage
  limit fails only when it is not also over the visible cap (the two cut rows are
  simulate answers of about 22,000 visible tokens against a cap of 6,144, so they are
  wrong by the registered rule either way); (b) Gemini's thinking count, when the
  provider leaves it out, is taken from the completion and text counts where those
  give it exactly; (c) Gemini returned one response slightly above the cap that was
  sent, which is reported and does not fail the check. Thinking: GPT uses little (28 to
  99 tokens per request by task), Gemini a lot (1,600 to 4,500 unaided, up to 21,700),
  and the allowance of 16,384 stays (0 and 0.21% of responses used it up).
- **Measured cost of the full runs, from the pilot's spend per task:** GPT about 190
  dollars, Gemini about 380, hosted Qwen none (about 27,000 requests). The gateway's
  own cost headers come to about a quarter less than list price; the runner and the
  paper keep list prices.
- **Speed.** At four requests at a time a full Gemini run would take about a day, and
  the registered rule asks for both arms of a model on one UTC day. The full runs
  therefore start just after 00:00 UTC with more requests in parallel.
- **Probes of 2026-12-01 (under 2 cents):** Claude Haiku, Sonnet and Opus 5.5 answer and
  call tools through the gateway on both cloud routes; with nothing sent Haiku thinks at
  least sometimes, so the visible-cap rule applies to the Claude runs too. The hosted
  Qwen3.5-9B works with tools. **The gateway lists a Gemma 26B build but its deployment
  answers "not found"**, so Gemma 26B cannot be run there today.
- **PlanBench through the gateway, scoped (read-only pass over the filed study).** The
  filed study is task t1 on Blocksworld and Mystery, 600 instances a cell, with tools
  against a matched no-tools arm, plus two instruction rungs. Pools, prompts, grader
  and statistics carry over; the driver has to be rebuilt for the gateway. Measured
  size per model: 2,400 trials, about 50.7 million input and 4.3 million output tokens
  before thinking. Open for Omer: the model list without Gemma, the rungs, and whether
  the open models keep the 16,384-token window there.
- **Hold (Omer, 2026-12-01).** Nothing is
  sent to the gateway until he says so: no full run, pilot, probe or model listing. The
  pilot's rows stay unread and unused. Code, drafts and reviews that send nothing go
  on. The full runs, the Claude runs and PlanBench through the gateway all wait.
- **2026-12-01: the hosted-runs branch was taken off GitHub on Omer's word**; the
  repository is public. The branch and two later commits (the pilot-check amendments
  and the three Claude runs) exist on the laptop only and are not pushed while the
  hold stands. Omer also returned the answers of the gateway's documentation to the
  session's question list. Most points are not documented there, so the pilot's own
  measurements stand. What they settle: there is no batch route; the higher GPT price
  above 272,000 input tokens is part of the gateway's cost settings; Gemini's caching
  is on by default with no way to decline it; Claude can also be reached in its native
  request form. **They do not cover permission to publish.** The hold stands until Omer lifts it.
- **2026-12-01: Omer lifted the hold on the gateway runs.** A duplicate-request test
  (about one cent) showed that the gateway returns a fresh answer to a repeated
  request on all four routes in use, so the request shapes stay as piloted. Second set
  of documentation answers received: a used-up key answers with a stated error, which
  the runner already halts on; the answers still name no permission to publish, so
  the direct-API Claude run and the filed PlanBench study are kept usable as
  fallbacks.
- **Order of the gateway work (Omer, 2026-12-01): "first the single task run, then the
  PlanBench; Opus is less of a priority."** So: the full runs of GPT, Gemini and the
  hosted Qwen (scheduled for the night of 2026-12-02 UTC), then Claude Haiku and Sonnet
  on the same tasks, then PlanBench, and Opus last. **Working rule from him the same
  day:** raise major issues before a run and then run clean; settings as close as
  possible to the existing experiment, each real difference stated once as a fact, no
  trail of caveats. Raised and left as they are: the budget (Opus and PlanBench need a
  raise), the time PlanBench needs, and that the direct-API Claude run and the filed
  PlanBench study stay usable. Gemma 26B is left out of the gateway runs.
- **Pilot of Claude Haiku 5.5 and Sonnet 5.5 through the gateway, 2026-12-01 (counts
  only).** The code passed an independent review first. 160 trials per cell; 0.70 and
  11.85 dollars at list prices; no failed try, no lost trial. The route caches input by
  itself, as Gemini's does, so cached tokens are reported and do not fail the check;
  the check then passes on all four folders. The visible-answer counts were checked
  against the answers' lengths and are sound. Measured full-run cost: Haiku about 20
  dollars, Sonnet about 333. **Both full runs are scheduled with the other three for
  the night of 2026-12-02 UTC** (stops: GPT 280, Gemini 500, Haiku 40, Sonnet 450
  dollars; hosted Qwen 32,000 requests).
- **The analysis of the hosted runs was frozen on 2026-12-01, before the first request
  of any full run** (package hash `7ce02e399de2cffcaa5e5c7661e6e40960f484da87046834d3e8e66bb670c8dd`,
  local tag `hosted-runs-analysis-frozen-20261201`). It follows the frozen Claude
  analysis of 2026-11-26: the same grade, the same paired tools-minus-no-tools contrast
  per task, the same tables for RQ2 and RQ3. Five gates: typed load, constants as
  checks, a clause map, a synthetic fixture with planted traps (970 checks), and an
  independent review in two passes; the reviewer recomputed ten results by hand and they
  match. Its one blocker was applied: a stray reply (a gateway retry, a cached token, a
  second start) is reported and no longer discards a run. Eleven readings the
  registration left open are listed in the freeze record and were settled by the
  session on Omer's delegation; none changes a headline number. All five full runs
  start from one reviewed runner commit.
- **Decided (Omer, 2026-12-01): the hosted open-model group is widened by ten models**
  ("if all doesn't cost let's take all ten"), beside the hosted Qwen3.6-35B, and the
  GPT and Gemini runs stay ("we still want the GPT, Gemini frontier as well side by
  side"). Chosen from a free tool-calling probe of thirteen candidates as those that
  run under the cluster models' settings (tools work, thinking off, temperature 0):
  Qwen3.5-9B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B, Gemma-4-31B,
  Llama-3.3-70B, Nemotron-3-Nano-30B, DeepSeek V4 Flash, GLM 5.3 Flash. Left out:
  three whose thinking could not be switched off the same way and one that did not
  call the tool. What it is for: a ladder of sizes within one family under identical
  settings, and a few other families, so that RQ1's "how does the gain change with the
  model" rests on more than three models. They are a group of their own beside the
  three cluster models, never pooled with them. The session's reading of "side by
  side": the hosted open models and the frontier models appear next to each other in
  the paper as two blocks, with no ranking or test between them.
- **Pilot of the ten added hosted open models, 2026-12-01 (counts only).** 160 trials
  per cell each. Eight pass the plumbing check outright: Qwen3.5-9B, Qwen3.6-27B,
  Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B, Gemma-4-31B, Llama-3.3-70B, GLM 5.3 Flash.
  **Nemotron-3-Nano-30B stays in:** its tool arm fails only the "at least 95% non-empty
  answers" item because in 64 of 160 trials the model kept calling tools until the
  turn limit and gave no answer; that is the model's behaviour and is data, not a
  fault of the set-up. **DeepSeek V4 Flash is left out:** 5 of its 160 no-tools answers
  carried thinking text although thinking was switched off, so it does not run under
  the group's settings (the rule the other three were left out by). Nine models are
  run. A start-up check refused by a busy gateway stopped seven pilots halfway; the
  launch scripts now wait and resume in that case, for every run, and the runner is
  unchanged.
- **The night of 2026-12-02 UTC, state at 04:45.** The five full runs started at 00:05
  from one runner commit. The key's rate limit is shared by all runs (refusals arrive
  in the same second across providers), so five runs at once went at about a third of
  the pilots' pace. Rows by then: GPT no-tools complete and its tool arm begun; Sonnet
  no-tools 91%, Haiku 71%, Gemini 52%, hosted Qwen 49%. At that pace not all five could
  finish both arms within the UTC day, which the registered same-day rule asks for.
  **The free hosted Qwen run was stopped at 04:50** to leave the capacity to the four
  paid runs; its partial folder is set aside unused
  (`results/hosted-qwen36-stopped-20261202`) and the run is repeated later with the
  other hosted open models. Open for Omer: what to do if a paid run still crosses
  midnight UTC.
- **Decided (Omer, 2026-12-02, before any outcome was read): "not continuous is fine if
  each run is set up identically."** The same-day rule of the hosted runs is replaced:
  an arm may end on a later day than it began, and a run may be stopped and resumed,
  as long as every start of both arms has the same runner files, request settings,
  prompts, tools and model id. The dates of each arm and what the host shows of its
  backend are reported. The frozen analysis is amended for this and frozen again
  before it is run; it had not been run and no row had been read. Consequence: the
  hosted Qwen3.6-35B run that was stopped at 04:50 UTC is kept and resumed from the
  same runner commit after the four paid runs, and the nine added open models need not
  each fit into one day.
- **The analysis of the hosted runs was frozen again on 2026-12-02, about 05:00 UTC**
  (package hash `8353f75e0f1e069ef9a5af8478c564f5ba42b876036aae83a7c3ac0bb91f4927`, local
  tag `hosted-runs-analysis-frozen-20261202`), with the one change Omer decided that
  morning: a run is judged by whether every start of both arms was set up identically,
  and no longer by the calendar day; dates are reported. The reviewer checked the
  change, reproduced the hash and recomputed four results by hand. The first freeze
  (`7ce02e39…`) was never used: the analysis had not been run and no row read.
- **2026-12-02, asked by Omer: the open models and PlanBench are scheduled ahead; he
  will raise the budget.** The hosted open models' full runs are queued to start by
  themselves when the four paid runs end: the paused Qwen3.6-35B resumes first, then
  the nine added models, five at a time. Their analysis is being written as a small
  extension of the frozen one and is frozen before any of their rows is read.
  **PlanBench through the gateway is being built** (driver, registration draft,
  analysis): the filed design (task t1, Blocksworld and Mystery, 600 instances a cell,
  with tools against matched no tools, the same grader and tests), each model with
  exactly its single-task settings; the two extra instruction rungs are dropped; GPT,
  Gemini, Haiku and Sonnet first, the hosted open models after, Opus last. It cannot be
  queued before its driver is reviewed and a small calibration has run. **A correction
  by the session:** it had told Omer that with the 16,384-token window about half of
  the open models' with-tools PlanBench trials would run out of room. The scoping
  figures say otherwise: about 4% of trials exceed the window and about 12% come close,
  by the filed run's token counts. The open models therefore keep the window of the
  single-task runs in PlanBench. **The bottleneck is now the key's rate limit,** not
  money: all runs share it.
- **State at 08:45 UTC, 2026-12-02, and a correction.** Rows: GPT no-tools complete,
  tool arm 2,071 of 4,560; Sonnet no-tools complete, tool arm 1,905; Gemini no-tools
  complete, tool arm 172; Haiku no-tools 4,469 of 4,560, held back by refusals and
  resumed eleven times by the launch script. **The limit is not on the key as a whole,
  as the session had said:** the gateway's own refusal text names a priority-based
  limit per model ("Priority: dev ... Model saturation: 70.4%"), so a run is slowed
  when its model is busy for everyone and our key has the lowest priority. The hosted
  open models sit on their own deployments, so their full runs were started at 08:47
  beside the paid runs instead of after them: the paused Qwen3.6-35B resumed from
  2,213 rows, and the nine added models started thirty seconds apart.
- **PlanBench through the gateway is built** (driver, analysis, registration draft; 327
  checks; the filed study's analysis output is byte-identical after the edits) and is
  with an independent reviewer. Cost at list prices before thinking tokens: GPT 145
  dollars, Gemini 153, Sonnet 145, Haiku 7, Opus 290, open models none.
- **The analysis of the nine added open models is written** as an extension of the
  frozen one, reviewed with no blocker (seven results recomputed by hand), two small
  fixes pending before its freeze.
- **The analysis of the nine added hosted open models was frozen on 2026-12-02, about
  09:00 UTC** (package hash `729e7e61428388f8e1656dd848bc0f7d2ded25c61c7cf08551c06cdbf7e7d89f`,
  local tag `hosted-open-runs-analysis-frozen-20261202`): the frozen analysis of the
  hosted Qwen3.6-35B applied to each run, one descriptive table across the group ordered
  by model size, and Qwen3.5-9B beside its cluster run. Their full runs had started
  that morning; the analysis had not been run and no row read. The frozen package of
  the frontier runs is unchanged by it.
- **09:05 UTC, 2026-12-02: the open models were paused again, by measurement.** In the
  eleven minutes after they started, the four paid runs went at about a quarter of
  their earlier pace (GPT's tool arm 24 rows against about 85, Sonnet's 21 against
  about 100) while the laptop was idle. So the runs do share a limit on the key, on
  top of the per-model priority limit the refusal text names; the session's two earlier
  readings were each half of it. The paid runs keep the capacity; the open models (rows
  so far kept: Qwen3.6-35B 2,248, four others a few each) start again by themselves
  when the paid runs end.
- **PlanBench driver reviewed (independent, 2026-12-02):** money handling, secrets, the
  prompt texts, the instances and the grade found sound; the filed analysis is
  byte-identical after the edits; one contrast recomputed by hand. Fixes asked before
  the graded run, being applied: the set-up check across both arms at every start, a
  written pass rule for the calibration (plumbing only, counts reported, no rate of
  right answers shown), the 500-dollar rule in code, a dollar stop for the one open
  model that is billed.
- **2026-12-02, at Omer's request: the gateway's address and operator are kept out of
  the repository.** Seven earlier entries of this log and one of `STATUS.md` were
  reworded today, on his explicit word, to remove details that identify the access
  route; nothing else in them changed. The runner branches that hold the address stay
  on the laptop, and a local guard refuses to push them. For publication the code gets
  a cleaned copy in which the address, the key variable and the gateway's model ids
  are read from the environment, and the result folders are scrubbed of them before
  any data release.
- **PlanBench through the gateway: calibration passed and analysis frozen (2026-12-02,
  11:30 UTC).** The calibration of GPT, Gemini, Claude Haiku and Claude Sonnet (20 + 20
  instances, both arms) passed its registered rule on counts alone: every trial has a
  row, no rejected request, set-up identical in both arms, no trial over the visible
  cap. No answer was graded. Cost 4.55 dollars. From it the graded runs are estimated
  at 136.62 dollars for the four models at list prices (Haiku 3.15, GPT 24.35, Sonnet
  47.26, Gemini 61.86), about a third of the earlier estimate, because the models
  think little on these problems. The analysis was then frozen at package hash
  `5f508e9c6ea4dc2e8ac71169207b6b49cf60d8c2e3ab50767af7b123adec05f3` (local tag
  `planbench-hub-analysis-frozen-20261202`). Two independent reviews came before the
  hash: the first found the statistics correct and four gaps (the analysis did not
  check strictly that a folder was graded, the over-the-cap flag, or the registered
  settings; a pool with no answer at all could not be graded), all fixed before the
  freeze with planted bad folders in the tests; the second cleared it. The requests
  the graded runs send are byte-identical to the calibration's.
- **Order of the remaining runs (Omer, 2026-12-02):** each frontier model's PlanBench
  graded run starts after that model's single-task run is complete; the ten hosted open
  models' single-task runs start after the four PlanBench runs, because the open models
  slowed the paid runs fourfold when they ran beside them. Both are armed to start by
  themselves. With the single-task runs heading for about 870 dollars at list prices,
  the four frontier models' single-task and PlanBench runs fit under the present
  budget of the key; Opus does not.
- **Frontier table and bullets now show the four gateway models (Omer, 2026-12-02).**
  All four paid single-task runs completed on 2026-12-02 with 4,560 rows in both arms
  (GPT ended six trials short and was resumed under the same set-up) and were read with
  the frozen analysis (package `8353f75e…`); no tripwire fired. Omer: the paper's
  frontier table and figures are replaced by these models; it is extended when the
  hosted open models finish; no results narrative or conclusion is written by the
  session. Done on branch `paper/hub-frontier-table`: Table `tab:claude` became
  `tab:frontier` (GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5; same
  columns; rows generated by `tools/reanalysis/hosted_runs_tex.py`), the Frontier
  bullets of `paper/main.tex` and of `paper_outline.md` section 7 hold the results with
  a TODO to conclude when the open models complete, and `NUMBERS.md` has the block
  "Hosted frontier runs". Bottom line of the rows: without tools the four models are
  right on 97 to 100% of solve and validate_plan trials; tools are ahead after Holm
  only on GPT validate_problem and on Haiku validate_domain and validate_problem; no
  difference is shown on solve or simulate for any of the four; simulate stays at 48
  to 72%, with many answers over the visible cap. The dated prose draft
  (`paper/draft_prose_2026-12-01.tex`) still carries the earlier table and was not
  touched.
- **Route check and output review of the four frontier runs (2026-12-02).** Checked on
  the stored record of every request and response (36,480 trials): no tool call in any
  no-tools trial; in the tools arm only our tools were called (six of the seven); no
  web-search item, grounding, URL context or server-side tool charge in any response;
  the prompt sizes counted by the providers leave no room for a hidden prompt or tool
  definition. An independent reviewer read about 750 sampled trials and scanned all of
  them: no outside help, no caching, no refusals.
- **Decision (Omer, 2026-12-02): "If VAL says a file is valid, then it is."** Five
  numeric domains (block-grouping, delivery, drone, gardening, zenotravel-numeric) have
  no active `:requirements` line, and without tools the frontier models often call them
  invalid for that reason (GPT 75 of its 85 unaided validate_domain errors, Gemini 26
  of 26, Haiku 32 of 38, Sonnet 0 of 1). The answer key stands: VAL accepts all 120
  valid files (block "VAL cross-check of the answer key" in `NUMBERS.md`), these five
  among them. No split by these domains is added and no fixture is changed.
- Facts from the same review, changing no reading: in 33 Claude tool-arm trials (Haiku
  20, Sonnet 13) the response over the cap is the tool call in which the model retyped
  the files, counted wrong by the registered per-response rule; the five valid plans of
  a problem are one plan repeated for 99 of 100 problems (as `domains/README.md`
  records; the intervals are over domains); every wrong verdict on validate_plan with
  tools comes from a plan retyped with an action dropped or added.
- **PlanBench through the gateway, the four frontier models: run, graded and read
  (2026-12-03).** The graded runs ended on 2026-12-02 (1,200 rows per arm and model, 180
  dollars at list prices), were graded with the patched benchmark script and VAL, and
  read with the frozen analysis (package `5f508e9c…`). Bottom line: the benchmark is at
  its ceiling for these models. Without tools GPT, Gemini, Haiku and Sonnet are right on
  96.0 to 100.0% of the 600 instances in both Blocksworld and Mystery Blocksworld; with
  tools 99.0 to 100.0%. The only difference holding after Holm is Haiku on Mystery
  (576 to 598 of 600, +3.7 points). Gemini and Sonnet call the planner on about half to
  two thirds of the plain Blocksworld trials and on more than 90% of the Mystery ones.
  Figures in `NUMBERS.md`, block "PlanBench through the gateway". Not in the paper file
  yet. The ten hosted open models' single-task runs started by themselves at 23:38 UTC
  on 2026-12-02; their PlanBench and Opus are still to run.
- **The output cap is to be discussed in the paper (Omer, 2026-12-03).** On seeing the
  frontier models at 96 to 100% on PlanBench without tools, Omer asked whether that
  holds under a conventional output cap. Post hoc recount of the stored answers (right,
  and every response within the cap, thinking and answer together): under 4,096 tokens
  unaided Mystery is GPT 600, Sonnet 597, Haiku 453, Gemini 300 of 600 (as run: 600,
  598, 576, 598); with tools 600, 599, 594, 585. GPT and Sonnet do not depend on the
  cap; Haiku and Gemini reach their unaided Mystery score through long thinking (median
  2,419 and 4,070 thinking tokens). A note with these figures and "consider showing the
  cap effect" was added to the Frontier Models section of `paper/main.tex` and to the
  outline (branch `paper/cap-note`); wording and placement are Omer's. Also found: the
  gateway reports the provider's time per request, so a clean model time per trial
  exists for these runs (`NUMBERS.md`, block "Output cap and response time").
- **PlanBench section of the paper waits for the open models (Omer, 2026-12-03).** It is
  rebuilt once, when their PlanBench is read, with the frontier rows beside them.
- **Gemma-4-31B removed from the hosted open group (Omer, 2026-12-03, "Cancel gemma lets
  remove it").** Its single-task run was stopped at 08:10 UTC with 656 of 4,560 no-tools
  rows; it ran at about half the pace of the other open models and would not have ended
  before about 8 to 9 December. The rows stay on disk, unread and outside every
  analysis. The hosted open group is now the hosted Qwen3.6-35B plus seven added
  models (Qwen3.5-9B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B,
  Llama-3.3-70B, Nemotron-3-Nano-30B), with GLM-5.3-Flash undecided: its run stopped
  itself at 06:37 UTC on 2026-12-03 with 2,626 no-tools rows when the gateway began
  answering under another model name (the runner's guard; no row of the other name was
  written).
- **GLM-5.3-Flash dropped from the hosted open group (Omer, 2026-12-03, "Drop GLM").**
  Its run had stopped itself at 06:37 UTC when the gateway began answering under another
  model name; it is not resumed. Its 2,626 no-tools rows stay on disk, unread and
  outside every analysis. The hosted open group is final at eight models: the hosted
  Qwen3.6-35B, Qwen3.5-9B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B,
  Llama-3.3-70B and Nemotron-3-Nano-30B. Left out, each for a stated reason:
  DeepSeek-V4-Flash (thinking text in answers with thinking off, pilot), Gemma-4-31B
  (too slow to end in time), GLM-5.3-Flash (the gateway changed what answers under its
  name mid-run). PlanBench for the open models covers the same eight.
- **Four hosted open models first, four paused (Omer, 2026-12-03, 11:37 UTC).** The
  gateway's limit is shared over the key, and the with-tools arm of an open model is far
  slower than its first arm (Nemotron: 161 rows in about three and a half hours), so
  eight runs side by side risked ending after the deadlines. Kept running: the hosted
  Qwen3.6-35B and Qwen3.5-9B (each has a cluster run beside it), Llama-3.3-70B (another
  family) and Qwen3.5-397B (the largest). Paused, rows kept, resumed by themselves when
  those four end: Qwen3.6-27B (1,901 no-tools rows), Qwen3.5-35B (2,242), Qwen3.5-122B
  (2,273) and Nemotron-3-Nano (4,560 and 161 with tools). The order was fixed before any
  open-model result was read. The paper reports the models that complete; nothing is
  assumed about a model that does not.

- **Early look at two complete no-tools arms (Omer's request, 2026-12-03, about 16:30
  UTC).** While the with-tools arms were still being collected, Omer asked for a first
  look at the no-tools arms that were complete: the hosted Qwen3.6-35B and
  Nemotron-3-Nano (4,560 rows each). Both analyses were frozen on 2026-12-02, before any
  full-run row was read, so the look cannot change how anything is computed. It used the
  frozen loader and grader by import, from a script outside the repository, and wrote
  nothing into the repository. The figures were given in the session only: they are not
  in `NUMBERS.md` and not in the paper, and the registered readout (both arms, the
  contrasts, the tripwires) is still the frozen analysis on complete runs. No decision
  about which runs continue was taken from the look. The three short no-tools arms
  (Qwen3.5-9B at 4,555, Llama-3.3-70B, Qwen3.5-397B) were not read.
- **All hosted open runs paused for a review, the same four started again (Omer,
  2026-12-03).** At 18:09 UTC Omer paused every run to see what had been collected; at
  19:38 UTC, on his word, the same four started again under the same set-up (hosted
  Qwen3.6-35B, Qwen3.5-9B, Llama-3.3-70B, Qwen3.5-397B), from the rows on disk. The
  other four stay paused and resume by themselves when these end, as decided at 11:37.
  The order was chosen from the time left and from what each model adds to the design,
  with no result in hand for the choice. What the run records show about pace (counts
  and timings only): one limit shared by all our requests fixes the total, about 800
  rows per half hour whether eight models ran or four, so fewer models at once means
  complete models sooner. Omer's key for the gateway expires on 2026-12-08; every hosted
  run, the open models' PlanBench included, has to end before that unless it is extended.
- **Hosted Qwen3.5-9B cancelled (Omer, 2026-12-03, about 22:20 UTC).** Omer wrote
  "Cancel 9b" in the tracker session and had it passed on; his words were read in that
  session's record before acting. The run was stopped at 22:21 UTC. Rows kept and not
  read: no-tools 4,560, with tools 723 of 4,560. The with-tools arm had slowed to 17 to
  32 rows an hour (this model's own token limit for our priority class was used up on
  most requests), so it could not have ended before the key expires. With one arm only
  the run is outside the frozen analysis; the cluster run of Qwen3.5-9B is not touched.
- **Hosted Llama-3.3-70B: the with-tools arm cannot run as registered (2026-12-03, 20:50
  UTC).** After 6 trials the gateway rejected a request with HTTP 400: this serving of
  the model accepts one tool call per reply only. The registered rule for such a
  rejection is that the arm stops, and it did. The runner sends no setting for the
  number of tool calls per reply (the defaults apply, as registered). Its no-tools arm
  holds 4,559 of 4,560 rows. **Open, Omer's decision:** leave Llama out (reported in one
  line as not analysed, with the reason), or amend the registration so that this model
  is asked for one tool call per reply and run the arm again.
- **Hosted Llama-3.3-70B is left out (Omer, 2026-12-03, late).** Of the two ways open
  after the gateway stopped its with-tools arm, Omer chose to leave the model out and
  not to amend the registration. Its rows stay on disk, unread (4,559 without tools, 6
  with). The paper reports it in one line as not analysed, with the reason: the
  gateway's serving of this model accepts one tool call per reply. With Qwen3.5-9B
  cancelled the same evening, the hosted open group is six models: Qwen3.6-35B,
  Qwen3.5-397B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Nemotron-3-Nano. The open
  models' PlanBench covers the ones that complete.
- **Models that are not run to the end are not mentioned in the paper (Omer,
  2026-12-04).** "The ones we eventually won't run or discuss won't appear in the paper
  at all... they should not be mentioned." This replaces the wording of the two entries
  above, where the session wrote that the paper reports the hosted Qwen3.5-9B and
  Llama-3.3-70B in one line as not analysed: that was the session's wording, not Omer's
  decision. It holds for every hosted model that was dropped (Qwen3.5-9B, Llama-3.3-70B,
  Gemma-4-31B, GLM-5.3-Flash, DeepSeek): no row, no sentence, in the body or in the
  supplement. None of them was dropped for a result: no outcome of any of the five was
  read. The reasons stay in this log, and the frozen analysis still prints them in its
  own output, which is not the paper.
- **First two hosted open models read (2026-12-04).** Hosted Qwen3.6-35B and
  Qwen3.5-397B completed both arms (4,560 trials each) and were read with the frozen
  analyses, with no tripwire. Figures in `NUMBERS.md`, block "Hosted open models". In
  short: with tools both are ahead on the three validation tasks (domain +21 and +43
  points, problem +22 and +26, plan +8 and +5, all after the correction); on solve the
  difference is about +7 for both and its interval reaches zero; on simulate the tools
  do not help (+0.3) or the model is ahead without them (-10.3 for Qwen3.6-35B), with
  most lost answers ending with no room left in the window although the tool had
  returned the right trace. Both models call the right tool in 77 to 100% of trials and
  rarely lose a verdict the tool returned. The hosted Qwen3.6-35B agrees with its
  cluster run on most cells. Not in the paper file yet; the other four models are
  still being collected.
- **Declared deviation in running the frozen open-model analysis (2026-12-04).** The
  frozen file lacks one command-line option (`--regrade-json`) that a function it calls
  reads, so its live mode stopped with an error before reading any row; the fixture
  runs at freeze time had not passed through that line. It was run through a wrapper
  kept outside the repository that supplies the default the frozen single-task analysis
  uses. No frozen file was edited, the package hash is unchanged, and the function
  still checks the file against its recorded hash. **Open, Omer's decision:** let the
  wrapper stand as a declared deviation, or add the option and freeze the package again.
- **Opus 5.5 is not run (Omer, 2026-12-04).** Haiku 5.5 and Sonnet 5.5 already do well
  and he sees no added value. The frontier group is final at four models.
- **The gateway key (Omer, 2026-12-04).** No higher limit is asked for. He extends the
  key by 2026-12-07 if the runs have not ended by then.
- **How the access route is named (Omer, 2026-12-04).** In the paper, and in every
  document or comment on GitHub or Overleaf: a unified API server that routes requests.
  Its operator is not named anywhere.
- **Token consumption of the hosted runs is wanted (Omer, 2026-12-04).** Tokens, not
  money: input, thinking and answer tokens per trial, with the comparison of the arms
  given over a range of output prices, so that it does not depend on any price list and
  serves others for estimating consumption. This reopens, for the hosted runs, the
  decision of 2026-11-29 that kept the token analysis out. `NUMBERS.md` gets the block
  when the four open models still running are complete and read. Script:
  `tools/reanalysis/hosted_token_consumption.py` (post hoc; "right" is the registered
  grade exported from the frozen code, every cell's counts reproduced).
  **First reading, the six complete runs (post hoc, descriptive):**
  - *All tokens.* A trial with tools uses 2.0 to 9.7 times the tokens of a trial without,
    in all 30 cells (input alone 6.7 to 25.8 times). "Tools are much cheaper in tokens"
    does not hold on totals.
  - *Thinking.* With tools the four frontier models think less in all 20 cells: 0.03 to
    0.51 times the unaided thinking tokens on the four tasks other than simulate, 0.19 to
    0.76 on simulate (one interval reaches 1: Sonnet, validate_problem).
  - *Thinking and answer together.* They fall only where the unaided model thinks or
    writes a lot: Gemini on solve, validate_domain and validate_plan (0.39 to 0.73), and
    some open-model cells. They rise for GPT (5.7 to 10.1 times off simulate) and Sonnet
    (1.7 to 3.6), because the model writes the PDDL into its tool call.
  - *Price range.* With output at five times the input price, the tools arm costs less
    per trial in two cells (Gemini validate_domain 0.78 [0.62, 1.01]; Qwen3.5-397B
    simulate 0.82 [0.69, 0.97]) and more in the rest (up to 8.7). For GPT and Sonnet no
    output price makes the tools arm cheaper off simulate. No caching discount applied.
  - *Recounted under an output cap of 4,096 per response* (same answers, not a capped
    run): the unaided arm loses right answers where it relies on long output and the
    tools arm mostly keeps them. Gemini solve 208 against 295 of 300 (as run 299 and
    299), validate_domain 245 against 360 of 360; Qwen3.5-397B solve 188 against 279;
    Qwen3.6-35B solve 155 against 198; Haiku solve 244 against 271. GPT and Sonnet do
    not depend on that cap off simulate. Under 2,048 the direction turns for the Claude
    models on the validation tasks (Haiku validate_plan 2,113 without tools against
    1,534 with), because the tool call itself carries the PDDL text.
- **The advisor outline's "tools are much cheaper in tokens" (Omer, 2026-12-04):** his
  reading is that tools replace thinking and that the claim holds under an output cap.
  The first reading above supports "tools replace thinking" for thinking tokens and the
  cap statement at 4,096 for the models that think or write at length; it does not
  support "cheaper in tokens" overall. Wording is his.
- **A newer benchmark is wanted (Omer, 2026-12-04),** for the result on combined tasks:
  more recent than PlanBench (2022) and easy to integrate. Options surveyed the same day
  (not chosen): our own IPC 2023 size ladder (solve only; ground truth exists); ACPBench
  Hard (ICLR 2026); the formalizer sets of Huang and Zhang (ACL 2025) run from the
  description to the plan, the one chained task whose grading we already have;
  Planetarium (NAACL 2025).
- **The wrapper stands (Omer, 2026-12-04, "I accept").** The frozen open-model analysis
  keeps being started through it; the package is not frozen again. It is a line in the
  run record and is not mentioned in the paper.
- **The direct-API Haiku run is not mentioned in the cap discussion (Omer,
  2026-12-04).** A second set-up would confuse the reader.
- **"Much cheaper in tokens" is dropped as a claim (Omer, 2026-12-04, "a weak claim").**
  He is considering an economic reading in its place: the tools move work from the
  model's hardware to CPU-bound programs. Not decided; what the data can carry is with
  him.
- **ACPBench Hard: its grader runs on the laptop (2026-12-04; Omer leans towards this
  benchmark and asked for the test).** Repository at commit `c93f61c` (2026-10-16),
  licence CDLA-Permissive-2.0, kept under `external/` (not in git) with its own Python
  3.12 environment. Test set: 8 tasks x 13 domains x 10 questions = 1,040, and a dev set
  of 320; every question carries its PDDL domain and problem. The benchmark's own
  grader accepted a reference answer for all 1,040 test and all 320 dev questions, and
  its planner-backed checks ran without a planner error. No model request was sent.
  Not decided: whether to run it, on which models, and with which prompt.
- **ACPBench Hard is to be run; design decisions (Omer, 2026-12-04).** (1) The prompt is
  the benchmark's own, unchanged; what differs for the tools arm is its system text and
  harness, and if the benchmark's rules do not cover that it is noted. (2) The tools arm
  may use more of the marketplace than the single-task runs did (the parser plugin, the
  authoring skill). (3) The full test set of 1,040 questions. (4) Which models: decided
  last, by which are worth connecting to the other benchmarks. (5) The risks named are
  accepted; grading is done after the runs and may be run on the cluster.
- **ACPBench Hard driver built (2026-12-04), draft, local branch only, no request sent.**
  Branch `frontier/hub-acpbench` (worktree `hub-acpbench`, on top of the PlanBench driver's
  branch): `tools/hosted_runs/acpbench_driver.py`, `acpbench_grade_worker.py` and 79 tests
  without network. As built:
  - The user message is the benchmark's two-shot prompt (its two worked examples and its
    answer instruction per task), the same for both arms. No PDDL is given to either arm.
  - Each arm has a system text of ours. Both end with one shared sentence on the form of
    the final message. The tools arm is told to write the PDDL domain and problem itself
    from the description, check them with the tools, and then let the tools work out the
    answer. The authoring skill's text is not pasted in: it is written for a dialogue
    with a user (it pauses for confirmation and reports in tables); its workflow is what
    the tools text asks for.
  - Tools: the seven of the single-task runs plus the seven of the parser plugin
    (applicable actions, applicability of one action, trajectory, inspection,
    normalisation, state difference).
  - The solve cap (8,192 on the answer) and at most 10 tool round trips, as elsewhere.
  - Grading calls the benchmark's parser and evaluators unchanged, under its own
    interpreter, after the run. Its planner-backed checks carry the benchmark's own
    3-second limit; the driver reports the slowest answer so a slow machine shows.
  - Found while testing: the benchmark's parser skips words around an answer, so a
    right answer inside a sentence was still read as right in all eight tasks.
  - The tool servers for this run start from a second copy of the tools checkout (same
    commit, solver and validator packages identical to the paper's), so that adding the
    parser's environment cannot change the set-up of the single-task runs in progress.
  Still to do before the test set: a pilot on the dev set, the itemized cost, a
  registration and a frozen analysis.
- **ACPBench Hard: the scores its paper reports, read for a ceiling (Omer's request,
  2026-12-04).** arXiv 2503.24378v2 (27 Feb 2026), two-shot, description in words, 15
  models. Best score per task over all of them: action reachability 0.13 (GPT OSS
  120B), applicability 0.44 (o1-preview), landmarks 0.56 (o1-preview), justification
  0.65 (DeepSeek V3), reachability 0.68 (GPT OSS 120B), validation 0.78 (o1 mini), next
  action 0.80 (o1-preview), progression 0.89 (o1-preview). No model there is at a
  ceiling. The newest models it tests are o1-preview, DeepSeek R1 and GPT OSS 120B: no
  GPT-5 or later, no Gemini, no Claude, and the project page has no leaderboard. So the
  paper cannot say where this year's frontier models stand; PlanBench looked open on
  models of that age too. Read by a sub-agent from the arXiv HTML, not re-read by the
  session.
- **ACPBench Hard: six tools offered, not fourteen (Omer, 2026-12-04: "less is exactly
  right, check it").** The fourteen definitions take about 23,000 characters of every
  request. Offered: validate_domain and validate_problem (to check the PDDL the model
  wrote), get_applicable_actions (applicability), get_state_transition (progression,
  validation), validate_plan (justification), classic_planner (reachability, action
  reachability, landmarks, next action); about 10,400 characters. Left out: the numeric
  planner and save_plan (no task here has numbers or files), and six of the parser
  plugin's seven, which repeat the offered ones. Driver commit `034c2b2` on the local
  branch.
- **ACPBench Hard pilot started (2026-12-04, 11:48 UTC), on Omer's word.** Hosted
  Qwen3.5-397B (no charge), dev set, the first 10 questions of each task, both arms: 160
  trials, stop at 2,500 requests.
- **ACPBench Hard pilot: which models (Omer, 2026-12-04).** A frontier model is piloted
  too, and of the two complete hosted Qwens the faster one. In their finished
  single-task runs the provider's time per request was, at the median, 9.5 s
  (Qwen3.5-397B) against 9.8 s (Qwen3.6-35B) without tools and 4.1 s against 5.0 s with
  tools, and the 90th percentiles are lower for Qwen3.5-397B as well: the pilot stays on
  Qwen3.5-397B. Claude Haiku 5.5 started at 11:57 UTC on the same 160 dev trials, stop at
  10 dollars (estimate 5 to 8).
- **ACPBench Hard, first pilot (2026-12-04): two faults of the set-up, fixed; its
  numbers are not used.** Haiku 5.5 completed 160 dev trials (240 requests, 0.15 dollars
  on the runner's ledger); the Qwen3.5-397B pilot was stopped at 80 + 21 rows.
  (1) On two tasks (reachability, action reachability) Haiku wrote the two worked
  examples' answers again before its own in 5 to 8 of 10 answers: the benchmark's
  two-shot text carries no mark between examples and question. The user message stays
  the benchmark's; the shared sentence of both system texts now says that the message
  holds two worked examples and one question, and to answer only the question.
  (2) The open-model route takes its tool list from the tool connection itself, so
  Qwen was offered all fourteen tools and called some of the eight left out; the
  connection now holds only the six. Driver commit `2130730`. Both pilots were started
  again into `results/acpbench-hub-pilot2/`.
  Seen in that first pilot and still to be watched: Haiku called no tool in any of its
  80 tools-arm trials (it answered from the description); Qwen3.5-397B had called tools
  in 13 of 21. On the validation task the benchmark counts actions from 0 and Haiku
  from 1 (9 of 10 answers were the reference plus one).
- **ACPBench Hard, the tools arm's instruction (Omer, 2026-12-04).** (1) Where the task
  gives no PDDL, the model is given none. (2) A model that does not use the tools is
  told to use them. (3) When it has to write a PDDL domain, it writes it as the
  marketplace's pddl-authoring skill does, without the skill's human-in-the-loop parts,
  so that its autonomous PDDL writing is what is tested. Carried out in the tools text,
  version 3 (driver commit `3859521`): the answer must come from the tools ("you cannot
  plan, validate or simulate state in your head", the fixing skill's rule); the skill's
  blank-start steps (intent contract, a draft that mirrors it, validation, a check with
  the tools against the description) with confirmation, questions and the report taken
  out; the six offered tools stand in for the skill's parse check and inspection. The
  no-tools text is unchanged. A tools-arm pilot with this text started at 13:10 UTC for
  both pilot models (`results/acpbench-hub-pilot3/`); the reruns with the earlier,
  plainer tools text keep running beside it (`acpbench-hub-pilot2/`), which gives the two
  wordings side by side.
- **ACPBench Hard, Haiku 5.5 on the dev sample, second pilot (2026-12-04; 10 questions
  per task, so each figure is a count of 10 and no more).** Graded with the benchmark's
  grader; 228 requests, 0.15 dollars on the runner's ledger.
  - *No tools:* 55 of 80. Applicability 10, landmarks 10, progression 10, next action 9,
    reachability 8, justification 7, validation 1, action reachability 0. The examples
    are no longer answered again (0 answers).
  - *Tools, the plainer wording:* 52 of 80, and a tool was called in 2 of 80 trials. With
    that wording Haiku's tools arm is a second no-tools arm.
  - *Ceiling:* five of the eight tasks are at 8 to 10 of 10 for the smallest of the four
    frontier models. What is left open is action reachability and justification.
  - *Validation is low for a reason of convention:* the benchmark numbers the actions
    from 0 and Haiku from 1; 9 of 10 answers are the reference plus one.
  - *Action reachability:* the reference answers rest on preconditions of the hidden PDDL
    domain that the description does not state (for example that a ferry cannot sail from
    a location to the same location). A model that writes its own PDDL from the
    description cannot recover them, so the tools arm cannot be expected to solve this
    task as it is designed.
- **ACPBench Hard, Haiku 5.5, the tools arm under the firm wording (third pilot,
  2026-12-04; dev sample, 10 per task; 246 requests, 0.31 dollars on the ledger).**
  - *The instruction works:* a tool was called in 58 of 80 trials (2 of 80 under the
    plainer wording). No tool in 22: reachability 7, landmarks 6, next action 3,
    validation 3, action reachability 2, justification 1.
  - *Its own PDDL:* of the 58, the domain passed the validator at the first call in 44
    and at some call in 47; a problem passed in 30. Nine of 173 tool calls returned an
    error. One trial ended on the provider's context limit.
  - *Right answers:* 48 of 80 against 55 of 80 without tools on the same questions
    (paired: 4 right only with tools, 11 right only without). The loss is on
    applicability (4 against 10) and justification (5 against 7); the other six tasks
    are within one answer.
  - *Reading (the session's):* the reference answers come from the benchmark's hidden
    PDDL. A domain the model writes from the description differs from it in details, and
    a tool is then exact about the wrong model, while the model's own reading of the
    description was right on those questions. On this sample the autonomous writing of
    the PDDL is the weak step, not the use of the tools.
  - *Tokens:* input 1.80M against 0.16M without tools, output 266K against 61K, thinking
    124K against 56K.
  Whether to run the test set on this design is Omer's decision; the Qwen3.5-397B pilots
  were still running.
- **ACPBench Hard, hosted Qwen3.5-397B on the dev sample, second pilot (2026-12-04;
  thinking off, 10 per task, the plainer tools wording, six tools; 1,004 requests, no
  charge).**
  - *No tools:* 42 of 80. Progression 10, landmarks 8, justification 7, validation 6,
    next action 5, reachability 5, applicability 1, action reachability 0. With thinking
    off and an answer-only final message it answers in about 40 output tokens a trial.
  - *Tools:* 25 of 80 (paired: 4 right only with tools, 21 right only without). A tool
    was called in 33 of 80 trials; 10 trials used up the ten rounds without an answer
    and 5 ran out of window. Of the 33, its own domain passed the validator at the first
    call in 7 and at some call in 27; a problem passed in 23.
  - On landmarks no tool was called and 0 of 10 are right against 8 without tools: the
    longer system text alone changed the short answer.
  Both pilot models are worse with the tools than without on this design, on a sample
  of 10 per task. The firm-wording pilot of this model was still running (22 of 80).
- **ACPBench Hard, hosted Qwen3.5-397B, the tools arm under the firm wording (third
  pilot, ended 15:19 UTC on 2026-12-04; dev sample, 10 per task; 537 requests).** A tool
  was called in 79 of 80 trials (33 under the plainer wording). Its own domain passed
  the validator at the first call in 34 of 79 and at some call in 66; a problem passed
  in 65. Right: 19 of 80, against 42 without tools and 25 under the plainer wording
  (paired with no tools: 4 right only with tools, 27 right only without). 26 trials gave
  no answer: 17 used up the ten rounds, 9 ran out of window; of the 54 that answered, 19
  are right. **All pilots are done. On this design (no PDDL given, the model writes it)
  both models are worse with the tools than without, and the firm wording raises tool
  use and not the number right: Haiku 55 without, 52 plainer, 48 firm; Qwen3.5-397B 42,
  25, 19.** Counts of 10 per task on the dev set; the test set is unread and unrun.
  The decision to run the test set on this design or to change benchmark is with Omer.
- **ACPBench Hard, ablation pilot (Omer, 2026-12-04, late: "run the pilot again with a
  better recipe and run it with GPT Sol too; perhaps reducing the thinking can help; I
  want an ablation pilot to see how we should tweak the benchmark; you are free to
  propose and launch your proposed set-ups, and afterwards we decide").** Launched
  2026-12-05, about 08:10 UTC, on the same 80 dev questions (10 per task), driver commit
  `5061f31`, results under `results/acpbench-ablation/`:
  - *Variant "recipe"* (both arms): both arms are told that positions in a sequence
    count from 0; the tools arm gets the writing steps in short and one recipe per kind
    of question (which tool, what to pass, what in its result is the answer; for
    example that the simulator numbers steps from 1 and the answer counts from 0).
  - *Set-ups:* recipe at the default thinking (Haiku 5.5, GPT 6.2 Sol, Qwen3.5-397B);
    recipe with a low reasoning effort in both arms (Haiku, GPT; whether fewer thinking
    tokens leave the no-tools arm behind); recipe with 20 tool rounds and a 32,768-token
    window (Qwen3.5-397B, tools arm; the firm-wording pilot lost 26 of 80 trials to the
    ten rounds and the window).
  - *Money:* stops of 5 dollars per Haiku set-up and 12 per GPT set-up (estimate for
    GPT: about 13 dollars for both set-ups at list prices).
  - *The low-thinking set-up was started twice.* The first start added the field where
    the SDK call is assembled; the runner halts when the body on the wire is not the
    request it built, so GPT's start stopped after 4 requests with no row (booked at the
    worst case, 1.00 dollar; the real cost is cents) and Haiku's was stopped before it
    sent any. The field is now added where the request is built (driver commit `44d791d`
    in a second worktree, `hub-acpbench-b`, so that the code of the pilots in progress
    is not touched). Its rows are under `acpbench-ablation/recipe-low/`; the folder
    `recipe-lowthink/` holds the failed start and no row.
- **ACPBench Hard ablation, the frontier models (2026-12-05; dev sample, 10 per task,
  right of 80; graded with the benchmark's grader; about 11.7 dollars in all: Haiku
  0.26 and 0.15, GPT 5.05 and 6.26).**

  | set-up | Haiku 5.5 | GPT 6.2 Sol |
  |---|---|---|
  | no tools, positions counted from 0 stated | 60 | 68 |
  | tools, recipe | 56 (a tool in 20 trials) | 68 (a tool in 80) |
  | low thinking: no tools | 59 | 69 |
  | low thinking: tools, recipe | 53 (a tool in 6) | 69 (a tool in 80) |

  - *The note on counting fixes validation:* Haiku 1 of 10 before, 10 with the note (9
    with tools); GPT 10.
  - *GPT is at the top of the scale without tools:* 10 of 10 on six tasks. Its 5 of 10
    on justification is the grader's upper and lower case: the five questions whose plan
    is written in upper case are all marked wrong for a lower-case answer, and all ten
    are right once the answer is put in the question's case (a diagnostic with the
    benchmark's own evaluator, not a grade). That leaves action reachability (3 of 10),
    which rests on rules of the hidden domain. With the tools GPT follows the recipe in
    every trial, its own domain passes the validator at the first call in 78 of 80, and
    its counts per task are the same as without tools.
  - *Haiku follows the recipe less than the firm wording* (a tool in 20 trials, 58
    under the firm wording) and is right a little less often with tools than without.
  - *Low thinking changes little:* Haiku's thinking falls from 729 to 617 tokens a trial
    without tools and the counts stay within one or two; GPT thinks about 10 tokens a
    trial at its default.
  - *Reading (the session's):* for the frontier models this benchmark cannot show a
    benefit of the tools. They are at or near the top without them, and what is left is
    set by the grader's conventions and by facts the description does not state.
  The two Qwen3.5-397B set-ups were still running.
- **ACPBench Hard pilots covered two domains only; the rest of the dev set is run
  (Omer, 2026-12-05: "Yes. Approved").** The dev file of each task is ordered by domain,
  five questions each, and every pilot took the first ten: ferry and logistics, the
  second of which is also one of the two domains of the benchmark's worked examples.
  The other six dev domains (blocksworld, grid, floor-tile, gripper, rover,
  grid-visit-all) had not been asked. Step 1, started 2026-12-05: the no-tools arm
  (recipe variant's no-tools text) for Haiku 5.5 and GPT 6.2 Sol on the remaining 30
  questions per task, to see whether the frontier models are at the top there too.
  Step 2, the tools arm, only if step 1 leaves room. This uses the whole dev set, which
  is what a dev set is for; the test set stays unread.
- **ACPBench Hard, the whole dev set without tools (2026-12-05; 320 questions, 8 tasks
  by 8 domains by 5; recipe variant's no-tools text; graded with the benchmark's
  grader).** Right of 320: **GPT 6.2 Sol 267 (83%), Haiku 5.5 219 (68%).** On the first
  ten per task they were at 68 and 60 of 80 (85% and 75%), on the other thirty at 199
  and 159 of 240 (83% and 66%): the two-domain sample flattered Haiku and hid where the
  room is.
  - *GPT, right of 40 per task:* progression 40, validation 40, next action 38,
    applicability 35, justification 35, reachability 33, landmarks 32, action
    reachability 14.
  - *Haiku:* progression 37, validation 37, justification 33, next action 33,
    applicability 25, landmarks 25, reachability 20, action reachability 9.
  - *The misses come in whole cells.* Several task-and-domain cells are 0 of 5 for both
    models: applicability on gripper, landmarks on grid-visit-all, action reachability
    on logistics, grid, floor-tile and grid-visit-all; justification on logistics is
    the upper and lower case of the grader. A cell that is all right or all wrong looks
    like a convention or a rule of the hidden domain, not like questions of varying
    difficulty. Not examined cell by cell yet.
  - Cost so far for this root: GPT 6.00 dollars, Haiku 0.41 (both arms of the first
    ten and the no-tools arm of the rest).
  Whether the tools arm is run on the other thirty (about 15 dollars, nearly all GPT)
  is asked of Omer.
- **ACPBench Hard ablation, hosted Qwen3.5-397B (ended 11:01 UTC on 2026-12-05; the
  first ten dev questions per task, right of 80; no charge).** No tools with the
  counting note: 46 (42 before the note; applicability 1 to 4, the rest unchanged, and
  validation stays at 6). Tools with the recipe: 15, a tool in all 80 trials, 33 trials
  without an answer (22 used up the ten rounds, 11 ran out of window). Recipe with 20
  rounds and a 32,768-token window: 27, 18 trials without an answer. Its own domain
  passes the validator at the first call in 30 to 34 of 80 under the firm and the
  recipe wordings and at some call in 65 to 77. **For this model every tools set-up is
  far below no tools: 46 without, then 25 (plainer), 19 (firm), 15 (recipe), 27 (recipe
  with more room).** More room recovers part of the loss; the recipe does not.
- **ACPBench Hard, the frontier tools arm on the rest of the dev set (Omer, 2026-12-05:
  "Yes").** Haiku 5.5 and GPT 6.2 Sol, tools arm with the recipe, the other 30 dev
  questions per task (six more domains), into the same folders as the first ten. Stops:
  25 dollars on GPT's ledger for this set-up (6.00 spent before), 5 on Haiku's; estimate
  about 15 dollars.
- **ACPBench Hard, Haiku 5.5 on the whole dev set, both arms (2026-12-05; 320
  questions, recipe variant).** No tools 219, tools 217 (paired: 24 right only with
  tools, 26 only without). A tool was called in 76 of 320 trials; in those, 58 are right
  with tools and 57 without on the same questions. One trial ended on the provider's
  context limit. Per task, no tools then tools, of 40: applicability 25 and 27, action
  reachability 9 and 8, justification 33 and 32, landmarks 25 and 24, next action 33
  and 37, progression 37 and 39, reachability 20 and 15, validation 37 and 35. On the
  whole dev set the tools make no difference for Haiku.
  GPT's tools arm was stopped by accident at 220 of 320 rows (Omer, from the app) and
  resumed at 12:50 UTC from the rows on disk after its two lock files were removed.
- **ACPBench Hard, GPT 6.2 Sol on the dev set, both arms (2026-12-05; recipe variant).**
  The tools arm ended on its spend stop at 250 of 320 rows (23.17 of 25 dollars on this
  set-up's ledger; the session's estimate of 15 more dollars was too low, a tools trial
  costs about 10 cents). Not asked: 30 reachability, 30 validation and 10 progression
  questions. On the 250 questions both arms hold: **no tools 204, tools 205** (202 right
  in both, 3 only with tools, 2 only without). A tool was called in all 250 trials and
  its own domain passed the validator at the first call in 247. Every cell that is
  missed without tools is missed with them too: applicability on gripper 0 and 0 of 5,
  landmarks on grid-visit-all 0 and 0, action reachability 14 and 13 of 40,
  justification on logistics 0 and 0 (the case of the letters: 40 of 40 in both arms
  once the answer uses the question's case). A tools trial takes about 26,500 input and
  2,700 output tokens against about 1,500 and 55 without tools.
- **ACPBench Hard, where the pilots end (2026-12-05).** On the dev set, with the task
  given in words and the model writing its own PDDL: GPT 6.2 Sol is right equally often
  with and without the tools (205 and 204 of 250), Haiku 5.5 too (217 and 219 of 320),
  and Qwen3.5-397B is far worse with them (15 to 27 against 46 of 80). The frontier
  models are not at the top of the scale on the whole dev set (83% and 68%), but what
  they miss comes in whole task-and-domain cells that the tools do not recover, because
  the model's own PDDL carries the same reading as its answer. Money spent on ACPBench
  Hard: about 30 dollars for GPT and under 2 for Haiku. The test set is unread and
  unrun. The decision on the benchmark is Omer's.
- **What happens next (Omer, 2026-12-05).** (1) The ACPBench Hard pilots are left as a
  summary with their data in one folder (`results/acpbench-pilot-summary/`, not in git);
  he opens another session to investigate them. Whether the benchmark enters the paper
  is not decided: "even negative tool results can contribute to the discussion, and the
  surprising results are a contribution to science as well". (2) Another agent takes
  over this session's work: it runs the single-task analysis on the completed trials
  and puts the results into the paper; a model that is not complete gets a note inside
  the table, graph or plot, to be filled when its trials are done; the same for the
  completed PlanBench trials. This supersedes the decision of 2026-12-03 to rebuild the
  PlanBench section only after the open models' PlanBench. Aim: the paper is revised by
  the end of the day whatever happens with ACPBench Hard. (3) After the results are
  read, the narrative is agreed with Omer and the paper's bullets are revised to it.
  (4) The note for an incomplete model applies to the two still running (Qwen3.6-27B,
  Nemotron-3-Nano); the dropped models stay out of the paper as decided on 2026-12-04.
- **Hosted Qwen3.5-35B and Qwen3.5-122B read (2026-12-05).** Both completed 4,560 trials
  per arm and were read with the frozen open-model analysis through the wrapper; no
  tripwire; the run reproduced Qwen3.5-397B's figures exactly. In `NUMBERS.md`, block
  "Hosted open models", now four models. In short: with tools all four are ahead on the
  three validation tasks (after Holm): domain +20.8 to +61.7 points, problem +21.8 to
  +30.0, plan +5.2 to +8.4. On solve tools are ahead for Qwen3.5-122B only (+16.7
  [+8.3, +26.3]); for the other three the difference is +4.7 to +7.3 with an interval
  that reaches zero. On simulate no model has tools ahead; the unaided arm is ahead for
  Qwen3.6-35B (-10.3) and Qwen3.5-35B (-11.7), and 64 to 77% of the trials in which the
  tool returned the right trace lose the answer, mostly with no room left in the
  window. The right tool is called in 72 to 100% of trials (lowest on solve for the two
  35B models). Still collecting: Qwen3.6-27B (13 no-tools rows to fill after its tools
  arm) and Nemotron-3-Nano. Not in the paper file yet.
- **Completed hosted results put into the paper file (2026-12-05, a new main session;
  branch `paper/hosted-open-planbench`).** Omer's Overleaf edits of 2026-12-05 were pulled
  first (an abstract draft in prose with XX placeholders, comments in Introduction and
  Related Work). Added, as generated rows with results bullets and `% TODO(Omer)` marks,
  no paragraph written or changed: (1) Table `tab:hosted-open` in Frontier Models, the
  four complete hosted open models (Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B,
  Qwen3.5-397B), with a note row each for Qwen3.6-27B and Nemotron-3-Nano-30B and no
  number of theirs; generator `tools/reanalysis/hosted_open_runs_tex.py`, all 20 rows
  compared with `NUMBERS.md` figure by figure. The table shows the right tool called
  (with its interval) and called alone, because on solve the two differ widely (called
  72.0 to 94.7%, alone 12.0 to 27.0%). (2) Table `tab:pb-frontier` in External Check on
  PlanBench, the four frontier models, with a note row that the hosted open models are
  not run; generator `tools/reanalysis/planbench_hub_tex.py`. The filed Haiku 4.5 tables
  and the published GPT-4 row stand unchanged under a TODO. Asked of Omer, each built
  with a default that is cheap to change: where the hosted open models sit (default:
  in Frontier Models, their own table), what happens to the filed PlanBench tables
  (default: left in place), whether the open models' PlanBench starts (default: not
  started). Run state at 13:27 UTC: Qwen3.6-27B tools 4,332 and no-tools 4,547 of 4,560;
  Nemotron tools 4,145, no-tools 4,560; both alive.
- **Narrative agreed (Omer, 2026-12-05: "sounds fine to me"; on the session reading it
  as agreement with the three sentences: "exactly").** (1) The tools make checking
  reliable, when the model calls them. (2) They add to planning where the model is weak
  alone, and add nothing at the frontier on problems this small. (3) They do not help on
  traces: a correct tool result still has to reach the answer, and long results mostly
  do not. RQ1 is answered in these three parts; RQ2 and RQ3 keep their answers and hold
  in the hosted open and frontier blocks. **The cap (Omer asked whether the narrative
  now says the tools help under a cap): no.** As run, the frontier models are right on
  96.0 to 100.0% of PlanBench alone and the tools add nothing. The recount under 4,096
  tokens is a count over the same stored answers; no model was run under a smaller cap,
  so "under a cap the tools help" is not supported. What it supports, in the wording
  Omer called excellent: "the frontier models reach their unaided score by thinking a
  lot, and with tools they reach the same score with little thinking", a statement about
  effort, post hoc. It stays a note for discussion and is not an RQ1 claim. A firm claim
  would need a run under a real cap, which is a new experiment and Omer's call.
  **Bullets revised to the narrative** in `paper/main.tex` (same branch and pull
  request, #164): the Introduction's contribution list, a lead list in RQ1 and one line
  per RQ paragraph for the other two blocks, RQ2, RQ3, Frontier Models, the top of the
  PlanBench section (the filed study's three bullets kept under their own heading),
  Discussion, Scope and Conclusion; a comment under the abstract gives the values for
  its XX placeholders. No paragraph of Omer's and none of his comments was changed.
  Still open: where the hosted open models sit, the filed PlanBench tables, whether the
  open models' PlanBench starts.
- **Hosted Qwen3.6-27B complete and read (2026-12-05, about 14:34 UTC).** Its tools arm
  ended at 14:13 UTC with 4,560 rows; the 13 missing rows of its no-tools arm were
  filled by restarting its queue line (as the handoff prescribes), and the frozen
  open-model analysis was run through the wrapper: no tripwire, and the figures of
  Qwen3.5-35B, Qwen3.5-122B and Qwen3.5-397B reproduced exactly. In `NUMBERS.md`, block
  "Hosted open models", now five models. Tools ahead on all three validation tasks
  (domain +57.8 [+43.6, +70.8], problem +18.5, plan +4.1) and on solve (+13.0 [+4.7,
  +23.0], 79.7 to 92.7%), all after Holm; simulate no difference shown (+1.3 [-12.0,
  +16.3]). The right tool is called in 93.7 to 100% of trials. Tool right and answer
  wrong: none on domain and problem verdicts, 1 of 2,970 on plan verdicts, 7.3% on
  plans, 57.0% on traces (143 of the 167 lost with no room left in the window). It fits
  the narrative agreed the same day; on solve tools are now ahead for two of the five
  hosted open models read. Its five rows replace its note row in Table `tab:hosted-open`,
  and the bullets that quote the group's ranges are updated (branch `paper/hosted-27b`).
  Nemotron-3-Nano-30B is still being collected.
- **PlanBench for the hosted open models started (Omer, 2026-12-05: "Yes, start it").**
  Free of charge (the models are listed at zero). Calibration (20 + 20 instances, both
  arms) of Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B and Qwen3.5-397B started at 14:23 UTC
  with a stop of 1,500 requests each. The first three passed `check --calibration`
  (counts only: every trial has a row, no rejected request, no error row, settings as
  registered; no trial without room, none at the tool-turn limit) and their graded runs
  (600 instances per domain and arm) started at about 14:36 UTC with a stop of 25,000
  requests each, from the worktree at the frozen commit `773941b`. The calibration
  record is kept outside that worktree until the graded runs are done. Qwen3.5-397B's
  calibration was still running; Qwen3.6-27B and Nemotron follow when their turn comes.
- **A figure of the recent single-task runs, and tables next to their sections (Omer,
  2026-12-05).** Omer asked why he did not see the new plots and results of the frontier
  models in the paper. Found: the paper had no figure of the frontier or hosted models
  (its three figures show the three local models), and their wide tables were printed 6
  to 8 pages after their text. Omer: yes to a figure and to keeping each table next to
  its section, and "we should show the recent single task of open and frontier models"
  that were completed recently, a model that did not complete being added when it
  does. Done on branch `paper/hosted-27b`: Figure `fig:hosted-by-task` in Frontier
  Models (both arms per task for the four frontier models and the hosted open models;
  Nemotron-3-Nano-30B has its name and "being collected"; generator
  `tools/reanalysis/hosted_runs_figure.py`, which reads only the two frozen outputs),
  and a macro `\outlineflush` that prints a section's tables and figures before the next
  section starts (to be emptied before submission). "Hosted" in the paper's bullets and
  tables means the open-weight models reached through the gateway's API, as opposed to
  the three models run on the cluster.
- **The filed PlanBench study leaves the paper (Omer, 2026-12-05: "Drop").** Asked
  whether the two tables of the filed study (Claude Haiku 4.5) and the published GPT-4
  row are kept as context, moved to the supplement or dropped. Removed from
  `paper/main.tex` on branch `paper/drop-filed-planbench`: Tables `tab:pb-nt` and
  `tab:pb-wt` and the three bullets on the filed study. The PlanBench section now holds
  the four frontier models through the gateway only, with a note row for the hosted
  open models, whose runs started the same day. The tables are kept word for word in
  `paper/draft_prose_2026-12-01.tex` and the study's figures in `NUMBERS.md`. Not
  decided by this: the supplement's planned material from the same study (the
  instruction ladder, the funnel figure, the distortion analysis). Pull request 165
  (Qwen3.6-27B, the figure, the table placement) was merged by the session on Omer's
  word ("Merge"), and the Overleaf sync passed.
- **Token consumption stays in the paper (Omer, 2026-12-05; his message read as "token
  consumption should not be dropped").** Added on branch `paper/drop-filed-planbench`: a
  subsection Token Consumption after Frontier Models with Table `tab:tokens` (nine
  models by five tasks: tokens per trial in each arm, the ratios of all, thinking and
  generated tokens, and right answers within a 4,096-token output cap as a recount) and
  six bullets; where it finally sits (body, Discussion or supplement) is marked as his.
  The script `tools/reanalysis/hosted_token_consumption.py` enters the repository with
  it, and a `NUMBERS.md` block. Nine runs: the four frontier models, Qwen3.6-35B,
  Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B (grades of the open runs exported
  from the frozen code, every cell equal to the frozen output; the six runs read on
  2026-12-04 reproduce exactly). **Reading, nine models (post hoc, descriptive):** a
  trial with tools uses 1.97 to 9.65 times the tokens of a trial without in all 45 cells
  (input alone 6.7 to 26.8 times), so the tools are not cheaper in tokens; with tools
  the four frontier models think less (0.03 to 0.51 times off simulate, 0.19 to 0.76 on
  simulate); generated tokens fall in 17 cells and rise in 17; priced at 5:1 the tools
  arm is cheaper with its whole interval in one cell (Qwen3.5-397B simulate). Recounted
  under 4,096 output tokens the unaided arm loses right answers where it thinks or
  writes at length (solve: Gemini 208 against 295 with tools, Qwen3.5-122B 139 against
  265, Qwen3.6-27B 191 against 278). Nemotron-3-Nano-30B is added when complete. This
  reopens, for the hosted runs, the decision of 2026-11-29 that kept the earlier token
  analysis out of the paper.
- **PlanBench, hosted open models: all five complete models are in graded runs
  (2026-12-05, 14:58 UTC).** Qwen3.5-397B's and Qwen3.6-27B's calibrations passed
  (397B: a tool call in 4 of 40 tool-arm trials; 27B: none). The record of the five
  calibrations is `results/hosted-logs/planbench_calibration_record_open_2026-12-05.md`
  (outside git until the graded runs are done). The gateway throttles while these run
  beside Nemotron's single-task run; a start that meets a rate-limit reply is retried by
  the launcher.
- **The Results lead with the API runs (Omer, 2026-12-05: "lead with api runs").** Omer
  downloaded the Overleaf PDF and still saw the cluster models' diagrams first, with all
  other models far down. He asked why the cluster runs are needed when similar models
  are reachable through the API. Answer given: not as the main evidence; they keep a
  supporting place for three things the API runs do not have: the two small models
  (Qwen3.5-9B and Gemma-26B have no API run; they are where the tools add most to
  planning, +50.3 and +36.0 points), the steered prompt (one added sentence moves
  calling from 20.0 to 93.1%; the API runs used the plain wording only), and known
  weights and serving software. Done on branch `paper/lead-with-api-runs`: RQ1, RQ2 and
  RQ3 are answered first from the nine API models (the figure and the two tables come
  right after RQ1's bullets), Token Consumption follows, and the cluster material is one
  subsection, "Local Models: Smaller Models, a Steered Prompt, Problem Size", with its
  bullets, tables and figures unchanged but for the lines that pointed at the API runs.
  The Introduction, the Setup and the Scope bullets follow the new order. No table row
  or figure changed. Which of the cluster block's tables and figures stay in the body
  is marked as Omer's. `CLAUDE.md`, `STATUS.md` and `paper_outline.md` say which data
  lead.
- **Hosted Nemotron-3-Nano-30B complete and read; the group of six hosted open models is
  complete (2026-12-05, evening).** Its single-task run ended at 17:27 UTC with 4,560
  rows in both arms. **A tripwire fired** in the frozen open-model analysis (T4: 88 of
  its 300 unaided solve answers were answers no reader read; the line is 15), so the
  analysis halted before any figure. Audited before any readout sentence: the 88 hold
  grounded action schemas (45), a `(:plan ...)` list (8) or other PDDL text with no
  action list (35); read generously (post hoc) 4 would be valid plans, all on
  zenotravel-numeric, so 5 right of 300 against 1 registered; the cell's 211 other wrong
  answers were read by the grader and are invalid plans. The registered figure stands;
  the analysis was run again with the audit note in its output, and it reproduced the
  four other models exactly. **Reading:** Nemotron is unlike the five Qwen models.
  Tools ahead on solve (0.3 to 22.7%, +22.3 [+12.0, +34.0]) and on validate_domain
  (54.4 to 79.2%), both after Holm; on validate_problem the unaided arm is ahead (-11.0
  [-21.2, -1.2], not after Holm; 65.0 to 54.0%); validate_plan no difference shown
  (53.1 to 41.1%); simulate 2.3 to 0.3%. It calls a tool in every trial and the right
  tool in 91.7 to 100% on four tasks, but with the right verdict returned it often goes
  on calling tools until the ten-turn limit and gives no answer (107 of its 128 lost
  results on validate_problem, 597 of 688 on validate_plan). **This is an exception to
  sentence 1 of the narrative agreed the same day** ("the tools make checking reliable,
  when the model calls them"): the bullets state it as an exception and a `% TODO(Omer)`
  at the top of `main.tex` asks whether the sentence is reworded ("and then answers") or
  the exception is named. It is also a third way of losing a correct tool result, beside
  the window and the conversion: not stopping. In the paper on branch `paper/nemotron`:
  its rows in Table `tab:hosted-open` and Table `tab:tokens`, its line in the figure,
  the bullets (the ranges quoted for "hosted open models" are now said of the five Qwen
  models, and Nemotron is stated separately so that one model does not stretch a
  range), `NUMBERS.md` (both blocks). Token consumption, ten models: Nemotron's
  tool-arm trials use 16.5 to 47.5 times the tokens of its unaided trials (2.3 to 8.7
  requests per trial). Its PlanBench calibration passed (no tool call in 40 tool-arm
  trials) and its graded run started at 17:51 UTC; all six open models are in graded
  PlanBench runs.
- **PlanBench, hosted open models: the first three read (2026-12-05, about 19:56 UTC).**
  The graded runs of Qwen3.5-35B, Qwen3.6-35B and Qwen3.5-122B ended between 19:21 and
  19:36 UTC with 1,200 rows in each arm; checked, graded with the benchmark's script and
  read with the frozen analysis (`5f508e9c…`), which reproduced the four frontier models
  exactly. **Unaided the benchmark leaves them room:** Blocksworld 25.8, 26.8 and 42.0%
  right, Mystery 1.2, 1.2 and 4.8%. **With the tools offered they almost never call the
  planner:** 3, 2 and 0 of 1,200 tool-arm trials (the calibration had shown 0 of 40
  each). On solve, where the problem is given in PDDL, the same models call the planner
  in 72.0 to 93.7% of trials; here the task is in words and a call means writing the
  PDDL first. So the two arms differ in the system message and the tool list, hardly in
  tool use: Blocksworld is lower with tools for all three (-4.3, -5.2, -7.0, each after
  Holm), Mystery higher for the two 35B models (+1.5, +1.8, after Holm) and no
  difference for Qwen3.5-122B. For RQ2 this is the calling result again, on a public
  benchmark. For the narrative: weak-alone models gain nothing on planning when they do
  not call; marked with a `% TODO(Omer)` in the PlanBench section. In the paper on
  branch `paper/nemotron`: six rows in Table `tab:pb-frontier` (generator extended; a
  note row names the three models still running), bullets, the `NUMBERS.md` block.
  Qwen3.5-397B, Qwen3.6-27B and Nemotron-3-Nano-30B are still in their tools arms.
- **Narrative reworded (Omer, 2026-12-05, evening: "Reword").** Two results read after
  the narrative was agreed did not fit its first wording: Nemotron-3-Nano-30B calls the
  right validator and then keeps calling tools until the turn limit (verdicts with tools
  41.1 to 79.2% right), and on PlanBench the hosted open models are weak alone and gain
  nothing because they almost never call the planner (3, 2 and 0 of 1,200 trials).
  Asked whether to reword the sentences or to name the exceptions beside them, Omer
  asked for a suggestion and took it. Suggestion and reason: both cases are one
  mechanism (the tool was right; the model did not call it or did not stop to answer),
  which is what RQ2 and RQ3 measure, so the sentences say it and RQ1 depends on RQ2 and
  RQ3 openly. **The wording the paper follows now.** The claim in one line: a correct
  tool helps only as far as the model calls it and carries its result into the answer.
  (1) Checking: when a model calls the validator and then answers, its verdict is right
  (nine of the ten API models). (2) Planning: the tools add where the model is weak
  alone and calls the planner; nothing at the frontier on problems this small, and
  nothing where the model does not call. (3) Tracing: the tools do not help; a correct
  tool result still has to reach the answer, and long results mostly do not. Changed on
  branch `paper/narrative-reword`: the narrative comment at the top of `main.tex`, the
  Introduction's RQ1 contribution, the lead of RQ1, the Discussion and the Conclusion
  bullets; the two `% TODO(Omer)` marks on the sentences are resolved. No number, table
  or figure changed. `paper_outline.md` holds both wordings.
- **PlanBench, hosted open models: all six read (2026-12-05, about 22:45 UTC).** The
  graded runs of Nemotron-3-Nano-30B (20:37 UTC), Qwen3.6-27B (21:17) and Qwen3.5-397B
  (22:25) ended with 1,200 rows in each arm; each was checked, graded with the
  benchmark's script and read with the frozen analysis, which reproduced the seven
  models read before exactly. No hosted run is left running. **Calling differs by
  model, and the gain follows it.** Qwen3.5-397B calls the planner in 34.0% of
  Blocksworld and 56.2% of Mystery trials: Mystery 3.7 to 43.2% (+39.5 [+35.4, +43.6],
  after Holm), Blocksworld no difference shown (+2.2 [-2.3, +6.7]; 61.7% alone).
  Qwen3.6-27B calls in 21.5% and 7.3%: +5.5 [+1.5, +9.5] and +5.3 [+2.8, +7.8], both
  after Holm. Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B and Nemotron call in 3, 2, 0 and 0
  of 1,200 trials and gain nothing; for them Blocksworld is lower with the tools offered
  (-4.3, -5.2, -7.0, -6.0, each after Holm), a difference between two system messages.
  Nemotron: 7.2 to 1.2% on Blocksworld, 0.3% on Mystery in both arms. This is the
  reworded narrative's second sentence on a public benchmark: weak alone and calling, a
  gain; weak alone and not calling, none. In the paper on branch
  `paper/narrative-reword` (pull request 169): twelve rows for the six models in Table
  `tab:pb-frontier`, the section's bullets rewritten for six models, the three narrative
  clauses that named "the open models on PlanBench" corrected (four of six do not call),
  the `NUMBERS.md` block.
- **ACPBench Hard pilots investigated; the benchmark is out of the paper entirely (Omer,
  2026-12-05, evening).** A separate session read every wrong tools-arm trial (eight
  readers) and checked the grading with the benchmark's own evaluators
  (`results/acpbench-pilot-summary/FINDINGS.md` and `investigation/`, not in git). In
  short: Qwen3.5-397B's loss with tools is real and mostly operational (20 of 80 trials
  stuck on the plural keywords `:preconditions` / `:effects`, 10 on a full window after
  a tool result of over 20,000 characters, 11 right answers lost to extra text). The
  frontier models' tie is largely a grading effect: action reachability accepts one
  stored action, gripper answers need object names the question never gives, five plans
  are printed in upper case and compared case-sensitively, and the landmark list of
  grid-visit-all is empty. Read without those effects (a diagnostic, not a benchmark
  score) GPT is at about 95% in both arms. So the pilots do not support "tools do not
  help" for the frontier models. **Decided by Omer:** no retry, no number, no sentence
  in Scope and nothing in the supplement. The test set stays unread and unrun.
- **The extra benchmark is a size ladder on solve (Omer, 2026-12-05, evening: "yes").**
  Reason agreed: every small-problem set tried is at the top for this year's frontier
  models (PlanBench 96.0 to 100.0% unaided, our solve, ACPBench Hard once read without
  its grading effects), so what a new benchmark needs is room, and problem size gives
  it. It measures the narrative's own hedge ("nothing at the frontier on problems this
  small"). The result on combined tasks (the model writing its own PDDL) is not sought
  for the ICAPS version. Omer asked for a set newer than IPC 2023 if one exists, else
  IPC 2023 (the 120 problems of D5b, ground truth built 2026-11-09). Found the same
  evening: IPC 2026 (ICAPS 2026, Dublin) ran a numeric and an epistemic track only, no
  classical one; its numeric set is public (`github.com/ipc2026-numeric/ipc2026-dataset`,
  13 domains, 20 instances each, seven domains new in 2026, PDDL 2.1 level 2, no licence
  file, no reference plans, no generators; overview arXiv 2612.01395, read by a
  sub-agent). The other 2026 sets found give the task in words (NL-PDDL-Bench,
  NL-pddlgym, BlocksWorld-XXL of Jiang et al., arXiv 2603.23844, which gives the domain
  in PDDL and the problem in words): the ACPBench class. Which of the two IPC sets is
  run: see the next entry when Omer has answered.
- **The gateway key can be extended past 2026-12-08 (Omer, 2026-12-05).**
- **The two IPC sets measured for fit (2026-12-05, evening; no model request, nothing
  downloaded but the IPC 2026 file listing).** The planner tool takes the PDDL as text,
  so in the tools arm the model types the problem into its call, and both arms must
  hold the problem in the prompt. (1) IPC 2023 ladder (D5b): our present classical
  problems are 188 to 3,709 bytes; the ladder's are 382 to 13,355 (easy), 1,591 to
  886,108 (medium) and 7,023 to 6,959,731 bytes (hard; rovers median 3.6 MB, miconic
  0.2 MB). Up to 32,000 bytes: 85 of 120 (easy 40, medium 29, hard 16: blocksworld 10
  and satellite 6). Plans of the default strategy: 4 to 228 steps (easy), 79 to 816
  (medium). So the ladder cannot be run whole; a size rule stated before any model run
  is needed. (2) IPC 2026 numeric: 16 folders (13 domains, three with separate
  optimal and satisficing sets), 20 instances each; every instance file is at most
  22,048 bytes and most are under 8,000, so all fit. Not known: how many the plugin's
  numeric planner (ENHSP, 120 s) solves, plan lengths, and whether our validator reads
  every domain; the competition's best satisficing planner scored 177.86 of 260 at 30
  minutes (sub-agent's summary of the overview, not re-read). Related work to cite for
  the size question: Jiang, Huang, Sabharwal and Zhang, arXiv 2603.23844 (v1 reports
  models as planners at 20% or less from 30 blocks; read by a sub-agent, v1 only), and
  Corrêa et al. Proposed to Omer: a planner-only check of the IPC 2026 numeric set
  first, then the choice between the two sets on its numbers. Not decided.
- **IPC 2026 numeric is taken as the numeric set (Omer, 2026-12-05, evening: "Numeric
  benchmark is good. It's probably where tools might help most").** Downloaded on his
  word (commit `85195db`, into `external/ipc2026-numeric/`, not in git). The pinned
  validator tool accepts all 16 domain files and all 320 instances. A planner-only pass
  (the numeric planner tool, ENHSP, 120 s, called with file paths, five at once on the
  laptop) is running; scripts and records under `external/ipc2026-numeric/check/` and
  `runs/`. No model request. Omer's two points for the run: a classical set is wanted
  beside it, and the tools must run where Java is present. Java: on the laptop the
  plugin finds the Homebrew OpenJDK by itself (this pass is the proof); on the cluster
  the conda environment installs OpenJDK 17 (`cluster-experimenting/setup_env.sh`).
  Classical candidates measured by file size only: the IPC 2023 learning-track ladder
  (D5b, 85 of 120 up to 32,000 bytes, ground truth built) and the IPC 2023 classical
  track (`github.com/ipc2023-classical/ipc2023-dataset`, seven domains new in 2023, 20
  instances each, reference plans included; satisficing set 91 of 120 up to 32,000
  bytes, none of ricochet-robots). Which classical set: not decided.
- **IPC 2026 numeric, the planner-only pass at 120 s (2026-12-05, ended 18:28 local;
  laptop, five runs at once; the pinned numeric planner tool, which runs ENHSP-20 0.15.0
  with `-h hadd -s gbfs` through up-enhsp 0.1.1).** Solved 132 of 320 instance files, 99
  of 260 on the 13 domains with their satisficing sets; every other record is "Planner
  timed out after 120s" (no parse error, no planner failure). Solved of 20 per set: 2048
  20, forestfire 20, rainbowttles-opt 17, onlycraft-opt 16, gear-car 11, onlycraft-sat
  11, line-exchange-snp 9, coins 7, ztalloc-sum 7, rainbowttles-sat 6, settlers-snp 4,
  expedition 2, factory-robot 2, petri-net 0, sailing-wind-opt 0, sailing-wind-sat 0. Of
  the 132 solved, 125 were solved within 60 s and 88 within 10 s. Plan lengths: 35 plans
  over 200 steps and 16 over 500 (2048: 343 to 1,323 steps; forestfire up to 1,799
  steps, 63,661 characters). Validation of the plans: running. A run near the limit can
  fall on either side (shared cores).
- **IPC 2026 numeric, the published records (sub-agent, 2026-12-05; raw files read, not
  re-read by the session).** Competition hardware: Intel Xeon Gold 6138 2.00 GHz, one
  core, 8 GB, Apptainer; 5 minutes (agile, CPU time) and 30 minutes (satisficing,
  optimal). No per-instance runtime and no raw log is published; per-domain scores and
  total coverage only (slides in the track's website repository; arXiv 2612.01395,
  Tables 7 to 11). ENHSP did not compete; two ENHSP baselines ran (ENHSP-25, ENHSP-NM),
  neither with our tool's configuration. The one same-configuration comparison of the
  two limits: ENHSP-NM 147 solved at 300 s and 164 at 1,800 s, of 260. petri-net: 0 for
  ENHSP-NM at both limits, all 20 for Count Downward and Patty; sailing-wind: 10 of 20
  solved by any planner. Total coverage of the winners: Panino 169 (agile), Panino-anytime
  188 (satisficing).
- **IPC 2026 numeric, the plans validated (2026-12-05, 18:32 local).** The pinned
  validator tool (`validate_plan`, pddl-pyvalidator 0.1.5) accepts all 132 plans the
  planner found; the slowest check took 69 s (forestfire, 1,799 steps). Table per set:
  `external/ipc2026-numeric/report.txt` (not in git). Open with Omer: whether a pass
  with a longer planner limit is run (recommended: no, the 120 s of the paper's runs).
- **IPC 2026 numeric: the planner limit stays at the tool's 120 s (Omer, 2026-12-05:
  "Yes, keep 120 s").** No pass with a longer limit. The pass above is the planner
  ground truth of the set. Measured for the design of a model run, on the 13 domains
  with their satisficing sets (260 instances, 99 with a plan from the tool): 29 of the
  99 plans are over 8,000 characters, 20 over 16,000 and 11 over 28,000 (2048: 9,
  forestfire: 2), which is about the size of the 8,192-token answer cap; a tool call
  has to carry the domain and the problem, 2,332 to 25,859 bytes (2048: about 20,100
  in every instance). Omer on the classical set: the numeric set first, "I may find it
  enough"; no classical set is downloaded or checked.
- **IPC 2026 numeric, the design of the model run (Omer, 2026-12-05, evening).** (1) The
  260 instances of the 13 domains with their satisficing sets; the three optimal
  folders are left out. (2) The four frontier models through the gateway (GPT 6.2 Sol,
  Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5), each at its single-task
  settings. (3) One prompt wording, on the condition that both arms are run (without
  and with tools) and that the prompt is identical in the two. (4) The output cap may
  be raised for this set where the paper's cap is not enough: a plan that cannot fit
  means neither arm can reach 100%, "an error in the benchmark's design (which we
  own)". So the cap of this run is set so that the longest plan the tool returns fits
  (1,799 steps, 63,661 characters), the same in both arms, as a setting of this corpus
  only; the registered runs keep theirs. The itemized cost and a pilot come before any
  graded request, each on his word. The wiring is being built on the local branch
  `frontier/hub-ipc26` (from `frontier/hub-open`), no request sent.
- **IPC 2026 numeric: the runner is wired, draft, local branch only, no request sent
  (2026-12-05, night).** Branch `frontier/hub-ipc26` (worktree `hub-ipc26`, from
  `frontier/hub-open` at `091277b`), five commits `a3d6ac2` to `abb5420`, built by a
  sub-agent and checked by the session: only new files (entry point
  `tools/hosted_runs/ipc26.py`, loader, a manifest with the sha256 of every file of the
  set and the planner-only results) and one line in `tests/verify.sh`; the runner's own
  tests 1,370 of 1,370 and the new tests 137 of 137 when the session ran them; the
  registered runs' files and dry run are pinned by a test. Read from the sub-agent's
  report, not re-checked: the user message is byte-identical in the two arms; the arms
  differ in the system text, the tool list and the loop (one request against up to ten
  rounds), as in the registered solve trials; the tools arm is offered seven tools,
  both planners among them; the registered row of the tools arm is right when a plan
  returned by a planner call validates, so the final answer is graded separately (a
  delivered field is being added). Under the registered cap (8,192 on the answer) a
  planner call cannot carry the PDDL in 1, 2 and 37 of 260 instances (GPT, Gemini,
  Claude) and 11 to 17 of the 99 tool plans cannot be repeated, which is why the cap
  is a setting of this set. Estimated size of the longest plan: 19,900 (GPT), 23,600
  (Gemini), 30,300 tokens (Claude); Gemini accepts at most 49,152 on the answer with
  its thinking allowance. The two tools checkouts hold the same package versions
  (unified-planning 1.3.0, up-enhsp 0.1.1, pddl-pyvalidator 0.1.5). Still being built:
  a request timeout as a setting of this set (600 s may cut the longest answers), the
  delivered field, a pilot check that reads counts only, a cost estimate.
- **IPC 2026 numeric: second round of the wiring, and a cost estimate (2026-12-05,
  night; no request sent).** Branch `frontier/hub-ipc26` at `a4e7215`: request time
  limit as a setting of this set, explicit instance lists, a delivered reading beside
  the registered grade (both arms), a pilot check that reads counts only, a cost
  command; 166 of 166 and 1,370 of 1,370 tests when the session ran them. The exact
  system texts of the registered solve trials were read: no tools is the format-stated
  text, tools is the steered text ("Use the available planner tool to produce the
  plan"), and the bare text of the matched run's plain arm exists in the harness.
  Proposed to Omer, not decided: three arms as in the matched run (no tools, tools
  plain, tools steered) and one answer cap of 49,152 for the four models. Omer asked
  whether the cap can be set per instance from a map of the known plan lengths ("don't
  do it yet") and for the cost first. Measured dollars per trial at list prices
  (PlanBench no tools / tools; single-task solve no tools / tools), in cents: GPT 0.28 /
  1.83; 0.42 / 3.02. Gemini 4.02 / 4.14; 4.54 / 4.42. Haiku 0.11 / 0.22; 0.14 / 0.31.
  Sonnet 0.86 / 3.50; 1.36 / 5.48. Estimate for the 260 instances, from the dry run's
  prompt sizes and the planner-only plan lengths, low (thinking as in the paper's solve
  trials) to high (the full thinking allowance wherever the model has to plan alone):
  all four models, three arms, 190 to 546 dollars at a cap of 49,152 and 182 to 538 at
  8,192; so the higher cap adds about 8 dollars, since only 11 to 17 of the 99 tool
  plans pass 8,192 tokens. Bound if every response filled its cap: 1,459 dollars at
  8,192 and 3,882 at 49,152. An estimate with stated assumptions, not a measurement;
  the pilot measures.
- **IPC 2026 numeric: one flat answer cap of 49,152 tokens for the four models (Omer,
  2026-12-05, night: "Fix cap as you proposed").** No cap per instance. Being built as
  a constant of this set, with a request time limit of 1,800 s (nothing is streamed, so
  the limit bounds the wait for a whole answer) and the plain tools arm as a third arm
  that a switch selects. Not decided yet: two arms or three; the pilot.
- **IPC 2026 numeric: three arms, and the pilot approved (Omer, 2026-12-05, night:
  "Three arms", in answer to the pilot as proposed).** Arms: no tools (the format-stated
  text), tools plain (the bare text), tools steered, as in the matched run. Pilot: 15
  instances (the first of each of the 13 domains, plus `forestfire/prob20` and
  `2048/pfile25`, the two longest plans), the four frontier models, three arms, 180
  trials; spend stops of 15 dollars each for GPT, Gemini and Sonnet and 3 for Haiku;
  counts only, no outcome read. It starts when the third round of the wiring is in and
  checked.
- **IPC 2026 numeric: third round of the wiring checked; pilot launched (2026-12-05,
  19:25 UTC).** Branch `frontier/hub-ipc26` at `bc5e266`: the answer cap (49,152) and
  the request time limit (1,800 s) as constants of the set, the third arm `tools-plain`
  with the harness's own bare text (sha256 `ac3254fe…`); 197 of 197 and 1,370 of 1,370
  tests when the session ran them. The free self-check on the 15 pilot instances with
  the registered tools checkout: the 13 tool plans graded right in both tool arms, cut
  plans graded wrong, no disagreement; grading the 1,799-step plan took 65 s. Launch
  script `results/hosted-logs/ipc26_pilot.sh` (one model: the three arms one after
  another; the tool arms one trial at a time, so at most four planner runs at once over
  the four models), logs `ipc26_pilot_<model>.log`, rows in
  `results/ipc26-numeric-pilot/`. A first launch at 19:24 UTC stopped on a path mistake
  of the launch script before any request. At the second, the gateway's model listing
  answered HTTP 429 for all four models (other runs are using it); the retry wrapper
  waits and starts again by itself. Not verified before the pilot: whether the Claude
  models accept a request cap of 65,536.
- **IPC 2026 numeric: the pilot, counts only (2026-12-05, 19:25 to 22:49 UTC; no
  outcome read).** Four models, three arms, 15 instances: all 180 rows present, no error
  row, no response stopped at the request cap (65,536), none over the answer cap
  (49,152), no request ran into the time limit (1,800 s); the Claude models accept the
  cap. One trial ended without a final answer (Haiku, tools plain, ten rounds used up).
  Trials of the plain arm with no tool call: GPT 15 of 15, Sonnet 2, Gemini 0, Haiku 0;
  none in the steered arm. Largest output of one response: 63,874 tokens (Haiku, no
  tools, of which 8,304 visible), so with the request cap at 65,536 a model can think
  far more than the 16,384 allowance when its answer is short; largest visible answer
  24,495 tokens (Gemini). Spend at list prices 20.40 dollars (GPT 2.15, Gemini 9.78,
  Haiku 0.62, Sonnet 7.85; the ledger shows 1.00 more for Gemini). Projection of the
  full run from the pilot's tokens per trial (`ipc26 cost`): GPT 37, Gemini 170, Haiku
  11, Sonnet 136, together 354 dollars. Time: an arm of 15 trials took 20 to 43 minutes
  without tools (three at once) and 36 to 101 minutes with tools (one at a time, the
  waits on the gateway's HTTP 429 included); the gateway's model listing answered 429
  at most starts and the wrapper resumed. Not decided: the full run.
- **IPC 2026 numeric: the full run started (Omer, 2026-12-06: "Yes, start it"; 05:41
  UTC).** 260 instances, wording v11, four frontier models, three arms one after another
  per model (no tools six at once; the tool arms one trial at a time), runner branch
  `frontier/hub-ipc26` at `bc5e266`, answer cap 49,152, request time limit 1,800 s.
  Spend stops over a model's three arms: GPT 60, Gemini 250, Haiku 20, Sonnet 200
  dollars. Launch script `results/hosted-logs/ipc26_full.sh`, logs
  `ipc26_full_<model>.log`, rows in `results/ipc26-numeric/` (not in git). All four
  started at the first try. Expected to take about two days. Still to do before any
  outcome is read: a short registration of the design and the analysis, frozen.
- **IPC 2026 numeric: registration draft and analysis written and reviewed twice, not
  frozen (2026-12-06).** On `frontier/hub-ipc26` at `70a3ab5`:
  `development/reference/ipc26_numeric_prereg.md`, `tools/reanalysis/ipc26_numeric.py`,
  81 of 81 tests on planted rows when the session ran them; no row of the pilot or of the
  run was read. An independent review found two blockers (the planner load check could
  never fire, since it matched the tool call to the files byte for byte; a missing
  validator verdict could pass in the tool grade) and smaller points; the second review
  of the fixes: "fit to freeze", once Omer has confirmed the open points and a tool-arm
  manifest of the full run has passed the manifest check. Stated limits: the runner does
  not record whether the validator answered (such rows are counted per arm; the
  delivered reading is not touched), and the planner's 120 s limit is the plugin's
  default and is not in the run's records. Waiting for Omer: the delivered answer as the
  main reading in the three arms, a response over the cap and an error row as wrong, the
  PlanBench interval, Holm over a model's two tests, the load check as an audit flag
  (more than 5 misses among the trials that called the planner on the 99), a fault in an
  arm voiding the model.
- **IPC 2026 numeric: the registration's open points confirmed (Omer, 2026-12-06: "Yes
  to all").** The delivered answer is the main reading in the three arms with the tool
  grade beside it; a response over the cap and an error row count as wrong; the
  PlanBench interval; Holm over a model's two tests, none across models; the planner
  load check is an audit flag; a fault in an arm voids the model. The freeze follows
  when a tool arm of the full run has started and its manifest passes the check.
- **Abstract rephrased to the narrative of 2026-12-05, without percentages (Omer,
  2026-12-06: "No need to keep the explicit percentage").** It now states the gap (a
  correct tool still has to be called and its result carried to the answer), the three
  questions, the setup (frontier and open-weight models, 20 domains, five tasks, both
  arms, the delivered answer graded) and the three-part answer to RQ1 with one sentence
  each for RQ2 and RQ3. The XX placeholders are gone; the comment under the abstract
  keeps the values for reference. PlanBench and the IPC 2026 numeric run are not
  mentioned (the second is not read yet).
- **The abstract was written from a stale checkout; corrected (2026-12-06).** The local
  `main` was 12 commits behind GitHub (PRs 166 to 169), so the session wrote the abstract
  from the narrative before its rewording. Omer pasted that text into Overleaf by hand.
  After `sync_overleaf.sh pull`, Overleaf equals `origin/main` plus the abstract and
  nothing else. Two clauses then changed to the reworded narrative, on branch
  `paper/abstract-narrative` (local, not pushed): checking is reliable "once the model
  calls the validator and then answers" (Nemotron-3-Nano-30B calls and does not stop),
  and on planning the tools help the models that are weak alone "and call the planner".
  Overleaf still shows the first version of these two clauses until the branch is merged
  or Omer pastes them. The entries of this file written on the stale checkout (from the
  ACPBench entry on) were appended after GitHub's entries, unchanged.
- **Corrected abstract pushed to Overleaf (Omer, 2026-12-06: "Update overleaf while you
  at it").** `sync_overleaf.sh push` from branch `paper/abstract-narrative` at `6a308c6`.
  The guard stopped on Omer's own web commit (`50a67f5`, the pasted abstract); it was
  already pulled and the only difference from the repo was the abstract line and the two
  comment lines under it, so the push was repeated with the override. The branch itself
  is not on GitHub yet.
- **Abstract merged to `main` (Omer, 2026-12-06: "Merge update main on gh too"; PR 170).**
  GitHub's `main` and Overleaf now hold the same paper.
- **Simulate is graded on the exact trace only (Omer, 2026-12-07: "Yes, roll back").** The
  per-state scores (share of the answer key's states right at the same position, strict
  and lenient) left Table rq1-simulate and its by-length figure; both were rebuilt on
  the exact trace by `rq1_matched_metrics.py --open-only` (all frozen checks passed: 18
  cells, 108 breakdown cells). The table's correlation column is now the Spearman
  correlation of an exact trace with the trace length (new on this date, -0.26 to
  -0.65). Why: on the matched run the strict per-state score lifts every cell by 4 to 10
  points and changes no direction between arms, it is within about 2 points of "right
  until the first wrong state", the lenient score adds 13 to 17 points to two unaided
  cells and under 1 to any tool cell (it reads answers cut at the output cap), and the
  lead tables never used it. Every other simulate figure in `main.tex` was already the
  exact trace: the ten hosted rows were compared with the frozen grades and are equal to
  the printed decimal.
- **The per-state analysis is kept for a later discussion, and was run on the hosted
  runs (Omer, 2026-12-07: "later we'll show the soft analysis so it can also be
  discussed", for the model's "horizon"; "run this analysis on the hosted runs ... not
  the cluster run which is legacy").** New post hoc script
  `tools/reanalysis/hosted_simulate_states.py`, ten models, 300 trials per arm, every
  frozen count reproduced; `NUMBERS.md`, block "Hosted simulate, the answers that are not
  an exact trace"; in no tex. Reading: no model has tools ahead under exact, strict or
  lenient. A frontier answer that starts right rarely goes wrong later (1 to 10 of 300
  per cell); the frontier misses are answers with every state right that are over the
  visible cap (29 to 63) and answers whose initial state differs (12 to 74, of which 11
  to 65 in the numeric values alone). The hosted Qwen models without tools end early
  with every state right in 55 to 86 answers (about 8 actions covered) and go wrong at a
  later state in 4 to 59 (first wrong state after 2 to 3.5 actions); with tools 150 to
  194 answers hold no readable trace. Under the strict per-state score Sonnet 5.5 has
  the unaided arm ahead (-17.6 [-28.9, -4.5]; exact trace -7.3 [-15.0, +3.3]).
- **Open, Omer's decision: `total-cost` on parking (found 2026-12-07, scratch count, in
  no table).** The parking problems declare `(total-cost)` with value 0 and no action
  changes it; the simulator's trace, and so the answer key, holds no numeric value for
  it. An answer that writes `total-cost` in its states is wrong under the exact trace.
  Trials graded wrong whose every state is right once `total-cost` is ignored, of the 15
  parking trials per arm, no tools / tools: GPT 15 / 11, Gemini 13 / 0, Haiku 12 / 0,
  Sonnet 15 / 4, Qwen3.6-35B 2 / 1, Qwen3.6-27B 7 / 0, Qwen3.5-35B 4 / 0, Qwen3.5-122B
  4 / 0, Qwen3.5-397B 4 / 0, Nemotron 0 / 0. Counted right, the frontier differences
  would read about -5.7, +3.0, -4.0 and -11.0 (registered -4.3, +7.3, +0.0, -7.3); no
  interval was computed and no grade was changed (a scratch count; the measured check
  is the entry after the next).
- **Not touched:** `tests/test_open_weight_tex.py` fails on the plan-length rows, which
  left `main.tex` earlier; it failed the same way before this change.
- **`total-cost` on parking, measured (Omer, 2026-12-07: "Yes, measure it"); it replaces
  the scratch count of the entry above.** New post hoc script
  `tools/reanalysis/hosted_simulate_total_cost.py` (with tests): it rebuilds the
  registered simulate grade from the stored answers (equal to the exported grade on all
  6,000 trials of the ten hosted runs) and regrades with the fluent dropped from the
  answer; nothing else is relaxed. `NUMBERS.md`, block "Hosted simulate with `total-cost`
  ignored"; in no tex; no grade changed. Parking is the only case among the 100 problems.
  Tools minus no tools, registered then ignored: GPT -4.3 [-9.0, +0.7] to -5.7 [-9.7,
  -2.0]; Gemini +7.3 [-0.3, +18.0] to +3.0 [-1.7, +7.7]; Haiku +0.0 [-7.3, +9.3] to -4.0
  [-9.0, +1.3]; Sonnet -7.3 [-15.0, +3.3] to -11.0 [-15.3, -6.7]; the six open models
  move by 0.0 to -2.3 and keep their reading. Every change is toward the unaided arm:
  without tools the frontier models write the fluent the problem defines, and with tools
  an answer copied from the simulator does not hold it. No test and no Holm adjustment
  were run on the second grade. Open, Omer: whether the paper says this in a sentence
  (Methods or Limitations), and whether the simulator should report the fluent (a change
  in the tools repository, after the runs). Not measured: the cluster runs.
- **The parking `total-cost` gap is named in the paper (Omer, 2026-12-07: "add it").**
  One bullet in Grading and Statistics of `main.tex` and of the outline (section 3.5):
  the gap, the 15 trials per arm, and that with the fluent ignored every difference on
  simulate moves toward the no-tools arm or stays (0.0 to -4.3 points, post hoc). The
  Results keep the registered figures. Still open: whether the simulator should report
  the fluent.
- **Simulate on the exact trace merged to `main` and on Overleaf (Omer, 2026-12-07: "pull
  overleafe changes. sync and push to main"; PR 173, merge `670cd57`).** Overleaf held no
  coauthor edit since the sync of 2026-12-06, so nothing was pulled in. The sync Action
  pushed the paper after the merge; Overleaf's `main.tex` and the simulate figure equal
  `main`.
- **IPC 2026 numeric: the full run was interrupted and restarted (2026-12-06).** The
  session that launched the run ended, and its four processes were killed with the
  no-tools arms part done (GPT 156, Sonnet 155, Haiku 157, Gemini 138 of 260; last rows
  06:40 to 08:15 UTC). Found at 15:55 UTC on Omer's question; restarted at 15:57 UTC,
  detached from any session (`nohup`), after removing the lock files of the dead
  processes. A second stale lock stopped the no-tools arm at restart, so the order of
  what is left is tools plain, tools steered, then the rest of no tools
  (`results/hosted-logs/ipc26_finish_notools.sh` waits for the tool arms). Rows on disk
  are kept; nothing is asked twice. Spend so far at list prices: GPT 5.89, Sonnet 17.68,
  Haiku 1.74, Gemini 81.79 dollars. Gemini's no-tools arm costs about 0.59 dollars a
  trial against 0.18 in the pilot's projection, so its stop of 250 dollars will probably
  be reached before its three arms are complete. No outcome read.
- **IPC 2026 numeric: the analysis is frozen (2026-12-06), before any outcome was
  read.** Package hash `d9074c6d…61d5a1`, code at `6b2293a`, freeze record at `40db32a`,
  local tag `ipc26-numeric-analysis-frozen-20261206` on `frontier/hub-ipc26`; 83 of 83
  tests when the session ran them. The eight folders of the run that exist (four no
  tools, four tools plain) pass the manifest check, the tool-list digest included. The
  runner files are unchanged between `bc5e266` and the commit of the restart. The
  registration holds Omer's confirmed points, the pilot and the interruption as run
  record. Next: when the twelve cells are complete, the apparatus counts, the frozen
  analysis once, the readout and a `NUMBERS.md` entry.
- **IPC 2026 numeric: Gemini's spend stop raised from 250 to 320 dollars (Omer,
  2026-12-06: "Yes, raise to 320").** Applied to the resumed no-tools arm, which runs
  after its two tool arms (those keep 250, which they are not expected to reach).
- **New title and abstract (Omer, 2026-12-06).** Title: "When Do PDDL Tools Help LLMs on
  Planning Tasks?". Omer's abstract replaces the one pulled from Overleaf the same day
  (PR 172, branch `paper/abstract-title`; reaches Overleaf at merge). Yarin's comment
  (drop the mention of the earlier study) and the reference itself are kept as they are.
  Figures checked against `NUMBERS.md`; three points of wording are in a comment under
  the abstract (frontier domain checking for GPT is not after Holm; "never call" is 3 and
  2 calls of 1,200 for two models; Qwen3.5-397B gains on Mystery only).
- **Hosted simulate under the strict grader alone (2026-12-06, post hoc, on Omer's
  question; in no tex and not in `NUMBERS.md`).** The registered grade counts a trace the
  frozen grader reads or a trace written one JSON object per line. With the frozen
  grader alone, right of 300, no tools / tools: GPT 211 / 198 (unchanged), Sonnet 170 /
  148 (unchanged), Haiku 140 / 114 (registered 144 / 144), Gemini 194 / 28 (registered
  194 / 216); Qwen3.6-35B 104 / 66, Qwen3.5-35B 107 / 62, Qwen3.5-122B 97 / 72,
  Qwen3.5-397B 105 / 89, Qwen3.6-27B 122 / 122, Nemotron-3-Nano-30B 7 / 1 (registered
  tool arms 73, 72, 77, 106, 126, 1). The registered counts were reproduced exactly by
  the same script before the strict column was read. Gemini with tools writes its trace
  one object per line in nearly every answer, so the strict grader alone would report a
  layout as a loss.
- **IPC 2026 numeric: the run cannot complete as designed; three models, an amendment
  (Omer, 2026-12-07).** State at 16:10 UTC on 2026-12-07, nothing running: no tools
  156 / 138 / 157 / 155 of 260 (GPT, Gemini, Haiku, Sonnet), tools plain 159 / 68 / 159
  / 160, tools steered 12 for GPT only; about 200 dollars spent (Gemini 128); no
  outcome read. Causes: on `onlycraft-sat/P20_sat` the tool validator ran about 110
  minutes on a long unaided answer and gave no verdict, which halts an arm by design,
  and every model stops there; the gateway cuts off Gemini's longest requests (24
  trials set aside with no row), and Gemini is slow and costs three times the
  projection; all processes ended about 23:31 UTC on 2026-12-06 (cause being looked
  up). **Decided by Omer: finish with GPT, Haiku and Sonnet, without Gemini; whether
  the result enters the paper is his later call.** Being built as registered Amendment
  1, before any outcome is read: a grading limit of 600 s with KCL VAL as the fallback
  validator (after its agreement with the tool validator on the 132 planner-only plans
  is shown), a trial the gateway fails three times written as a wrong row, dead locks
  removed at start; then a new freeze and an independent review before any restart.
  Omer supplied a new gateway key in chat; the session does not handle keys, so he
  puts it into his private file himself.
- **IPC 2026 numeric: Amendment 1 frozen and the three models restarted (2026-12-07,
  about 17:10 UTC).** Third freeze: package hash `fc231f90…efd0`, commit `8795d9b`,
  local tag `ipc26-numeric-analysis-frozen-20261207b` on `frontier/hub-ipc26`; tests
  221, 101 and 1,370 passing when the session ran them; four independent reviews in
  all, the last with the verdict that the three models may be restarted. Rules: a
  grading limit of 600 s on the tool validator, then KCL VAL (agreement 130 of 130
  planner-only plans and 28 of 28 cut plans on the 15 domains it reads; it cannot parse
  factory-robot, so that set has no fallback and an answer not graded in time there is
  ungraded and wrong, counted per reading, set and arm); a trial whose sent request is
  cut off three times after at least 60 s is written as a wrong row; dead locks are
  removed at start; rows written before the amendment are counted in each manifest.
  Omer's decisions: no time limit on the model's own tool calls (the tools as in the
  registered runs; the tool arms are watched), Gemini left out. Cause of the stop of
  2026-12-06: the laptop hung and reset (kernel watchdog panic about 23:29 UTC, boot
  00:19 UTC); what hung it is not established. A first restart at 17:02 UTC stopped on
  the expired key with nothing billed; Omer put the new key into his private file and
  the run resumed (no tools: 156, 157 and 155 rows on disk for GPT, Haiku and Sonnet).
  Still no outcome read.
- **IPC 2026 numeric: the three runs stopped by the session to protect the laptop
  (2026-12-07, 21:53 UTC).** At the 21:51 UTC check no arm had written a row for 50 to
  85 minutes. Three tool server processes held 47 to 49 GB each (the validator servers
  of the Haiku and Sonnet tools-plain runners, on petri-net; the solver server of the
  GPT steered runner, on 2048), swap was 61.5 of 62.5 GB used and the load average was
  above 75: the same machine state plausibly explains the reset of 2026-12-06 (not
  proven). The session killed the three launch scripts, their runners and tool servers
  without Omer's word, because nothing was progressing and a second hang was close;
  swap went back to 2 GB. Rows on disk are unchanged and complete: no tools 260, 260,
  260; tools plain 260 (GPT), 170 (Haiku), 171 (Sonnet); tools steered 15 (GPT), 0, 0.
  Spend about 22, 5 and 68 dollars. A restart would hit the same instances, so it
  waits for Omer's decision on a memory or time limit for the tool servers (a
  registered change and a new freeze). The hourly check is paused. No outcome read.
- **IPC 2026 numeric: Amendment 2 prepared, not frozen, nothing relaunched (2026-12-08).**
  Omer's decisions of the day: run one model alone to test (Haiku ran 12 minutes from
  07:15 UTC with a watcher, one row written, then "pause"); the cluster considered and
  set aside (the fallback grader is a Mac program, the analysis requires the same
  runner and tool environment across a model's arms, and the planner-only reference
  was made on the laptop: about two days of work, and a job that outgrows its memory
  would die at the same trial again); chosen instead: "Laptop with memory cap". The
  amendment (section 15 of the registration, branch `frontier/hub-ipc26`, last commit
  of 2026-12-08 after four independent reviews): 8 GB per tool process, read as the
  macOS footprint every 2 s; a model's call waiting on a server that passes it gets
  the registered tool error text and the server is started again; grading processes
  under the same cap, read as a passed time limit; when the tools cannot be kept the
  arm halts and the trial gets no row; a tool arm runs one trial at a time; the
  analysis counts every stop per model, arm, tool and set. Tests 237, 108 and 1,370
  passing. The four reviews found one blocker and nine further points, all fixed; the
  fix after the fourth review (a few lines) was tested and not reviewed again. What
  filled the memory on 2026-12-07 is not known: offline, the planner tool called
  repeatedly on 2048 stays under 200 MB. Rows on disk unchanged (no tools 260, 260,
  260; tools plain 260, 171, 171; steered 15, 0, 0). Freeze and restart wait for
  Omer's word. No outcome read.
- **IPC 2026 numeric: Amendment 2 frozen and the three models restarted (2026-12-08,
  11:10 UTC; Omer: "Yes, freeze and restart").** Fourth freeze: package hash
  `8eb1ae03…3932`, code commit `350cb8b`, record commit `0a95c57`, local tag
  `ipc26-numeric-analysis-frozen-20261208` on `frontier/hub-ipc26`. Every folder was
  taken under the amendment at its start, with the rows it held: no tools 260, 260,
  260; tools plain 260 (GPT), 171 (Haiku), 171 (Sonnet); steered 15 (GPT). GPT went
  on in the steered arm, Haiku and Sonnet in tools plain. A first launch command of
  the session was mistyped and started nothing (no request sent). The hourly check is
  set up again, now with memory readings. Still no outcome read.
- **IPC 2026 numeric: the pilot's outcomes read on Omer's word (2026-12-08, about 19:00
  UTC; "i want the pilot's outcomes now").** Read after the fourth freeze, so the
  analysis could not be shaped by them; the full run was still collecting and its rows
  stay unread. The pilot is 15 instances per cell (the first instance of each of the 13
  sets and the two longest planner plans), written before Amendment 1, not part of the
  analysis, a hint only. Delivered answer right, of 15 (no tools / tools plain / tools
  steered): GPT 6.2 Sol 14 / 14 / 15; Claude Sonnet 5.5 14 / 11 / 10; Claude Haiku 5.5
  10 / 9 / 10; Gemini 3.1 Pro (left out of the run) 14 / 11 / 12. Tool grade (a planner
  call returned a valid plan) in tools plain / steered: GPT 0 / 10, Sonnet 11 / 13,
  Haiku 11 / 13, Gemini 13 / 13. Planner called in tools plain: GPT 0 of 15, Sonnet 12,
  Haiku 13, Gemini 15. The planner alone solves 13 of these 15 (not petri-net, not
  sailing-wind); the models unaided solved those two as well (Haiku not sailing-wind).
  Reading: on the easiest instance of each domain the models are near the ceiling
  without tools, so the pilot cannot show a gain; the two Claude models delivered fewer
  right answers with tools than without (a valid tool plan not carried to the answer).
  Nothing of this goes into the paper.
- **IPC 2026 numeric: the run is complete (seen 2026-12-10, 08:45 UTC).** The nine
  folders of the three models hold 260 rows each and no process is alive. Ends of the
  runs: GPT 6.2 Sol 2026-12-09 00:25 UTC, Claude Sonnet 5.5 09:08 UTC, Claude Haiku 5.5
  09:54 UTC, each with every arm ended by exit 0 and no halt after the restart under
  Amendment 2. Spend at the listed prices: GPT 45.70 of 60 dollars, Haiku 12.97 of 20,
  Sonnet 182.41 of 200 (the stop was not reached; Omer had agreed on 2026-12-09 to a
  restart at 240 if it were). Tool servers ended for memory, all on petri-net: 14
  (GPT steered 3: two `classic_planner`, one `validate_plan`; Haiku 1 in tools plain
  and 4 steered; Sonnet 1 in tools plain and 5 steered; all `validate_plan`). The
  laptop stayed at about 0.2 GB of swap throughout. Gemini's folders stay unread
  (about 128 dollars). No row of the run was read; the frozen analysis (tag
  `ipc26-numeric-analysis-frozen-20261208`) waits for Omer's word.
- **IPC 2026 numeric: the frozen analysis was run once (2026-12-10, 08:47 UTC; Omer:
  "Yes, run it").** Package hash `8eb1ae03…3932`, `counts` first (nine folders complete,
  every manifest the registered one), then `analyse`; exit 0, three models read, no
  flag, no fault, no ungraded row, no no-answer row. Readout in
  `results/ipc26-numeric-readout/` (JSON and Markdown; local). Delivered answer right,
  of 260 (no tools / tools plain / tools steered), difference to no tools in points
  with the Wald 95% interval, exact McNemar, Holm over the model's two tests:
  - GPT 6.2 Sol: 238 (91.5%) / 238 (91.5%) / 242 (93.1%). Plain +0.0 [-3.4, +3.4],
    p 1. Steered +1.5 [-1.7, +4.7], p 0.48, Holm 0.96.
  - Claude Sonnet 5.5: 175 (67.3%) / 159 (61.2%) / 167 (64.2%). Plain -6.2
    [-12.6, +0.3], p 0.081, Holm 0.16. Steered -3.1 [-9.5, +3.3], p 0.41.
  - Claude Haiku 5.5: 126 (48.5%) / 108 (41.5%) / 97 (37.3%). Plain -6.9
    [-13.2, -0.7], p 0.041, Holm 0.041. Steered -11.2 [-17.9, -4.4], p 0.0019,
    Holm 0.0039.
  Tool grade (a planner call returned a valid plan), plain / steered: GPT 4 / 95,
  Sonnet 85 / 102, Haiku 79 / 93, against 99 of 260 for the planner alone. Planner
  called, plain / steered: GPT 17 / 260, Sonnet 207 / 257, Haiku 216 / 246. A valid
  tool plan not carried to the answer, plain / steered: GPT 0 / 1, Sonnet 21 / 27,
  Haiku 37 / 45. Right answers with no valid tool plan, steered: GPT 148, Sonnet 92,
  Haiku 49. Reading: without tools the three models solve more of this set than the
  planner tool does in 120 s (GPT more than twice as many), so the tool has little to
  add; for the two Claude models the tool arms deliver fewer right answers, for Haiku
  clearly so, the visible mechanism being a valid plan that does not reach the answer
  (2048: Haiku 10 of 20 unaided, 2 and 1 with tools, with a valid tool plan in 20 of
  20). Whether any of this enters the paper is Omer's call.
- **IPC 2026 numeric, found after the analysis (2026-12-10): the 2048 instance files
  carry their solution in a comment.** Each of the 20 problem files of the set 2048
  starts with a line `; Solution sequence: up left ...` (the moves of the puzzle; the
  plan itself is hundreds of lower-level steps), and the prompt gives the file as it
  is. No other set has such a line (all 260 files searched for comments; the others
  hold authors, generator settings, object labels; rainbowttles gives the number of
  scramble steps). It is the benchmark's own file, the same in the three arms. Post
  hoc, not registered: without 2048 the delivered counts of 240 are GPT 218 / 221 /
  225, Sonnet 158 / 145 / 153, Haiku 116 / 106 / 96, so the picture does not rest on
  that set. To be stated wherever the result is reported.
- **IPC 2026 numeric: three open models added and launched (2026-12-10; Omer: "can we
  launch the same numeric experiment with qwen models? say go with 3 different sizes",
  then "Three arms, 16K window").** Amendment 3 (registration section 16, branch
  `frontier/hub-ipc26`): Qwen3.5-35B, Qwen3.5-122B and Qwen3.5-397B, each its own corpus
  on the same 260 instances and three arms, at the settings of its registered
  single-task run (thinking off, 16,384-token window emulated by the client, solve cap
  of 8,192 output tokens clipped to the room; free at the gateway, so the stop is on
  requests). Decided after the frontier readout was seen. A long plan cannot be
  delivered under that window in any arm; `no_room` rows and answers that ended at the
  cap are counted per arm and set. Pilot of 5 instances per arm and model: 45 rows,
  counts, endings and model strings read, no grade; one model string per model across
  the arms; about 1 minute a trial without tools, 2.5 to 3 with. One independent
  review (one blocker: a tool call with arguments that are no JSON object would have
  voided a model; three further points; all answered, the answer tested and not
  reviewed again). Fifth freeze: package hash `64e3cb13…75e7`, code commit `2cb3e0d`,
  record `44dc008`, tag `ipc26-numeric-analysis-frozen-20261210`. Gate passed at 10:04
  UTC: under the new freeze the three frontier models' figures are those of the
  readout of 08:47 UTC, every number (gate output in
  `results/ipc26-numeric-readout/gate-fifth-freeze/`). Launched 10:04 UTC, three models
  in parallel, arms in order (no tools at six trials at a time, the tool arms at one);
  expected end during 2026-12-11. No row of these runs read.

## 2026-12-10 — Paper tooling: two ICAPS skills and a reference checker

- **Decided (Omer, 2026-12-10: "yes"):** two skills Omer supplied are added to
  `.claude/skills/`: `icaps-reviewer` (a simulated ICAPS main-track review of the draft) and
  `icaps-revision-strategist` (turns a review into a prioritised plan). Both were corrected
  against the ICAPS 2027 call for papers, read on 2026-12-10
  (https://icaps27.icaps-conference.org/calls/cfp/), and tied to `NUMBERS.md`,
  `/verify-claims` and `/freeze-protocol`.
- **What the call says that the skills had wrong or lacked:** the author response
  (2027-02-04 to 2027-02-08) is fixed-length with no links and may include brief additional
  results that answer a reviewer's question; submissions go through EasyChair and no review
  form or score scale is published; reviewers need not read the supplement, so the main
  paper must support its key claims; significance tests on fixed benchmark sets are not
  required, and a reported comparison must state its unit of analysis; content other than
  references and the optional ethics statement on page 9 means rejection without review;
  hallucinated citations and hidden prompts mean desk rejection; authors may use generative
  AI and need not disclose it; after the abstract deadline the title and abstract change
  only in minor ways.
- **The strategist gives bullets and layouts, not paragraphs,** and does not propose
  trimming prose: Omer writes the text, and nothing is trimmed unless he asks.
- **References:** `uvx paper-preflight check paper/` (a command, no MCP server). Run on
  2026-12-10: 49 entries, 22 cited; 19 verified, 2 are web or report items no database
  holds (`anthropic2024mcp`, `mcdermott1998pddl`), 1 title mismatch that the entry's own
  note explains (`valmeekam2025o1tmlr`, TMLR title against the arXiv title). 27 entries
  are in `refs.bib` and not cited. Nothing in `refs.bib` was changed.
- **Not adopted:** the outside writing suites and MCP servers that were compared
  (academic-research-skills, claude-scientific-writer, EvoSkills, scientific-writing-skills,
  Bibverify, the Semantic Scholar, arXiv and Zotero servers), and Omer's third skill
  (`match-my-writing-style`, an email skill).
- **Cloud sessions:** a personal environment `pddl-copilot-experiments` allows the citation
  databases and the ICAPS site; the Default environment blocks them.
- **A trial review and a trial plan were produced** with the two skills on the outline of
  2026-12-10 (session scratch files, not in the repository). Their findings are not verified
  and nothing in the paper was changed on their account.

## 2026-12-10 (later) — The outline reviewed as an ICAPS submission; the chosen fixes applied as bullets

- **Instruction (Omer):** review the outline with `/icaps-reviewer`, plan with
  `/icaps-revision-strategist`, stop for his choice, then apply the chosen items as bullets
  and structure only. No paragraphs, nothing trimmed, no note macro touched, every number
  checked against `NUMBERS.md`, post hoc analyses labelled, no corpora pooled.
- **The review's verdict:** borderline for the main track (0, leaning to weak reject as it
  stands). The measurement of "tool right, answer wrong" and the statistics are the
  strengths. The risks: the tracing result is not separated from the interface (the
  simulator's notation, the answer cap, the window); on the checking tasks the tool is also
  the answer key; the motivation for a model in the loop is not stated; the floats do not
  fit 8 pages; the note macros and the second abstract would print.
- **Decided (Omer, 2026-12-10): apply all recommended items,** A to H and J to N. Item I
  (the "called" column in Table frontier) is his: the generator's inputs are outside the
  repository. The table of items and where each went: `paper_outline.md`, section 14.
- **No new run and no new analysis.** Every number added is one already frozen in
  `NUMBERS.md`, or a count on the fixture files (new block "Benchmark fixtures").
- **Bottom lines that the bullets now carry:**
  - The tracing result is a result about this interface. With tools, 29 to 44 of a frontier
    model's 300 answers hold every state right and are wrong by the length rule alone; an
    answer that starts right rarely goes wrong later (1 to 8 of 300). Post hoc, descriptive.
  - "Valid" is what the tool suite's validator accepts; with tools the checking tasks
    measure calling and carrying. VAL agrees on 1,731 of 1,732 plans and reads domain and
    problem files more leniently.
  - The frontier models' unaided misses on checking are valid files called invalid (GPT: 81
    of 300 valid domains; 4 of 60 invalid ones let through). The review had guessed the
    opposite; the frozen table decided it.
  - The five valid-plan files of a problem hold one plan (101 distinct of 500). The
    intervals are by domain and stand; the trial counts are not counts of distinct items.
  - A frontier trial is one request at default temperature; the spread over the three
    wordings is what the runs give, and it is not run-to-run variation.
  - The registered simulate grade stays the headline; the `total-cost` reading is post hoc.
- **The abstract and the title were not edited.** The three open wording points are
  corrections of the kind the call allows after the abstract deadline.
- **Not done:** a LaTeX compile (none installed in the session); an Overleaf pull before
  the edit (no token in the session). The reference check ran: no entry flagged as not
  existing.
- **Open with Omer:** the body and supplement map; the checklist before submission; the
  reproducibility list; item I; the rows of the proposed lost-traces table; the verdict
  split for the hosted open models.

## 2026-12-10 (evening) — The three items left for Omer's machine: the "called" column, the lost-traces table, the verdict split of the open models

- **Asked by Omer, 2026-12-10.** Done on the PR branch of the review (PR #174, not merged;
  the merge pushes the paper to Overleaf and is his). No new run, no analysis run again, no
  frozen file changed, no prose, nothing trimmed, no note macro touched.
- **Overleaf pulled first.** Its newest commit is the monorepo sync of 2026-12-07 and its
  files are those of `main`: no co-author edit, nothing to commit, no conflict with the
  bullets of the review.
- **Item I, done.** Table `tab:frontier` now shows "called" beside "alone (exactly)", as
  Table `tab:hosted-open` does. Rows from `tools/reanalysis/hosted_runs_tex.py` on the
  frozen output `8353f75e…`; the old columns come out unchanged. The right tool called, on
  solve: GPT 97.7, Gemini 89.7, Haiku 77.0, Sonnet 95.3; elsewhere 98.7 to 100.0 except
  Gemini on validate_plan (85.0, its 450 trials with no call). Haiku on validate_problem
  calls the right tool in every trial and adds another in 186 of 600 (called 100.0, alone
  69.0). All 20 shares equal right only plus right with another tool of `NUMBERS.md`.
- **Item A, the table, done.** Table `tab:lost-traces`, ten rows, from the new
  `tools/reanalysis/hosted_lost_traces_tex.py` on the two frozen outputs. The four
  frontier rows are those of `NUMBERS.md`. Hosted Qwen models: 139 to 163 of the lost
  traces stopped at the cap or had no room; Nemotron: 49 of 79 with no readable trace.
  **The column "did not stop" of the proposed layout is zero in every row:** no lost trace
  ended at the turn limit (Nemotron reaches it in 182 simulate trials, none among the 80
  with a right tool result). The column is kept as laid out; keep or drop is Omer's.
- **Item B, the split, done; it is registered output, not post hoc.** The frozen outputs
  already hold the table "verdict errors on the validation tasks" for the six open models;
  it is copied into `NUMBERS.md` unchanged and is one bullet under RQ1. Alone, the hosted
  Qwen models err both ways: valid domains called invalid 62 to 199 of 300, and invalid
  problems called valid 97 to 131 of 300 (the frontier models: 3 to 24). With tools a
  valid domain is called invalid in 0 to 6 of 300 for the five Qwen models. Nemotron with
  tools mostly states no verdict (788 and 839 of 1,500 on validate_plan).
- **Still open under item B:** what the models object to in the valid files (a sample of
  the stored answers to read). Not done.
- **Compile.** Clean before and after: no error, no undefined reference or citation.
  26 pages before, 27 after (comments on, floats flushed). One warning that was there
  before: the token table is 17.5pt taller than a page.
- **For Omer to decide:** Table `tab:frontier` with the new column is about 70pt wider
  than the page and is scaled to the text width (the other way: "alone" without its
  interval, as in Table `tab:hosted-open`); the zero column of the lost-traces table; the
  wording of the two captions (marked TODO).

## 2026-12-10 (night) — Two layout choices for the new columns (Omer)

- **Table `tab:frontier`: "alone" without its interval,** as in Table `tab:hosted-open`,
  and no scaling. Why: scaled, the whole table drops to about 7pt type; this way both
  tables show the same two columns in the same form. "Called" keeps its interval. The
  intervals of "alone" stay in `NUMBERS.md`. The generator also sets the model names on
  two lines, which the table needed to fit the page.
- **Table `tab:lost-traces`: the turn-limit column is dropped,** and the caption says that
  no lost trace of any model ended at the turn limit. Why: ten zeros say one thing, and a
  sentence says it better. The generator halts if the count is ever not zero.
- **Caption of Table `tab:hosted-open`:** the clause that called "alone" the measure Table
  frontier shows now says both measures are as in that table. Marked TODO for Omer's wording.
- **Float map comment:** 12 full-width tables, not 11.
- **Compile:** clean, 27 pages, no table wider than the page. The merge of PR #174 waits
  for Omer.
- **Merged the same night (Omer allowed it):** PR #174 is in `main`; the Overleaf sync ran
  green and Overleaf's `main.tex` equals `main`.

## 2026-12-10 — STATUS: the frontier-models history moved here

- **Decided (Omer, 2026-12-10: "yes"):** the section "The frontier models" of `STATUS.md` had grown into a dated history (2026-11-25 to 2026-12-05) with lines that later decisions replaced, so it is moved here word for word and STATUS keeps a short pointer. Read it as a record: where it says "running" or "not started", or that the cluster runs lead for the open models, the current state is in `STATUS.md` ("State on 2026-12-10", "State on 2026-12-06"; the gateway runs lead since 2026-12-05).
- **The section as it stood in `STATUS.md` on 2026-12-10:**

Separate corpora, never pooled with or ranked against the open models. The old runs
(Haiku 4.5, Sonnet 4.6) go to the supplement. PlanBench is left as it is.

- **Claude Haiku 5.5 and Sonnet 5.5 (Omer, 2026-11-25 and 2026-11-26).** Five tasks,
  wordings v11 to v13, two arms (no tools by Batch, tools by live calls the same day),
  18,240 trials. Haiku runs with thinking off; Sonnet at its lowest setting, which
  returned no thinking in the pilot. Registration:
  `reference/frontier55_prereg.md` on branch `frontier/claude-55-run` (not on `main`
  yet); runner `tools/frontier55/`. Pilot passed 2026-11-26 (640 trials, 11.43
  dollars). **Full run started 2026-11-26 about 07:20 UTC** from the worktree
  `.claude/worktrees/frontier55`, into `results/frontier55/`, with enforced limits of
  60 and 430 dollars. At 10:02 UTC both runners were alive and the tool arms held
  3,099 (Haiku) and 2,108 (Sonnet) of 4,560 rows; the no-tools batches are fetched
  after the tool arms end. If a process dies: start the same three commands again for
  that model (`batch-submit`, `live`, `batch-fetch --wait`, same `--out`, `--gt-cache`,
  `--marketplace-path external/pddl-copilot-5e4f9c0` and `--max-usd`); they resume and
  never resend a batch; a leftover `.lock` is removed by hand. Both arms of a model are
  meant to fall on one UTC day (registration, section 6).
  **Complete and analysed (2026-11-26), PR #155, merged 2026-11-29.** All four folders hold 4,560
  rows; every request on 2026-11-26 UTC; no refusal, no error row; spend 20.25 dollars
  (Haiku) and 294.49 (Sonnet). The analysis (`tools/reanalysis/frontier55.py`) was
  frozen at package hash `0cbb69b7…` before any row was read (freeze commit `621f07c`;
  five gates, an independent review in three passes; Omer accepted the open points).
  One tripwire fired and was audited (six notes between tool calls in Sonnet's tool
  arm; the provider counts zero thinking tokens for them). **Readout:**
  `reference/frontier55_readout.md` on that branch; tables in `NUMBERS.md`, "Claude
  run".
  **Bottom line, tools minus no tools.** Haiku 5.5: tools ahead on solve (+21.3 [+7.7,
  +36.3]; 73.7 to 95.0%), validate_domain (+17.5) and validate_problem (+8.8); no
  difference shown on validate_plan; on simulate the unaided arm is ahead (-20.3
  [-30.7, -11.0]). Sonnet 5.5: unaided 94 to 99.7% on four tasks; tools ahead only on
  validate_problem (+3.8 [+2.2, +5.7]); simulate -8.7 [-17.0, +0.0], no difference
  shown. Tool right and answer wrong: nothing on verdicts, 3.0 to 5.1% on plans, 53.0
  to 78.0% on traces. With tools, 204 of Haiku's 300 simulate answers are the trace in
  prose, which the grade does not accept (a post hoc description).
  **These are not the old runs' models:** the merged draft's "22 to 29% unaided solve"
  is Haiku 4.5 and Sonnet 4.6 and does not describe this run.
  **In the paper (Omer, 2026-11-26: "Yes, build it"), PR #156, merged 2026-11-29:** a subsection
  "Frontier Models" at the end of the Results holding Table claude (ten rows, read
  from the frozen output by `tools/reanalysis/frontier55_tex.py`) and no text yet. The
  rows of the earlier Claude runs left the six body tables that carried them and the
  three figures with Claude panels; they are in `paper/supplement_source.tex` word for
  word. Open-model rows are byte-identical. 27 paragraphs that quote the earlier Claude
  runs carry a `% TODO(Omer)` comment (listed in the PR). PlanBench and its funnel
  figure are unchanged (Haiku 4.5). `paper_outline.md` section 7 carries the new
  numbers. Still to add to the registration: the cluster's tool library versions.
- **Where the Claude rows go (Omer, 2026-11-26): their own section only.** Done in
  PR #156.
- **`gpt-6.2-sol` and hosted `Qwen/Qwen3.6-35B-A3B` (Omer, 2026-11-26).** The Qwen run
  is the same weights as the local 35B at full precision (host: Novita), as an anchor
  that measures the cost of the local 4-bit quantization. Runners, their tests (366
  checks) and a registration draft (`reference/hosted_gpt_qwen_prereg.md`) are
  committed on branch `frontier/gpt-qwen-run` (worktree
  `.claude/worktrees/hosted-models`, commits `102458f` and `33cc879`); no request was
  ever sent to either provider. Estimated cost: GPT 261 to 453 dollars (ceiling 927),
  Qwen about 56 (ceiling 158). Still to do: an independent review of the runners,
  Omer's answers (below), the itemized cost in chat, a pilot, the full run.
  **Route changed (Omer, 2026-12-01): both runs go through an inference gateway he has
  access to, not through OpenAI's and Novita's own APIs.** Budget 1,200 dollars, which
  he can raise; he offered to add a Gemini model or another relevant one. The branch is
  on GitHub since 2026-12-01. The runner refuses any address but the two registered
  ones, so the draft and the runner need a registered change of route before anything
  is sent. Not known yet: the gateway's address and request format, the model names it
  serves, its prices, whether its Qwen is full precision (the point of that run), and
  whether it offers a half-price batch route (the draft's GPT no-tools arm assumes one).
  No key and no address of the gateway is stored in the repository; both are kept in a
  private file on the laptop. For the double-blind submission the paper needs a
  wording for the access route that does not identify who operates it.
  **State on 2026-12-01:** the gateway's free listings were read (no model request
  sent): GPT at 2.00 / 10.00 with no batch route, hosted Qwen at no charge with its
  precision not stated, Gemini 3.1 Pro at 2.00 / 12.00. **Omer added Gemini 3.1 Pro as
  the third vendor.** Estimates: GPT 288 to 508 dollars, Gemini about 310 to 564. The
  runner and the draft are being adapted to the gateway for the three runs; then an
  independent review, the itemized cost, and a pilot on Omer's go-ahead.
  **Settled on 2026-12-01:** GPT and Gemini run at their default thinking setting;
  plumbing probes (half a cent) showed all three models work through the gateway; the
  output cap applies to the visible answer, with a thinking allowance on top (the
  session's choice on Omer's delegation); the hosted Qwen is read as a robustness
  check of the local result unless its build is established as FP8 or BF16.
  **The hosted Qwen (Omer, 2026-12-01):** a second run of the same model on a hosted
  deployment, stated as a fact with no apology; its precision is not stated by the host
  and is not chased further; no claim about quantization is made from it.
  **Open:** the real cost, which the pilot measures.
  **Runner reviewed (2026-12-01):** an independent review found the trials, prompts and
  grade the same as the Claude run's, and faults in the spend stops and in the cleaning
  of error text (two arms at once could double a stop; a timed-out request counted as
  free; an address could reach a log before the first good reply; the listing probe
  followed redirects). They are being fixed before any paid request. The free tool
  check passed (1,520 of 1,520 fixtures). **Pilot approved by Omer** for the three runs
  with stops of 60 dollars each (GPT, Gemini) and 1,500 requests (hosted Qwen);
  estimate 23 to 51 dollars.
  **New decisions (Omer, 2026-12-01), not started:** (1) Claude Haiku, Sonnet and Opus
  are added to the gateway runs, so that every vendor goes through one route; the
  gateway lists the 5.5 versions of all three. This is a new corpus, never pooled with
  the direct-API Claude run. (2) PlanBench is rerun through the gateway with the models
  of the single-task experiment, as a replacement for the filed PlanBench study (Haiku
  4.5); it needs its own registration. (3) He will raise the budget when needed and is
  open to a wider roster. The cluster runs stay the lead data for the open models.
  **Hold of 2026-12-01 lifted by Omer the same day.** Pilot done (23.64 dollars at list
  prices, counts only, no outcome read); the amended pilot check passes on all six
  folders. A duplicate-request test showed the gateway returns a fresh answer each
  time. Measured full-run cost: GPT about 190 dollars, Gemini about 380, hosted Qwen
  none. The full runs start just after 00:00 UTC (both arms of a model on one UTC day).
  The hosted-runs branches are kept on the laptop and are not on GitHub.
  **Claude Haiku 5.5 and Sonnet 5.5 through the gateway:** code reviewed, pilot passed
  (12.55 dollars), full runs scheduled for the same night (about 20 and 333 dollars).
  Order after that (Omer): PlanBench, then Opus. **The analysis of the five runs is frozen** (again on 2026-12-02 at
  package hash `8353f75e…`, before any row was read: identical set-up replaces the
  same-day rule, Omer). Four paid runs are being collected since 00:05 UTC on
  2026-12-02; the hosted Qwen run was paused and resumes after them. Next: when the runs end,
  the apparatus checks, the frozen analysis, the readout and a `NUMBERS.md` entry.
  **PlanBench through the gateway (state on 2026-12-02, 11:30 UTC):** the four frontier
  models' calibrations passed (counts only, 4.55 dollars); the analysis is frozen at
  package hash `5f508e9c…` (local tag `planbench-hub-analysis-frozen-20261202`) after
  two independent reviews; graded runs estimated at 136.62 dollars for the four (Haiku
  3.15, GPT 24.35, Sonnet 47.26, Gemini 61.86). Each model's graded run starts by itself
  when its single-task run is complete (Omer, 2026-12-02); the ten hosted open models'
  single-task runs start after those four PlanBench runs. Next for PlanBench: grade,
  run the frozen analysis, readout, `NUMBERS.md`; then calibrate and run the open
  models; Opus last.
  **Single-task frontier runs done and read (2026-12-02, 17:30 UTC):** GPT, Gemini,
  Haiku and Sonnet complete (4,560 rows per arm), read with the frozen analysis, no
  tripwire. In the paper as Table `tab:frontier` with results bullets (branch
  `paper/hub-frontier-table`); figures in `NUMBERS.md`, block "Hosted frontier runs".
  Left: the hosted open models (their block and rows are added when they finish), the
  conclusion of the Frontier section (Omer, after the open models), PlanBench (graded
  runs of the four started 15:24 to 17:27 UTC).
  **PlanBench, the four frontier models: done and read (2026-12-03).** Graded and read
  with the frozen analysis (`5f508e9c…`); figures in `NUMBERS.md`, block "PlanBench
  through the gateway"; at ceiling without tools (96.0 to 100.0%). Not in the paper file
  yet (the section's bullets and the two PlanBench tables still show the filed Haiku 4.5
  study). The ten hosted open models' single-task runs are running since 2026-12-02
  23:38 UTC; after them: their frozen analysis, the open models' PlanBench (calibration
  first), Opus last.
  **Hosted open group, final at eight models (Omer, 2026-12-03):** the hosted
  Qwen3.6-35B, Qwen3.5-9B, Qwen3.6-27B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B,
  Llama-3.3-70B, Nemotron-3-Nano-30B. Gemma-4-31B and GLM-5.3-Flash were dropped on
  2026-12-03 (their partial rows stay on disk, unread); DeepSeek earlier.
  **Six models since 2026-12-03, late (Omer):** Qwen3.5-9B was cancelled (its with-tools
  arm had nearly stalled; rows kept: 4,560 without tools, 723 with) and Llama-3.3-70B is
  left out (the gateway's serving of it accepts one tool call per reply and rejected a
  with-tools request after 6 trials; 4,559 no-tools rows kept). Neither has both arms,
  so neither is in the frozen analysis. **Models that are not run to the end do not
  appear in the paper at all, not in the body and not in the supplement (Omer,
  2026-12-04):** this holds for Qwen3.5-9B, Llama-3.3-70B, Gemma-4-31B, GLM-5.3-Flash
  and DeepSeek. The record of why each was dropped stays in
  `paper_notes_discussions.md`. Left: Qwen3.6-35B, Qwen3.5-397B (running), Qwen3.6-27B,
  Qwen3.5-35B, Qwen3.5-122B, Nemotron-3-Nano (paused, they follow). The gateway key
  expires on 2026-12-08: every hosted run, the open models' PlanBench included, ends
  before that unless Omer extends it.
  **State on 2026-12-05, 13:30 UTC.** Hosted open models complete and read with the
  frozen analyses: Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B (`NUMBERS.md`,
  "Hosted open models"). Still running: Qwen3.6-27B (13 no-tools rows to fill after its
  tools arm) and Nemotron-3-Nano. Opus 5.5 is not run (Omer, 2026-12-04). The open
  models' PlanBench is not started. **Next (Omer, 2026-12-05):** the completed
  single-task results and the completed PlanBench results go into the paper today, with
  a note in the table or figure for what is not complete yet; then the narrative is
  agreed with Omer and the paper's bullets are revised to it. A new benchmark, ACPBench
  Hard (ICLR 2026), was piloted on its dev set on 4 and 5 December: with the task in
  words and the model writing its own PDDL the tools do not help (GPT 204 without and
  205 with tools of 250, Haiku 219 and 217 of 320, Qwen3.5-397B 46 and 15 of 80);
  whether it enters the paper is not decided, and its test set is unrun. Token
  consumption of the hosted runs is evaluated for six models and waits for the rest
  before it enters `NUMBERS.md`. Details: `paper_notes_discussions.md`, entries of
  2026-12-04 and 2026-12-05.
  **In the paper since 2026-12-05 (PR #164, merged by Omer).** Table `tab:hosted-open`
  in Frontier Models: the four complete hosted open models, with a note row each for
  Qwen3.6-27B and Nemotron-3-Nano-30B (generator
  `tools/reanalysis/hosted_open_runs_tex.py`; when a run completes: frozen analysis,
  generator, paste, `NUMBERS.md`). Table `tab:pb-frontier` in the PlanBench section: the
  four frontier models, with a note row that the hosted open models are not run
  (generator `tools/reanalysis/planbench_hub_tex.py`). **Narrative agreed with Omer the
  same day, and the bullets revised to it:** the tools make checking reliable when the
  model calls them; they add to planning where the model is weak alone and nothing at
  the frontier on problems this small; they do not help on traces. The output-cap
  recount is a statement about effort, post hoc, and is not an RQ1 claim (no model was
  run under a smaller cap). **On Overleaf since 14:02 UTC the same day:** the sync Action
  stopped on its guard, because the newest Overleaf commit was Omer's edit of
  2026-12-05 (which is in the merge, checked file by file); the push was then made by
  hand with the script's override, on Omer's word, and Overleaf's four paper files
  equal `main`'s. **Open with Omer:** where the hosted open models sit, the filed
  PlanBench tables and the GPT-4 row, whether the open models' PlanBench starts,
  whether token consumption (eight runs evaluated, kept locally) enters the paper.
  **Settled (Omer, 2026-12-01):** the paper's Claude rows come from the new gateway
  run, at the provider's default thinking setting; the direct-API Claude run goes to
  the supplement as a check. **Open:** facts about the gateway (limits, billing,
  caching, what the open-model builds are), sent to Omer as one list of questions;
  PlanBench's exact scope, fixed in its registration.

## 2026-12-10 — Instructions for sessions reviewed; three answers from Omer

- **What was done:** the instructions that sessions read (`CLAUDE.md`, the skills, the cluster agent, the live `development/` docs) were checked against current prompting practice. The finding: the wording was mostly sound, and the fault was stale pointers to the lead data. The pointers now name the gateway runs; three switched-off skills are removed (`MOVES.md`).
- **Length (Omer, in his words):** "until i say so the bullets will be replaced with paragraph which means less new lines." Read as: no session trims the 8-page version for length until Omer says so; the text gets shorter as he turns the outline bullets into paragraphs.
- **Track (Omer: "retired"):** the answer of 2026-11-22, "do not plan around a specific ICAPS track", no longer binds. The paper targets the ICAPS 2027 main track.
- **Literature review (Omer: "we outlined it already. its off the table."):** drafting it is not a session's task.

## 2026-12-11 — A second outside review read; five items applied as bullets (Omer)

- **What it was:** a model review Omer pasted, of the outline after PR 174. Most of it repeats the review of 2026-12-10. Omer: "apply the accepted items as bullets and open a pr", then "merge it after opening it".
- **Applied (bullets marked "review 2026-12-11" in `paper/main.tex`; no number changed, no table changed):**
  - RQ3: the counts in the bullets and in Table `tab:lost-traces` are on two bases (the lost traces with the grader's one reason; all 300 tool-arm answers read state by state). The hosted Qwen "no room" count 124 to 144 is a part of the table's last column (139 to 163 with the answers that stopped at the allowance). Not computed: the overlap of the two splits.
  - The six simulate problems (ISS-029): the matched run registered the stored key and all 300 trials, 18 trials per arm on the six problems, the same trials in every arm. To state in both captions; the registered count on the six problems is still to quote from the readout.
  - The frontier cap on the visible answer is first on the list to fill. The session's records give 8,192 on solve and 6,144 elsewhere; Omer confirms against the run manifests.
  - The local-models paragraph "Domain and problem validation", which only said the rates were not computed, is removed.
  - validate_domain: 300 of 360 trials hold the valid domain, so "valid" every time scores 83.3%; GPT and all six hosted open models are below that alone.
- **Held, not applied:** leading with the drop in thinking tokens and the 4,096-token recount against the ceiling objection (both post hoc; no model was run under that cap); cutting the bullets for length (Omer's rule of 2026-12-10).
- **Not to copy from the review:** "2.1 to 9.7 times" for all tokens. The paper's figure is 1.97 to 9.65 for nine models and 16.47 to 47.49 for Nemotron-3-Nano-30B.

## 2026-12-11 — IPC 2026 numeric, open (Qwen) models: interim look at two finished arms (Omer's request)

- **What:** Omer asked to compare no tools against tools plain while the steered arm was still running. This is an interim look, read before the registered final analysis; the steered arm's rows were not opened, and the registered `analyse` command was not run. The frozen module (fifth freeze) was imported and its own row reading, grading and tests reused; files in `results/ipc26-numeric-readout/interim-qwen-two-arms-20261211/` (git-ignored).
- **Delivered right of 260 (no tools / tools plain), difference, paired Wald 95%, exact McNemar unadjusted:** 35B 19 / 9, -3.8 points [-6.8, -0.9], p 0.021; 122B 5 / 45, +15.4 [+10.8, +20.0], p 1.1e-10; 397B 14 / 20, +2.3 [-1.7, +6.3], p 0.35. Holm cannot be applied until the steered arm is in.
- **Set 2048:** 0 right in every arm of every model, so the figures without it are the same counts of 240.
- **Tools plain, tool grade:** 35B 19, 122B 81, 397B 73 of 260. Valid tool plan not carried to the answer: 15, 38, 54. `no_room` endings: 41, 56, 56; loop exhausted: 60, 60, 0.
- **No tools:** 190, 232 and 201 of 260 answers ended at the output cap (16K window, cap 8,192).
- **Checks:** manifests, row counts and model strings pass in the six folders; the load flag ("audit before use", not a void) fires for 35B and 122B.
- **Status:** not a registered result; nothing goes to `paper/` or `NUMBERS.md`. The final figures come from the frozen analysis once all nine folders are complete, on Omer's word.

## 2026-12-11 — IPC 2026 numeric, Qwen 3.5 122B: interim look at its three finished arms (Omer's request)

- **What:** 122B finished all three arms at 16:13 UTC; Omer asked to compare them. Interim look: the frozen module's per-model routine (`analyse_model`, fifth freeze, hash confirmed) was called for this one model; the registered `analyse` command was not run and the two models still running were not opened. Files in `results/ipc26-numeric-readout/interim-qwen122b-three-arms-20261211/` (git-ignored).
- **Delivered right of 260:** no tools 5 (1.9%), tools plain 45 (17.3%), tools steered 22 (8.5%).
- **Registered tests against no tools (paired Wald 95%, McNemar, Holm over the two):** plain +15.4 points [+10.8, +20.0], Holm p 2.3e-10; steered +6.5 [+3.2, +9.9], Holm p 2.2e-4.
- **Post hoc, not registered:** steered minus plain -8.8 points [-12.6, -5.1], p 5.7e-6 (25 right only with plain, 2 only with steered).
- **Tool grade:** plain 81, steered 77. Valid tool plan not delivered: 38 and 56. `no_room`: 56 and 71; loop exhausted: 60 and 73. Set 2048 is 0 in every arm.
- **Checks:** set-up, tool lists, model string and manifests pass; dead-planner rule not met; the load flag ("audit before use") is raised on both tool arms (21 of 99 and 18 of 94 calling trials got no plan; limit 5).
- **Status:** interim; the final figures come from the frozen analysis on all nine folders, on Omer's word. Nothing goes to `paper/` or `NUMBERS.md`.

## 2026-12-12 — IPC 2026 numeric: final frozen analysis on six models (Omer: "yes. upon completion, analyze the results and present them")

- **Run end:** 122B ended 2026-12-11 16:13 UTC, 35B 19:39, 397B 19:48. 35B's steered arm ended at 259 of 260 (coins `pfile17` abandoned after a gateway time-out and a request time-out); on Omer's word 35B was restarted 2026-12-12 06:14 UTC and wrote the one row by 06:24. No memory stop in any Qwen arm; no `no_answer_gateway` row.
- **Analysis:** `counts` (all 18 folders complete, registered manifests), then `analyse` once under the fifth freeze `64e3cb13…`, exit 0, six models read. Output in `results/ipc26-numeric-readout/final-six-models-20261212/` (git-ignored). The three frontier models reproduce the readout of 2026-12-10 field for field. The interim figures of 2026-12-11 for the Qwen models are unchanged.
- **Delivered right of 260 (no tools / tools plain / tools steered):** 35B 19 / 9 / 11; 122B 5 / 45 / 22; 397B 14 / 20 / 25. Frontier unchanged: GPT 238 / 238 / 242; Sonnet 175 / 159 / 167; Haiku 126 / 108 / 97.
- **Differences to no tools (points, Wald 95%, Holm p):** 35B plain -3.8 [-6.8, -0.9] 0.043, steered -3.1 [-6.9, +0.8] 0.17; 122B plain +15.4 [+10.8, +20.0] 2.3e-10, steered +6.5 [+3.2, +9.9] 2.2e-4; 397B plain +2.3 [-1.7, +6.3] 0.35, steered +4.2 [+0.4, +8.1] 0.10.
- **Tool grade (plain / steered):** 35B 19 / 57; 122B 81 / 77; 397B 73 / 72. Valid tool plan not delivered: 35B 15 / 48; 122B 38 / 56; 397B 54 / 50. `no_room`: 35B 41 / 81; 122B 56 / 71; 397B 56 / 48. Loop exhausted: 35B 60 / 67; 122B 60 / 73; 397B 0 / 0. No-tools answers ended at the output cap: 190, 232, 201.
- **Flags:** the load check ("audit before use", not a void) on both tool arms of 35B (16 of 36; 23 of 79) and of 122B (21 of 99; 18 of 94). None on 397B or the frontier models.
- **Limits to state with any use:** the open models were added after the frontier readout was seen (Amendment 3); their 16,384-token window caps what can be delivered (`no_room` and cap-ended answers above); two interim looks at Qwen arms were taken on Omer's request before the final run (2026-12-11 entries); set 2048 carries a solution comment in every problem file (the Qwen models solve none of it; frontier figures without it are in the 2026-12-10 entry).
- **Status:** nothing in `paper/` or `NUMBERS.md`; whether any of this enters the paper is Omer's call.

## 2026-12-12 — IPC 2026 numeric: re-check done, block added to NUMBERS.md (Omer: "Yes, after re-check")

- **Re-run:** the frozen analysis run a second time gave the same readout (0 of 2,834 values different; files byte-identical).
- **Independent recount** from the rows with separate code (counts, paired Wald, exact McNemar, Holm, per set, without `2048`): every figure equals the readout for all six models. Four figures quoted earlier in chat and in the handoff were rounded up in the last digit (397B steered lower bound +0.35, 122B plain lower bound +10.75, 35B steered upper bound +0.75, 397B plain Holm p 0.345); NUMBERS.md carries the readout's own figures.
- **Load-check flag audited** (35B and 122B, both tool arms, 78 trials): in 73 no complete planner call was sent (request cut at the 16K window, arguments arrived empty, `missing_required_arg` in under a second; 66 of 78 on `2048`); in 5 the planner ran on PDDL the model had changed. No failed call on unchanged files, no load time-out, no memory stop. Conclusion: the models' calls under the window, not machine load or tooling; the flagged arms' figures stand.
- **NUMBERS.md:** new block "IPC 2026 numeric track" (three tables generated from the readout, and the limits to state). Marked "in no tex".
- **Still Omer's decision:** whether and where it enters the paper; whether the analysis code and rows are published (they are not on `main`).

## 2026-12-12 — IPC 2026 numeric: reading of the result and a post hoc description (Omer: "add whatever analysis needs to be added to the docs", not to the Overleaf paper)

- **Bottom line:** with tools, five of six models deliver no more valid plans and Haiku delivers fewer; only Qwen3.5-122B gains. Three causes: the planner alone solves 99 of 260, fewer than the frontier models unaided (238, 175, 126); a valid tool plan is often not carried to the answer (Sonnet 21 and 27 trials, Haiku 37 and 45, the Qwen models 15 to 56); GPT with the plain text makes no tool call in 236 of 260 trials.
- **Plan length (post hoc):** the Claude models lose the planner's plan when it is long. Over 150 steps Haiku delivers 7 of 35 and 6 of 38 against 22 and 23 unaided on the same instances; at 1 to 50 steps it gains (19 of 22 and 24 of 25 against 13 and 16).
- **Tokens:** input 2.1 to 22.4 times the unaided input, output 0.91 to 2.01 times; all tokens per delivered plan higher with tools in 11 of 12 tool arms.
- **Two registered verdicts that lean on one set:** Haiku "lower with tools" is not separated after Holm without `2048` (plain p 0.253, steered p 0.0265); Qwen3.5-35B "lower with plain" is `petri-net` alone (12 / 3 / 0; the other 240 instances 7 / 6 / 11).
- **Against the earlier benchmarks:** agrees with the narrative (a tool helps only if the model calls it and carries the result to the answer) and with the token result. New: the absence of a gain is no longer a ceiling effect; the planner can be weaker than the model; long plans are lost on solve as long traces were on simulate; the inline-text tool interface cannot be called at all when the files fill the 16K window.
- **Correction to what I said in chat:** I doubted the Haiku dollar figure; it follows from the readout's own price pair for Haiku and is consistent. I also said the Haiku direction "holds" without `2048`; the direction holds, the test does not after Holm.
- **Where:** NUMBERS.md, sub-block "Added 2026-12-12 — post hoc description" under "IPC 2026 numeric track"; script and output in `results/ipc26-numeric-readout/posthoc-20261212/` (local). Nothing in `paper/`; Omer adds it to the paper himself.

## 2026-12-12 — IPC 2026 numeric enters the paper as bullets; the Introduction is written as paragraphs in a working doc (Omer: "lets add these to the paper")

- **Decided (Omer, 2026-12-12):** the IPC 2026 numeric results go into the paper. What the Introduction needs is said there; the rest is bulleted in the later sections.
- **In `paper/main.tex` (branch `paper/ipc26-bullets`):** a new section "A Second Benchmark: the IPC 2026 Numeric Track" (`sec:ipc26`) after PlanBench, with outline bullets and Table `tab:ipc26` (rows generated from the tables of `NUMBERS.md`, not typed), and pointer bullets in the Introduction, Tasks and Test Items, Models, The Three Arms, Grading and Statistics, RQ1, RQ3, Token Consumption, Discussion, Scope of the Claims and Conclusion. Every added bullet is marked "(IPC 2026, 2026-12-12)". Nothing was removed and no note macro was touched. The paper compiles (latexmk, 31 pages in outline form).
- **Left to Omer, as comments in the tex:** the title and place of the new section; a citation for the IPC 2026 numeric track (no entry in `refs.bib`); whether the analysis code and the rows are published.
- **Limits stated in Scope of the Claims:** set `2048` carries a solution comment and Haiku's registered verdict rests in part on it; the open models were added after the frontier result was seen and two interim looks were taken; one trial per instance; the open models' window and cap; the memory cap; which items are post hoc. Gemini is not mentioned (not run on this benchmark).
- **Two older bullets now hold for the main benchmark only** ("the planner is not the bottleneck on these problems"; "a pipeline ... is right on every item here"): on IPC 2026 the planner alone solves 99 of 260. A Discussion bullet says so; the older bullets were not edited.
- **Working method since 2026-12-11 (Omer: "you write a bullet or sequence of bullets into a paragraph and i revise"):** the session drafts each paragraph from the outline bullets in a shared working doc, one section at a time, and Omer revises; a section is brought into `main.tex` when he says it is done. The Introduction is in work there and already carries the IPC 2026 sentences (reference point, benchmarks, plan generation, RQ3). It is not in the tex yet.
- **Figure for the hosted runs (`fig:hosted-by-task`), not decided for the tex:** Omer found the current plot hard to read. Drafts made on 2026-12-11 and 2026-12-12: part A, the share of right answers per arm; part B, a grid of the change in percentage points coloured by the test outcome. Omer: "use both a and b for now". The generator is not changed yet.
- **Overleaf:** the newest Overleaf commit (2026-12-11, "Update on Overleaf", Omer) changes no file, so the texts agree, but the sync guard reads its message and will stop the automatic push after a merge.

## 2026-12-12 — The Introduction enters `main.tex` as paragraphs; its findings are one paragraph (Omer: "accepted. do it. push to overleaf")

- **Decided (Omer, 2026-12-12):** the Introduction answers the three questions briefly. Of the seven detailed contribution paragraphs he said "it seems like the analysis itself rather then introduction". One paragraph of findings replaces them. The seven are kept in the working doc as first drafts for the Results (RQ1, RQ2, RQ3, Token Consumption).
- **Decided (Omer, 2026-12-12):** "do not reference the cluster ... any plot and figure should correspond the updated sweeps from the hosted models and frontier models". The pointers to `fig:rq1-verdicts`, `fig:rq1-solve` and `fig:rq1-simulate` were taken out of the drafts. All three are figures of the three local models. Not decided: whether the sentences on the local models and those three figures stay in the paper.
- **In `paper/main.tex` (branch `paper/intro-paragraphs`):** six paragraphs replace the Introduction's bullets. Omer's five notes stand next to the text. The optional schematic is still a bullet. The IPC 2026 citation is a `\todo`. The paper compiles with no error and no undefined reference.
- **Figures of the findings paragraph, each as in `NUMBERS.md`:** at least 94.8% for the five hosted Qwen models with tools on the three checking tasks; 98.0–99.7% valid plans for the frontier models without tools; 13–22 points for three of the six open-weight models (+13.0, +16.7, +22.3, each holding after Holm); no gain established for GPT, Sonnet or Haiku on IPC 2026 in either tool arm; 2.1–9.7 times the tokens for the four frontier models.
- **Dropped from the Introduction with the detail:** the statement that one added sentence moves the calling. Its evidence there was Gemma-26B, a cluster model.
- **Paragraph 6.3 before the cut:** the IPC 2026 sentence "none of the three delivers more: 238, 159 and 108" held for the plain wording only (GPT delivers 242 with the steered wording). The draft now says "no gain is established for any of the three". Carry this wording into the Results.

## 2026-12-12 — The paper does not discuss the cluster runs; their three figures are out (Omer)

- **Decided (Omer, 2026-12-12):** "once we discarded the cluster runs we should not discuss them. If anything is worth discussing it should be in its own section or another paper that extends it. Discard the sentences for now." On the three cluster figures: "no reason they should stay".
- **Done in `paper/main.tex` (branch `paper/intro-paragraphs`):** the Introduction's sentence on the three local models is removed; Figures `fig:rq1-verdicts`, `fig:rq1-solve` and `fig:rq1-simulate` are removed, with a comment where each stood; one bullet that pointed to `fig:rq1-simulate` now points to its table only. The paper compiles. The PDF files stay in `paper/figures/` (the bridge never deletes a file on Overleaf).
- **Done in the working doc:** the same sentence is out of "Paper so far"; the local-model sentences are out of the Results drafts (checking, plan generation, simulation, RQ2, RQ3); the three figures are out of the Figures tab.
- **Dropped with them:** the statement that one added sentence moves the calling (Gemma-26B). No hosted run tests it under a registration; on IPC 2026 the steered arm is descriptive only.
- **Not done, Omer's call:** the subsection "Local Models" of the Results, with its six tables (`tab:rq1-verdicts`, `tab:rq1-matched`, `tab:rq1-solve`, `tab:rq1-simulate`, `tab:rq2-choice`, `tab:rq3-lost`), and the bullets on the local models in Experimental Setup, Discussion, Scope of the Claims and Conclusion are still in the tex as bullets. It is a section of its own, which his words allow; whether it stays, moves to the supplement or leaves is not decided.

## 2026-12-12 — The local models are out of `main.tex` entirely (Omer: "You may merge to main the current version after removing the local models")

- **Removed from `paper/main.tex`:** the subsection "Local Models: Smaller Models, a Steered Prompt, Problem Size" with its six tables (`tab:rq1-verdicts`, `tab:rq1-matched`, `tab:rq1-solve`, `tab:rq1-simulate`, `tab:rq2-choice`, `tab:rq3-lost`); the local-model bullets in Models, The Three Arms, Grading and Statistics, RQ1, RQ2, RQ3 and Scope of the Claims; the clause on our cluster in the caption of `tab:hosted-open`. A comment marks where the subsection stood. As it stood: `git show 6c32c63:paper/main.tex`.
- **Reworded, because the support was a local model:** Discussion, "the order is the same in all three blocks" is now "in both blocks, frontier and open-weight"; Discussion, the clause "one sentence decides whether it is called" is removed (its evidence was Gemma-26B); the IPC 2026 arms bullet now defines the steered wording, since the bullet that defined it is gone.
- **Kept, and to be looked at by Omer:** the answer key's check against VAL (1,731 of 1,732 plans) used solve plans of the October run; the bullet now says "plans that models wrote in an earlier run". The subsection title "The Three Arms" stands, although the main benchmark now has two arms and only IPC 2026 has three. Omer's own note in Background ("our one-model pilot saw the same direction") refers to a cluster pilot and is left as his note.
- **Counts after the removal:** 17 sections (Abstract and Introduction written), 15 still bullets, 194 bullets. The paper compiles with no error and no undefined reference.
- **Not touched:** `paper/supplement_source.tex` (not synced), the figure PDFs under `paper/figures/`, the generators and the blocks of `NUMBERS.md`, which stay as the record of those runs.

## 2026-12-12 — Background is paragraphs; the schematic and a table of prompt examples enter the paper; what the system messages say (Omer: "lets complete the background version")

- **Background and Related Work (Omer, 2026-12-12: complete):** five paragraphs replace the bullets in `paper/main.tex` (branch `paper/background-schematic-prompts`). The notes went with the bullets. The sixth bullet, on the group's earlier study, is dropped: Omer and Yarin decided that the study is not mentioned ("his work was a draft of this one"). `benyamin2025copilot` is no longer cited in the paper.
- **Three references added to `refs.bib`, each checked against its publisher record:** Unified Planning (Micheli et al., SoftwareX 29, 2025, article 102012), T-Eval (Chen et al., ACL 2024, pages 9510 to 9529) and Tam et al. (EMNLP 2024 Industry Track, pages 1218 to 1236). The first two are entered as "and others" because the author lists were not checked name by name. Still missing: the IPC 2026 numeric track.
- **Schematic (Omer: "seems like a good idea"):** Figure `fig:schematic` in the Introduction, with one sentence that points to it. Drawn in TikZ and included as a PDF (`paper/figures/intro_schematic.pdf`, source `intro_schematic_src.tex` beside it), so `main.tex` loads no drawing package.
- **Prompt examples (Omer: "an example of the prompts for each task for each benchmark"):** Table `tab:prompts` in Tasks and Test Items, with pointer bullets in PlanBench and IPC 2026. Rows by `tools/reanalysis/prompt_examples_tex.py`, which reads each message from the code that built the requests and halts unless its sha256 equals the one in the runs' manifests. It fills a full page as it stands.
- **What the messages say, found while building the table (the runs' manifests, by hash):**
  - Main benchmark, tool arm: the system message is `WITH_TOOLS_SYSTEM_BY_TASK` (style `minimal`). It says that LLMs cannot reliably do the task from training alone and tells the model to use the available tool. The user message is the same in both arms (wordings v11 to v13).
  - Main benchmark, no tools: the validation tasks use `WITHOUT_TOOLS_SYSTEM_BY_TASK`; solve and simulate use the "format-stated" texts of `control_prompts.py`.
  - IPC 2026: the arm called steered (folder `_tools`) sends that same `minimal` system message; the arm called plain (folder `_tools-plain`) sends the role sentence alone (style `neutral`). So the main benchmark's tool arm corresponds to the steered arm of IPC 2026, and "plain" means two different things in the paper: on the main benchmark the plain user wordings, on IPC 2026 the bare system message.
  - The solve tool-arm message cites `arXiv:2509.12987`, the group's earlier study. The table prints it as "[citation]".
- **Correction of two statements made earlier today:** (1) the bullet written into `main.tex` this morning defined the steered wording of IPC 2026 as "one sentence that names the tool"; that was the local models' steered user wording, and it is wrong for IPC 2026. The bullet now says what the two system messages are. (2) In chat it was said that 45 (Qwen3.5-122B on IPC 2026) is "the wording the main benchmark uses"; it is the plain arm, and the arm that matches the main benchmark is the steered one (22). Both gains hold after Holm.
- **The Three Arms bullets** now state the arms by what was sent. Omer's call: the wording of RQ2 ("whether it calls is what varies") beside a system message that tells the model to use the tool, and one name for "plain".
- **Review by the gateway model (private skill `paper-review`):** run on the merged `main.tex` with high effort and a 64,000-token cap, streamed after a first attempt ended in HTTP 504. Output in `.local/reviews/` (git-ignored). Its points on the Introduction that are factual and agree with the data: "returns its output unchanged" does not hold for simulate (the trace must be converted); "state traces mostly are not" does not hold for the frontier models (27.1 to 50.0% lost); "gives the right verdict" is stated without "almost always"; IPC is abbreviated before it is spelled out. Proposed to Omer as suggestions in the working doc; nothing in the Introduction was changed.

## 2026-12-12 — RQ2 and the tool arm's system message (Omer: "the agent still have the mandate to ignore it")

- **Decided (Omer, 2026-12-12):** the system message of the tool arm tells the model to use the tool, and the model may still ignore it. Whether it calls stays the model's decision, so RQ2's claim ("whether it calls is what varies") stands as written. The plain arm of IPC 2026 gives no such instruction.
- **Evidence in the runs that the instruction is ignored:** under that message Gemini makes no call in 450 of 3,000 plan-validation trials, the two 35B models in 350 and 363, and on plan generation the frontier models make no call in 0 to 22 of 300 trials.
- **For the text:** each arm's system message is stated once in the Setup (Table `tab:prompts`). No qualifier is added where RQ2 is mentioned.

## 2026-12-12 — The review's points, checked by an advisor and approved by Omer; floats to the supplement; the term "PDDL planning tools"

- **Process:** the gateway model's review was checked point by point by a second model against `NUMBERS.md` and the tables (read-only, high effort, critical-thinking skill). Omer approved the resulting list item by item. Applied on branch `paper/background-schematic-prompts`.
- **Abstract (minor corrections; Omer: the IPC 2026 sentence goes in, "since its a completed trial"):** problem checking improves for two of the four frontier models and domain checking for one (after Holm: GPT and Haiku; Haiku); on PlanBench four of the six open-weight models almost never call the planner and the two that do call it improve in at least one of the two domains; IPC 2026 is named in the first and second paragraphs (48 to 92% without tools for three frontier models, no gain with tools); the sentence on the experiment that was not run (the interface converts the simulator's output and returns the trace itself) is removed from the abstract and stays in the Conclusion; "thinking tokens". The frontier sentence is split in two so that it has no "although" (Omer's worry about AI style).
- **Introduction:** "on the given PDDL and returns its result in the format of the answer" (a simulator's output has to be converted); IPC 2026 spelled out and cited at first use, with the reason the pipeline is no upper bound there (the planner solves 99 of 260, fewer than three frontier models deliver without tools); the benchmark is named "the five-task benchmark" (Omer: name each benchmark); "almost always gives the right verdict", with one sentence on Nemotron-3-Nano-30B; "Sonnet and Haiku leave room for a gain" on IPC 2026 (GPT delivers 238 of 260 without tools); "A verdict is almost always delivered and a plan usually is. A state trace often is not." (the frontier models lose 27.1 to 50.0% of right traces); "Most prior work"; the sentence "Open-weight models ... are much less reliable" is removed (Omer: "why not remove them then?"; it compared the two groups, and it does not hold on domain checking, GPT 76.4% against Qwen3.6-35B 77.5% without tools). Omer's five notes are removed on his word.
- **Term (Omer):** "PDDL planning tools", as in the prompts.
- **Background:** the sentence that no cited system leaves the planner decision to the model is replaced by a narrower one (the formalizer systems always run the planner; to our knowledge none of these studies measures how often a model calls a planning tool when the call is left to it, or how often a correct result fails to reach the answer). The abstracts of La Malfa et al. (arXiv:2512.09629v2) and Göbel et al. (arXiv:2603.06064) were read on 2026-12-12 and agree with it: in the first the planner is a fixed step after validation; in the second the agent has a step-wise simulator and Fast Downward is a baseline only. "we cross-checked the validator's plan verdicts with VAL" and "the validator's verdict defines our answer key" (VAL agrees on only 184 of 238 domain and problem files); "free to call" and "freely" are dropped.
- **IPC 2026 citation:** `bonassi2026ipc`, the competition's overview paper (Bonassi, Burigana, Espasa Arxer, Fabiano, Percassi, Scala; arXiv:2612.01395, 1 Dec 2026), read from its arXiv record.
- **Floats (Omer approved the advisor's split):** the body keeps the schematic, `tab:tasks`, `tab:frontier`, `tab:hosted-open`, `tab:lost-traces`, `tab:ipc26` and a three-row excerpt of the prompts (`tab:prompts`, plan generation). Moved to `paper/supplement_source.tex`, word for word: the full prompt table (`tab:prompts-full`), `fig:hosted-by-task`, the 50-row `tab:tokens`, `tab:pb-frontier`. The advisor measured the floats at about 5.3 pages before the move and the finished prose at 1.9.
- **The Arms (title changed from "The Three Arms"):** the tool arm of the five-task benchmark uses the steered system message; no arm without the instruction was run there or on PlanBench, and the two arms are enough (Omer). Scope of the Claims says that the plain arm exists on IPC 2026 only.
- **The Tools:** a bullet says that the tools accept text or a file path and that in these runs the model has the PDDL only as text, so its call carries the text. The external review's advice to "pass file handles" does not apply.
- **VAL bullet:** narrowed to the benchmark's own plans: all 1,000 plans of the plan-validation items get the same verdict from VAL. The 731 of 732 solve plans were written by cluster models and are no longer quoted.
- **The earlier study's arXiv identifier** in the plan-generation prompt stays printed as "[citation]"; the anonymous archive of prompts must mask it too (before-submission list).
- **Not changed, to raise with Omer:** "their output is correct whenever the input is well-formed PDDL" (Introduction, first paragraph) does not fit a planner that returns no plan on 161 IPC 2026 instances; `\ref` to a section prints nothing because the sections are unnumbered; the two notes of Omer above the abstract are still in the tex; the Background's fourth paragraph ends in a list of three.
- **For the Results, from the advisor (checked against the tables):** among trials with any call, the right tool was called in 100% of trials on the four tasks other than plan generation for nine models (Nemotron 94.5% and 91.7% on two of them); on plan generation GPT 97.7, Gemini 95.7, Haiku 83.1, Sonnet 98.3, the Qwen models 86.4 to 94.7, Nemotron 59.3. On the five-task benchmark at most 16.7% of trials have no call; the large variation in calling is on PlanBench and in the plain arm of IPC 2026. A third quantity is not yet explained in the outline: the right tool was called and did not return the right result.

## 2026-12-12 — The roster in the prose is narrowed; last leftovers of the review (Omer: "lets do the narrowing")

- **Decided (Omer, 2026-12-12; the direction Roni would take):** in the prose each finding is stated on the nine models that behave alike (the four frontier models and the five Qwen models), and Nemotron-3-Nano-30B is reported once, in one short passage. The tables keep all ten models, which are complete registered runs, and the abstract keeps its counts over six open-weight models.
- **Introduction, findings paragraph, rewritten to that rule:** "the five Qwen models are right in at least 94.8% of trials" (was "five of the six open-weight models"); "two of the five Qwen models gain 13.0 and 16.7 percentage points" on plan generation (Qwen3.6-27B and Qwen3.5-122B, each holding after Holm; was "three of the six ... 13 to 22", which counted Nemotron's +22.3); one passage on Nemotron near the end.
- **Accepted (Omer):** the arXiv identifier in the prompt stays printed as "[citation]", and the anonymous archive masks it too (added to the before-submission list); the VAL check stays, narrowed to the 1,000 plans of the plan-validation items.
- **Leftovers resolved:** the first paragraph now says what correct means for each tool ("a plan that a planner returns is valid, and the results of a validator and a simulator are correct"), since a planner returns no plan on 161 IPC 2026 instances; the four "Section" references that printed nothing (the sections are unnumbered) now name the section; the Background's fourth paragraph no longer ends in a list of three.
- **The experiment that was not run** (asked by Omer): the interface converts the simulator's output into the notation of the answer and returns the trace itself, so that the model does not rewrite it. It came from Omer's abstract of 2026-12-06 and the review of 2026-12-10 and is a bullet of the Conclusion.
- **Still in the tex, Omer's:** his two notes above the abstract (the cap analysis; a sequence of tasks).

## 2026-12-12 — The sequence of tasks is dropped; the cap analysis goes ahead beside the writing (Omer)

- **Decided (Omer, 2026-12-12):** "i dont see us doing the sequence of tasks. i think its too complex and there is no time." His note on it is removed from `paper/main.tex`.
- **Decided (Omer, 2026-12-12):** the cap analysis (how the right answers change with the output-token cap) can run while the paper is written, in a separate session, and is discussed if it finds something meaningful. It is a recount of stored answers of the hosted runs, post hoc, with no new run. His note on it stays in the tex until the analysis is read.
- **Asked, not decided:** the cost of the experiment in which the simulator's output arrives in the notation of the answer. Estimate given in chat from the runs' spend records: the plan-simulation tool arm (300 trials) cost about 39 dollars for GPT, 53 for Gemini, 51 for Sonnet and 3 for Haiku on 2026-12-02; the hosted open-weight models are not priced.

## 2026-12-12 — The abstract is rewritten as one paragraph (Omer: "Push the abstract to main")

- **Why:** Omer asked whether the abstract sounds too technical. It opened with the setup, did not state the main claim, and listed about a dozen counts in three paragraphs. A first sketch was still "a dense results summery" in his words; he chose the version with one measured figure, the plan-simulation one.
- **Checked** by a second model against the tables and `NUMBERS.md`, sentence by sentence, and again by the session. Changes it asked for: counts in words in place of "most" and "some"; "plan generation from PDDL", because Haiku gains on PlanBench Mystery (+3.7 after Holm); a plan-validation result; the PlanBench calling result as the evidence for "calls"; the reason for the plan-simulation result kept (Omer's own sentence); the token sentence narrowed to what holds in all 50 cells ("uses more tokens on every one of the five tasks").
- **The text** is in `paper/main.tex`, with a comment under it listing the figure behind each statement. About 230 words, one paragraph.
- **Submission system (Omer):** reviewers do not mind a rephrasing with the same content; they are alerted by every edit of the abstract field, so he edits it there once, before the submission. Do not suggest repeated edits there.
- **The minor-change rule** of ICAPS was not read by the session or the advisor; Omer's judgement is that a rephrasing with the same underlying content is fine.

## 2026-12-12 — The output-cap curve of the hosted runs is computed (post hoc; for Omer to decide)

- **What was done:** `tools/reanalysis/hosted_cap_curve.py` recounts the right answers of the ten hosted runs of the five-task benchmark, and of their PlanBench runs, under a ladder of output caps (1,024 to 16,384 tokens per response, and as run), with the definition and the functions of the two older cap recounts. Stored answers only; no run, no call. The script halts unless its counts equal the frozen analyses and the older `NUMBERS.md` tables; they do (100 cells, 40 frontier cells, 40 PlanBench cells). Figures: `NUMBERS.md`, block "Output-cap curve of the hosted runs". Draft figure for plan generation: `results/paper-drafts-20261212/cap_curve_solve_draft.png` (local; shown to Omer; in no tex).
- **Bottom line:** from a cap of 4,096 up to the run, no comparison of tools against no tools reverses. The reading of the interval is the same in 39 of 50 model and task pairs; in 9 of the other 11 a smaller cap moves the difference toward the tools (Gemini on four tasks, plan generation for three Qwen models, plan simulation for the two 35B models), in one away from them (Haiku, problem validation) and one changes at a single rung (Haiku, plan validation).
- **Without tools,** the models that think or write at length lose right answers as the cap shrinks (plan generation, of 300: Gemini 299 as run, 208 under 4,096; the five Qwen models 205 to 259 as run, 139 to 191 under 4,096). GPT loses none down to 1,024 off plan simulation.
- **With tools,** the right answers hold under 4,096 and are lost under 2,048 and 1,024, because the model writes the PDDL text into its call: the largest response of a tool-arm trial is the call (median 649 to 2,105 output tokens off plan simulation). Under 1,024 the unaided arm is ahead in 14 of 50 pairs. So the tools do not remove the need for an output budget; they move it into the call.
- **Plan simulation, frontier models:** both arms lose alike under a smaller cap, because the trace is still written in the answer.
- **Wording rules:** "recounted under a cap of", never "at a cap of"; no pooling or ranking; the frontier and the hosted open groups are not compared; not a test.
- **Open, Omer's:** whether any of it enters the paper (a sentence in Token Consumption and one in Scope of the Claims were recommended in chat), and whether the figure is wanted. His note in the tex stays until he decides.

## 2026-12-12 — The output-cap curve is merged and referred to in the written paragraphs (Omer: "i want to merge it. and refer to it in the paragraphs we alread wrote")

- **Merged:** PR 180 (`tools/reanalysis/hosted_cap_curve.py`, the block "Output-cap curve of the hosted runs" in `NUMBERS.md`). Before the merge the script was run again on the stored results: all four checks passed (100 cells against the token table, 40 frontier cells, 50 differences against the frozen analyses, 40 PlanBench cells), and the quoted figures were reproduced (Gemini, plan generation without tools, 299 as run, 254, 208 and 111 under 6,144, 4,096 and 2,048).
- **In `paper/main.tex` (branch `paper/cap-curve-refs`):** Background, second paragraph: "and we also recount our results under smaller limits". Introduction, findings paragraph: the recount is named as an analysis made after the runs; without tools the models that think or write at length lose right answers as the limit shrinks; down to 4,096 tokens no comparison of tools against no tools reverses. Outline bullets with the figures in Token Consumption and one clause in Scope of the Claims, for when those sections are written.
- **Omer's note above the abstract** (the cap analysis) is removed: the analysis is done.
- **The abstract is not changed:** Omer edits it once before the submission.
- **Wording that binds:** "recounted under", never "at a cap of"; post hoc; no comparison of the frontier group with the open-weight group; the draft figure is in no tex.


## 2026-12-12 — The roster stays at ten models (Omer: "Keep all ten"); Experimental Setup drafted in the working doc

- **Asked by Omer before RQ1 is written:** whether to narrow the roster further, in the prose or in the body's tables and figures, so that no change is needed after the Results are paragraphs.
- **Checked by a second model against `NUMBERS.md` (read-only):** only Qwen3.6-35B shows nothing of its own (same direction and Holm outcome as Qwen3.5-35B on all five tasks and both PlanBench domains). Every other model carries a finding or is one of two models behind a finding. Moving Qwen3.6-35B to the supplement frees about 0.1 page and needs edits to the submitted abstract and the Introduction ("the five Qwen models are right in at least 94.8%" becomes 95.3). Keeping only the six models run on all three benchmarks frees about 0.45 page, makes five abstract sentences wrong and removes Nemotron-3-Nano-30B, the one model whose tool arm is lower on checking.
- **Decided (Omer):** all ten models stay in the body's tables and in the abstract. The prose rule of this morning stands: findings on nine models, Nemotron-3-Nano-30B once. If space is needed, it comes from table columns or from moving a whole table.
- **Experimental Setup:** ten first-draft paragraphs are in the working doc (tab "Experimental Setup"), checked by a second model; paragraphs 1 to 3 are approved by Omer, 4 and 5 revised after his comments, 6 to 10 await his read. Not in `main.tex` yet.
- **Decisions on the Setup (Omer):** one date range for all runs ("between 2 and 12 December 2026"; exact dates do not matter); the count of 101 different valid plans goes to the supplement and the body says that a problem's valid plan is shown five times; the planner's times (all 100 problems in under 23 seconds, 99 of 260 IPC 2026 instances within 120 seconds) are the anchor for "harder" where IPC 2026 is introduced.
- **Confirmed from the manifests:** the answer cap is 8,192 tokens on plan generation and 6,144 on the other tasks for both groups (the frontier cap counts the visible answer); on IPC 2026 the frontier answer cap is 49,152; the validator release is 0.1.5; every with-tools trial of every corpus offered all seven tools. The bullet "each at its single-task settings" in Models is wrong for the frontier cap on IPC 2026 and is corrected when the section goes into the tex.

## 2026-12-12 — Experimental Setup into the tex; RQ1 as a first draft (Omer: "push all to main tex")

- **In `paper/main.tex` (branch `paper/setup-rq1`):** the five subsections of Experimental Setup are paragraphs, as revised with Omer in the working doc. RQ1 is seven first-draft paragraphs under an `\omer{}` note that says he has not written or revised them; it is not marked done. The bullets as they stood: `git show 98b82e5:paper/main.tex`.
- **Captions:** "wordings" is now "versions of the prompt" in the captions of Tables prompts, frontier and hosted-open (Omer). The two result captions also said "plain wordings" for the tool arm, which is the steered one.
- **Omer's comments on the Setup, as decided:** no dates in the body (the supplement gives them); the sentence on the host's build and precision goes to Scope of the Claims; "anonymous archive" is "supplementary material"; the analysis is explained step by step in plain words, with the reason before the method, and the method names (Wald, the sign-flip test) left to the supplement; the `total-cost` gap is told with its concrete case. The Setup is long on purpose: Omer and his advisors decide later what is shortened.
- **Validator release:** the runs used 0.1.5 (every manifest, tool-suite commit `5e4f9c0`); `main` of the tool suite has required 0.1.6 since 2026-11-09. 0.1.5 rejects a plan that writes a capitalised name on satellite and pogo_stick; 0.1.6 accepts it. Not measured on the hosted runs. Omer: no recount, it does not change a conclusion. The paper states 0.1.5; one line for the supplement.
- **RQ1 draft:** written by a subagent to the plan Omer approved, every number checked against `NUMBERS.md`. Three bullets disagreed and the text follows `NUMBERS.md`: GPT delivers 242 of 260 on IPC 2026 with the steered arm against 238 without tools (the bullet said none delivers more); "mostly a valid file called invalid" holds on problem checking for GPT and Gemini only; Nemotron "often" keeps calling until the turn limit.
- **Corrected against the first draft of the Setup by a second model:** the frontier answer cap on IPC 2026 is 49,152 tokens; an open-weight trial also ends with no answer when the window has no room (156 to 176 of 4,560 trials for the Qwen models); failed requests were sent again; under the `total-cost` check no interval lies above zero (Gemini's point difference is positive).

## 2026-12-12 — Results state established findings plainly (Omer)

- **Rule:** the Setup says once that a difference counts as established only after Holm's correction. In the Results the correction is named only where it disagrees with the interval (in RQ1: three frontier differences on the checking tasks, and Nemotron-3-Nano-30B on problem checking and plan simulation).
- **Applied to the RQ1 draft** (`paper/main.tex`, branch `paper/rq1-plain-findings`). Omer has approved RQ1 paragraphs 1 to 3 in the working doc; paragraphs 4 to 7 are still a first draft, and the `\omer{}` note above the subsection now says so.
- **Tasks and Test Items:** the bootstrap is no longer named before Grading and Statistics explains it ("Our intervals are computed over the 20 domains").
- **The same rule holds for RQ2 and the later sections.**

## 2026-12-12 — RQ1 approved and in the tex; rules for the Results (Omer)

- **RQ1 is done.** Omer approved its paragraphs one by one in the working doc. It is eight paragraphs in `paper/main.tex`, and his note at the top of the subsection is removed.
- **Plan generation is two paragraphs (Omer):** the five-task benchmark, then IPC 2026 with its counts (238, 175 and 126 of 260 without tools; the planner solves 99; Haiku 108 and 97 with tools, with the caveat on set `2048`; Qwen3.5-122B 5, 45 and 22).
- **Nemotron's paragraph is short (Omer):** its numbers are in the table. "0% success" holds on plan generation and plan simulation only.
- **Grading and Statistics:** the sentence that the two tool arms are not tested against each other is removed (Omer). The paragraph states that each tool arm is tested against the arm without tools.
- **No figure of the error directions in the body (Omer agreed):** a figure for the supplement is noted in the handoff.
- **Post hoc, not in the paper and not in `NUMBERS.md`:** steered against plain on IPC 2026, paired by instance. No difference is established for five models; Qwen3.5-122B delivers 45 (plain) against 22 (steered), -8.9 points [-12.6, -5.1]. In 20 of the 25 instances that only the plain arm delivers, the planner had returned a valid plan in the steered arm; the model went on to call the three validators and 16 of the 20 ended with no room in the window. Omer has not decided whether it gets a sentence. Figures and a draft sentence: `handoff_paper_paragraphs.md`.
- **RQ2:** a paragraph plan was given to Omer and waits for his approval (copied in the handoff).

## 2026-12-12 — RQ2 plan approved; no sentence on Qwen3.5-122B (Omer)

- **RQ2:** Omer approved the five-paragraph plan (Nemotron-3-Nano-30B in the table only; the cases where the right tool was called and returned no right result are left to the supplement as not determined).
- **IPC 2026, steered against plain:** no sentence in the paper (Omer). The post hoc check stays out of the paper and out of `NUMBERS.md`.

## 2026-12-13 — RQ2 revised after a review, approved, and in the tex (Omer)

- **A review of the RQ2 draft** (received by Omer) raised four points; each was checked against the trial logs and the registered per-trial grades before any text changed.
- **Plan generation, the misses:** two kinds. The numeric planner called on a classical domain, which returned a valid plan each time (this is why "tool right" exceeds "called" on solve for seven models). No planner called, only the plan validator or the tool that saves a plan (37 of Haiku's 47 misses; all misses of the two 35B models).
- **Trials with no call:** almost no cost for the frontier models (Gemini 449 of 450 right on plan validation); a cost on plan generation for the two 35B models (13 of 40 and 13 of 50 valid plans).
- **Extra calls:** counted as "called" minus "alone"; the added tools are named; "an extra call is no error" is qualified for the Qwen models (more wrong answers in the trials with an extra call, most stopped for length; descriptive, the trials are not a random set).
- **The other benchmarks:** "varies in the same way" was wrong and is replaced by the counts (three Qwen models 3, 2 and 0 of 1,200 on PlanBench; GPT 17 of 260 with the plain message on IPC 2026). One sentence says the five-task shares were measured with a message that asks for the call.
- **Decided by Omer:** a pointer sentence for Nemotron-3-Nano-30B in RQ2, no figure; the models told apart by short lists with bold labels; the cost of an extra call as its own paragraph that opens with the claim, no headline; changes to a draft are laid as suggestions in the doc first.
- **Records:** the post hoc counts are in `NUMBERS.md` (block "Hosted runs, RQ2: the classes of tool choice, by what was called and by grade"), generated by `tools/reanalysis/hosted_rq2_classes.py`.

## 2026-12-13 — The paper is kept in two files (Omer)

- **`paper/main.tex`** is the paper. Its finished sections carry no comments, no TODO marks and no note macros: the title, the abstract, and the Introduction to RQ2 on this date. The earlier abstract, which stood there only to carry Roni's notes, is out of this file.
- **`paper/main_with_notes.tex`** is a copy of `main.tex` as it stood, with every comment, TODO mark and note of Omer and his colleagues kept.
- **From now on** a finished section goes into both: clean into `main.tex`, with its comments into `main_with_notes.tex`.
- **Not changed:** the planning block before the abstract and the sections still in bullets keep their comments in `main.tex`.
- **Overleaf:** both files are synced, and Overleaf compiles `main.tex`.
- **Check:** with comments ignored, the two sources differ only by the earlier abstract; `tests/test_paper_copies.py` keeps that true.

## 2026-12-13 — No separate sections for PlanBench and IPC 2026 (Omer)

- **Decided by Omer:** each RQ section states what all three benchmarks say about its question; PlanBench and IPC 2026 get no section of their own, so nothing is stated twice.
- **Where the content goes:** benefit to RQ1, calling to RQ2, plans lost after a valid tool result to RQ3, tokens to Token Consumption, design to the Setup, caveats to Scope of the Claims, the "reading" bullets to the Discussion. The IPC 2026 table stays in the body and the PlanBench table in the supplement.
- **Approved text is touched only through suggestions:** laid in the working doc for the Setup, RQ1 and RQ2; nothing is in `main.tex` until Omer accepts them.
- **Accepted by Omer the same day and brought into both tex files:** the PlanBench paragraph and the sentence on its analysis in the Setup, the PlanBench paragraph in RQ1, two calling figures and the table pointers in RQ2.
- **Layout:** RQ2 was printed in a stretched first column on Overleaf. Cause: after the `\clearpage` of `\outlineflush`, LaTeX kept a reduced height for the first column. The macro now resets it.
- **Later the same day (2026-12-13), on Omer's word:** the two sections are removed from `paper/main.tex`. Their bullets are kept, and still printed, in `paper/main_with_notes.tex`, between `% BEGIN NOTES-ONLY` and `% END NOTES-ONLY` comment lines, which `tests/test_paper_copies.py` drops before it compares the two files. Table `tab:ipc26` stays in both files at the same place, so the table numbers do not change.

## 2026-12-13 — RQ3 approved; how numbers are laid out in the prose (Omer)

- **RQ3** was drafted directly on Omer's request (no separate plan step), revised through his comments, and approved. Five paragraphs: the question and the measure; verdicts, plans and sequences of states; how the lost sequences ended; what the answers hold; long plans on IPC 2026.
- **His comments on the draft:** "lose x%" read like an overall score, so each share now states its base first; lists of numbers "in respective order" and two ranges in one sentence had to be read twice.
- **x ± delta across models is not used** (advised against: it reads as an error bar and pools models; Omer chose a pointer to the table).
- **An independent reader swept the abstract to RQ2** and ranked what cost it effort: respective-order lists, count pairs with different denominators, stacked ranges, unit switches. Its rewrites, with adjustments, were laid as suggestions and accepted by Omer for RQ1, RQ2 and RQ3.
- **Numbers that left the prose and stay in the tables:** the Qwen models' 38.1 to 94.8% without tools over the three checking tasks; the with-tools ranges on plan simulation; the figures of Gemini and Sonnet among the three differences that are not established; the per-model counts of RQ3 paragraphs 3 to 5.
- **Condition set by Omer:** the lists stay only if a reviewer's reading finds them not "too structured" for ICAPS and he agrees after seeing the PDF.
- **Noted by the reader, not checked yet:** GPT's error counts on problem checking add to 67 while 88.7% implies 68 wrong answers.

## 2026-12-13 — The lists in RQ1 to RQ3 become prose (Omer)

- **Why:** Omer's condition for the bulleted lists was a reviewer's reading and the PDF. A second reading counted 19 bulleted lists in RQ1 to RQ3 (5 nested, 56 items, each with a bold label), with 60% of the words of RQ2 and 55% of RQ3 inside list items. Nine comparable papers were read for how they report results, three of them confirmed ICAPS main-track papers (Oswald et al. 2024, Huang et al. 2025, Stein et al. 2025): all nine give the pattern in prose with a few anchor numbers and leave the grid to tables; one of nine has a list in its Results (two caveat bullets); five of nine use bold run-in paragraph headings. The counts for those papers come from their arXiv HTML versions and are approximate.
- **Decided by Omer:** he accepted 15 suggestions in the working doc (RQ1 2, RQ2 8, RQ3 5), approved the before-and-after pages of the compiled PDF, and said to merge. No bulleted list is left in RQ1 to RQ3. Run-in bold headings stay in RQ3 (Verdicts, Plans, Sequences of states) and in RQ2 (PlanBench, IPC 2026).
- **Numbers that left the prose and stay in the tables:** RQ1, the three PlanBench drops of the models that do not call (now "4.3 to 7.0 percentage points"; the PlanBench table of the supplement is where the three values belong); RQ2, the two single trials on plan validation that called only another tool, the frontier models' per-model counts of extra calls on plan generation, and Gemini's note on the 85.0% in the column "alone"; RQ3, the per-model counts of lost plans that end with no room, and the cells of Table `tab:lost-traces`.
- **Numbers that left the prose and are in no table of the paper:** RQ1, eight of the sixteen verdict-error counts of the frontier models (they need a supplement table; RQ1 now says the supplement gives the counts for all nine models); RQ2, the wrong-answer counts with and without an extra call for Qwen3.5-35B, Qwen3.5-397B and Qwen3.6-27B (now "15 to 22" and "at most 1"); RQ3, from the reading of all 300 answers, the "ends early" counts and the Qwen models' 150 to 194 answers with no readable sequence. All are in `NUMBERS.md`.
- **Sentences added:** RQ2, Qwen3.5-397B calls a tool in all but 2 trials (the gap noted in the handoff); RQ2, most of the trials with no call are on two tasks (1,330 on plan validation and plan generation against 108 elsewhere, `NUMBERS.md`, the "no call" rows of the classes of tool choice); RQ2, for Qwen3.6-35B the wrong answers with and without an extra call are close (28 of 160 against 9 of 72), and the comparison is descriptive because the trials with an extra call may be the longer problems; RQ3, the cap on the answer also applies without tools (Sonnet 102 answers over the cap without tools, 72 with; the other three models show the same direction: GPT 66 and 50, Gemini 80 and 62, Haiku 92 and 61).
- **Sentence removed as a repeat of a caption:** RQ2, why the tables count more trials with a right tool result than trials that called the task's tool on plan generation (the caption of Table `tab:frontier` says it).
- **Reworded:** RQ1, the PlanBench drops of the three models that do not call are said to "come with the offer of the tools, because the planner was almost never called".
- **Not changed, raised with Omer:** the order of RQ2 (the PlanBench and IPC 2026 calling results are its strongest and come last); the IPC 2026 paragraph of RQ2 gives the plain-message calling count for GPT only; GPT's error counts on problem checking add to 67 while 88.7% implies 68.
- **Layout:** on the RQ2 page the second column is stretched between paragraphs (LaTeX reports an underfull column), because RQ2 now ends just above the foot of the page and the RQ3 heading moves to the next page. It will change when the next sections are written and `\outlineflush` is emptied.

## 2026-12-13 — Six open points after the lists became prose (Omer)

- **Supplement table (decided: add it).** `paper/supplement_source.tex` now holds Table `tab:verdict-errors`: for each of the ten models and both arms, on domain checking, problem checking and plan validation, the valid inputs rejected, the invalid inputs accepted and the answers with no verdict. Rows by `tools/reanalysis/hosted_verdict_errors_tex.py` from the two verdict-error tables of `NUMBERS.md`, which are copies of the frozen outputs. The sentence of RQ1 that points to the supplement now has its table.
- **Layout of the RQ2 page (decided: leave until the layout is final).** After the reorder below, LaTeX no longer reports the stretched column on that page in `main.tex`.
- **Doc tab "Results: RQ3" (decided: match the tex).** Verdicts, Plans and Sequences of states are three paragraphs there too.
- **Order of RQ2 (decided: move up).** The paragraphs on PlanBench and IPC 2026, with their lead sentence and the sentence on what the five-task shares show, now follow the paragraph on what a trial with no call costs, and the paragraphs on extra calls come after them. No word of those paragraphs changed in the move.
- **IPC 2026, planner calls of all six models (decided: count them).** Post hoc count over the stored rows (`tools/reanalysis/ipc26_planner_calls.py`; `NUMBERS.md`, generated block `IPC26-PLANNER-CALLS`). Trials of 260 that called a planner, plain and steered message: GPT 17 and 260; Sonnet 207 and 257; Haiku 216 and 246; Qwen3.5-397B 173 and 179; Qwen3.5-122B 260 and 241; Qwen3.5-35B 166 and 234. The script reproduces GPT's 17 and 260 and the registered counts of valid planner plans of Table `tab:ipc26`. The paragraph gains three sentences: the other five models call a planner in most trials with either message; each calls in at least 166 of the 260 trials when the message does not ask for the tool and in at least 179 when it does; the supplement gives the counts (Table `tab:ipc26-calls`). The sentences are a suggestion card in the doc for Omer.
- **GPT, 67 against 68 on problem checking (decided: leave the text).** The frozen table has the missing trial: 64 valid problems rejected, 3 invalid accepted, and 1 answer with no verdict on an invalid problem. No number was wrong. Table `tab:verdict-errors` has a "no verdict" column.
- **Reading of the new count:** steering changes whether GPT calls a planner on IPC 2026 and changes it much less for the other five. Qwen3.5-35B moves the most among them (166 to 234), and Qwen3.5-122B calls less often with the steered message (260 to 241).

## 2026-12-13 — First drafts of the four sections left, for one sweep (Omer)

- **Asked by Omer:** draft the sections that are still bullets in the working doc, under the preferences and rules of the finished sections, so that he can go over them at once.
- **Where:** tab "Drafts: Token Consumption to Conclusion" of the working doc. Token Consumption (six paragraphs), Discussion (five), Scope of the Claims (four), Conclusion (two). Not in the tex.
- **Form:** no bulleted lists; a paragraph opens with its claim, gives the pattern with one anchor number, names the exceptions and points to the table; findings on nine models, with no sentence on Nemotron-3-Nano-30B in these sections (raised with Omer in the tab's notes).
- **Counts derived for the nine models, from the 50-cell counts of `NUMBERS.md` with Nemotron's five cells taken out:** generated tokens fewer with tools in 17 of 45 pairs, more in 17, no difference in 11; at an output token priced five times an input token, a trial with tools costs more in 38 of 45 pairs, no difference in six, less in one.
- **Sent to the supplement by the drafts:** the IPC 2026 counts without the set whose files carry a solution (three numbers per model in respective order break the number rule); the ladder of output limits; the time per trial.
- **Left out on the standing rules:** the renamed-domain runs of earlier models and "a single sentence decides whether it is called" (both rest on local models).

## 2026-12-13 — Token Consumption approved and in the tex (Omer)

- **Omer:** "Token consumption is well written, no comments." The six paragraphs of the working doc go into `paper/main.tex` and `paper/main_with_notes.tex` word for word (branch `paper/token-consumption`).
- **What the section holds:** what is counted; more tokens with tools for every model on every task (1.97 to 9.65 times for the nine models; the input 6.7 to 26.8 times); thinking and generated tokens; an example price of five to one; the recount under smaller limits on the output; IPC 2026 and PlanBench.
- **The note on the output cap** that stood under the bullets is folded into the fifth paragraph. Its other items (the median thinking tokens on Mystery Blocksworld, the time per trial, the full ladder of limits) go to the supplement.
- **For the supplement, still to add:** a table of the recount under every limit. The supplement source has the token table and the 4,096 figures only.
- **Pages:** `main.tex` compiles to 15 pages with the forced page breaks (16 before).

## 2026-12-13 — The supplement table that Token Consumption points to (Omer)

- **Asked by Omer:** add the missing table. The fifth paragraph of Token Consumption says "the supplement gives the recount for every limit", and the supplement source had the 4,096 figures only.
- **Added to `paper/supplement_source.tex`:** Table `tab:cap-frontier` (four frontier models, five tasks), Table `tab:cap-open` (six open-weight models, five tasks) and Table `tab:cap-planbench` (ten models, two domains). Each cell is "no tools / tools", for the limits 1,024, 2,048, 4,096, 6,144, 8,192 and 16,384 output tokens per response and as run.
- **Rows:** by `tools/reanalysis/hosted_cap_curve_tex.py` from tables 1 and 4 of the block "Output-cap curve of the hosted runs" of `NUMBERS.md`. Nothing is counted again. The script halts unless the counts that the section states (Gemini 299 and 208, 299 and 295; GPT 299; Mystery Blocksworld 598, 300 and 585) are the ones in the tables.
- **Page count asked the same day:** with Discussion, Scope of the Claims and Conclusion set as the drafted prose, the note macros off and no forced page break, `main.tex` compiles to 14 pages: 12 before the references (the text ends on page 10, Tables 4 to 6 fill pages 11 and 12) and 2 of references. The limit is 8 pages before the references.

## 2026-12-13 — Discussion, Scope of the Claims and Conclusion are in the tex (Omer)

- **Omer:** "Discussion is approved", and then "sync all the sections, I'll revise them afterwards". All three go into `paper/main.tex` and `paper/main_with_notes.tex` word for word from the working doc (branch `paper/discussion-scope-conclusion`).
- **State of each:** Discussion, five paragraphs, approved. Scope of the Claims, four paragraphs, and Conclusion, two paragraphs, are first drafts and not approved paragraph by paragraph; Omer revises them in the tex. The header comments in `main_with_notes.tex` say which is which.
- **Every section of `main.tex` is now prose.** The bullets as they stood: `git show f325ffa:paper/main.tex`.
- **Raised with Omer and still his to decide:** no sentence on Nemotron-3-Nano-30B in these sections; the last sentence of the Conclusion (the bullet marked "optionally"); the IPC 2026 counts without the set that carries a solution are sent to the supplement.
- **Length:** in submission settings `main.tex` is 14 pages, 12 before the references (the limit is 8).

## 2026-12-13 — Three reviews of the full draft, and two recounts of simulate (Omer)

- **Asked by Omer:** combine two reviews of the full draft with a third, independent one, and settle one review and one revision plan. Result: `icaps_review_consolidated_2026-12-13.md`; the third review is `reference/icaps_review_third_2026-12-13.md`. All three score the draft -1 and none asks for a new run.
- **Five "table errors" of the two supplied reviews are misreadings of the PDF** (the Sonnet columns of Table 6, raw LaTeX, the Table 5 columns, signs in Table 3, two spellings). The third review recomputed every table against the prose and found no wrong figure.
- **Omer: "run the two recounts you recommend."** Done as `tools/reanalysis/hosted_simulate_recounts.py`, block "Hosted simulate, two recounts" of `NUMBERS.md` (pull request 196, branch `analysis/simulate-recounts`). Post hoc; the registered figures stand.
- **Recount 1, the rule on length waived:** no model has the tools ahead, and each frontier difference moves toward the arm without tools (GPT -5.3, Gemini +4.0, Haiku -3.0, Sonnet -16.3 [-28.0, -3.0]). The share of right simulator results that are lost falls from 27.1 to 50.0% to 14.7 to 40.1% for the frontier models.
- **Recount 2, the first state:** no frontier or Qwen answer changes a numeric value there. The answers leave numeric fluents out, or add `total-cost` on parking. The sentences of RQ3 and the Discussion that speak of values "converted wrongly" do not hold as written.
- **Found on the way:** the second of the three versions of the simulate prompt does not name the numeric part, and the omissions cluster there (all of GPT's and Gemini's). On the two versions that name it, Gemini's interval is above zero (+9.5 [+2.0, +21.0], a subset with no test). So "the tools help no model on plan simulation" holds as the registered statement and not under every reading.
- **Still Omer's to decide:** the wording of the corrected sentences, whether the prompt versions get a sentence in Scope of the Claims, and D1 to D6 of the consolidated review.

## 2026-12-13 — The simulate sentences after the recounts are approved and drafted (Omer)

- **Omer approved three changes** ("These are approved"): correct the two sentences on values "converted wrongly" (RQ3, Discussion); a sentence in Scope of the Claims on the version of the prompt; the figures without the rule on length beside the registered ones in RQ3. The wording is his; the text in the tex is a draft for him to revise.
- **In `paper/main.tex` and `paper/main_with_notes.tex`** (pull request 197, branch `paper/simulate-recount-sentences`): RQ3 gains a paragraph on the grade without the rule on length (lost shares 18.8, 14.7, 40.1 and 38.2%; the four differences; no test) and its paragraph on the states now says that no answer holds a wrong numeric value and that values are left out; the Discussion sentence follows; Scope of the Claims gains two sentences (the second version of the prompt; Gemini +9.5 [+2.0, +21.0] on the other two, a subset that was not tested).
- **One sentence goes beyond the three and is his to keep or strike:** "Answers without tools leave them out as well, so this loss does not come from the simulator's notation alone" (RQ3). It rests on the no-tools counts of the recount (GPT 12, Gemini 1, Haiku 50, Sonnet 22 answers that leave fluents out).
- **No table pointer was added.** The counts by model are in `NUMBERS.md` only; the supplement has no table for them yet.
- **Numbers:** block "Hosted simulate, two recounts" of `NUMBERS.md` (pull request 196, to be merged first).
- **The page count, measured the same evening:** 22.2 columns against 16.0; two routes are in section 0b of `icaps_review_consolidated_2026-12-13.md` and wait for Omer.

- **Later the same evening, Omer: "I accept the suggestions."** The sentence on answers without tools stays in RQ3, Scope of the Claims keeps both sentences, and no table pointer is added. Pull request 197 stands as drafted.

## 2026-12-13 — The 8-page text is built, Route B (Omer)

- **Omer: "yes, build it with route B."** Result: `paper/main_8page.tex`, a new file cut from `paper/main.tex` (pull request 198, branch `paper/eight-pages`, built on top of pull request 197). The long text in `main.tex` and `main_with_notes.tex` is not touched.
- **Length:** 10 pages, 8 of content and 2 of references; the reference list starts at the top of page 9. No slack: one more line of text moves content onto page 9. Preview: `results/paper-preview/main_8page_2026-12-13.pdf`.
- **Measured before the cut:** 22.2 columns (text 17.19, tables and figure 5.02) against a limit of 16.0; with the simulate sentences 22.4.
- **The compact table (`tab:rates`)** replaces Tables `tab:frontier` and `tab:hosted-open` in the body: one row per model, the five tasks as column groups; right without tools, with tools and the difference on top (bold = holds after Holm; dagger as before), called, alone and lost below. Rows by `tools/reanalysis/hosted_compact_table_tex.py` from the two full tables of `main.tex`; the bold rule was checked against the frozen outputs (24 of 50 contrasts hold after Holm, none of them with an interval that includes zero).
- **Out of the body, into `paper/supplement_source.tex`** (45 marked blocks, word for word): the two full tables, Table `tab:lost-traces`, Table `tab:prompts`, Table `tab:tasks`, the paragraphs on extra calls, most of Token Consumption, the reading of the states of all 300 answers, the explanation of the interval and the test, the second paragraph of the Discussion, and single sentences named in the markers.
- **Different from the plan put to Omer:** Table `tab:prompts` was to stay and did not fit; The Arms describes the two system messages in words. The moves that were costed at 4.95 columns gave less, because the task definitions and the model names had to move from the Introduction to the Setup.
- **The shortened paragraphs are drafts for Omer to revise** (Introduction, Background, Grading and Statistics, the parking paragraph, RQ2, RQ3, Scope of the Claims).
- **Open:** whether `main_8page.tex` joins the Overleaf sync list; the text fixes of the consolidated review that wait for a decision (planner settings, Nemotron on PlanBench, the VAL count) and the room they need; the supplement is still raw material.


## 2026-12-13 — Pull requests 196 and 197 merged (Omer)

- **Omer: "Merge 196 and 197."** Both are on `main`: the two simulate recounts with their block in `NUMBERS.md`, and the three approved simulate changes in `paper/main.tex` and `paper/main_with_notes.tex`. The merge of 197 starts the Overleaf sync.
- **Omer on length, the same evening:** when an approved revision goes into the 8-page text, add it and do not cut something else to make it fit again; the status is looked at together before any further cut. Pull request 198 (the 8-page text) stays open.

## 2026-12-13 — Omer's decisions on the 29 open items (the status doc)

Read from the Claude Doc "Paper status and open items, 2026-12-13" after Omer wrote "I checked my decisions". No note and no comment was left on any row. The rows are those of the doc; the same items are in `icaps_review_consolidated_2026-12-13.md`.

- **Approve (24 rows):** 2 to 6 (the 8-page text as built: the table of prompts out, the shorter paragraph on the rule on length, the second paragraph of the Discussion out, the drafted paragraphs for him to revise in the tex, the compact table); 9 (planner settings and "in this configuration"); 10 (Nemotron's count on PlanBench in RQ2, which reopens for one clause his decision that Nemotron has no figure there); 12 (the user message states the format in both arms); 13 (VAL on domain and problem files in the body); 14 (Table ipc26, sub-columns for plain and steered); 15 (Haiku without the set with a solution, in the caption); 16 (one sentence in Scope on the 13 sets); 18 (domain names, planner versions and hardware in the supplement, with a pointer); 19 (related work, each entry checked first); 20 (the three fixes of the long text); 21 (polish); 22 to 25 (the four counts over stored answers); 26 (keep the mask of the arXiv identifier, in everything uploaded); 27 (build the supplement); 28 (anonymity pass); 29 (read the ICAPS 2027 call).
- **Reject (2 rows):** 11 (no change of the abstract for Haiku's gain on domain checking); 17 (no sentence on why the open-weight models ran with thinking off and a 16,384-token window).
- **Discuss (2 rows):** 1 (merging pull request 198) and 7 (putting `main_8page.tex` on Overleaf). Nothing is done on these until he says.
- **Row 8 (length):** no decision asked. His rule stands: an approved fix is added and the new length is reported; nothing is cut to make it fit again.

## 2026-12-13 — Work on the approved rows of the status doc (rows 9 to 29)

- **Row 29, the ICAPS 2027 call (read from the call page; quotes are to be checked on the page before they are relied on):** 8 pages plus pages for references; an over-length paper has content other than references and the optional ethical impact statement on page 9; deadlines in UTC-12, paper 14 December 2026; after the abstract deadline the title and abstract "may only be revised in minor ways"; supplementary material is optional, at most 100 MB in all, anonymized, due with the paper, and reviewers need not read it; AAAI-27 author kit; own prior work in the third person; the reproducibility checklist is not required. **The call asks for these in the main paper:** hardware and operating system, time and memory limits per instance, software versions and non-default parameters, and for foundation models the exact identifiers and versions, decoding parameters, the prompts and the dates of the queries.
- **Rows 22 to 25, the four counts** (pull request 199; block "Four counts after the reviews" of `NUMBERS.md`). Called and no right result: for the frontier models every such trial sent a text that is not the item's (plan validation 41, 17, 57 and 10 trials); for Nemotron 1,079 trials of plan validation, more than the 688 lost after a right result. 102 against 99: the 99 is one run of the planner alone, and in the trials the same planner solved three more instances on their own files. VAL: every wrong answer of a frontier model on an invalid item is on a file VAL accepts; the established frontier gains keep an interval above zero where VAL agrees with the key. Simulate and the cap: 79 problems have a right stored answer within the cap, 15 only over it, 6 none.
- **Rows 9, 10, 12 to 16, 18 to 25, the text fixes:** drafted into `paper/main.tex` and `paper/main_with_notes.tex` (pull request 200) and into `paper/main_8page.tex` (pull request 198, which now also holds 200's commits). Four references added after each was checked against its record (Katz et al. 2024, Oswald et al. 2024, Wang et al. 2024, Taitler et al. 2024); Silver et al. 2024 was already in the bibliography.
- **The 8-page text after the fixes:** the reference list starts 0.7 column after the end of page 8. Nothing was cut (Omer's rule). Preview: `results/paper-preview/main_8page_2026-12-13_with_fixes.pdf`.
- **Changed beyond the rows, for Omer to confirm:** the sentence that promised "the commits of the tool suite and the harness" in the supplement now promises the versions of the planners and the hardware, because a commit hash can be searched.
- **Row 18 against the call:** the approved fix points to the supplement for hardware, versions and the domain list, and the model identifiers, dates and prompts are in the supplement too. The call asks for them in the main paper. Not changed; raised with Omer.
- **Row 28, the anonymity scan** (a local scan, nothing changed): the benchmark files hold an e-mail address in 50 files and a README that names the earlier study and the repository; the prompt source and the tool descriptions hold the suite's name and the arXiv identifier; the stored trial results hold the gateway's address in every run's manifest and per-trial records, a local path and repository names. The stored results are also far over the 100 MB limit (one model's five-task run is 194 MB). The archive of "benchmark files, prompts, tool descriptions and the result of every trial" that the paper promises does not exist yet and cannot be the raw folders.
- **Row 27, the supplement:** being built as `paper/supplement.tex` on branch `paper/supplement`.
- **Planner settings confirmed at the tool-suite commit of the runs:** Unified Planning 1.3.0; Fast Downward through up-fast-downward 0.5.2, default lazy greedy search with the context-enhanced additive heuristic, two other searches offered to the model; ENHSP through up-enhsp 0.1.0, default greedy best-first search with the additive heuristic; 120 seconds per call. The hardware is not confirmed.

## 2026-12-13 — The supplement is built (row 27), and three places where the record and the data differ

- **`paper/supplement.tex`** (pull request 201, branch `paper/supplement`): compiles on its own to 33 pages; 39 tables numbered S1 to S39, 12 copied by script from the tex and 27 generated from `NUMBERS.md`, the frozen outputs, `domains/` and the prompt sources by `tools/reanalysis/supplement_tables_tex.py`. The paragraphs that left the 8-page body are inserted word for word. A scan found no author, institution, repository or arXiv identifier in it. Preview: `results/paper-preview/supplement_2026-12-13.pdf`.
- **Marked gaps in the PDF:** the public source of ten of the 20 domains (the record names only the data set of the earlier study); the hardware; one column of the IPC 2026 table without the set that holds a solution.
- **Not yet in it:** tables for the four counts of pull request 199. RQ3 now says "the supplement gives the counts for every model and task" for the first of them.
- **Decisions the builder took, for Omer to confirm:** commit hashes are not printed; the identifiers of the open-weight models are the catalog names with the gateway's prefix removed; the first change of the IPC 2026 plan mentions that one frontier model is not analysed on that benchmark.
- **The record and the data differ in three places:**
  - *The `petri-net` set.* The long text and `NUMBERS.md` said that no planner call returns a valid plan there for any model. GPT with the steered message has 4, from PDDL it changed. Checked on the rows. Corrected to "for five of the six models" in pull request 200 and marked in `NUMBERS.md` (pull request 199).
  - *Invalid domains.* Comparing each invalid file with its valid one gives 13 unbalanced parentheses, 5 undeclared predicates and 2 files with the dash before a parameter's type removed. The long text says "an unbalanced parenthesis or an undeclared predicate". Not changed.
  - *IPC 2026, first date of the frontier runs.* Stored requests start on 2026-12-06; `NUMBERS.md` says 2026-12-07. The supplement prints 12-06. Not settled.
- **The 8-page PDF carried the build machine's time zone in its date field.** The file now writes no creation date (pull request 198). `main.tex` still does.

## 2026-12-13 — The supplement's tables for the four counts, and one sentence corrected (evening)

- **The supplement now holds the four counts of pull request 199** (pull request 201, which now also holds 199's commits; merge 199 first). Seven new tables, all rows read from `NUMBERS.md` by `tools/reanalysis/supplement_tables_tex.py`: the task's tool called and no right result (RQ3; all ten models and five tasks); wrong answers without tools by what VAL says of the file, and the differences where VAL agrees (RQ1); the problems of plan simulation without a right stored answer (two tables, RQ3); the planner alone against the planner in the trials on IPC 2026 (two tables, Scope). The supplement is 39 pages with 46 tables. The generator halts if a count that the new paragraphs state changes in the record.
- **One sentence corrected in the three paper files** (pull requests 200 and 198). It said that every invalid item a frontier model accepts without tools is a file that VAL accepts as well. Sonnet accepts 12 invalid problems: 11 are files that VAL accepts and 1 is a file on which VAL gives no verdict (block "Four counts after the reviews": "plus 1 on a file VAL cannot read"). The sentence now ends "except for one problem, on which VAL gives no verdict". A draft, for Omer to revise. The length of the 8-page text is unchanged: the reference list still starts 0.7 column after the end of page 8.
- **Previews (local):** `results/paper-preview/main_8page_2026-12-13_final_fixes.pdf`, `results/paper-preview/supplement_2026-12-13_with_counts.pdf`.
- **Still open, unchanged:** Omer's two "Discuss" rows (merging pull request 198; the 8-page file on Overleaf), the 0.7 column over 8 pages, the results archive, the three marked gaps of the supplement (source of ten domains, hardware, one column of the IPC 2026 table without the set).

## 2026-12-13 — Two more reviews of the 8-page text (Omer asked for them; evening)

- **A fourth peer review, cold** (`reference/icaps_review_fourth_2026-12-13.md`; the `icaps-reviewer` skill; it read the two PDFs only). Score -1, confidence 4 of 5. It recomputed about 150 figures of Tables 1 and 2 against the supplement and found no wrong number. Checked against the sources and confirmed: the content is over 8 pages; the AAAI kit forbids `\resizebox` on a table and type under 9 point (Table 2 uses `\resizebox`, Table 1 is at 8 point); the 14 tool calls stopped by the memory limit stand in the passage on Qwen3.5-35B and were all in the frontier runs; "What the tools add follows the calling" does not cover the gains of Qwen3.6-35B and Qwen3.5-35B on Mystery Blocksworld (7 to 16 and 7 to 18 of 600, almost no calls); three bib entries end in "and others". The identifier `qwen3-5-397b-a17b` is the one in the stored runs. Not checked yet: "Sonnet delivers 85 of the 99 planner-solvable instances without tools".
- **A readability review** (`reference/readability_review_2026-12-13.md`; a first-time reader, with Omer's style notes as the target). Readability 3 of 5, "how human it sounds" 4 of 5. Fifteen ranked changes with rewrites that keep every number, a list per section, a terminology table, and 17 sentences marked as repeats. Its main points: the cap on the answer has three names and no explanation; "With tools, it says" points at the wrong message; the IPC 2026 pairs of counts in RQ3; "rejects 81 valid domains" should be trials; twenty sentences begin "The supplement gives".
- **One quote fixed in the supplement** (pull request 201): its Models section quoted a sentence about commits that the 8-page text no longer has.
- **Nothing in the paper text was changed for either review.** The changes wait for Omer's decision.

## 2026-12-13 — Omer's decisions on the two reviews, and the changes made (night)

- **Omer approved (in chat):** the 15 ranked readability changes; the confirmed peer-review wording fixes; removing the repeated sentences; Tables 1 and 2 at 9 point without `\resizebox`; small changes to the abstract. On the ten domains with no stated source he said they are IPC-based, that some problems may have been generated by him or by script, and asked for a check against public collections.
- **Done in `paper/main_8page.tex`** (pull request 198; drafts for Omer to revise): one name for the cap and a sentence on how it applies to each group; "the system message says" in The Arms; the IPC 2026 counts by arm in RQ3; "in 81 trials" for the domain-checking errors and the paragraph split; the three small repairs of the abstract; the five tasks, "arm" and "trial" named in the Introduction; "post hoc" defined once and used after; "the analysis plan"; "The large gains follow the calling"; the memory-limit sentence moved and tied to the frontier runs; pointers to the supplement folded into their sentences (20 down to 12); the sentences marked as repeats removed. Three reference entries have their full author lists, each read from the publisher's or arXiv's record.
- **Tables:** Table 1 is at 9 point, otherwise unchanged. Table 2 is at 9 point without resizing: the percentages beside the delivered counts are gone, the three frontier rows use the short names, and the two smallest p-values print as "<0.001".
- **Length after all of it:** the reference list starts about 0.6 column after the end of page 8 (before: 0.7, with Table 2 also on page 9). The two tables at 9 point took back most of what the removed sentences gave. Nothing else was cut.
- **Not applied, for Omer:** the peer review's two changes of content in the abstract (the lost share with the cap waived; naming the instruction of the tool arm); "room to gain" for Sonnet on IPC 2026; the unclear sentences "no answer was drawn twice", "This paper measures three steps separately, each on the answer that the model delivers" and "we looked twice at finished arms"; the supplement's older vocabulary ("rule on length", "trace", "made after the results were seen").
- **The ten domains (supplement, pull request 201).** Compared with the public files (potassco/pddl-instances for IPC 2000, 2002 and 2011; ipc2023-numeric/ipc2023-dataset), comments, case and spacing ignored. The numeric Depot domain is identical to IPC 2002's. Barman (IPC 2011), Blocksworld (IPC 2000), Depots, Rovers and Satellite (IPC 2002) differ in small edits (underscores in names, action costs removed, the requirements line, one equality precondition). Counters, Farmland and Sailing are related to the IPC 2023 numeric files and are not the same files; their headers credit the domains' authors. `pogo_stick` is a Polycraft domain. None of the 50 problem files equals one of the first twenty public instances of its domain. The supplement now says this; the repository is not named. The e-mail addresses that the anonymity scan found in the benchmark files include those of the domains' public authors in file headers (seen in `sailing` and `counters`); the other files were not rechecked.
- **The supplement** follows the reworded sentences (every quote checked by script against the 8-page text) and is 40 pages. Two marked gaps remain: the hardware, and one column of the IPC 2026 table without the set.
- **Previews (local):** `results/paper-preview/main_8page_2026-12-13_evening.pdf`, `supplement_2026-12-13_evening.pdf`.

## 2026-12-13 — Everything merged; the hardware; the supplement in the paper's words (night)

- **Omer (in chat):** his MacBook ran the experiments: the harness, the planners, the validator and the simulator ran on it under macOS, and it was the client of the providers. Written into the supplement (MacBook Pro, Apple M4 Pro, 14 cores, 24 GB, macOS 26; read from the machine).
- **Omer asked to complete the merges and to sync everything.** Pull requests 199, 200, 198 and 201 are merged. Overleaf was pulled first and held no co-author edit. The Action synced the long text. Pull request 202 (open) adds `main_8page.tex` and `supplement.tex` to the synced files; it waits for his "merge", because it puts two new files into the shared Overleaf project (row 7, which he had marked "Discuss").
- **Two unclear sentences reworded on his request:** "A request that failed before an answer arrived was sent again. A trial that had an answer was never asked again." and "Before the final analysis we read the results of their finished arms twice." The second is my reading of the record ("two interim looks at finished Qwen arms ... before the final run"); Omer should confirm "final analysis". The sentence on the three steps now points to Figure 1.
- **The supplement's own paragraphs and captions use the paper's words** (the cap, sequence of states, post hoc, the API server, the arm with tools), done by a sub-agent and checked here: no number changed, 38 tests pass, 40 pages. Copied tables are reworded through the generator. "Each model is its own corpus" is said once. Four passages that were word-for-word copies of the long text now differ from it in these words.
- **Not applied (Omer: "good"):** the lost share with the cap waived in the abstract; naming the instruction of the tool arm in the abstract; "room to gain" for Sonnet.
- **Length:** the reference list of the 8-page text starts about 0.5 column after the end of page 8.
- **A grading trap found while preparing the archive:** the stored field `success` is not the paper's grade. It differs from Table 1 in 38 of 50 cells and from the delivered counts of IPC 2026 in the tool arms. The paper's grade per trial is in the frozen grade files (`results/hosted-logs/token_consumption_*/frozen_grades_*.json`) and, for IPC 2026 and PlanBench, in the frozen analyses. Any export of trials must take `right` from there.

## 2026-12-13 — The 8-page text is the paper; the long text is legacy (Omer, night)

- **Omer's decision:** the edited 8-page text is the paper from now on, and the long text is kept as legacy. He had not merged the 8-page file earlier because `main.tex` (the long text) was not cleaned up.
- **Done (pull request 202, merged on his approval):** `paper/main.tex` is the 8-page text without comments or note macros; `paper/main_with_notes.tex` is the same text with them; the long text is `paper/main_long.tex` and `paper/main_long_with_notes.tex`. The new `main.pdf` has the same text as the 8-page PDF built before the change. `CLAUDE.md`, the paper README, the Overleaf instructions and `MOVES.md` describe the layout. The compact-table generator, the supplement's copy markers and four tests read the long text's tables from `main_long.tex`.
- **Overleaf** now syncs `main.tex`, `main_with_notes.tex`, `supplement.tex` and the legacy pair; a pull after the sync showed no difference from `main`.
- **Length:** handed to a separate session on Omer's request ("Fit the paper into 8 pages"). It proposes cuts and applies only what he chooses.
- **The last gap of the supplement** (one column of the IPC 2026 table without the set whose files hold a solution): Omer wants it filled. It needs the delivered grade per instance, which the archive build exports; it is filled after that build.
- **Worktrees:** Omer approved their removal. The temporary ones of this session are removed as they finish; `.claude/worktrees/agent-adfef001447ad6337` goes when the archive build no longer reads it.

## 2026-12-13 — The 8-page text brought within 8 pages (Omer chose the cuts)

- **Measured:** the content ended 52 column lines past page 8 (about 0.9 of a column; the earlier figure of 0.5 was too low).
- **Omer chose** all thirteen repeats that were listed and three cuts of content. Repeats removed: the Setup paragraph on the 300 valid and 60 invalid domain trials; the first sentence of Grading; "We report the result in three parts"; "On the other two benchmarks calling varies more"; in the Discussion the second paragraph, two counts of the third and the sentence on thinking; in the Scope "Each instance was tried once", the sentence on the set with a solution in a comment, "The planner solves each of them within seconds" and "The plain arm was run on IPC 2026 only"; two sentences of the Table 2 caption; the task-by-task summary of the Conclusion (one drafted sentence in its place).
- **Content that left the paper:** the wrong verdicts by direction of Gemini, Haiku and Sonnet (the supplement's table holds them); two sentences on the first state in RQ3 (in the supplement); the Background sentences that cite Katz et al. and Wang et al.
- **Result:** the content ends 4 lines before the end of page 8. One quote of the supplement now cites the RQ1 sentence on the set with a solution in a comment. Reworded sentences are drafts for Omer.

## 2026-12-13 — The results archive is built; the supplement has no gap (night)

- **The archive** (Omer: "complete it"): `results/release/2026-12-13/supplement_data.zip`, 30.7 MB against a limit of 100 MB, 1,304 files, local. It holds the 1,240 benchmark files, the messages as sent, the seven tools as offered, the settings of 58 runs and 120,880 trial records (91,200 five-task, 4,680 IPC 2026, 24,000 PlanBench). Built by a sub-agent with `tools/release/build_supplement_archive.py` (pull request 204, merged) and checked here: a second scan of the unpacked zip found none of the strict strings, and three cells of Table 1 recomputed from it equal the paper.
- **The grade of a record is the paper's grade.** Five-task: the frozen grade files. IPC 2026: the frozen analysis, imported unchanged. PlanBench: the evaluator's verdict, equal to the frozen outputs in 40 cells. The build halts on any difference from Table 1 (100 cells), Table 2 and the PlanBench counts.
- **Masked in the archive:** the arXiv identifier of the earlier paper ("[citation]"); local paths that 124 answers repeated from the tool that saves a plan ("[local path]"); the name of the validation library, which three tool descriptions and 18 answers hold ("[validation library]"; the sub-agent's decision, because the paper does not name it, for Omer to confirm). Left out: tool arguments and results, ids, hosts, hashes, costs, times of day, raw manifests.
- **Left in the archive:** the header comments of the public domain files with four e-mail addresses of their authors (third parties); Nemotron's public identifier with its maker's prefix, as the supplement prints it.
- **The supplement's last gap is filled** (Omer: "it sounds like a necessity"). Valid planner plans that were not delivered, without the set whose files hold a solution, plain / steered: GPT 0 / 1, Sonnet 15 / 21, Haiku 19 / 26; the three Qwen models as on all 260 instances (54 / 50, 38 / 56, 15 / 48). Post hoc, block "IPC26-NOT-DELIVERED-BY-SET" of `NUMBERS.md`; the counts on all 260 instances equal Table 2.
- **Not decided by Omer yet:** the masking of the validation library's name; whether the archive's README should say more about PlanBench's patched evaluator.

## 2026-12-13 — The folder name `olam-compatible` leaves the supplement (Omer, night)

- **Omer:** `olam-compatible` is from another research project that he dropped; five classical domains (gripper, miconic, parking, tpp, zenotravel) may have been copied from there. The name could therefore identify the authors.
- **Done:** the caption of the supplement's table of the 20 domains no longer names the folder (pull request 206, open). It says that these are domains of an International Planning Competition, taken from a collection of classical benchmark domains. The data archive does not hold the name (scanned). `paper/draft_prose_2026-12-01.tex` still holds it; that file is not compiled, not submitted and not on Overleaf.
- **Pull request 205 merged** on Omer's word given in this session: three sentences that the length cuts had left wrong (two in Scope, one in RQ3) and five fixes of the supplement. The paper's content ends on page 8; the supplement is 39 pages.
- **Still open for Omer:** 29 against 28 answers of Haiku that are wrong because of the cap only; the validator's capital-letter fault, stated with no size; two smaller points from the cuts (no pointer to the supplement for the set with a solution in RQ1; the 83.3% in RQ1 without its base of 300 of 360 trials).

## 2026-12-13 — Three supplement points settled (Omer, night)

- **28, not 29.** Omer approved. The paper says "28 to 44 answers are the exact sequence and are wrong because of the cap only". The 29 of Haiku with tools counted answers that hold every state of the reference; one of them (`counters/p05`, third version, 60 states against 57) holds three more states and is not the exact sequence. In the arm without tools the same gap is 41 against 37 for Haiku (three answers with more states, and one that the exact grader cannot read) and 63 against 62 for Sonnet. Found by running both readings per trial; the split of the six is not in `NUMBERS.md`, only the two counts per cell are.
- **The validator's capital-letter fault gets a bound in the supplement** (Omer asked for a recommendation and merged it). Block "HOSTED-CAPITAL-PLANS-BOUND" of `NUMBERS.md`, generator `tools/reanalysis/hosted_capital_plans_bound.py`: wrong plan-generation answers in `satellite` and `pogo_stick` whose plan writes a capital letter. None for a frontier model; at most 6 of 300 trials of an arm for a Qwen model; 18 for Nemotron without tools. An upper bound, plan generation only; tool calls are not covered. Nothing about it is in the paper.
- **The folder name** is out of the supplement (pull request 206).
- **Merged on Omer's word:** pull requests 206 and 207. The paper's content ends on page 8; the supplement is 39 pages with no placeholder.
- **Do NOT** write "29 to 44" again, or "every state right" as a synonym of the exact sequence: an answer can hold every reference state and more.

## 2026-12-14 — The earlier study is cited; repeated requests counted; no new run (Omer: "I'll go with whatever you recommend")

- **Source:** the mock review of 2026-12-13 (four pages, on the PDFs of that day). Its two additions: cite Benyamin et al. (2025), and strengthen reproducibility. Pull request 208, open for Omer to read and merge.
- **The decision of 2026-12-12 is reversed: the earlier study is cited**, in the third person, as the closest study (Related Work). Reasons: the mock reviewer found it unprompted; the ICAPS 2027 call asks authors to refer to their own prior work in the third person; with the study uncited, "the closest study is by Göbel et al." and "none of these studies measures how often a model calls a planning tool" read as wrong. The second sentence now claims only the delivery step, because the earlier study reports planner choice (its Figure 4).
- **Facts about the earlier study, checked against the text of arXiv:2509.12987v1:** three open models (qwen3:0.6b, qwen3:4b, gpt-oss:20b), each reported at the better of its thinking and non-thinking runs; the same five tasks, with and without tools, over MCP; planners FastDownward and Metric-FF, a VAL wrapper and a simulation script; ten domains, which are the ten of the supplement's source (a); 250 single-task queries; in the arm with tools only trials that used the correct tool are counted, and the final results were checked by hand; the system message of that arm says the tools are the "ONLY way"; Table 1 gives simulation at 0.00 without tools and 0.06, 0.24 and 0.80 with them; no intervals, tests or token counts; arXiv only.
- **What the ICAPS 2027 call says (read 2026-12-13):** where a method involves randomness, results are aggregated over several runs and the number of runs and a measure of dispersion are reported; the paper states hardware, operating system, time and memory limits, the version of every planner and library, and for foundation models the identifiers, decoding parameters, prompts and query dates. The Setup now carries the planner packages, the laptop, the dates and the four frontier identifiers.
- **Repeated requests (post hoc; block `HOSTED-REPEATED-REQUESTS` of `NUMBERS.md`, generator `tools/reanalysis/hosted_repeated_requests.py`):** an arm holds 360 groups of byte-identical first requests, each answered separately: 300 on plan validation (the valid plan shown five times) and 60 on domain checking (the valid domain shown with each of its five problems). Read as five runs, the share right on plan validation moves by at most 2.3 points for a frontier model and 3.7 for a Qwen model; on domain checking (60 trials a run) by at most 6.7 and 11.7. The Qwen models at temperature 0 are not deterministic: without tools 17 to 53 of their 300 plan-validation groups are split. In the supplement only (Omer: no apologies in the body); the Scope sentence points to it.
- **No new run** (Omer: "No apologies"). A rerun of plan simulation for the frontier models was costed at about 160 dollars a repeat by the recorded per-response costs and was not proposed further.
- **Cuts that pay for the lines (repetition only):** the list of the five tasks in the Introduction's design paragraph; "A verdict almost always reaches it, a plan usually does, and a sequence of states often does not" in the Discussion; "The three answers fit one picture" and "The gap between the model and the pipeline is what this paper measures". The body ends on page 8 with one spare line.
- **Still open:** the supplement prints the arXiv identifier in the tool arm's prompt as "[citation]" (decision D4 of the consolidated review). With the study cited, printing the identifier is the consistent choice; not changed in pull request 208.
- **Do NOT** quote the repeat counts as a measure for plan generation, problem checking or plan simulation: those tasks repeat no request. Do NOT write "manual evaluation" of the earlier study as covering its no-tools arm specifically: its text states it for the evaluation in general.

## 2026-12-14 — The changes after the mock review of 2026-12-14 are accepted (Omer, in the working doc)

- **Accepted by Omer, all ten suggestions and one more** (working doc "Paper: bullets to paragraphs", tab "Paper so far", which now holds the 8-page text): the thesis sentence of the abstract, the Introduction and the Conclusion no longer says "a tool helps only when the model calls it and delivers its result"; the abstract names Haiku's gain on domain checking; the IPC 2026 conclusions in RQ1 and the Discussion are tied to the planner's configuration and its limit of 120 seconds; the Setup says why Gemini is not on IPC 2026 (the API server cut off its longest requests; decided before any answer was graded) and that the frontier models received no temperature or thinking setting; the Discussion states "form and size decide" as a reading that was not tested; the set with a solution in its files is named (2048) in RQ1 and the Table 2 caption. Omer reworded the VAL sentence himself.
- **VAL on the IPC 2026 delivered plans** (post hoc; block "IPC 2026: VAL on the delivered plans" of `NUMBERS.md`, generator `tools/reanalysis/ipc26_val_delivered.py`): VAL accepts 1,544 of the 1,546 delivered plans on the 12 sets it reads, every plan of the frontier models among them; the two others are Qwen3.5-35B answers without tools whose action names use a hyphen for an underscore. No grade changed. One sentence in Grading and Statistics, a table in the supplement.
- **The planner's time limit on IPC 2026** (post hoc count of the run of 2026-12-05; block "IPC 2026: the planner alone, instances solved within each time", generator `tools/reanalysis/ipc26_planner_times.py`): 94 of the 99 instances are solved within 60 s; no run with a longer limit was ever made, and the count still rises near 120 s. The supplement adds the competition's own figures (ENHSP-NM 147 at 5 minutes and 164 at 30 minutes; Panino 169, Panino-anytime 188; read in arXiv 2612.01395 on 2026-12-14). **Do NOT** write that a longer limit adds no solves: it was not measured.
- **Length:** with these changes the paper's content runs about 10 lines onto page 9. Not cut (Omer's rule). The candidate named to Omer: the RQ3 paragraph "One step comes before delivery" to the supplement.
- Branch `paper/review-fixes-dec14` (local, two commits, no pull request yet).
- **Length settled (Omer, accepted):** the RQ3 paragraph "One step comes before delivery" moved to the supplement (it opens the section on calls with no right result), and the last sentence of RQ2 now ends "the answers lost in them". The body ends on page 8. Pull request opened the same day.

## 2026-12-14 — The figure version of the 8-page paper is the paper (Omer: "Yes, prepare it", then "Merge it")

- **Source:** a mock review of the two PDFs (`/icaps-2027-review`): the table version (Table 1 with 300 figures) and the figure version (`paper/review_figures.tex`, a draft of another session). Verdict: the science is the same; the figure version reads better, on the simulation scale "borderline" for the table version and "leaning weak accept" for the figure version. Omer chose the figure version.
- **What the paper shows now:** Figure 2 (`paper/figures/rq1_by_task.pdf`), the share of right answers without and with tools, one panel per task; Table 1 (`tab:calls`), one column wide, "called" on the five tasks and "alone" on plan generation; Figure 3 (`paper/figures/lost_by_size.pdf`), right tool results lost, by verdict, plan and sequence of states. The label `tab:rates` no longer exists.
- **Generators (no number typed by hand):** `tools/reanalysis/hosted_paper_figures.py` draws both figures and `tools/reanalysis/hosted_compact_table_tex.py --layout calls` writes the table. Both read the two full tables of `paper/main_long.tex`. The scratch script that drew the drafts is not in the repository.
- **Five fixes from the review:** (1) blue in Figure 2 is an established difference in either direction, said in the legend and the caption, because the two blue lines on plan simulation are losses; (2) the supplement no longer calls its two full tables "the full form of Table 1" and quotes "Figure 2 shows the ten models"; (3) the ranges of lost plans are back in RQ3 (0.4 to 5.8% frontier, 6.7 to 14.1% Qwen); (4) "The supplement marks the three with a dagger" became "In Figure 2 the three are grey"; (5) Figure 2 is placed after the first paragraph of RQ1 and lands on page 5.
- **Length:** the first build ran 6 lines onto page 9. No sentence of the earlier text was cut: the caption of Figure 2 was tightened and the figures were set 0.2 and 0.1 inch lower. The body ends on page 8.
- **The archive check reads the supplement:** `tools/release/build_supplement_archive.py` compared the trial records with Table 1 of the paper; it now compares them with the two full tables of `paper/supplement.tex`, the rows that Figure 2 draws. The archive was rebuilt as `results/release/2026-12-14/supplement_data.zip` (local, 30.7 MB, 1,304 files); all three checks pass, and only its README differs from the build of 2026-12-13. **Upload the build of 2026-12-14 if the figure version is submitted; the build of 2026-12-13 names "Table 1" and goes with the table version.**
- **Merged on Omer's word ("Merge it"):** pull request 211, merge commit `1c1a6c3`. The Overleaf sync ran and succeeded; `figures/rq1_by_task.pdf` and `figures/lost_by_size.pdf` are on Overleaf.
- **Omer on the result:** Figure 3 is a great addition for the claims on lost tool output, and the simulation claim reads more easily. The support of that claim is unchanged by the figure: the abstract's 27 to 50% is the grade with the cap, and with the cap waived the loss is 14.7 to 40.1% (RQ3).
- **Left in place:** the drafts of the other session (`paper/fit_*.tex`, `paper/figures/draft_*`, `paper/review_figures.*`) are left untracked in the worktree `fig-feas`.
- **Do NOT** cite `tab:rates` or "the lower part of Table 1" again, and do NOT read blue in Figure 2 as "the tools help": it marks an established difference, gain or loss.

## 2026-12-14 — The abstract names the cap on the answer's length (Omer: "the rewording is approved", merged on his word)

- **Why:** the mock review of the two PDFs found the abstract's simulation sentence the easiest target: its 27 to 50% is the registered grade, under the cap, and the abstract did not mention the cap.
- **The sentence now:** "Still, 27--50% of those trials end in a wrong answer, because the model must rewrite the sequence in full in the required notation. Without our cap on the length of the answer, 15--40% still do." It replaces "... because the model must convert the sequence into the required notation and write it out in full."
- **The figures:** 15 to 40% is 14.7% (Gemini, 43 of 292) to 40.1% (Haiku, 115 of 287), block "Hosted simulate, two recounts" of `NUMBERS.md`, recount 1, the same trials as the registered 27.1 to 50.0%. Post hoc; RQ3 says so, the abstract does not. The heading of that block still says "in no tex"; the figures are in RQ3 and now in the abstract.
- **Length:** the body ends on page 8. Keeping the earlier clause and adding the cap ran 3 lines onto page 9, so the clause was shortened ("rewrite ... in full in the required notation"; the Conclusion already says "rewrite").
- **For Omer:** the abstract field on the submission site needs the same sentence.
- **Do NOT** quote 15 to 40% as a registered figure, and do NOT drop the registered 27 to 50% in its favour.

## 2026-12-14 — A release statement in the supplement and in the archive's README (Omer: "add it at the supplementary")

- **Omer's wish:** to say that the work, the scripts and the data will be shared with the community after the review, whether or not the paper is accepted, so that other researchers can repeat the study, continue it and report results in the same detail.
- **Where it is:** a paragraph "Release." on the first page of `paper/supplement.tex`, before Section 1, and the same promise in the README of the data archive (`tools/release/build_supplement_archive.py`). Wording: "After the anonymous review period, whatever its outcome, we will release the code of the experiments and of their analysis, together with the data of every run, in a public archive with a DOI, so that others can repeat the study and build on it."
- **Not in the 8-page paper:** it has no spare line. A sentence of two lines after "provided as supplementary material" (Models) ran the body 5 lines onto page 9; lower figures and shorter captions won back one line at most. Putting it in the paper means cutting about 5 lines elsewhere, which is Omer's choice. The paper's sentence is unchanged.
- **The archive** was rebuilt in `results/release/2026-12-14/` (local): all three checks pass; only the README changed.
- **Consistent with the standing release terms** (`STATUS.md`: code MIT, data CC BY 4.0, set aside during the anonymous review).
- **Do NOT** name the repository, the lab or the archive's future address in the paper, the supplement or the archive before the review ends.


## 2026-12-15 — Roni's second round of comments: four terms decided, and what recurs (Omer, in the review doc)

- **Where the work is:** the Claude Doc "Paper with advisor comments" (https://claude.ai/artifact/DxWiPT8UURujjP21Gt6qfA) holds the 8-page text of `paper/main_with_notes.tex` (branch `paper/roni-comments`, pull request 214), the 80 comments of Roni (71) and his AI helper (9) on the words they stood on, and 50 open suggestions for Omer to accept or reject. Nothing of this is in the tex yet.
- **Terms decided by Omer:** (1) the tasks are "domain validation", "problem validation" and "plan validation", together "the three validation tasks", and "checking" goes; (2) "the LLM" where the word stands alone, while "frontier models", "open-weight models" and "Qwen models" stay; (3) "setting" (with tools, without tools) replaces "arm"; (4) "accuracy" is the percentage of trials whose final answer is correct, and "percentage of trials" replaces "share" elsewhere.
- **Still to do for these terms:** the open suggestions use them. The unchanged sentences of `paper/main.tex` and `paper/main_with_notes.tex`, the section titles ("The Arms", "RQ2: Does the Model ...") and the captions get them in one pass in the tex after Omer has gone through the doc. The supplement and its generated tables still say "arm", "share" and "checking"; whether they change is open.
- **What recurs across Roni's two rounds** (14 notes on the earlier abstract, kept in `paper/main_long_with_notes.tex`, and the 71 of this round):
  - Terms used before they are defined ("verdict", "tool access" then; "item", "answer key", "arm", "trial", "share" now). The readability review of 2026-12-13 listed most of them, and they were introduced by use, with no definition.
  - Sentences that leave a part unsaid ("plans mostly do" then; "A sequence of states often is not" now). The list of AI tells that we worked by covers dashes, reversals and triads. Roni's test is another one: each sentence must be fully clear by itself.
  - "Answer to which question?" in both rounds: the text says "the answer" before it says what the LLM is asked.
  - The plan-simulation result surprises him in both rounds ("Were the simulations long?", "even for very long traces?"): it stood with no plan length and no reason.
  - Two sentences of the old abstract that he marked in round 1 lived on unchanged in the Introduction ("hand them the parts of a planning task", "Having a correct tool does not by itself ..."). After round 1 only the abstract was rewritten.
  - "Checking" came from the agreed narrative sentence and became a task name; the earlier abstract said "validation".
- **Not followed, recommended to Omer:** Roni's "do not cite this one" on the earlier study. The decision of 2026-12-14 stands in the suggestions (cited in the third person; the ICAPS call asks for that, and the mock reviewer found the study unprompted). Omer has to settle it with Roni.
- **One of my own suggestions was wrong and is replaced:** "the frontier models lose sequences mostly to the cap". Answers over the cap are the largest group of lost sequences (50 to 70 trials), and they are less than half of them. The sentence now says that the window alone does not explain the loss.
- **Do NOT** bring "checking", "arm" or "share" back into new paper text, and do NOT treat a text as clear because it has no dashes or triads.

## 2026-12-15 — The supplement takes the four terms, and Figure 1 draws RQ1 (Omer: "i want the supplement revised to the decision we made here")

- **Pull request 215** (branch `paper/supplement-terms`, for Omer to merge): `paper/supplement.tex` in the terms of the entry above, in its own text, its captions and its table heads. No number changed; 41 pages as before.
- **How the tables keep the terms:** the copied tables come from the legacy texts, which keep the earlier words. `tools/reanalysis/supplement_tables_tex.py` now passes them through `tools/reanalysis/paper_terms.py` and halts if "checking", "arm" or "share" is left in one.
- **Left for the paper's own pass:** the sentences that `\supports` quotes from the paper (33 of them) still follow the paper's present text, so they hold the earlier words. They have to be brought in line when `paper/main.tex` changes, and so do the quotes of any sentence that Omer accepts a rewrite for in the review doc.
- **Two words that met "setting":** "at its settings of the five-task benchmark" and "ran under settings that differ" are now "configuration". The same care is needed in the paper ("Because the two groups run under different settings", Models).
- **Figure 1:** RQ1 was already in the figure, as a line of text under the drawing, and Roni did not see it. It is now a double arrow between the path with tools and the dashed path without tools, labelled "RQ1 benefit" (`paper/figures/intro_schematic_src.tex`). The figure is 6.5 pt lower than before.
- **Not done:** the README of the data archive and the field names of the trial records still say "arm". They are data, and the archive was not rebuilt.

## 2026-12-15 — The paper in the four terms and with the rewrites, local only (Omer: "Make all the necessary edits. Dont push yet")

- **Where:** local branch `paper/roni-edits`, not pushed. It starts from `paper/roni-comments` (pull request 214) with `paper/supplement-terms` (pull request 215) merged in, and adds two commits that can be taken apart.
- **Commit 1, the terms:** `paper/main.tex` and `paper/main_with_notes.tex` say validation, setting, accuracy and percentage, and LLM, in the text, the section titles ("LLMs", "The Settings", "RQ2: Does the LLM Choose the Right Tool?") and the captions. Table 1 has the head "LLM" through its generator. The two results figures are redrawn with "domain validation", "problem validation" and "accuracy (%)". "Run under different settings" is now "configurations". The 32 sentences that the supplement quotes from the paper follow.
- **Commit 2, the rewrites:** the 50 suggestions of the review doc as they stood on this date, none of them accepted or rejected there by Omer yet, and `\citet` for the five studies named in the text. Roni's 71 notes and the helper's 9 are all still in `main_with_notes.tex`, each after the sentence that replaced the one it stood in.
- **Length:** before these changes the body ended on page 8. With the terms alone it runs 2 lines onto page 9. With the rewrites it runs about a third of a page onto page 9 (Table 2 and some 15 lines). Nothing was cut.
- **The abstract** is rewritten in commit 2 (Roni's request). The ICAPS call allows only minor changes of the abstract after the abstract deadline, so this needs Omer's decision before any upload.
- **Checks:** the two copies hold the same text, Table 1 is the generator's output, and the paper, its notes copy and the supplement (41 pages) compile with no undefined reference. The full test suite fails in the same 42 places as on `main`.
- **Not done:** the data archive (its README and the field `arm` of the trial records), the legacy long text, and `paper/supplement_source.tex`.

## 2026-12-15 — The rewritten paper is merged; outdated copies deleted; IJCAI under consideration (Omer: "merge you suggested paper but keep the main papers with roni and his assistant for my reference")

- **Merged on Omer's word:** the branch `paper/roni-edits`, which holds pull requests 214 and 215 and the two commits of the entry above (the four terms, and the 50 rewrites of the review doc with `\citet` for the five named studies). Omer did not go through the suggestions one by one in the doc; he took the suggested paper as a whole.
- **Kept for reference:** `paper/main_roni_comments_2026-12-14.tex`, the 8-page text as Roni and his AI helper commented on it, before the rewrites, with their 80 notes where they wrote them. Frozen; not synced. `paper/main_with_notes.tex` carries the same 80 notes on the new text, and `paper/main_long_with_notes.tex` keeps Roni's notes on the earlier abstract.
- **Deleted:** `paper/main_long.tex` and `paper/draft_prose_2026-12-01.tex` (`MOVES.md` gives the last commit of each), and the local build files of `main_8page`. The generators of Table 1, of the two results figures and of the supplement's copied tables now read `main_long_with_notes.tex`; their output did not change.
- **Overleaf was not pushed.** Roni's commit is still the newest there, so the auto-sync stops at its guard. A push would replace his commented `main.tex` on Overleaf; it waits for Omer's word.
- **Still true of the merged text:** the body runs about a third of a page past page 8, and the abstract is rewritten.
- **Venue (Omer, not yet a decision):** he will look into a submission to IJCAI, on the condition of revised experiments that overcome the issues that our methodology introduced. No run is planned or proposed by this entry; new runs stay his decision.

## 2026-12-15 — Yarin's Overleaf note pulled; the methodology issues listed (Omer: "Yes. And yes, list the methodology issues")

- **Overleaf:** one commit after Roni's, by Yarin (36c134d). It adds a single note to `main.tex`, after Roni's question on a citation for the plan simulator: "@Omer, did u created one or used my code or used argamn's code ?". Pull request 217 puts it at the same place in `paper/main_with_notes.tex`. With it the repository holds every edit that is on Overleaf. Overleaf itself was not pushed.
- **For Omer's answer to Yarin:** the simulator is the tool `get_state_transition` of the `pddl-validator` plugin, which calls the library `pddl-pyvalidator` (built on Unified Planning; release 0.1.5 in the runs). Corrected by Omer the same day: he owns the whole tool suite, which is the repository `SPL-BGU/pddl-copilot` (every plugin of the marketplace), and the library, which is the repository `SPL-BGU/pyvalidator` with its PyPI release. So the simulator is his own code, and the harness, the tools and the library can all be redesigned.
- **The list:** `development/methodology_issues_2026-12-15.md`, 24 issues in six groups, each with what it distorts, what a revised experiment would need, and whether it needs a run, a recount or only a design choice. It quotes counts that are already on record and proposes no run.
