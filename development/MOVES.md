# MOVES.md — old path → new path, and deleted files

## Skills archived on 2026-12-10

Omer asked on 2026-12-10 to take the skills that had not been used for two weeks out of
`.claude/`. The session transcripts show no use of these since 2026-11-26 (the last
cluster work). Only the instruction files moved, so sessions no longer load them. The
scripts and data under `.claude/skills/analyzer/` and `.claude/skills/cluster-ops/scripts/`
**stay where they are**: `paper/figures/make_paper_figures.py`, tests and frozen analyses
import them by path. To use one as a skill again, move its file back.

| old path | new path |
|---|---|
| `.claude/skills/analyzer/SKILL.md` | `development/reference/archived_skills/analyzer.md` |
| `.claude/skills/cluster-ops/SKILL.md` | `development/reference/archived_skills/cluster-ops.md` |
| `.claude/skills/cluster-ops/cleanup.md` | `development/reference/archived_skills/cluster-ops-cleanup.md` |
| `.claude/agents/cluster-ops.md` | `development/reference/archived_skills/cluster-ops-agent.md` |
| `.claude/skills/experiment-drift-review/SKILL.md` | `development/reference/archived_skills/experiment-drift-review.md` |
| `.claude/skills/resume-verify/SKILL.md` | `development/reference/archived_skills/resume-verify.md` |

Kept as skills (used in the last two weeks, or added on 2026-12-10): `verify-claims`,
`freeze-protocol`, `icaps-reviewer`, `icaps-revision-strategist`.

## Three skills removed on 2026-12-10

Omer approved the removal on 2026-12-10, after a review of the instructions that sessions
read. All three were already switched off and described an older way of working. They
were **last present at commit `68f7dea`**; read or restore one with
`git show 68f7dea:<old path>`.

| old path | why |
|---|---|
| `.claude/skills/plan-review-simplify/SKILL.md` | its steps assumed a laptop smoke run, which is not supported, and a forced self-review pass before each plan |
| `.claude/skills/debug-and-simplify/SKILL.md` | its steps assumed a local vLLM server and local runs |
| `.claude/skills/development-log/SKILL.md` | the entry templates for `CHANGELOG.md` and `OPEN_ISSUES.md`; a new entry follows the form of the entries already in those files |

## The clean-up of 2026-11-25

Omer approved the clean-up list on 2026-11-25 (the list itself was
`development/cleanup_list.md`, deleted in the same change). The repository now leads
with the three research questions, the October rerun and the matched run. The files
below were **last present at their old paths at commit `3044981`**; read or restore one
with

```
git show 3044981:<old path>
git checkout 3044981 -- <old path>
```

**Moved to `development/reference/`** (finished, still a source):

| old path | new path | why |
|---|---|---|
| `development/control_prompt_fix_plan.md` | `development/reference/control_prompt_fix_plan.md` | the control is run, analysed and in the paper; its section 9 holds Omer's answers |
| `development/datasets_breakdown.md` | `development/reference/datasets_breakdown.md` | decided 2026-11-25 (option 1); the record of why the matched run exists |
| `development/roadmap.md` | `development/reference/roadmap.md` | the plan of 2026-11-22 ("no track fixed", "no new runs"). `STATUS.md` and `paper_outline.md` carry the plan now |

**Deleted:**

| old path | why |
|---|---|
| `development/draft_C5_E1a.md` | its only remaining use was a pass over the paper's Supporting Analyses section, which left the body |
| `development/next_session_prompt.md` | the handoff of 2026-11-25; its tasks are tracked in `STATUS.md` |
| `development/next_session_prompt.md` (the later one, of 2026-11-26) | the handoff of 2026-11-26, written after this clean-up; last present at commit `e3e4d43`; its tasks are tracked in `STATUS.md` |
| `development/cleanup_list.md` | the approved list this change carries out; its content is this section and the `paper_notes_discussions.md` entry of 2026-11-25 |
| `development/draft_advisor_correa_comparison.md`, `development/draft_advisor_correa_comparison.docx`, `development/draft_advisor_correa_comparison_v2.docx` | Omer's outline for the advisor meeting of 2026-11-22, which is over. Its §4.1 and §4.3 said the rerun's unaided answers had a JSON constraint; that constraint never took effect. The verified Corrêa facts are in `reference/draft_D5_cost_and_correa.md` |
| `tools/extension_copy_reused.py`, `tests/test_extension_copy_reused.py` | built for the extension that was dropped on 2026-11-22; never run |
| `tools/make_stage1_keys.py` | key generator for the June probe; pointed at a deleted handoff |
| `tools/backfill_token_stats.py` | one-time May migration that edits `summary_*.json` in place, which the rules forbid for frozen corpora |
| `tools/frontier_ab_compare.py`, `tools/e2e_d2b_compare.py` | decision support for choices settled in the summer |
| `tools/effort_smoke_check.py` (and its test function in `tests/test_reasoning_settings.py`) | checker for the gpt-oss effort smoke, which was dropped. The rest of that test file stays: it covers `cluster-experimenting/reasoning_settings.py`, which every run still calls |
| `cluster-experimenting/submit_with_resume.sh` | only forwarded to `submit_with_rtx.sh`, and submitted the dropped extension models too |
| `.claude/agents/experiment-runner.md` | a local smoke agent; laptop runs are not supported |
| `paper/figures/mechanism_validate_plan.png`, `solve.png`, `simulate.png`, `token_quadrant.png`, `visible_mode_succ.png` | June PNGs; the paper uses the PDFs |
| `domains-hard/`, `domains-hard-vd-a/`, `domains-hard-vd-b/` (403 files), `tools/build_hard_fixtures.py`, `tools/_hard_items.py`, `tools/_enhsp_variants.py`, `tests/test_hard_items.py` | the new item kinds of plan step D1b: built, never run on a model, in none of the three questions. The record of what they were, their sha256 values and how to rebuild them stays in `reference/d1b_harder_items.md` |

### These files deliberately keep the old paths (2026-11-25)

Same rule as before: **do not repair them.**

| file | stale path it cites | why it stays |
|---|---|---|
| `pddl_eval/control_prompts.py`, `tools/reanalysis/rq1_metrics.py` | `development/control_prompt_fix_plan.md`, `development/roadmap.md` | inside the frozen package `825dab63…` |
| `development/reference/control_prompt_fix_prereg.md` | `development/control_prompt_fix_plan.md`, `roadmap.md` | a registration |
| `cluster-experimenting/submit_with_rtx.sh`, `cluster-experimenting/run_condition_vllm_rtx.sbatch` | `development/control_prompt_fix_plan.md` | in use by the matched run on 2026-11-25; their comments are corrected after that run is submitted |
| `development/reference/d1b_harder_items.md`, `reference/weakness_action_plan.md`, `reference/reanalysis_breakdowns_cost.md`, `reference/tool_call_vs_final_output_grading.md` | the deleted fixture trees and scripts | tier rule: a file in `reference/` is not rewritten |
| `paper/supplement_source.tex` | labels and section names of `paper/main.tex` as it was at `3044981` | raw material moved out of the paper, kept word for word |

## The replan of 2026-11-22

After Omer's advisor meeting (ICAPS 2027, three research questions, the thesis first)
the plan became `roadmap.md`. The files below were **last present at their old paths at
commit `edb7267`**; read or restore one with

```
git show edb7267:<old path>
git checkout edb7267 -- <old path>
```

| old path | what happened | why |
|---|---|---|
| `development/weakness_action_plan.md` | moved to `development/reference/weakness_action_plan.md` | no longer the plan, but its step labels (A1, B1 to B5, C1 to C5, D1a to D5e, E1 to E7, F1 to F3) are cited across `NUMBERS.md`, the drafts, the logs and `tools/reanalysis/c4_select_transcripts.py`, and its §5 says where each weakness ends. Read it as a record, never as a to-do list |
| `development/handoff_20261109.md` | deleted | the 2026-11-09 work list followed the earlier plan. What still matters moved into `STATUS.md` (open PRs, the frozen check, data in a fresh checkout, hygiene); the 2026-11-09 decisions are in `paper_notes_discussions.md` |
| `development/draft_E1_research_questions.md` | deleted | the open question it held (RQ1 to RQ6 against a two-gate framing) was settled by the advisors: the three questions of `roadmap.md` §2 |

Later the same day Omer confirmed that work outside the three questions is dropped, not
parked. Three more files went; they were **last present at commit `8dce9b6`** (same two
commands, with `8dce9b6`):

| old path | what happened | why |
|---|---|---|
| `development/draft_D1f_extension_prereg.md` | deleted | the prereg draft of the extension (new model families, the thinking-on rerun, harder items, the Corrêa follow-up runs). Never frozen, nothing ran from it, and no new runs are planned |
| `development/draft_tracking_proposal.md` | deleted | the tracking design behind PR #132, which is closed; the plan is tracked in `STATUS.md` |
| `development/advisor_brief.md` | deleted | the one-page brief written for the advisors before the meeting of 2026-11-22. The meeting answered or overtook its questions |

**Evening of 2026-11-22, after the paper rewrite was merged (PR #139).** `development/`
was cut to what is still acted on. The files below were **last present at their old paths
at commit `fbac233`**.

| old path | what happened | why |
|---|---|---|
| `development/draft_B1_B2_related_work.md` | moved to `development/reference/` | its text is in the paper; its §3 is the check behind every reference |
| `development/draft_B3_B5_methods.md` | moved to `development/reference/` | its paragraphs and appendix are in the paper; kept for their grounding |
| `development/draft_D5_cost_and_correa.md` | moved to `development/reference/` | the verified Corrêa facts; cited by `tools/d5a_pilot.py` and `tools/claude_api_batch.py` under the old path (left as written) |
| `development/draft_release_licence_models.md` | moved to `development/reference/` | the licence research behind PR #134 |
| `development/draft_C4_transcripts.md` | deleted | the example transcripts were not used; the paper shows one test item per task in a table. `tools/reanalysis/c4_select_transcripts.py` still names it and can redraw them |
| `development/reference/journal_decisions_memo.md` | deleted | the journal pivot of 2026-08, overtaken by ICAPS 2027; it also carried a stale trial count (227k for 273,600) |

## Checkpoints pruned, 2026-11-09

Omer (2026-11-09): keep the full-corpus checkpoints, remove the outdated ones. Every
file under `checkpoints/` was dated by the commit that added it and by the newest file
inside the zip, and each trials or overlay zip was compared (sha256 per member) with
the copy in `results/`. The full-corpus zips all match their `results/` trees and stay;
see PR #129 ("checkpoints: remove outdated zips") for the full table. **The four files
deleted here were last present at commit `9c18949`**; get one back with

```
git show 9c18949:<path> > <file>    # read it (the zips are binary, so write to a file)
git checkout 9c18949 -- <path>      # restore it into the tree
```

| deleted path | added | what it held | why it went |
|---|---|---|---|
| `checkpoints/sweep5v2-live/pddl_copilot_sweep5v2_live.pptx.zip` | `edec72a` 2026-06-02 | the sweep-5v2 deck, built 2026-06-01 | runner `success` figures from before the 2026-07-17 regrade and the 2026-09-07 delivered reframe; `NUMBERS.md` says per-cell numbers are never copied from a deck. Rebuild with `build_deck.py --config checkpoints/sweep5v2-live/deck_config.py` (the config stays) |
| `checkpoints/sweep6-live/pddl_copilot_sweep6_live.pptx.zip` | `edec72a` 2026-06-02 (touched `2a1298c` 2026-06-16) | the sweep-6 (anonymized) deck, built 2026-06-02 | same as above; config `checkpoints/sweep6-live/deck_config.py` stays |
| `checkpoints/contamination-live/pddl_copilot_contamination_live.pptx.zip` | `edec72a` 2026-06-02 | the June canonical-vs-anonymized contamination deck | the contamination figures now come from T7 (`tools/reanalysis/`, `NUMBERS.md` Study 1 block). Cited by `paper_notes_discussions.md` 2026-06 entry (append-only, left as is) and as the example `--out` path in the analyzer skill's `build_compare_deck.py` section (the script creates the folder) |
| `checkpoints/contamination-live/build_contamination.py` | `edec72a` 2026-06-02 | the one-off `.local/` builder of that deck | nothing else uses it; `build_compare_deck.py` is the maintained builder |

The folder `checkpoints/contamination-live/` is gone with them. The other untracked
files in the laptop's `checkpoints/` (`rq-sweep5v2/*.pptx`, `rq-sweep5v2/plots-unified/*.png`,
`sweep6-live/.DS_Store`) were never in git and were not touched.

**One more, same day** (decision 16 of `handoff_20261109.md`, the paper-branch item).
The unified-deck PDF went after the `paper/main.tex` Results comment stopped citing
it. **It was last changed at `a966f0e`** (unchanged from then until its removal); get it
back with `git show a966f0e:<path> > <file>`.

| deleted path | added | what it held | why it went |
|---|---|---|---|
| `checkpoints/rq-sweep5v2/pddl_copilot_rq_sweep5v2_unified.pdf` | `a966f0e` 2026-07-24 | a 59-page PDF export (LibreOffice, 2026-06-15; read with `pdfinfo`) of the June unified findings deck (`rq_deck.py --think unified`; `paper_notes_discussions.md` 2026-06-10 entry) | the deck's "locked" mechanism-layer values are replaced by the `NUMBERS.md` block "Study 1 — main sweep figures" (`tools/reanalysis/s1_*.py`); the only live citation, the `main.tex` Results comment, now points there. `rq_deck.py` still writes its decks to `checkpoints/rq-sweep5v2/` as an output folder (left as is); `CHANGELOG.md`, `paper_notes_discussions.md` and `reference/weakness_consolidated.md` name the folder in append-only or record text (left as is) |

The folder `checkpoints/rq-sweep5v2/` is now empty in git.

## Results moved out of the repo, 2026-10-10

`results/` is gitignored, so these moves are not in git history; this table is the
record. Omer approved them on 2026-10-10. Nothing was deleted. The moved folders are
sync mirrors, smoke tests, a quarantined run and a discarded run; no paper number,
script or skill reads them, and the canonical corpora (`results/sweep5v2-live`,
`results/sweep6-live`, zipped in `checkpoints/`) hold the same main-sweep data in full.
A README in each cold-storage folder describes its contents.

**Laptop** (`~/personal/pddl-copilot-experiments`):

| old path | new path | size |
|---|---|---|
| `results/sweep5-cluster-20260601/slurm_vllm_Qwen3_5_0_8B_off_tools_all_minimal_sweep5v2.v0220-bak` | `results/vllm0220-backup/` (same name; kept in the repo, read by `tools/reanalysis/04_equivalence.py` after PR #120) | 285 MB |
| `results/sweep5-cluster-20260601/slurm_vllm_Qwen3_5_0_8B_off_tools_all_minimal_sweep5v2.v0220-2nd-bak` | `results/vllm0220-backup/` (same name) | 288 MB |
| `results/sweep5-cluster-20260530` | `~/cold-storage/pddl-copilot-experiments/results/sweep5-cluster-20260530` | 2.8 GB |
| `results/sweep5-cluster-20260601` (rest) | `~/cold-storage/pddl-copilot-experiments/results/sweep5-cluster-20260601` | 4.5 GB |
| `results/sweep56-cluster-20260529` | `~/cold-storage/pddl-copilot-experiments/results/sweep56-cluster-20260529` | 1.4 GB |
| `results/sweep56-cluster-20260531` | `~/cold-storage/pddl-copilot-experiments/results/sweep56-cluster-20260531` | 4.1 GB |
| `results/sweep56-cluster-20260601` | `~/cold-storage/pddl-copilot-experiments/results/sweep56-cluster-20260601` | 1.6 GB |
| `results/sweep56-cluster-20260602` | `~/cold-storage/pddl-copilot-experiments/results/sweep56-cluster-20260602` | 0.9 GB |
| `results/sweep7` | `~/cold-storage/pddl-copilot-experiments/results/sweep7` | 0.2 GB |

Restore one: `mv ~/cold-storage/pddl-copilot-experiments/results/<name> results/`.

**Cluster** (`omereliy@slurm.bgu.ac.il:~/pddl-copilot-experiments`). Its `results/` holds the
original run folders, which all stay; only these moved:

| old path | new path (on the cluster) | size |
|---|---|---|
| `results/slurm_vllm_{gemma4_26b-a4b,Qwen3_5_9B,qwen3_6_35b}_off_tools_all_minimal_delivered-rerun-smoke` (3) | `~/cold-storage/pddl-copilot-experiments/results/` (same names) | 104 MB |
| `results/slurm_vllm_gemma4_26b-a4b_off_tools_all_neutral_delivered-rerun-neutral-smoke` | same folder | 2.5 MB |
| `results/slurm_vllm_{Qwen3_5_9B,qwen3_6_35b}_on_no-tools_decoupled-thinkon-smoke{,-sim}` (4) | same folder | 14 MB |
| `checkpoints/sweep6-anon-precleanup-20260528-084917Z` (the paused anonymized run quarantined on 2026-05-28) | `~/cold-storage/pddl-copilot-experiments/checkpoints/` | 1.2 GB |

Restore one: `mv ~/cold-storage/pddl-copilot-experiments/<path> ~/pddl-copilot-experiments/<path>` on the cluster.

Docs and code comments that cite these paths (reference docs, append-only logs,
docstrings) were left as they are; this table resolves them.

## The cut of 2026-10-10 (read this first)

On 2026-10-10 `development/` was cut to the docs the current work needs (Omer: avoid
confusion). The `archive/` tier no longer exists. **Every file deleted then was last
present at commit `1fee730`**; get one back with

```
git show 1fee730:<path>            # read it
git checkout 1fee730 -- <path>     # restore it into the tree
```

So any `development/archive/...` path in the tables further down, in the append-only
logs or in a pinned script now resolves to `1fee730`. Code comments that cite these
paths were left as they are (never repair a path inside a pinned script).

**Moved to `reference/` on 2026-10-10** (finished, but still a source for numbers,
code or decisions; `git log --follow` gives their history):

| old path | new path |
|---|---|
| `development/delivered_rerun_traceability.md` | `development/reference/delivered_rerun_traceability.md` |
| `development/journal_decisions_memo.md` | `development/reference/journal_decisions_memo.md` |
| `development/reanalysis_breakdowns_cost.md` | `development/reference/reanalysis_breakdowns_cost.md` |
| `development/reanalysis_planbench.md` | `development/reference/reanalysis_planbench.md` |
| `development/reanalysis_statistics.md` | `development/reference/reanalysis_statistics.md` |
| `development/reanalysis_transcripts.md` | `development/reference/reanalysis_transcripts.md` |
| `development/weakness_consolidated.md` | `development/reference/weakness_consolidated.md` |

**Deleted on 2026-10-10** (60 files; last present at `1fee730`):

- `development/`: `consistency_read_E_drafts.md`, `consistency_read_findings.md`, `delivered_rerun_handoff.md`, `review_round_handoff.md`
- `development/archive/cost-breakdowns/`: `EXPLAINER_eli8.md`, `SAMPLE_REDUCTION.md`, `SUMMARY.md`, `cheap_model_cost_slides.pptx`, `cheap_model_cost_slides.py`
- `development/archive/decoupled/`: `decoupled_rollup.py`, `decoupled_run_handoff.md`, `decoupled_run_staging.md`, `iter2_execution_plan.md`, `simulate_decisions_and_next_steps.md`, `with_tools_grading_surface_probe.py`
- `development/archive/frontier/`: `frontier_budget_probe_handoff.md`, `frontier_haiku_phase_plan.md`, `frontier_rerun_handoff.md`, `frontier_with_tools_ladder.md`, `with_tools_probe_findings.md`
- `development/archive/ntster/`: `ntster_h4_partial_readout_20260822.md`, `ntster_submit_window_decisions.md`
- `development/archive/paper-june/`: `GOALS.md`, `HANDOFF.md`, `REVIEW_AND_REWRITES.md`
- `development/archive/paper-june/automated-platforms-review/iter1/`: `iter1_action_plan.md`, `iter1_review_synthesis.md`, `paper_submitted.pdf`, `scholarsreview_res.pdf`, `stanfordreview_res.pdf`
- `development/archive/paper-june/automated-platforms-review/iter2/`: `iter2_action_plan.md`, `iter2_review_synthesis.md`, `stanfordAAAI.md`, `stanfordneuroIPS.md`
- `development/archive/planbench/`: `PLANBENCH_HANDOFF_v2.md`, `PLANBENCH_HANDOFF_v3.md`, `PLANBENCH_WT_FINAL_PHASE_HANDOFF.md`, `PLANBENCH_WT_HANDOFF.md`, `PLANBENCH_WT_NEXT_STEPS_HANDOFF.md`, `planbench_frontier_haiku_nt.md`, `planbench_v1_results.md`, `planbench_verification_20260730.md`, `planbench_wt_calibration_20260730.md`, `planbench_wt_calibration_run2_20260801.md`, `planbench_wt_paper_integration_plan.md`, `planbench_wt_significance_brief.md`
- `development/archive/plans-executed/`: `FRAMEWORK_EXTENSION_PLAN.md`, `decoupled_budget_plan.md`, `dev_docs_refactor_plan.md`, `doc_cleanup_plan.md`, `q1_grader_plan.md`, `simulate_normalizer_fix_plan.md`
- `development/archive/status-snapshots/`: `journal_narrative_proposal.md`, `journal_phase0_handoff.md`, `next_steps_after_inflight_runs.md`, `roadmap_eval_and_paper_completion.md`
- `development/reference/`: `CHANGELOG-archive.md`, `baseline_comparison_tool_use_benchmarks.md`, `decision_audit_grading_and_frontier.md`, `frontier_rerun_framework_decision.md`

What replaced the live ones: `review_round_handoff.md` and `delivered_rerun_handoff.md`
→ `STATUS.md` and `weakness_action_plan.md`; `consistency_read_findings.md` and
`consistency_read_E_drafts.md` → their open items (held rows E3a, E3b, E8b and group F)
are in `weakness_action_plan.md` step E7.

---

## The reorganisation of 2026-08-29

The `development/` tree was reorganised into three tiers on 2026-08-29 (rationale:
`archive/plans-executed/dev_docs_refactor_plan.md`). Live docs and code were repointed at the same time.

**The append-only logs were deliberately NOT rewritten** — `CHANGELOG.md`,
`reference/CHANGELOG-archive.md`, and `paper_notes_discussions.md` are append-only by
house rule and may cite pre-reorg paths as historical provenance. **This table is how
you resolve those.** If a path in a dated log entry does not exist, look it up here.

Every move below was made with `git mv`, so `git log --follow <new-path>` gives the
full history.

## Tier meaning

| tier | rule |
|---|---|
| `development/` root | **live** — part of work that is still open |
| `development/reference/` | **stable spec or guide** — accurate, but never a status |
| `development/archive/` | **provenance only** — never a status, never a number, never a next action |

## Renames

Rows marked *(08-29 second wave)* were moved after the nt-ster H4 run closed on the same
day, in the same tier scheme — see the note at the foot of this file.


| old path | new path |
|---|---|
| `development/CHANGELOG-archive.md` | `development/reference/CHANGELOG-archive.md` |
| `development/archive/PLANBENCH_HANDOFF_v2.md` | `development/archive/planbench/PLANBENCH_HANDOFF_v2.md` |
| `development/archive/decoupled_budget_plan.md` | `development/archive/plans-executed/decoupled_budget_plan.md` |
| `development/archive/frontier_haiku_phase_plan.md` | `development/archive/frontier/frontier_haiku_phase_plan.md` |
| `development/archive/frontier_with_tools_ladder.md` | `development/archive/frontier/frontier_with_tools_ladder.md` |
| `development/archive/q1_grader_plan.md` | `development/archive/plans-executed/q1_grader_plan.md` |
| `development/archive/simulate_normalizer_fix_plan.md` | `development/archive/plans-executed/simulate_normalizer_fix_plan.md` |
| `development/archive/with_tools_probe_findings.md` | `development/archive/frontier/with_tools_probe_findings.md` |
| `development/baseline_comparison_tool_use_benchmarks.md` | `development/reference/baseline_comparison_tool_use_benchmarks.md` |
| `development/cluster_user_guide.md` | `development/reference/cluster_user_guide.md` |
| `development/contamination_probe_plan.md` | `development/reference/contamination_probe_plan.md` |
| `development/cost-breakdowns/EXPLAINER_eli8.md` | `development/archive/cost-breakdowns/EXPLAINER_eli8.md` |
| `development/cost-breakdowns/SAMPLE_REDUCTION.md` | `development/archive/cost-breakdowns/SAMPLE_REDUCTION.md` |
| `development/cost-breakdowns/SUMMARY.md` | `development/archive/cost-breakdowns/SUMMARY.md` |
| `development/cost-breakdowns/cheap_model_cost_slides.pptx` | `development/archive/cost-breakdowns/cheap_model_cost_slides.pptx` |
| `development/cost-breakdowns/cheap_model_cost_slides.py` | `development/archive/cost-breakdowns/cheap_model_cost_slides.py` |
| `development/decision_audit_grading_and_frontier.md` | `development/reference/decision_audit_grading_and_frontier.md` |
| `development/decoupled/decoupled_rollup.py` | `development/archive/decoupled/decoupled_rollup.py` |
| `development/decoupled/decoupled_run_handoff.md` | `development/archive/decoupled/decoupled_run_handoff.md` |
| `development/decoupled/decoupled_run_staging.md` | `development/archive/decoupled/decoupled_run_staging.md` |
| `development/decoupled/iter2_execution_plan.md` | `development/archive/decoupled/iter2_execution_plan.md` |
| `development/decoupled/simulate_decisions_and_next_steps.md` | `development/archive/decoupled/simulate_decisions_and_next_steps.md` |
| `development/decoupled/with_tools_grading_surface_probe.py` | `development/archive/decoupled/with_tools_grading_surface_probe.py` |
| `development/frontier_rerun_framework_decision.md` | `development/reference/frontier_rerun_framework_decision.md` |
| `development/frontier_rerun_handoff.md` | `development/archive/frontier/frontier_rerun_handoff.md` |
| `development/grading_artifacts_findings.md` | `development/reference/grading_artifacts_findings.md` |
| `development/journal_narrative_proposal.md` | `development/archive/status-snapshots/journal_narrative_proposal.md` |
| `development/journal_phase0_handoff.md` | `development/archive/status-snapshots/journal_phase0_handoff.md` |
| `development/next_steps_after_inflight_runs.md` | `development/archive/status-snapshots/next_steps_after_inflight_runs.md` |
| `development/ntster_h4_partial_readout_20260822.md` | `development/archive/ntster/ntster_h4_partial_readout_20260822.md` |
| `development/ntster_h4_prereg.md` | `development/reference/ntster_h4_prereg.md` |
| `development/ntster_h4_prereg_decisions.md` | `development/reference/ntster_h4_prereg_decisions.md` |
| `development/ntster_submit_window_decisions.md` | `development/archive/ntster/ntster_submit_window_decisions.md` |
| `development/planbench/PLANBENCH_HANDOFF_v3.md` | `development/archive/planbench/PLANBENCH_HANDOFF_v3.md` |
| `development/planbench/PLANBENCH_WT_HANDOFF.md` | `development/archive/planbench/PLANBENCH_WT_HANDOFF.md` |
| `development/planbench/PLANBENCH_WT_NEXT_STEPS_HANDOFF.md` | `development/archive/planbench/PLANBENCH_WT_NEXT_STEPS_HANDOFF.md` |
| `development/planbench/planbench_frontier_haiku_nt.md` | `development/archive/planbench/planbench_frontier_haiku_nt.md` |
| `development/planbench/planbench_v1_results.md` | `development/archive/planbench/planbench_v1_results.md` |
| `development/planbench/planbench_verification_20260730.md` | `development/archive/planbench/planbench_verification_20260730.md` |
| `development/planbench/planbench_wt_calibration_20260730.md` | `development/archive/planbench/planbench_wt_calibration_20260730.md` |
| `development/planbench/planbench_wt_calibration_run2_20260801.md` | `development/archive/planbench/planbench_wt_calibration_run2_20260801.md` |
| `development/planbench/planbench_wt_prereg.md` | `development/reference/planbench_wt_prereg.md` |
| `development/planbench/planbench_wt_prereg_decisions.md` | `development/reference/planbench_wt_prereg_decisions.md` |
| `development/planbench/planbench_wt_significance_brief.md` | `development/archive/planbench/planbench_wt_significance_brief.md` |
| `development/remaining_work_20260811.md` | `development/STATUS.md` |
| `development/roadmap_eval_and_paper_completion.md` | `development/archive/status-snapshots/roadmap_eval_and_paper_completion.md` |
| `development/sweep_prompt_bank_design.md` | `development/reference/sweep_prompt_bank_design.md` |

## Pre-existing dangling paths, also resolved

These were already broken before the reorg (cited but not present) and now point at
real files:

| cited as | actually at |
|---|---|
| `development/FRAMEWORK_EXTENSION_PLAN.md` | `development/archive/plans-executed/FRAMEWORK_EXTENSION_PLAN.md` — deleted in `ec22cbe` (2026-04-30), **restored from git 2026-08-29** because `EXPERIMENTS_FLOW.md` cites it for the "PR-3 drift from spec" rationale, the only record of the PR-3 domain-substitution reasoning |
| `development/frontier/with_tools_probe_findings.md`, `development/with_tools_probe_findings.md` | `development/archive/frontier/with_tools_probe_findings.md` |
| `development/frontier/frontier_haiku_phase_plan.md` | `development/archive/frontier/frontier_haiku_phase_plan.md` |
| `development/PLANBENCH_HANDOFF_v2.md` / `_v3.md` | `development/archive/planbench/` |
| `development/planbench_v1_results.md` | `development/archive/planbench/planbench_v1_results.md` |
| `development/decoupled_budget_plan.md` | `development/archive/plans-executed/decoupled_budget_plan.md` |
| `development/decoupled_run_staging.md` | `development/archive/decoupled/decoupled_run_staging.md` |
| `development/sweep_prompt_redesign_handoff.md` | **no successor file** — folded into `development/reference/sweep_prompt_bank_design.md` in `b82f590`; `pddl_eval/prompts.py` was repointed there |

## Never committed — do not go looking

| cited as | status |
|---|---|
| `development/ntster_h4_slot_recommendations.md` | user-local scratch (the 34-agent evidence workflow behind the nt-ster prereg). Never entered the repo; not recoverable from git. The citation in `ntster_h4_prereg.md` is annotated to say so |
| `development/INVESTIGATION_vllm_oom_thinkon_20260511.md`, `SUBMISSION_STRATEGY_PROPOSAL.md`, `qwen3_6_35b_validate_plan_tool_inversion.md`, `sweep4_plan_new_prompts.md`, `sweep4_fr_pivot.md` | cited only from append-only log entries; not present and not restored. Treat the log entry itself as the record |

## The frozen analysis scripts deliberately keep pre-reorg paths

`tools/ntster_common.py`, `ntster_f_gate.py`, `ntster_h4.py` and `ntster_factorial.py`
each cite `development/ntster_h4_prereg.md` in a docstring or in the `prereg` field of
their JSON output. That path now resolves to `development/reference/ntster_h4_prereg.md`.

**Do not repair them.** All four are frozen and pinned by sha256 in the prereg (§8 item 9
and its 08-29 addendum); their bytes are the audit trail that the analysis which produced
the H4 verdict is the analysis that was registered. Editing a docstring changes the hash
and silently voids that guarantee, which is a far worse outcome than a stale path in a
comment. This table is how you resolve them.

The same applies to any archived doc under `archive/` — #95's rule was to repair live
docs and code, not to rewrite archived bodies.

## nt-ster H4 line — second wave, 2026-08-29

The four rows above moved after the run closed (all six units PASS, paper-level branch
PASS). The prereg pair went to `reference/` as the design of record, matching the
PlanBench prereg pair; the superseded partial readout and the spent submit-window
decisions went to `archive/ntster/`. The live doc for the line is
`ntster_h4_final_readout_20260829.md`, which stays at the root because the paper
integration it specifies is still open.

## Third wave — documentation cleanup, 2026-09-18

Plan and Omer's approval ("ok all"): `archive/plans-executed/doc_cleanup_plan.md`. By 09-18 every line of work
below had closed, so root no longer meant *live* for these files. All moves are
`git mv`; no body text was changed. This supersedes the sentence above that says the
nt-ster final readout "stays at the root": its paper integration closed on 09-13.

| old path | new path |
|---|---|
| `development/title_abstract_candidates.md` | `development/reference/title_abstract_candidates.md` |
| `development/frontier_budget_probe_prereg.md` | `development/reference/frontier_budget_probe_prereg.md` |
| `development/frontier_budget_probe_readout.md` | `development/reference/frontier_budget_probe_readout.md` |
| `development/frontier_budget_probe_handoff.md` | `development/archive/frontier/frontier_budget_probe_handoff.md` |
| `development/iss024d_parity_prereg.md` | `development/reference/iss024d_parity_prereg.md` |
| `development/job2_delivered_reframe_worknote.md` | `development/reference/job2_delivered_reframe_worknote.md` (named a worknote, but `NUMBERS.md` cites its §2 and §6, and `archive/` may never hold a number) |
| `development/ntster_h4_final_readout_20260829.md` | `development/reference/ntster_h4_final_readout_20260829.md` |
| `development/sonnet_wt_vs_haiku_e2e_memo.md` | `development/reference/sonnet_wt_vs_haiku_e2e_memo.md` |
| `development/tool_call_vs_final_output_grading.md` | `development/reference/tool_call_vs_final_output_grading.md` |
| `development/planbench/planbench_wt_results_20260803.md` | `development/reference/planbench_wt_results_20260803.md` |
| `development/planbench/PLANBENCH_WT_FINAL_PHASE_HANDOFF.md` | `development/archive/planbench/PLANBENCH_WT_FINAL_PHASE_HANDOFF.md` |
| `development/planbench/planbench_wt_paper_integration_plan.md` | `development/archive/planbench/planbench_wt_paper_integration_plan.md` |
| `development/dev_docs_refactor_plan.md` | `development/archive/plans-executed/dev_docs_refactor_plan.md` |
| `development/doc_cleanup_plan.md` | `development/archive/plans-executed/doc_cleanup_plan.md` (moved with the last cleanup PR, once executed) |
| `paper/HANDOFF.md` | `development/archive/paper-june/HANDOFF.md` |
| `paper/GOALS.md` | `development/archive/paper-june/GOALS.md` |
| `paper/REVIEW_AND_REWRITES.md` | `development/archive/paper-june/REVIEW_AND_REWRITES.md` |
| `paper/automated-platforms-review/` (iter1 + iter2, moved as one directory so the relative links inside it survive) | `development/archive/paper-june/automated-platforms-review/` — moved in the rewrites PR, after its open items were carried into `STATUS.md` N3/N4 and `paper_notes_discussions.md` 2026-09-18. The three iter-1 review PDFs have been 0-byte files since they were committed; `iter1_review_synthesis.md` is the only record of those reviews |

`development/planbench/` is now empty and gone. The three `paper-june/` files are
June-era records: they name dead branches, quote numbers from the stale corpus mirror,
and `GOALS.md` lines 95–102 hold a `cp … main.tex` command that would overwrite the
manuscript. **Never follow them.**

### These files deliberately keep the old paths (second block)

Same rule as the nt-ster scripts above: **do not repair them.**

| file | stale path it cites | why it stays |
|---|---|---|
| `tools/budget_probe_analysis.py`, `tools/_run_manifest.py`, `tools/e2e_regrade.py`, `tools/frontier_runner.py`, `tools/claude_api_batch.py`, `tests/test_budget_probe_analysis.py` | `development/frontier_budget_probe_prereg.md` | pinned by sha256 in that prereg's "Freeze record (2026-09-10)". All hashes re-checked 09-18 after the move: they still match |
| `tools/e2e_regrade.py`, `.claude/skills/analyzer/scripts/e2e_overlay.py` | `development/tool_call_vs_final_output_grading.md` | same freeze record |
| `tools/claude_api_batch.py` | `paper/REVIEW_AND_REWRITES.md` §7A | same freeze record |
| `tools/claude_api_batch.py` (2026-11-09) | line numbers in the budget-probe prereg's traceability map, `tools/reanalysis/bc_cost_price_ratio.py` (until PR #131), `draft_B3_B5_methods.md:508-509`, `reference/reanalysis_breakdowns_cost.md:992,995` | edited after the freeze by PR #131 (D5a thinking mode). The prereg's recorded sha `a56ccfe2…` is the file at `bbcf111` (unchanged on `main` through `f909e58`); read those line numbers from `git show bbcf111:tools/claude_api_batch.py`. The default request is byte-identical (8 full builds compared). PR #131 updated the two line references in `bc_cost_price_ratio.py` (not hash-pinned) to the new file; the others stay as written |
| `tools/iss024d_parity.py` | `development/iss024d_parity_prereg.md` (docstring and a printed report line) | not hashed, but it is the executed analysis of a prereg; left byte-identical so a rerun prints what the 07-17 report printed |
| `planbench/analysis/verify_promotion.py`, `planbench/engine.py`, `planbench/requirements-wt.txt` | `planbench_wt_results_20260803.md` (by old path or bare name) | the analysis layer was promoted byte-faithful (ISS-026) and its MANIFEST check depends on that |
| `results/planbench/wt-anthropic-20260801/README.md` | `development/planbench/planbench_wt_results_20260803.md` | part of the committed data archive; the archive is left exactly as published |
| everything already under `archive/` and `reference/`, including the files moved in this wave | bare names and pre-move paths | tier rule: moving a file in is fine, rewriting its body is not |

## 2026-12-13: the 8-page text becomes the paper (Omer)

| old path | new path |
|---|---|
| `paper/main_8page.tex` | `paper/main_with_notes.tex` (with its comments and note macros) and `paper/main.tex` (the same text without them) |
| `paper/main.tex` (the long text) | `paper/main_long.tex` |
| `paper/main_with_notes.tex` (the long text with notes) | `paper/main_long_with_notes.tex` |

In every log entry, handoff, review and script written before this date, `paper/main.tex`
means the long text and `main_8page.tex` the 8-page text. Scripts that name `paper/main.tex`
in a docstring were left as they are (`tools/reanalysis/rq1_tex.py` is part of a hashed
package); the code paths that read the long text's tables were moved to `main_long.tex`
(`hosted_compact_table_tex.py`, the copy markers of `supplement.tex`, four tests).


## 2026-12-15: outdated copies of the paper deleted (Omer: "delete other copies of main.tex that are outdated")

| deleted | last commit that holds it | what to use |
|---|---|---|
| `paper/main_long.tex` (the long text without notes) | `89dc166` | `paper/main_long_with_notes.tex`, the same text with the notes |
| `paper/draft_prose_2026-12-01.tex` (the prose draft of 2026-12-01) | `f19fb0b` | nothing; the paper is `paper/main.tex` |

| new | what it is |
|---|---|
| `paper/main_roni_comments_2026-12-14.tex` | the 8-page text as Roni and his AI helper commented on it, frozen for reference |

The code that read the long text's tables now reads `main_long_with_notes.tex`
(`hosted_compact_table_tex.py`, `hosted_paper_figures.py`, the copy markers of
`supplement.tex`, three tests). `tests/test_paper_copies.py` no longer compares two copies
of the long text. Scripts of hashed packages that name `main_long.tex` or `paper/main.tex`
in a docstring were left as they are.


## 2026-12-15: the reset (Omer: "we freeze the aaai work with tag and main gets a fresh start")

Everything that this reset removed from `main` is at the git tag
`aaai27-freeze-2026-12-15`. Read a file with `git show aaai27-freeze-2026-12-15:<path>`.

| removed from `main` | what to use now |
|---|---|
| `development/paper_notes_discussions.md`, `paper_outline.md`, `OPEN_ISSUES.md`, `unified_run_design.md`, the two handoffs, `icaps_review_consolidated_2026-12-13.md`, `roni_comments_2026-12-15.md` | the roadmap doc linked from `development/STATUS.md` |
| `development/reference/`, except the files listed in `development/README.md` | the tag |
| `development/token_consumption/` (generated figures) | the tag; `tools/reanalysis/token_consumption.py` writes them again |

Two plan files written on the same day, `development/ijcai_approaches_2026-12-15.md` and
`development/ijcai_run_design_2026-12-15.md`, became tabs of the roadmap doc and were
deleted. They are not under the tag.
