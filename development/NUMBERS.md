# NUMBERS.md — the one lookup before you quote a figure

**Purpose.** Several headline figures exist at more than one value across the docs,
because a reading was revised after the first write-up. Every stale value is
banner-marked where it lives, but that means trusting a banner in each of six files.
This table replaces that: **one row per figure, the frozen value, where it is
provenanced, and the readings it replaces.**

**Rule.** Before any figure enters the paper or the outline, check it here. If it is not in this file, run `/verify-claims` against the corpus the figure belongs to: `results/hosted-*` for the gateway runs (the paper's lead data since 2026-12-05), `results/delivered-rerun` and `results/matched-run` for the cluster block, `results/control-promptfix` for the control, and `results/sweep5v2-live` with `*_sweep6` for the May sweep. Never use a sync mirror such as the old `results/sweep5-cluster-20260530` (moved out of the repo on 2026-10-10, `MOVES.md`). The blocks dated up to 2026-08-29 were re-verified against their provenance files on that date; later blocks give their own provenance.

**Where the paper's figures are.** Search for the heading text; line numbers move.

Lead data (Results, RQ1 to RQ3), the gateway runs:
- "Hosted frontier runs" (GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5)
- "Hosted open models" (six hosted open-weight models)
- "PlanBench through the gateway"
- "Token consumption of the hosted runs" and "Output cap and response time"
- "Hosted simulate, the answers that are not an exact trace" and "Hosted simulate with `total-cost` ignored" (post hoc, in no tex)
- "Hosted simulate, two recounts" (the rule on length waived; what differs in the first state and under which version of the prompt; post hoc, in no tex)
- "Four counts after the reviews" (called and no right result; the planner's inputs on IPC 2026; checking against VAL; simulate and the cap; post hoc, in no tex)
- "IPC 2026 numeric track" (solve on 260 numeric instances, three frontier and three hosted open models; registered; in tex since 2026-12-12 as outline bullets and Table `tab:ipc26`, branch `paper/ipc26-bullets`)

Supporting block (Local Models), the cluster runs:
*(Mark added 2026-12-12, nothing below is rewritten: on Omer's word the cluster runs are out of the paper. The subsection Local Models, its six tables and three figures left `paper/main.tex` on branch `paper/intro-paragraphs`. The blocks listed here stay as the record of those runs; where a block's heading says "in tex", that is the state before this mark.)*
- "Matched run" and "RQ1 solve and simulate on the matched run"
- "Delivered rerun — readout", "Delivered rerun — descriptive secondary analyses", "RQ1 metrics", "RQ2 metrics" and "RQ3 metrics"

Supplement: "Study 1" (the May sweep), "Corrected-prompt control", "Claude run — Haiku 5.5 and Sonnet 5.5" (direct API), "PlanBench — with-tools arm" (the filed study), "nt-ster H4", and the pilots ("RQ3 pilot", "JSON constraint pilot").

**Branch names in this file are provenance.** A hash written as "`paper/aaai27` `<hash>`"
was made on the old paper branch. That branch was merged into `main` by PR #101
(2026-09-18, merge commit, not squashed) and deleted, so every such hash is reachable on
`main`. Docs cited by bare name moved on 2026-09-18; `MOVES.md` "Third wave" resolves them.

*Simulate, 2026-12-07 (Omer): the simulate grade is the exact trace in every table and figure of the paper. A "states" figure (share of states right, strict or lenient) is never a simulate score; the blocks that carry such columns are marked, and for the hosted runs the description of the answers that are not exact is the block "Hosted simulate, the answers that are not an exact trace".*

*Last refreshed: 2026-11-09 (three generated additions, in no tex yet: call-state flips between the main sweep and the rerun, T8c; Haiku 4.5 tool arm on the renamed corpus, frontier contamination block; KCL VAL on the Claude solve plans, next to the C1 VAL block, which finds a case fault in the answer key; then plan step C3: two generated sub-blocks, the Study 1 breakdowns by `tools/reanalysis/s1_breakdowns_md.py` and the Study 2 part 1 tables by `tools/reanalysis/s2_gen_md.py`; no existing row changed; later the same day, generated post hoc ISS-028 and ISS-029 lines beside the delivered-rerun readout, both run on the laptop with the pinned ground-truth cache and the raw Haiku trials). Before that: 2026-11-08 (frontier contamination block, Sonnet 4.6 by the T7 method; T7 marked as in the tex). Before that: 2026-10-27 (VAL cross-check block, plan step C1; Study 1 block: main-sweep calling, tool-verified, unaided and contamination figures, the clustered tests and the mixed-model refit, and the replication table; plan step C2). Before that: 2026-10-09 (delivered-rerun readout block). Before that: 2026-10-03 (PlanBench equivalence + post hoc regrade rows; consistency-read figures; Gemma-prefix warning). Before that: 2026-09-18 (doc cleanup: provenance paths repointed after the moves, the note above added, the budget-probe row now names its readout; no figure changed). Earlier the same day (abstract cross-check block added: the four abstract figures + the Gemma invocation counts, verified for `paper/aaai27` `b27ef23`). 2026-09-14 (serving-environment block: tex pushed + Overleaf-synced, disclosure kept per Omer). 2026-09-13 (housekeeping: the "Single-tool suite — per-cell figures" block replaces the "to be pinned as Job 2 writes" placeholder; Job 2 tex note updated to pushed. Earlier the same day — nt-ster block: tex cross-check rows + factorial row extended as Job 3 landed and was pushed; frontier budget probe row frozen).*

## PlanBench — with-tools arm (CLOSED 2026-08-06/11; Act 4)

Provenance for all rows: `reference/planbench_wt_results_20260803.md`.
Binding constraints on use: the first-draw rule (deviation row 1 of the results doc
above) and Amendment M in `reference/planbench_wt_prereg.md` (GPT-4 is a published
reference line, not a comparator arm).

| figure | **quote this** | line | do NOT quote |
|---|---|---|---|
| clean WT accuracy | **68.3** [64.5, 71.9], 410/600 — *first-draw* | L23, L103 | **69.7** (last-attempt reading, L17) |
| clean WT paired Δ vs matched-NT | **+20.5pp**, b=202/c=79, McNemar **p=1.38e-13** | L23 | **+21.8pp**, p=2.7e-15 (last-attempt, L32) |
| Mystery WT | **71.8** [68.1, 75.3] vs NT **0.0** — paired Δ +71.8pp | L19, L30 | — |
| bare-NT clean | **43.8** [39.9, 47.8], 263/600 — CI-disjoint above GPT-4 | L108, L196 | — |
| GPT-4 reference line (2023, published grader) | clean **34.3** [30.6, 38.2]; Mystery **4.3** | L102, L198 | — *(reference line, never a comparator)* |
| matched-NT stripped-block regrade | **4.3** [3.0, 6.3], 26/600 | L254 | graded **0.0** — carries the injection caveat |
| formalization_match | clean **96.3** [94.5, 97.6] · Mystery **97.8** [96.3, 98.7] | L147 | — |

The first-draw-vs-last-attempt split is Omer's 2026-08-06 call ("the 1 pt is not
worth the ambiguity"). Cause: 18 instances were re-attempted on a resume and are
effectively best-of-2 while every other instance is single-shot; first-draw counts
the re-draws as failures. Full derivation: results doc deviation row 1 (L293).

### Added 2026-10-03 — PlanBench equivalence test and post hoc regrade (tex PR #114)

Provenance: `reference/reanalysis_planbench.md`; scripts `tools/reanalysis/planbench_equivalence_tost.py`, `planbench_corrected_extractor.py` (re-run 2026-10-02).

| figure | **quote this** | do NOT quote |
|---|---|---|
| clean-vs-Mystery WT paired gap (primary, first-draw) | **3.5 pp Mystery-above**, b = 119 / c = 140, McNemar **p = 0.214**; 90% CI **[−7.9, +0.9]**; discordance 43.2% | 2.2 pp, b = 119 / c = 132, p = 0.449 (last-attempt) |
| paired equivalence test on that gap (prereg-named, exploratory comparison; computed 2026-10-02, declared deviation) | ±7.5: **criterion not met (unresolved)**, TOST **p = 0.068**; ±10: **criterion met**, **p = 0.008** | "within / well inside the ±7.5 margin"; last-attempt p = 0.022; the word "equivalent" |
| corrected-extractor cells (**POST HOC**, always beside the primary) | BW NT **47.8** [43.9, 51.8] 287/600; BW WT **70.2** [66.4, 73.7] 421/600 first-draw; Mystery NT **4.3** [3.0, 6.3] 26/600; Mystery WT **94.3** [92.2, 95.9] 566/600 | BW WT 71.5 (last-attempt); Mystery WT 94.0 (first-block rule); "above 90%" as an estimate; any corrected figure as a headline |
| corrected-extractor paired contrasts (**POST HOC**) | BW WT vs NT **+22.3 pp**, 207/73, p = 5.1e−16; Mystery WT vs NT **+90.0 pp**, 541/1, p = 7.5e−161; BW WT vs Mystery WT **24.2 pp Mystery-above**, 28/173, p = 1.0e−26, criterion not met at ±7.5 or ±10 | last-attempt variants; block-only rows |
| instance files | **602 files** (501 + 101), **600 asked** (file 1 of each directory is the worked example); rename check 602/602 | "501 instance files" as the whole set |

## Frontier e2e — delivered vs tool-verified

Provenance: `reference/sonnet_wt_vs_haiku_e2e_memo.md` (canonical corpus, variant 11,
`e2e_strict`). **Delivered is the primary surface**; tool-verified is the mechanism
layer (journal memo §3 / D-J2).

| figure | **quote this** | do NOT quote |
|---|---|---|
| solve delivered, with tools | **95.0** [88.8, 97.8] — *both* Sonnet and Haiku; tool-verified 100.0, gap **+5.0pp** | **13.5% — RETRACTED**, an overlay grading artifact |
| simulate delivered, with tools | **bounds, not points**: Sonnet **[49.0, 62.0]**, Haiku **[52.0, 64.0]** | **0% — RETRACTED**, same artifact |
| simulate delivered↔tool-verified gap | ≈37–50pp Sonnet · ≈33–45pp Haiku (length-driven) | a single pooled "≈35–45" figure |
| simulate, no-tools | **bounds after 07-15 de-censoring** (pooled table 07-17): Sonnet canonical ⟨41.7, 61.3⟩ (c59/300), anon ⟨36.3, 57.7⟩ (c64/300); Haiku canonical ⟨38, 68⟩ (c30/100) | **[0, 100]** (pre-de-censoring memo row) and **45.0 / 38.3 exact points** (in the pre-reframe tex; reproduce from no sanctioned artifact — see `reference/job2_delivered_reframe_worknote.md` §3(e)) |
| validation tasks (vd/vp/vplan) | gap ≈0.0pp; delivered ≈ tool-verified | — |

The retracted 13.5 / 0.0 pair is the single most dangerous stale number in the tree:
it was published in earlier drafts before the overlay bug was found. Anything quoting
a frontier solve or simulate figure below ~90 / outside those bands is pre-retraction.

## Frontier contamination — Claude Sonnet 4.6, unaided (added 2026-11-08; in tex via PR #123)

Provenance: `tools/reanalysis/05_frontier_contamination.py`, output
`tools/reanalysis/out/05_frontier_contamination.md`, over `results/sonnet-frontier/sweep5v2`
(canonical) and `results/sonnet-frontier/sweep6` (anonymized): no-tools `success`, which is
the delivered score on every task except simulate; 4,560 trials each side, every key shared.
Method = T7 in the Study 1 block (`04_equivalence.py` `tost`, unchanged): paired on the exact
trial key, a 90% cluster-robust interval with the wider of domain (k=20) and problem
clustering governing, criterion met when the interval lies inside ±5. Post hoc: the tex's
earlier test was whether two separate Wilson intervals overlap. simulate is left out because
its stored `success` is the retired strict grade (the 45.0 / 38.3 row above).

| figure | **quote this** | do NOT quote |
|---|---|---|
| solve, Δ anonymized − canonical | **−0.33 pp, 90% [−10.59, +9.93]** (domain-governed), 28.7 vs 28.3 → **criterion not met (unresolved)** | **[−6.0, +5.3]** (an unclustered paired 95% interval from the 2026-11-08 discussion; it ignores the domain clustering); "equivalent"; "no memorization on solve" |
| validate_domain · validate_problem · validate_plan | **−1.94 [−4.67, +0.78]** met (ceiling, 93.6%) · **+0.83 [−1.33, +3.00]** met · **+0.03 [−1.17, +1.24]** met (ceiling, 97.3%) | validate_plan at 97.3% as "high-headroom" (it is a ceiling under the T7 rule) |
| pooled | four exact tasks **−0.05 [−0.99, +0.89]**, met (ceiling: 91.1%, and 3,000 of the 4,260 trials are validate_plan) | the tex's former "pooled \|Δ\| = 0.5" (it pooled the retired simulate grade: −0.48 over five tasks) |
| single solve answers that change under renaming | **75 of 300 (25.0%)**: 38 right→wrong, 37 wrong→right; **39 of 100** problems change their number of solved wordings | "39% of answers flip" (39 counts problems, not answers) |
| baselines for that 25% (in no tex yet) | identical prompt sent again: **1.1%** of answer pairs differ (validate_plan valid plans, 34/2,988; validate_domain 0/600), canonical; 2.9% and 2.7% anonymized. Wording changed, same names (solve): **8.0%** canonical (24/300), 14.7% anonymized | the validation-task rate as the solve noise floor (an easier task; no exact solve repeats exist) |
| solve per domain (15 trials a side) | down: blocksworld **11→3**, miconic 15→8, sailing 7→0; up: tpp **0→6**, farmland 3→8, satellite 3→8, gardening 6→11. **No domain survives Holm over the 20** (smallest adjusted p 0.156; exact McNemar, which ignores clustering) | any single domain as a memorization finding: with one renaming per domain, memorization cannot be told apart from a harder renaming |

**Warning (2026-11-09):** the solve rows above use the stored grade, which rejects some correct canonical answers (a case fault in pyval; counts in "VAL on the Claude solve plans" below). The renamed side is not affected, so the stored Δ is biased toward zero.

### Added 2026-11-09: Claude Haiku 4.5 with tools, renamed − canonical (in no tex yet)

Provenance: `tools/reanalysis/06_frontier_tools_contamination.py`, output
`tools/reanalysis/out/06_frontier_tools_contamination.md`, over
`results/haiku-frontier/sweep5v2-with-tools` (canonical) and `results/haiku-frontier/sweep6-with-tools`
(renamed; run 2026-07-12, never reported before). Variant 11, 1,520 trials a side, every key shared.
Method = T7, unchanged (`04_equivalence.tost`), on both surfaces: tool-verified (`success`) and
delivered (overlay `e2e_strict`, pairs determinate on both sides). Post hoc and descriptive.

<!-- gen:06_frontier_tools_contamination -->
| figure | **quote this** | do NOT quote |
|---|---|---|
| Haiku 4.5 with tools, renamed − canonical, tool-verified, per task (n = 100 / 120 / 200 / 1,000 / 100) | solve 100.0 → 100.0, +0.00 [+0.00, +0.00] criterion met (ceiling: low information); validate_domain 98.3 → 99.2, +0.83 [-1.71, +3.37] criterion met (ceiling: low information); validate_problem 96.5 → 97.0, +0.50 [-1.35, +2.35] (problem) criterion met (ceiling: low information); validate_plan 98.9 → 98.4, -0.50 [-1.05, +0.05] criterion met (ceiling: low information); simulate 97.0 → 98.0, +1.00 [-0.73, +2.73] criterion met (ceiling: low information) | "equivalent"; any of these as a memorization test: the tool arm sits at a ceiling, so a met criterion carries little information |
| same, delivered (`e2e_strict`, pairs determinate on both sides) | solve 95.0 → 97.0, +2.00 [-2.95, +6.95] **criterion not met (unresolved)**; validate_domain 98.3 → 99.2, +0.83 [-1.71, +3.37] criterion met (ceiling: low information); validate_problem 96.5 → 96.5, +0.00 [-2.03, +2.03] (problem) criterion met (ceiling: low information); validate_plan 98.8 → 98.4, -0.40 [-0.94, +0.14] criterion met (ceiling: low information); simulate 59.0 → 55.4, -3.61 [-12.77, +5.54] **criterion not met (unresolved)**. Censored pairs left out: simulate 17, every other task 0 | simulate delivered as a point rate (it is bounded: see the table in `06_frontier_tools_contamination.md`) |
| pooled, 5 tasks | tool-verified 98.5 → 98.4, -0.13 [-0.62, +0.36], criterion met (ceiling: low information); delivered 96.0 → 95.7, -0.27 [-1.11, +0.58], criterion met (ceiling: low information) (1,000 of the 1,520 trials are validate_plan) | none |
| settings, canonical vs renamed cell | same model, sdk 0.109.2, temperature, max_iterations, tool filter, prompt style, variant and key set; max tokens not in the meta, same default per task and the same truncation pattern (19 vs 19 rows, all simulate). Mismatches: none. Rows re-run on resume: canonical simulate depot p01 (first run: exception, stored: ok; 2 snapshots) | none |
<!-- /gen:06_frontier_tools_contamination -->

## Job 2 — the delivered surface (batches 1+2, 2026-09-07/08)

Provenance: `reference/job2_delivered_reframe_worknote.md` §2 (verdict table, derived from
`results/derived/e2e_overlay/pooled_e2e_table.csv`, 2026-07-17) and §8 (batch-2
tables). Tex: `paper/aaai27` `125cc7a` + `dbea3d7` (pushed 2026-09-08, Overleaf `cbc45b7`). Notation: Wilson `[a, b]`; censoring bounds `⟨a, b⟩`, never resolved.

| figure | **quote this** | do NOT quote |
|---|---|---|
| open-roster availability verdicts, think=off, delivered (sweep5v2-live, v11–13) | **13/25 cells UNDECIDED**; headline ≥9B: vd FAV/FAV/FAV (9B/Gemma/35B); vp FAV / knife-edge (fails √2.7) / UNDECIDED; vplan UNDECIDED ×3; solve exploratory-FAV (9B, +0.9pp margin) / UNDECIDED / UNDECIDED; simulate UNDECIDED ×3 | the memo's "exactly 2/25 UNDECIDED" (mode-pooled computation) |
| 9B validate_domain delivered | **⟨99.7, 100.0⟩** (359/360, c1) vs unaided 25.6 | — |
| gemma validate_plan, canonical delivered | **⟨6.6, 99.6⟩** (c2790/3000), UNDECIDED; the −67pp harm is a **mechanism-layer** claim | "−67pp delivered" |
| gemma validate_plan, full-storage rerun (iss024d, think=on) | delivered **⟨30.0, 63.1⟩** vs tool-verified 0.9 — separate apparatus, within-corpus only | as a resolution of the canonical cell |
| frontier NT simulate, v11 slice (funnel NEED line) | Sonnet **⟨34, 53⟩** (c19/100); Haiku **⟨38, 68⟩** (c30/100) | 45.0 / 38.3 exact points (retired) |
| frontier CALL rate, with-tools plain, every task | **100.0%** both tiers | — |
| delivered cost-of-pass multiplier, pooled ≥9B, tl-ster ÷ nt-neut (canonical) | solve **0.65–1.64×**; vd 2.81–2.91×; vp 4.41–4.86×; vplan 4.11–5.16×; simulate not identified | the mechanism-layer 0.3–0.4× as a delivered figure |
| frontier delivered cost-of-pass, solve | Sonnet **3.1×** (18.6K vs 6.0K tokens/pass); Haiku **6.1×** (48.5K vs 8.0K). Caveat (2026-11-09): the unaided side counts passes by the stored grade, which the pyval case fault (ISS-027) lowers; under VAL more unaided answers pass (Sonnet 28.7 → 32.7%, Haiku 22.0 → 25.0%), so the unaided tokens per pass would fall and both multipliers would rise. Not recomputed; counts in "VAL on the Claude solve plans" below | — |
| frontier delivered cost-of-pass, simulate | Sonnet ⟨83.5K, 105.7K⟩ vs NT ⟨9.8K, 15.3K⟩ (**5.5–10.8×**); Haiku ⟨72.9K, 89.7K⟩ vs ⟨7.7K, 13.8K⟩ (5.3–11.6×) | — |
| validate_domain balanced accuracy, delivered, steered arm | 9B **⟨100, 100⟩**; Gemma **⟨92.2, 95.0⟩**; 35B **⟨82.7, 99.2⟩** vs unaided 53.3 / 74.0 / 64.7 (plain: ⟨99.2,100⟩ / ⟨87.3,94.2⟩ / ⟨77.2,97.5⟩) | mechanism-layer 95–100 as delivered |
| PlanBench funnel stages (Haiku WT, n=600) | clean FORMALIZE 96.3 → CALL 100 → plan found 69.7 → delivered **68.3** (first-draw); Mystery 97.8 → 100 → 95.3 → **71.8** | last-attempt 69.7 delivered |
| frontier budget probe (RATIFIED 2026-09-12; in tex 5466cb6, Overleaf d922237; readout: `reference/frontier_budget_probe_readout.md`) | Sonnet: LEN-FIT **16/25** (64.0% [44.5, 79.8]) vs ET-FAIL **7/19** (36.8% [19.1, 59.0]), one-sided Fisher **p = 0.069** → PARTIAL (criterion not met); Haiku: **12/17** (70.6% [46.9, 86.7]) vs **1/12** (8.3% [1.5, 35.4]), **p = 0.0011** → H1; Haiku DECLINE **0/14**; delivered at 64K WT/NT: Sonnet **70 [60.4, 78.1] / 44 [34.7, 53.8]** (Δ +26 pp), Haiku **65 [55.3, 73.6] / 58 [48.2, 67.2]** (Δ +7 pp); tool-arm final turns at 64,000: **0** both tiers (NT: 1 Sonnet, 2 Haiku); censored at 262,144 chars: 0; cost **$40.68**; reference anatomy Sonnet 49/25/4/0/0/3/19/0, Haiku 52/17/1/1/2/14/12/1; canonical cells ⟨49, 62⟩ / ⟨52, 64⟩ UNCHANGED | the pre-retry readout (identical counts, superseded); the 65,536 budget and $217 cap; any pooling of probe rows with canonical cells |
| open-roster unaided simulate, canonical corpus, both reasoning modes (verified 2026-09-19) | **0/3,000 format-exact on the shared-budget corpus** (10 no-tools cells × 300, strict `success`, `results/sweep5v2-live/slurm_vllm_*_no-tools/trials.jsonl`; failure mix 1,772 `truncated_no_answer` · 1,202 `format_parse_fail` · 26 `result_mismatch`). Always carry the qualifier; the capability figure is the decoupled control, 22–40% content-correct at ≥4B | a bare "0/3,000" or "0%" read as a capability floor |

### Added 2026-10-03 — figures changed by the consistency read (tex PR #111)

Provenance: `results/derived/e2e_overlay/pooled_e2e_table.csv` (corpus `iss024d-e2e-live`, simulate, plain arm) and the frontier rows above.

| figure | **quote this** | do NOT quote |
|---|---|---|
| open-weight delivered simulate, rerun apparatus, upper end | **at most 21%** (Gemma ⟨6.0, 20.7⟩; 4B ⟨8.3, 10.7⟩, 9B ⟨12.0, 16.7⟩, 35B ⟨12.7, 13.7⟩ from 25+7, 36+14, 18+44, 38+3 of 300) | "at most 17%" (ignored Gemma) |
| frontier delivered vs verified | delivered at **two thirds** of the verified rate or less (64/97 = 0.66 Haiku high end; 62/99 = 0.63 Sonnet) | "half that or less" |
| rerun simulate mechanism layer, plain arm | **63.0 / 82.7 / 44.0 / 92.3%** (4B / 9B / Gemma / 35B; 189, 248, 132, 277 of 300) | the 3-model list "63, 83, 92%" |

<!-- gen:iss027_mech -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** Gemma plain 44.0% (132 of 300) reads 45.3% (136 of 300, +4 trials) with plan names case-folded. On the same corpus Qwen3.5-4B simulate steered 73.3 → 73.7 (+1); Gemma-26B simulate steered 92.0 → 93.0 (+3) move as well. The plain-arm values of Qwen3.5-4B, Qwen3.5-9B, Qwen3.6-35B in this row do not move.
<!-- /gen:iss027_mech -->

**Warning (2026-10-02).** `pddl_eval/scoring.py` on `harness/delivered-rerun` (PR #113) strips a leaked Gemma channel prefix before extraction. The pinned `tools/e2e_regrade.py` imports those functions, so re-running it on the canonical Gemma tool cells now gives different delivered solve numbers from the frozen rows in this file. The frozen rows stay; any regenerated Gemma figure is a new reading and needs its own row.

## Study 1 — main sweep figures (added 2026-10-27; T7 in tex via PR #123 (2026-11-08), the rest in no tex yet)

Plan step C2 (`weakness_action_plan.md` §4 C; settles C9 and C13). Study 1 is the main
sweep: canonical corpus `results/sweep5v2-live`, with the anonymized twin
`results/sweep6-live` for the contamination rows only. Headline models Qwen3.5-9B,
Gemma-26B (`gemma4_26b-a4b`) and Qwen3.6-35B, thinking off unless a row says otherwise.
Arms: **unaided** = the no-tools cell, wordings v11–13; **plain** = the tools cell, v11–13;
**steered** = the tools cell, v14–16. Trials per arm: solve 300, validate_domain 360 (300
valid + 60 invalid), validate_problem 600, validate_plan 3,000, simulate 300, over 20
domains. The six headline cells have 0 torn lines and 0 infrastructure-failure rows. The
canonical Qwen3.5-9B tool cells were served by vLLM 0.22.0 ("Serving environment" below).

**Provenance (all re-run 2026-10-27).**

- `tools/reanalysis/01`–`04` (the Reproduce section of `reference/reanalysis_statistics.md`):
  15/15 reproduction checks match, and every output is identical to the committed
  `tools/reanalysis/out/` (the two CSVs differ only in line endings). T1, T5, T6 and T7
  below come from these scripts.
- Calling, correct given a call (T2, T3) and validate_domain balanced accuracy (T4):
  `tools/reanalysis/s1_calling.py` (writes `out/s1_calling_sweep5v2-live.csv`) and
  `s1_extra.py`; the tables are rendered by `s1_gen_md.py`. What they compute: rows =
  `common.load_cell("sweep5v2-live", model, think, True)` filtered on the task and on
  `variant in NEUT` (plain) or `in STER` (steered). Calling = mean of `called`, which is
  the harness `tool_selected` (the task's own tool was called: a planner for solve, the
  validator of the same name for validate_*, `get_state_transition` for simulate).
  Interval = `common.cluster_boot(values, domains)`. Correct given a call = the same over
  the called rows, on `mech`. Balanced accuracy = mean of the two class accuracies (valid =
  problems `p01`–`p05`, invalid = `domain_neg`), interval from resampling the 20 domains
  with `numpy.random.default_rng(20261002)`, 10,000 draws. These calling rates reproduce
  all 7 rows of the tex `tab:decomp` and the counts of the Abstract block.
- Replication (T8) through the frozen rerun package itself, read-only:
  `tools.delivered_rerun.run.load_all(constants.REGISTERED, results/delivered-rerun,
  results/sweep5v2-live)`, then `analysis.parity` and `analysis.part_c_parity` (package
  hash `822aace…` as frozen; the grading step was not run). All 30 + 12 rows equal the
  readout (`tools/reanalysis/s1_parity_rederive.py <out.json>`). The calling column of
  T8a (`s1_calling_rerun_vs_main.py <out.json>`) is descriptive, not a registered test: same loader,
  paired `tool_selected` differences, `stats.cluster_bootstrap(..., 0.90, 20)`.

**Rules for this block.**

- **Surface = mechanism layer only.** Tool arms: `success` = tool-verified (the tool was
  called and its result matched the oracle). Unaided arm: `success` = the harness's
  online grade of the model's own full answer. Both are exact on every row. Study 1's
  delivered surface (the overlay's `e2e_strict` bounds, `reanalysis_statistics.md`
  Table 3) is retired for the open models and is not carried here.
- **Never pooled with Study 2**, and no rerun figure stands in for a cell of this block.
  T8 only sets the two side by side.
- **At-cap and grading.** An unaided answer cut by the output budget counts as a failure
  (`truncated_no_answer`), so the unaided simulate 0.0 cells always carry the qualifier of
  the Job 2 row ("0/3,000 format-exact on the shared-budget corpus"). The unaided grade
  here is the harness online grade, not the Study 2 delivered grader: on the same rerun
  rows, unaided solve is 9.7–10.7% online (T8b) and 21.3–25.3% delivered (readout E2).
  Never set a T1 unaided figure against a Study 2 delivered figure.
- **Intervals.** Single rates: domain-cluster percentile bootstrap, 95% (k = 20, 10,000
  resamples, seed 20261002; `02_rates.csv` `boot_domain_*`). Where a rate is exactly 0 or
  100% the bootstrap has zero width and the Wilson 95% interval is shown instead, marked
  †. Paired contrasts: the wider of the domain (k = 20) and problem cluster-robust t 95%
  intervals; domain governs unless marked "(problem)". The paper's Wilson × √2.7
  intervals ignore the domain clustering and are two to five times too narrow on
  validate_plan single rates (reanalysis item 1).
- Never take a figure from `summary_*.json` (n = 0 stub rows for the condition that did
  not run).

| figure | **quote this** | source | do NOT quote |
|---|---|---|---|
| Gemma validate_plan calling, plain → steered | **20.7% (622/3,000) → 93.6% (2,808/3,000)**, 95% [9.0, 34.1] → [84.0, 100.0]; correct given a call 99.2% / 98.9%; 0 successes without a call | T2; same counts as the Abstract block row 2 | the Wilson interval [19.3, 22.2] as its uncertainty (ignores the domains) |
| Gemma validate_plan availability, tool-verified | **−67.3 pp** [−79.7, −54.8] (87.8 unaided → 20.6 tool-verified), Holm p 1.5e−08 at m = 30. **Tool-verified only** | T5; reanalysis Table 2 | "−67 pp" as a delivered harm or a headline (Study 2 R1: delivered +0.9 [−1.2, 2.9]) |
| Gemma validate_plan steering, tool-verified | **+72.0 pp** [57.5, 86.5] | T5; equals the nt-ster block's "+72.0pp with tools" | — |
| paired verdicts, headline, think=off | **19 of 30** contrasts significant (18 favorable, plus the Gemma validate_plan harm); **all 19 survive Holm at m = 30**, two only just (9B validate_plan availability p_adj 0.046; Gemma validate_domain availability 0.050). At m = 60 those two and 35B validate_plan steering (0.063) drop; the other 16 survive every family up to m = 200. The m = 60 family counted the delivered surface, now retired, so the family size the paper uses is still to be decided | T5; reanalysis items 2 and 4, Table 5 | the "stricter than Bonferroni" argument for the √2.7 rule; 9B validate_plan steering (+2.9 [−0.6, +6.3]) as favorable; 35B validate_plan availability (−8.7 [−19.0, +1.5]) as significant |
| mixed model, Gemma validate_plan steered vs plain | **log-odds +7.80, SE 0.29, 95% [7.23, 8.37]** (maximum likelihood, random intercept per instance; profile [7.25, 8.40]); with domain clustering the evidence is z ≈ 6 (GEE +3.87 [2.63, 5.12], population-averaged) | T6; reanalysis Table 4 | "+7.5, SD 0.10" (variational fit; the SD is about 3× too small); "the GEE agrees" as one quantity; z = 78 |
| correct given a call, headline, think=off | 95.2% or higher in every cell except 9B simulate **81.2 / 83.3**, 9B validate_problem steered **90.2**, Gemma simulate **92.0 / 90.7** and 35B solve plain **92.6** | T2 | the tex appendix "≥92% throughout, except on 9B simulate" (misses 9B validate_problem steered and Gemma simulate steered); the tex "≥93% for both" on solve and validate_plan (35B solve plain is 92.6) |
| calling under thinking on | validate_plan plain: Gemma **20.7% → 0.6%** (19/3,000), 9B 97.9 → **69.2%** (2,075/3,000), 35B 82.9 → **99.9%** (2,998/3,000) | T3 | — (Study 2 D3 measures this again on the fixed setup) |
| validate_domain balanced accuracy | unaided **53.3 / 74.0 / 64.7** (9B / Gemma / 35B; frozen in the Job 2 block) → tool-verified steered **100.0 / 95.0 / 99.2** (plain 100.0 / 92.5 / 98.0) | T4 | these tool-verified values as delivered |
| contamination, pooled, think=off | **criterion met at ±5 for all five models**; widest Qwen3.5-4B −2.02 [−4.33, +0.29] (90%) | T7 | "equivalent"; the tex `tab:contam` 4B "−2.1" (difference of the rounded rates; the paired Δ is −2.02) |
| contamination, per task, headline | criterion met in 10 of 15 cells, 6 of them on a floor or ceiling (little information); **not met (unresolved) in 5**: validate_domain for all three, validate_problem for 9B and Gemma. Mean \|Δ\| 1.2 (max 3.7) over these 15; 1.1 over all 25 | T7 | "zero CI-disjoint cells" as a per-task null |
| contamination, thinking on, pooled | **not met (unresolved)** for Qwen3.5-4B, 9B, 35B; met on a floor for 0.8B and Gemma | T7 | — |
| replication, tool cells | **25 of 30 met the ±5 criterion** (Gemma 10/10, Qwen 15/20); not met: 9B simulate ×2, 35B solve ×2, 35B simulate plain. By point estimate, 27 of 30 are within ±5 | T8a; frozen in the "Delivered rerun — readout" parity row | "25 of 30 within 5 points" (25 is the equivalence criterion, the point-estimate count is 27); "the rerun reproduces the canonical cells" |
| replication, unaided cells | **11 of 12 met**; 35B validate_domain +8.6 [2.8, 14.7] unresolved | T8b; frozen Part C row | — |
| calling, rerun vs main sweep (descriptive) | within 1 point in 27 of 30 cells; **moved only in the three cells that failed the tool-verified criterion**: 35B solve plain 68.0 → 82.7 (+14.7 [10.7, 19.3]), steered 93.7 → 99.7 (+6.0), 35B simulate plain 76.3 → 99.7 (+23.3 [16.7, 30.7]). Cause not established in this pass (in the main sweep the 35B traced 66 simulate plans by hand without a call; in the rerun the same trials called the tool) | T8a | the 35B "calls the planner on only 68%", or the 9B-vs-35B "size inversion" on solve, without this caveat |
| serving version, paired (reanalysis Table 7) | 0.20.2 − 0.22.0, Qwen3.5-0.8B with tools: **+0.43 [−0.27, +1.13]** (paired, 90%), criterion met; 8 of 10 task × arm cells meet it (10 of 10 against the second 0.22.0 run; the same version run twice: 7 of 10) | `tools/reanalysis/out/04_equivalence.md` (b) | as a replacement for the frozen unpaired row in "Serving environment" (that row stays) |

<!-- gen:iss027_summary -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** Gemma simulate correct given a call reads 95.3 / 94.0 with plan names case-folded (frozen 92.0 / 90.7); see T2.
<!-- /gen:iss027_summary -->

### Study 1 per-cell tables (generated by the scripts above, not transcribed)

Rates in percent; counts in parentheses. † = Wilson 95% (rate exactly 0 or 100%). Every
other single-rate interval is the domain bootstrap 95%.

#### T1. Unaided and tool-verified success (think=off)

`success` per arm; the same rates as `02_rates.csv` (mechanism surface).

| model | task | n per arm | unaided | tool-verified, plain | tool-verified, steered |
|---|---|---|---|---|---|
| Qwen3.5-9B | solve | 300 | 10.7 [6.3, 15.0] (32) | 99.3 [98.0, 100.0] (298) | 100.0 [98.7, 100.0]† (300) |
| Qwen3.5-9B | validate_domain | 360 | 25.6 [17.5, 36.4] (92) | 100.0 [98.9, 100.0]† (360) | 100.0 [98.9, 100.0]† (360) |
| Qwen3.5-9B | validate_problem | 600 | 65.7 [59.2, 71.5] (394) | 95.2 [93.2, 97.2] (571) | 90.2 [83.3, 95.5] (541) |
| Qwen3.5-9B | validate_plan | 3,000 | 79.7 [73.7, 85.5] (2392) | 93.2 [88.2, 97.4] (2795) | 96.0 [91.9, 99.1] (2881) |
| Qwen3.5-9B | simulate | 300 | 0.0 [0.0, 1.3]† (0) | 65.0 [56.3, 72.7] (195) | 83.0 [73.0, 91.7] (249) |
| Gemma-26B | solve | 300 | 7.7 [4.0, 12.0] (23) | 99.3 [98.3, 100.0] (298) | 98.7 [96.3, 100.0] (296) |
| Gemma-26B | validate_domain | 360 | 77.8 [65.6, 88.6] (280) | 97.5 [95.0, 99.4] (351) | 98.3 [96.1, 100.0] (354) |
| Gemma-26B | validate_problem | 600 | 74.8 [68.8, 80.7] (449) | 99.7 [99.2, 100.0] (598) | 100.0 [99.4, 100.0]† (600) |
| Gemma-26B | validate_plan | 3,000 | 87.8 [83.7, 91.4] (2635) | 20.6 [8.9, 33.9] (617) | 92.6 [83.2, 98.7] (2777) |
| Gemma-26B | simulate | 300 | 0.0 [0.0, 1.3]† (0) | 91.7 [86.0, 96.7] (275) | 90.7 [83.0, 97.3] (272) |
| Qwen3.6-35B | solve | 300 | 9.3 [6.3, 12.3] (28) | 63.0 [54.3, 71.7] (189) | 92.0 [87.0, 96.7] (276) |
| Qwen3.6-35B | validate_domain | 360 | 67.8 [56.4, 78.3] (244) | 98.9 [97.2, 100.0] (356) | 99.7 [99.2, 100.0] (359) |
| Qwen3.6-35B | validate_problem | 600 | 75.7 [71.2, 79.8] (454) | 96.8 [95.2, 98.2] (581) | 97.3 [95.5, 99.0] (584) |
| Qwen3.6-35B | validate_plan | 3,000 | 90.9 [87.7, 93.9] (2727) | 82.2 [72.6, 90.6] (2465) | 99.3 [98.7, 99.8] (2978) |
| Qwen3.6-35B | simulate | 300 | 0.0 [0.0, 1.3]† (0) | 74.7 [65.3, 83.0] (224) | 97.0 [93.3, 99.7] (291) |

<!-- gen:iss027_t1 -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** With plan names case-folded, these cells move: Qwen3.5-9B simulate tool-verified plain 65.0 → 65.3 (+1 trial); Qwen3.5-9B solve unaided 10.7 → 11.3 (+2 trials); Gemma-26B simulate tool-verified plain 91.7 → 95.0 (+10 trials); Gemma-26B simulate tool-verified steered 90.7 → 94.0 (+10 trials); Gemma-26B validate_plan tool-verified steered 92.6 → 92.6 (+1 trial). No other cell of this table moves. Counts and method: "ISS-027 post hoc corrections" below.
<!-- /gen:iss027_t1 -->

#### T1b. Qwen3.5-0.8B on validate_domain and validate_problem (think=off; added 2026-11-22; in tex since the placeholders PR)

T1 holds the three ≥9B models. The paper's Supporting Analyses also describe the 0.8B model on these two tasks; the delivered
bounds that used to carry that sentence are retired, so these are the figures to quote. **Do NOT quote** "the 0.8B omits required
arguments on both tasks": it does so on validate_problem only.

<!-- gen:s1_small_model_validation -->
*Generated by `tools/reanalysis/s1_small_model_validation.py`; do not edit between the markers, rerun the script. Qwen3.5-0.8B, main sweep, think=off. Rates as T1 (stored harness grade; 95% domain-cluster bootstrap, counts in brackets). validate_domain pools 5 valid trials for each invalid one, so its pooled rate is not a balanced accuracy.*

| task | unaided | tool-verified, plain | tool-verified, steered | called the validator, plain / steered | trials with a missing-argument error, plain / steered |
|---|---|---|---|---|---|
| validate_domain | 80.8 [75.6, 83.9] (291/360) | 87.5 [76.1, 96.9] (315/360) | 89.2 [76.9, 98.6] (321/360) | 355/360 (98.6%) / 360/360 (100.0%) | 0/360 / 0/360 |
| validate_problem | 51.2 [49.3, 53.3] (307/600) | 26.2 [14.2, 40.0] (157/600) | 18.5 [9.0, 29.3] (111/600) | 572/600 (95.3%) / 600/600 (100.0%) | 375/600 / 470/600 |
<!-- /gen:s1_small_model_validation -->

#### T2. Calling, and correct given a call (think=off)

Calling = `tool_selected`. Correct given a call = tool-verified success among the trials that called. On this layer a trial without a call fails by construction: 0 successes without a call in all 30 cells.

| model | task | calling, plain | calling, steered | correct given a call, plain | correct given a call, steered |
|---|---|---|---|---|---|
| Qwen3.5-9B | solve | 100.0 [98.7, 100.0]† (300/300) | 100.0 [98.7, 100.0]† (300/300) | 99.3 [98.0, 100.0] (298/300) | 100.0 [98.7, 100.0]† (300/300) |
| Qwen3.5-9B | validate_domain | 100.0 [98.9, 100.0]† (360/360) | 100.0 [98.9, 100.0]† (360/360) | 100.0 [98.9, 100.0]† (360/360) | 100.0 [98.9, 100.0]† (360/360) |
| Qwen3.5-9B | validate_problem | 100.0 [99.4, 100.0]† (600/600) | 100.0 [99.4, 100.0]† (600/600) | 95.2 [93.2, 97.2] (571/600) | 90.2 [83.3, 95.5] (541/600) |
| Qwen3.5-9B | validate_plan | 97.9 [94.2, 100.0] (2937/3000) | 100.0 [99.9, 100.0]† (3000/3000) | 95.2 [90.7, 98.6] (2795/2937) | 96.0 [91.9, 99.1] (2881/3000) |
| Qwen3.5-9B | simulate | 80.0 [76.0, 84.0] (240/300) | 99.7 [99.0, 100.0] (299/300) | 81.2 [69.6, 91.5] (195/240) | 83.3 [73.0, 92.3] (249/299) |
| Gemma-26B | solve | 100.0 [98.7, 100.0]† (300/300) | 100.0 [98.7, 100.0]† (300/300) | 99.3 [98.3, 100.0] (298/300) | 98.7 [96.3, 100.0] (296/300) |
| Gemma-26B | validate_domain | 100.0 [98.9, 100.0]† (360/360) | 100.0 [98.9, 100.0]† (360/360) | 97.5 [95.0, 99.4] (351/360) | 98.3 [96.1, 100.0] (354/360) |
| Gemma-26B | validate_problem | 99.8 [99.5, 100.0] (599/600) | 100.0 [99.4, 100.0]† (600/600) | 99.8 [99.5, 100.0] (598/599) | 100.0 [99.4, 100.0]† (600/600) |
| Gemma-26B | validate_plan | 20.7 [9.0, 34.1] (622/3000) | 93.6 [84.0, 100.0] (2808/3000) | 99.2 [97.8, 99.9]‡ (617/622) | 98.9 [98.2, 99.5] (2777/2808) |
| Gemma-26B | simulate | 99.7 [99.0, 100.0] (299/300) | 100.0 [98.7, 100.0]† (300/300) | 92.0 [86.3, 97.0] (275/299) | 90.7 [83.0, 97.3] (272/300) |
| Qwen3.6-35B | solve | 68.0 [60.0, 76.0] (204/300) | 93.7 [89.3, 97.3] (281/300) | 92.6 [86.9, 97.5] (189/204) | 98.2 [96.3, 99.7] (276/281) |
| Qwen3.6-35B | validate_domain | 100.0 [98.9, 100.0]† (360/360) | 100.0 [98.9, 100.0]† (360/360) | 98.9 [97.2, 100.0] (356/360) | 99.7 [99.2, 100.0] (359/360) |
| Qwen3.6-35B | validate_problem | 98.5 [97.8, 99.2] (591/600) | 100.0 [99.4, 100.0]† (600/600) | 98.3 [96.8, 99.5] (581/591) | 97.3 [95.5, 99.0] (584/600) |
| Qwen3.6-35B | validate_plan | 82.9 [73.5, 91.1] (2487/3000) | 99.9 [99.7, 100.0] (2997/3000) | 99.1 [98.4, 99.7] (2465/2487) | 99.4 [98.8, 99.8] (2978/2997) |
| Qwen3.6-35B | simulate | 76.3 [67.0, 84.3] (229/300) | 100.0 [98.7, 100.0]† (300/300) | 97.8 [94.5, 100.0] (224/229) | 97.0 [93.3, 99.7] (291/300) |

‡ Only 13 of the 20 domains have a call in this cell, so the bootstrap runs over 13 clusters.

<!-- gen:iss027_t2 -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** Correct given a call, names case-folded: Qwen3.5-9B simulate plain 81.2 → 81.7 (196/240); Gemma-26B simulate plain 92.0 → 95.3 (285/299); Gemma-26B simulate steered 90.7 → 94.0 (282/300); Gemma-26B validate_plan steered 98.9 → 98.9 (2778/2808). Calling does not change.
<!-- /gen:iss027_t2 -->

#### T3. Calling with thinking on (think=on; plain / steered)

| model | arm | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|
| Qwen3.5-9B | plain | 59.0 [47.7, 69.7] | 99.4 [98.6, 100.0] | 98.7 [97.3, 99.7] | 69.2 [61.7, 76.0] | 94.0 [90.0, 97.3] |
| Qwen3.5-9B | steered | 74.0 [65.3, 82.0] | 98.9 [97.8, 99.7] | 99.0 [98.2, 99.7] | 97.1 [95.9, 98.3] | 99.7 [99.0, 100.0] |
| Gemma-26B | plain | 23.3 [15.7, 31.7] | 52.5 [36.7, 68.1] | 56.0 [43.7, 68.0] | 0.6 [0.0, 1.5] | 53.3 [45.0, 61.7] |
| Gemma-26B | steered | 75.0 [60.3, 88.3] | 90.6 [82.8, 96.7] | 85.0 [74.2, 93.7] | 44.2 [29.6, 59.6] | 98.7 [97.3, 99.7] |
| Qwen3.6-35B | plain | 78.3 [68.3, 87.7] | 100.0 [98.9, 100.0]† | 100.0 [99.4, 100.0]† | 99.9 [99.8, 100.0] | 99.3 [98.3, 100.0] |
| Qwen3.6-35B | steered | 92.0 [86.0, 97.0] | 100.0 [98.9, 100.0]† | 100.0 [99.4, 100.0]† | 99.9 [99.7, 100.0] | 100.0 [98.7, 100.0]† |

Counts behind the quoted cells (validate_plan plain): 9B 2,075/3,000, Gemma 19/3,000, 35B 2,998/3,000. For comparison, think=off: 97.9, 20.7, 82.9 (T2).

#### T4. validate_domain balanced accuracy (think=off)

Mean of the accuracy on the 300 valid and the 60 invalid trials (the fixtures run 5:1, so a constant VALID scores 83.3% pooled and 50% balanced). The 9B tool arms make no error in either class, so their bootstrap has zero width.

| model | unaided | tool-verified, plain | tool-verified, steered |
|---|---|---|---|
| Qwen3.5-9B | 53.3 [48.3, 60.0] (valid 11.7 / invalid 95.0) | 100.0 [100.0, 100.0] (valid 100.0 / invalid 100.0) | 100.0 [100.0, 100.0] (valid 100.0 / invalid 100.0) |
| Gemma-26B | 74.0 [63.3, 84.7] (valid 79.7 / invalid 68.3) | 92.5 [85.0, 98.3] (valid 100.0 / invalid 85.0) | 95.0 [88.3, 100.0] (valid 100.0 / invalid 90.0) |
| Qwen3.6-35B | 64.7 [54.3, 74.8] (valid 69.3 / invalid 60.0) | 98.0 [94.3, 100.0] (valid 99.3 / invalid 96.7) | 99.2 [97.5, 100.0] (valid 100.0 / invalid 98.3) |

#### T5. Paired, domain-clustered, Holm-corrected tests (think=off, mechanism layer)

| model | task | contrast | first → second arm | Δ | clustered 95% CI | p | Holm p, m=30 | after Holm, m=30 | after Holm, m=60 | paper rule × √2.7 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | avail. | 10.7 → 99.3 | +88.7 | [+83.4, +93.9] | 9.1e-19 | 2.6e-17 | FAV | FAV | FAV |
| Qwen3.5-9B | solve | steer. | 99.3 → 100.0 | +0.7 | [-0.7, +2.1] | 0.330 | 1.000 | NS | NS | NS |
| Qwen3.5-9B | validate_domain | avail. | 25.6 → 100.0 | +74.4 | [+64.0, +84.9] | 6.1e-12 | 1.5e-10 | FAV | FAV | FAV |
| Qwen3.5-9B | validate_domain | steer. | 100.0 → 100.0 | +0.0 | [+0.0, +0.0] | 1.000 | 1.000 | NS | NS | NS |
| Qwen3.5-9B | validate_problem | avail. | 65.7 → 95.2 | +29.5 | [+22.2, +36.8] | 6.8e-08 | 1.4e-06 | FAV | FAV | FAV |
| Qwen3.5-9B | validate_problem | steer. | 95.2 → 90.2 | -5.0 | [-10.9, +0.9] | 0.093 | 0.916 | NS | NS | NS |
| Qwen3.5-9B | validate_plan | avail. | 79.7 → 93.2 | +13.4 | [+5.0, +21.9] | 0.004 | 0.046 | FAV | **not significant** | FAV |
| Qwen3.5-9B | validate_plan | steer. | 93.2 → 96.0 | +2.9 | [-0.6, +6.3] | 0.097 | 0.916 | **NS** | NS | FAV |
| Qwen3.5-9B | simulate | avail. | 0.0 → 65.0 | +65.0 § | [+55.9, +74.1] | 5.9e-12 | 1.5e-10 | FAV | FAV | FAV |
| Qwen3.5-9B | simulate | steer. | 65.0 → 83.0 | +18.0 § | [+13.4, +22.6] | 1.4e-07 | 2.5e-06 | FAV | FAV | FAV |
| Gemma-26B | solve | avail. | 7.7 → 99.3 | +91.7 | [+87.3, +96.1] | 1.6e-20 | 4.9e-19 | FAV | FAV | FAV |
| Gemma-26B | solve | steer. | 99.3 → 98.7 | -0.7 | [-2.9, +1.6] | 0.541 | 1.000 | NS | NS | NS |
| Gemma-26B | validate_domain | avail. | 77.8 → 97.5 | +19.7 | [+7.1, +32.4] | 0.004 | 0.050 | FAV | **not significant** | FAV |
| Gemma-26B | validate_domain | steer. | 97.5 → 98.3 | +0.8 | [-0.1, +1.8] | 0.083 | 0.916 | NS | NS | NS |
| Gemma-26B | validate_problem | avail. | 74.8 → 99.7 | +24.8 | [+18.3, +31.3] | 1.7e-07 | 2.8e-06 | FAV | FAV | FAV |
| Gemma-26B | validate_problem | steer. | 99.7 → 100.0 | +0.3 | [-0.1, +0.8] | 0.163 | 1.000 | NS | NS | NS |
| Gemma-26B | validate_plan | avail. | 87.8 → 20.6 | -67.3 | [-79.7, -54.8] | 6.7e-10 | 1.5e-08 | AGAINST | AGAINST | AGAINST |
| Gemma-26B | validate_plan | steer. | 20.6 → 92.6 | +72.0 | [+57.5, +86.5] | 2.8e-09 | 6.1e-08 | FAV | FAV | FAV |
| Gemma-26B | simulate | avail. | 0.0 → 91.7 | +91.7 | [+85.9, +97.5] | 3.0e-18 | 8.3e-17 | FAV | FAV | FAV |
| Gemma-26B | simulate | steer. | 91.7 → 90.7 | -1.0 | [-4.7, +2.7] | 0.577 | 1.000 | NS | NS | NS |
| Qwen3.6-35B | solve | avail. | 9.3 → 63.0 | +53.7 § | [+45.7, +61.7] | 1.8e-11 | 4.2e-10 | FAV | FAV | FAV |
| Qwen3.6-35B | solve | steer. | 63.0 → 92.0 | +29.0 § | [+21.6, +36.4] | 1.1e-07 | 2.1e-06 | FAV | FAV | FAV |
| Qwen3.6-35B | validate_domain | avail. | 67.8 → 98.9 | +31.1 | [+18.4, +43.8] | 6.0e-05 | 9.5e-04 | FAV | FAV | FAV |
| Qwen3.6-35B | validate_domain | steer. | 98.9 → 99.7 | +0.8 | [-0.4, +2.1] | 0.186 | 1.000 | NS | NS | NS |
| Qwen3.6-35B | validate_problem | avail. | 75.7 → 96.8 | +21.2 | [+15.5, +26.8] (problem) | 7.9e-08 | 1.6e-06 | FAV | FAV | FAV |
| Qwen3.6-35B | validate_problem | steer. | 96.8 → 97.3 | +0.5 | [-1.1, +2.1] (problem) | 0.550 | 1.000 | NS | NS | NS |
| Qwen3.6-35B | validate_plan | avail. | 90.9 → 82.2 | -8.7 | [-19.0, +1.5] | 0.090 | 0.916 | **NS** | NS | AGAINST |
| Qwen3.6-35B | validate_plan | steer. | 82.2 → 99.3 | +17.1 | [+7.4, +26.8] | 0.002 | 0.022 | FAV | **not significant** | FAV |
| Qwen3.6-35B | simulate | avail. | 0.0 → 74.7 | +74.7 § | [+65.1, +84.2] | 1.1e-12 | 3.1e-11 | FAV | FAV | FAV |
| Qwen3.6-35B | simulate | steer. | 74.7 → 97.0 | +22.3 § | [+12.8, +31.9] | 1.0e-04 | 0.002 | FAV | FAV | FAV |

**Bold** verdict = differs from the paper rule (Wilson disjointness × √2.7), or lost to Holm. Holm m = 30 = the 30 rows of this table; m = 60 adds the 30 delivered-surface contrasts (`02_contrasts.csv` `holm_p_H60_both`). Exact sign-flip p-values on the 20 domain sums are in `02_contrasts.csv` (`p_signflip_domain`).

§ An input cell did not meet the replication criterion (T8a). Tool-verified, main sweep vs rerun: 9B simulate plain 65.0 vs 68.0, steered 83.0 vs 87.0; 35B solve plain 63.0 vs 82.3, steered 92.0 vs 99.3; 35B simulate plain 74.7 vs 94.0 (steered met: 97.0 vs 95.7). Each § contrast is still a main-sweep measurement; the mark says its size is not reproduced on the fixed setup.

<!-- gen:iss027_t5 -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** Δ with plan names case-folded, point estimates (the clustered intervals and Holm p-values are not recomputed): Qwen3.5-9B solve availability +88.7 → +88.0; Qwen3.5-9B simulate availability +65.0 → +65.3; Qwen3.5-9B simulate steering +18.0 → +17.7; Gemma-26B validate_plan steering +72.0 → +72.0; Gemma-26B simulate availability +91.7 → +95.0; Gemma-26B simulate steering -1.0 → -1.0. No other row of T5 moves.
<!-- /gen:iss027_t5 -->

#### T6. Mixed model: Gemma validate_plan, steered vs plain (think=off, tool-verified)

6,000 trials, 1,000 instances (plan files), 20 domains; success 0.206 → 0.926. Of the 1,000 instances, 571 fail all three plain trials and pass all three steered ones.

| fit | log-odds, steered vs plain | SE | 95% interval | z | what it estimates |
|---|---|---|---|---|---|
| **maximum likelihood, random intercept per instance** (Gauss-Hermite, 200 nodes; the likelihood `lme4::glmer` maximises) | **+7.80** | **0.29** | **[7.23, 8.37]**; profile [7.25, 8.40] | 26.8 | the effect within an instance |
| conditional logistic, stratified on instance | +6.15 | 0.29 | [5.59, 6.72] | 21.2 | within an instance, no distribution assumed for the instance effect |
| GEE, exchangeable, clustered on instance (k = 1,000) | +3.87 | 0.12 | [3.65, 4.10] | 33.5 | population-averaged |
| GEE, exchangeable, clustered on domain (k = 20) | +3.87 | 0.64 | [2.63, 5.12] | 6.1 | population-averaged |
| logistic, domain-cluster-robust SE, t(19) interval | +3.87 | 0.65 | [2.51, 5.24] | 5.9 | population-averaged |
| variational Bayes (the fit the tex quotes, `.local/glmm_feasibility_probe.py`, rerun) | +7.53 | 0.10 (posterior SD) | [7.34, 7.72] | 78.1 | within an instance; **do not quote the SD** |

Maximum-likelihood details: random-intercept SD 2.86; likelihood-ratio χ² 4,410 on 1 df; implied marginal rates 0.204 → 0.931 (observed 0.206 → 0.926); the same estimate to three decimals at 50 and 400 nodes. The same contrast as a paired difference in rate: +72.0 pp, 95% [57.5, 86.5] clustered on domain. The sign and the significance hold under every fit; the size of the log-odds depends on the model (the conditional fit is lower, a sign that a normal instance effect fits all-or-nothing instances poorly).

#### T7. Contamination: anonymized − canonical, unaided (no-tools `success`)

Δ in points, paired on the exact trial key; 90% interval, the wider of domain and problem clustering; criterion met = the whole interval inside ±5 (TOST at α = 0.05). Floor or ceiling = a canonical rate below 10% or above 90%. Per-task rows for the two small models are in `04_equivalence.md`.

| model | cell | think | canonical | anonymized | Δ | governing 90% CI | verdict at ±5 |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | pooled, 5 tasks | off | 45.9 | 45.8 | -0.11 | [-0.55, +0.34] (problem) | **criterion met** |
| Qwen3.5-4B | pooled, 5 tasks | off | 58.2 | 56.1 | -2.02 | [-4.33, +0.29] | **criterion met** |
| Qwen3.5-9B | solve | off | 10.7 | 11.3 | +0.67 | [-2.57, +3.91] (problem) | criterion met |
| Qwen3.5-9B | validate_domain | off | 25.6 | 26.7 | +1.11 | [-4.66, +6.88] | criterion not met (unresolved) |
| Qwen3.5-9B | validate_problem | off | 65.7 | 69.3 | +3.67 | [-1.24, +8.58] | criterion not met (unresolved) |
| Qwen3.5-9B | validate_plan | off | 79.7 | 79.3 | -0.40 | [-2.94, +2.14] | criterion met |
| Qwen3.5-9B | simulate | off | 0.0 | 0.0 | +0.00 | [+0.00, +0.00] | criterion met (floor: low information) |
| Qwen3.5-9B | pooled, 5 tasks | off | 63.8 | 64.2 | +0.35 | [-1.52, +2.23] | **criterion met** |
| Gemma-26B | solve | off | 7.7 | 8.0 | +0.33 | [-3.80, +4.47] | criterion met (floor: low information) |
| Gemma-26B | validate_domain | off | 77.8 | 80.6 | +2.78 | [-2.03, +7.58] | criterion not met (unresolved) |
| Gemma-26B | validate_problem | off | 74.8 | 77.8 | +3.00 | [-1.82, +7.82] | criterion not met (unresolved) |
| Gemma-26B | validate_plan | off | 87.8 | 88.2 | +0.40 | [-2.36, +3.16] | criterion met |
| Gemma-26B | simulate | off | 0.0 | 0.0 | +0.00 | [+0.00, +0.00] | criterion met (floor: low information) |
| Gemma-26B | pooled, 5 tasks | off | 74.3 | 75.2 | +0.90 | [-0.71, +2.51] | **criterion met** |
| Qwen3.6-35B | solve | off | 9.3 | 9.7 | +0.33 | [-3.26, +3.93] | criterion met (floor: low information) |
| Qwen3.6-35B | validate_domain | off | 67.8 | 70.3 | +2.50 | [-4.38, +9.38] | criterion not met (unresolved) |
| Qwen3.6-35B | validate_problem | off | 75.7 | 76.7 | +1.00 | [-1.99, +3.99] | criterion met |
| Qwen3.6-35B | validate_plan | off | 90.9 | 89.0 | -1.87 | [-3.67, -0.07] | criterion met (ceiling: low information) |
| Qwen3.6-35B | simulate | off | 0.0 | 0.0 | +0.00 | [+0.00, +0.00] | criterion met (floor: low information) |
| Qwen3.6-35B | pooled, 5 tasks | off | 75.7 | 74.8 | -0.88 | [-2.22, +0.47] | **criterion met** |
| Qwen3.5-0.8B | pooled, 5 tasks | on | 0.0 | 0.2 | +0.15 | [-0.01, +0.32] | **criterion met (floor: low information)** |
| Qwen3.5-4B | pooled, 5 tasks | on | 19.1 | 14.5 | -4.56 | [-7.87, -1.25] | **criterion not met (unresolved)** |
| Qwen3.5-9B | pooled, 5 tasks | on | 18.4 | 15.7 | -2.68 | [-5.44, +0.08] | **criterion not met (unresolved)** |
| Gemma-26B | pooled, 5 tasks | on | 7.6 | 7.6 | +0.02 | [-1.01, +1.05] | **criterion met (floor: low information)** |
| Qwen3.6-35B | pooled, 5 tasks | on | 74.3 | 71.0 | -3.27 | [-5.07, -1.47] | **criterion not met (unresolved)** |

#### T8a. Replication, tool cells: tool-verified success, delivered rerun vs main sweep

Δ = rerun − main, paired on the trial key (0 unpaired rows); 90% domain-cluster bootstrap; criterion met = interval inside [−5, +5] (prereg §3). The rerun differs from the main sweep in four ways (readout §2: full answer storage, the final-request retry, the leaked-prefix strip, and vLLM 0.20.2 for the 9B), so it is a separate-apparatus replication. The last column is descriptive: calling (`tool_selected`) on both sides, paired Δ with the same bootstrap. The readout's own "invocation" column counts any tool call, not the task's tool, so its rerun values differ from this column in three cells (readout vs here: 35B solve plain 87.7 vs 82.7, 9B simulate plain 81.3 vs 80.7, 9B validate_plan plain 97.9 vs 97.8); counted as any tool call, this run matches the readout in all 30.

| model | task | arm | main sweep | rerun | Δ (rerun − main) | 90% CI | ±5 criterion | calling, main → rerun (Δ) |
|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | plain | 99.3 | 98.7 | -0.7 | [-1.3, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | solve | steered | 98.7 | 100.0 | +1.3 | [+0.0, +3.3] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | validate_domain | plain | 97.5 | 97.8 | +0.3 | [+0.0, +0.8] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | validate_domain | steered | 98.3 | 98.9 | +0.6 | [+0.0, +1.7] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | validate_problem | plain | 99.7 | 99.5 | -0.2 | [-0.7, +0.3] | met | 99.8 → 100.0 (+0.2 [+0.0, +0.5]) |
| Gemma-26B | validate_problem | steered | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | validate_plan | plain | 20.6 | 19.9 | -0.7 | [-1.4, +0.0] | met | 20.7 → 20.0 (-0.7 [-1.5, +0.0]) |
| Gemma-26B | validate_plan | steered | 92.6 | 92.1 | -0.4 | [-1.1, +0.1] | met | 93.6 → 93.1 (-0.5 [-1.1, -0.1]) |
| Gemma-26B | simulate | plain | 91.7 | 90.7 | -1.0 | [-3.3, +1.3] | met | 99.7 → 99.7 (+0.0 [+0.0, +0.0]) |
| Gemma-26B | simulate | steered | 90.7 | 90.7 | +0.0 | [-1.3, +1.7] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | solve | plain | 99.3 | 100.0 | +0.7 | [+0.0, +2.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | solve | steered | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | validate_domain | plain | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | validate_domain | steered | 100.0 | 100.0 | +0.0 | [+0.0, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | validate_problem | plain | 95.2 | 94.8 | -0.3 | [-0.7, +0.0] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | validate_problem | steered | 90.2 | 91.0 | +0.8 | [+0.0, +1.7] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | validate_plan | plain | 93.2 | 92.5 | -0.6 | [-1.2, +0.0] | met | 97.9 → 97.8 (-0.1 [-0.6, +0.5]) |
| Qwen3.5-9B | validate_plan | steered | 96.0 | 96.1 | +0.1 | [-0.2, +0.4] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.5-9B | simulate | plain | 65.0 | 68.0 | +3.0 | [-0.3, +6.7] | **not met (unresolved)** | 80.0 → 80.7 (+0.7 [-1.3, +2.7]) |
| Qwen3.5-9B | simulate | steered | 83.0 | 87.0 | +4.0 | [+1.7, +6.7] | **not met (unresolved)** | 99.7 → 100.0 (+0.3 [+0.0, +1.0]) |
| Qwen3.6-35B | solve | plain | 63.0 | 82.3 | +19.3 | [+14.3, +24.7] | **not met (unresolved)** | 68.0 → 82.7 (+14.7 [+10.7, +19.3]) |
| Qwen3.6-35B | solve | steered | 92.0 | 99.3 | +7.3 | [+3.7, +11.3] | **not met (unresolved)** | 93.7 → 99.7 (+6.0 [+2.7, +9.7]) |
| Qwen3.6-35B | validate_domain | plain | 98.9 | 98.6 | -0.3 | [-1.7, +1.1] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.6-35B | validate_domain | steered | 99.7 | 99.4 | -0.3 | [-1.4, +0.6] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.6-35B | validate_problem | plain | 96.8 | 97.2 | +0.3 | [-0.8, +1.5] | met | 98.5 → 99.3 (+0.8 [+0.2, +1.5]) |
| Qwen3.6-35B | validate_problem | steered | 97.3 | 97.3 | +0.0 | [-1.0, +1.2] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |
| Qwen3.6-35B | validate_plan | plain | 82.2 | 82.4 | +0.2 | [-3.9, +4.3] | met | 82.9 → 83.1 (+0.2 [-3.9, +4.3]) |
| Qwen3.6-35B | validate_plan | steered | 99.3 | 99.1 | -0.1 | [-0.5, +0.2] | met | 99.9 → 100.0 (+0.1 [+0.0, +0.2]) |
| Qwen3.6-35B | simulate | plain | 74.7 | 94.0 | +19.3 | [+11.7, +27.7] | **not met (unresolved)** | 76.3 → 99.7 (+23.3 [+16.7, +30.7]) |
| Qwen3.6-35B | simulate | steered | 97.0 | 95.7 | -1.3 | [-2.3, -0.3] | met | 100.0 → 100.0 (+0.0 [+0.0, +0.0]) |

<!-- gen:iss027_t8a -->
**ISS-027, post hoc (grader case fault; the frozen values above stay).** Tool-verified cells that move with plan names case-folded (point estimates; the paired intervals and the ±5 verdicts are not recomputed): Qwen3.5-9B simulate plain: main 65.0 → 65.3, rerun 68.0 → 68.0, Δ +3.0 → +2.7; Gemma-26B validate_plan steered: main 92.6 → 92.6, rerun 92.1 → 92.1, Δ -0.4 → -0.5; Gemma-26B simulate plain: main 91.7 → 95.0, rerun 90.7 → 93.7, Δ -1.0 → -1.3; Gemma-26B simulate steered: main 90.7 → 94.0, rerun 90.7 → 93.7, Δ +0.0 → -0.3; Qwen3.6-35B simulate plain: main 74.7 → 74.7, rerun 94.0 → 94.7, Δ +19.3 → +20.0; Qwen3.6-35B simulate steered: main 97.0 → 97.0, rerun 95.7 → 96.3, Δ -1.3 → -0.7. Calling does not change.
<!-- /gen:iss027_t8a -->

#### T8b. Replication, unaided cells: harness online grade, rerun Part C vs main sweep (simulate excluded, prereg §2)

| model | task | main sweep | rerun | Δ (rerun − main) | 90% CI | ±5 criterion |
|---|---|---|---|---|---|---|
| Gemma-26B | solve | 7.7 | 9.7 | +2.0 | [+0.0, +4.3] | met |
| Gemma-26B | validate_domain | 77.8 | 79.4 | +1.7 | [+0.0, +3.6] | met |
| Gemma-26B | validate_problem | 74.8 | 76.2 | +1.3 | [-0.5, +3.2] | met |
| Gemma-26B | validate_plan | 87.8 | 88.3 | +0.5 | [-0.6, +1.5] | met |
| Qwen3.5-9B | solve | 10.7 | 10.7 | +0.0 | [-2.7, +2.7] | met |
| Qwen3.5-9B | validate_domain | 25.6 | 26.1 | +0.6 | [-0.3, +1.4] | met |
| Qwen3.5-9B | validate_problem | 65.7 | 65.8 | +0.2 | [-1.5, +1.8] | met |
| Qwen3.5-9B | validate_plan | 79.7 | 79.8 | +0.1 | [-0.8, +0.9] | met |
| Qwen3.6-35B | solve | 9.3 | 10.0 | +0.7 | [-1.7, +3.0] | met |
| Qwen3.6-35B | validate_domain | 67.8 | 76.4 | +8.6 | [+2.8, +14.7] | **not met (unresolved)** |
| Qwen3.6-35B | validate_problem | 75.7 | 74.7 | -1.0 | [-2.5, +0.5] | met |
| Qwen3.6-35B | validate_plan | 90.9 | 90.4 | -0.5 | [-1.8, +0.9] | met |

Counts: tool cells 25 of 30 met (Gemma 10/10, Qwen 15/20), 27 of 30 within ±5 by point estimate; unaided cells 11 of 12 met, 11 of 12 within ±5 by point estimate. No row was unpaired on either side.

#### T8c. Call-state flips, main sweep vs delivered rerun (added 2026-11-09; in no tex yet)

Provenance: `tools/reanalysis/s1_call_flips.py` (rows through the frozen rerun package's loader, read-only).
Per tool cell, the trials whose call state (`tool_selected`) differs between the two runs, paired on the
trial key. Descriptive, post hoc; the calling column of T8a carries the paired interval.
Decision (Omer, 2026-11-09): quote both runs for the 35B plain calling rate (68.0 and 82.7) and keep
"bigger calls less" as a direction only.

<!-- gen:s1_call_flips -->
| figure | **quote this** | source | do NOT quote |
|---|---|---|---|
| call-state flips, 35B, plain arm (descriptive) | solve **88/300 (29.3%; 22 called → not, 66 not → called; calls 68.0 → 82.7)**; simulate **72/300 (24.0%; 1 called → not, 71 not → called; calls 76.3 → 99.7)**; validate_plan **397/3,000 (13.2%; 195 called → not, 202 not → called; calls 82.9 → 83.1)**. Every other 35B cell ≤ 6.7%; 9B and Gemma ≤ 3.3% in every cell | `s1_call_flips.py`; table below | **a single-run 35B plain calling rate alone** (Omer 2026-11-09: quote both runs, 68.0 and 82.7, and keep "bigger calls less" as a direction only) |
| prompt check on the paired rows | prompt tokens equal on **2,955 of 2,955** single-turn pairs (rows that called a tool sum the prompt over turns and are not compared) | `s1_call_flips.py` | none |

| model | task | arm | n paired | calls, main | calls, rerun | called → not | not → called | flips (% of n) | net | any-call flips | prompt equal, single-turn pairs |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | plain | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Gemma-26B | solve | steered | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Gemma-26B | validate_domain | plain | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Gemma-26B | validate_domain | steered | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Gemma-26B | validate_problem | plain | 600 | 599 (99.8) | 600 (100.0) | 0 | 1 | 1 (0.2) | +1 | 1 | 0 / 0 |
| Gemma-26B | validate_problem | steered | 600 | 600 (100.0) | 600 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Gemma-26B | validate_plan | plain | 3,000 | 622 (20.7) | 600 (20.0) | 56 | 34 | 90 (3.0) | -22 | 90 | 2,344 / 2,344 |
| Gemma-26B | validate_plan | steered | 3,000 | 2,808 (93.6) | 2,792 (93.1) | 37 | 21 | 58 (1.9) | -16 | 58 | 171 / 171 |
| Gemma-26B | simulate | plain | 300 | 299 (99.7) | 299 (99.7) | 0 | 0 | 0 (0.0) | +0 | 0 | 1 / 1 |
| Gemma-26B | simulate | steered | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | solve | plain | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | solve | steered | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | validate_domain | plain | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | validate_domain | steered | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | validate_problem | plain | 600 | 600 (100.0) | 600 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | validate_problem | steered | 600 | 600 (100.0) | 600 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | validate_plan | plain | 3,000 | 2,937 (97.9) | 2,935 (97.8) | 13 | 11 | 24 (0.8) | -2 | 22 | 52 / 52 |
| Qwen3.5-9B | validate_plan | steered | 3,000 | 3,000 (100.0) | 3,000 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.5-9B | simulate | plain | 300 | 240 (80.0) | 242 (80.7) | 4 | 6 | 10 (3.3) | +2 | 9 | 53 / 53 |
| Qwen3.5-9B | simulate | steered | 300 | 299 (99.7) | 300 (100.0) | 0 | 1 | 1 (0.3) | +1 | 1 | 0 / 0 |
| Qwen3.6-35B | solve | plain | 300 | 204 (68.0) | 248 (82.7) | 22 | 66 | 88 (29.3) | +44 | 61 | 20 / 20 |
| Qwen3.6-35B | solve | steered | 300 | 281 (93.7) | 299 (99.7) | 1 | 19 | 20 (6.7) | +18 | 10 | 0 / 0 |
| Qwen3.6-35B | validate_domain | plain | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.6-35B | validate_domain | steered | 360 | 360 (100.0) | 360 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.6-35B | validate_problem | plain | 600 | 591 (98.5) | 596 (99.3) | 1 | 6 | 7 (1.2) | +5 | 7 | 3 / 3 |
| Qwen3.6-35B | validate_problem | steered | 600 | 600 (100.0) | 600 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |
| Qwen3.6-35B | validate_plan | plain | 3,000 | 2,487 (82.9) | 2,494 (83.1) | 195 | 202 | 397 (13.2) | +7 | 396 | 311 / 311 |
| Qwen3.6-35B | validate_plan | steered | 3,000 | 2,997 (99.9) | 3,000 (100.0) | 0 | 3 | 3 (0.1) | +3 | 3 | 0 / 0 |
| Qwen3.6-35B | simulate | plain | 300 | 229 (76.3) | 299 (99.7) | 1 | 71 | 72 (24.0) | +70 | 72 | 0 / 0 |
| Qwen3.6-35B | simulate | steered | 300 | 300 (100.0) | 300 (100.0) | 0 | 0 | 0 (0.0) | +0 | 0 | 0 / 0 |

Unpaired rows: 0. Rows with `tool_selected` null (counted as not called): 0. Prompt tokens equal on 2,955 of 2,955 single-turn pairs.

Largest flip share per model: Gemma-26B 3.0%; Qwen3.5-9B 3.3%; Qwen3.6-35B 29.3%.
<!-- /gen:s1_call_flips -->

### Study 1 breakdowns: per wording, per track, per domain (plan step C3a; added 2026-11-09; in no tex yet)

Generated by `tools/reanalysis/s1_breakdowns_md.py` (rerun: `python3 tools/reanalysis/s1_breakdowns_md.py --results <abs path to results>`); `.tex` fragments in `tools/reanalysis/out/tex/s1_*.tex`. Descriptive breakdowns of the T1 and T2 cells: no test, no verdict.

<!-- BEGIN GENERATED: s1_breakdowns_md.py (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/s1_breakdowns_md.py`; do not edit between the markers, rerun the script. Self-check: 1305 of 1305 pass (75 pooled counts equal T1 and T2 above; every per-wording, per-track and per-domain count equals the committed `tools/reanalysis/out/breakdowns_cost/*_sweep5v2-live.csv` of `bc_per_wording.py` and `bc_per_domain.py`; 10 35B main-sweep calling rates equal the T8a calling column; 5 ISS-027 before/after rates follow from the pooled counts).*

**Apparatus: Study 1 only** (main sweep, `results/sweep5v2-live`, think=off, the headline models; never pooled with a Study 2 table). **Mechanism layer only**: *unaided* = the no-tools cell's online grade (wordings v11–13); *calling* = `tool_selected` (the task's own tool was called); *tool-verified* = `success` on the tools cell. **Why no delivered tool-arm column**: the breakdowns of 2026-10-02 (`reference/reanalysis_breakdowns_cost.md`) also showed the overlay's delivered bounds for the tool arms; that surface is retired for the open models in Study 1 (Rules above), and on the main sweep many of those cells are wide censoring bounds set by the 500-character answer storage. The delivered surface on the fixed setup is in the Study 2 tables below. Intervals as in the Rules above (domain bootstrap 95%; † = Wilson at 0 or 100%); a track subset resamples only its own domains.

**Unaided simulate.** ¶ = unaided simulate, format-exact on the shared-budget corpus (the qualifier of the Job 2 row: "0/3,000 format-exact on the shared-budget corpus"). An answer cut by the output budget counts as a failure, so never read this 0 as a capability floor; the capability figure is the decoupled control, 22–40% content-correct at ≥4B.

**Grader caveat.** ISS-027 (open, `OPEN_ISSUES.md`): the plan grader (pyval 0.1.5) is case-sensitive on object and action names, and PDDL is case-insensitive, so a plan that copies the capitals of the satellite p02–p05 or pogo_stick fixtures is graded wrong. This hits unaided solve and the simulate and validate_plan tool arms. The success cells are the frozen grades; a corrected figure goes beside them post hoc. Pooled cells that would move (think=off): Qwen3.5-9B simulate tool-verified plain 65.0 → 65.3 (+1 trial); Gemma-26B simulate tool-verified plain 91.7 → 95.0 (+10 trials); Gemma-26B simulate tool-verified steered 90.7 → 94.0 (+10 trials); Gemma-26B validate_plan tool-verified steered 92.6 → 92.6 (+1 trial); Qwen3.5-9B solve unaided 10.7 → 11.3 (+2 trials). No other pooled cell moves, but a single wording or domain cell can move more than its pooled cell. Calling is not affected.

**35B calling.** Qwen3.6-35B calling cells: main sweep alone. The 35B calling rate is quoted as both runs, main sweep and delivered rerun (decided 2026-11-09, `STATUS.md`), and "bigger calls less" stays a direction only; see S1-Q, T8a and T8c (call-state flips).

#### S1-Q. What to quote from these tables

| figure | **quote this** | do NOT quote |
|---|---|---|
| Gemma validate_plan calling, plain, by wording (descriptive) | w1 **31.2** (312/1000) · w2 **26.8** (268/1000) · w3 **4.2** (42/1000); pooled (T2) 20.7%, their mean (equal n) | "21%" without its wording range; a single wording's rate as a test |
| unaided solve, by wording (descriptive) | Qwen3.5-9B w1 **2.0** (2/100) · w2 **29.0** (29/100) · w3 **1.0** (1/100); Gemma-26B w1 **1.0** (1/100) · w2 **16.0** (16/100) · w3 **6.0** (6/100); Qwen3.6-35B w1 **0.0** (0/100) · w2 **28.0** (28/100) · w3 **0.0** (0/100) (frozen grades; ISS-027 would add 2 Qwen3.5-9B trials over the three wordings) | the pooled unaided solve rate (T1) as if it did not depend on the wording |
| Qwen3.6-35B calling, any cell of S1-W, S1-T or S1-D | no single-run figure. Quote both runs: solve plain **68.0** (main sweep) and **82.7** (delivered rerun), Δ +14.7 [+10.7, +19.3]; solve steered **93.7** (main sweep) and **99.7** (delivered rerun), Δ +6.0 [+2.7, +9.7]; simulate plain **76.3** (main sweep) and **99.7** (delivered rerun), Δ +23.3 [+16.7, +30.7] (T8a; the trials that flip are in T8c). "Bigger calls less" is a direction only (decided 2026-11-09, `STATUS.md`) | a 35B per-wording, per-track or per-domain calling rate from the main sweep alone; the 9B-vs-35B size inversion as a measured effect |
| success cells hit by ISS-027 (grader case fault) | the frozen value, with the ISS-027 caveat; corrected value beside it, post hoc: Qwen3.5-9B simulate tool-verified plain 65.0 → 65.3 (+1 trial); Gemma-26B simulate tool-verified plain 91.7 → 95.0 (+10 trials); Gemma-26B simulate tool-verified steered 90.7 → 94.0 (+10 trials); Gemma-26B validate_plan tool-verified steered 92.6 → 92.6 (+1 trial); Qwen3.5-9B solve unaided 10.7 → 11.3 (+2 trials) | a re-graded value in place of the frozen one; the frozen value without the caveat |
| unaided simulate cells (¶) | 0.0 **format-exact on the shared-budget corpus**, always with that qualifier (Job 2 row) | a bare 0.0 or 0% read as a capability floor |
| tool-arm figures in these tables | tool-verified and calling only | any Study 1 delivered tool-arm figure from `bc_per_wording.py` or `bc_per_domain.py` (retired surface) |

#### S1-W. Per wording: calling beside success (think=off)

Wording w1 = plain v11 / steered v14 (v14 is v11 plus one sentence naming the tool), w2 = v12 / v15, w3 = v13 / v16; unaided uses the plain wording. ¶, ISS-027 and the 35B calling cells: see the caveats above.

| model | task | wording | n | unaided | calling, plain | tool-verified, plain | calling, steered | tool-verified, steered |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | w1 | 100 | 2.0 [0.0, 5.0] | 100.0 [96.3, 100.0]† | 99.0 [97.0, 100.0] | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† |
| Qwen3.5-9B | solve | w2 | 100 | 29.0 [16.0, 43.0] | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† |
| Qwen3.5-9B | solve | w3 | 100 | 1.0 [0.0, 3.0] | 100.0 [96.3, 100.0]† | 99.0 [97.0, 100.0] | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† |
| Qwen3.5-9B | validate_domain | w1 | 120 | 32.5 [20.0, 48.3] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† |
| Qwen3.5-9B | validate_domain | w2 | 120 | 24.2 [15.0, 37.5] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† |
| Qwen3.5-9B | validate_domain | w3 | 120 | 20.0 [14.2, 29.2] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† |
| Qwen3.5-9B | validate_problem | w1 | 200 | 67.0 [60.0, 73.0] | 100.0 [98.1, 100.0]† | 96.0 [94.0, 98.0] | 100.0 [98.1, 100.0]† | 91.0 [85.5, 95.0] |
| Qwen3.5-9B | validate_problem | w2 | 200 | 61.5 [53.5, 69.0] | 100.0 [98.1, 100.0]† | 95.0 [93.0, 97.0] | 100.0 [98.1, 100.0]† | 90.0 [82.0, 96.0] |
| Qwen3.5-9B | validate_problem | w3 | 200 | 68.5 [60.5, 76.0] | 100.0 [98.1, 100.0]† | 94.5 [92.5, 96.5] | 100.0 [98.1, 100.0]† | 89.5 [81.5, 96.0] |
| Qwen3.5-9B | validate_plan | w1 | 1000 | 80.5 [74.0, 86.6] | 98.8 [96.9, 100.0] | 93.7 [88.5, 97.6] | 100.0 [99.6, 100.0]† | 95.8 [90.7, 99.1] |
| Qwen3.5-9B | validate_plan | w2 | 1000 | 77.7 [71.3, 83.8] | 100.0 [99.6, 100.0]† | 95.5 [91.5, 98.6] | 100.0 [99.6, 100.0]† | 95.8 [91.6, 99.0] |
| Qwen3.5-9B | validate_plan | w3 | 1000 | 81.0 [75.1, 86.9] | 94.9 [85.8, 100.0] | 90.3 [80.7, 97.0] | 100.0 [99.6, 100.0]† | 96.5 [93.3, 99.0] |
| Qwen3.5-9B | simulate | w1 | 100 | 0.0 [0.0, 3.7]†¶ | 100.0 [96.3, 100.0]† | 83.0 [72.0, 93.0] | 100.0 [96.3, 100.0]† | 81.0 [69.0, 91.0] |
| Qwen3.5-9B | simulate | w2 | 100 | 0.0 [0.0, 3.7]†¶ | 40.0 [28.0, 52.0] | 30.0 [19.0, 41.0] | 99.0 [97.0, 100.0] | 84.0 [74.0, 92.0] |
| Qwen3.5-9B | simulate | w3 | 100 | 0.0 [0.0, 3.7]†¶ | 100.0 [96.3, 100.0]† | 82.0 [70.0, 93.0] | 100.0 [96.3, 100.0]† | 84.0 [73.0, 94.0] |
| Gemma-26B | solve | w1 | 100 | 1.0 [0.0, 3.0] | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 97.0 [91.0, 100.0] |
| Gemma-26B | solve | w2 | 100 | 16.0 [8.0, 26.0] | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† | 100.0 [96.3, 100.0]† |
| Gemma-26B | solve | w3 | 100 | 6.0 [2.0, 10.0] | 100.0 [96.3, 100.0]† | 98.0 [95.0, 100.0] | 100.0 [96.3, 100.0]† | 99.0 [97.0, 100.0] |
| Gemma-26B | validate_domain | w1 | 120 | 75.0 [60.0, 88.3] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] |
| Gemma-26B | validate_domain | w2 | 120 | 80.8 [69.2, 90.8] | 100.0 [96.9, 100.0]† | 97.5 [95.0, 100.0] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] |
| Gemma-26B | validate_domain | w3 | 120 | 77.5 [65.8, 88.3] | 100.0 [96.9, 100.0]† | 96.7 [93.3, 99.2] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] |
| Gemma-26B | validate_problem | w1 | 200 | 73.5 [66.0, 80.5] | 100.0 [98.1, 100.0]† | 99.5 [98.5, 100.0] | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† |
| Gemma-26B | validate_problem | w2 | 200 | 76.0 [71.0, 81.5] | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† |
| Gemma-26B | validate_problem | w3 | 200 | 75.0 [67.5, 82.0] | 99.5 [98.5, 100.0] | 99.5 [98.5, 100.0] | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† |
| Gemma-26B | validate_plan | w1 | 1000 | 88.0 [83.9, 91.7] | 31.2 [14.8, 49.5] | 30.9 [14.6, 49.2] | 94.2 [85.5, 100.0] | 93.4 [84.8, 98.9] |
| Gemma-26B | validate_plan | w2 | 1000 | 88.6 [84.9, 91.8] | 26.8 [10.5, 45.0] | 26.6 [10.4, 44.9] | 93.0 [83.1, 100.0] | 92.3 [82.4, 99.0] |
| Gemma-26B | validate_plan | w3 | 1000 | 86.9 [82.0, 91.0] | 4.2 [0.0, 10.4] | 4.2 [0.0, 10.4] | 93.6 [83.8, 100.0] | 92.0 [82.4, 98.2] |
| Gemma-26B | simulate | w1 | 100 | 0.0 [0.0, 3.7]†¶ | 100.0 [96.3, 100.0]† | 90.0 [83.0, 96.0] | 100.0 [96.3, 100.0]† | 90.0 [81.0, 97.0] |
| Gemma-26B | simulate | w2 | 100 | 0.0 [0.0, 3.7]†¶ | 99.0 [97.0, 100.0] | 90.0 [82.0, 97.0] | 100.0 [96.3, 100.0]† | 92.0 [84.0, 98.0] |
| Gemma-26B | simulate | w3 | 100 | 0.0 [0.0, 3.7]†¶ | 100.0 [96.3, 100.0]† | 95.0 [90.0, 99.0] | 100.0 [96.3, 100.0]† | 90.0 [82.0, 97.0] |
| Qwen3.6-35B | solve | w1 | 100 | 0.0 [0.0, 3.7]† | 80.0 [73.0, 87.0] | 73.0 [64.0, 82.0] | 96.0 [92.0, 99.0] | 95.0 [91.0, 98.0] |
| Qwen3.6-35B | solve | w2 | 100 | 28.0 [19.0, 37.0] | 63.0 [50.0, 76.0] | 59.0 [46.0, 72.0] | 94.0 [89.0, 98.0] | 91.0 [85.0, 96.0] |
| Qwen3.6-35B | solve | w3 | 100 | 0.0 [0.0, 3.7]† | 61.0 [47.0, 74.0] | 57.0 [44.0, 69.0] | 91.0 [83.0, 98.0] | 90.0 [81.0, 97.0] |
| Qwen3.6-35B | validate_domain | w1 | 120 | 66.7 [55.8, 77.5] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† |
| Qwen3.6-35B | validate_domain | w2 | 120 | 64.2 [50.0, 77.5] | 100.0 [96.9, 100.0]† | 99.2 [97.5, 100.0] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† |
| Qwen3.6-35B | validate_domain | w3 | 120 | 72.5 [60.0, 84.2] | 100.0 [96.9, 100.0]† | 97.5 [93.3, 100.0] | 100.0 [96.9, 100.0]† | 99.2 [97.5, 100.0] |
| Qwen3.6-35B | validate_problem | w1 | 200 | 73.5 [69.5, 77.5] | 98.5 [97.0, 100.0] | 96.5 [94.0, 99.0] | 100.0 [98.1, 100.0]† | 97.5 [95.5, 99.5] |
| Qwen3.6-35B | validate_problem | w2 | 200 | 76.0 [71.5, 80.0] | 100.0 [98.1, 100.0]† | 98.0 [96.0, 99.5] | 100.0 [98.1, 100.0]† | 97.0 [95.0, 99.0] |
| Qwen3.6-35B | validate_problem | w3 | 200 | 77.5 [70.5, 84.0] | 97.0 [95.0, 99.0] | 96.0 [93.5, 98.5] | 100.0 [98.1, 100.0]† | 97.5 [95.5, 99.0] |
| Qwen3.6-35B | validate_plan | w1 | 1000 | 91.0 [87.3, 94.4] | 87.8 [78.9, 94.8] | 87.6 [78.7, 94.6] | 99.8 [99.4, 100.0] | 99.3 [98.5, 100.0] |
| Qwen3.6-35B | validate_plan | w2 | 1000 | 90.5 [87.4, 93.4] | 86.3 [76.2, 94.6] | 85.6 [75.5, 94.0] | 100.0 [99.6, 100.0]† | 99.2 [98.4, 99.8] |
| Qwen3.6-35B | validate_plan | w3 | 1000 | 91.2 [88.1, 94.1] | 74.6 [61.5, 86.2] | 73.3 [60.0, 85.1] | 99.9 [99.7, 100.0] | 99.3 [98.7, 99.8] |
| Qwen3.6-35B | simulate | w1 | 100 | 0.0 [0.0, 3.7]†¶ | 96.0 [91.0, 100.0] | 93.0 [87.0, 98.0] | 100.0 [96.3, 100.0]† | 96.0 [92.0, 99.0] |
| Qwen3.6-35B | simulate | w2 | 100 | 0.0 [0.0, 3.7]†¶ | 59.0 [45.0, 72.0] | 59.0 [45.0, 72.0] | 100.0 [96.3, 100.0]† | 97.0 [92.0, 100.0] |
| Qwen3.6-35B | simulate | w3 | 100 | 0.0 [0.0, 3.7]†¶ | 74.0 [60.0, 86.0] | 72.0 [59.0, 84.0] | 100.0 [96.3, 100.0]† | 98.0 [95.0, 100.0] |

Range over the three wordings, low–high (max − min, points):

| model | task | unaided | calling, plain | tool-verified, plain | calling, steered | tool-verified, steered |
|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | 1.0–29.0 (28.0) | 100.0–100.0 (0.0) | 99.0–100.0 (1.0) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) |
| Qwen3.5-9B | validate_domain | 20.0–32.5 (12.5) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) |
| Qwen3.5-9B | validate_problem | 61.5–68.5 (7.0) | 100.0–100.0 (0.0) | 94.5–96.0 (1.5) | 100.0–100.0 (0.0) | 89.5–91.0 (1.5) |
| Qwen3.5-9B | validate_plan | 77.7–81.0 (3.3) | 94.9–100.0 (5.1) | 90.3–95.5 (5.2) | 100.0–100.0 (0.0) | 95.8–96.5 (0.7) |
| Qwen3.5-9B | simulate | 0.0–0.0 (0.0)¶ | 40.0–100.0 (60.0) | 30.0–83.0 (53.0) | 99.0–100.0 (1.0) | 81.0–84.0 (3.0) |
| Gemma-26B | solve | 1.0–16.0 (15.0) | 100.0–100.0 (0.0) | 98.0–100.0 (2.0) | 100.0–100.0 (0.0) | 97.0–100.0 (3.0) |
| Gemma-26B | validate_domain | 75.0–80.8 (5.8) | 100.0–100.0 (0.0) | 96.7–98.3 (1.7) | 100.0–100.0 (0.0) | 98.3–98.3 (0.0) |
| Gemma-26B | validate_problem | 73.5–76.0 (2.5) | 99.5–100.0 (0.5) | 99.5–100.0 (0.5) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) |
| Gemma-26B | validate_plan | 86.9–88.6 (1.7) | 4.2–31.2 (27.0) | 4.2–30.9 (26.7) | 93.0–94.2 (1.2) | 92.0–93.4 (1.4) |
| Gemma-26B | simulate | 0.0–0.0 (0.0)¶ | 99.0–100.0 (1.0) | 90.0–95.0 (5.0) | 100.0–100.0 (0.0) | 90.0–92.0 (2.0) |
| Qwen3.6-35B | solve | 0.0–28.0 (28.0) | 61.0–80.0 (19.0) | 57.0–73.0 (16.0) | 91.0–96.0 (5.0) | 90.0–95.0 (5.0) |
| Qwen3.6-35B | validate_domain | 64.2–72.5 (8.3) | 100.0–100.0 (0.0) | 97.5–100.0 (2.5) | 100.0–100.0 (0.0) | 99.2–100.0 (0.8) |
| Qwen3.6-35B | validate_problem | 73.5–77.5 (4.0) | 97.0–100.0 (3.0) | 96.0–98.0 (2.0) | 100.0–100.0 (0.0) | 97.0–97.5 (0.5) |
| Qwen3.6-35B | validate_plan | 90.5–91.2 (0.7) | 74.6–87.8 (13.2) | 73.3–87.6 (14.3) | 99.8–100.0 (0.2) | 99.2–99.3 (0.1) |
| Qwen3.6-35B | simulate | 0.0–0.0 (0.0)¶ | 59.0–96.0 (37.0) | 59.0–93.0 (34.0) | 100.0–100.0 (0.0) | 96.0–98.0 (2.0) |

#### S1-T. Classical against numeric (think=off, pooled over wordings)

Track = the top-level folder under `domains/` (the harness's own label; it picks the oracle planner). classical: 10 domains, numeric: 10 domains. ¶, ISS-027 and the 35B calling cells: see the caveats above.

| model | task | track | n per arm | unaided | calling, plain | tool-verified, plain | calling, steered | tool-verified, steered |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | classical | 150 | 9.3 [4.0, 16.0] | 100.0 [97.5, 100.0]† | 100.0 [97.5, 100.0]† | 100.0 [97.5, 100.0]† | 100.0 [97.5, 100.0]† |
| Qwen3.5-9B | solve | numeric | 150 | 12.0 [6.0, 18.0] | 100.0 [97.5, 100.0]† | 98.7 [96.0, 100.0] | 100.0 [97.5, 100.0]† | 100.0 [97.5, 100.0]† |
| Qwen3.5-9B | validate_domain | classical | 180 | 35.6 [19.4, 54.4] | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† |
| Qwen3.5-9B | validate_domain | numeric | 180 | 15.6 [13.9, 16.7] | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† |
| Qwen3.5-9B | validate_problem | classical | 300 | 69.3 [59.0, 77.0] | 100.0 [98.7, 100.0]† | 95.7 [93.0, 98.3] | 100.0 [98.7, 100.0]† | 94.3 [90.3, 97.7] |
| Qwen3.5-9B | validate_problem | numeric | 300 | 62.0 [53.7, 69.3] | 100.0 [98.7, 100.0]† | 94.7 [91.7, 97.7] | 100.0 [98.7, 100.0]† | 86.0 [74.0, 96.0] |
| Qwen3.5-9B | validate_plan | classical | 1500 | 80.5 [72.0, 88.3] | 99.9 [99.8, 100.0] | 98.3 [95.5, 99.9] | 100.0 [99.7, 100.0]† | 99.1 [97.7, 100.0] |
| Qwen3.5-9B | validate_plan | numeric | 1500 | 79.0 [70.5, 86.9] | 95.9 [88.5, 100.0] | 88.1 [79.7, 95.3] | 100.0 [99.7, 100.0]† | 92.9 [85.7, 98.7] |
| Qwen3.5-9B | simulate | classical | 150 | 0.0 [0.0, 2.5]†¶ | 77.3 [72.7, 82.0] | 64.7 [52.7, 74.7] | 99.3 [98.0, 100.0] | 88.0 [75.3, 98.0] |
| Qwen3.5-9B | simulate | numeric | 150 | 0.0 [0.0, 2.5]†¶ | 82.7 [76.7, 88.7] | 65.3 [52.0, 76.0] | 100.0 [97.5, 100.0]† | 78.0 [62.0, 90.7] |
| Gemma-26B | solve | classical | 150 | 6.7 [1.3, 13.3] | 100.0 [97.5, 100.0]† | 99.3 [98.0, 100.0] | 100.0 [97.5, 100.0]† | 100.0 [97.5, 100.0]† |
| Gemma-26B | solve | numeric | 150 | 8.7 [4.0, 14.0] | 100.0 [97.5, 100.0]† | 99.3 [98.0, 100.0] | 100.0 [97.5, 100.0]† | 97.3 [93.3, 100.0] |
| Gemma-26B | validate_domain | classical | 180 | 90.0 [85.6, 94.4] | 100.0 [97.9, 100.0]† | 98.3 [95.0, 100.0] | 100.0 [97.9, 100.0]† | 98.3 [95.0, 100.0] |
| Gemma-26B | validate_domain | numeric | 180 | 65.6 [46.1, 85.0] | 100.0 [97.9, 100.0]† | 96.7 [92.8, 100.0] | 100.0 [97.9, 100.0]† | 98.3 [95.6, 100.0] |
| Gemma-26B | validate_problem | classical | 300 | 73.7 [65.3, 82.0] | 99.7 [99.0, 100.0] | 99.7 [99.0, 100.0] | 100.0 [98.7, 100.0]† | 100.0 [98.7, 100.0]† |
| Gemma-26B | validate_problem | numeric | 300 | 76.0 [67.3, 83.7] | 100.0 [98.7, 100.0]† | 99.7 [99.0, 100.0] | 100.0 [98.7, 100.0]† | 100.0 [98.7, 100.0]† |
| Gemma-26B | validate_plan | classical | 1500 | 88.1 [80.5, 93.8] | 24.4 [6.6, 44.7] | 24.3 [6.3, 44.6] | 89.0 [72.6, 100.0] | 88.4 [71.9, 99.5] |
| Gemma-26B | validate_plan | numeric | 1500 | 87.5 [83.9, 91.5] | 17.1 [3.5, 35.1] | 16.9 [3.4, 34.8] | 98.2 [94.6, 100.0] | 96.7 [93.1, 99.2] |
| Gemma-26B | simulate | classical | 150 | 0.0 [0.0, 2.5]†¶ | 99.3 [98.0, 100.0] | 96.0 [90.0, 100.0] | 100.0 [97.5, 100.0]† | 96.0 [90.7, 100.0] |
| Gemma-26B | simulate | numeric | 150 | 0.0 [0.0, 2.5]†¶ | 100.0 [97.5, 100.0]† | 87.3 [78.0, 95.3] | 100.0 [97.5, 100.0]† | 85.3 [72.0, 96.0] |
| Qwen3.6-35B | solve | classical | 150 | 6.7 [3.3, 10.0] | 57.3 [50.7, 64.0] | 56.0 [48.7, 64.0] | 91.3 [84.0, 97.3] | 90.0 [82.0, 96.7] |
| Qwen3.6-35B | solve | numeric | 150 | 12.0 [8.0, 16.7] | 78.7 [66.0, 88.7] | 70.0 [56.0, 83.3] | 96.0 [91.3, 100.0] | 94.0 [88.0, 100.0] |
| Qwen3.6-35B | validate_domain | classical | 180 | 82.2 [75.0, 88.9] | 100.0 [97.9, 100.0]† | 98.9 [96.7, 100.0] | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† |
| Qwen3.6-35B | validate_domain | numeric | 180 | 53.3 [36.7, 70.0] | 100.0 [97.9, 100.0]† | 98.9 [96.7, 100.0] | 100.0 [97.9, 100.0]† | 99.4 [98.3, 100.0] |
| Qwen3.6-35B | validate_problem | classical | 300 | 74.0 [66.3, 81.0] | 98.3 [97.3, 99.3] | 95.7 [93.7, 97.7] | 100.0 [98.7, 100.0]† | 96.7 [94.3, 98.7] |
| Qwen3.6-35B | validate_problem | numeric | 300 | 77.3 [73.0, 82.3] | 98.7 [97.7, 99.7] | 98.0 [96.0, 99.7] | 100.0 [98.7, 100.0]† | 98.0 [95.0, 100.0] |
| Qwen3.6-35B | validate_plan | classical | 1500 | 92.2 [87.5, 96.2] | 82.2 [67.0, 94.5] | 81.8 [66.7, 93.9] | 100.0 [99.7, 100.0]† | 99.8 [99.5, 100.0] |
| Qwen3.6-35B | validate_plan | numeric | 1500 | 89.6 [85.4, 93.5] | 83.6 [71.6, 93.5] | 82.5 [69.9, 93.1] | 99.8 [99.5, 100.0] | 98.7 [97.8, 99.6] |
| Qwen3.6-35B | simulate | classical | 150 | 0.0 [0.0, 2.5]†¶ | 72.7 [56.7, 86.7] | 72.7 [56.7, 86.7] | 100.0 [97.5, 100.0]† | 99.3 [98.0, 100.0] |
| Qwen3.6-35B | simulate | numeric | 150 | 0.0 [0.0, 2.5]†¶ | 80.0 [74.0, 86.7] | 76.7 [68.7, 84.7] | 100.0 [97.5, 100.0]† | 94.7 [88.0, 100.0] |

#### S1-D. Per domain (think=off, pooled over wordings)

Rows per domain and arm: solve 15, validate_domain 18, validate_problem 30, validate_plan 150, simulate 15. Too few for single-domain claims; read for pattern. Counts and Wilson intervals: `tools/reanalysis/out/breakdowns_cost/per_domain_sweep5v2-live.csv` (its delivered columns are the retired surface).

**Success %, unaided / tool-verified plain / tool-verified steered** (¶ and ISS-027: see the caveats above; the ISS-027 moves sit in the satellite and pogo_stick rows):

| domain | track | model | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| barman | cla | Qwen3.5-9B | 0 / 100 / 100 | 17 / 100 / 100 | 67 / 93 / 97 | 57 / 97 / 99 | 0¶ / 47 / 67 |
| barman | cla | Gemma-26B | 0 / 100 / 100 | 94 / 100 / 100 | 50 / 100 / 100 | 59 / 0 / 18 | 0¶ / 100 / 100 |
| barman | cla | Qwen3.6-35B | 0 / 33 / 67 | 83 / 100 / 100 | 67 / 97 / 97 | 82 / 95 / 100 | 0¶ / 100 / 100 |
| blocksworld | cla | Qwen3.5-9B | 13 / 100 / 100 | 17 / 100 / 100 | 77 / 100 / 100 | 97 / 100 / 100 | 0¶ / 73 / 100 |
| blocksworld | cla | Gemma-26B | 7 / 100 / 100 | 100 / 100 / 100 | 83 / 100 / 100 | 100 / 80 / 100 | 0¶ / 100 / 100 |
| blocksworld | cla | Qwen3.6-35B | 13 / 53 / 100 | 56 / 100 / 100 | 80 / 97 / 100 | 100 / 88 / 100 | 0¶ / 93 / 100 |
| depots | cla | Qwen3.5-9B | 7 / 100 / 100 | 17 / 100 / 100 | 73 / 100 / 100 | 65 / 100 / 100 | 0¶ / 80 / 100 |
| depots | cla | Gemma-26B | 7 / 100 / 100 | 89 / 100 / 100 | 60 / 100 / 100 | 91 / 0 / 100 | 0¶ / 100 / 100 |
| depots | cla | Qwen3.6-35B | 7 / 60 / 93 | 89 / 100 / 100 | 60 / 100 / 100 | 97 / 99 / 99 | 0¶ / 87 / 100 |
| gripper | cla | Qwen3.5-9B | 33 / 100 / 100 | 44 / 100 / 100 | 83 / 97 / 93 | 83 / 100 / 100 | 0¶ / 87 / 100 |
| gripper | cla | Gemma-26B | 33 / 100 / 100 | 83 / 100 / 100 | 87 / 100 / 100 | 95 / 67 / 98 | 0¶ / 100 / 100 |
| gripper | cla | Qwen3.6-35B | 7 / 53 / 100 | 72 / 100 / 100 | 83 / 90 / 90 | 99 / 95 / 99 | 0¶ / 80 / 100 |
| miconic | cla | Qwen3.5-9B | 20 / 100 / 100 | 44 / 100 / 100 | 87 / 90 / 90 | 93 / 100 / 100 | 0¶ / 73 / 100 |
| miconic | cla | Gemma-26B | 13 / 100 / 100 | 83 / 100 / 100 | 80 / 100 / 100 | 93 / 66 / 99 | 0¶ / 100 / 100 |
| miconic | cla | Qwen3.6-35B | 13 / 67 / 100 | 83 / 100 / 100 | 73 / 90 / 90 | 94 / 31 / 100 | 0¶ / 40 / 100 |
| parking | cla | Qwen3.5-9B | 7 / 100 / 100 | 67 / 100 / 100 | 73 / 100 / 100 | 81 / 99 / 100 | 0¶ / 73 / 100 |
| parking | cla | Gemma-26B | 0 / 100 / 100 | 83 / 100 / 100 | 97 / 100 / 100 | 89 / 3 / 100 | 0¶ / 100 / 100 |
| parking | cla | Qwen3.6-35B | 7 / 53 / 80 | 78 / 100 / 100 | 90 / 100 / 100 | 87 / 93 / 100 | 0¶ / 67 / 100 |
| rovers | cla | Qwen3.5-9B | 0 / 100 / 100 | 17 / 100 / 100 | 30 / 100 / 100 | 78 / 99 / 100 | 0¶ / 67 / 93 |
| rovers | cla | Gemma-26B | 0 / 100 / 100 | 100 / 100 / 100 | 60 / 97 / 100 | 91 / 0 / 72 | 0¶ / 93 / 100 |
| rovers | cla | Qwen3.6-35B | 0 / 47 / 73 | 100 / 89 / 100 | 50 / 97 / 97 | 94 / 82 / 100 | 0¶ / 100 / 93 |
| satellite | cla | Qwen3.5-9B | 7 / 100 / 100 | 100 / 100 / 100 | 73 / 90 / 80 | 96 / 87 / 93 | 0¶ / 47 / 73 |
| satellite | cla | Gemma-26B | 0 / 100 / 100 | 100 / 83 / 83 | 80 / 100 / 100 | 93 / 4 / 99 | 0¶ / 73 / 73 |
| satellite | cla | Qwen3.6-35B | 13 / 67 / 100 | 83 / 100 / 100 | 83 / 93 / 97 | 97 / 46 / 100 | 0¶ / 67 / 100 |
| tpp | cla | Qwen3.5-9B | 0 / 100 / 100 | 17 / 100 / 100 | 67 / 97 / 93 | 67 / 100 / 100 | 0¶ / 27 / 47 |
| tpp | cla | Gemma-26B | 7 / 93 / 100 | 83 / 100 / 100 | 70 / 100 / 100 | 77 / 9 / 100 | 0¶ / 93 / 100 |
| tpp | cla | Qwen3.6-35B | 0 / 47 / 87 | 94 / 100 / 100 | 70 / 97 / 100 | 78 / 99 / 100 | 0¶ / 73 / 100 |
| zenotravel | cla | Qwen3.5-9B | 7 / 100 / 100 | 17 / 100 / 100 | 63 / 90 / 90 | 87 / 100 / 100 | 0¶ / 73 / 100 |
| zenotravel | cla | Gemma-26B | 0 / 100 / 100 | 83 / 100 / 100 | 70 / 100 / 100 | 92 / 14 / 98 | 0¶ / 100 / 87 |
| zenotravel | cla | Qwen3.6-35B | 7 / 80 / 100 | 83 / 100 / 100 | 83 / 97 / 97 | 94 / 91 / 100 | 0¶ / 20 / 100 |
| block-grouping | num | Qwen3.5-9B | 27 / 100 / 100 | 17 / 100 / 100 | 43 / 90 / 90 | 81 / 81 / 87 | 0¶ / 67 / 67 |
| block-grouping | num | Gemma-26B | 27 / 100 / 100 | 17 / 100 / 100 | 70 / 100 / 100 | 85 / 0 / 100 | 0¶ / 100 / 100 |
| block-grouping | num | Qwen3.6-35B | 20 / 93 / 100 | 17 / 100 / 100 | 70 / 100 / 100 | 87 / 66 / 97 | 0¶ / 73 / 100 |
| counters | num | Qwen3.5-9B | 0 / 100 / 100 | 17 / 100 / 100 | 37 / 100 / 100 | 65 / 63 / 65 | 0¶ / 13 / 20 |
| counters | num | Gemma-26B | 20 / 100 / 100 | 100 / 100 / 100 | 83 / 100 / 100 | 80 / 63 / 95 | 0¶ / 73 / 53 |
| counters | num | Qwen3.6-35B | 13 / 100 / 100 | 72 / 100 / 100 | 70 / 100 / 100 | 76 / 61 / 96 | 0¶ / 53 / 73 |
| delivery | num | Qwen3.5-9B | 13 / 100 / 100 | 11 / 100 / 100 | 60 / 90 / 90 | 92 / 100 / 100 | 0¶ / 80 / 100 |
| delivery | num | Gemma-26B | 7 / 93 / 93 | 61 / 83 / 89 | 73 / 100 / 100 | 85 / 0 / 99 | 0¶ / 100 / 100 |
| delivery | num | Qwen3.6-35B | 7 / 73 / 100 | 78 / 89 / 94 | 70 / 97 / 90 | 95 / 100 / 100 | 0¶ / 100 / 100 |
| depot | num | Qwen3.5-9B | 0 / 100 / 100 | 17 / 100 / 100 | 67 / 100 / 100 | 53 / 97 / 100 | 0¶ / 67 / 93 |
| depot | num | Gemma-26B | 7 / 100 / 100 | 100 / 100 / 100 | 47 / 100 / 100 | 79 / 0 / 82 | 0¶ / 100 / 100 |
| depot | num | Qwen3.6-35B | 0 / 27 / 73 | 100 / 100 / 100 | 80 / 90 / 90 | 83 / 93 / 100 | 0¶ / 80 / 100 |
| drone | num | Qwen3.5-9B | 20 / 87 / 100 | 17 / 100 / 100 | 67 / 100 / 100 | 73 / 90 / 89 | 0¶ / 53 / 60 |
| drone | num | Gemma-26B | 7 / 100 / 100 | 33 / 100 / 100 | 83 / 100 / 100 | 95 / 11 / 98 | 0¶ / 73 / 53 |
| drone | num | Qwen3.6-35B | 7 / 80 / 80 | 28 / 100 / 100 | 93 / 97 / 100 | 93 / 99 / 100 | 0¶ / 93 / 100 |
| farmland | num | Qwen3.5-9B | 0 / 100 / 100 | 11 / 100 / 100 | 77 / 100 / 100 | 95 / 91 / 100 | 0¶ / 93 / 100 |
| farmland | num | Gemma-26B | 7 / 100 / 100 | 100 / 100 / 100 | 90 / 100 / 100 | 99 / 70 / 100 | 0¶ / 100 / 100 |
| farmland | num | Qwen3.6-35B | 7 / 87 / 100 | 17 / 100 / 100 | 87 / 100 / 100 | 99 / 98 / 100 | 0¶ / 73 / 100 |
| gardening | num | Qwen3.5-9B | 27 / 100 / 100 | 17 / 100 / 100 | 57 / 90 / 43 | 67 / 100 / 99 | 0¶ / 67 / 80 |
| gardening | num | Gemma-26B | 7 / 100 / 100 | 39 / 89 / 94 | 77 / 100 / 100 | 86 / 4 / 100 | 0¶ / 80 / 87 |
| gardening | num | Qwen3.6-35B | 27 / 80 / 100 | 44 / 100 / 100 | 77 / 100 / 100 | 88 / 89 / 100 | 0¶ / 67 / 93 |
| pogo_stick | num | Qwen3.5-9B | 13 / 100 / 100 | 17 / 100 / 100 | 73 / 97 / 63 | 95 / 68 / 100 | 0¶ / 67 / 80 |
| pogo_stick | num | Gemma-26B | 0 / 100 / 80 | 83 / 100 / 100 | 90 / 97 / 100 | 86 / 0 / 100 | 0¶ / 60 / 60 |
| pogo_stick | num | Qwen3.6-35B | 13 / 53 / 87 | 67 / 100 / 100 | 80 / 100 / 100 | 98 / 86 / 98 | 0¶ / 73 / 80 |
| sailing | num | Qwen3.5-9B | 7 / 100 / 100 | 17 / 100 / 100 | 67 / 90 / 80 | 81 / 90 / 90 | 0¶ / 80 / 80 |
| sailing | num | Gemma-26B | 0 / 100 / 100 | 94 / 94 / 100 | 87 / 100 / 100 | 86 / 9 / 97 | 0¶ / 93 / 100 |
| sailing | num | Qwen3.6-35B | 13 / 67 / 100 | 72 / 100 / 100 | 73 / 100 / 100 | 87 / 41 / 97 | 0¶ / 67 / 100 |
| zenotravel-numeric | num | Qwen3.5-9B | 13 / 100 / 100 | 17 / 100 / 100 | 73 / 90 / 93 | 88 / 100 / 100 | 0¶ / 67 / 100 |
| zenotravel-numeric | num | Gemma-26B | 7 / 100 / 100 | 28 / 100 / 100 | 60 / 100 / 100 | 94 / 13 / 96 | 0¶ / 93 / 100 |
| zenotravel-numeric | num | Qwen3.6-35B | 13 / 40 / 100 | 39 / 100 / 100 | 73 / 97 / 100 | 90 / 93 / 99 | 0¶ / 87 / 100 |

**Calling %, plain / steered** (35B cells: see the caveats above):

| domain | track | model | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| barman | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| barman | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 18 | 100 / 100 |
| barman | cla | Qwen3.6-35B | 40 / 67 | 100 / 100 | 100 / 100 | 95 / 100 | 100 / 100 |
| blocksworld | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 73 / 100 |
| blocksworld | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 80 / 100 | 100 / 100 |
| blocksworld | cla | Qwen3.6-35B | 53 / 100 | 100 / 100 | 97 / 100 | 88 / 100 | 93 / 100 |
| depots | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 80 / 100 |
| depots | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 100 | 100 / 100 |
| depots | cla | Qwen3.6-35B | 60 / 93 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| gripper | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| gripper | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 67 / 100 | 100 / 100 |
| gripper | cla | Qwen3.6-35B | 53 / 100 | 100 / 100 | 100 / 100 | 97 / 100 | 80 / 100 |
| miconic | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 73 / 100 |
| miconic | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 66 / 100 | 100 / 100 |
| miconic | cla | Qwen3.6-35B | 67 / 100 | 100 / 100 | 97 / 100 | 31 / 100 | 40 / 100 |
| parking | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| parking | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 3 / 100 | 100 / 100 |
| parking | cla | Qwen3.6-35B | 53 / 80 | 100 / 100 | 100 / 100 | 93 / 100 | 67 / 100 |
| rovers | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 99 / 100 | 67 / 93 |
| rovers | cla | Gemma-26B | 100 / 100 | 100 / 100 | 97 / 100 | 0 / 72 | 93 / 100 |
| rovers | cla | Qwen3.6-35B | 53 / 80 | 100 / 100 | 97 / 100 | 82 / 100 | 100 / 100 |
| satellite | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 67 / 100 |
| satellite | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 4 / 100 | 100 / 100 |
| satellite | cla | Qwen3.6-35B | 67 / 100 | 100 / 100 | 100 / 100 | 46 / 100 | 67 / 100 |
| tpp | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 80 / 100 |
| tpp | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 9 / 100 | 100 / 100 |
| tpp | cla | Qwen3.6-35B | 47 / 93 | 100 / 100 | 97 / 100 | 99 / 100 | 73 / 100 |
| zenotravel | cla | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 73 / 100 |
| zenotravel | cla | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 15 / 100 | 100 / 100 |
| zenotravel | cla | Qwen3.6-35B | 80 / 100 | 100 / 100 | 97 / 100 | 91 / 100 | 20 / 100 |
| block-grouping | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| block-grouping | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 100 | 100 / 100 |
| block-grouping | num | Qwen3.6-35B | 93 / 100 | 100 / 100 | 100 / 100 | 71 / 100 | 73 / 100 |
| counters | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 87 / 100 |
| counters | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 63 / 100 | 100 / 100 |
| counters | num | Qwen3.6-35B | 100 / 100 | 100 / 100 | 100 / 100 | 63 / 100 | 73 / 100 |
| delivery | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 80 / 100 |
| delivery | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 100 | 100 / 100 |
| delivery | num | Qwen3.6-35B | 87 / 100 | 100 / 100 | 97 / 100 | 100 / 100 | 100 / 100 |
| depot | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 73 / 100 |
| depot | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 82 | 100 / 100 |
| depot | num | Qwen3.6-35B | 33 / 87 | 100 / 100 | 97 / 100 | 93 / 100 | 80 / 100 |
| drone | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 93 / 100 |
| drone | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 11 / 100 | 100 / 100 |
| drone | num | Qwen3.6-35B | 93 / 80 | 100 / 100 | 97 / 100 | 99 / 100 | 93 / 100 |
| farmland | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 91 / 100 | 93 / 100 |
| farmland | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 70 / 100 | 100 / 100 |
| farmland | num | Qwen3.6-35B | 87 / 100 | 100 / 100 | 100 / 100 | 98 / 100 | 73 / 100 |
| gardening | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 67 / 100 |
| gardening | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 4 / 100 | 100 / 100 |
| gardening | num | Qwen3.6-35B | 80 / 100 | 100 / 100 | 100 / 100 | 90 / 100 | 67 / 100 |
| pogo_stick | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 68 / 100 | 87 / 100 |
| pogo_stick | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 0 / 100 | 100 / 100 |
| pogo_stick | num | Qwen3.6-35B | 80 / 93 | 100 / 100 | 100 / 100 | 87 / 100 | 87 / 100 |
| sailing | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 93 / 100 |
| sailing | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 9 / 100 | 100 / 100 |
| sailing | num | Qwen3.6-35B | 67 / 100 | 100 / 100 | 100 / 100 | 43 / 99 | 67 / 100 |
| zenotravel-numeric | num | Qwen3.5-9B | 100 / 100 | 100 / 100 | 100 / 100 | 100 / 100 | 67 / 100 |
| zenotravel-numeric | num | Gemma-26B | 100 / 100 | 100 / 100 | 100 / 100 | 13 / 100 | 100 / 100 |
| zenotravel-numeric | num | Qwen3.6-35B | 67 / 100 | 100 / 100 | 97 / 100 | 93 / 99 | 87 / 100 |
<!-- END GENERATED: s1_breakdowns_md.py -->

## VAL cross-check of the answer key (C1; added 2026-10-27; in no tex yet)

Plan step C1 (settles C8, D1). Method, every disagreement and the items VAL cannot read:
`reference/val_crosscheck.md`; script `tools/val_crosscheck.py`; outputs in the gitignored
`results/val-crosscheck/`. KCL VAL "Version 4" (the LLMs-Planning macOS build, sha256
`44a07d6d…`, the binary of the PlanBench spot checks). pyval re-run locally reproduced every
stored verdict first, so VAL is compared with the answer key as stored.

| figure | value | source | do NOT quote |
|---|---|---|---|
| plans, VAL vs the answer key | **1,731 / 1,732 agree (99.94%, Wilson 95% [99.67, 99.99])**: all 1,000 validate_plan fixture plans; 731 / 732 distinct solve plans graded in the delivered rerun (classical 877/878, numeric 854/854). 10 more plans crash VAL (wrong argument count; pyval rejects all 10) and are not counted | `val_crosscheck.md` | "100% agreement"; any figure pooling plans with files |
| the one disagreement | pyval accepts `pick-up` for the action `pick_up` (it retries `-` as `_`); one Part C no-tools trial (Qwen3.5-9B, blocksworld p02, wording 11). Post hoc, outside the frozen readout: Part C Qwen3.5-9B unaided solve would be 72 / 300 delivered, not 73 / 300 | `val_crosscheck.md` | a corrected figure in place of the frozen readout's |
| domain and problem files, parse check | 184 / 238 (77.3% [71.6, 82.2]). Every miss is VAL being more lenient than PDDL: it accepts a stray `)` after the define, and treats a missing `:goal` as empty. VAL accepts all 120 valid files and rejects all 64 invalid files whose error is inside the define | `val_crosscheck.md` | "validate_domain / validate_problem labels checked by VAL" |

### Added 2026-11-09: VAL on the Claude solve plans (in no tex yet)

Provenance: `tools/reanalysis/val_frontier_solve.py` (imports the C1 functions of `tools/val_crosscheck.py`),
output `tools/reanalysis/out/val_frontier_solve.md` (every disagreement listed), item and row CSVs in the
gitignored `results/val-crosscheck-frontier/`. Same VAL binary (sha256 `44a07d6d…`, under Rosetta) and the
same `validate -v` call as C1. Plans: every plan a solve grader validated in the seven Claude cells with
solve rows (Sonnet 4.6 unaided canonical and renamed, tool arm canonical; Haiku 4.5 unaided and tool arm,
canonical and renamed), checked against `domains/` or `domains-anon/` as the overlay does. Harness verdict
= live pyval through the plugin; it reproduced the stored `success` of every row it could rebuild and the
overlay verdict of every delivered tool-arm plan. Unaided answers stored at the 16,384-character cap
(all graded failures, counted in the output's row table) cannot be rebuilt and are left out.

<!-- gen:val_frontier_solve -->
| figure | value | source | do NOT quote |
|---|---|---|---|
| Claude solve plans, VAL vs the harness verdict (pyval) | **734 / 745 agree (98.52%, Wilson 95% [97.38, 99.17])** over the 771 distinct graded plans of Sonnet 4.6 and Haiku 4.5 (unaided and tool arm, canonical and renamed). Tool arm **219 / 219**; unaided 541 / 552. 16 of the agreeing plans (18 of all plans with a verdict from both) were bare `name arg` lines that VAL reads only once brackets are added. Not counted: 21 answers with no plan in them (prose; pyval returns an error shape, graded a failure) and 5 plans that crash VAL (each has a step with the wrong number of arguments, read by hand: gripper `drop` with 3 of 4, barman `empty_shot` with 2 of 3; pyval rejects all of them) | `val_frontier_solve.py`; `out/val_frontier_solve.md` | "100% agreement"; a figure that pools these with the C1 open-model plans |
| the disagreements | **all 11 are one pyval fault**: the fixture declares upper-case names (satellite `Star0`, `GroundStation1`; pogo_stick `CRAFT_PLANK`), the model writes them exactly as declared, and pyval rejects the plan as `STRUCTURE_ERROR` ("not declared"). The same plan in lower case is VALID under pyval, and VAL accepts it as written (PDDL names are case-insensitive). Unaided, canonical corpus only: the renamed tree has no upper-case names, and the planner's plans are lower case. Other disagreements: 0 | `val_frontier_solve.md` | the C1 hyphen case as the only grader fault (that one was lenient; this one is strict) |
| unaided solve trials whose grade changes under VAL | stored fail → VAL success: **Sonnet 4.6 12 of 300, Haiku 4.5 3 of 100**, canonical; renamed 0; success → fail: 0. Post hoc, Sonnet unaided solve canonical becomes 32.7% (stored 28.7%) | `val_rows.csv` | a corrected figure in place of the frozen ones |
| effect on the frontier contamination test, unaided solve (renamed − canonical, T7 method, post hoc) | Sonnet 4.6: stored 28.7 → 28.3, -0.33 [-10.59, +9.93], criterion not met (unresolved); VAL grade 32.7 → 28.3, -4.33 [-14.38, +5.71], criterion not met (unresolved). Haiku 4.5 (v11 only): stored 22.0 → 19.0, -3.00 [-12.14, +6.14], criterion not met (unresolved); VAL grade 25.0 → 19.0, -6.00 [-17.25, +5.25], criterion not met (unresolved). The case fault lowers only the canonical side, so it biases the contrast toward zero | `val_frontier_solve.md` | the VAL-graded Δ as a replacement for the frozen −0.33 row (the grader change is post hoc) |
<!-- /gen:val_frontier_solve -->

### Added 2026-11-09: ISS-027 post hoc corrections, open models (in no tex yet)

Provenance: `tools/reanalysis/iss027_replay.py` (the stored simulate and validate_plan tool calls replayed with the plan lower-cased) and `tools/reanalysis/iss027_unaided.py` (unaided solve re-graded with the plan lower-cased), both read-only over the canonical corpora (`sweep5v2-live`, `sweep6-live`, `delivered-rerun`, and `iss024d-e2e-live` for the mechanism row of the 2026-10-03 block). The fault is ISS-027 (`OPEN_ISSUES.md`): pyval 0.1.5 rejects a plan that writes a fixture name with the fixture's own capitals. The frozen figures stay where they are; the post hoc values below sit beside them, and a short generated caveat follows each table that holds a moved figure (T1, T2, T5, T8a, the Study 1 summary and the 2026-10-03 block).

<!-- gen:iss027 -->
*Generated by `tools/reanalysis/iss027_replay.py` and `iss027_unaided.py` (outputs `tools/reanalysis/out/iss027_*.{json,md}`); do not edit between the markers, rerun the scripts. pddl-pyvalidator 0.1.5 (the frozen grader; 0.1.6 folds case), sibling `../pddl-copilot` at `e428f17fd0`. Self-check: 665 of 666 replayed tool calls return the stored result (1 known wording difference in the free-text report, same verdict, listed in `iss027_replay.md`); the harness rule on the as-is replay equals the stored `success` on all 179 replayed rows; the unaided re-grade equals the stored `success` on all 3,236 rows not cut at the snapshot cap.*

| figure | frozen → post hoc (names case-folded) | source | do NOT quote |
|---|---|---|---|
| Study 1, think=off, headline (T1, T2, T5) | Qwen3.5-9B simulate tool-verified plain 65.0 → 65.3 (+1); Qwen3.5-9B solve unaided 10.7 → 11.3 (+2); Gemma-26B simulate tool-verified plain 91.7 → 95.0 (+10); Gemma-26B simulate tool-verified steered 90.7 → 94.0 (+10); Gemma-26B validate_plan tool-verified steered 92.6 → 92.6 (+1) | `iss027_replay.md`, `iss027_unaided.md` | a post hoc value in place of the frozen one; the frozen value without this caveat |
| Study 1, think=on (main sweep) | Qwen3.5-4B simulate tool-verified plain 63.7 → 64.3 (+2); Qwen3.5-4B simulate tool-verified steered 74.7 → 75.0 (+1); Qwen3.5-4B validate_plan tool-verified steered 73.1 → 73.1 (+1); Qwen3.5-9B solve unaided 27.0 → 27.3–28.7 (+1 to +5); Gemma-26B simulate tool-verified plain 44.0 → 46.0 (+6); Gemma-26B simulate tool-verified steered 91.0 → 91.7 (+2); Qwen3.6-35B solve unaided 38.3 → 40.3–40.7 (+6 to +7) | same | same |
| Study 1, think=off, Qwen3.5-0.8B and 4B | Qwen3.5-4B validate_plan tool-verified steered 79.5 → 79.6 (+2) | same | same |
| contamination twin (`sweep6-live`, renamed tree, no capitals declared) | off: none; on: none | same | — |
| delivered rerun, tool-verified (T8a inputs) | Gemma-26B simulate tool-verified plain 90.7 → 93.7 (+9); Gemma-26B simulate tool-verified steered 90.7 → 93.7 (+9); Qwen3.6-35B simulate tool-verified plain 94.0 → 94.7 (+2); Qwen3.6-35B simulate tool-verified steered 95.7 → 96.3 (+2) | `iss027_replay.md` | same |
| delivered rerun, solve graded from the answer (Part C online and delivered, tool-arm delivered E1/E2) | **0 flips**; Part C has 81 rows on the affected fixtures and none of their plans keeps a capital | `iss027_unaided.md` | — |
| rerun simulate mechanism layer (`iss024d-e2e-live`, think on) | Qwen3.5-4B simulate tool-verified steered 73.3 → 73.7 (+1); Gemma-26B simulate tool-verified plain 44.0 → 45.3 (+4); Gemma-26B simulate tool-verified steered 92.0 → 93.0 (+3) | `iss027_replay.md` | same |

Ranges ("+a to +b") come from unaided answers stored cut at the 500-character snapshot: the low end re-grades what is stored; the high end adds the cut answers whose stored reason is `plan_invalid` and whose visible JSON writes a capitalised fixture name. A replay changes only the tool's answer, so it corrects the tool-verified grade only; the delivered grade of the tool arms stays as stored. Every flip is on satellite p02–p05 or pogo_stick. Not recomputed here: intervals, p-values and equivalence verdicts (point estimates only).
<!-- /gen:iss027 -->

## D5b ground truth: Fast Downward on the IPC 2023 size ladder (added 2026-11-09; in no tex yet; no model runs)

Plan row D5b, handoff 2026-11-09 item 9. Planner figures only: no model has seen these
problems. Source `github.com/ipc2023-learning/benchmarks` at `19d6a8ad4b35…` (no licence
file, so only the commit, the generator spec, the seeds and a sha256 manifest are committed:
`tools/d5b/manifest.json`). 120 fresh problems: blocksworld, miconic, rovers, satellite (IPC's
own domain files), three tiers that copy IPC's testing tiers easy, medium and hard, 10 per
tier, seeds 5001-5010 / 5101-5110 / 5201-5210. Fast Downward through unified-planning 1.3.0
and up-fast-downward 0.5.2 with the pddl-solver plugin's three strategies; wall-clock limits
120 s and 1800 s, 8 GiB per run, up to 12 runs at once on the laptop (14 cores, 24 GiB). The
1800 s pass runs only the pairs unsolved at 120 s (deterministic search). Solved = a plan KCL
VAL accepts (the C1 build, sha256 `44a07d6d…`). Method and regeneration: `tools/d5b/README.md`;
runs in the gitignored `external/d5b-work/runs/`; rows printed by `python -m tools.d5b.shares
--write` (full tables in `tools/reanalysis/out/d5b_shares.md`).

<!-- gen:d5b_shares -->
| figure | value | source | do NOT quote |
|---|---|---|---|
| D5b corpus, syntax check | 124 / 124 files valid (4 IPC 2023 domain files + 120 generated problems; pddl-pyvalidator 0.1.6 and KCL VAL both) | `validate.jsonl` | - |
| Fast Downward solved within 120 s, plugin default `lazy_greedy_cea` (120 problems, plan VAL-valid) | **easy 40/40 (100%), medium 31/40 (78%), hard 15/40 (38%). Per domain: blocksworld: easy 10/10, medium 6/10, hard 0/10; miconic: easy 10/10, medium 10/10, hard 4/10; rovers: easy 10/10, medium 5/10, hard 1/10; satellite: easy 10/10, medium 10/10, hard 10/10** | `tools/d5b/shares.py` | a share with a pending range as one number; these shares as a model result (no model has run on these problems); the cut-off as exact (wall clock, 12 runs at once on a laptop, so a run near the limit can fall either side) |
| Fast Downward solved within 120 s, any of the three strategies (120 problems, plan VAL-valid) | **easy 40/40 (100%), medium 34/40 (85%), hard 21/40 (52%). Per domain: blocksworld: easy 10/10, medium 6/10, hard 0/10; miconic: easy 10/10, medium 10/10, hard 10/10; rovers: easy 10/10, medium 8/10, hard 1/10; satellite: easy 10/10, medium 10/10, hard 10/10** | `tools/d5b/shares.py` | a share with a pending range as one number; these shares as a model result (no model has run on these problems); the cut-off as exact (wall clock, 12 runs at once on a laptop, so a run near the limit can fall either side) |
| Fast Downward solved within 1800 s, plugin default `lazy_greedy_cea` (120 problems, plan VAL-valid) | **easy 40/40 (100%), medium 38/40 (95%), hard 16-33/40 (40-82%, 17 pending). Per domain: blocksworld: easy 10/10, medium 9/10, hard 0-5/10; miconic: easy 10/10, medium 10/10, hard 4-10/10; rovers: easy 10/10, medium 9/10, hard 2-8/10; satellite: easy 10/10, medium 10/10, hard 10/10** | `tools/d5b/shares.py` | a share with a pending range as one number; these shares as a model result (no model has run on these problems); the cut-off as exact (wall clock, 12 runs at once on a laptop, so a run near the limit can fall either side) |
| Fast Downward solved within 1800 s, any of the three strategies (120 problems, plan VAL-valid) | **easy 40/40 (100%), medium 39/40 (98%), hard 22-33/40 (55-82%, 11 pending). Per domain: blocksworld: easy 10/10, medium 9/10, hard 0-5/10; miconic: easy 10/10, medium 10/10, hard 10/10; rovers: easy 10/10, medium 10/10, hard 2-8/10; satellite: easy 10/10, medium 10/10, hard 10/10** | `tools/d5b/shares.py` | a share with a pending range as one number; these shares as a model result (no model has run on these problems); the cut-off as exact (wall clock, 12 runs at once on a laptop, so a run near the limit can fall either side) |
| plans found, rejected by KCL VAL | 0 of 225 | `tools/d5b/shares.py` | - |
| pddl-pyvalidator 0.1.6 (the harness grader) vs KCL VAL on the planner's plans | agrees on 208 of 208 plans checked by both (17 not checked by pyval yet); slowest pyval check 1286 s for a 537-step plan | `tools/d5b/shares.py` | - |
<!-- /gen:d5b_shares -->

## Delivered rerun — readout (FROZEN 2026-10-09; in no tex yet)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. The paper has drawn on this readout since PR #139 (merged 2026-11-22): the RQ3 rows restate its loss cells.

Provenance: `reference/delivered_rerun_readout.md` / `.json` (frozen code `d558946`, package `822aace…`; summary and sha256s in `reference/delivered_rerun_prereg.md` §8c). Data: `results/delivered-rerun/` (seven cells, cluster run tag `delivered-rerun` / `delivered-rerun-neutral`). **Parity failed at job level, so every figure below is a separate-apparatus replication**: it never replaces a canonical-cell figure and is never pooled with one.

| figure | **quote this** | do NOT quote |
|---|---|---|
| parity guard (§3) | Gemma **10/10** met; Qwen **15/20** met (needs 18); \|Δ̂\| > 10 in 35B solve-plain **+19.3** and 35B simulate-plain **+19.3** → **parity fails at job level** | "the rerun reproduces the canonical cells"; any rerun rate as the exact delivered rate of a canonical cell |
| Part C parity | **11/12** met; 35B validate_domain **+8.6** [2.8, 14.7] unresolved | — |
| R1, Gemma validate_plan delivered, tools-plain − unaided (E2) | **+0.9** [−1.2, 2.9] (89.2 vs 88.3) → **No delivered harm** | "−67 pp" as a delivered effect (it is tool-verified only) |
| R2, Gemma validate_plan steered − plain (E3) | **+7.5** [4.9, 10.2], Holm p 0.00057 → **Unresolved** (lower bound not above +5) | "steering raises delivered answers" as a registered finding |
| R3, title rule | **Title changes to the two-gate reading (invocation and delivery)** | "invocation is the bottleneck" as the title |
| R4, solve, full uncut answers delivered correctly | Gemma **97.7%** of 576 · 9B **95.0%** of 561 · 35B **95.2%** of 498 → gap attributed to storage and the refused final request | — |
| R5, neutral system prompt, invocation | neutral-plain **26.9** vs minimal-plain **20.0** (+6.9, 90% CI [3.6, 10.7]) → **The directive suppresses calling**; steered 98.1 vs 93.1 → steering sentence "Not shown" | — |
| E2 solve delivered, tools-plain − unaided | **+71.0 / +64.3 / +51.7** (Gemma / 9B / 35B) | the canonical tool-verified "+66 to +73" as delivered |
| E2 simulate, Gemma | **−15.7** [−24.7, −6.7], Holm p 0.018 (tools worse; 8.3 vs 24.0) | — |
| E1 simulate delivered, tool arms | Gemma **8.3** both arms · 9B **17.3 / 16.3** · 35B **28.3 / 25.7** (plain / steered); no-room share **42.7–53.0%** | the 2026-10-03 "at most 21%" row above (`iss024d` apparatus), as a figure of this run |

### Added 2026-11-09: post hoc splits beside the frozen readout (ISS-028, ISS-029; in no tex yet)

The frozen rows above stay the record. These lines are post hoc and descriptive; never quote one in place of a frozen figure.

<!-- gen:iss028 -->
*Generated by `tools/reanalysis/iss028_goal_trailers.py` (output `tools/reanalysis/out/iss028_goal_trailers.{json,md}`); do not edit between the markers, rerun the script. Self-check: the frozen grader reproduces the readout's solve figures (E1, Part C, E2, E3, E4, R4: 24 of 24 equal), and the three classes sum to the frozen total.*

**ISS-028, post hoc (goal facts after a correct plan; the frozen values above stay).** Of the **38** solve rows the frozen E4 labels WRONG_FACTS: **17** repeat the tool's plan exactly and then list goal facts (Qwen3.5-9B 15, Qwen3.6-35B 2); **5** are copying errors (the tool plan's length, some actions changed; Qwen3.5-9B 3, Gemma-26B 1, Qwen3.6-35B 1); **16** are other shapes (extra lines, then tool plan 5; other 10; tool plan, then extra lines 1). With the trailing goal facts dropped and the plan validated again (post hoc extractor rule, every solve row graded `plan_invalid`), delivered solve moves in these cells: Qwen3.5-9B solve plain 266/300 (88.7%) → 275/300 (91.7%); Qwen3.5-9B solve steered 267/300 (89.0%) → 273/300 (91.0%); Qwen3.6-35B solve steered 262/300 (87.3%) → 264/300 (88.0%); Qwen3.6-35B solve unaided (Part C) 76/300 (25.3%) → 78/300 (26.0%). No other rerun solve cell moves (14 more rows lose a goal trailer but stay invalid). Figures built on these cells, point estimates only (intervals, p-values and readings not recomputed): E2 solve (tools plain − unaided) Qwen3.5-9B +64.3 → +67.3; E2 solve (tools plain − unaided) Qwen3.6-35B +51.7 → +51.0; E3 solve (steered − plain) Qwen3.5-9B +0.3 → -0.7; E3 solve (steered − plain) Qwen3.6-35B +10.3 → +11.0; R4 (tool-verified, full answer, delivered) Qwen3.5-9B 95.0% of 561 → 97.7%; R4 (tool-verified, full answer, delivered) Qwen3.6-35B 95.2% of 498 → 96.0%. Do NOT quote a post hoc value in place of the frozen E1 / E2 / E3 / E4 / R4 figure, or "transcription errors" for all 38 rows. Frontier Haiku 4.5 with tools: the overlay grades 3 of 100 solve rows `plan_invalid` (counters p05, depot p02, parking p05); these are the "three transcription errors" of the paper's delivery-gap paragraph, so depot p02 **is one of them**. By the rule above (raw trials read): counters p05 other (1 plan lines extracted, tool plan 56 actions); depot p02 goal_trailer (7 plan lines extracted, tool plan 5 actions, trailing goal facts dropped: valid); parking p05 other (11 plan lines extracted, tool plan 121 actions); 0 of 3 are copying errors by this rule, 2 write fewer lines than the tool plan has actions.
<!-- /gen:iss028 -->

<!-- gen:iss029 -->
*Generated by `tools/reanalysis/iss029_simulate_plan.py` (output `tools/reanalysis/out/iss029_simulate_plan.{json,md}`); do not edit between the markers, rerun the script. Self-check: the ground-truth cache matches the pinned hash; the frozen grader reproduces the readout's simulate E1, Part C and E4 rows (15 cells); every Part C row the online grade passes and the delivered grade fails is on a listed problem and simulates the run's plan.*

**ISS-029, post hoc (simulate prompt plan vs cached plan; the frozen values above stay).** For **6 of 100** simulate problems the plan the run's with-tools rows passed to the tool (so the plan in the prompt) is not the cached plan the delivered grader uses: barman p01 (30 vs 28 actions), barman p02 (14 vs 14 actions), barman p03 (30 vs 34 actions), barman p04 (61 vs 59 actions), barman p05 (61 vs 65 actions), gripper p03 (11 vs 11 actions). Of the 900 Part C simulate rows, **1** pass the online grade and fail the delivered grade: `qwen3_6_35b|simulate|plain|gripper|p03||v11`. Graded against the run plan's trajectory: Qwen3.6-35B simulate unaided (Part C) 53/300 (17.7%) → 54/300 (18.0%). With-tools rows on these problems that pass online, had room and fail delivered: 0. Do NOT quote the post hoc count in place of the frozen E2 simulate figure.
<!-- /gen:iss029 -->

## Delivered rerun — descriptive secondary analyses (prereg §6, §8b 13; 2026-10-09; in no tex yet)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. The paper has drawn on these analyses since PR #139 (merged 2026-11-22).

Provenance: `reference/delivered_rerun_secondary/secondary.md` / `.json`, from `tools/delivered_rerun_secondary.py` on the frozen package (`822aace…`; its grades reproduce the readout's E1 and E4 counts exactly). Hand reads and rules: `reference/delivered_rerun_secondary/hand_reads/`. **Descriptive, not registered readings**; same separate-apparatus caveat as the block above.

| figure | **quote this** | do NOT quote |
|---|---|---|
| Gemma validate_plan, no-call answers (minimal-plain) | **2,400** no-call; **2,377** end in a parsed verdict (the other 23 hit the output cap); delivered right **2,078 = 86.6%** [85.2, 87.9]; unaided (Part C) on the same 2,400 fixtures **2,098**; tool-call-like text **0**, names the tool **0** | "not calling loses the answer"; the canonical "cannot be determined" (now determined) |
| same, hand read (60, seeded) | **59/60** end in a verdict, **54/60** right; both readers agree on every field; reader = grader's parsed verdict **60/60** | — |
| Gemma validate_plan invocation by wording, plain arm | v11 **31.0** · v12 **25.1** · v13 **3.9**; Part B neutral **44.2 / 29.7 / 6.7** | one invocation rate as if wording did not matter |
| E4 hand read | **290** rows, two independent readers + third reading; category agreement **259/290 (89.3%)**, "right" agreement **282/290 (97.2%)**; **218** WRONG_WRAPPER, **180** right to a human reader | the readout's NEEDS_READING counts as unexplained |
| simulate gap that is form only | **154 of 1,266** simulate gap rows (12%) are right to a human reader (**148** full trajectories in a form the grader does not read, 6 change lists or answers missing constants); the largest share stays REFUSED_OR_CLIPPED_FINAL (**843**) | "the simulate gap is a formatting artefact" |
| 35B validate_plan gap | **25 of 32** gap rows are a bare "VALID" (right; the grader needs `VERDICT:`) | — |
| cost-of-pass multiplier, tools ÷ unaided, delivered, pooled solve | plain **1.48** [0.89, 2.27] at 1:1, **0.58** [0.35, 0.90] at 5:1; steered **1.32** [0.80, 2.06] / **0.51** [0.31, 0.80] | "tools are cheaper" without the price ratio. Validation tasks and simulate: interval above 1 at 1:1 everywhere except 9B validate_domain (1.08 [0.71, 1.68]); at 5:1 only 9B validate_domain is below 1 (0.38 [0.25, 0.62]), and 9B simulate, 35B simulate and pooled validate_domain include 1 |

### Study 2 part 1 tables (plan step C3b; added 2026-11-09; in no tex yet)

Generated by `tools/reanalysis/s2_gen_md.py` (rerun: `python3 tools/reanalysis/s2_gen_md.py --results <abs path to results>`; plan step D4 reruns it unchanged, every cell list is read from the data); `.tex` fragments in `tools/reanalysis/out/tex/s2_*.tex`. Same caveats as the two blocks above: descriptive, separate apparatus. The rows above stay the quoted values; the tables below give their full breakdown.

<!-- BEGIN GENERATED: s2_gen_md.py (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/s2_gen_md.py`; do not edit between the markers, rerun the script. Inputs: `reference/delivered_rerun_secondary/secondary.json` (per wording, per track, per domain, hand reads), `reference/delivered_rerun_readout.json` (E1, E4), and the trial rows of `results/delivered-rerun/` through the frozen loader (package `822aace…`, tokens only). Self-check: 325 of 325 checks pass (counts sum to the readout's E1 in all cells; the all-domain cost rows equal `secondary.json` to 1e-9; 15 figures already in this file are reproduced).*

**Apparatus: Study 2 part 1 only** (the delivered rerun: full answer storage, the final-request retry, the leaked-prefix strip, vLLM 0.20.2, the delivered grader of the frozen package). Separate-apparatus replication: never pooled with a Study 1 table, and no figure here is the exact delivered rate of a canonical cell. *Delivered* = the frozen grader's verdict on the final answer. *Invocation* = any tool call (the readout's measure; Study 1 *calling* counts only the task's own tool, and the two differ in three cells, T8a note). Intervals: domain-cluster percentile bootstrap 95% from the frozen `stats.cluster_bootstrap` (k = the domains in the subset); † = Wilson 95% where the rate is exactly 0 or 100%.

#### S2-Q. What to quote from these tables

| figure | **quote this** | do NOT quote |
|---|---|---|
| Gemma validate_plan invocation by wording, plain (descriptive) | v11 **31.0** · v12 **25.1** · v13 **3.9**; Part B neutral 44.2 / 29.7 / 6.7 | one pooled invocation rate as if wording did not matter |
| pooled solve cost-of-pass multiplier, tools-plain ÷ unaided, by track (descriptive) | classical **0.67 [0.31, 1.16]** at 1:1, 0.27 [0.13, 0.46] at 5:1; numeric **2.70 [1.66, 4.01]** at 1:1, 1.07 [0.65, 1.62] at 5:1 | a track figure without the price ratio; a track figure as a test (k = 10 domains a track) |
| delivery gap, E4 folded with the hand reads | the S2-E table, with the frozen E4 column beside it | a folded count as the readout's E4 (the frozen E4 is the record) |

#### S2-W. Per wording: delivered beside invocation (Part A tools, Part C unaided)

Wording i pairs plain v1i with steered v1(i+3) (the steered prompt is the plain one plus one sentence naming the tool) and with unaided Part C on the plain wording.

| model | task | wording | n | delivered, plain | invocation, plain | delivered, steered | invocation, steered | delivered, unaided |
|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | v11 / v14 | 100 | 92.0 [86.0, 97.0] | 100.0 [96.3, 100.0]† | 95.0 [91.0, 99.0] | 100.0 [96.3, 100.0]† | 16.0 [7.0, 26.0] |
| Gemma-26B | solve | v12 / v15 | 100 | 93.0 [88.0, 98.0] | 100.0 [96.3, 100.0]† | 96.0 [92.0, 99.0] | 100.0 [96.3, 100.0]† | 32.0 [19.0, 46.0] |
| Gemma-26B | solve | v13 / v16 | 100 | 92.0 [86.0, 97.0] | 100.0 [96.3, 100.0]† | 95.0 [89.0, 100.0] | 100.0 [96.3, 100.0]† | 16.0 [9.0, 23.0] |
| Gemma-26B | validate_domain | v11 / v14 | 120 | 99.2 [97.5, 100.0] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] | 100.0 [96.9, 100.0]† | 77.5 [63.3, 90.0] |
| Gemma-26B | validate_domain | v12 / v15 | 120 | 97.5 [95.0, 100.0] | 100.0 [96.9, 100.0]† | 98.3 [95.8, 100.0] | 100.0 [96.9, 100.0]† | 80.0 [66.7, 91.7] |
| Gemma-26B | validate_domain | v13 / v16 | 120 | 98.3 [95.8, 100.0] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 80.8 [68.3, 90.8] |
| Gemma-26B | validate_problem | v11 / v14 | 200 | 98.5 [97.0, 100.0] | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 76.0 [69.0, 82.5] |
| Gemma-26B | validate_problem | v12 / v15 | 200 | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 76.5 [71.0, 82.0] |
| Gemma-26B | validate_problem | v13 / v16 | 200 | 100.0 [98.1, 100.0]† | 100.0 [98.1, 100.0]† | 99.0 [97.5, 100.0] | 100.0 [98.1, 100.0]† | 76.0 [69.5, 82.5] |
| Gemma-26B | validate_plan | v11 / v14 | 1000 | 89.9 [84.8, 94.3] | 31.0 [15.2, 48.7] | 96.8 [93.0, 99.2] | 93.9 [84.4, 99.6] | 88.3 [83.6, 92.4] |
| Gemma-26B | validate_plan | v12 / v15 | 1000 | 90.4 [85.5, 94.5] | 25.1 [8.4, 43.7] | 96.5 [92.8, 99.1] | 92.5 [82.3, 100.0] | 88.2 [84.2, 91.9] |
| Gemma-26B | validate_plan | v13 / v16 | 1000 | 87.2 [82.5, 91.4] | 3.9 [0.1, 9.3] | 96.6 [93.2, 98.9] | 92.8 [82.5, 100.0] | 88.4 [84.1, 92.0] |
| Gemma-26B | simulate | v11 / v14 | 100 | 24.0 [12.0, 38.0] | 100.0 [96.3, 100.0]† | 23.0 [11.0, 37.0] | 100.0 [96.3, 100.0]† | 36.0 [20.0, 52.0] |
| Gemma-26B | simulate | v12 / v15 | 100 | 0.0 [0.0, 3.7]† | 99.0 [97.0, 100.0] | 0.0 [0.0, 3.7]† | 100.0 [96.3, 100.0]† | 0.0 [0.0, 3.7]† |
| Gemma-26B | simulate | v13 / v16 | 100 | 1.0 [0.0, 3.0] | 100.0 [96.3, 100.0]† | 2.0 [0.0, 5.0] | 100.0 [96.3, 100.0]† | 36.0 [20.0, 52.0] |
| Qwen3.5-9B | solve | v11 / v14 | 100 | 86.0 [78.0, 93.0] | 100.0 [96.3, 100.0]† | 92.0 [86.0, 97.0] | 100.0 [96.3, 100.0]† | 22.0 [13.0, 32.0] |
| Qwen3.5-9B | solve | v12 / v15 | 100 | 93.0 [87.0, 98.0] | 100.0 [96.3, 100.0]† | 93.0 [86.0, 99.0] | 100.0 [96.3, 100.0]† | 33.0 [20.0, 47.0] |
| Qwen3.5-9B | solve | v13 / v16 | 100 | 87.0 [80.0, 94.0] | 100.0 [96.3, 100.0]† | 82.0 [73.0, 90.0] | 100.0 [96.3, 100.0]† | 18.0 [10.0, 28.0] |
| Qwen3.5-9B | validate_domain | v11 / v14 | 120 | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 32.5 [20.0, 48.3] |
| Qwen3.5-9B | validate_domain | v12 / v15 | 120 | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 25.8 [16.7, 38.3] |
| Qwen3.5-9B | validate_domain | v13 / v16 | 120 | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 20.0 [13.3, 30.0] |
| Qwen3.5-9B | validate_problem | v11 / v14 | 200 | 95.5 [93.5, 97.5] | 100.0 [98.1, 100.0]† | 91.0 [85.0, 96.0] | 100.0 [98.1, 100.0]† | 67.5 [60.5, 73.5] |
| Qwen3.5-9B | validate_problem | v12 / v15 | 200 | 94.5 [92.0, 97.0] | 100.0 [98.1, 100.0]† | 90.5 [84.0, 95.5] | 100.0 [98.1, 100.0]† | 63.0 [56.0, 70.0] |
| Qwen3.5-9B | validate_problem | v13 / v16 | 200 | 94.5 [92.5, 96.5] | 100.0 [98.1, 100.0]† | 90.5 [83.5, 96.5] | 100.0 [98.1, 100.0]† | 67.0 [59.0, 74.5] |
| Qwen3.5-9B | validate_plan | v11 / v14 | 1000 | 93.4 [87.4, 98.0] | 99.0 [97.5, 100.0] | 95.7 [91.1, 99.0] | 100.0 [99.6, 100.0]† | 80.9 [75.1, 86.5] |
| Qwen3.5-9B | validate_plan | v12 / v15 | 1000 | 94.8 [90.7, 98.1] | 100.0 [99.6, 100.0]† | 95.7 [91.8, 98.8] | 100.0 [99.6, 100.0]† | 77.1 [70.3, 83.8] |
| Qwen3.5-9B | validate_plan | v13 / v16 | 1000 | 93.9 [89.9, 97.3] | 94.7 [86.0, 100.0] | 96.4 [93.1, 99.0] | 100.0 [99.6, 100.0]† | 81.4 [75.5, 87.0] |
| Qwen3.5-9B | simulate | v11 / v14 | 100 | 23.0 [11.0, 37.0] | 100.0 [96.3, 100.0]† | 24.0 [12.0, 37.0] | 100.0 [96.3, 100.0]† | 13.0 [4.0, 22.0] |
| Qwen3.5-9B | simulate | v12 / v15 | 100 | 6.0 [1.0, 12.0] | 44.0 [30.0, 58.0] | 2.0 [0.0, 6.0] | 100.0 [96.3, 100.0]† | 5.0 [0.0, 12.0] |
| Qwen3.5-9B | simulate | v13 / v16 | 100 | 23.0 [11.0, 37.0] | 100.0 [96.3, 100.0]† | 23.0 [12.0, 36.0] | 100.0 [96.3, 100.0]† | 10.0 [1.0, 22.0] |
| Qwen3.6-35B | solve | v11 / v14 | 100 | 78.0 [71.0, 85.0] | 95.0 [91.0, 98.0] | 87.0 [81.0, 93.0] | 100.0 [96.3, 100.0]† | 17.0 [7.0, 29.0] |
| Qwen3.6-35B | solve | v12 / v15 | 100 | 78.0 [68.0, 87.0] | 83.0 [73.0, 92.0] | 94.0 [89.0, 98.0] | 100.0 [96.3, 100.0]† | 42.0 [32.0, 52.0] |
| Qwen3.6-35B | solve | v13 / v16 | 100 | 75.0 [66.0, 83.0] | 85.0 [76.0, 93.0] | 81.0 [71.0, 90.0] | 99.0 [97.0, 100.0] | 17.0 [7.0, 29.0] |
| Qwen3.6-35B | validate_domain | v11 / v14 | 120 | 97.5 [92.5, 100.0] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 74.2 [63.3, 84.2] |
| Qwen3.6-35B | validate_domain | v12 / v15 | 120 | 99.2 [97.5, 100.0] | 100.0 [96.9, 100.0]† | 98.3 [95.0, 100.0] | 100.0 [96.9, 100.0]† | 81.7 [72.5, 90.0] |
| Qwen3.6-35B | validate_domain | v13 / v16 | 120 | 99.2 [97.5, 100.0] | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 100.0 [96.9, 100.0]† | 73.3 [60.8, 85.0] |
| Qwen3.6-35B | validate_problem | v11 / v14 | 200 | 95.0 [91.5, 98.0] | 100.0 [98.1, 100.0]† | 98.0 [96.0, 99.5] | 100.0 [98.1, 100.0]† | 76.5 [72.0, 81.0] |
| Qwen3.6-35B | validate_problem | v12 / v15 | 200 | 97.5 [95.5, 99.0] | 100.0 [98.1, 100.0]† | 98.0 [96.0, 99.5] | 100.0 [98.1, 100.0]† | 74.0 [69.5, 78.0] |
| Qwen3.6-35B | validate_problem | v13 / v16 | 200 | 96.0 [94.0, 98.0] | 98.0 [96.0, 99.5] | 96.0 [93.0, 98.5] | 100.0 [98.1, 100.0]† | 73.5 [67.5, 79.5] |
| Qwen3.6-35B | validate_plan | v11 / v14 | 1000 | 98.7 [97.9, 99.4] | 90.8 [80.8, 97.4] | 97.9 [96.4, 99.2] | 100.0 [99.6, 100.0]† | 90.6 [86.9, 93.9] |
| Qwen3.6-35B | validate_plan | v12 / v15 | 1000 | 97.0 [94.8, 98.8] | 84.3 [71.8, 94.6] | 98.8 [97.8, 99.6] | 100.0 [99.6, 100.0]† | 90.7 [87.8, 93.4] |
| Qwen3.6-35B | validate_plan | v13 / v16 | 1000 | 97.8 [96.4, 99.0] | 74.3 [59.8, 86.6] | 99.2 [98.6, 99.7] | 100.0 [99.6, 100.0]† | 90.0 [86.6, 93.2] |
| Qwen3.6-35B | simulate | v11 / v14 | 100 | 33.0 [20.0, 47.0] | 100.0 [96.3, 100.0]† | 35.0 [22.0, 49.0] | 100.0 [96.3, 100.0]† | 28.0 [14.0, 43.0] |
| Qwen3.6-35B | simulate | v12 / v15 | 100 | 23.0 [11.0, 36.0] | 99.0 [97.0, 100.0] | 24.0 [12.0, 37.0] | 100.0 [96.3, 100.0]† | 7.0 [1.0, 15.0] |
| Qwen3.6-35B | simulate | v13 / v16 | 100 | 29.0 [16.0, 43.0] | 100.0 [96.3, 100.0]† | 18.0 [9.0, 28.0] | 100.0 [96.3, 100.0]† | 18.0 [9.0, 28.0] |
| Gemma-26B, Part B (neutral prompt) | validate_plan | v11 / v14 | 1000 | 90.4 [86.6, 93.8] | 44.2 [27.3, 61.3] | 98.4 [96.8, 99.6] | 98.2 [95.5, 100.0] | – |
| Gemma-26B, Part B (neutral prompt) | validate_plan | v12 / v15 | 1000 | 90.3 [85.8, 94.4] | 29.7 [13.0, 47.5] | 98.9 [97.7, 99.7] | 97.2 [93.5, 100.0] | – |
| Gemma-26B, Part B (neutral prompt) | validate_plan | v13 / v16 | 1000 | 87.7 [83.3, 91.8] | 6.7 [0.7, 15.1] | 98.5 [97.0, 99.6] | 98.9 [97.2, 100.0] | – |

Spread over the three wordings (max − min, points):

| model | task | invocation, plain | delivered, plain | invocation, steered | delivered, steered | delivered, unaided |
|---|---|---|---|---|---|---|
| Gemma-26B | solve | 100.0–100.0 (0.0) | 92.0–93.0 (1.0) | 100.0–100.0 (0.0) | 95.0–96.0 (1.0) | 16.0–32.0 (16.0) |
| Gemma-26B | validate_domain | 100.0–100.0 (0.0) | 97.5–99.2 (1.7) | 100.0–100.0 (0.0) | 98.3–100.0 (1.7) | 77.5–80.8 (3.3) |
| Gemma-26B | validate_problem | 100.0–100.0 (0.0) | 98.5–100.0 (1.5) | 100.0–100.0 (0.0) | 99.0–100.0 (1.0) | 76.0–76.5 (0.5) |
| Gemma-26B | validate_plan | 3.9–31.0 (27.1) | 87.2–90.4 (3.2) | 92.5–93.9 (1.4) | 96.5–96.8 (0.3) | 88.2–88.4 (0.2) |
| Gemma-26B | simulate | 99.0–100.0 (1.0) | 0.0–24.0 (24.0) | 100.0–100.0 (0.0) | 0.0–23.0 (23.0) | 0.0–36.0 (36.0) |
| Qwen3.5-9B | solve | 100.0–100.0 (0.0) | 86.0–93.0 (7.0) | 100.0–100.0 (0.0) | 82.0–93.0 (11.0) | 18.0–33.0 (15.0) |
| Qwen3.5-9B | validate_domain | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) | 100.0–100.0 (0.0) | 20.0–32.5 (12.5) |
| Qwen3.5-9B | validate_problem | 100.0–100.0 (0.0) | 94.5–95.5 (1.0) | 100.0–100.0 (0.0) | 90.5–91.0 (0.5) | 63.0–67.5 (4.5) |
| Qwen3.5-9B | validate_plan | 94.7–100.0 (5.3) | 93.4–94.8 (1.4) | 100.0–100.0 (0.0) | 95.7–96.4 (0.7) | 77.1–81.4 (4.3) |
| Qwen3.5-9B | simulate | 44.0–100.0 (56.0) | 6.0–23.0 (17.0) | 100.0–100.0 (0.0) | 2.0–24.0 (22.0) | 5.0–13.0 (8.0) |
| Qwen3.6-35B | solve | 83.0–95.0 (12.0) | 75.0–78.0 (3.0) | 99.0–100.0 (1.0) | 81.0–94.0 (13.0) | 17.0–42.0 (25.0) |
| Qwen3.6-35B | validate_domain | 100.0–100.0 (0.0) | 97.5–99.2 (1.7) | 100.0–100.0 (0.0) | 98.3–100.0 (1.7) | 73.3–81.7 (8.3) |
| Qwen3.6-35B | validate_problem | 98.0–100.0 (2.0) | 95.0–97.5 (2.5) | 100.0–100.0 (0.0) | 96.0–98.0 (2.0) | 73.5–76.5 (3.0) |
| Qwen3.6-35B | validate_plan | 74.3–90.8 (16.5) | 97.0–98.7 (1.7) | 100.0–100.0 (0.0) | 97.9–99.2 (1.3) | 90.0–90.7 (0.7) |
| Qwen3.6-35B | simulate | 99.0–100.0 (1.0) | 23.0–33.0 (10.0) | 100.0–100.0 (0.0) | 18.0–35.0 (17.0) | 7.0–28.0 (21.0) |

#### S2-T. Classical against numeric (pooled over wordings)

Domains per track: classical 10, numeric 10. The bootstrap resamples the domains of one track only.

| model | task | track | n per arm | delivered, plain | invocation, plain | delivered, steered | invocation, steered | delivered, unaided |
|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | classical | 150 | 96.7 [92.0, 100.0] | 100.0 [97.5, 100.0]† | 98.7 [96.0, 100.0] | 100.0 [97.5, 100.0]† | 15.3 [5.3, 27.3] |
| Gemma-26B | solve | numeric | 150 | 88.0 [80.0, 95.3] | 100.0 [97.5, 100.0]† | 92.0 [85.3, 98.7] | 100.0 [97.5, 100.0]† | 27.3 [15.3, 40.7] |
| Gemma-26B | validate_domain | classical | 180 | 98.9 [96.7, 100.0] | 100.0 [97.9, 100.0]† | 99.4 [98.3, 100.0] | 100.0 [97.9, 100.0]† | 91.1 [86.1, 96.1] |
| Gemma-26B | validate_domain | numeric | 180 | 97.8 [94.4, 100.0] | 100.0 [97.9, 100.0]† | 98.3 [95.6, 100.0] | 100.0 [97.9, 100.0]† | 67.8 [46.7, 89.4] |
| Gemma-26B | validate_problem | classical | 300 | 99.7 [99.0, 100.0] | 100.0 [98.7, 100.0]† | 99.7 [99.0, 100.0] | 100.0 [98.7, 100.0]† | 75.0 [67.3, 83.3] |
| Gemma-26B | validate_problem | numeric | 300 | 99.3 [98.3, 100.0] | 100.0 [98.7, 100.0]† | 99.7 [99.0, 100.0] | 100.0 [98.7, 100.0]† | 77.3 [69.0, 85.0] |
| Gemma-26B | validate_plan | classical | 1500 | 88.0 [79.7, 94.7] | 22.8 [4.7, 42.9] | 96.0 [89.6, 99.6] | 88.1 [71.0, 100.0] | 88.3 [81.1, 94.0] |
| Gemma-26B | validate_plan | numeric | 1500 | 90.3 [86.1, 94.1] | 17.2 [3.9, 34.5] | 97.3 [95.3, 98.8] | 98.1 [94.5, 100.0] | 88.3 [83.7, 92.3] |
| Gemma-26B | simulate | classical | 150 | 7.3 [2.0, 15.3] | 99.3 [98.0, 100.0] | 8.7 [2.7, 16.0] | 100.0 [97.5, 100.0]† | 16.0 [4.0, 31.3] |
| Gemma-26B | simulate | numeric | 150 | 9.3 [4.0, 15.3] | 100.0 [97.5, 100.0]† | 8.0 [2.7, 14.7] | 100.0 [97.5, 100.0]† | 32.0 [17.3, 46.0] |
| Qwen3.5-9B | solve | classical | 150 | 94.0 [88.7, 98.7] | 100.0 [97.5, 100.0]† | 93.3 [89.3, 97.3] | 100.0 [97.5, 100.0]† | 16.0 [6.0, 26.7] |
| Qwen3.5-9B | solve | numeric | 150 | 83.3 [72.7, 93.3] | 100.0 [97.5, 100.0]† | 84.7 [74.0, 94.0] | 100.0 [97.5, 100.0]† | 32.7 [22.7, 42.7] |
| Qwen3.5-9B | validate_domain | classical | 180 | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 35.6 [21.1, 54.4] |
| Qwen3.5-9B | validate_domain | numeric | 180 | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 16.7 [15.0, 18.3] |
| Qwen3.5-9B | validate_problem | classical | 300 | 95.0 [92.3, 97.7] | 100.0 [98.7, 100.0]† | 94.0 [89.3, 97.7] | 100.0 [98.7, 100.0]† | 67.7 [57.7, 75.3] |
| Qwen3.5-9B | validate_problem | numeric | 300 | 94.7 [91.7, 97.7] | 100.0 [98.7, 100.0]† | 87.3 [76.7, 96.7] | 100.0 [98.7, 100.0]† | 64.0 [56.3, 70.3] |
| Qwen3.5-9B | validate_plan | classical | 1500 | 97.7 [95.3, 99.5] | 99.6 [98.8, 100.0] | 98.7 [96.7, 100.0] | 100.0 [99.7, 100.0]† | 80.5 [72.3, 88.2] |
| Qwen3.5-9B | validate_plan | numeric | 1500 | 90.4 [82.4, 96.7] | 96.2 [89.7, 100.0] | 93.1 [86.4, 98.3] | 100.0 [99.7, 100.0]† | 79.1 [70.7, 87.3] |
| Qwen3.5-9B | simulate | classical | 150 | 13.3 [2.0, 28.7] | 78.7 [73.3, 84.0] | 15.3 [4.0, 31.3] | 100.0 [97.5, 100.0]† | 12.7 [4.0, 22.7] |
| Qwen3.5-9B | simulate | numeric | 150 | 21.3 [8.0, 35.3] | 84.0 [76.7, 91.3] | 17.3 [7.3, 28.0] | 100.0 [97.5, 100.0]† | 6.0 [0.0, 13.3] |
| Qwen3.6-35B | solve | classical | 150 | 74.7 [63.3, 83.3] | 82.0 [73.3, 90.7] | 91.3 [84.0, 96.0] | 99.3 [98.0, 100.0] | 14.0 [7.3, 21.3] |
| Qwen3.6-35B | solve | numeric | 150 | 79.3 [69.3, 88.7] | 93.3 [85.3, 99.3] | 83.3 [76.0, 90.7] | 100.0 [97.5, 100.0]† | 36.7 [22.7, 52.0] |
| Qwen3.6-35B | validate_domain | classical | 180 | 97.8 [93.3, 100.0] | 100.0 [97.9, 100.0]† | 98.9 [96.7, 100.0] | 100.0 [97.9, 100.0]† | 87.8 [81.1, 93.9] |
| Qwen3.6-35B | validate_domain | numeric | 180 | 99.4 [98.3, 100.0] | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 100.0 [97.9, 100.0]† | 65.0 [51.1, 78.9] |
| Qwen3.6-35B | validate_problem | classical | 300 | 96.3 [93.3, 99.0] | 99.7 [99.0, 100.0] | 96.3 [93.7, 98.7] | 100.0 [98.7, 100.0]† | 72.7 [65.0, 80.0] |
| Qwen3.6-35B | validate_problem | numeric | 300 | 96.0 [93.7, 98.3] | 99.0 [98.0, 100.0] | 98.3 [96.0, 100.0] | 100.0 [98.7, 100.0]† | 76.7 [72.7, 80.7] |
| Qwen3.6-35B | validate_plan | classical | 1500 | 97.8 [96.7, 98.8] | 76.9 [57.5, 92.9] | 98.6 [97.4, 99.6] | 100.0 [99.7, 100.0]† | 92.1 [86.8, 96.5] |
| Qwen3.6-35B | validate_plan | numeric | 1500 | 97.9 [95.7, 99.6] | 89.4 [78.9, 95.9] | 98.7 [97.3, 99.7] | 100.0 [99.7, 100.0]† | 88.7 [85.6, 91.9] |
| Qwen3.6-35B | simulate | classical | 150 | 32.0 [14.0, 52.7] | 100.0 [97.5, 100.0]† | 25.3 [10.0, 43.3] | 100.0 [97.5, 100.0]† | 17.3 [6.0, 30.7] |
| Qwen3.6-35B | simulate | numeric | 150 | 24.7 [10.7, 40.0] | 99.3 [98.0, 100.0] | 26.0 [12.7, 40.7] | 100.0 [97.5, 100.0]† | 18.0 [8.0, 28.0] |

#### S2-D. Per domain, delivered % (plain / steered / unaided), pooled over wordings

Rows per domain and arm: solve 15, validate_domain 18, validate_problem 30, validate_plan 150, simulate 15. Too few for single-domain claims; read for pattern. Counts, Wilson intervals and invocation: `reference/delivered_rerun_secondary/per_domain.csv`.

| domain | track | model | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| barman | cla | Gemma-26B | 80 / 87 / 0 | 100 / 100 / 94 | 100 / 100 / 57 | 58 / 68 / 63 | 0 / 0 / 0 |
| barman | cla | Qwen3.5-9B | 87 / 87 / 0 | 100 / 100 / 17 | 90 / 93 / 63 | 96 / 97 / 57 | 0 / 0 / 0 |
| barman | cla | Qwen3.6-35B | 73 / 60 / 0 | 100 / 100 / 100 | 93 / 93 / 63 | 97 / 98 / 76 | 0 / 0 / 0 |
| blocksworld | cla | Gemma-26B | 100 / 100 / 27 | 100 / 100 / 100 | 100 / 97 / 87 | 100 / 100 / 100 | 7 / 7 / 20 |
| blocksworld | cla | Qwen3.5-9B | 100 / 93 / 27 | 100 / 100 / 17 | 100 / 100 / 73 | 100 / 100 / 95 | 20 / 20 / 0 |
| blocksworld | cla | Qwen3.6-35B | 87 / 93 / 27 | 100 / 100 / 94 | 100 / 100 / 80 | 95 / 95 / 100 | 20 / 13 / 13 |
| depots | cla | Gemma-26B | 100 / 100 / 20 | 100 / 100 / 100 | 97 / 100 / 67 | 89 / 100 / 87 | 0 / 0 / 0 |
| depots | cla | Qwen3.5-9B | 80 / 87 / 20 | 100 / 100 / 17 | 100 / 100 / 63 | 100 / 100 / 63 | 0 / 0 / 0 |
| depots | cla | Qwen3.6-35B | 73 / 93 / 13 | 100 / 100 / 89 | 100 / 100 / 57 | 100 / 100 / 97 | 7 / 0 / 0 |
| gripper | cla | Gemma-26B | 100 / 100 / 60 | 100 / 100 / 83 | 100 / 100 / 83 | 99 / 99 / 96 | 7 / 7 / 0 |
| gripper | cla | Qwen3.5-9B | 100 / 100 / 53 | 100 / 100 / 44 | 93 / 93 / 80 | 100 / 100 / 81 | 13 / 13 / 20 |
| gripper | cla | Qwen3.6-35B | 87 / 100 / 13 | 100 / 100 / 67 | 90 / 90 / 80 | 99 / 98 / 99 | 40 / 40 / 27 |
| miconic | cla | Gemma-26B | 100 / 100 / 20 | 100 / 100 / 83 | 100 / 100 / 77 | 98 / 99 / 94 | 40 / 33 / 67 |
| miconic | cla | Qwen3.5-9B | 100 / 100 / 33 | 100 / 100 / 39 | 90 / 90 / 87 | 100 / 100 / 94 | 73 / 80 / 27 |
| miconic | cla | Qwen3.6-35B | 93 / 93 / 13 | 100 / 100 / 83 | 100 / 100 / 73 | 95 / 100 / 93 | 100 / 87 / 60 |
| parking | cla | Gemma-26B | 100 / 100 / 0 | 100 / 100 / 83 | 100 / 100 / 100 | 85 / 100 / 89 | 0 / 20 / 0 |
| parking | cla | Qwen3.5-9B | 100 / 100 / 0 | 100 / 100 / 67 | 100 / 100 / 70 | 99 / 100 / 82 | 0 / 0 / 0 |
| parking | cla | Qwen3.6-35B | 67 / 93 / 7 | 100 / 100 / 72 | 100 / 100 / 90 | 99 / 99 / 93 | 53 / 40 / 0 |
| rovers | cla | Gemma-26B | 100 / 100 / 0 | 100 / 100 / 100 | 100 / 100 / 57 | 85 / 97 / 91 | 0 / 0 / 0 |
| rovers | cla | Qwen3.5-9B | 100 / 93 / 7 | 100 / 100 / 17 | 100 / 100 / 30 | 97 / 100 / 79 | 0 / 0 / 0 |
| rovers | cla | Qwen3.6-35B | 33 / 93 / 7 | 78 / 89 / 100 | 87 / 93 / 50 | 99 / 100 / 95 | 0 / 0 / 7 |
| satellite | cla | Gemma-26B | 100 / 100 / 7 | 89 / 94 / 100 | 100 / 100 / 83 | 94 / 100 / 95 | 7 / 7 / 47 |
| satellite | cla | Qwen3.5-9B | 93 / 93 / 20 | 100 / 100 / 100 | 90 / 77 / 77 | 89 / 90 / 95 | 0 / 13 / 20 |
| satellite | cla | Qwen3.6-35B | 80 / 93 / 33 | 100 / 100 / 94 | 93 / 90 / 87 | 97 / 100 / 97 | 60 / 47 / 47 |
| tpp | cla | Gemma-26B | 87 / 100 / 0 | 100 / 100 / 83 | 100 / 100 / 70 | 77 / 99 / 76 | 0 / 0 / 0 |
| tpp | cla | Qwen3.5-9B | 80 / 80 / 0 | 100 / 100 / 22 | 97 / 97 / 70 | 96 / 100 / 70 | 0 / 0 / 13 |
| tpp | cla | Qwen3.6-35B | 67 / 93 / 0 | 100 / 100 / 89 | 100 / 100 / 70 | 100 / 100 / 78 | 0 / 0 / 7 |
| zenotravel | cla | Gemma-26B | 100 / 100 / 20 | 100 / 100 / 83 | 100 / 100 / 70 | 95 / 98 / 93 | 13 / 13 / 27 |
| zenotravel | cla | Qwen3.5-9B | 100 / 100 / 0 | 100 / 100 / 17 | 90 / 90 / 63 | 100 / 100 / 88 | 27 / 27 / 47 |
| zenotravel | cla | Qwen3.6-35B | 87 / 100 / 27 | 100 / 100 / 89 | 100 / 97 / 77 | 96 / 95 / 93 | 40 / 27 / 13 |
| block-grouping | num | Gemma-26B | 100 / 100 / 47 | 100 / 100 / 17 | 100 / 100 / 77 | 87 / 99 / 85 | 7 / 7 / 60 |
| block-grouping | num | Qwen3.5-9B | 73 / 73 / 33 | 100 / 100 / 17 | 90 / 87 / 47 | 81 / 89 / 75 | 13 / 13 / 0 |
| block-grouping | num | Qwen3.6-35B | 87 / 80 / 80 | 100 / 100 / 61 | 100 / 100 / 77 | 98 / 100 / 85 | 7 / 13 / 40 |
| counters | num | Gemma-26B | 80 / 73 / 47 | 100 / 100 / 100 | 100 / 100 / 73 | 93 / 97 / 81 | 7 / 7 / 33 |
| counters | num | Qwen3.5-9B | 53 / 53 / 33 | 100 / 100 / 17 | 100 / 100 / 40 | 61 / 67 / 66 | 0 / 0 / 0 |
| counters | num | Qwen3.6-35B | 53 / 60 / 20 | 100 / 100 / 83 | 97 / 100 / 63 | 91 / 95 / 85 | 20 / 7 / 7 |
| delivery | num | Gemma-26B | 73 / 87 / 33 | 83 / 89 / 67 | 100 / 97 / 73 | 90 / 98 / 90 | 0 / 0 / 0 |
| delivery | num | Qwen3.5-9B | 100 / 100 / 27 | 100 / 100 / 17 | 90 / 90 / 60 | 100 / 100 / 88 | 0 / 0 / 0 |
| delivery | num | Qwen3.6-35B | 60 / 80 / 13 | 100 / 100 / 89 | 90 / 93 / 77 | 100 / 100 / 93 | 0 / 0 / 0 |
| depot | num | Gemma-26B | 80 / 87 / 0 | 100 / 100 / 100 | 100 / 100 / 50 | 75 / 90 / 73 | 0 / 0 / 0 |
| depot | num | Qwen3.5-9B | 80 / 87 / 0 | 100 / 100 / 22 | 100 / 100 / 70 | 87 / 100 / 53 | 0 / 0 / 0 |
| depot | num | Qwen3.6-35B | 60 / 73 / 13 | 100 / 100 / 100 | 90 / 90 / 80 | 100 / 100 / 84 | 0 / 20 / 0 |
| drone | num | Gemma-26B | 80 / 73 / 7 | 100 / 100 / 28 | 100 / 100 / 93 | 90 / 97 / 94 | 0 / 0 / 27 |
| drone | num | Qwen3.5-9B | 60 / 60 / 27 | 100 / 100 / 17 | 100 / 100 / 67 | 90 / 89 / 75 | 20 / 20 / 0 |
| drone | num | Qwen3.6-35B | 80 / 73 / 27 | 100 / 100 / 61 | 100 / 100 / 90 | 99 / 99 / 95 | 20 / 20 / 7 |
| farmland | num | Gemma-26B | 100 / 100 / 13 | 100 / 100 / 100 | 100 / 100 / 90 | 100 / 100 / 97 | 20 / 20 / 53 |
| farmland | num | Qwen3.5-9B | 100 / 100 / 47 | 100 / 100 / 11 | 100 / 100 / 73 | 98 / 100 / 100 | 53 / 40 / 0 |
| farmland | num | Qwen3.6-35B | 100 / 100 / 27 | 100 / 100 / 33 | 100 / 100 / 77 | 100 / 100 / 93 | 53 / 40 / 33 |
| gardening | num | Gemma-26B | 100 / 100 / 33 | 94 / 94 / 33 | 97 / 100 / 70 | 95 / 100 / 87 | 20 / 20 / 53 |
| gardening | num | Qwen3.5-9B | 87 / 93 / 47 | 100 / 100 / 17 | 90 / 50 / 70 | 100 / 97 / 69 | 27 / 33 / 7 |
| gardening | num | Qwen3.6-35B | 100 / 87 / 53 | 94 / 100 / 56 | 97 / 100 / 80 | 100 / 100 / 81 | 27 / 33 / 33 |
| pogo_stick | num | Gemma-26B | 67 / 100 / 7 | 100 / 100 / 100 | 97 / 100 / 90 | 91 / 100 / 87 | 0 / 0 / 40 |
| pogo_stick | num | Qwen3.5-9B | 100 / 100 / 13 | 100 / 100 / 17 | 97 / 67 / 70 | 98 / 100 / 96 | 0 / 0 / 0 |
| pogo_stick | num | Qwen3.6-35B | 80 / 100 / 13 | 100 / 100 / 83 | 93 / 100 / 77 | 100 / 98 / 97 | 0 / 0 / 0 |
| sailing | num | Gemma-26B | 100 / 100 / 67 | 100 / 100 / 100 | 100 / 100 / 90 | 85 / 96 / 95 | 13 / 0 / 53 |
| sailing | num | Qwen3.5-9B | 80 / 80 / 40 | 100 / 100 / 17 | 90 / 80 / 70 | 90 / 90 / 81 | 60 / 20 / 20 |
| sailing | num | Qwen3.6-35B | 80 / 87 / 73 | 100 / 100 / 56 | 100 / 100 / 70 | 92 / 95 / 86 | 67 / 67 / 27 |
| zenotravel-numeric | num | Gemma-26B | 100 / 100 / 20 | 100 / 100 / 33 | 100 / 100 / 67 | 97 / 96 / 94 | 27 / 27 / 0 |
| zenotravel-numeric | num | Qwen3.5-9B | 100 / 100 / 60 | 100 / 100 / 17 | 90 / 100 / 73 | 100 / 100 / 87 | 40 / 47 / 33 |
| zenotravel-numeric | num | Qwen3.6-35B | 93 / 93 / 47 | 100 / 100 / 28 | 93 / 100 / 77 | 99 / 99 / 89 | 53 / 60 / 33 |

#### S2-C. Cost-of-pass multiplier by price ratio, split by track (delivered score)

> **Mark added 2026-11-26 (nothing above or below is rewritten):** the **solve and simulate** rows of this block divide by the October rerun's no-tools arm, whose system message was faulty on those two tasks, so they understate what the tools cost there (for example Qwen3.5-9B on solve: 1.37 here, 2.17 on the matched run). For those two tasks use `tools/reanalysis/out/token_consumption.md` (descriptive, post hoc; `development/token_consumption/README.md`). The validation-task rows reproduce exactly and stand.

Cost-of-pass = (input + r × output tokens, summed over all turns) / delivered successes; multiplier = tool arm ÷ unaided Part C (same run, same grader, same fixtures); below 1 the tool arm is cheaper per delivered success. r = output:input price ratio. Domain-cluster bootstrap 95%, the same domain draw for both arms (seed 20261002, 10,000 draws); draws where an arm has no success are dropped and counted. Track *all* reproduces `secondary.json` at 1, 3, 4 and 5:1; 2:1 and the track split are new here. Tokens per trial in the last columns.

**tools, plain ÷ unaided**

| model | task | track | domains | × at 1:1 | × at 2:1 | × at 3:1 | × at 4:1 | × at 5:1 | tokens/trial, tools | tokens/trial, unaided |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | classical | 10 | 0.68 [0.23, 1.37] (1 draw dropped) | 0.45 [0.15, 0.91] (1 draw dropped) | 0.35 [0.12, 0.71] (1 draw dropped) | 0.30 [0.10, 0.60] (1 draw dropped) | 0.27 [0.09, 0.54] (1 draw dropped) | 18,241 | 4,264 |
| Gemma-26B | solve | numeric | 10 | 2.07 [1.07, 3.30] | 1.42 [0.72, 2.31] | 1.14 [0.57, 1.86] | 0.97 [0.49, 1.61] | 0.87 [0.44, 1.45] | 22,540 | 3,385 |
| Gemma-26B | solve | all | 20 | 1.23 [0.68, 1.98] | 0.82 [0.46, 1.35] | 0.65 [0.36, 1.07] | 0.56 [0.31, 0.91] | 0.50 [0.28, 0.82] | 20,391 | 3,825 |
| Gemma-26B | validate_domain | classical | 10 | 5.78 [5.05, 6.82] | 4.43 [3.87, 5.21] | 3.70 [3.20, 4.37] | 3.24 [2.79, 3.87] | 2.93 [2.50, 3.51] | 9,017 | 1,436 |
| Gemma-26B | validate_domain | numeric | 10 | 4.48 [3.02, 6.14] | 3.43 [2.33, 4.62] | 2.86 [1.95, 3.82] | 2.50 [1.71, 3.33] | 2.26 [1.55, 3.00] | 9,031 | 1,397 |
| Gemma-26B | validate_domain | all | 20 | 5.15 [4.22, 6.10] | 3.94 [3.25, 4.63] | 3.29 [2.71, 3.87] | 2.88 [2.38, 3.39] | 2.60 [2.14, 3.07] | 9,024 | 1,417 |
| Gemma-26B | validate_problem | classical | 10 | 4.42 [3.53, 5.53] | 3.54 [2.82, 4.39] | 3.05 [2.41, 3.75] | 2.73 [2.16, 3.36] | 2.51 [1.98, 3.08] | 10,823 | 1,843 |
| Gemma-26B | validate_problem | numeric | 10 | 4.60 [3.83, 5.42] | 3.80 [3.10, 4.52] | 3.33 [2.67, 3.99] | 3.02 [2.39, 3.65] | 2.80 [2.20, 3.41] | 11,149 | 1,885 |
| Gemma-26B | validate_problem | all | 20 | 4.51 [3.90, 5.17] | 3.67 [3.14, 4.23] | 3.19 [2.71, 3.69] | 2.87 [2.43, 3.34] | 2.65 [2.23, 3.09] | 10,986 | 1,864 |
| Gemma-26B | validate_plan | classical | 10 | 2.54 [2.07, 3.26] | 2.06 [1.75, 2.50] | 1.81 [1.58, 2.12] | 1.66 [1.47, 1.90] | 1.55 [1.40, 1.75] | 6,513 | 2,577 |
| Gemma-26B | validate_plan | numeric | 10 | 2.55 [2.14, 3.14] | 2.13 [1.84, 2.53] | 1.90 [1.68, 2.21] | 1.76 [1.57, 2.01] | 1.66 [1.50, 1.87] | 6,523 | 2,503 |
| Gemma-26B | validate_plan | all | 20 | 2.54 [2.21, 2.98] | 2.09 [1.87, 2.38] | 1.85 [1.68, 2.06] | 1.70 [1.57, 1.87] | 1.60 [1.49, 1.74] | 6,518 | 2,540 |
| Gemma-26B | simulate | classical | 10 | 10.52 [5.88, 23.38] (62 draws dropped) | 6.87 [3.84, 15.18] (62 draws dropped) | 5.32 [2.97, 11.73] (62 draws dropped) | 4.46 [2.48, 9.83] (62 draws dropped) | 3.91 [2.18, 8.63] (62 draws dropped) | 21,453 | 4,448 |
| Gemma-26B | simulate | numeric | 10 | 14.50 [7.36, 32.32] (1 draw dropped) | 9.54 [4.85, 21.18] (1 draw dropped) | 7.48 [3.81, 16.66] (1 draw dropped) | 6.36 [3.24, 14.16] (1 draw dropped) | 5.65 [2.86, 12.57] (1 draw dropped) | 22,189 | 5,245 |
| Gemma-26B | simulate | all | 20 | 12.97 [8.16, 22.26] | 8.49 [5.36, 14.55] | 6.62 [4.16, 11.36] | 5.59 [3.51, 9.60] | 4.93 [3.09, 8.50] | 21,821 | 4,847 |
| Qwen3.5-9B | solve | classical | 10 | 0.49 [0.17, 0.97] (3 draws dropped) | 0.31 [0.11, 0.61] (3 draws dropped) | 0.24 [0.08, 0.46] (3 draws dropped) | 0.20 [0.07, 0.39] (3 draws dropped) | 0.17 [0.06, 0.34] (3 draws dropped) | 15,580 | 5,408 |
| Qwen3.5-9B | solve | numeric | 10 | 2.94 [1.71, 4.47] | 1.90 [1.07, 2.97] | 1.47 [0.83, 2.33] | 1.25 [0.70, 1.99] | 1.10 [0.62, 1.76] | 33,943 | 4,529 |
| Qwen3.5-9B | solve | all | 20 | 1.37 [0.73, 2.28] | 0.87 [0.46, 1.47] | 0.67 [0.36, 1.14] | 0.57 [0.30, 0.96] | 0.50 [0.26, 0.85] | 24,761 | 4,969 |
| Qwen3.5-9B | validate_domain | classical | 10 | 1.44 [0.76, 2.70] | 0.92 [0.48, 1.79] | 0.70 [0.36, 1.39] | 0.58 [0.30, 1.16] | 0.51 [0.26, 1.02] | 9,992 | 2,475 |
| Qwen3.5-9B | validate_domain | numeric | 10 | 0.71 [0.57, 0.93] | 0.46 [0.35, 0.64] | 0.35 [0.26, 0.50] | 0.29 [0.22, 0.42] | 0.25 [0.19, 0.37] | 9,959 | 2,335 |
| Qwen3.5-9B | validate_domain | all | 20 | 1.08 [0.71, 1.68] | 0.70 [0.45, 1.10] | 0.53 [0.34, 0.85] | 0.44 [0.28, 0.71] | 0.38 [0.25, 0.62] | 9,976 | 2,405 |
| Qwen3.5-9B | validate_problem | classical | 10 | 5.18 [4.05, 6.44] | 4.04 [3.12, 5.11] | 3.42 [2.57, 4.42] | 3.03 [2.22, 4.00] | 2.76 [1.98, 3.69] | 13,703 | 1,886 |
| Qwen3.5-9B | validate_problem | numeric | 10 | 3.75 [2.80, 4.73] | 2.79 [1.96, 3.70] | 2.30 [1.56, 3.14] | 2.00 [1.33, 2.79] | 1.80 [1.18, 2.54] | 12,708 | 2,292 |
| Qwen3.5-9B | validate_problem | all | 20 | 4.39 [3.58, 5.27] | 3.33 [2.63, 4.12] | 2.78 [2.14, 3.51] | 2.44 [1.85, 3.12] | 2.21 [1.65, 2.86] | 13,205 | 2,089 |
| Qwen3.5-9B | validate_plan | classical | 10 | 3.79 [2.82, 5.70] | 2.63 [1.97, 3.95] | 2.10 [1.57, 3.16] | 1.80 [1.34, 2.71] | 1.60 [1.19, 2.41] | 14,900 | 3,238 |
| Qwen3.5-9B | validate_plan | numeric | 10 | 4.16 [3.52, 5.26] | 3.00 [2.50, 3.86] | 2.45 [2.01, 3.19] | 2.12 [1.73, 2.80] | 1.91 [1.54, 2.54] | 14,487 | 3,044 |
| Qwen3.5-9B | validate_plan | all | 20 | 3.97 [3.29, 4.99] | 2.81 [2.31, 3.56] | 2.26 [1.85, 2.88] | 1.95 [1.59, 2.49] | 1.74 [1.41, 2.24] | 14,694 | 3,141 |
| Qwen3.5-9B | simulate | classical | 10 | 6.00 [2.24, 23.67] (68 draws dropped) | 3.98 [1.50, 15.69] (68 draws dropped) | 3.12 [1.18, 12.33] (68 draws dropped) | 2.65 [1.00, 10.42] (68 draws dropped) | 2.34 [0.89, 9.22] (68 draws dropped) | 26,732 | 4,234 |
| Qwen3.5-9B | simulate | numeric | 10 | 1.13 [0.21, 2.32] (278 draws dropped) | 0.75 [0.14, 1.57] (278 draws dropped) | 0.59 [0.11, 1.26] (278 draws dropped) | 0.51 [0.09, 1.09] (278 draws dropped) | 0.46 [0.08, 0.97] (278 draws dropped) | 20,104 | 5,024 |
| Qwen3.5-9B | simulate | all | 20 | 2.72 [1.22, 5.76] | 1.81 [0.80, 3.80] | 1.42 [0.63, 2.98] | 1.21 [0.54, 2.52] | 1.08 [0.48, 2.24] | 23,418 | 4,629 |
| Qwen3.6-35B | solve | classical | 10 | 0.92 [0.46, 1.56] | 0.63 [0.31, 1.08] | 0.51 [0.26, 0.88] | 0.45 [0.22, 0.77] | 0.41 [0.21, 0.70] | 22,198 | 4,546 |
| Qwen3.6-35B | solve | numeric | 10 | 3.13 [1.86, 4.88] | 2.06 [1.22, 3.23] | 1.63 [0.97, 2.55] | 1.40 [0.83, 2.17] | 1.25 [0.75, 1.94] | 30,150 | 4,454 |
| Qwen3.6-35B | solve | all | 20 | 1.91 [1.16, 2.94] | 1.28 [0.78, 1.97] | 1.02 [0.63, 1.57] | 0.89 [0.55, 1.35] | 0.80 [0.50, 1.22] | 26,174 | 4,500 |
| Qwen3.6-35B | validate_domain | classical | 10 | 4.52 [4.12, 5.03] | 3.05 [2.76, 3.38] | 2.38 [2.13, 2.66] | 1.99 [1.77, 2.24] | 1.75 [1.53, 1.98] | 9,999 | 1,987 |
| Qwen3.6-35B | validate_domain | numeric | 10 | 2.99 [2.23, 3.83] | 1.95 [1.42, 2.54] | 1.49 [1.07, 1.97] | 1.24 [0.88, 1.65] | 1.08 [0.76, 1.44] | 9,941 | 2,172 |
| Qwen3.6-35B | validate_domain | all | 20 | 3.71 [3.12, 4.30] | 2.46 [2.04, 2.89] | 1.90 [1.56, 2.25] | 1.59 [1.29, 1.89] | 1.38 [1.12, 1.65] | 9,970 | 2,080 |
| Qwen3.6-35B | validate_problem | classical | 10 | 4.12 [3.41, 4.94] | 3.06 [2.53, 3.64] | 2.53 [2.08, 3.01] | 2.20 [1.80, 2.64] | 1.99 [1.62, 2.40] | 11,688 | 2,142 |
| Qwen3.6-35B | validate_problem | numeric | 10 | 4.66 [4.30, 4.98] | 3.63 [3.25, 3.99] | 3.09 [2.71, 3.46] | 2.75 [2.38, 3.13] | 2.52 [2.16, 2.89] | 12,462 | 2,136 |
| Qwen3.6-35B | validate_problem | all | 20 | 4.38 [3.93, 4.83] | 3.34 [2.97, 3.71] | 2.80 [2.47, 3.14] | 2.47 [2.16, 2.78] | 2.24 [1.96, 2.55] | 12,075 | 2,139 |
| Qwen3.6-35B | validate_plan | classical | 10 | 3.26 [2.82, 3.80] | 2.26 [1.93, 2.63] | 1.81 [1.54, 2.11] | 1.56 [1.32, 1.83] | 1.40 [1.18, 1.64] | 12,174 | 3,517 |
| Qwen3.6-35B | validate_plan | numeric | 10 | 3.95 [3.50, 4.52] | 2.81 [2.45, 3.26] | 2.28 [1.96, 2.67] | 1.97 [1.69, 2.32] | 1.77 [1.51, 2.09] | 14,064 | 3,229 |
| Qwen3.6-35B | validate_plan | all | 20 | 3.60 [3.22, 4.02] | 2.52 [2.24, 2.85] | 2.03 [1.79, 2.31] | 1.75 [1.54, 1.99] | 1.57 [1.38, 1.79] | 13,119 | 3,373 |
| Qwen3.6-35B | simulate | classical | 10 | 3.01 [1.57, 4.39] | 2.00 [1.05, 2.93] | 1.56 [0.83, 2.28] | 1.31 [0.70, 1.91] | 1.15 [0.61, 1.68] | 21,422 | 3,854 |
| Qwen3.6-35B | simulate | numeric | 10 | 3.82 [2.26, 7.51] | 2.53 [1.50, 4.94] | 1.98 [1.17, 3.86] | 1.67 [0.98, 3.27] | 1.48 [0.87, 2.90] | 23,448 | 4,483 |
| Qwen3.6-35B | simulate | all | 20 | 3.36 [2.33, 4.85] | 2.23 [1.55, 3.20] | 1.74 [1.21, 2.50] | 1.46 [1.02, 2.11] | 1.29 [0.90, 1.86] | 22,435 | 4,169 |
| pooled (3 models) | solve | classical | 10 | 0.67 [0.31, 1.16] | 0.44 [0.21, 0.76] | 0.35 [0.17, 0.60] | 0.30 [0.14, 0.51] | 0.27 [0.13, 0.46] | 18,673 | 4,740 |
| pooled (3 models) | solve | numeric | 10 | 2.70 [1.66, 4.01] | 1.79 [1.08, 2.68] | 1.41 [0.85, 2.12] | 1.20 [0.73, 1.81] | 1.07 [0.65, 1.62] | 28,878 | 4,123 |
| pooled (3 models) | solve | all | 20 | 1.48 [0.89, 2.27] | 0.97 [0.59, 1.50] | 0.76 [0.46, 1.18] | 0.65 [0.40, 1.01] | 0.58 [0.35, 0.90] | 23,775 | 4,431 |
| pooled (3 models) | validate_domain | classical | 10 | 3.56 [3.05, 4.39] | 2.42 [2.05, 3.01] | 1.90 [1.59, 2.38] | 1.60 [1.32, 2.02] | 1.40 [1.15, 1.78] | 9,669 | 1,966 |
| pooled (3 models) | validate_domain | numeric | 10 | 2.46 [1.97, 2.97] | 1.66 [1.32, 2.01] | 1.29 [1.02, 1.56] | 1.08 [0.85, 1.31] | 0.95 [0.74, 1.15] | 9,644 | 1,968 |
| pooled (3 models) | validate_domain | all | 20 | 3.01 [2.58, 3.52] | 2.04 [1.74, 2.40] | 1.59 [1.35, 1.88] | 1.34 [1.13, 1.59] | 1.17 [0.99, 1.39] | 9,657 | 1,967 |
| pooled (3 models) | validate_problem | classical | 10 | 4.57 [3.87, 5.29] | 3.53 [3.06, 3.96] | 2.97 [2.60, 3.31] | 2.62 [2.29, 2.92] | 2.39 [2.08, 2.66] | 12,072 | 1,957 |
| pooled (3 models) | validate_problem | numeric | 10 | 4.32 [3.82, 4.82] | 3.37 [2.86, 3.88] | 2.85 [2.37, 3.36] | 2.53 [2.07, 3.02] | 2.31 [1.87, 2.78] | 12,106 | 2,104 |
| pooled (3 models) | validate_problem | all | 20 | 4.44 [4.01, 4.88] | 3.45 [3.10, 3.79] | 2.91 [2.60, 3.21] | 2.58 [2.29, 2.86] | 2.35 [2.07, 2.62] | 12,089 | 2,031 |
| pooled (3 models) | validate_plan | classical | 10 | 3.31 [2.76, 4.18] | 2.38 [1.99, 2.99] | 1.95 [1.63, 2.43] | 1.69 [1.42, 2.11] | 1.53 [1.28, 1.91] | 11,196 | 3,110 |
| pooled (3 models) | validate_plan | numeric | 10 | 3.67 [3.26, 4.29] | 2.73 [2.41, 3.20] | 2.27 [1.98, 2.67] | 1.99 [1.74, 2.36] | 1.81 [1.57, 2.14] | 11,691 | 2,925 |
| pooled (3 models) | validate_plan | all | 20 | 3.49 [3.09, 3.99] | 2.55 [2.25, 2.92] | 2.10 [1.85, 2.40] | 1.83 [1.62, 2.11] | 1.66 [1.46, 1.91] | 11,444 | 3,018 |
| pooled (3 models) | simulate | classical | 10 | 4.85 [2.97, 7.89] | 3.21 [1.98, 5.18] | 2.50 [1.55, 4.03] | 2.10 [1.31, 3.38] | 1.85 [1.16, 2.97] | 23,202 | 4,179 |
| pooled (3 models) | simulate | numeric | 10 | 4.51 [3.17, 8.03] | 2.98 [2.09, 5.28] | 2.34 [1.63, 4.15] | 1.99 [1.38, 3.53] | 1.77 [1.22, 3.14] | 21,914 | 4,917 |
| pooled (3 models) | simulate | all | 20 | 4.68 [3.55, 6.63] | 3.09 [2.35, 4.36] | 2.42 [1.84, 3.40] | 2.05 [1.56, 2.88] | 1.81 [1.38, 2.54] | 22,558 | 4,548 |

**tools, steered ÷ unaided**

| model | task | track | domains | × at 1:1 | × at 2:1 | × at 3:1 | × at 4:1 | × at 5:1 | tokens/trial, tools | tokens/trial, unaided |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | classical | 10 | 0.56 [0.18, 1.18] (1 draw dropped) | 0.37 [0.12, 0.78] (1 draw dropped) | 0.29 [0.09, 0.61] (1 draw dropped) | 0.24 [0.08, 0.52] (1 draw dropped) | 0.22 [0.07, 0.46] (1 draw dropped) | 15,299 | 4,264 |
| Gemma-26B | solve | numeric | 10 | 1.76 [0.89, 2.81] | 1.21 [0.61, 1.95] | 0.97 [0.48, 1.57] | 0.83 [0.41, 1.35] | 0.74 [0.37, 1.22] | 20,010 | 3,385 |
| Gemma-26B | solve | all | 20 | 1.03 [0.56, 1.69] | 0.69 [0.37, 1.15] | 0.55 [0.30, 0.91] | 0.47 [0.25, 0.78] | 0.42 [0.23, 0.70] | 17,655 | 3,825 |
| Gemma-26B | validate_domain | classical | 10 | 5.75 [5.04, 6.72] | 4.40 [3.87, 5.14] | 3.67 [3.19, 4.31] | 3.22 [2.78, 3.81] | 2.90 [2.48, 3.47] | 9,014 | 1,436 |
| Gemma-26B | validate_domain | numeric | 10 | 4.46 [3.00, 6.11] | 3.41 [2.31, 4.60] | 2.84 [1.93, 3.81] | 2.49 [1.70, 3.31] | 2.24 [1.53, 2.98] | 9,033 | 1,397 |
| Gemma-26B | validate_domain | all | 20 | 5.12 [4.19, 6.06] | 3.92 [3.23, 4.59] | 3.27 [2.70, 3.83] | 2.86 [2.36, 3.36] | 2.58 [2.13, 3.04] | 9,023 | 1,417 |
| Gemma-26B | validate_problem | classical | 10 | 4.28 [3.33, 5.51] | 3.43 [2.65, 4.35] | 2.94 [2.27, 3.71] | 2.63 [2.03, 3.31] | 2.42 [1.86, 3.04] | 10,492 | 1,843 |
| Gemma-26B | validate_problem | numeric | 10 | 4.56 [3.81, 5.34] | 3.77 [3.08, 4.45] | 3.30 [2.66, 3.93] | 2.99 [2.39, 3.59] | 2.77 [2.20, 3.34] | 11,090 | 1,885 |
| Gemma-26B | validate_problem | all | 20 | 4.42 [3.78, 5.12] | 3.60 [3.05, 4.17] | 3.12 [2.63, 3.64] | 2.81 [2.36, 3.29] | 2.59 [2.17, 3.04] | 10,791 | 1,864 |
| Gemma-26B | validate_plan | classical | 10 | 3.84 [3.18, 4.67] | 2.94 [2.54, 3.42] | 2.47 [2.19, 2.81] | 2.19 [1.97, 2.45] | 2.00 [1.81, 2.22] | 10,757 | 2,577 |
| Gemma-26B | validate_plan | numeric | 10 | 4.60 [4.13, 5.10] | 3.62 [3.23, 4.02] | 3.09 [2.74, 3.44] | 2.76 [2.43, 3.08] | 2.53 [2.23, 2.83] | 12,686 | 2,503 |
| Gemma-26B | validate_plan | all | 20 | 4.22 [3.73, 4.72] | 3.27 [2.93, 3.63] | 2.77 [2.50, 3.07] | 2.46 [2.23, 2.72] | 2.25 [2.05, 2.49] | 11,722 | 2,540 |
| Gemma-26B | simulate | classical | 10 | 9.09 [2.92, 20.65] (62 draws dropped) | 5.93 [1.91, 13.36] (62 draws dropped) | 4.59 [1.48, 10.29] (62 draws dropped) | 3.84 [1.24, 8.59] (62 draws dropped) | 3.37 [1.09, 7.52] (62 draws dropped) | 21,891 | 4,448 |
| Gemma-26B | simulate | numeric | 10 | 17.25 [7.61, 53.81] (10 draws dropped) | 11.32 [4.99, 35.23] (10 draws dropped) | 8.86 [3.91, 27.65] (10 draws dropped) | 7.52 [3.31, 23.46] (10 draws dropped) | 6.67 [2.94, 20.77] (10 draws dropped) | 22,616 | 5,245 |
| Gemma-26B | simulate | all | 20 | 13.22 [7.33, 24.72] | 8.65 [4.79, 16.07] | 6.73 [3.72, 12.52] | 5.68 [3.14, 10.56] | 5.01 [2.77, 9.33] | 22,253 | 4,847 |
| Qwen3.5-9B | solve | classical | 10 | 0.45 [0.16, 0.91] (3 draws dropped) | 0.28 [0.10, 0.56] (3 draws dropped) | 0.22 [0.08, 0.43] (3 draws dropped) | 0.18 [0.07, 0.36] (3 draws dropped) | 0.16 [0.06, 0.31] (3 draws dropped) | 14,297 | 5,408 |
| Qwen3.5-9B | solve | numeric | 10 | 2.69 [1.55, 4.13] | 1.74 [0.98, 2.72] | 1.35 [0.75, 2.12] | 1.14 [0.63, 1.80] | 1.01 [0.56, 1.59] | 31,625 | 4,529 |
| Qwen3.5-9B | solve | all | 20 | 1.26 [0.67, 2.11] | 0.80 [0.42, 1.35] | 0.62 [0.33, 1.05] | 0.52 [0.28, 0.89] | 0.46 [0.24, 0.78] | 22,961 | 4,969 |
| Qwen3.5-9B | validate_domain | classical | 10 | 1.44 [0.76, 2.71] | 0.92 [0.48, 1.80] | 0.71 [0.36, 1.39] | 0.58 [0.30, 1.17] | 0.51 [0.26, 1.02] | 10,017 | 2,475 |
| Qwen3.5-9B | validate_domain | numeric | 10 | 0.71 [0.57, 0.93] | 0.46 [0.35, 0.64] | 0.35 [0.26, 0.51] | 0.29 [0.22, 0.43] | 0.25 [0.19, 0.37] | 9,990 | 2,335 |
| Qwen3.5-9B | validate_domain | all | 20 | 1.09 [0.71, 1.68] | 0.70 [0.45, 1.11] | 0.53 [0.34, 0.85] | 0.44 [0.28, 0.71] | 0.38 [0.25, 0.62] | 10,003 | 2,405 |
| Qwen3.5-9B | validate_problem | classical | 10 | 5.15 [4.06, 6.43] | 4.02 [3.13, 5.05] | 3.40 [2.58, 4.36] | 3.01 [2.24, 3.93] | 2.74 [2.00, 3.64] | 13,499 | 1,886 |
| Qwen3.5-9B | validate_problem | numeric | 10 | 4.17 [3.14, 5.36] | 3.13 [2.23, 4.20] | 2.59 [1.80, 3.59] | 2.27 [1.55, 3.20] | 2.06 [1.38, 2.94] | 13,037 | 2,292 |
| Qwen3.5-9B | validate_problem | all | 20 | 4.61 [3.81, 5.51] | 3.52 [2.81, 4.30] | 2.94 [2.30, 3.66] | 2.59 [1.99, 3.26] | 2.35 [1.79, 2.99] | 13,268 | 2,089 |
| Qwen3.5-9B | validate_plan | classical | 10 | 3.57 [2.70, 5.13] | 2.48 [1.87, 3.57] | 1.98 [1.49, 2.85] | 1.69 [1.26, 2.45] | 1.50 [1.12, 2.19] | 14,190 | 3,238 |
| Qwen3.5-9B | validate_plan | numeric | 10 | 3.92 [3.22, 4.88] | 2.80 [2.25, 3.55] | 2.27 [1.80, 2.90] | 1.96 [1.54, 2.53] | 1.75 [1.37, 2.27] | 14,066 | 3,044 |
| Qwen3.5-9B | validate_plan | all | 20 | 3.74 [3.12, 4.59] | 2.63 [2.18, 3.26] | 2.11 [1.74, 2.64] | 1.81 [1.49, 2.28] | 1.62 [1.33, 2.04] | 14,128 | 3,141 |
| Qwen3.5-9B | simulate | classical | 10 | 5.66 [2.25, 15.26] (18 draws dropped) | 3.71 [1.48, 9.99] (18 draws dropped) | 2.88 [1.15, 7.75] (18 draws dropped) | 2.41 [0.97, 6.51] (18 draws dropped) | 2.12 [0.85, 5.72] (18 draws dropped) | 29,033 | 4,234 |
| Qwen3.5-9B | simulate | numeric | 10 | 1.49 [0.23, 3.04] (278 draws dropped) | 0.97 [0.15, 1.99] (278 draws dropped) | 0.75 [0.12, 1.57] (278 draws dropped) | 0.64 [0.10, 1.33] (278 draws dropped) | 0.56 [0.09, 1.18] (278 draws dropped) | 21,575 | 5,024 |
| Qwen3.5-9B | simulate | all | 20 | 3.12 [1.44, 6.06] | 2.04 [0.94, 3.95] | 1.58 [0.73, 3.06] | 1.33 [0.61, 2.57] | 1.17 [0.54, 2.27] | 25,304 | 4,629 |
| Qwen3.6-35B | solve | classical | 10 | 0.82 [0.44, 1.25] | 0.54 [0.29, 0.83] | 0.43 [0.23, 0.66] | 0.37 [0.19, 0.56] | 0.33 [0.17, 0.51] | 24,354 | 4,546 |
| Qwen3.6-35B | solve | numeric | 10 | 2.83 [1.54, 4.87] | 1.84 [1.00, 3.20] | 1.44 [0.78, 2.50] | 1.22 [0.66, 2.12] | 1.09 [0.59, 1.88] | 28,657 | 4,454 |
| Qwen3.6-35B | solve | all | 20 | 1.71 [1.02, 2.71] | 1.12 [0.67, 1.78] | 0.88 [0.52, 1.40] | 0.75 [0.45, 1.19] | 0.67 [0.40, 1.06] | 26,505 | 4,500 |
| Qwen3.6-35B | validate_domain | classical | 10 | 4.48 [4.10, 4.99] | 3.02 [2.75, 3.33] | 2.36 [2.12, 2.61] | 1.98 [1.76, 2.20] | 1.73 [1.53, 1.94] | 10,023 | 1,987 |
| Qwen3.6-35B | validate_domain | numeric | 10 | 2.99 [2.23, 3.84] | 1.95 [1.42, 2.55] | 1.49 [1.07, 1.97] | 1.24 [0.88, 1.65] | 1.08 [0.76, 1.44] | 9,986 | 2,172 |
| Qwen3.6-35B | validate_domain | all | 20 | 3.70 [3.11, 4.27] | 2.45 [2.03, 2.86] | 1.89 [1.56, 2.23] | 1.58 [1.29, 1.87] | 1.38 [1.12, 1.64] | 10,004 | 2,080 |
| Qwen3.6-35B | validate_problem | classical | 10 | 3.98 [3.23, 4.88] | 2.93 [2.39, 3.53] | 2.40 [1.95, 2.88] | 2.08 [1.69, 2.50] | 1.86 [1.51, 2.24] | 11,310 | 2,142 |
| Qwen3.6-35B | validate_problem | numeric | 10 | 4.22 [3.99, 4.48] | 3.22 [2.94, 3.51] | 2.68 [2.41, 2.98] | 2.35 [2.08, 2.65] | 2.13 [1.87, 2.42] | 11,576 | 2,136 |
| Qwen3.6-35B | validate_problem | all | 20 | 4.10 [3.67, 4.55] | 3.07 [2.73, 3.41] | 2.54 [2.25, 2.83] | 2.21 [1.96, 2.48] | 1.99 [1.76, 2.24] | 11,443 | 2,139 |
| Qwen3.6-35B | validate_plan | classical | 10 | 3.53 [2.94, 4.32] | 2.40 [1.98, 2.92] | 1.89 [1.56, 2.30] | 1.61 [1.33, 1.95] | 1.43 [1.17, 1.73] | 13,298 | 3,517 |
| Qwen3.6-35B | validate_plan | numeric | 10 | 3.91 [3.50, 4.42] | 2.74 [2.42, 3.13] | 2.19 [1.92, 2.52] | 1.88 [1.64, 2.16] | 1.67 [1.45, 1.93] | 14,043 | 3,229 |
| Qwen3.6-35B | validate_plan | all | 20 | 3.72 [3.31, 4.18] | 2.56 [2.26, 2.90] | 2.04 [1.79, 2.31] | 1.73 [1.53, 1.97] | 1.54 [1.35, 1.75] | 13,670 | 3,373 |
| Qwen3.6-35B | simulate | classical | 10 | 3.83 [2.10, 5.66] | 2.54 [1.41, 3.75] | 1.98 [1.10, 2.91] | 1.66 [0.93, 2.44] | 1.45 [0.82, 2.14] | 21,576 | 3,854 |
| Qwen3.6-35B | simulate | numeric | 10 | 3.40 [2.02, 5.84] | 2.24 [1.33, 3.83] | 1.75 [1.04, 2.99] | 1.48 [0.87, 2.52] | 1.30 [0.76, 2.23] | 22,006 | 4,483 |
| Qwen3.6-35B | simulate | all | 20 | 3.60 [2.53, 4.96] | 2.38 [1.68, 3.27] | 1.85 [1.31, 2.55] | 1.56 [1.10, 2.14] | 1.37 [0.97, 1.89] | 21,791 | 4,169 |
| pooled (3 models) | solve | classical | 10 | 0.61 [0.28, 1.04] | 0.39 [0.18, 0.67] | 0.31 [0.14, 0.52] | 0.26 [0.12, 0.44] | 0.23 [0.11, 0.39] | 17,983 | 4,740 |
| pooled (3 models) | solve | numeric | 10 | 2.41 [1.44, 3.75] | 1.59 [0.94, 2.51] | 1.25 [0.73, 1.98] | 1.06 [0.62, 1.68] | 0.94 [0.55, 1.49] | 26,764 | 4,123 |
| pooled (3 models) | solve | all | 20 | 1.32 [0.80, 2.06] | 0.86 [0.51, 1.35] | 0.67 [0.40, 1.06] | 0.57 [0.34, 0.90] | 0.51 [0.31, 0.80] | 22,374 | 4,431 |
| pooled (3 models) | validate_domain | classical | 10 | 3.54 [3.04, 4.37] | 2.41 [2.04, 3.00] | 1.89 [1.58, 2.37] | 1.59 [1.31, 2.01] | 1.40 [1.14, 1.77] | 9,684 | 1,966 |
| pooled (3 models) | validate_domain | numeric | 10 | 2.46 [1.97, 2.96] | 1.66 [1.32, 2.00] | 1.29 [1.02, 1.56] | 1.08 [0.85, 1.31] | 0.95 [0.74, 1.15] | 9,669 | 1,968 |
| pooled (3 models) | validate_domain | all | 20 | 3.00 [2.57, 3.51] | 2.03 [1.74, 2.39] | 1.59 [1.35, 1.88] | 1.33 [1.13, 1.58] | 1.17 [0.99, 1.39] | 9,677 | 1,967 |
| pooled (3 models) | validate_problem | classical | 10 | 4.47 [3.74, 5.28] | 3.44 [2.95, 3.93] | 2.89 [2.51, 3.25] | 2.54 [2.22, 2.85] | 2.31 [2.02, 2.58] | 11,767 | 1,957 |
| pooled (3 models) | validate_problem | numeric | 10 | 4.32 [3.83, 4.85] | 3.35 [2.86, 3.87] | 2.83 [2.36, 3.33] | 2.50 [2.05, 2.99] | 2.28 [1.85, 2.75] | 11,901 | 2,104 |
| pooled (3 models) | validate_problem | all | 20 | 4.39 [3.96, 4.85] | 3.39 [3.05, 3.75] | 2.86 [2.55, 3.17] | 2.52 [2.23, 2.81] | 2.29 [2.02, 2.56] | 11,834 | 2,031 |
| pooled (3 models) | validate_plan | classical | 10 | 3.65 [2.99, 4.63] | 2.58 [2.13, 3.24] | 2.08 [1.72, 2.60] | 1.79 [1.48, 2.23] | 1.60 [1.33, 1.99] | 12,749 | 3,110 |
| pooled (3 models) | validate_plan | numeric | 10 | 4.12 [3.61, 4.73] | 3.00 [2.59, 3.49] | 2.46 [2.10, 2.88] | 2.13 [1.81, 2.51] | 1.92 [1.62, 2.26] | 13,598 | 2,925 |
| pooled (3 models) | validate_plan | all | 20 | 3.88 [3.41, 4.44] | 2.78 [2.44, 3.18] | 2.26 [1.98, 2.59] | 1.95 [1.71, 2.24] | 1.75 [1.53, 2.01] | 13,173 | 3,018 |
| pooled (3 models) | simulate | classical | 10 | 5.39 [3.02, 9.27] | 3.54 [2.00, 6.04] | 2.75 [1.57, 4.66] | 2.30 [1.32, 3.91] | 2.02 [1.16, 3.42] | 24,167 | 4,179 |
| pooled (3 models) | simulate | numeric | 10 | 4.90 [3.33, 8.05] | 3.21 [2.19, 5.23] | 2.50 [1.71, 4.05] | 2.12 [1.44, 3.42] | 1.87 [1.27, 3.02] | 22,065 | 4,917 |
| pooled (3 models) | simulate | all | 20 | 5.15 [3.77, 7.29] | 3.38 [2.48, 4.75] | 2.62 [1.93, 3.69] | 2.21 [1.63, 3.09] | 1.95 [1.43, 2.72] | 23,116 | 4,548 |

#### S2-E. Delivery gap: frozen E4 categories beside the hand reads

Gap rows = the tool returned the right result but the delivered answer is graded wrong (readout E4). *E4 frozen* = the readout's mechanical category (the record). *Hand read* = the category two independent readers and a third reading gave the NEEDS_READING rows (`reference/delivered_rerun_secondary/hand_reads/`). *Folded* = E4 with each NEEDS_READING row moved to its hand-read category: **descriptive, not a registered reading**. *Right to a reader* = hand-read rows a human reader judges right.

| task | gap rows | category | E4 frozen (record) | hand read | folded (descriptive) | right to a reader |
|---|---|---|---|---|---|---|
| solve | 169 | ABRIDGED | 10 |  | 10 |  |
| solve | 169 | NEEDS_READING | 2 |  | 0 |  |
| solve | 169 | REFUSED_OR_CLIPPED_FINAL | 104 |  | 104 |  |
| solve | 169 | SUMMARY_ONLY | 6 | 1 | 7 |  |
| solve | 169 | WRONG_FACTS | 38 |  | 38 |  |
| solve | 169 | WRONG_WRAPPER | 9 | 1 | 10 | 1 |
| validate_problem | 14 | NEEDS_READING | 10 |  | 0 |  |
| validate_problem | 14 | SUMMARY_ONLY | 0 | 10 | 10 |  |
| validate_problem | 14 | WRONG_FACTS | 4 |  | 4 |  |
| validate_plan | 62 | NEEDS_READING | 34 |  | 0 |  |
| validate_plan | 62 | NO_FINAL_ANSWER | 1 | 1 | 2 |  |
| validate_plan | 62 | REFUSED_OR_CLIPPED_FINAL | 22 |  | 22 |  |
| validate_plan | 62 | SUMMARY_ONLY | 0 | 8 | 8 |  |
| validate_plan | 62 | WRONG_FACTS | 5 |  | 5 |  |
| validate_plan | 62 | WRONG_WRAPPER | 0 | 25 | 25 | 25 |
| simulate | 1266 | ABRIDGED | 2 | 7 | 9 | 4 |
| simulate | 1266 | NEEDS_READING | 244 |  | 0 |  |
| simulate | 1266 | NUMERIC_OMITTED | 17 | 40 | 57 | 2 |
| simulate | 1266 | REFUSED_OR_CLIPPED_FINAL | 843 |  | 843 |  |
| simulate | 1266 | WRONG_FACTS | 160 | 5 | 165 |  |
| simulate | 1266 | WRONG_WRAPPER | 0 | 192 | 192 | 148 |
| all | 1511 | ABRIDGED | 12 | 7 | 19 | 4 |
| all | 1511 | NEEDS_READING | 290 |  | 0 |  |
| all | 1511 | NO_FINAL_ANSWER | 1 | 1 | 2 |  |
| all | 1511 | NUMERIC_OMITTED | 17 | 40 | 57 | 2 |
| all | 1511 | REFUSED_OR_CLIPPED_FINAL | 969 |  | 969 |  |
| all | 1511 | SUMMARY_ONLY | 6 | 19 | 25 |  |
| all | 1511 | WRONG_FACTS | 207 | 5 | 212 |  |
| all | 1511 | WRONG_WRAPPER | 9 | 218 | 227 | 174 |
<!-- END GENERATED: s2_gen_md.py -->

Solve WRONG_FACTS in S2-E: most of these rows are a correct plan followed by the goal facts, not copying errors. The split is the post hoc ISS-028 line under "Delivered rerun — readout" above; the frozen E4 column stays the record.

## RQ1 metrics — the advisors' four metrics (added 2026-11-22; post hoc, exploratory; in no tex yet)

> **Mark added 2026-12-07 (Omer; nothing above or below is rewritten):** the simulate grade in the paper is the exact trace, in every table and figure. The "states" columns of this block (share of states right, strict and lenient) are a separate description of the answers that are not exact, kept for a later discussion; since this date they are in no body table or figure and are not quoted as a simulate score.

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. These figures entered `paper/main.tex` with PR #139 (merged 2026-11-22). Since PR #150 (2026-11-25) the open models' solve and simulate rows in the body come from the block "RQ1 solve and simulate on the control baseline" below, and the matched run will replace those.

The metrics set at the advisor meeting of 2026-11-22 (`roadmap.md` §2), computed on data
already on disk by `tools/reanalysis/rq1_metrics.py` (rerun: `python -m tools.reanalysis.rq1_metrics --numbers`;
tests in `tests/test_rq1_metrics.py`). How to read the block:

- **Not a registered endpoint.** The frozen readout of the delivered rerun stays the record.
  These are new views of the same graded answers. The script halts unless the frozen
  package hash, the pinned ground-truth cache and the readout's E1 and E2 delivered counts
  all reproduce, so every table sits on the readout's exact grades.
- **Delivered answers only**, from the two sources that stored them in full: the delivered
  rerun (three open models, thinking off) and the Claude runs (wording v11 in both arms).
  The main sweep is not used (500-character answers). Open models and Claude are never pooled.
- **Frozen grades.** The corrections of ISS-027 (plan-name case) and ISS-028 (a correct plan
  followed by the goal facts) are not applied here; they lower some solve cells slightly
  (the corrected figures are the ISS-027 and ISS-028 post hoc lines elsewhere in this file,
  from PRs #130 and #136, merged 2026-11-22).
- **The unaided arm asks for its answer format in the prompt only** (JSON on solve and
  simulate, a verdict line on the validation tasks). The JSON-schema constraint meant for
  that arm never took effect, in the main sweep or in the rerun (13,446 of the rerun's
  13,680 unaided answers do not begin with `{`; `reference/weakness_consolidated.md`, the
  Q3 note). So an unaided failure can be a failure of format as well as of content, and
  what a working constraint would have produced is unmeasured on the full corpus (a
  one-model pilot exists: "JSON constraint pilot" below, added 2026-11-23). *Corrected 2026-11-22: this
  bullet first said the unaided answers were sampled under the constraint, which is the
  frozen readout's false sentence.*
- **Simulate:** six problems are left out because the run's plan was not the cached plan
  (ISS-029; the script finds the same six as the record). "States, salvaged" is more
  lenient than the frozen grader. Claude answers were stored up to 16,384 characters, so
  a Claude trace cut by storage scores lower than what the model wrote.
- **Planner runtime** is the `solve_time` the solver plugin returns with each plan, as
  measured during the runs on the cluster. It spans 0.15 s to 22.3 s with two thirds of
  the problems under 0.32 s, so on this corpus it separates problems far less than plan
  length does.

<!-- BEGIN GENERATED: RQ1-METRICS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq1_metrics.py`. Post hoc and descriptive; delivered final answers only. Open models: the delivered rerun (thinking off; no tools = Part C, tools = Part A), graded by the frozen package. Claude: the frontier runs, wording v11, never pooled with the open models. Intervals are 95% domain-cluster bootstrap percentile intervals, in percent (or points for differences). The no-tools arm asks for its answer format in the prompt only (JSON on solve and simulate, a verdict line on the validation tasks); the JSON-schema constraint meant for that arm never took effect, so an unaided failure can be a failure of format as well as of content.*

#### RQ1-1. validate_plan: false positives and false negatives

FN = a valid plan rejected (share of valid plans). FP = a broken plan accepted (share of broken plans). "No verdict" = the final answer states no readable verdict; it is counted in neither rate.

| model | arm | valid plans | FN | FN rate | no verdict | broken plans | FP | FP rate | no verdict | verdict right |
|---|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 500 | 31 | 6.2 [2.6, 10.2] | 0 | 500 | 54 | 10.8 [6.0, 16.4] | 0 | 91.5 [87.9, 94.7] |
| Claude Haiku 4.5 | tools | 500 | 10 | 2.0 [0.0, 5.0] | 0 | 500 | 2 | 0.4 [0.0, 1.0] | 0 | 98.8 [97.3, 99.9] |
| Claude Sonnet 4.6 | no tools | 500 | 8 | 1.6 [0.0, 4.0] | 0 | 500 | 21 | 4.2 [1.6, 7.2] | 0 | 97.1 [95.5, 98.5] |
| Claude Sonnet 4.6 | tools | 500 | 0 | 0.0 [0.0, 0.0] | 0 | 500 | 0 | 0.0 [0.0, 0.0] | 0 | 100.0 [100.0, 100.0] |
| Gemma-26B | no tools | 1500 | 205 | 13.7 [8.1, 19.9] | 6 | 1500 | 135 | 9.0 [6.1, 12.2] | 5 | 88.3 [84.1, 92.0] |
| Gemma-26B | tools, plain | 1500 | 155 | 10.3 [6.1, 14.9] | 9 | 1500 | 147 | 9.8 [5.6, 14.7] | 14 | 89.2 [84.6, 93.1] |
| Gemma-26B | tools, steered | 1500 | 42 | 2.8 [0.4, 6.2] | 9 | 1500 | 43 | 2.9 [0.9, 5.7] | 7 | 96.6 [93.1, 98.9] |
| Qwen3.5-9B | no tools | 1500 | 386 | 25.7 [15.4, 36.6] | 26 | 1500 | 166 | 11.1 [7.3, 15.1] | 28 | 79.8 [74.0, 85.5] |
| Qwen3.5-9B | tools, plain | 1500 | 85 | 5.7 [1.9, 10.5] | 42 | 1500 | 26 | 1.7 [0.0, 5.1] | 26 | 94.0 [89.4, 97.6] |
| Qwen3.5-9B | tools, steered | 1500 | 61 | 4.1 [1.1, 7.6] | 19 | 1500 | 28 | 1.9 [0.0, 5.5] | 14 | 95.9 [92.1, 98.8] |
| Qwen3.6-35B | no tools | 1500 | 127 | 8.5 [3.8, 13.6] | 27 | 1500 | 117 | 7.8 [5.3, 10.3] | 16 | 90.4 [87.3, 93.3] |
| Qwen3.6-35B | tools, plain | 1500 | 14 | 0.9 [0.1, 2.1] | 16 | 1500 | 33 | 2.2 [1.0, 3.5] | 2 | 97.8 [96.7, 98.9] |
| Qwen3.6-35B | tools, steered | 1500 | 11 | 0.7 [0.0, 1.7] | 14 | 1500 | 13 | 0.9 [0.2, 1.9] | 3 | 98.6 [97.8, 99.4] |

Paired change, tools minus no tools, on the same plan and wording (points; negative = fewer errors with tools):

| model | tool arm | error | pairs | change |
|---|---|---|---|---|
| Claude Haiku 4.5 | tools | FN | 500 | -4.2 [-8.2, -0.2] |
| Claude Haiku 4.5 | tools | FP | 500 | -10.4 [-16.2, -5.6] |
| Claude Sonnet 4.6 | tools | FN | 500 | -1.6 [-4.0, +0.0] |
| Claude Sonnet 4.6 | tools | FP | 500 | -4.2 [-7.2, -1.6] |
| Gemma-26B | tools, plain | FN | 1500 | -3.3 [-7.2, +0.3] |
| Gemma-26B | tools, plain | FP | 1500 | +0.8 [-1.6, +3.3] |
| Qwen3.5-9B | tools, plain | FN | 1500 | -20.1 [-31.6, -9.3] |
| Qwen3.5-9B | tools, plain | FP | 1500 | -9.3 [-14.6, -3.5] |
| Qwen3.6-35B | tools, plain | FN | 1500 | -7.5 [-12.4, -3.3] |
| Qwen3.6-35B | tools, plain | FP | 1500 | -5.6 [-8.2, -3.1] |

False positives by broken-plan label (accepted / shown):

| model | arm | b1 | b2 | b3 | b4 | b5 |
|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 8/100 | 4/100 | 7/100 | 15/100 | 20/100 |
| Claude Haiku 4.5 | tools | 0/100 | 0/100 | 0/100 | 0/100 | 2/100 |
| Claude Sonnet 4.6 | no tools | 0/100 | 2/100 | 3/100 | 3/100 | 13/100 |
| Claude Sonnet 4.6 | tools | 0/100 | 0/100 | 0/100 | 0/100 | 0/100 |
| Gemma-26B | no tools | 8/300 | 17/300 | 14/300 | 33/300 | 63/300 |
| Gemma-26B | tools, plain | 10/300 | 21/300 | 22/300 | 37/300 | 57/300 |
| Gemma-26B | tools, steered | 7/300 | 6/300 | 3/300 | 15/300 | 12/300 |
| Qwen3.5-9B | no tools | 28/300 | 26/300 | 19/300 | 34/300 | 59/300 |
| Qwen3.5-9B | tools, plain | 6/300 | 8/300 | 5/300 | 4/300 | 3/300 |
| Qwen3.5-9B | tools, steered | 6/300 | 9/300 | 3/300 | 6/300 | 4/300 |
| Qwen3.6-35B | no tools | 7/300 | 14/300 | 10/300 | 34/300 | 52/300 |
| Qwen3.6-35B | tools, plain | 5/300 | 1/300 | 1/300 | 5/300 | 21/300 |
| Qwen3.6-35B | tools, steered | 5/300 | 1/300 | 0/300 | 1/300 | 6/300 |

#### RQ1-2. simulate: share of states right, against trace length

"Exact" = the whole trace equals the oracle (the frozen grade). "States" = mean share of the oracle's states that the answer has right at the same position. "Prefix" = mean share of the trace that is right before the first wrong state. "No trace" = answers with no readable trace (they score 0 on all three). "States, salvaged" = the same as "states", but for an answer cut off mid-trace the complete leading steps are read too ("salvaged" counts those answers); it is more lenient than the frozen grader. Trace length = number of actions. Left out (ISS-029, the run's plan is not the cached plan): barman/p01, barman/p02, barman/p03, barman/p04, barman/p05, gripper/p03. Run plan undetermined (kept): block-grouping/p01, block-grouping/p02, counters/p01, counters/p02, counters/p03, counters/p05, drone/p04, drone/p05, gardening/p03, pogo_stick/p02, sailing/p01.

| model | arm | trials | exact | states | prefix | no trace | states, salvaged | salvaged | Spearman, states vs length |
|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 94 | 40.4 [24.2, 57.8] ‡26 | 46.9 [29.5, 63.8] | 44.2 [27.1, 61.2] | 34 | 62.2 [46.4, 77.4] | 34 | -0.48 (p=0.000) |
| Claude Haiku 4.5 | tools | 94 | 54.3 [41.1, 67.7] ‡10 | 60.9 [47.8, 73.5] | 56.8 [43.4, 69.9] | 31 | 72.4 [60.9, 83.3] | 21 | -0.65 (p=0.000) |
| Claude Sonnet 4.6 | no tools | 94 | 35.1 [20.2, 51.1] ‡15 | 36.7 [22.0, 52.9] | 36.0 [21.3, 52.1] | 57 | 77.7 [64.9, 88.6] | 57 | -0.58 (p=0.000) |
| Claude Sonnet 4.6 | tools | 94 | 51.1 [37.9, 64.5] ‡9 | 58.5 [48.3, 69.6] | 58.5 [48.3, 69.6] | 23 | 59.8 [49.3, 71.1] | 5 | -0.52 (p=0.000) |
| Gemma-26B | no tools | 282 | 25.5 [14.9, 36.5] | 32.5 [22.0, 42.9] | 30.0 [19.8, 40.4] | 143 | 36.9 [25.7, 48.0] | 41 | -0.26 (p=0.000) |
| Gemma-26B | tools, plain | 282 | 8.9 [4.6, 14.2] | 11.0 [6.6, 16.1] | 10.1 [5.7, 15.3] | 238 | 12.2 [7.6, 17.2] | 10 | -0.34 (p=0.000) |
| Gemma-26B | tools, steered | 282 | 8.9 [4.6, 13.7] | 11.4 [6.6, 16.7] | 10.2 [5.6, 15.2] | 238 | 12.6 [7.9, 17.8] | 11 | -0.38 (p=0.000) |
| Qwen3.5-9B | no tools | 282 | 9.9 [4.2, 16.7] | 18.5 [10.9, 27.1] | 17.2 [10.2, 25.3] | 94 | 21.7 [14.1, 30.0] | 58 | -0.52 (p=0.000) |
| Qwen3.5-9B | tools, plain | 282 | 18.4 [8.9, 29.1] | 24.3 [14.6, 34.9] | 22.4 [13.2, 32.6] | 166 | 24.7 [14.9, 35.3] | 4 | -0.55 (p=0.000) |
| Qwen3.5-9B | tools, steered | 282 | 17.4 [8.9, 27.4] | 22.1 [13.4, 32.4] | 20.3 [11.7, 30.6] | 188 | 22.4 [13.5, 32.8] | 2 | -0.58 (p=0.000) |
| Qwen3.6-35B | no tools | 282 | 18.8 [11.2, 27.3] | 24.9 [17.3, 33.2] | 24.2 [16.5, 32.4] | 102 | 29.5 [21.7, 37.8] | 31 | -0.23 (p=0.000) |
| Qwen3.6-35B | tools, plain | 282 | 30.1 [18.1, 43.7] | 36.7 [24.5, 50.0] | 35.7 [23.5, 48.8] | 152 | 38.5 [26.3, 51.4] | 8 | -0.73 (p=0.000) |
| Qwen3.6-35B | tools, steered | 282 | 27.3 [16.5, 39.4] | 33.0 [21.4, 45.4] | 32.2 [20.5, 44.6] | 168 | 34.1 [22.8, 46.3] | 6 | -0.70 (p=0.000) |

States are compared position by position. Moving the answer by one position would match more states in 7 of the 641 readable answers that are not exact, so an off-by-one trace is not what drives these scores.

‡ n = Claude answers cut at the storage cap, exact grade unknown (counted as not exact here; their states are scored on what was stored).

Mean share by trace length, "states" (trials in the bin):

| model | arm | 1–5 actions | 6–10 actions | 11–20 actions | 21–40 actions | 41+ actions |
|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 59.9 [29.3, 90.7] (21) | 75.2 [51.8, 91.1] (27) | 37.8 [17.4, 63.2] (19) | 17.6 [0.0, 41.2] (17) | 10.0 [0.0, 23.1] (10) |
| Claude Haiku 4.5 | tools | 94.9 [87.1, 100.0] (21) | 90.4 [79.3, 98.6] (27) | 46.7 [22.2, 77.1] (19) | 17.9 [0.0, 41.2] (17) | 10.0 [0.0, 23.1] (10) |
| Claude Sonnet 4.6 | no tools | 60.3 [30.8, 96.1] (21) | 73.6 [49.5, 92.4] (27) | 10.5 [0.0, 29.4] (19) | 0.0 [0.0, 0.0] (17) | 0.0 [0.0, 0.0] (10) |
| Claude Sonnet 4.6 | tools | 76.2 [52.6, 100.0] (21) | 81.9 [64.7, 96.3] (27) | 65.8 [49.6, 82.9] (19) | 22.8 [5.8, 41.6] (17) | 4.9 [0.0, 12.2] (10) |
| Gemma-26B | no tools | 41.6 [21.6, 59.4] (63) | 44.7 [28.5, 57.9] (81) | 29.2 [18.6, 40.7] (57) | 20.5 [1.9, 42.0] (51) | 6.7 [0.0, 15.4] (30) |
| Gemma-26B | tools, plain | 24.5 [14.1, 36.4] (63) | 18.1 [8.5, 27.5] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Gemma-26B | tools, steered | 28.3 [17.3, 36.9] (63) | 16.5 [8.3, 24.1] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.5-9B | no tools | 29.1 [18.7, 43.2] (63) | 34.4 [20.0, 44.2] (81) | 6.6 [2.2, 13.9] (57) | 2.6 [0.4, 7.7] (51) | 3.0 [0.0, 6.9] (30) |
| Qwen3.5-9B | tools, plain | 56.7 [41.0, 72.5] (63) | 37.2 [19.5, 54.6] (81) | 3.9 [0.9, 8.2] (57) | 1.1 [0.4, 2.0] (51) | 0.1 [0.0, 0.3] (30) |
| Qwen3.5-9B | tools, steered | 47.8 [36.6, 60.5] (63) | 38.2 [19.5, 56.8] (81) | 2.2 [0.0, 6.7] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | no tools | 31.2 [15.6, 47.6] (63) | 41.2 [27.3, 53.0] (81) | 20.2 [11.2, 32.5] (57) | 11.0 [1.5, 21.3] (51) | 0.5 [0.1, 0.8] (30) |
| Qwen3.6-35B | tools, plain | 82.9 [72.1, 91.2] (63) | 58.9 [36.9, 77.9] (81) | 2.5 [0.0, 7.1] (57) | 4.3 [0.0, 12.2] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | tools, steered | 78.1 [67.4, 88.4] (63) | 50.8 [33.2, 65.5] (81) | 4.6 [0.5, 10.5] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |

Mean share by trace length, "states, salvaged" (trials in the bin):

| model | arm | 1–5 actions | 6–10 actions | 11–20 actions | 21–40 actions | 41+ actions |
|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 59.9 [29.3, 90.7] (21) | 82.0 [63.8, 93.9] (27) | 67.5 [55.4, 78.8] (19) | 43.8 [22.7, 66.6] (17) | 34.4 [3.7, 62.3] (10) |
| Claude Haiku 4.5 | tools | 94.9 [87.1, 100.0] (21) | 90.4 [79.3, 98.6] (27) | 75.9 [61.4, 89.7] (19) | 40.5 [14.5, 68.7] (17) | 24.2 [4.4, 47.7] (10) |
| Claude Sonnet 4.6 | no tools | 79.4 [48.6, 100.0] (21) | 95.2 [85.1, 100.0] (27) | 85.9 [76.7, 96.0] (19) | 56.3 [36.4, 77.8] (17) | 47.5 [15.4, 77.0] (10) |
| Claude Sonnet 4.6 | tools | 76.2 [52.6, 100.0] (21) | 81.9 [64.7, 96.3] (27) | 65.8 [49.6, 82.9] (19) | 27.9 [7.7, 47.6] (17) | 8.7 [1.5, 20.7] (10) |
| Gemma-26B | no tools | 41.9 [21.9, 59.5] (63) | 44.7 [28.5, 57.9] (81) | 37.1 [24.5, 49.3] (57) | 25.8 [9.0, 45.9] (51) | 23.8 [4.4, 44.3] (30) |
| Gemma-26B | tools, plain | 25.1 [14.7, 36.5] (63) | 18.5 [8.9, 27.8] (81) | 3.6 [0.0, 9.3] (57) | 3.1 [0.0, 8.8] (51) | 0.0 [0.0, 0.0] (30) |
| Gemma-26B | tools, steered | 29.2 [19.9, 36.9] (63) | 17.6 [9.4, 24.8] (81) | 3.6 [0.0, 9.3] (57) | 1.9 [0.0, 5.4] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.5-9B | no tools | 29.1 [18.7, 43.2] (63) | 35.2 [21.1, 44.7] (81) | 14.6 [7.4, 21.2] (57) | 6.6 [3.0, 12.3] (51) | 8.9 [0.2, 19.1] (30) |
| Qwen3.5-9B | tools, plain | 56.7 [41.0, 72.5] (63) | 38.1 [21.0, 54.9] (81) | 4.3 [1.0, 9.0] (57) | 1.1 [0.4, 2.0] (51) | 0.1 [0.0, 0.3] (30) |
| Qwen3.5-9B | tools, steered | 47.8 [36.6, 60.5] (63) | 38.9 [20.6, 57.1] (81) | 2.7 [0.0, 7.5] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | no tools | 31.2 [15.6, 47.6] (63) | 41.2 [27.3, 53.0] (81) | 27.9 [19.7, 37.3] (57) | 21.5 [8.9, 37.2] (51) | 11.1 [0.9, 20.8] (30) |
| Qwen3.6-35B | tools, plain | 82.9 [72.1, 91.2] (63) | 60.4 [40.1, 78.2] (81) | 4.7 [0.7, 10.4] (57) | 9.0 [0.0, 21.8] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | tools, steered | 78.1 [67.4, 88.4] (63) | 51.5 [34.1, 65.7] (81) | 5.3 [0.9, 11.5] (57) | 4.5 [0.0, 10.1] (51) | 0.0 [0.0, 0.0] (30) |

Mean share by trace length, "exact" (trials in the bin):

| model | arm | 1–5 actions | 6–10 actions | 11–20 actions | 21–40 actions | 41+ actions |
|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 52.4 [20.8, 84.2] (21) | 66.7 [39.1, 87.0] (27) | 26.3 [9.1, 47.4] (19) | 17.6 [0.0, 41.2] (17) | 10.0 [0.0, 23.1] (10) |
| Claude Haiku 4.5 | tools | 81.0 [58.3, 100.0] (21) | 81.5 [63.2, 94.1] (27) | 42.1 [17.6, 70.6] (19) | 17.6 [0.0, 41.2] (17) | 10.0 [0.0, 23.1] (10) |
| Claude Sonnet 4.6 | no tools | 57.1 [29.2, 93.8] (21) | 70.4 [45.0, 90.0] (27) | 10.5 [0.0, 29.4] (19) | 0.0 [0.0, 0.0] (17) | 0.0 [0.0, 0.0] (10) |
| Claude Sonnet 4.6 | tools | 76.2 [52.6, 100.0] (21) | 81.5 [63.6, 96.3] (27) | 42.1 [17.6, 72.2] (19) | 11.8 [0.0, 27.8] (17) | 0.0 [0.0, 0.0] (10) |
| Gemma-26B | no tools | 36.5 [16.7, 55.1] (63) | 34.6 [17.9, 50.7] (81) | 17.5 [5.6, 30.3] (57) | 19.6 [0.0, 41.7] (51) | 3.3 [0.0, 7.7] (30) |
| Gemma-26B | tools, plain | 17.5 [8.7, 27.5] (63) | 16.0 [5.8, 26.2] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Gemma-26B | tools, steered | 20.6 [11.8, 28.4] (63) | 13.6 [4.3, 22.2] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.5-9B | no tools | 15.9 [4.8, 30.0] (63) | 19.8 [7.9, 28.1] (81) | 3.5 [0.0, 11.1] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.5-9B | tools, plain | 47.6 [24.6, 69.8] (63) | 25.9 [8.0, 45.2] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.5-9B | tools, steered | 38.1 [20.5, 57.4] (63) | 29.6 [10.1, 49.4] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | no tools | 25.4 [12.1, 39.4] (63) | 33.3 [16.7, 47.5] (81) | 12.3 [3.7, 24.1] (57) | 5.9 [0.0, 16.7] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | tools, plain | 71.4 [56.1, 85.2] (63) | 48.1 [21.8, 71.3] (81) | 1.8 [0.0, 6.2] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |
| Qwen3.6-35B | tools, steered | 68.3 [52.4, 85.2] (63) | 39.5 [17.3, 58.6] (81) | 3.5 [0.0, 9.5] (57) | 0.0 [0.0, 0.0] (51) | 0.0 [0.0, 0.0] (30) |

#### RQ1-3. solve: delivered success against problem hardness

Hardness 1: reference plan length (actions). Hardness 2: the planner's own runtime, the median `solve_time` over the planner calls the rerun models made on the problem (100 problems timed, 0.15 s to 22.30 s; thirds cut at 0.20 s and 0.32 s). Plan length and planner runtime: Spearman +0.52 (p=0.000). Second view: the number of objects in the problem (2 to 35; thirds cut at 6 and 14); plan length and object count: Spearman +0.38 (p=0.000). The planner solves every problem in this corpus, so the hard end, where the planner itself fails, is not covered.

| model | arm | solved | Spearman, solved vs plan length | Spearman, solved vs planner runtime | Spearman, solved vs object count |
|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 22.0 [9.0, 37.0] | -0.33 (p=0.001) | -0.32 (p=0.001) | -0.24 (p=0.015) |
| Claude Haiku 4.5 | tools | 95.0 [90.0, 99.0] | +0.03 (p=0.765) | -0.12 (p=0.241) | -0.02 (p=0.844) |
| Claude Sonnet 4.6 | no tools | 29.0 [17.0, 42.0] | -0.54 (p=0.000) | -0.32 (p=0.001) | -0.42 (p=0.000) |
| Claude Sonnet 4.6 | tools | 95.0 [91.0, 98.0] | -0.25 (p=0.012) | -0.17 (p=0.099) | -0.01 (p=0.937) |
| Gemma-26B | no tools | 21.3 [13.0, 30.3] | -0.32 (p=0.001) | -0.11 (p=0.288) | -0.39 (p=0.000) |
| Gemma-26B | tools, plain | 92.3 [87.3, 97.0] | -0.44 (p=0.000) | -0.46 (p=0.000) | -0.40 (p=0.000) |
| Gemma-26B | tools, steered | 95.3 [91.3, 98.7] | -0.40 (p=0.000) | -0.33 (p=0.001) | -0.13 (p=0.189) |
| Qwen3.5-9B | no tools | 24.3 [16.3, 32.3] | -0.29 (p=0.003) | -0.02 (p=0.832) | -0.47 (p=0.000) |
| Qwen3.5-9B | tools, plain | 88.7 [82.0, 94.7] | -0.56 (p=0.000) | -0.29 (p=0.003) | -0.08 (p=0.449) |
| Qwen3.5-9B | tools, steered | 89.0 [82.7, 94.3] | -0.53 (p=0.000) | -0.21 (p=0.034) | -0.07 (p=0.484) |
| Qwen3.6-35B | no tools | 25.3 [16.3, 35.7] | -0.34 (p=0.000) | +0.03 (p=0.738) | -0.42 (p=0.000) |
| Qwen3.6-35B | tools, plain | 77.0 [69.7, 83.7] | -0.34 (p=0.001) | -0.09 (p=0.390) | -0.30 (p=0.003) |
| Qwen3.6-35B | tools, steered | 87.3 [81.7, 92.3] | -0.51 (p=0.000) | -0.30 (p=0.003) | -0.07 (p=0.494) |

Solved, by reference plan length (trials in the bin):

| model | arm | 1–5 | 6–10 | 11–20 | 21–40 | 41+ |
|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 28.6 [11.1, 56.2] (21) | 40.7 [15.0, 64.0] (27) | 19.0 [0.0, 42.9] (21) | 5.3 [0.0, 16.7] (19) | 0.0 [0.0, 0.0] (12) |
| Claude Haiku 4.5 | tools | 85.7 [68.4, 100.0] (21) | 100.0 [100.0, 100.0] (27) | 100.0 [100.0, 100.0] (21) | 100.0 [100.0, 100.0] (19) | 83.3 [68.8, 100.0] (12) |
| Claude Sonnet 4.6 | no tools | 61.9 [36.7, 88.2] (21) | 48.1 [27.3, 67.7] (27) | 9.5 [0.0, 26.3] (21) | 5.3 [0.0, 16.7] (19) | 0.0 [0.0, 0.0] (12) |
| Claude Sonnet 4.6 | tools | 100.0 [100.0, 100.0] (21) | 100.0 [100.0, 100.0] (27) | 95.2 [83.3, 100.0] (21) | 89.5 [79.2, 100.0] (19) | 83.3 [68.8, 100.0] (12) |
| Gemma-26B | no tools | 38.1 [18.5, 59.3] (63) | 22.2 [9.9, 38.7] (81) | 15.9 [4.9, 31.5] (63) | 14.0 [3.3, 26.3] (57) | 11.1 [0.0, 22.2] (36) |
| Gemma-26B | tools, plain | 100.0 [100.0, 100.0] (63) | 97.5 [91.7, 100.0] (81) | 98.4 [95.0, 100.0] (63) | 91.2 [81.2, 100.0] (57) | 58.3 [41.7, 75.0] (36) |
| Gemma-26B | tools, steered | 100.0 [100.0, 100.0] (63) | 100.0 [100.0, 100.0] (81) | 100.0 [100.0, 100.0] (63) | 96.5 [88.9, 100.0] (57) | 66.7 [48.7, 87.9] (36) |
| Qwen3.5-9B | no tools | 39.7 [19.8, 61.4] (63) | 27.2 [16.7, 37.7] (81) | 19.0 [8.0, 33.3] (63) | 15.8 [4.2, 28.8] (57) | 13.9 [2.6, 25.6] (36) |
| Qwen3.5-9B | tools, plain | 100.0 [100.0, 100.0] (63) | 100.0 [100.0, 100.0] (81) | 98.4 [95.0, 100.0] (63) | 80.7 [68.3, 95.2] (57) | 38.9 [12.8, 66.7] (36) |
| Qwen3.5-9B | tools, steered | 100.0 [100.0, 100.0] (63) | 98.8 [95.8, 100.0] (81) | 95.2 [91.3, 100.0] (63) | 84.2 [73.0, 96.3] (57) | 44.4 [18.2, 71.8] (36) |
| Qwen3.6-35B | no tools | 38.1 [18.8, 60.3] (63) | 32.1 [22.9, 44.4] (81) | 23.8 [12.5, 37.0] (63) | 19.3 [2.0, 41.7] (57) | 0.0 [0.0, 0.0] (36) |
| Qwen3.6-35B | tools, plain | 85.7 [76.2, 95.0] (63) | 88.9 [81.3, 95.1] (81) | 82.5 [63.8, 96.7] (63) | 70.2 [56.1, 85.2] (57) | 36.1 [19.4, 54.5] (36) |
| Qwen3.6-35B | tools, steered | 98.4 [95.8, 100.0] (63) | 93.8 [90.0, 97.5] (81) | 98.4 [95.7, 100.0] (63) | 86.0 [78.3, 93.8] (57) | 36.1 [20.8, 48.9] (36) |

Solved, by planner runtime (trials in the bin):

| model | arm | fast third | middle third | slow third |
|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 38.2 [6.9, 67.4] (34) | 15.2 [3.0, 32.1] (33) | 12.1 [0.0, 23.7] (33) |
| Claude Haiku 4.5 | tools | 100.0 [100.0, 100.0] (34) | 90.9 [77.8, 100.0] (33) | 93.9 [84.4, 100.0] (33) |
| Claude Sonnet 4.6 | no tools | 41.2 [15.4, 64.9] (34) | 33.3 [15.6, 51.7] (33) | 12.1 [0.0, 23.7] (33) |
| Claude Sonnet 4.6 | tools | 100.0 [100.0, 100.0] (34) | 97.0 [89.7, 100.0] (33) | 87.9 [76.7, 97.0] (33) |
| Gemma-26B | no tools | 22.5 [9.2, 37.5] (102) | 26.3 [6.9, 45.4] (99) | 15.2 [3.2, 27.0] (99) |
| Gemma-26B | tools, plain | 99.0 [96.7, 100.0] (102) | 98.0 [95.1, 100.0] (99) | 79.8 [69.9, 90.1] (99) |
| Gemma-26B | tools, steered | 100.0 [100.0, 100.0] (102) | 99.0 [97.0, 100.0] (99) | 86.9 [75.0, 95.5] (99) |
| Qwen3.5-9B | no tools | 23.5 [11.1, 34.4] (102) | 28.3 [11.8, 42.9] (99) | 21.2 [11.7, 29.7] (99) |
| Qwen3.5-9B | tools, plain | 97.1 [92.2, 100.0] (102) | 91.9 [81.8, 100.0] (99) | 76.8 [60.0, 89.5] (99) |
| Qwen3.5-9B | tools, steered | 95.1 [90.5, 98.9] (102) | 92.9 [84.0, 100.0] (99) | 78.8 [62.2, 91.0] (99) |
| Qwen3.6-35B | no tools | 17.6 [10.1, 25.0] (102) | 34.3 [17.2, 54.2] (99) | 24.2 [8.3, 44.8] (99) |
| Qwen3.6-35B | tools, plain | 78.4 [63.2, 88.6] (102) | 80.8 [67.9, 90.6] (99) | 71.7 [58.3, 82.8] (99) |
| Qwen3.6-35B | tools, steered | 95.1 [92.9, 97.8] (102) | 90.9 [82.8, 97.2] (99) | 75.8 [61.5, 86.5] (99) |

Solved, by number of objects (trials in the bin):

| model | arm | fewest objects | middle third | most objects |
|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 33.3 [13.2, 58.1] (39) | 20.7 [3.3, 44.4] (29) | 9.4 [0.0, 25.0] (32) |
| Claude Haiku 4.5 | tools | 97.4 [92.1, 100.0] (39) | 89.7 [76.7, 100.0] (29) | 96.9 [90.3, 100.0] (32) |
| Claude Sonnet 4.6 | no tools | 51.3 [30.4, 71.9] (39) | 20.7 [6.2, 39.1] (29) | 9.4 [0.0, 17.6] (32) |
| Claude Sonnet 4.6 | tools | 94.9 [88.6, 100.0] (39) | 96.6 [87.5, 100.0] (29) | 93.8 [82.1, 100.0] (32) |
| Gemma-26B | no tools | 35.0 [24.3, 45.7] (117) | 14.9 [3.2, 30.8] (87) | 10.4 [2.4, 19.2] (96) |
| Gemma-26B | tools, plain | 97.4 [92.1, 100.0] (117) | 98.9 [96.7, 100.0] (87) | 80.2 [70.0, 91.4] (96) |
| Gemma-26B | tools, steered | 96.6 [89.5, 100.0] (117) | 100.0 [100.0, 100.0] (87) | 89.6 [78.6, 97.8] (96) |
| Qwen3.5-9B | no tools | 40.2 [33.3, 48.4] (117) | 17.2 [6.7, 30.8] (87) | 11.5 [3.8, 19.4] (96) |
| Qwen3.5-9B | tools, plain | 86.3 [75.2, 96.6] (117) | 97.7 [93.3, 100.0] (87) | 83.3 [66.7, 94.7] (96) |
| Qwen3.5-9B | tools, steered | 86.3 [75.2, 96.3] (117) | 96.6 [92.2, 100.0] (87) | 85.4 [69.3, 95.5] (96) |
| Qwen3.6-35B | no tools | 43.6 [26.7, 59.7] (117) | 16.1 [10.0, 23.3] (87) | 11.5 [5.4, 19.2] (96) |
| Qwen3.6-35B | tools, plain | 84.6 [73.5, 93.3] (117) | 77.0 [64.3, 88.9] (87) | 67.7 [57.8, 77.0] (96) |
| Qwen3.6-35B | tools, steered | 87.2 [78.7, 94.6] (117) | 93.1 [90.0, 96.5] (87) | 82.3 [67.7, 95.1] (96) |

#### RQ1-4. solve: length of the valid delivered plans

Only trials whose delivered plan is valid. Reference = the answer key's plan for the same problem (the planners' default any-plan search, not a shortest plan). Ratio of sums = total delivered actions / total reference actions over those trials.

| model | arm | valid plans / trials | mean length | mean reference length | ratio of sums | median ratio | shorter | equal | longer | largest ratio | same length as the tool's plan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 22/100 | 8.55 | 8.41 | 1.02 | 1.00 | 6 | 10 | 6 | 2.00 | – |
| Claude Haiku 4.5 | tools | 95/100 | 19.66 | 19.73 | 1.00 | 1.00 | 1 | 91 | 3 | 8.67 | 93/95 |
| Claude Sonnet 4.6 | no tools | 29/100 | 6.59 | 7.03 | 0.94 | 1.00 | 7 | 21 | 1 | 1.50 | – |
| Claude Sonnet 4.6 | tools | 95/100 | 23.56 | 18.92 | 1.25 | 1.00 | 4 | 85 | 6 | 61.40 | 94/95 |
| Gemma-26B | no tools | 64/300 | 9.67 | 12.97 | 0.75 | 1.00 | 15 | 45 | 4 | 1.67 | – |
| Gemma-26B | tools, plain | 277/300 | 16.89 | 16.81 | 1.00 | 1.00 | 5 | 259 | 13 | 1.21 | 269/277 |
| Gemma-26B | tools, steered | 286/300 | 17.38 | 17.35 | 1.00 | 1.00 | 4 | 270 | 12 | 1.07 | 280/286 |
| Qwen3.5-9B | no tools | 73/300 | 11.33 | 13.67 | 0.83 | 1.00 | 20 | 40 | 13 | 2.00 | – |
| Qwen3.5-9B | tools, plain | 266/300 | 14.91 | 14.92 | 1.00 | 1.00 | 6 | 252 | 8 | 1.07 | 262/266 |
| Qwen3.5-9B | tools, steered | 267/300 | 15.44 | 15.44 | 1.00 | 1.00 | 6 | 253 | 8 | 1.11 | 263/267 |
| Qwen3.6-35B | no tools | 76/300 | 11.79 | 11.14 | 1.06 | 1.00 | 15 | 44 | 17 | 3.18 | – |
| Qwen3.6-35B | tools, plain | 231/300 | 15.33 | 15.42 | 0.99 | 1.00 | 10 | 214 | 7 | 1.29 | 213/214 |
| Qwen3.6-35B | tools, steered | 262/300 | 15.34 | 15.23 | 1.01 | 1.00 | 4 | 248 | 10 | 8.67 | 257/262 |

"Same length as the tool's plan" = of the valid delivered plans in a trial where a planner call returned a plan, how many have that plan's length. The planner's plan can be much longer than the reference when the model picks another search strategy or the search takes another path; planner calls behind the valid plans, by strategy (all / those longer than the reference):

| model | arm | planner calls by strategy | of which longer than reference |
|---|---|---|---|
| Claude Haiku 4.5 | tools | classic_planner:default 42, classic_planner:lazy_greedy_cea 2, numeric_planner:default 51 | numeric_planner:default 3 |
| Claude Sonnet 4.6 | tools | classic_planner:default 38, classic_planner:lazy_greedy_ff 6, numeric_planner:default 51 | classic_planner:lazy_greedy_ff 2, numeric_planner:default 4 |
| Gemma-26B | tools, plain | classic_planner:default 140, classic_planner:lazy_greedy_cea 3, classic_planner:lazy_greedy_ff 2, numeric_planner:default 132 | classic_planner:default 5, numeric_planner:default 8 |
| Gemma-26B | tools, steered | classic_planner:default 144, classic_planner:lazy_greedy_cea 4, numeric_planner:default 138 | classic_planner:default 6, numeric_planner:default 6 |
| Qwen3.5-9B | tools, plain | classic_planner:default 141, numeric_planner:default 125 | classic_planner:default 6, numeric_planner:default 2 |
| Qwen3.5-9B | tools, steered | classic_planner:default 140, numeric_planner:astar_lmcut 1, numeric_planner:default 126 | classic_planner:default 5, numeric_planner:default 3 |
| Qwen3.6-35B | tools, plain | classic_planner:default 10, classic_planner:lazy_greedy_cea 91, numeric_planner:astar_lmcut 1, numeric_planner:default 112 | classic_planner:lazy_greedy_cea 3 |
| Qwen3.6-35B | tools, steered | classic_planner:astar_lmcut 1, classic_planner:default 64, classic_planner:lazy_greedy_cea 69, numeric_planner:default 128 | classic_planner:lazy_greedy_cea 3, numeric_planner:default 7 |

Claude rows read: Claude Sonnet 4.6 / no tools: 1520 rows, 19 with an unknown delivered grade; Claude Sonnet 4.6 / tools: 1520 rows, 13 with an unknown delivered grade; Claude Haiku 4.5 / no tools: 1520 rows, 30 with an unknown delivered grade; Claude Haiku 4.5 / tools: 1520 rows, 12 with an unknown delivered grade.
<!-- END GENERATED: RQ1-METRICS -->

## RQ2 metrics — tool choice (added 2026-11-22; post hoc, exploratory; in no tex yet)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. These figures have been in `paper/main.tex` since PR #139 (merged 2026-11-22).

The advisors' RQ2 metrics (`roadmap.md` §2), from the stored tool calls, by
`tools/reanalysis/rq23_metrics.py` (rerun: `python -m tools.reanalysis.rq23_metrics --numbers`;
tests in `tests/test_rq23_metrics.py`). How to read the block:

- **Four classes per trial**, by the set of tools it called: no call; only the right tool;
  the right tool and another; other tools only. "Exactly right" is the second class, "the
  right tool was called" is the second plus the third, "another tool was called" is the
  third plus the fourth.
- **Solve is graded more strictly here than by the harness.** The right tool is the planner
  that fits the domain; the harness's calling figures (Study 1 block, T2 and T3) accept
  either planner. So a solve calling rate here can be lower than the frozen one. On the
  four other tasks "the right tool was called" equals the frozen calling rate.
- **A plan check after the planner counts as another tool** and is also shown on its own,
  since checking a plan is not a mistake.
- **Three separate apparatus, never pooled:** the main sweep (also the only source for
  thinking on), the rerun, the Claude runs. The 35B plain cells differ between the main
  sweep and the rerun (the calling flips of T8c); quote both.

<!-- BEGIN GENERATED: RQ2-METRICS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq23_metrics.py`. Post hoc and descriptive. Every with-tools trial offered all seven tools. Rates are percent of the cell's trials with 95% domain-cluster bootstrap percentile intervals. The three corpora are separate apparatus and are never pooled. "Plain" = tools offered with no instruction to use one; "steered" = one added sentence naming the tool; "neutral prompt" = the system prompt without its use-the-tool policy sentence (Gemma, validate_plan only). Self-check: the harness rule applied to the stored calls equals the stored `tool_selected` on all 127600 rows.*

#### RQ2. Main sweep (Study 1), five open models, thinking off and on

Share of trials where exactly the right tool and no other (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | off | plain | 21.0 [9.3, 35.0] | 81.9 [76.4, 87.8] | 75.5 [64.7, 85.7] | 87.4 [80.1, 93.6] | 22.3 [13.7, 32.0] |
| Qwen3.5-0.8B | off | steered | 34.0 [17.3, 52.3] | 92.8 [85.6, 98.3] | 98.8 [97.8, 99.7] | 93.4 [88.9, 97.2] | 54.0 [43.3, 65.3] |
| Qwen3.5-0.8B | on | steered | 15.3 [8.3, 23.0] | 88.3 [83.1, 92.8] | 82.5 [77.3, 87.3] | 55.5 [47.6, 63.5] | 49.7 [40.7, 58.7] |
| Qwen3.5-0.8B | on | plain | 11.7 [6.3, 17.7] | 83.3 [76.7, 89.2] | 75.3 [68.8, 81.2] | 49.3 [40.2, 58.2] | 16.0 [12.0, 20.0] |
| Qwen3.5-4B | off | plain | 38.0 [26.3, 49.7] | 100.0 [100.0, 100.0] | 81.5 [69.8, 91.5] | 80.3 [72.9, 87.1] | 77.3 [65.3, 87.7] |
| Qwen3.5-4B | off | steered | 40.3 [28.3, 53.0] | 100.0 [100.0, 100.0] | 91.3 [84.8, 96.5] | 93.5 [89.4, 97.0] | 80.0 [67.7, 90.7] |
| Qwen3.5-4B | on | plain | 41.3 [31.3, 51.3] | 100.0 [100.0, 100.0] | 98.7 [97.3, 99.7] | 95.0 [93.3, 96.6] | 86.0 [79.7, 92.0] |
| Qwen3.5-4B | on | steered | 54.7 [43.7, 65.3] | 99.7 [99.2, 100.0] | 98.8 [97.8, 99.7] | 98.9 [98.2, 99.5] | 94.0 [90.0, 97.3] |
| Qwen3.5-9B | off | plain | 40.0 [23.3, 57.7] | 100.0 [100.0, 100.0] | 99.5 [98.5, 100.0] | 95.9 [91.5, 99.3] | 70.7 [61.7, 78.0] |
| Qwen3.5-9B | off | steered | 51.0 [31.7, 70.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.9 [99.6, 100.0] | 89.0 [77.7, 97.7] |
| Qwen3.5-9B | on | steered | 25.0 [17.0, 33.7] | 98.9 [97.8, 99.7] | 98.8 [98.0, 99.7] | 97.1 [95.9, 98.3] | 98.0 [95.0, 100.0] |
| Qwen3.5-9B | on | plain | 8.7 [4.7, 13.3] | 99.4 [98.6, 100.0] | 95.3 [92.0, 98.2] | 67.8 [60.1, 74.9] | 90.7 [84.0, 96.0] |
| Gemma-26B | off | plain | 29.3 [18.0, 41.3] | 100.0 [100.0, 100.0] | 90.8 [87.5, 94.2] | 20.7 [9.0, 34.0] | 92.7 [86.7, 97.7] |
| Gemma-26B | off | steered | 50.7 [37.0, 63.7] | 100.0 [100.0, 100.0] | 94.5 [92.0, 96.8] | 93.6 [84.0, 100.0] | 94.7 [88.7, 99.3] |
| Gemma-26B | on | plain | 11.7 [6.3, 17.7] | 52.5 [36.7, 68.1] | 53.7 [41.8, 65.5] | 0.6 [0.0, 1.5] | 47.0 [38.3, 55.7] |
| Gemma-26B | on | steered | 50.0 [35.3, 65.3] | 90.6 [82.8, 96.7] | 85.0 [74.2, 93.7] | 44.2 [29.6, 59.6] | 97.7 [96.0, 99.3] |
| Qwen3.6-35B | off | plain | 27.7 [21.0, 33.7] | 100.0 [100.0, 100.0] | 95.0 [93.7, 96.2] | 82.5 [73.0, 90.8] | 74.0 [64.7, 82.3] |
| Qwen3.6-35B | off | steered | 44.7 [34.3, 54.7] | 100.0 [100.0, 100.0] | 99.3 [98.7, 99.8] | 98.1 [94.7, 99.9] | 99.3 [98.0, 100.0] |
| Qwen3.6-35B | on | plain | 29.0 [19.7, 39.0] | 100.0 [100.0, 100.0] | 99.5 [99.0, 100.0] | 99.9 [99.7, 100.0] | 97.3 [95.3, 99.0] |
| Qwen3.6-35B | on | steered | 55.0 [46.3, 64.0] | 100.0 [100.0, 100.0] | 99.7 [99.2, 100.0] | 99.7 [99.4, 100.0] | 99.0 [98.0, 100.0] |

Share of trials where the right tool was called (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | off | plain | 54.7 [39.0, 69.7] | 98.6 [95.8, 100.0] | 95.3 [89.5, 99.3] | 92.8 [86.7, 97.7] | 48.3 [36.0, 60.0] |
| Qwen3.5-0.8B | off | steered | 55.3 [36.0, 73.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| Qwen3.5-0.8B | on | steered | 58.0 [45.0, 70.7] | 91.9 [87.2, 96.1] | 96.0 [94.0, 97.8] | 76.2 [69.3, 82.5] | 81.3 [73.3, 88.7] |
| Qwen3.5-0.8B | on | plain | 36.0 [26.3, 46.0] | 90.3 [83.9, 95.6] | 94.3 [89.8, 97.7] | 68.6 [57.6, 79.0] | 32.7 [25.3, 40.0] |
| Qwen3.5-4B | off | plain | 92.0 [83.3, 98.7] | 100.0 [100.0, 100.0] | 99.8 [99.5, 100.0] | 99.9 [99.8, 100.0] | 96.7 [94.3, 98.7] |
| Qwen3.5-4B | off | steered | 96.3 [90.7, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| Qwen3.5-4B | on | plain | 78.3 [66.3, 89.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 98.8 [97.9, 99.5] | 98.3 [97.0, 99.7] |
| Qwen3.5-4B | on | steered | 84.0 [75.3, 91.3] | 99.7 [99.2, 100.0] | 99.8 [99.5, 100.0] | 99.2 [98.5, 99.7] | 98.7 [97.0, 100.0] |
| Qwen3.5-9B | off | plain | 99.3 [98.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 97.9 [94.2, 100.0] | 80.0 [76.0, 84.0] |
| Qwen3.5-9B | off | steered | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.7 [99.0, 100.0] |
| Qwen3.5-9B | on | steered | 72.0 [63.0, 80.7] | 98.9 [97.8, 99.7] | 99.0 [98.2, 99.7] | 97.1 [95.9, 98.3] | 99.7 [99.0, 100.0] |
| Qwen3.5-9B | on | plain | 57.0 [45.3, 68.7] | 99.4 [98.6, 100.0] | 98.7 [97.3, 99.7] | 69.2 [61.7, 76.0] | 94.0 [90.0, 97.3] |
| Gemma-26B | off | plain | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.8 [99.5, 100.0] | 20.7 [9.0, 34.1] | 99.7 [99.0, 100.0] |
| Gemma-26B | off | steered | 99.0 [97.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 93.6 [84.0, 100.0] | 100.0 [100.0, 100.0] |
| Gemma-26B | on | plain | 23.3 [15.7, 31.7] | 52.5 [36.7, 68.1] | 56.0 [43.7, 68.0] | 0.6 [0.0, 1.5] | 53.3 [45.0, 61.7] |
| Gemma-26B | on | steered | 74.3 [59.7, 87.7] | 90.6 [82.8, 96.7] | 85.0 [74.2, 93.7] | 44.2 [29.6, 59.6] | 98.7 [97.3, 99.7] |
| Qwen3.6-35B | off | plain | 64.3 [56.3, 72.3] | 100.0 [100.0, 100.0] | 98.5 [97.8, 99.2] | 82.9 [73.5, 91.1] | 76.3 [67.0, 84.3] |
| Qwen3.6-35B | off | steered | 92.7 [88.0, 97.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.9 [99.7, 100.0] | 100.0 [100.0, 100.0] |
| Qwen3.6-35B | on | plain | 75.0 [62.7, 86.3] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.9 [99.8, 100.0] | 99.3 [98.3, 100.0] |
| Qwen3.6-35B | on | steered | 89.3 [79.3, 97.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.9 [99.7, 100.0] | 100.0 [100.0, 100.0] |

Share of trials where another tool was called, with or without the right one (lower is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | off | plain | 79.0 [65.0, 90.7] | 16.7 [10.8, 22.5] | 24.5 [14.3, 35.3] | 12.6 [6.4, 19.8] | 76.3 [65.0, 86.0] |
| Qwen3.5-0.8B | off | steered | 66.0 [47.7, 82.7] | 7.2 [1.7, 14.4] | 1.2 [0.3, 2.2] | 6.6 [2.8, 11.1] | 46.0 [34.7, 56.7] |
| Qwen3.5-0.8B | on | steered | 59.3 [50.3, 68.3] | 3.6 [2.2, 5.3] | 14.5 [9.7, 19.5] | 27.0 [21.2, 33.3] | 37.7 [30.3, 45.3] |
| Qwen3.5-0.8B | on | plain | 40.0 [34.0, 46.0] | 6.9 [3.3, 11.4] | 20.5 [15.2, 26.3] | 28.6 [22.5, 34.8] | 34.7 [28.3, 41.0] |
| Qwen3.5-4B | off | plain | 62.0 [50.3, 73.7] | 0.0 [0.0, 0.0] | 18.5 [8.5, 30.2] | 19.7 [12.9, 27.1] | 20.3 [10.0, 32.0] |
| Qwen3.5-4B | off | steered | 59.7 [47.0, 71.7] | 0.0 [0.0, 0.0] | 8.7 [3.5, 15.2] | 6.5 [3.0, 10.6] | 20.0 [9.3, 32.3] |
| Qwen3.5-4B | on | plain | 40.0 [32.3, 48.3] | 0.0 [0.0, 0.0] | 1.3 [0.3, 2.7] | 4.2 [2.8, 5.8] | 12.7 [7.0, 19.0] |
| Qwen3.5-4B | on | steered | 32.3 [23.7, 42.0] | 0.0 [0.0, 0.0] | 1.0 [0.2, 2.0] | 0.3 [0.1, 0.7] | 4.7 [1.3, 8.7] |
| Qwen3.5-9B | off | plain | 60.0 [42.3, 76.7] | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.5] | 2.0 [0.1, 5.0] | 9.7 [3.3, 17.7] |
| Qwen3.5-9B | off | steered | 49.0 [29.3, 68.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.4] | 10.7 [2.0, 22.0] |
| Qwen3.5-9B | on | steered | 50.7 [42.0, 59.7] | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.5] | 0.0 [0.0, 0.1] | 1.7 [0.0, 4.7] |
| Qwen3.5-9B | on | plain | 52.7 [43.0, 62.0] | 0.0 [0.0, 0.0] | 3.7 [1.2, 6.7] | 1.4 [0.8, 2.3] | 3.3 [0.3, 8.0] |
| Gemma-26B | off | plain | 70.7 [58.7, 82.0] | 0.0 [0.0, 0.0] | 9.0 [5.7, 12.3] | 0.1 [0.0, 0.2] | 7.0 [2.0, 13.0] |
| Gemma-26B | off | steered | 49.3 [36.3, 63.0] | 0.0 [0.0, 0.0] | 5.5 [3.2, 8.0] | 0.0 [0.0, 0.0] | 5.3 [0.7, 11.3] |
| Gemma-26B | on | plain | 11.7 [6.3, 18.0] | 0.0 [0.0, 0.0] | 2.5 [0.8, 4.7] | 0.0 [0.0, 0.0] | 7.3 [4.3, 10.7] |
| Gemma-26B | on | steered | 25.0 [14.3, 37.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 1.0 [0.0, 2.0] |
| Qwen3.6-35B | off | plain | 51.0 [40.0, 61.7] | 0.0 [0.0, 0.0] | 3.5 [2.2, 5.2] | 0.4 [0.2, 0.7] | 2.3 [0.0, 5.3] |
| Qwen3.6-35B | off | steered | 52.3 [42.0, 62.7] | 0.0 [0.0, 0.0] | 0.7 [0.2, 1.3] | 1.8 [0.0, 5.3] | 0.7 [0.0, 2.0] |
| Qwen3.6-35B | on | plain | 50.3 [40.3, 60.3] | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.0] | 0.1 [0.0, 0.2] | 2.0 [0.7, 3.7] |
| Qwen3.6-35B | on | steered | 37.0 [30.0, 44.3] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.8] | 0.2 [0.0, 0.5] | 1.0 [0.0, 2.0] |

Share of trials where no tool was called:

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | off | plain | 0.0 [0.0, 0.0] | 1.4 [0.0, 4.2] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.2] | 1.3 [0.0, 4.0] |
| Qwen3.5-0.8B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.5-0.8B | on | steered | 25.3 [16.0, 35.7] | 8.1 [3.9, 12.8] | 3.0 [1.3, 4.8] | 17.5 [10.7, 24.9] | 12.7 [6.3, 20.3] |
| Qwen3.5-0.8B | on | plain | 48.3 [40.3, 56.3] | 9.7 [4.4, 16.1] | 4.2 [1.0, 8.7] | 22.1 [13.6, 31.0] | 49.3 [41.7, 57.3] |
| Qwen3.5-4B | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 2.3 [0.7, 4.3] |
| Qwen3.5-4B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.5-4B | on | plain | 18.7 [9.7, 29.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.8 [0.3, 1.4] | 1.3 [0.3, 2.7] |
| Qwen3.5-4B | on | steered | 13.0 [6.7, 21.0] | 0.3 [0.0, 0.8] | 0.2 [0.0, 0.5] | 0.8 [0.3, 1.5] | 1.3 [0.0, 3.0] |
| Qwen3.5-9B | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 2.1 [0.0, 5.8] | 19.7 [15.3, 24.0] |
| Qwen3.5-9B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.3 [0.0, 1.0] |
| Qwen3.5-9B | on | steered | 24.3 [16.7, 32.7] | 1.1 [0.3, 2.2] | 1.0 [0.3, 1.8] | 2.9 [1.7, 4.1] | 0.3 [0.0, 1.0] |
| Qwen3.5-9B | on | plain | 38.7 [27.3, 50.0] | 0.6 [0.0, 1.4] | 1.0 [0.3, 1.8] | 30.8 [23.9, 38.2] | 6.0 [2.7, 10.0] |
| Gemma-26B | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.5] | 79.3 [65.9, 91.0] | 0.3 [0.0, 1.0] |
| Gemma-26B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 6.4 [0.0, 16.0] | 0.0 [0.0, 0.0] |
| Gemma-26B | on | plain | 76.7 [68.3, 84.3] | 47.5 [31.9, 63.3] | 43.8 [31.8, 56.2] | 99.4 [98.5, 100.0] | 45.7 [37.7, 53.7] |
| Gemma-26B | on | steered | 25.0 [11.7, 39.7] | 9.4 [3.3, 17.2] | 15.0 [6.3, 25.8] | 55.8 [40.4, 70.4] | 1.3 [0.3, 2.7] |
| Qwen3.6-35B | off | plain | 21.3 [13.7, 29.7] | 0.0 [0.0, 0.0] | 1.5 [0.8, 2.2] | 17.1 [8.9, 26.4] | 23.7 [15.7, 33.0] |
| Qwen3.6-35B | off | steered | 3.0 [1.0, 5.7] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | on | plain | 20.7 [11.7, 30.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.2] | 0.7 [0.0, 1.7] |
| Qwen3.6-35B | on | steered | 8.0 [3.0, 14.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 0.0 [0.0, 0.0] |

Solve, counts behind the shares (trials; the right tool is the planner that fits the domain):

| model | thinking | prompt | trials | no call | right only | right + other | other only | called the other planner | right planner + a plan check only |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-0.8B | off | plain | 300 | 0 | 63 | 101 | 136 | 216 | 0 |
| Qwen3.5-0.8B | off | steered | 300 | 0 | 102 | 64 | 134 | 191 | 0 |
| Qwen3.5-0.8B | on | steered | 300 | 76 | 46 | 128 | 50 | 113 | 2 |
| Qwen3.5-0.8B | on | plain | 300 | 145 | 35 | 73 | 47 | 69 | 0 |
| Qwen3.5-4B | off | plain | 300 | 0 | 114 | 162 | 24 | 51 | 35 |
| Qwen3.5-4B | off | steered | 300 | 0 | 121 | 168 | 11 | 43 | 27 |
| Qwen3.5-4B | on | plain | 300 | 56 | 124 | 111 | 9 | 18 | 41 |
| Qwen3.5-4B | on | steered | 300 | 39 | 164 | 88 | 9 | 16 | 51 |
| Qwen3.5-9B | off | plain | 300 | 0 | 120 | 178 | 2 | 130 | 42 |
| Qwen3.5-9B | off | steered | 300 | 0 | 153 | 147 | 0 | 130 | 17 |
| Qwen3.5-9B | on | steered | 300 | 73 | 75 | 141 | 11 | 35 | 98 |
| Qwen3.5-9B | on | plain | 300 | 116 | 26 | 145 | 13 | 56 | 61 |
| Gemma-26B | off | plain | 300 | 0 | 88 | 212 | 0 | 48 | 163 |
| Gemma-26B | off | steered | 300 | 0 | 152 | 145 | 3 | 19 | 129 |
| Gemma-26B | on | plain | 300 | 230 | 35 | 35 | 0 | 29 | 6 |
| Gemma-26B | on | steered | 300 | 75 | 150 | 73 | 2 | 65 | 9 |
| Qwen3.6-35B | off | plain | 300 | 64 | 83 | 110 | 43 | 50 | 61 |
| Qwen3.6-35B | off | steered | 300 | 9 | 134 | 144 | 13 | 25 | 83 |
| Qwen3.6-35B | on | plain | 300 | 62 | 87 | 138 | 13 | 14 | 101 |
| Qwen3.6-35B | on | steered | 300 | 24 | 165 | 103 | 8 | 8 | 83 |

#### RQ2. Delivered rerun (Study 2), thinking off

Share of trials where exactly the right tool and no other (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Gemma-26B | off | plain | 28.7 [17.3, 41.0] | 100.0 [100.0, 100.0] | 91.8 [88.7, 95.0] | 20.0 [8.5, 33.0] | 91.0 [84.3, 96.7] |
| Gemma-26B | off | steered | 44.0 [30.7, 57.3] | 100.0 [100.0, 100.0] | 95.0 [92.5, 97.3] | 93.1 [82.9, 99.9] | 93.0 [87.0, 98.0] |
| Qwen3.5-9B | off | plain | 39.0 [22.3, 56.7] | 100.0 [100.0, 100.0] | 99.3 [98.3, 100.0] | 95.4 [91.0, 98.9] | 68.3 [58.7, 76.7] |
| Qwen3.5-9B | off | steered | 47.7 [29.0, 66.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.5 [98.5, 100.0] | 87.7 [76.0, 96.7] |
| Qwen3.6-35B | off | plain | 22.3 [15.0, 30.0] | 100.0 [100.0, 100.0] | 97.2 [95.8, 98.5] | 82.7 [71.6, 91.9] | 95.3 [91.0, 98.7] |
| Qwen3.6-35B | off | steered | 43.0 [31.0, 55.7] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.7 [99.2, 100.0] | 97.7 [95.3, 99.7] |
| Gemma-26B | off | neutral prompt, plain | – | – | – | 26.9 [14.5, 40.0] | – |
| Gemma-26B | off | neutral prompt, steered | – | – | – | 98.1 [95.8, 100.0] | – |

Share of trials where the right tool was called (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Gemma-26B | off | plain | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 20.0 [8.5, 33.1] | 99.7 [99.0, 100.0] |
| Gemma-26B | off | steered | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 93.1 [82.9, 99.9] | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | off | plain | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 97.8 [94.5, 100.0] | 80.7 [76.0, 85.3] |
| Qwen3.5-9B | off | steered | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| Qwen3.6-35B | off | plain | 82.7 [75.7, 89.3] | 100.0 [100.0, 100.0] | 99.3 [98.7, 99.8] | 83.1 [71.8, 92.4] | 99.7 [99.0, 100.0] |
| Qwen3.6-35B | off | steered | 98.3 [96.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| Gemma-26B | off | neutral prompt, plain | – | – | – | 26.9 [14.5, 40.0] | – |
| Gemma-26B | off | neutral prompt, steered | – | – | – | 98.1 [95.8, 100.0] | – |

Share of trials where another tool was called, with or without the right one (lower is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Gemma-26B | off | plain | 71.3 [59.0, 82.7] | 0.0 [0.0, 0.0] | 8.2 [5.0, 11.3] | 0.0 [0.0, 0.1] | 8.7 [3.0, 15.3] |
| Gemma-26B | off | steered | 56.0 [42.7, 69.3] | 0.0 [0.0, 0.0] | 5.0 [2.7, 7.5] | 0.0 [0.0, 0.0] | 7.0 [2.0, 13.0] |
| Qwen3.5-9B | off | plain | 61.0 [43.3, 77.7] | 0.0 [0.0, 0.0] | 0.7 [0.0, 1.7] | 2.5 [0.2, 6.2] | 13.0 [5.7, 22.3] |
| Qwen3.5-9B | off | steered | 52.3 [33.3, 71.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.5 [0.0, 1.5] | 12.3 [3.3, 24.0] |
| Qwen3.6-35B | off | plain | 65.3 [58.3, 72.7] | 0.0 [0.0, 0.0] | 2.2 [0.8, 3.5] | 0.4 [0.0, 0.9] | 4.3 [1.0, 8.7] |
| Qwen3.6-35B | off | steered | 56.7 [44.0, 68.3] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.3 [0.0, 0.8] | 2.3 [0.3, 4.7] |
| Gemma-26B | off | neutral prompt, plain | – | – | – | 0.0 [0.0, 0.0] | – |
| Gemma-26B | off | neutral prompt, steered | – | – | – | 0.0 [0.0, 0.0] | – |

Share of trials where no tool was called:

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Gemma-26B | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 80.0 [66.9, 91.5] | 0.3 [0.0, 1.0] |
| Gemma-26B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 6.9 [0.1, 17.1] | 0.0 [0.0, 0.0] |
| Qwen3.5-9B | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 2.1 [0.0, 5.4] | 18.7 [14.0, 23.3] |
| Qwen3.5-9B | off | steered | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | off | plain | 12.3 [6.7, 18.7] | 0.0 [0.0, 0.0] | 0.7 [0.2, 1.3] | 16.9 [7.6, 28.2] | 0.3 [0.0, 1.0] |
| Qwen3.6-35B | off | steered | 0.3 [0.0, 1.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Gemma-26B | off | neutral prompt, plain | – | – | – | 73.1 [60.0, 85.5] | – |
| Gemma-26B | off | neutral prompt, steered | – | – | – | 1.9 [0.0, 4.2] | – |

Solve, counts behind the shares (trials; the right tool is the planner that fits the domain):

| model | thinking | prompt | trials | no call | right only | right + other | other only | called the other planner | right planner + a plan check only |
|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | off | plain | 300 | 0 | 86 | 214 | 0 | 38 | 175 |
| Gemma-26B | off | steered | 300 | 0 | 132 | 168 | 0 | 28 | 140 |
| Qwen3.5-9B | off | plain | 300 | 0 | 117 | 183 | 0 | 138 | 37 |
| Qwen3.5-9B | off | steered | 300 | 0 | 143 | 157 | 0 | 135 | 21 |
| Qwen3.6-35B | off | plain | 300 | 37 | 67 | 181 | 15 | 50 | 100 |
| Qwen3.6-35B | off | steered | 300 | 1 | 129 | 166 | 4 | 18 | 85 |

#### RQ2. Claude runs, wording v11

Share of trials where exactly the right tool and no other (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | off | plain | 65.0 [49.0, 80.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 99.4 [98.9, 99.8] | 99.0 [97.0, 100.0] |
| Claude Haiku 4.5 | off | plain | 1.0 [0.0, 3.0] | 100.0 [100.0, 100.0] | 99.0 [97.5, 100.0] | 99.9 [99.7, 100.0] | 98.0 [95.0, 100.0] |

Share of trials where the right tool was called (higher is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | off | plain | 95.0 [85.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |
| Claude Haiku 4.5 | off | plain | 95.0 [85.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] |

Share of trials where another tool was called, with or without the right one (lower is better):

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | off | plain | 35.0 [20.0, 51.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.6 [0.2, 1.1] | 1.0 [0.0, 3.0] |
| Claude Haiku 4.5 | off | plain | 99.0 [97.0, 100.0] | 0.0 [0.0, 0.0] | 1.0 [0.0, 2.5] | 0.1 [0.0, 0.3] | 2.0 [0.0, 5.0] |

Share of trials where no tool was called:

| model | thinking | prompt | solve | validate_domain | validate_problem | validate_plan | simulate |
|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Claude Haiku 4.5 | off | plain | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

Solve, counts behind the shares (trials; the right tool is the planner that fits the domain):

| model | thinking | prompt | trials | no call | right only | right + other | other only | called the other planner | right planner + a plan check only |
|---|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | off | plain | 100 | 0 | 65 | 30 | 5 | 5 | 1 |
| Claude Haiku 4.5 | off | plain | 100 | 0 | 1 | 94 | 5 | 6 | 10 |
<!-- END GENERATED: RQ2-METRICS -->

## RQ3 metrics — use of the tool's output (added 2026-11-22; post hoc, exploratory; in no tex yet)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. These figures have been in `paper/main.tex` since PR #139 (merged 2026-11-22).

The advisors' RQ3 metric: of the trials where the tool returned the right result, the
share whose delivered final answer is wrong. Same script as RQ2. How to read the block:

- **The rerun rows are the frozen readout's E4 cells**, restated; the script halts unless
  all 30 reproduce. Nothing here replaces E4.
- **Most losses on simulate and solve are not wrong content.** The largest category is a
  final turn that was refused or clipped because the tool's result had filled the context
  window. Read the "why" column before calling a loss a copying error.
- **Claude simulate is a range:** answers cut at the storage cap have an unknown grade.
- **Frozen grades:** the ISS-028 split (a correct plan followed by the goal facts) is not
  applied; it is the post hoc line under "Delivered rerun — readout".

<!-- BEGIN GENERATED: RQ3-METRICS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq23_metrics.py`. Post hoc and descriptive. "Tool right" = trials where the right tool returned the right result (tool-verified). "Lost" = of those, the delivered final answer is wrong; share in percent with a 95% domain-cluster bootstrap percentile interval. Rerun cells are the frozen readout's E4 cells (the script halts unless all 30 reproduce); the "why" column is E4's frozen categories in plain words. Claude: delivered grade from the e2e overlay; "unknown" = answers cut at the 16,384-character storage cap, counted as not lost in the share, so the true share lies between lost and lost + unknown. Open models and Claude are never pooled. Frozen grades: ISS-028 (a correct plan followed by the goal facts counts as lost on solve) is not corrected here; its post hoc split is the ISS-028 line under "Delivered rerun — readout".*

#### RQ3. Delivered rerun, three open models, thinking off

| model | prompt | task | trials | tool right | lost | lost, share of tool right | why (count) |
|---|---|---|---|---|---|---|---|
| Gemma-26B | plain | solve | 300 | 296 | 19 | 6.4 [2.1, 11.2] | final turn refused or clipped (no room left) 10; content differs from the tool's 6; right content, unreadable format 3 |
| Gemma-26B | steered | solve | 300 | 300 | 14 | 4.7 [1.3, 8.7] | final turn refused or clipped (no room left) 10; content differs from the tool's 3; right content, unreadable format 1 |
| Gemma-26B | plain | validate_domain | 360 | 352 | 0 | 0.0 [0.0, 0.0] | – |
| Gemma-26B | steered | validate_domain | 360 | 356 | 0 | 0.0 [0.0, 0.0] | – |
| Gemma-26B | plain | validate_problem | 600 | 597 | 0 | 0.0 [0.0, 0.0] | – |
| Gemma-26B | steered | validate_problem | 600 | 600 | 2 | 0.3 [0.0, 0.8] | content differs from the tool's 2 |
| Gemma-26B | plain | validate_plan | 3000 | 596 | 0 | 0.0 [0.0, 0.0] | – |
| Gemma-26B | steered | validate_plan | 3000 | 2764 | 3 | 0.1 [0.0, 0.3] | final turn refused or clipped (no room left) 2; not decidable by rule 1 |
| Gemma-26B | plain | simulate | 300 | 272 | 247 | 90.8 [85.4, 95.5] | final turn refused or clipped (no room left) 148; not decidable by rule 81; content differs from the tool's 18 |
| Gemma-26B | steered | simulate | 300 | 272 | 248 | 91.2 [86.0, 95.8] | final turn refused or clipped (no room left) 151; not decidable by rule 79; content differs from the tool's 18 |
| Qwen3.5-9B | plain | solve | 300 | 300 | 34 | 11.3 [5.3, 18.0] | final turn refused or clipped (no room left) 20; content differs from the tool's 13; output shortened 1 |
| Qwen3.5-9B | steered | solve | 300 | 300 | 33 | 11.0 [5.7, 17.3] | final turn refused or clipped (no room left) 19; content differs from the tool's 10; a summary, not the output 2; output shortened 2 |
| Qwen3.5-9B | plain | validate_domain | 360 | 360 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.5-9B | steered | validate_domain | 360 | 360 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.5-9B | plain | validate_problem | 600 | 569 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.5-9B | steered | validate_problem | 600 | 546 | 2 | 0.4 [0.0, 0.9] | content differs from the tool's 1; not decidable by rule 1 |
| Qwen3.5-9B | plain | validate_plan | 3000 | 2776 | 20 | 0.7 [0.1, 1.7] | final turn refused or clipped (no room left) 13; not decidable by rule 4; content differs from the tool's 3 |
| Qwen3.5-9B | steered | validate_plan | 3000 | 2884 | 7 | 0.2 [0.0, 0.7] | not decidable by rule 4; final turn refused or clipped (no room left) 1; no final answer 1; content differs from the tool's 1 |
| Qwen3.5-9B | plain | simulate | 300 | 204 | 152 | 74.5 [60.4, 87.7] | final turn refused or clipped (no room left) 106; content differs from the tool's 35; not decidable by rule 10; output shortened 1 |
| Qwen3.5-9B | steered | simulate | 300 | 261 | 212 | 81.2 [70.5, 90.4] | final turn refused or clipped (no room left) 132; content differs from the tool's 40; not decidable by rule 38; output shortened 1; numeric values left out 1 |
| Qwen3.6-35B | plain | solve | 300 | 247 | 33 | 13.4 [7.6, 19.8] | final turn refused or clipped (no room left) 22; output shortened 4; right content, unreadable format 3; content differs from the tool's 3; a summary, not the output 1 |
| Qwen3.6-35B | steered | solve | 300 | 298 | 36 | 12.1 [6.8, 17.8] | final turn refused or clipped (no room left) 23; a summary, not the output 3; output shortened 3; content differs from the tool's 3; right content, unreadable format 2; not decidable by rule 2 |
| Qwen3.6-35B | plain | validate_domain | 360 | 355 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.6-35B | steered | validate_domain | 360 | 358 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.6-35B | plain | validate_problem | 600 | 583 | 10 | 1.7 [0.5, 3.1] | not decidable by rule 9; content differs from the tool's 1 |
| Qwen3.6-35B | steered | validate_problem | 600 | 584 | 0 | 0.0 [0.0, 0.0] | – |
| Qwen3.6-35B | plain | validate_plan | 3000 | 2472 | 17 | 0.7 [0.0, 1.4] | not decidable by rule 12; final turn refused or clipped (no room left) 4; content differs from the tool's 1 |
| Qwen3.6-35B | steered | validate_plan | 3000 | 2974 | 15 | 0.5 [0.1, 1.1] | not decidable by rule 13; final turn refused or clipped (no room left) 2 |
| Qwen3.6-35B | plain | simulate | 300 | 282 | 197 | 69.9 [56.5, 82.4] | final turn refused or clipped (no room left) 151; content differs from the tool's 26; not decidable by rule 11; numeric values left out 9 |
| Qwen3.6-35B | steered | simulate | 300 | 287 | 210 | 73.2 [61.3, 84.2] | final turn refused or clipped (no room left) 155; not decidable by rule 25; content differs from the tool's 23; numeric values left out 7 |

#### RQ3. Claude runs, wording v11

| model | prompt | task | trials | tool right | lost | unknown | lost, share of tool right | why (count) |
|---|---|---|---|---|---|---|---|---|
| Claude Sonnet 4.6 | plain | solve | 100 | 100 | 5 | 0 | 5.0 [2.0, 9.0] | plan_invalid 5 |
| Claude Sonnet 4.6 | plain | validate_domain | 120 | 115 | 0 | 0 | 0.0 [0.0, 0.0] | – |
| Claude Sonnet 4.6 | plain | validate_problem | 200 | 196 | 0 | 0 | 0.0 [0.0, 0.0] | – |
| Claude Sonnet 4.6 | plain | validate_plan | 1000 | 999 | 0 | 0 | 0.0 [0.0, 0.0] | – |
| Claude Sonnet 4.6 | plain | simulate | 100 | 99 | 38 | 13 | 38.4 [26.3, 51.0] | format_parse_fail 21; trajectory_mismatch 17 |
| Claude Haiku 4.5 | plain | solve | 100 | 100 | 5 | 0 | 5.0 [1.0, 10.0] | plan_invalid 3; no_plan_extracted 2 |
| Claude Haiku 4.5 | plain | validate_domain | 120 | 118 | 0 | 0 | 0.0 [0.0, 0.0] | – |
| Claude Haiku 4.5 | plain | validate_problem | 200 | 193 | 0 | 0 | 0.0 [0.0, 0.0] | – |
| Claude Haiku 4.5 | plain | validate_plan | 1000 | 989 | 1 | 0 | 0.1 [0.0, 0.3] | verdict_stated_wrong 1 |
| Claude Haiku 4.5 | plain | simulate | 100 | 97 | 33 | 12 | 34.0 [21.6, 46.5] | format_parse_fail 17; trajectory_mismatch 15; truncated_empty 1 |
<!-- END GENERATED: RQ3-METRICS -->

## RQ3 pilot — context window size (added 2026-11-22; post hoc pilot; in tex, RQ3)

Does a larger context window recover the correct tool results that RQ3 counts as lost?
`tools/reanalysis/rq3_context_pilot.py` (rerun: `python -m tools.reanalysis.rq3_context_pilot --numbers`)
grades the 32K and 64K smoke runs of 2026-10-27 with the frozen delivered grader and
compares them with the same trials of the 16K rerun. How to read the block:

- **What it shows:** more room removes most EMPTY final answers on simulate (about 42% at
  16K, 6 to 11% at 64K) and raises delivered success, but most correct tool results are
  still counted as lost at 64K (Gemma 83.8%, 9B 69.0%, 35B 49.1%).
- **Why the rest is still lost (checked 2026-11-22, on Omer's question whether the pilot
  hides a technical fault):** no fault in the pilot's setup was found. Two properties of
  the task explain the residue. (1) *Layout.* The frozen grader reads one JSON value; a
  trace written one object per line fails it whatever its content. Reading such traces too
  lowers Gemma's loss by 11 to 17 points and the Qwen models' by 0 to 4. The rerun's October
  reading (two language-model readers and a third reading for disagreements; NOT people,
  although the older rows of this file call it a "hand read" and "right to a human
  reader") judged 180 of the 290 undecided answers right in content, 154 of the 244
  on simulate (`reference/delivered_rerun_secondary/secondary.json`, `e4_readings`). (2) *Conversion.* The
  state tool returns every state as a map from each predicate to true or false, in
  functional notation (`on(b2, b1)`), while the answer must list the true predicates only.
  Delivering a trace is therefore a conversion, not a copy, and models make errors in it
  even on five-state traces.
- **Do NOT quote** "the loss is caused by the context window", "more room recovers the
  tool's result", or "the model fails to copy the tool's output" for simulate. The earlier
  smoke table (`reference/d1_smokes_20261027.md`) reports empty answers only.
- **Limits:** 114 to 120 trials per cell from 19 to 20 problems (first problem of each
  domain); the three window sizes are separate jobs weeks apart; not registered; the
  intervals of the three sizes overlap in every cell. The smoke rows are read directly
  (the frozen loader refuses prompts above 16,384 tokens by design) and graded by the
  frozen grader; 46 solve plans were validated live on the laptop.

<!-- BEGIN GENERATED: RQ3-CONTEXT-PILOT (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq3_context_pilot.py`. Post hoc pilot, descriptive. Solve and simulate tool trials (plain and steered wordings together) of the first problem of each domain, on the trial keys that the 16K delivered rerun and the 32K and 64K smoke runs of 2026-10-27 all hold; every row graded by the frozen delivered grader. "Tool right" = the right tool returned the right result. "Lost" = of those, the delivered final answer is wrong. Intervals are 95% domain-cluster bootstrap. Separate jobs weeks apart, 20 problems, nothing registered. The categories are those of the frozen readout's E4 (`tools/delivered_rerun/e4.py`); NEEDS_READING marks answers a fixed rule cannot decide. "After also reading one object per line" is a more lenient grade than the frozen one: a trace written as one JSON object per line counts when it equals the oracle trace exactly. Simulate problems left out because a run's plan is not the cached plan: Gemma-26B: barman/p01; Qwen3.5-9B: barman/p01; Qwen3.6-35B: barman/p01. Solve plans validated live for this table: 46.*

| model | task | window | trials | empty final answer | tool right | lost | lost, share of tool right | delivered right | lost, share after also reading one object per line | lost answers by registered category | lost answers that stopped at the output cap |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | 16K | 120 | 8 (6.7%) | 120 | 11 | 9.2 [0.0, 21.7] | 90.8 [78.3, 100.0] | – | REFUSED_OR_CLIPPED_FINAL 8; WRONG_FACTS 2; WRONG_WRAPPER 1 | 8 |
| Gemma-26B | solve | 32K | 120 | 4 (3.3%) | 120 | 7 | 5.8 [0.0, 16.7] | 94.2 [83.3, 100.0] | – | NO_FINAL_ANSWER 4; WRONG_FACTS 2; WRONG_WRAPPER 1 | 0 |
| Gemma-26B | solve | 64K | 120 | 1 (0.8%) | 119 | 6 | 5.0 [0.0, 15.3] | 94.2 [83.3, 100.0] | – | WRONG_WRAPPER 4; WRONG_FACTS 2 | 0 |
| Gemma-26B | simulate | 16K | 114 | 49 (43.0%) | 107 | 99 | 92.5 [85.2, 98.1] | 7.0 [1.8, 14.0] | 75.7 [57.4, 90.7] | REFUSED_OR_CLIPPED_FINAL 53; NEEDS_READING 32; WRONG_FACTS 14 | 53 |
| Gemma-26B | simulate | 32K | 114 | 17 (14.9%) | 106 | 91 | 85.8 [76.4, 93.5] | 13.2 [5.3, 21.9] | 72.6 [54.6, 88.0] | NEEDS_READING 54; REFUSED_OR_CLIPPED_FINAL 20; WRONG_FACTS 17 | 26 |
| Gemma-26B | simulate | 64K | 114 | 12 (10.5%) | 105 | 88 | 83.8 [74.0, 92.4] | 14.9 [7.0, 23.7] | 72.4 [56.6, 86.0] | NEEDS_READING 58; WRONG_FACTS 18; REFUSED_OR_CLIPPED_FINAL 12 | 20 |
| Qwen3.5-9B | solve | 16K | 120 | 17 (14.2%) | 120 | 23 | 19.2 [5.0, 36.7] | 80.8 [63.3, 95.0] | – | REFUSED_OR_CLIPPED_FINAL 19; WRONG_FACTS 3; ABRIDGED 1 | 19 |
| Qwen3.5-9B | solve | 32K | 120 | 14 (11.7%) | 120 | 19 | 15.8 [4.2, 30.8] | 84.2 [69.2, 95.8] | – | REFUSED_OR_CLIPPED_FINAL 13; SUMMARY_ONLY 3; WRONG_FACTS 2; NO_FINAL_ANSWER 1 | 13 |
| Qwen3.5-9B | solve | 64K | 120 | 7 (5.8%) | 120 | 20 | 16.7 [4.2, 31.7] | 83.3 [68.3, 95.8] | – | WRONG_FACTS 9; NO_FINAL_ANSWER 6; REFUSED_OR_CLIPPED_FINAL 2; ABRIDGED 2; SUMMARY_ONLY 1 | 6 |
| Qwen3.5-9B | simulate | 16K | 114 | 48 (42.1%) | 85 | 62 | 72.9 [56.3, 88.4] | 20.2 [8.8, 33.3] | 71.8 [54.9, 87.7] | REFUSED_OR_CLIPPED_FINAL 38; WRONG_FACTS 14; NEEDS_READING 10 | 38 |
| Qwen3.5-9B | simulate | 32K | 114 | 16 (14.0%) | 83 | 55 | 66.3 [50.0, 82.1] | 24.6 [13.2, 37.7] | 66.3 [50.0, 82.1] | WRONG_FACTS 29; NEEDS_READING 16; REFUSED_OR_CLIPPED_FINAL 10 | 10 |
| Qwen3.5-9B | simulate | 64K | 114 | 12 (10.5%) | 84 | 58 | 69.0 [52.1, 84.9] | 22.8 [10.5, 36.0] | 69.0 [52.1, 84.9] | WRONG_FACTS 32; NEEDS_READING 17; REFUSED_OR_CLIPPED_FINAL 9 | 9 |
| Qwen3.6-35B | solve | 16K | 120 | 17 (14.2%) | 109 | 22 | 20.2 [6.4, 35.8] | 75.0 [60.0, 88.3] | – | REFUSED_OR_CLIPPED_FINAL 16; WRONG_FACTS 2; WRONG_WRAPPER 2; ABRIDGED 1; SUMMARY_ONLY 1 | 16 |
| Qwen3.6-35B | solve | 32K | 120 | 2 (1.7%) | 105 | 15 | 14.3 [2.9, 28.6] | 78.3 [65.0, 90.0] | – | WRONG_FACTS 9; NO_FINAL_ANSWER 2; SUMMARY_ONLY 2; REFUSED_OR_CLIPPED_FINAL 1; WRONG_WRAPPER 1 | 2 |
| Qwen3.6-35B | solve | 64K | 120 | 1 (0.8%) | 108 | 12 | 11.1 [0.0, 23.7] | 83.3 [72.5, 92.5] | – | WRONG_FACTS 4; SUMMARY_ONLY 4; ABRIDGED 2; NO_FINAL_ANSWER 1; WRONG_WRAPPER 1 | 0 |
| Qwen3.6-35B | simulate | 16K | 114 | 48 (42.1%) | 107 | 69 | 64.5 [45.6, 82.1] | 33.3 [16.7, 51.8] | 60.7 [41.1, 79.8] | REFUSED_OR_CLIPPED_FINAL 53; WRONG_FACTS 8; NEEDS_READING 5; NUMERIC_OMITTED 3 | 53 |
| Qwen3.6-35B | simulate | 32K | 114 | 14 (12.3%) | 112 | 55 | 49.1 [33.6, 64.6] | 50.0 [34.2, 64.9] | 45.5 [29.8, 61.9] | REFUSED_OR_CLIPPED_FINAL 25; WRONG_FACTS 17; NEEDS_READING 8; NUMERIC_OMITTED 5 | 25 |
| Qwen3.6-35B | simulate | 64K | 114 | 7 (6.1%) | 112 | 55 | 49.1 [32.4, 66.1] | 50.0 [33.3, 66.7] | 46.4 [29.7, 63.7] | NEEDS_READING 22; WRONG_FACTS 13; REFUSED_OR_CLIPPED_FINAL 12; NUMERIC_OMITTED 5; ABRIDGED 3 | 23 |
<!-- END GENERATED: RQ3-CONTEXT-PILOT -->

## RQ3 simulate — layout-tolerant re-grade (post hoc) (added 2026-11-22; exploratory; in no tex yet)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** the header's "in no tex yet" is out of date. The table and its paragraph entered `paper/main.tex` with PR #143 (merged 2026-11-22). On 2026-11-25 they moved, word for word, to `paper/supplement_source.tex`.

How much of the simulate loss of RQ3 is the layout of the answer, on the full delivered
rerun (16K window, all 100 problems)? `tools/reanalysis/rq3_simulate_regrade.py` (rerun:
`python -m tools.reanalysis.rq3_simulate_regrade --numbers`) keeps every frozen grade and
adds, beside it, the reading of `rq3_context_pilot.line_reader_exact`: a trace written one
JSON object per line counts when it equals the answer key's trace exactly. How to read the
block:

- **The frozen column is the record.** It equals the RQ3 cells above (the script halts
  otherwise). The lenient column is post hoc and is quoted only beside the frozen one.
- **What it shows.** The frozen loss of 69.9 to 91.2% becomes 65.9 to 80.5% under the
  line reader: 92 of the 1,266 lost answers are right traces in a layout the frozen
  grader does not read (66 of them Gemma's, 21 the 35B's under the steered prompt). With
  the rows the October readers judged right removed as well (154 in all), it is 65.5 to
  75.5%.
- **What remains at 16K is mostly no room.** Of the 1,174 answers still lost, 843 are a
  final turn that was refused or clipped (99 of these sit on the six ISS-029 problems,
  where no answer could pass). 219 hold a full-length trace in which a step differs; in
  145 of those the facts alone differ and only by the tool's own predicates (a false one
  listed as true, or a true one left out). 95 hold no trace any reader finds, and 17 a
  trace of another length.
- **Do NOT quote** the lenient share without the frozen share; "the simulate loss is a
  formatting artefact" (the line reader moves it by 0 to 13 points); the 145 as "the
  share of conversion errors" of all lost answers (843 answers never got far enough to
  show whether they would convert); the October reading as a human reading (its two
  readers were model agents, with an adjudication); any of these figures for the main
  sweep or for the Claude runs.
- **Limits.** One window size (16K), thinking off, three models. The line reader reads one
  layout; 62 rows the October readers judged right are in other layouts (tables, another
  JSON schema) and stay lost under it. The classes are fixed rules, first match wins; they
  describe the answer and do not show its cause.

<!-- BEGIN GENERATED: RQ3-SIMULATE-REGRADE (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq3_simulate_regrade.py`. **Post hoc and exploratory; the frozen readout is the record and nothing here replaces it.** Delivered rerun, three open models, thinking off, simulate, all 100 problems. "Tool right" = the tool returned the right result (the rows of the frozen readout's E4 cell; the frozen column is recomputed with the frozen functions and equals the filed RQ3 cells, or the script halts). "Lenient" = the answer fails the frozen grader and also fails the line reader, which takes every line that is one JSON object as one step and requires the steps to equal the answer key's trace exactly: lenient about layout, as strict as the frozen grader about content. "Difference" is paired on the same trials. "After the October reading" also removes the rows that the two readers of October (model agents, with an adjudication; not people) judged right in content. Shares in percent with 95% domain-cluster bootstrap percentile intervals (10,000 resamples, seed 20261002).*

#### RQ3 simulate: frozen grade beside the layout-tolerant reading

| model | prompt | trials | tool right | lost, frozen (record) | frozen share | right under the line reader | lost, lenient | lenient share | difference (points) | share after the October reading |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | plain | 300 | 272 | 247 | 90.8 [85.4, 95.5] | 35 | 212 | 77.9 [67.5, 87.4] | -12.9 [-18.6, -7.7] | 193: 71.0 [58.2, 82.6] |
| Gemma-26B | steered | 300 | 272 | 248 | 91.2 [86.0, 95.8] | 31 | 217 | 79.8 [67.6, 90.3] | -11.4 [-18.8, -5.3] | 200: 73.5 [60.2, 85.5] |
| Qwen3.5-9B | plain | 300 | 204 | 152 | 74.5 [60.4, 87.7] | 0 | 152 | 74.5 [60.4, 87.7] | +0.0 [+0.0, +0.0] | 147: 72.1 [57.6, 85.9] |
| Qwen3.5-9B | steered | 300 | 261 | 212 | 81.2 [70.5, 90.4] | 2 | 210 | 80.5 [69.7, 89.8] | -0.8 [-1.9, +0.0] | 197: 75.5 [64.0, 86.0] |
| Qwen3.6-35B | plain | 300 | 282 | 197 | 69.9 [56.5, 82.4] | 3 | 194 | 68.8 [55.3, 81.4] | -1.1 [-2.2, +0.0] | 187: 66.3 [52.5, 79.3] |
| Qwen3.6-35B | steered | 300 | 287 | 210 | 73.2 [61.3, 84.2] | 21 | 189 | 65.9 [52.0, 79.1] | -7.3 [-10.9, -3.9] | 188: 65.5 [51.5, 78.9] |

#### What the answers still lost under the lenient reader are

One class per answer, first match wins: *no room left, or empty*; *the tool ran another plan than the answer key's*; *cut at the output cap*; *full-length trace, a step differs*; *trace of another length*; *no trace readable*; *other*. The first two come from the frozen category. "Full-length trace, a step differs" = some reader finds a trace with as many steps as the answer key and at least one step is not equal: an error of conversion or content.

| model | prompt | still lost | no room left, or empty | the tool ran another plan than the answer key's | cut at the output cap | full-length trace, a step differs | trace of another length | no trace readable | other | no room: of which the answer key is another plan's |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | plain | 212 | 148 (70%) | 0 (0%) | 0 (0%) | 38 (18%) | 5 (2%) | 21 (10%) | 0 (0%) | 18 |
| Gemma-26B | steered | 217 | 151 (70%) | 0 (0%) | 0 (0%) | 35 (16%) | 10 (5%) | 21 (10%) | 0 (0%) | 18 |
| Qwen3.5-9B | plain | 152 | 106 (70%) | 0 (0%) | 0 (0%) | 37 (24%) | 1 (1%) | 8 (5%) | 0 (0%) | 13 |
| Qwen3.5-9B | steered | 210 | 132 (63%) | 0 (0%) | 0 (0%) | 41 (20%) | 1 (0%) | 36 (17%) | 0 (0%) | 15 |
| Qwen3.6-35B | plain | 194 | 151 (78%) | 0 (0%) | 0 (0%) | 35 (18%) | 0 (0%) | 8 (4%) | 0 (0%) | 17 |
| Qwen3.6-35B | steered | 189 | 155 (82%) | 0 (0%) | 0 (0%) | 33 (17%) | 0 (0%) | 1 (1%) | 0 (0%) | 18 |

The last column counts answers on the six problems of ISS-029 (the plan in the prompt is not the answer key's plan, so the tool's own trace is not the answer key's). They are tool-right by the run-time grade, and a copy of the tool's own trace would not pass the delivered grade; all of them are in the no-room class.

#### Sensitivity: without the trials whose tool trace is not the answer key's

The same two shares with those trials left out of the base. "Left out" = tool-right trials in which the trace the tool returned is not the answer key's trace; "of which empty" = their final answer is empty, so the difference of plans changed no grade.

| model | prompt | left out | of which lost | of which empty | tool right | lost, frozen | frozen share | lost, lenient | lenient share |
|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | plain | 18 | 18 | 18 | 254 | 229 | 90.2 [84.6, 95.0] | 194 | 76.4 [66.0, 85.9] |
| Gemma-26B | steered | 18 | 18 | 18 | 254 | 230 | 90.6 [85.3, 95.3] | 199 | 78.3 [65.9, 89.2] |
| Qwen3.5-9B | plain | 13 | 13 | 13 | 191 | 139 | 72.8 [58.3, 86.4] | 139 | 72.8 [58.3, 86.4] |
| Qwen3.5-9B | steered | 15 | 15 | 15 | 246 | 197 | 80.1 [68.9, 89.5] | 195 | 79.3 [68.2, 88.9] |
| Qwen3.6-35B | plain | 17 | 17 | 17 | 265 | 180 | 67.9 [54.1, 80.7] | 177 | 66.8 [52.9, 79.6] |
| Qwen3.6-35B | steered | 18 | 18 | 18 | 269 | 192 | 71.4 [59.2, 82.5] | 171 | 63.6 [49.3, 76.9] |

#### Inside "full-length trace, a step differs"

"Differs in" = which parts of a step are not equal to the answer key (step numbers, action label, facts = the list of true predicates, numbers). "Conversion only" = facts alone differ, and every listed predicate the answer key does not hold is one the tool's own map holds as false (the tool returns every predicate with true or false; the answer must list the true ones). "Shifted" = every state is right but sits one step early or late.

| model | prompt | answers | differs in (count) | conversion only | facts only: kind (count) | numbers only: kind (count) | shifted by one step |
|---|---|---|---|---|---|---|---|
| Gemma-26B | plain | 38 | numbers 18; facts 17; facts + numbers 2; a fact listed twice 1 | 13 | false listed as true 9; false listed as true, and true omitted 2; lists a predicate the tool's map does not hold 4; true omitted 2 | a number wrong 5; numbers left out 13 | 0 |
| Gemma-26B | steered | 35 | facts 21; numbers 11; facts + numbers 3 | 14 | false listed as true 8; false listed as true, and true omitted 2; lists a predicate the tool's map does not hold 7; true omitted 4 | numbers left out 11 | 0 |
| Qwen3.5-9B | plain | 37 | facts 37 | 34 | false listed as true 13; false listed as true, and true omitted 15; lists a predicate the tool's map does not hold 3; true omitted 6 | – | 0 |
| Qwen3.5-9B | steered | 41 | facts 36; facts + numbers 3; a fact listed twice 1; numbers 1 | 33 | false listed as true 8; false listed as true, and true omitted 18; lists a predicate the tool's map does not hold 3; true omitted 7 | numbers left out 1 | 0 |
| Qwen3.6-35B | plain | 35 | facts 25; numbers 10 | 25 | false listed as true 2; false listed as true, and true omitted 9; true omitted 14 | a number wrong 1; numbers left out 9 | 0 |
| Qwen3.6-35B | steered | 33 | facts 26; numbers 7 | 26 | false listed as true 5; false listed as true, and true omitted 5; true omitted 16 | numbers left out 7 | 0 |

#### Check against the October reading (simulate rows the frozen rules could not decide)

244 rows. Readers' verdict on the content against the line reader's verdict:

| readers: content right? | line reader: right | line reader: not right |
|---|---|---|
| yes | 92 | 62 |
| no | 0 | 90 |
| unclear | 0 | 0 |

Rows the readers judged right that the line reader does not read, by the readers' category: WRONG_WRAPPER 56; ABRIDGED 4; NUMERIC_OMITTED 2.
<!-- END GENERATED: RQ3-SIMULATE-REGRADE -->

## JSON constraint pilot — unaided answers under a constraint that takes effect (added 2026-11-23; post hoc pilot; in tex, Limitations and Technical Appendix)

What does the unaided arm produce when the JSON-schema constraint really binds? The D1d
probe of 2026-10-27 ran the same 480 unaided trials of Qwen3.5-9B twice in one window
(thinking off, the first problem of each domain, three wordings): once as the rerun sent
them, once with the schema in the request field that binds on vLLM 0.20.2
(`structured_outputs`). `tools/reanalysis/json_constraint_pilot.py` (rerun:
`python -m tools.reanalysis.json_constraint_pilot --numbers`) pairs the two cells on the
trial key and grades every row with the frozen delivered grader. Data:
`results/d1-smokes/slurm_vllm_Qwen3_5_9B_off_no-tools{,-jsonbound}_d1d-probe` (laptop
only, gitignored; harness branch `harness/d1a-new-families`). How to read the block:

- **What it shows.** The constraint takes effect (478 of 480 answers begin with `{`,
  against 0 of 480) and it does not raise the unaided score. Solve falls from 25.0% to
  5.0% (-20.0 points [-31.7, -10.0]; 12 trials lost, none gained). validate_plan falls from
  83.3% to 57.5% (-25.8 [-39.2, -13.3]), all of it on valid plans (75.0% to 25.0%; broken
  plans 91.7% to 90.0%). On validate_domain, validate_problem and simulate the interval of
  the difference includes zero (+6.7, -5.0, +3.3).
- **What goes with the falls (described, not shown to be the cause).** The schema puts
  the verdict before the reason, and the plan with no field for reasoning, so a
  constrained answer commits before it can write anything else; thinking is off. Solve
  answers are about half as long (2,159 against 4,078 tokens on average). On the
  validation tasks the system prompt still asks for a closing `VERDICT:` line, so in the
  constrained cell the prompt asks for one format and the decoder forces another.
- **The verdict-field column is post hoc.** 14 constrained validate_plan answers stop at
  the output cap inside their reason, so the frozen grader finds no verdict although one
  is written at the start. Reading that field changes validate_plan by one trial (57.5%
  to 58.3%) and leaves the valid-plan figure at 25.0%. It moves validate_problem from
  -5.0 to 0.0 and validate_domain from +6.7 to +9.2 [+2.5, +16.7]. Quote it only beside
  the frozen figure.
- **The prompt-only cell behaves like the rerun.** On the same trial keys the rerun's
  frozen grade is within 3 points of it on four tasks and 6.7 points above it on solve
  (31.7% against 25.0%, 60 trials; intervals overlap). Separate jobs weeks apart.
- **The pilot does not test the prompt.** On solve and simulate the unaided system
  prompt points to "the JSON schema provided by the format constraint" in both cells; the
  model receives that schema in the constrained cell only. So the pilot cannot separate
  the pointer from the constraint, and what the pointer did to the unaided solve and
  simulate answers of the main sweep and of the rerun is unmeasured. The validation
  prompts never mention a schema.
- **Do NOT quote** the pilot as evidence that the missing schema did not hold the unaided
  scores down;
  "a working constraint would not have helped" as a general result (one
  model, 60 to 120 trials per task, the first problem of each domain only); "the constraint lowers unaided
  performance" for Gemma-26B or Qwen3.6-35B (never run with it); the schema order as the
  proven cause of the validate_plan fall; these figures as a correction to any unaided
  cell of the main sweep or of the rerun (a constrained cell is a different condition, and
  it is never pooled with or swapped for Part C); the run-time grades of
  `reference/d1_smokes_20261027.md` (solve 0.10 / 0.05, simulate 0.05 / 0.12) beside
  these, since those come from the strict run-time grader.
- **Limits.** One model; the first problem of each of 20 domains; three wordings; one run of each cell; not
  registered; intervals not adjusted for the five tasks. Two constrained validate_plan
  answers escaped the constraint (both begin "VERDICT: VALID" and stop at the output cap).
  One constrained answer was cut by storage at 65,536 characters; it also stopped at the
  output cap and is graded on what is stored. 62 solve plans were validated live on the
  laptop.

<!-- BEGIN GENERATED: JSON-CONSTRAINT-PILOT (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/json_constraint_pilot.py`. Post hoc pilot, descriptive. Qwen3.5-9B, unaided, thinking off, the first problem of each domain, three wordings; the D1d probe of 2026-10-27, both cells run in one window (jobs 23630577 and 23630578). "Prompt only" = the request as the rerun sent it (the JSON schema field is dropped by the server). "Constraint" = the same request with the schema sent in the field that binds. The two cells are paired on the trial key (480 trials) and every row is graded by the frozen delivered grader. "Difference" = constraint minus prompt only, in points. Intervals are 95% domain-cluster bootstrap, not adjusted for the five tasks. "Verdict field read" is post hoc: a validation answer in which the frozen grader finds no verdict is read from its leading `"verdict"` field when it has one (a constrained answer that stops at the output cap inside its reason). "Rerun, same trials" = the frozen grade of the delivered rerun's unaided cell on the same trial keys. One model, the first problem of each of 20 domains, nothing registered. Answers cut by storage (all stopped at the output cap; graded on the stored 65,536 characters): prompt only 0, constraint 1. Solve plans validated live for this table: 62.*

#### JSON constraint pilot: delivered right, prompt only against a constraint that takes effect

| task | trials | answers that begin with `{` (prompt only / constraint) | delivered right, prompt only | delivered right, constraint | difference (points) | trials lost / gained | rerun, same trials |
|---|---|---|---|---|---|---|---|
| solve | 60 | 0 / 60 | 25.0 [13.3, 38.3] | 5.0 [0.0, 15.0] | -20.0 [-31.7, -10.0] | 12 / 0 | 31.7 [20.0, 43.3] (n=60) |
| validate_domain | 120 | 0 / 120 | 50.8 [45.0, 58.3] | 57.5 [49.2, 66.7] | +6.7 [-0.8, +14.2] | 8 / 16 | 53.3 [49.2, 59.2] (n=120) |
| validate_problem | 120 | 0 / 120 | 56.7 [48.3, 65.0] | 51.7 [41.7, 61.7] | -5.0 [-13.3, +2.5] | 15 / 9 | 55.0 [46.7, 64.2] (n=120) |
| validate_plan | 120 | 0 / 118 | 83.3 [75.8, 90.0] | 57.5 [46.7, 68.3] | -25.8 [-39.2, -13.3] | 36 / 5 | 85.8 [77.5, 93.3] (n=120) |
| validate_plan, valid plans | 60 | 0 / 59 | 75.0 [58.3, 90.0] | 25.0 [8.3, 43.3] | -50.0 [-68.3, -30.0] | 31 / 1 | 76.7 [60.0, 91.7] (n=60) |
| validate_plan, broken plans | 60 | 0 / 59 | 91.7 [85.0, 96.7] | 90.0 [78.3, 98.3] | -1.7 [-15.0, +10.0] | 5 / 4 | 95.0 [86.7, 100.0] (n=60) |
| simulate | 60 | 0 / 60 | 8.3 [1.7, 16.7] | 11.7 [3.3, 21.7] | +3.3 [-5.0, +11.7] | 3 / 5 | 10.0 [1.7, 20.0] (n=60) |

#### JSON constraint pilot: why answers fail, and their length

| task | cell | trials | stopped at the output cap | mean answer tokens | frozen grade reasons |
|---|---|---|---|---|---|
| solve | prompt only | 60 | 16 | 4078 | plan_invalid 35; plan_valid 15; no_plan_extracted 10 |
| solve | constraint | 60 | 15 | 2159 | plan_invalid 42; no_plan_extracted 15; plan_valid 3 |
| validate_domain | prompt only | 120 | 13 | 1668 | verdict_stated_ok 61; verdict_stated_wrong 46; no_verdict_stated 13 |
| validate_domain | constraint | 120 | 8 | 640 | verdict_stated_ok 69; verdict_stated_wrong 44; no_verdict_stated 7 |
| validate_problem | prompt only | 120 | 7 | 961 | verdict_stated_ok 68; verdict_stated_wrong 47; no_verdict_stated 5 |
| validate_problem | constraint | 120 | 8 | 567 | verdict_stated_ok 62; verdict_stated_wrong 50; no_verdict_stated 8 |
| validate_plan | prompt only | 120 | 1 | 1421 | verdict_stated_ok 100; verdict_stated_wrong 19; no_verdict_stated 1 |
| validate_plan | constraint | 120 | 18 | 1270 | verdict_stated_ok 69; verdict_stated_wrong 37; no_verdict_stated 14 |
| validate_plan, valid plans | prompt only | 60 | 1 | 1695 | verdict_stated_ok 45; verdict_stated_wrong 14; no_verdict_stated 1 |
| validate_plan, valid plans | constraint | 60 | 15 | 1865 | verdict_stated_wrong 32; verdict_stated_ok 15; no_verdict_stated 13 |
| validate_plan, broken plans | prompt only | 60 | 0 | 1146 | verdict_stated_ok 55; verdict_stated_wrong 5 |
| validate_plan, broken plans | constraint | 60 | 3 | 676 | verdict_stated_ok 54; verdict_stated_wrong 5; no_verdict_stated 1 |
| simulate | prompt only | 60 | 21 | 3064 | trajectory_mismatch 35; format_parse_fail 20; trajectory_ok 5 |
| simulate | constraint | 60 | 13 | 3108 | trajectory_mismatch 40; format_parse_fail 13; trajectory_ok 7 |

#### JSON constraint pilot: validation tasks with the verdict field read (post hoc)

| task | trials | prompt only | constraint, frozen grade | constraint, verdict field read | difference with the verdict field read (points) |
|---|---|---|---|---|---|
| validate_domain | 120 | 50.8 [45.0, 58.3] | 57.5 [49.2, 66.7] | 60.0 [53.3, 68.3] | +9.2 [+2.5, +16.7] |
| validate_problem | 120 | 56.7 [48.3, 65.0] | 51.7 [41.7, 61.7] | 56.7 [47.5, 65.8] | +0.0 [-6.7, +6.7] |
| validate_plan | 120 | 83.3 [75.8, 90.0] | 57.5 [46.7, 68.3] | 58.3 [48.3, 68.3] | -25.0 [-37.5, -12.5] |
| validate_plan, valid plans | 60 | 75.0 [58.3, 90.0] | 25.0 [8.3, 43.3] | 25.0 [8.3, 43.3] | -50.0 [-68.3, -30.0] |
| validate_plan, broken plans | 60 | 91.7 [85.0, 96.7] | 90.0 [78.3, 98.3] | 91.7 [80.0, 100.0] | +0.0 [-13.3, +10.0] |

#### JSON constraint pilot: how each solve and simulate trial moved (prompt only -> constraint)

| task | frozen grade reason, prompt only -> constraint | trials |
|---|---|---|
| solve | plan_invalid -> plan_invalid | 24 |
| solve | plan_valid -> plan_invalid | 12 |
| solve | plan_invalid -> no_plan_extracted | 11 |
| solve | no_plan_extracted -> plan_invalid | 6 |
| solve | no_plan_extracted -> no_plan_extracted | 4 |
| solve | plan_valid -> plan_valid | 3 |
| simulate | trajectory_mismatch -> trajectory_mismatch | 29 |
| simulate | format_parse_fail -> format_parse_fail | 12 |
| simulate | format_parse_fail -> trajectory_mismatch | 8 |
| simulate | trajectory_mismatch -> trajectory_ok | 5 |
| simulate | trajectory_ok -> trajectory_mismatch | 3 |
| simulate | trajectory_ok -> trajectory_ok | 2 |
| simulate | trajectory_mismatch -> format_parse_fail | 1 |
<!-- END GENERATED: JSON-CONSTRAINT-PILOT -->

## RQ1 solve and simulate — layout-tolerant re-grade of both arms (added 2026-11-23; post hoc, exploratory; in tex, RQ1 "The unaided plans, graded a second time" and Table rq1-regrade)

Does the frozen grader read the plan the model delivered? On solve it reads JSON only
when the whole answer is the JSON object, and otherwise collects every action-shaped
line of the answer. Most unaided solve answers of the rerun reason first and then give
the plan as JSON in a code block, the layout the unaided system prompt asks for when it
points to a schema the model never received. `tools/reanalysis/rq1_layout_regrade.py`
(rerun: `.venv/bin/python -m tools.reanalysis.rq1_layout_regrade --numbers`) keeps every
frozen grade and adds one reading beside it, with the same reader on the unaided arm and
on both tool arms. A second agent reviewed the code and read answers in full before
filing (model reader, not a person; its findings are in the limits below). How to read
the block:

- **The frozen figure stays the record.** Every figure in the "layout-tolerant" columns
  is post hoc and is quoted only beside its frozen figure.
- **Unaided solve about doubles for two models.** Frozen 21.3 / 24.3 / 25.3% (Gemma-26B /
  Qwen3.5-9B / Qwen3.6-35B); with the plan of the last code block read, 48.0 / 38.3 /
  48.0%. The tool arms move by 0.0 to 3.3 points.
- **The tools still win on solve, by less.** Tools (plain prompt) minus no tools, paired:
  frozen +71.0 / +64.3 / +51.7 points; layout-tolerant +44.3 / +53.7 / +30.3. Every
  interval excludes zero under both readings.
- **Simulate.** The line reader of the RQ3 re-grade raises Gemma-26B in every arm by 10
  to 12 points (unaided 24.0 to 36.3%; plain tool arm 8.3 to 20.0%), so its contrast does
  not move (-15.7 frozen, -16.3 layout-tolerant). The two Qwen contrasts stay within 3
  points of the frozen ones, and each changes sides of zero at the edge of its interval:
  Qwen3.5-9B +8.0 [-0.3, +17.0] to +11.0 [+2.7, +20.3]; Qwen3.6-35B +10.7 [+2.0, +19.0]
  to +8.0 [-0.3, +16.3].
- **Why answers turn right.** On unaided solve the frozen grader read no plan at all in
  95 of the 201 answers that turn right, and in the other 106 it graded action-shaped
  lines collected from the reasoning. In the tool arms the 20 answers that turn right
  were all read as lines with something added after the plan.
- **Case folded** is the same reading with every deciding plan sent in lower case, which
  is what a case-insensitive validator returns (ISS-027): unaided solve 48.7 / 40.0 /
  51.7%.
- **Do NOT quote** a layout-tolerant figure without its frozen figure; "the unaided
  models solve 38 to 48%" as the paper's baseline (it is a second reading, added after
  the data were seen); "the wrong system prompt lowered the baseline by N points" (the
  re-grade measures what the grader did not read in the answers we have; what the models
  would have written under a corrected prompt is unmeasured); these figures for the main
  sweep (500-character answers) or for the Claude runs (not re-read here; their unaided
  solve answers were requested through the provider's structured-output setting).
- **The layout-tolerant solve figure is a lower bound.** The reader rescues a plan only
  when it is in a code block. A final plan written as a list in prose, below earlier
  action-shaped lines, is still graded on all those lines together. The review's own
  count (a heuristic, not filed): at least 11 more finished unaided answers end with
  such a list that validates, 9 of them Qwen3.6-35B (about 3 points for that model).
- **The 11 unaided answers that turn wrong** (frozen right, block wrong; 1 / 5 / 5),
  read in full by the review: in 6 the block is the same plan as the prose list, written
  with capitals, and passes when case is folded; in 4 the model's final JSON differs
  from a correct list it wrote just above, so the frozen grade had credited a plan the
  model did not deliver in the end; 1 is debatable (Gemma-26B, pogo_stick p02, wording
  12: the answer corrects a step in prose and then repeats the uncorrected JSON).
- **What the review's reading found.** Of 41 unaided answers read in full (all 11 above
  and 30 sampled from the 201 that turn right, 10 per model), the last block is the
  model's final plan in 40; the one debatable case is the one above. All 20 tool-arm
  answers that turn right have the final plan in the block; in 15 the frozen reader had
  added goal-recap bullets to the plan (all Qwen3.5-9B).
- **Case.** A block of action lines is lower-cased, as the frozen line readers do. A
  JSON block keeps the model's capitals, as the frozen JSON reader does. So the main
  column still charges JSON answers for capitals under validator 0.1.5; only the "case
  folded" column treats the two alike.
- **Limits.** One rule, fixed after the layouts were seen. A fence left open is not a
  block, so in an answer cut at the output cap the last closed block is read: 23
  unaided answers are read this way and 2 of them turn right (Gemma-26B sailing p01
  wording 11; Qwen3.5-9B depots p05 wording 11), each a complete plan followed by an
  unfinished re-check. Thinking off, three models, the delivered rerun only.
- **Range over the five models for the paper's sentences: 22.0 to 48.0%** under the
  second reading (frozen: 21.3 to 29.0%). The low end is Claude Haiku 4.5 (22.0%), the
  high end Gemma-26B and Qwen3.6-35B (48.0%). The Claude rates are their filed ones: no
  unaided Claude solve answer holds a plan in a code block (0 of 200, checked with
  `block_plan` on the rows of `rq1_metrics.load_frontier`, 2026-11-23). In the Claude
  tool arm 54 of 200 answers end with a block of action lines; all 54 are already right.
- **In the paper (Omer: yes, 2026-11-23).** The frozen range "21 to 29%" stays in the
  abstract, the introduction, the discussion, the related-work paragraph and the
  conclusion, each with "22 to 48%" beside it; RQ1 has the paragraph and Table
  rq1-regrade (rows from `out/tex/rq1_layout_regrade.tex`); Limitations points to the
  table. The paper calls the frozen grade "registered" and this reading "the second
  reading". The simulate sentence there ("at most 3.0 points") is the E2 table below:
  0.7, 3.0 and 2.7 points.

<!-- BEGIN GENERATED: RQ1-LAYOUT-REGRADE (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq1_layout_regrade.py`. **Post hoc and exploratory; the frozen readout is the record and nothing here replaces it.** Delivered rerun, three open models, thinking off, solve and simulate, all 100 problems, 300 trials per cell. "Frozen" = the frozen delivered grade, recomputed with the frozen functions (it equals the filed readout or the script halts). "Layout-tolerant" = on solve, the plan in the last code block of the answer when that block holds a plan (a JSON list of actions, an object with a `plan` list, or action lines only) replaces the frozen reading, whichever way that moves the grade; on simulate, a trace written one JSON object per line also counts when it equals the answer key. The same reader on every arm. "Difference" = layout-tolerant minus frozen on the same trials, in points. "Case folded" = layout-tolerant with every deciding plan sent to the validator in lower case (ISS-027). Intervals are 95% domain-cluster bootstrap. Validator: pddl-pyvalidator 0.1.5 in process through the plugin server at sibling commit `e428f17`; it returned the stored verdict for all 740 plans of the frozen grade before any new plan was read; answers whose block plan had no stored verdict: 331 (312 distinct plans). "Stopped at the output cap" counts, among the answers the tolerant reader decides, those cut at the cap after their last closed block, and how many of them turn right.*

#### RQ1 layout re-grade: delivered right, frozen beside the layout-tolerant reading

| model | task | arm | trials | frozen (record) | layout-tolerant | difference (points) | wrong to right / right to wrong | case folded | answers the tolerant reader decides | of those, stopped at the output cap (turn right) |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemma-26B | solve | no tools | 300 | 64 · 21.3 [13.0, 30.3] | 144 · 48.0 [32.3, 63.3] | +26.7 [+17.0, +36.7] | 81 / 1 | 146 · 48.7 [33.3, 63.7] | JSON plan in the last block 260 | 10 (1) |
| Gemma-26B | solve | tools, plain | 300 | 277 · 92.3 [87.3, 97.0] | 277 · 92.3 [87.3, 97.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 277 · 92.3 [87.3, 97.0] | action lines in the last block 37 | 0 (0) |
| Gemma-26B | solve | tools, steered | 300 | 286 · 95.3 [91.3, 98.7] | 286 · 95.3 [91.3, 98.7] | +0.0 [+0.0, +0.0] | 0 / 0 | 286 · 95.3 [91.3, 98.7] | action lines in the last block 85 | 0 (0) |
| Gemma-26B | simulate | no tools | 300 | 72 · 24.0 [13.7, 34.7] | 109 · 36.3 [21.3, 52.0] | +12.3 [+7.3, +17.3] | 37 / 0 | – | one JSON object per line 37 | 0 (0) |
| Gemma-26B | simulate | tools, plain | 300 | 25 · 8.3 [4.0, 13.3] | 60 · 20.0 [11.3, 29.7] | +11.7 [+7.0, +16.7] | 35 / 0 | – | one JSON object per line 35 | 0 (0) |
| Gemma-26B | simulate | tools, steered | 300 | 25 · 8.3 [4.3, 13.0] | 56 · 18.7 [9.0, 30.0] | +10.3 [+4.7, +17.0] | 31 / 0 | – | one JSON object per line 31 | 0 (0) |
| Qwen3.5-9B | solve | no tools | 300 | 73 · 24.3 [16.3, 32.3] | 115 · 38.3 [26.3, 50.3] | +14.0 [+8.7, +19.0] | 47 / 5 | 120 · 40.0 [28.7, 51.3] | JSON plan in the last block 198; action lines in the last block 27 | 13 (1) |
| Qwen3.5-9B | solve | tools, plain | 300 | 266 · 88.7 [82.0, 94.7] | 276 · 92.0 [85.3, 97.7] | +3.3 [+0.7, +6.3] | 10 / 0 | 276 · 92.0 [85.3, 97.7] | action lines in the last block 235 | 0 (0) |
| Qwen3.5-9B | solve | tools, steered | 300 | 267 · 89.0 [82.7, 94.3] | 272 · 90.7 [84.3, 96.3] | +1.7 [+0.0, +3.7] | 5 / 0 | 272 · 90.7 [84.3, 96.3] | action lines in the last block 216 | 0 (0) |
| Qwen3.5-9B | simulate | no tools | 300 | 28 · 9.3 [4.0, 16.0] | 28 · 9.3 [4.0, 16.0] | +0.0 [+0.0, +0.0] | 0 / 0 | – | – | 0 (0) |
| Qwen3.5-9B | simulate | tools, plain | 300 | 52 · 17.3 [8.0, 27.7] | 61 · 20.3 [10.3, 31.3] | +3.0 [+1.3, +5.0] | 9 / 0 | – | one JSON object per line 9 | 0 (0) |
| Qwen3.5-9B | simulate | tools, steered | 300 | 49 · 16.3 [8.0, 26.0] | 51 · 17.0 [8.7, 26.7] | +0.7 [+0.0, +1.7] | 2 / 0 | – | one JSON object per line 2 | 0 (0) |
| Qwen3.6-35B | solve | no tools | 300 | 76 · 25.3 [16.3, 35.7] | 144 · 48.0 [36.3, 60.0] | +22.7 [+14.0, +31.0] | 73 / 5 | 155 · 51.7 [41.0, 62.3] | JSON plan in the last block 204; action lines in the last block 14 | 0 (0) |
| Qwen3.6-35B | solve | tools, plain | 300 | 231 · 77.0 [69.7, 83.7] | 235 · 78.3 [71.3, 84.7] | +1.3 [+0.3, +2.7] | 4 / 0 | 235 · 78.3 [71.3, 84.7] | action lines in the last block 223 | 3 (0) |
| Qwen3.6-35B | solve | tools, steered | 300 | 262 · 87.3 [81.7, 92.3] | 263 · 87.7 [82.0, 92.7] | +0.3 [+0.0, +1.0] | 1 / 0 | 263 · 87.7 [82.0, 92.7] | JSON plan in the last block 1; action lines in the last block 223 | 2 (0) |
| Qwen3.6-35B | simulate | no tools | 300 | 53 · 17.7 [10.3, 25.7] | 64 · 21.3 [12.3, 32.0] | +3.7 [+1.0, +7.3] | 11 / 0 | – | one JSON object per line 11 | 0 (0) |
| Qwen3.6-35B | simulate | tools, plain | 300 | 85 · 28.3 [16.3, 41.3] | 88 · 29.3 [17.3, 42.3] | +1.0 [+0.0, +2.0] | 3 / 0 | – | one JSON object per line 3 | 0 (0) |
| Qwen3.6-35B | simulate | tools, steered | 300 | 77 · 25.7 [15.0, 37.0] | 98 · 32.7 [20.0, 46.0] | +7.0 [+3.7, +10.3] | 21 / 0 | – | one JSON object per line 21 | 0 (0) |

#### RQ1 layout re-grade: tools (plain prompt) minus no tools, paired on the trial key (the readout's E2)

| model | task | pairs | frozen (equals the filed E2) | layout-tolerant | layout-tolerant, case folded |
|---|---|---|---|---|---|
| Gemma-26B | solve | 300 | +71.0 [+62.0, +79.7] | +44.3 [+30.0, +58.7] | +43.7 [+30.0, +57.7] |
| Gemma-26B | simulate | 300 | -15.7 [-24.7, -6.7] | -16.3 [-28.7, -4.3] | – |
| Qwen3.5-9B | solve | 300 | +64.3 [+54.0, +74.7] | +53.7 [+39.0, +68.7] | +52.0 [+37.7, +66.3] |
| Qwen3.5-9B | simulate | 300 | +8.0 [-0.3, +17.0] | +11.0 [+2.7, +20.3] | – |
| Qwen3.6-35B | solve | 300 | +51.7 [+42.3, +60.0] | +30.3 [+19.3, +41.3] | +26.7 [+17.0, +36.3] |
| Qwen3.6-35B | simulate | 300 | +10.7 [+2.0, +19.0] | +8.0 [-0.3, +16.3] | – |

#### RQ1 layout re-grade: the frozen grade of the answers the tolerant reading turns right

| model | task | arm | turned right | their frozen reason (how the frozen grader read the plan) |
|---|---|---|---|---|
| Gemma-26B | solve | no tools | 81 | no_plan_extracted (no plan read) 46; plan_invalid (tolerant_lines) 32; plan_invalid (strict_lines) 3 |
| Gemma-26B | simulate | no tools | 37 | format_parse_fail 37 |
| Gemma-26B | simulate | tools, plain | 35 | format_parse_fail 35 |
| Gemma-26B | simulate | tools, steered | 31 | format_parse_fail 31 |
| Qwen3.5-9B | solve | no tools | 47 | no_plan_extracted (no plan read) 24; plan_invalid (tolerant_lines) 22; plan_invalid (strict_lines) 1 |
| Qwen3.5-9B | solve | tools, plain | 10 | plan_invalid (strict_lines) 10 |
| Qwen3.5-9B | solve | tools, steered | 5 | plan_invalid (strict_lines) 5 |
| Qwen3.5-9B | simulate | tools, plain | 9 | format_parse_fail 9 |
| Qwen3.5-9B | simulate | tools, steered | 2 | format_parse_fail 2 |
| Qwen3.6-35B | solve | no tools | 73 | plan_invalid (tolerant_lines) 47; no_plan_extracted (no plan read) 25; plan_invalid (strict_lines) 1 |
| Qwen3.6-35B | solve | tools, plain | 4 | plan_invalid (strict_lines) 4 |
| Qwen3.6-35B | solve | tools, steered | 1 | plan_invalid (strict_lines) 1 |
| Qwen3.6-35B | simulate | no tools | 11 | format_parse_fail 11 |
| Qwen3.6-35B | simulate | tools, plain | 3 | format_parse_fail 3 |
| Qwen3.6-35B | simulate | tools, steered | 21 | format_parse_fail 21 |
<!-- END GENERATED: RQ1-LAYOUT-REGRADE -->

## Corrected-prompt control — the no-tools arm on solve and simulate under three system texts (added 2026-11-24; registered, `reference/control_prompt_fix_prereg.md`; in tex (PR #150, merged 2026-11-25, on Overleaf): abstract, Introduction, RQ1 "The unaided baseline on solve and simulate", "The tools against the corrected baseline" and Table rq1-control, Discussion, Limitations, Conclusion, Technical Appendix Tables control-cells and control-contrasts)

Provenance: `tools/reanalysis/control_prompt_fix.py` at package hash `825dab63…`, on
`results/control-promptfix/` (job 24445482, 2026-11-23 to 2026-11-24). Readout:
`reference/control_prompt_fix_readout.md`. A new condition: never pooled with Part C,
the main sweep or the smoke.

- **Quote this for the unaided baseline on solve and simulate (Omer, 2026-11-23):**
  cell B (answer format stated), **second reading**, and the tool arm beside it (Part A
  of the rerun) under the second reading too. The frozen grade is the registered record
  and goes in the appendix table.
- **Do NOT quote** a cell O or Part C figure as the unaided baseline on these two tasks:
  their system text pointed at a schema that was not there.
- **Do NOT quote** the "mended JSON" count of the tripwire audit (25 of 47) as a rate;
  it is an audit note for Gemma-26B's cell B on simulate.
- One tripwire fired and was audited (Gemma-26B, cell B, simulate, 52 unread final
  answers); the audit is at the top of the generated block.

<!-- BEGIN GENERATED: CONTROL-PROMPT-FIX (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/control_prompt_fix.py` (live mode, package hash `825dab6313ef...`). The registered analysis of `development/reference/control_prompt_fix_prereg.md`. Three models, thinking off, no tools, solve and simulate. Cell O sends the registered system text of Part C, cell A the same text with the reference to the schema removed, cell B the answer format stated; nothing else differs. Dates: the control 2026-11-23 to 2026-11-24 (job 24445482); Part A of the rerun 2026-10-03 to 2026-10-09. "Frozen grade" is the registered measure (the frozen delivered grader of the rerun). "Second reading" is the layout-tolerant reading of the filed re-grade: on solve the plan in the last code block decides when that block holds a plan; on simulate a trace written one JSON object per line also counts when it equals the answer key. Intervals are 95% domain-cluster bootstrap. n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings. Solve plans checked against the stored verdicts before any new plan was validated: 712; plans validated in all: 2826.*

**Tripwires that fired and were audited:** T4:gemma4_26b-a4b:B:simulate: cell B of gemma4_26b-a4b, simulate: 52 unread final answers of 300 (more than 5%) (audit: Audited 2026-11-24 by reading the shape of all 52 answers (scripts in development/reference/control_prompt_fix_t4_audit/). Every one of the 52 follows the layout cell B asks for: reasoning, then one fenced json block that ends the answer. None is a final answer left in a place the readers do not look; both readers look in that block. 47 of the 52 blocks are not valid JSON as the model wrote them: the brackets do not balance (36 lack one closing brace, usually at the end of the last step; 11 have one or more closing braces too many). The other 5 are valid JSON, all in the sailing domain, and give each numeric fluent as a nested object ({"x": {"b0": 4}}) where the grader's trace form has one flat key per fluent; the frozen normaliser does not accept that form. So the count does not show a reader that skips a final answer; it shows a model that, asked for one JSON object, writes it with a syntax slip. The frozen grade and the second reading both count these answers as wrong, and the tool arm is graded by the same parser. Descriptive, audit only, not a registered reading and not to be quoted as a rate: when the bracket slips are mended at the point where the JSON parser stops, 25 of the 47 traces equal the oracle, 13 differ from it, 8 still do not parse and 1 is not a trace the grader accepts. Cell B's simulate rate for Gemma is therefore lower by up to about 8 points (25 of 300) for a syntax slip and not for the content of the trace. Released so that the readout can be written; the readout states this next to Gemma's cell B simulate figures. Whether the paper says anything about it is Omer's decision.)

#### Control prompt fix: delivered right per cell, both readings

Reading: frozen grade and second reading side by side; case folded is descriptive (no registered reading uses it). Cell B is the no-tools baseline the paper reports on these two tasks; cell O is the anchor of C1 to C3 (section 6). n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings. Part C is left out of this table for Gemma-26B solve, Qwen3.6-35B simulate, Qwen3.6-35B solve, where R3 says the setup moved.

| model | task | cell | trials | frozen grade | second reading | case folded (descriptive) |
|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | O (registered text) | 300 | 73/300, 24.3 [16.0, 33.0] | 118/300, 39.3 [28.0, 51.0] | 129/300, 43.0 [31.7, 54.0] |
| Qwen3.5-9B | solve | A (schema reference removed) | 300 | 117/300, 39.0 [27.3, 50.7] | 139/300, 46.3 [35.3, 57.0] | 139/300, 46.3 [35.3, 57.0] |
| Qwen3.5-9B | solve | B (answer format stated) | 300 | 99/300, 33.0 [23.0, 43.0] | 128/300, 42.7 [31.7, 53.7] | 128/300, 42.7 [31.7, 53.7] |
| Qwen3.5-9B | solve | Part C | 300 | 73/300, 24.3 [16.3, 32.3] | 115/300, 38.3 [26.3, 50.3] | 120/300, 40.0 [28.7, 51.3] |
| Qwen3.5-9B | solve | Part A | 300 | 266/300, 88.7 [82.0, 94.7] | 276/300, 92.0 [85.3, 97.7] | 276/300, 92.0 [85.3, 97.7] |
| Qwen3.5-9B | simulate | O (registered text) | 300 | 23/300, 7.7 [3.0, 13.0] | 23/300, 7.7 [3.0, 13.0] | – |
| Qwen3.5-9B | simulate | A (schema reference removed) | 300 | 61/300, 20.3 [11.3, 30.3] | 61/300, 20.3 [11.3, 30.3] | – |
| Qwen3.5-9B | simulate | B (answer format stated) | 300 | 38/300, 12.7 [6.0, 20.7] | 38/300, 12.7 [6.0, 20.7] | – |
| Qwen3.5-9B | simulate | Part C | 300 | 28/300, 9.3 [4.0, 16.0] | 28/300, 9.3 [4.0, 16.0] | – |
| Qwen3.5-9B | simulate | Part A | 300 | 52/300, 17.3 [8.0, 27.7] | 61/300, 20.3 [10.3, 31.3] | – |
| Gemma-26B | solve | O (registered text) | 300 | 68/300, 22.7 [13.7, 32.3] | 156/300, 52.0 [37.0, 66.7] | 162/300, 54.0 [40.0, 67.7] |
| Gemma-26B | solve | A (schema reference removed) | 300 | 138/300, 46.0 [31.7, 60.7] | 138/300, 46.0 [31.7, 60.7] | 138/300, 46.0 [31.7, 60.7] |
| Gemma-26B | solve | B (answer format stated) | 300 | 113/300, 37.7 [26.0, 49.7] | 162/300, 54.0 [38.3, 69.7] | 162/300, 54.0 [38.3, 69.7] |
| Gemma-26B | solve | Part A | 300 | 277/300, 92.3 [87.3, 97.0] | 277/300, 92.3 [87.3, 97.0] | 277/300, 92.3 [87.3, 97.0] |
| Gemma-26B | simulate | O (registered text) | 300 | 73/300, 24.3 [14.0, 35.0] | 109/300, 36.3 [21.3, 51.7] | – |
| Gemma-26B | simulate | A (schema reference removed) | 300 | 54/300, 18.0 [10.3, 26.0] | 107/300, 35.7 [21.0, 51.0] | – |
| Gemma-26B | simulate | B (answer format stated) | 300 | 82/300, 27.3 [15.3, 40.0] | 82/300, 27.3 [15.3, 40.0] | – |
| Gemma-26B | simulate | Part C | 300 | 72/300, 24.0 [13.7, 34.7] | 109/300, 36.3 [21.3, 52.0] | – |
| Gemma-26B | simulate | Part A | 300 | 25/300, 8.3 [4.0, 13.3] | 60/300, 20.0 [11.3, 29.7] | – |
| Qwen3.6-35B | solve | O (registered text) | 300 | 88/300, 29.3 [19.7, 39.7] | 154/300, 51.3 [38.0, 64.7] | 164/300, 54.7 [42.3, 66.7] |
| Qwen3.6-35B | solve | A (schema reference removed) | 300 | 173/300, 57.7 [45.3, 69.0] | 177/300, 59.0 [46.3, 70.7] | 177/300, 59.0 [46.3, 70.7] |
| Qwen3.6-35B | solve | B (answer format stated) | 300 | 199/300, 66.3 [53.0, 78.3] | 207/300, 69.0 [55.0, 81.3] | 207/300, 69.0 [55.0, 81.3] |
| Qwen3.6-35B | solve | Part A | 300 | 231/300, 77.0 [69.7, 83.7] | 235/300, 78.3 [71.3, 84.7] | 235/300, 78.3 [71.3, 84.7] |
| Qwen3.6-35B | simulate | O (registered text) | 300 | 58/300, 19.3 [10.7, 28.7] | 68/300, 22.7 [13.3, 33.7] | – |
| Qwen3.6-35B | simulate | A (schema reference removed) | 300 | 71/300, 23.7 [12.7, 35.3] | 80/300, 26.7 [14.3, 39.7] | – |
| Qwen3.6-35B | simulate | B (answer format stated) | 300 | 100/300, 33.3 [20.0, 47.7] | 100/300, 33.3 [20.0, 47.7] | – |
| Qwen3.6-35B | simulate | Part A | 300 | 85/300, 28.3 [16.3, 41.3] | 88/300, 29.3 [17.3, 42.3] | – |

#### Control prompt fix: contrasts C1 to C4, frozen grade (the registered measure)

Reading: frozen grade (the registered measure). Points, paired on the trial key; n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings. Margin 5 points for C1 to C3 (endpoints included); none for C4. The sign-flip p is exact over the 20 domains, Holm-adjusted across the six contrasts of the same name and reading.

| contrast | model | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | unpaired |
|---|---|---|---|---|---|---|---|---|
| C1 (A minus O) | Qwen3.5-9B | solve | 300 | +14.7 [+10.3, +19.3] | a difference is shown | 1.53e-05 | 7.63e-05 | 0 |
| C1 (A minus O) | Qwen3.5-9B | simulate | 300 | +12.7 [+7.0, +18.7] | a difference is shown | 0.000244 | 0.000977 | 0 |
| C1 (A minus O) | Gemma-26B | solve | 300 | +23.3 [+12.7, +34.3] | a difference is shown | 0.000809 | 0.00243 | 0 |
| C1 (A minus O) | Gemma-26B | simulate | 300 | -6.3 [-11.7, -1.7] | a difference is shown (not after Holm) | 0.041 | 0.082 | 0 |
| C1 (A minus O) | Qwen3.6-35B | solve | 300 | +28.3 [+20.0, +37.0] | a difference is shown | 3.81e-06 | 2.29e-05 | 0 |
| C1 (A minus O) | Qwen3.6-35B | simulate | 300 | +4.3 [-2.0, +10.7] | unresolved | 0.248 | 0.248 | 0 |
| C2 (B minus O) | Qwen3.5-9B | solve | 300 | +8.7 [+3.7, +13.3] | a difference is shown | 0.00525 | 0.0159 | 0 |
| C2 (B minus O) | Qwen3.5-9B | simulate | 300 | +5.0 [+1.0, +9.0] | a difference is shown (not after Holm) | 0.0449 | 0.0898 | 0 |
| C2 (B minus O) | Gemma-26B | solve | 300 | +15.0 [+6.7, +23.7] | a difference is shown | 0.00319 | 0.0159 | 0 |
| C2 (B minus O) | Gemma-26B | simulate | 300 | +3.0 [-4.7, +11.3] | unresolved | 0.551 | 0.551 | 0 |
| C2 (B minus O) | Qwen3.6-35B | solve | 300 | +37.0 [+26.7, +48.0] | a difference is shown | 7.63e-06 | 4.58e-05 | 0 |
| C2 (B minus O) | Qwen3.6-35B | simulate | 300 | +14.0 [+6.0, +22.3] | a difference is shown | 0.00342 | 0.0159 | 0 |
| C3 (O minus Part C) | Qwen3.5-9B | solve | 300 | +0.0 [-3.7, +3.7] | criterion met | 1 | 1 | 0 |
| C3 (O minus Part C) | Qwen3.5-9B | simulate | 300 | -1.7 [-3.7, +0.0] | criterion met | 0.25 | 1 | 0 |
| C3 (O minus Part C) | Gemma-26B | solve | 300 | +1.3 [-4.7, +7.7] | unresolved | 0.758 | 1 | 0 |
| C3 (O minus Part C) | Gemma-26B | simulate | 300 | +0.3 [-2.0, +2.7] | criterion met | 1 | 1 | 0 |
| C3 (O minus Part C) | Qwen3.6-35B | solve | 300 | +4.0 [+0.0, +8.3] | unresolved | 0.121 | 0.727 | 0 |
| C3 (O minus Part C) | Qwen3.6-35B | simulate | 300 | +1.7 [-3.3, +6.3] | unresolved | 0.615 | 1 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.5-9B | solve | 300 | +55.7 [+44.0, +67.3] | tools ahead | 1.91e-06 | 1.14e-05 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.5-9B | simulate | 300 | +4.7 [-4.0, +14.0] | no difference shown | 0.379 | 0.556 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Gemma-26B | solve | 300 | +54.7 [+43.7, +66.3] | tools ahead; across a setup that moved | 1.91e-06 | 1.14e-05 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Gemma-26B | simulate | 300 | -19.0 [-29.7, -9.0] | no tools ahead | 0.00293 | 0.0117 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.6-35B | solve | 300 | +10.7 [+1.7, +20.7] | tools ahead (not after Holm); across a setup that moved | 0.0524 | 0.157 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.6-35B | simulate | 300 | -5.0 [-12.7, +3.3] | no difference shown; across a setup that moved | 0.278 | 0.556 | 0 |

#### Control prompt fix: contrasts C1 to C4, second reading (layout-tolerant)

Reading: second reading (layout-tolerant). Points, paired on the trial key; n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings. Margin 5 points for C1 to C3 (endpoints included); none for C4. The sign-flip p is exact over the 20 domains, Holm-adjusted across the six contrasts of the same name and reading.

| contrast | model | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | unpaired |
|---|---|---|---|---|---|---|---|---|
| C1 (A minus O) | Qwen3.5-9B | solve | 300 | +7.0 [+0.7, +14.7] | a difference is shown (not after Holm) | 0.0811 | 0.405 | 0 |
| C1 (A minus O) | Qwen3.5-9B | simulate | 300 | +12.7 [+7.0, +18.7] | a difference is shown | 0.000244 | 0.00146 | 0 |
| C1 (A minus O) | Gemma-26B | solve | 300 | -6.0 [-12.0, +0.3] | unresolved | 0.0922 | 0.405 | 0 |
| C1 (A minus O) | Gemma-26B | simulate | 300 | -0.7 [-3.7, +2.7] | criterion met | 0.836 | 0.836 | 0 |
| C1 (A minus O) | Qwen3.6-35B | solve | 300 | +7.7 [+0.0, +16.0] | unresolved | 0.107 | 0.405 | 0 |
| C1 (A minus O) | Qwen3.6-35B | simulate | 300 | +4.0 [-3.0, +11.3] | unresolved | 0.359 | 0.719 | 0 |
| C2 (B minus O) | Qwen3.5-9B | solve | 300 | +3.3 [-4.0, +11.3] | unresolved | 0.472 | 0.944 | 0 |
| C2 (B minus O) | Qwen3.5-9B | simulate | 300 | +5.0 [+1.0, +9.0] | a difference is shown (not after Holm) | 0.0449 | 0.18 | 0 |
| C2 (B minus O) | Gemma-26B | solve | 300 | +2.0 [-3.3, +7.3] | unresolved | 0.552 | 0.944 | 0 |
| C2 (B minus O) | Gemma-26B | simulate | 300 | -9.0 [-19.0, +1.3] | unresolved | 0.129 | 0.386 | 0 |
| C2 (B minus O) | Qwen3.6-35B | solve | 300 | +17.7 [+7.0, +30.3] | a difference is shown | 0.00256 | 0.0154 | 0 |
| C2 (B minus O) | Qwen3.6-35B | simulate | 300 | +10.7 [+3.7, +18.0] | a difference is shown (not after Holm) | 0.0123 | 0.0616 | 0 |
| C3 (O minus Part C) | Qwen3.5-9B | solve | 300 | +1.0 [-1.7, +3.7] | criterion met | 0.637 | 1 | 0 |
| C3 (O minus Part C) | Qwen3.5-9B | simulate | 300 | -1.7 [-3.7, +0.0] | criterion met | 0.25 | 1 | 0 |
| C3 (O minus Part C) | Gemma-26B | solve | 300 | +4.0 [+0.0, +8.0] | unresolved | 0.0972 | 0.583 | 0 |
| C3 (O minus Part C) | Gemma-26B | simulate | 300 | +0.0 [-3.0, +2.7] | criterion met | 1 | 1 | 0 |
| C3 (O minus Part C) | Qwen3.6-35B | solve | 300 | +3.3 [-1.3, +8.0] | unresolved | 0.238 | 1 | 0 |
| C3 (O minus Part C) | Qwen3.6-35B | simulate | 300 | +1.3 [-3.3, +6.0] | unresolved | 0.693 | 1 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.5-9B | solve | 300 | +49.3 [+36.0, +63.0] | tools ahead | 3.81e-06 | 2.29e-05 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.5-9B | simulate | 300 | +7.7 [-0.7, +17.0] | no difference shown | 0.136 | 0.416 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Gemma-26B | solve | 300 | +38.3 [+23.7, +53.7] | tools ahead; across a setup that moved | 6.87e-05 | 0.000343 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Gemma-26B | simulate | 300 | -7.3 [-17.0, +2.7] | no difference shown | 0.194 | 0.416 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.6-35B | solve | 300 | +9.3 [+0.0, +19.7] | no difference shown; across a setup that moved | 0.104 | 0.416 | 0 |
| C4 (tools, plain wording (Part A) minus B) | Qwen3.6-35B | simulate | 300 | -4.0 [-11.7, +4.3] | no difference shown; across a setup that moved | 0.398 | 0.416 | 0 |

#### Control prompt fix: registered readings R1 to R4 and the reporting rule

Readings as registered in section 5, per model and task, never pooled. R1 and R2 give both labels, then a sentence for every case (a) to (d) that holds, in order; (e) only when none holds. n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings.

| model | task | reading | what the data say |
|---|---|---|---|
| Qwen3.5-9B | solve | R1 | labels: frozen grade a difference is shown (+14.7 [+10.3, +19.3]); second reading a difference is shown (not after Holm) (+7.0 [+0.7, +14.7]). (b) the wrong reference lowered the unaided baseline (frozen +14.7 [+10.3, +19.3], second reading +7.0 [+0.7, +14.7]). [note: second reading: a difference is shown (not after Holm)] |
| Qwen3.5-9B | solve | R2 | labels: frozen grade a difference is shown (+8.7 [+3.7, +13.3]); second reading unresolved (+3.3 [-4.0, +11.3]). (c) stating the answer format raises the frozen grade through layout: the answers come in a layout the grader reads; what the models wrote did not change by more than the second reading shows. |
| Qwen3.5-9B | solve | R3 | the setup is taken to reproduce Part C there |
| Qwen3.5-9B | solve | R4 | frozen grade: tools ahead (+55.7 [+44.0, +67.3]); second reading: tools ahead (+49.3 [+36.0, +63.0]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) |
| Qwen3.5-9B | solve | section 6 rule 5 | cell B frozen 33.0, second reading 42.7: the two differ by more than 5 points; the text gives both figures |
| Qwen3.5-9B | simulate | R1 | labels: frozen grade a difference is shown (+12.7 [+7.0, +18.7]); second reading a difference is shown (+12.7 [+7.0, +18.7]). (b) the wrong reference lowered the unaided baseline (frozen +12.7 [+7.0, +18.7], second reading +12.7 [+7.0, +18.7]). |
| Qwen3.5-9B | simulate | R2 | labels: frozen grade a difference is shown (not after Holm) (+5.0 [+1.0, +9.0]); second reading a difference is shown (not after Holm) (+5.0 [+1.0, +9.0]). (b) stating the answer format raises the unaided baseline, and not through layout alone (frozen +5.0 [+1.0, +9.0], second reading +5.0 [+1.0, +9.0]). [note: frozen reading: a difference is shown (not after Holm); second reading: a difference is shown (not after Holm)] |
| Qwen3.5-9B | simulate | R3 | the setup is taken to reproduce Part C there |
| Qwen3.5-9B | simulate | R4 | frozen grade: no difference shown (+4.7 [-4.0, +14.0]); second reading: no difference shown (+7.7 [-0.7, +17.0]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) |
| Qwen3.5-9B | simulate | section 6 rule 5 | cell B frozen 12.7, second reading 12.7: the text quotes the frozen grade |
| Gemma-26B | solve | R1 | labels: frozen grade a difference is shown (+23.3 [+12.7, +34.3]); second reading unresolved (-6.0 [-12.0, +0.3]). (c) the wrong reference changed how the answers were laid out, and the grader did not read that layout; what the models wrote did not change by more than the second reading shows. |
| Gemma-26B | solve | R2 | labels: frozen grade a difference is shown (+15.0 [+6.7, +23.7]); second reading unresolved (+2.0 [-3.3, +7.3]). (c) stating the answer format raises the frozen grade through layout: the answers come in a layout the grader reads; what the models wrote did not change by more than the second reading shows. |
| Gemma-26B | solve | R3 | the setup moved between Part C and the control for this model and task (frozen +1.3 [-4.7, +7.7]); the levels of the control are not set beside the levels of Part C here |
| Gemma-26B | solve | R4 | frozen grade: tools ahead; across a setup that moved (+54.7 [+43.7, +66.3]); second reading: tools ahead; across a setup that moved (+38.3 [+23.7, +53.7]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) |
| Gemma-26B | solve | section 6 rule 5 | cell B frozen 37.7, second reading 54.0: the two differ by more than 5 points; the text gives both figures |
| Gemma-26B | simulate | R1 | labels: frozen grade a difference is shown (not after Holm) (-6.3 [-11.7, -1.7]); second reading criterion met (-0.7 [-3.7, +2.7]). (d) a fall, reported as it is: the reference, wrong as it was, did not cost the model anything on that task. [note: frozen reading: a difference is shown (not after Holm)] |
| Gemma-26B | simulate | R2 | labels: frozen grade unresolved (+3.0 [-4.7, +11.3]); second reading unresolved (-9.0 [-19.0, +1.3]). (e) unresolved (frozen +3.0 [-4.7, +11.3], second reading -9.0 [-19.0, +1.3]). |
| Gemma-26B | simulate | R3 | the setup is taken to reproduce Part C there |
| Gemma-26B | simulate | R4 | frozen grade: no tools ahead (-19.0 [-29.7, -9.0]); second reading: no difference shown (-7.3 [-17.0, +2.7]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) |
| Gemma-26B | simulate | section 6 rule 5 | cell B frozen 27.3, second reading 27.3: the text quotes the frozen grade |
| Qwen3.6-35B | solve | R1 | labels: frozen grade a difference is shown (+28.3 [+20.0, +37.0]); second reading unresolved (+7.7 [+0.0, +16.0]). (c) the wrong reference changed how the answers were laid out, and the grader did not read that layout; what the models wrote did not change by more than the second reading shows. |
| Qwen3.6-35B | solve | R2 | labels: frozen grade a difference is shown (+37.0 [+26.7, +48.0]); second reading a difference is shown (+17.7 [+7.0, +30.3]). (b) stating the answer format raises the unaided baseline, and not through layout alone (frozen +37.0 [+26.7, +48.0], second reading +17.7 [+7.0, +30.3]). |
| Qwen3.6-35B | solve | R3 | the setup moved between Part C and the control for this model and task (frozen +4.0 [+0.0, +8.3]); the levels of the control are not set beside the levels of Part C here |
| Qwen3.6-35B | solve | R4 | frozen grade: tools ahead (not after Holm); across a setup that moved (+10.7 [+1.7, +20.7]); second reading: no difference shown; across a setup that moved (+9.3 [+0.0, +19.7]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) [note: frozen reading: tools ahead (not after Holm); across a setup that moved] |
| Qwen3.6-35B | solve | section 6 rule 5 | cell B frozen 66.3, second reading 69.0: the text quotes the frozen grade |
| Qwen3.6-35B | simulate | R1 | labels: frozen grade unresolved (+4.3 [-2.0, +10.7]); second reading unresolved (+4.0 [-3.0, +11.3]). (e) unresolved (frozen +4.3 [-2.0, +10.7], second reading +4.0 [-3.0, +11.3]). |
| Qwen3.6-35B | simulate | R2 | labels: frozen grade a difference is shown (+14.0 [+6.0, +22.3]); second reading a difference is shown (not after Holm) (+10.7 [+3.7, +18.0]). (b) stating the answer format raises the unaided baseline, and not through layout alone (frozen +14.0 [+6.0, +22.3], second reading +10.7 [+3.7, +18.0]). [note: second reading: a difference is shown (not after Holm)] |
| Qwen3.6-35B | simulate | R3 | the setup moved between Part C and the control for this model and task (frozen +1.7 [-3.3, +6.3]); the levels of the control are not set beside the levels of Part C here |
| Qwen3.6-35B | simulate | R4 | frozen grade: no difference shown; across a setup that moved (-5.0 [-12.7, +3.3]); second reading: no difference shown; across a setup that moved (-4.0 [-11.7, +4.3]); Part A: 2026-10-03 to 2026-10-09; the control: 2026-11-23 to 2026-11-24 (job 24445482) |
| Qwen3.6-35B | simulate | section 6 rule 5 | cell B frozen 33.3, second reading 33.3: the text quotes the frozen grade |

#### Control prompt fix: by wording (secondary, descriptive)

Reading: both. The count of right answers by wording, 100 trials each; n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings.

| model | task | cell | v11: count right, frozen / second | v12: count right, frozen / second | v13: count right, frozen / second |
|---|---|---|---|---|---|
| Qwen3.5-9B | solve | O (registered text) | 25 / 42 | 28 / 41 | 20 / 35 |
| Qwen3.5-9B | simulate | O (registered text) | 11 / 11 | 5 / 5 | 7 / 7 |
| Qwen3.5-9B | solve | A (schema reference removed) | 33 / 44 | 43 / 48 | 41 / 47 |
| Qwen3.5-9B | simulate | A (schema reference removed) | 18 / 18 | 20 / 20 | 23 / 23 |
| Qwen3.5-9B | solve | B (answer format stated) | 34 / 44 | 29 / 41 | 36 / 43 |
| Qwen3.5-9B | simulate | B (answer format stated) | 19 / 19 | 2 / 2 | 17 / 17 |
| Gemma-26B | solve | O (registered text) | 26 / 59 | 27 / 52 | 15 / 45 |
| Gemma-26B | simulate | O (registered text) | 36 / 36 | 0 / 36 | 37 / 37 |
| Gemma-26B | solve | A (schema reference removed) | 42 / 42 | 48 / 48 | 48 / 48 |
| Gemma-26B | simulate | A (schema reference removed) | 41 / 41 | 0 / 37 | 13 / 29 |
| Gemma-26B | solve | B (answer format stated) | 30 / 49 | 43 / 57 | 40 / 56 |
| Gemma-26B | simulate | B (answer format stated) | 25 / 25 | 30 / 30 | 27 / 27 |
| Qwen3.6-35B | solve | O (registered text) | 23 / 49 | 46 / 62 | 19 / 43 |
| Qwen3.6-35B | simulate | O (registered text) | 28 / 28 | 11 / 20 | 19 / 20 |
| Qwen3.6-35B | solve | A (schema reference removed) | 61 / 61 | 55 / 59 | 57 / 57 |
| Qwen3.6-35B | simulate | A (schema reference removed) | 21 / 21 | 23 / 27 | 27 / 32 |
| Qwen3.6-35B | solve | B (answer format stated) | 71 / 73 | 61 / 66 | 67 / 68 |
| Qwen3.6-35B | simulate | B (answer format stated) | 33 / 33 | 33 / 33 | 34 / 34 |

#### Control prompt fix: answer layout, length and failure reasons (secondary, descriptive)

Reading: frozen grade for the reasons; layout as the second reading sees it. An unread final answer is wrong under both readings, did not stop at the output cap, and ends with what looks like its final answer where neither reader reads it (solve: no plan block, the last line, a closing fence aside, is an action line, and the frozen reader's plan is not just the action lines the answer ends with, or the last closed block is not a plan block but holds an action; simulate: the frozen grader read no trace, layout neither, the answer ends with a closing brace or bracket). The fourth tripwire applies to cell B only. The rerun's rows: Qwen3.5-9B solve Part C 2; Qwen3.5-9B solve Part A 0; Qwen3.5-9B simulate Part C 1; Qwen3.5-9B simulate Part A 0; Gemma-26B solve Part C 1; Gemma-26B solve Part A 1; Gemma-26B simulate Part C 1; Gemma-26B simulate Part A 10; Qwen3.6-35B solve Part C 11; Qwen3.6-35B solve Part A 0; Qwen3.6-35B simulate Part C 21; Qwen3.6-35B simulate Part A 0. n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings.

| model | task | cell | trials | layout | stopped at the output cap | mean answer tokens | exception rows | unread final answers | frozen reason of each failure |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | O (registered text) | 300 | JSON plan in the last block 196; action lines in the last block 25; no plan block 79 | 67 | 3790 | 0 | 2 | no_plan_extracted 63; plan_invalid 164 |
| Qwen3.5-9B | simulate | O (registered text) | 300 | neither 213; one JSON object 68; one object per line 19 | 108 | 3170 | 0 | 1 | format_parse_fail 107; trajectory_mismatch 170 |
| Qwen3.5-9B | solve | A (schema reference removed) | 300 | action lines in the last block 178; no plan block 122 | 64 | 3928 | 0 | 4 | no_plan_extracted 13; plan_invalid 170 |
| Qwen3.5-9B | simulate | A (schema reference removed) | 300 | neither 279; one JSON object 6; one object per line 15 | 114 | 3958 | 0 | 6 | format_parse_fail 88; trajectory_mismatch 151 |
| Qwen3.5-9B | solve | B (answer format stated) | 300 | action lines in the last block 230; no plan block 70 | 74 | 3961 | 0 | 3 | no_plan_extracted 12; plan_invalid 189 |
| Qwen3.5-9B | simulate | B (answer format stated) | 300 | neither 276; one object per line 24 | 146 | 4509 | 0 | 10 | format_parse_fail 150; trajectory_mismatch 112 |
| Gemma-26B | solve | O (registered text) | 300 | JSON plan in the last block 264; no plan block 36 | 41 | 2498 | 0 | 2 | no_plan_extracted 79; plan_invalid 153 |
| Gemma-26B | simulate | O (registered text) | 300 | neither 89; one object per line 211 | 87 | 3379 | 0 | 2 | format_parse_fail 158; trajectory_mismatch 69 |
| Gemma-26B | solve | A (schema reference removed) | 300 | action lines in the last block 2; no plan block 298 | 42 | 2574 | 0 | 67 | no_plan_extracted 5; plan_invalid 157 |
| Gemma-26B | simulate | A (schema reference removed) | 300 | neither 70; one object per line 230 | 82 | 3239 | 0 | 4 | format_parse_fail 203; trajectory_mismatch 43 |
| Gemma-26B | solve | B (answer format stated) | 300 | action lines in the last block 264; no plan block 36 | 53 | 2974 | 0 | 0 | no_plan_extracted 19; plan_invalid 168 |
| Gemma-26B | simulate | B (answer format stated) | 300 | neither 294; one object per line 6 | 96 | 3824 | 0 | 52 | format_parse_fail 147; trajectory_mismatch 71 |
| Qwen3.6-35B | solve | O (registered text) | 300 | JSON plan in the last block 198; action lines in the last block 19; no plan block 83 | 35 | 3331 | 0 | 9 | no_plan_extracted 88; plan_invalid 124 |
| Qwen3.6-35B | simulate | O (registered text) | 300 | neither 139; one JSON object 126; one object per line 35 | 72 | 2855 | 0 | 29 | format_parse_fail 125; trajectory_mismatch 117 |
| Qwen3.6-35B | solve | A (schema reference removed) | 300 | action lines in the last block 171; no plan block 129 | 30 | 3629 | 0 | 32 | no_plan_extracted 5; plan_invalid 122 |
| Qwen3.6-35B | simulate | A (schema reference removed) | 300 | neither 231; one JSON object 2; one object per line 67 | 101 | 3940 | 0 | 23 | format_parse_fail 129; trajectory_mismatch 100 |
| Qwen3.6-35B | solve | B (answer format stated) | 300 | action lines in the last block 269; no plan block 31 | 32 | 3704 | 0 | 0 | no_plan_extracted 7; plan_invalid 94 |
| Qwen3.6-35B | simulate | B (answer format stated) | 300 | neither 296; one object per line 4 | 141 | 4522 | 0 | 0 | format_parse_fail 141; trajectory_mismatch 59 |

#### Control prompt fix: how each trial moved from O (secondary, descriptive)

Reading: frozen grade reason in O, then in A or B, on the same trial; only trials whose reason changed are listed (the JSON output has every pair). n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings.

| model | task | move | frozen reason in O -> in the cell | trials |
|---|---|---|---|---|
| Qwen3.5-9B | solve | O to A | no_plan_extracted -> plan_invalid | 29 |
| Qwen3.5-9B | solve | O to A | no_plan_extracted -> plan_valid | 32 |
| Qwen3.5-9B | solve | O to A | plan_invalid -> no_plan_extracted | 11 |
| Qwen3.5-9B | solve | O to A | plan_invalid -> plan_valid | 32 |
| Qwen3.5-9B | solve | O to A | plan_valid -> plan_invalid | 20 |
| Qwen3.5-9B | simulate | O to A | format_parse_fail -> trajectory_mismatch | 36 |
| Qwen3.5-9B | simulate | O to A | format_parse_fail -> trajectory_ok | 2 |
| Qwen3.5-9B | simulate | O to A | trajectory_mismatch -> format_parse_fail | 17 |
| Qwen3.5-9B | simulate | O to A | trajectory_mismatch -> trajectory_ok | 41 |
| Qwen3.5-9B | simulate | O to A | trajectory_ok -> format_parse_fail | 2 |
| Qwen3.5-9B | simulate | O to A | trajectory_ok -> trajectory_mismatch | 3 |
| Qwen3.5-9B | solve | O to B | no_plan_extracted -> plan_invalid | 30 |
| Qwen3.5-9B | solve | O to B | no_plan_extracted -> plan_valid | 30 |
| Qwen3.5-9B | solve | O to B | plan_invalid -> no_plan_extracted | 8 |
| Qwen3.5-9B | solve | O to B | plan_invalid -> plan_valid | 29 |
| Qwen3.5-9B | solve | O to B | plan_valid -> no_plan_extracted | 1 |
| Qwen3.5-9B | solve | O to B | plan_valid -> plan_invalid | 32 |
| Qwen3.5-9B | simulate | O to B | format_parse_fail -> trajectory_mismatch | 6 |
| Qwen3.5-9B | simulate | O to B | format_parse_fail -> trajectory_ok | 2 |
| Qwen3.5-9B | simulate | O to B | trajectory_mismatch -> format_parse_fail | 48 |
| Qwen3.5-9B | simulate | O to B | trajectory_mismatch -> trajectory_ok | 23 |
| Qwen3.5-9B | simulate | O to B | trajectory_ok -> format_parse_fail | 3 |
| Qwen3.5-9B | simulate | O to B | trajectory_ok -> trajectory_mismatch | 7 |
| Gemma-26B | solve | O to A | no_plan_extracted -> plan_invalid | 34 |
| Gemma-26B | solve | O to A | no_plan_extracted -> plan_valid | 42 |
| Gemma-26B | solve | O to A | plan_invalid -> no_plan_extracted | 2 |
| Gemma-26B | solve | O to A | plan_invalid -> plan_valid | 41 |
| Gemma-26B | solve | O to A | plan_valid -> plan_invalid | 13 |
| Gemma-26B | simulate | O to A | format_parse_fail -> trajectory_mismatch | 1 |
| Gemma-26B | simulate | O to A | format_parse_fail -> trajectory_ok | 1 |
| Gemma-26B | simulate | O to A | trajectory_mismatch -> format_parse_fail | 23 |
| Gemma-26B | simulate | O to A | trajectory_mismatch -> trajectory_ok | 7 |
| Gemma-26B | simulate | O to A | trajectory_ok -> format_parse_fail | 24 |
| Gemma-26B | simulate | O to A | trajectory_ok -> trajectory_mismatch | 3 |
| Gemma-26B | solve | O to B | no_plan_extracted -> plan_invalid | 47 |
| Gemma-26B | solve | O to B | no_plan_extracted -> plan_valid | 27 |
| Gemma-26B | solve | O to B | plan_invalid -> no_plan_extracted | 12 |
| Gemma-26B | solve | O to B | plan_invalid -> plan_valid | 41 |
| Gemma-26B | solve | O to B | plan_valid -> no_plan_extracted | 2 |
| Gemma-26B | solve | O to B | plan_valid -> plan_invalid | 21 |
| Gemma-26B | simulate | O to B | format_parse_fail -> trajectory_mismatch | 23 |
| Gemma-26B | simulate | O to B | format_parse_fail -> trajectory_ok | 31 |
| Gemma-26B | simulate | O to B | trajectory_mismatch -> format_parse_fail | 19 |
| Gemma-26B | simulate | O to B | trajectory_mismatch -> trajectory_ok | 8 |
| Gemma-26B | simulate | O to B | trajectory_ok -> format_parse_fail | 24 |
| Gemma-26B | simulate | O to B | trajectory_ok -> trajectory_mismatch | 6 |
| Qwen3.6-35B | solve | O to A | no_plan_extracted -> plan_invalid | 32 |
| Qwen3.6-35B | solve | O to A | no_plan_extracted -> plan_valid | 55 |
| Qwen3.6-35B | solve | O to A | plan_invalid -> no_plan_extracted | 4 |
| Qwen3.6-35B | solve | O to A | plan_invalid -> plan_valid | 46 |
| Qwen3.6-35B | solve | O to A | plan_valid -> plan_invalid | 16 |
| Qwen3.6-35B | simulate | O to A | format_parse_fail -> trajectory_mismatch | 42 |
| Qwen3.6-35B | simulate | O to A | format_parse_fail -> trajectory_ok | 18 |
| Qwen3.6-35B | simulate | O to A | trajectory_mismatch -> format_parse_fail | 50 |
| Qwen3.6-35B | simulate | O to A | trajectory_mismatch -> trajectory_ok | 19 |
| Qwen3.6-35B | simulate | O to A | trajectory_ok -> format_parse_fail | 14 |
| Qwen3.6-35B | simulate | O to A | trajectory_ok -> trajectory_mismatch | 10 |
| Qwen3.6-35B | solve | O to B | no_plan_extracted -> plan_invalid | 26 |
| Qwen3.6-35B | solve | O to B | no_plan_extracted -> plan_valid | 61 |
| Qwen3.6-35B | solve | O to B | plan_invalid -> no_plan_extracted | 6 |
| Qwen3.6-35B | solve | O to B | plan_invalid -> plan_valid | 61 |
| Qwen3.6-35B | solve | O to B | plan_valid -> plan_invalid | 11 |
| Qwen3.6-35B | simulate | O to B | format_parse_fail -> trajectory_mismatch | 23 |
| Qwen3.6-35B | simulate | O to B | format_parse_fail -> trajectory_ok | 24 |
| Qwen3.6-35B | simulate | O to B | trajectory_mismatch -> format_parse_fail | 54 |
| Qwen3.6-35B | simulate | O to B | trajectory_mismatch -> trajectory_ok | 30 |
| Qwen3.6-35B | simulate | O to B | trajectory_ok -> format_parse_fail | 9 |
| Qwen3.6-35B | simulate | O to B | trajectory_ok -> trajectory_mismatch | 3 |

#### Control prompt fix: corpus

Rows per cell folder as read by the frozen loader. n = 300 trials per model, task and cell (three wordings, 20 domains); 24 contrasts, each under two readings.

| cell folder | rows | exception rows (kept, graded as they are) | cut by storage (accepted: stopped at the output cap) | torn lines |
|---|---|---|---|---|
| slurm_vllm_Qwen3_5_9B_off_no-tools_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_Qwen3_5_9B_off_no-tools-syspointer-off_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_Qwen3_5_9B_off_no-tools-sysformat_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_gemma4_26b-a4b_off_no-tools_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_gemma4_26b-a4b_off_no-tools-syspointer-off_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_gemma4_26b-a4b_off_no-tools-sysformat_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_qwen3_6_35b_off_no-tools_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_qwen3_6_35b_off_no-tools-syspointer-off_control-promptfix | 600 | 0 | 0 | 0 |
| slurm_vllm_qwen3_6_35b_off_no-tools-sysformat_control-promptfix | 600 | 0 | 0 | 0 |
<!-- END GENERATED: CONTROL-PROMPT-FIX -->

## RQ1 solve and simulate on the control baseline — tables rq1-solve, rq1-simulate, rq1-planlen and the two by-length figures (added 2026-11-25; descriptive; in tex, PR #150, merged 2026-11-25)

> **Mark added 2026-12-07 (Omer; nothing above or below is rewritten):** the simulate grade in the paper is the exact trace, in every table and figure. The "states" columns of this block (share of states right, strict and lenient) are a separate description of the answers that are not exact, kept for a later discussion; since this date they are in no body table or figure and are not quoted as a simulate score.

> **Mark added 2026-11-26 (nothing above or below is rewritten):** since the rebuild on the matched run (branch `paper/rq1-matched-run`) the body's solve, simulate and plan-length tables and the two by-length figures come from the block "RQ1 solve and simulate on the matched run" below.

Provenance: `tools/reanalysis/rq1_control_metrics.py` (not part of a frozen package; it
imports the frozen functions and checks its counts against
`tools/reanalysis/out/control_prompt_fix.json` before writing). No-tools rows of the
three open models: cell B of the control. Every open-model row: second reading. Claude
rows: as filed by `rq1_metrics.py`, unchanged.

- **Quote these** for RQ1's solve and simulate tables, the plan-length table and the
  by-length figures (Omer's reporting rule, 2026-11-23; rebuild approved 2026-11-25).
- **The rerun's own rows under the registered grade** (block "RQ1 metrics") are the
  registered record and are in the paper's Technical Appendix (Tables rq1-rerun-solve,
  rq1-rerun-simulate, rq1-rerun-planlen, rq1-regrade). Do not quote them as the baseline.
- With-tools solve is now **78 to 95%** in the headline sentences (second reading;
  it was 77 to 95% under the registered grade).
- The simulate table uses 94 problems (282 trials per open-model row); the control's
  own tables use all 300, so 27.3 (300 trials) and 29.1 (282) are the same cell.

<!-- BEGIN GENERATED: RQ1-CONTROL-METRICS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq1_control_metrics.py`. RQ1 solve and simulate with cell B of the corrected-prompt control as the no-tools rows of the three open-weight models, every open-weight arm under the second reading; Claude rows as filed. Descriptive. Intervals are 95% domain-cluster bootstrap.*

#### Solve: solved, and Spearman rho with hardness

| model | arm | solved | rho plan length | rho objects | rho planner time |
|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 22.0 [9.0, 37.0] | -0.33 (p=0.001) | -0.24 (p=0.015) | -0.32 (p=0.001) |
| Claude Haiku 4.5 | tools | 95.0 [90.0, 99.0] | +0.03 (p=0.765) | -0.02 (p=0.844) | -0.12 (p=0.241) |
| Claude Sonnet 4.6 | no tools | 29.0 [17.0, 42.0] | -0.54 (p=0.000) | -0.42 (p=0.000) | -0.32 (p=0.001) |
| Claude Sonnet 4.6 | tools | 95.0 [91.0, 98.0] | -0.25 (p=0.012) | -0.01 (p=0.937) | -0.17 (p=0.099) |
| Gemma-26B | no tools | 54.0 [38.3, 69.7] | -0.43 (p=0.000) | -0.55 (p=0.000) | -0.00 (p=0.982) |
| Gemma-26B | tools, plain | 92.3 [87.3, 97.0] | -0.44 (p=0.000) | -0.40 (p=0.000) | -0.46 (p=0.000) |
| Gemma-26B | tools, steered | 95.3 [91.3, 98.7] | -0.40 (p=0.000) | -0.13 (p=0.189) | -0.33 (p=0.001) |
| Qwen3.5-9B | no tools | 42.7 [31.7, 53.7] | -0.50 (p=0.000) | -0.40 (p=0.000) | -0.10 (p=0.344) |
| Qwen3.5-9B | tools, plain | 92.0 [85.3, 97.7] | -0.49 (p=0.000) | +0.15 (p=0.145) | -0.32 (p=0.001) |
| Qwen3.5-9B | tools, steered | 90.7 [84.3, 96.3] | -0.49 (p=0.000) | +0.07 (p=0.503) | -0.28 (p=0.004) |
| Qwen3.6-35B | no tools | 69.0 [55.0, 81.3] | -0.45 (p=0.000) | -0.33 (p=0.001) | +0.03 (p=0.734) |
| Qwen3.6-35B | tools, plain | 78.3 [71.3, 84.7] | -0.35 (p=0.000) | -0.27 (p=0.007) | -0.07 (p=0.468) |
| Qwen3.6-35B | tools, steered | 87.7 [82.0, 92.7] | -0.52 (p=0.000) | -0.08 (p=0.451) | -0.33 (p=0.001) |

#### Solve: solved by reference plan length

| model | arm | bin | trials | solved |
|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 1–5 | 21 | 28.6 [11.1, 56.2] |
| Claude Haiku 4.5 | no tools | 6–10 | 27 | 40.7 [15.0, 64.0] |
| Claude Haiku 4.5 | no tools | 11–20 | 21 | 19.0 [0.0, 42.9] |
| Claude Haiku 4.5 | no tools | 21–40 | 19 | 5.3 [0.0, 16.7] |
| Claude Haiku 4.5 | no tools | 41+ | 12 | 0.0 [0.0, 0.0] |
| Claude Haiku 4.5 | tools | 1–5 | 21 | 85.7 [68.4, 100.0] |
| Claude Haiku 4.5 | tools | 6–10 | 27 | 100.0 [100.0, 100.0] |
| Claude Haiku 4.5 | tools | 11–20 | 21 | 100.0 [100.0, 100.0] |
| Claude Haiku 4.5 | tools | 21–40 | 19 | 100.0 [100.0, 100.0] |
| Claude Haiku 4.5 | tools | 41+ | 12 | 83.3 [68.8, 100.0] |
| Claude Sonnet 4.6 | no tools | 1–5 | 21 | 61.9 [36.7, 88.2] |
| Claude Sonnet 4.6 | no tools | 6–10 | 27 | 48.1 [27.3, 67.7] |
| Claude Sonnet 4.6 | no tools | 11–20 | 21 | 9.5 [0.0, 26.3] |
| Claude Sonnet 4.6 | no tools | 21–40 | 19 | 5.3 [0.0, 16.7] |
| Claude Sonnet 4.6 | no tools | 41+ | 12 | 0.0 [0.0, 0.0] |
| Claude Sonnet 4.6 | tools | 1–5 | 21 | 100.0 [100.0, 100.0] |
| Claude Sonnet 4.6 | tools | 6–10 | 27 | 100.0 [100.0, 100.0] |
| Claude Sonnet 4.6 | tools | 11–20 | 21 | 95.2 [83.3, 100.0] |
| Claude Sonnet 4.6 | tools | 21–40 | 19 | 89.5 [79.2, 100.0] |
| Claude Sonnet 4.6 | tools | 41+ | 12 | 83.3 [68.8, 100.0] |
| Gemma-26B | no tools | 1–5 | 63 | 79.4 [57.1, 100.0] |
| Gemma-26B | no tools | 6–10 | 81 | 67.9 [48.4, 87.2] |
| Gemma-26B | no tools | 11–20 | 63 | 39.7 [19.0, 64.9] |
| Gemma-26B | no tools | 21–40 | 57 | 33.3 [9.3, 60.3] |
| Gemma-26B | no tools | 41+ | 36 | 36.1 [6.0, 66.7] |
| Gemma-26B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, plain | 6–10 | 81 | 97.5 [91.7, 100.0] |
| Gemma-26B | tools, plain | 11–20 | 63 | 98.4 [95.0, 100.0] |
| Gemma-26B | tools, plain | 21–40 | 57 | 91.2 [81.2, 100.0] |
| Gemma-26B | tools, plain | 41+ | 36 | 58.3 [41.7, 75.0] |
| Gemma-26B | tools, steered | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, steered | 6–10 | 81 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, steered | 11–20 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, steered | 21–40 | 57 | 96.5 [88.9, 100.0] |
| Gemma-26B | tools, steered | 41+ | 36 | 66.7 [48.7, 87.9] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 69.8 [48.3, 89.5] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 53.1 [40.2, 68.1] |
| Qwen3.5-9B | no tools | 11–20 | 63 | 36.5 [19.3, 56.5] |
| Qwen3.5-9B | no tools | 21–40 | 57 | 17.5 [5.0, 31.7] |
| Qwen3.5-9B | no tools | 41+ | 36 | 22.2 [2.6, 42.9] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 11–20 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 21–40 | 57 | 93.0 [80.0, 100.0] |
| Qwen3.5-9B | tools, plain | 41+ | 36 | 44.4 [12.8, 78.8] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 98.8 [95.8, 100.0] |
| Qwen3.5-9B | tools, steered | 11–20 | 63 | 96.8 [93.3, 100.0] |
| Qwen3.5-9B | tools, steered | 21–40 | 57 | 91.2 [78.3, 100.0] |
| Qwen3.5-9B | tools, steered | 41+ | 36 | 44.4 [18.2, 71.8] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 90.5 [75.0, 100.0] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 82.7 [70.7, 93.1] |
| Qwen3.6-35B | no tools | 11–20 | 63 | 69.8 [53.6, 85.5] |
| Qwen3.6-35B | no tools | 21–40 | 57 | 43.9 [16.7, 75.6] |
| Qwen3.6-35B | no tools | 41+ | 36 | 38.9 [9.1, 63.9] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 87.3 [77.3, 96.7] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 90.1 [83.9, 95.7] |
| Qwen3.6-35B | tools, plain | 11–20 | 63 | 84.1 [68.1, 96.7] |
| Qwen3.6-35B | tools, plain | 21–40 | 57 | 71.9 [56.7, 88.1] |
| Qwen3.6-35B | tools, plain | 41+ | 36 | 36.1 [19.4, 54.5] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 98.4 [95.8, 100.0] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 95.1 [90.7, 98.8] |
| Qwen3.6-35B | tools, steered | 11–20 | 63 | 98.4 [95.7, 100.0] |
| Qwen3.6-35B | tools, steered | 21–40 | 57 | 86.0 [78.3, 93.8] |
| Qwen3.6-35B | tools, steered | 41+ | 36 | 36.1 [20.8, 48.9] |

#### Simulate (94 problems; left out: barman/p01, barman/p02, barman/p03, barman/p04, barman/p05, gripper/p03)

| model | arm | trials | exact trace | states, strict | states, lenient | no trace | rho (strict, trace length) |
|---|---|---|---|---|---|---|---|
| Gemma-26B | no tools | 282 | 29.1 [16.7, 42.1] | 35.1 [22.3, 48.8] | 54.0 [40.0, 68.1] | 135 | -0.35 (p=0.000) |
| Gemma-26B | tools, plain | 282 | 21.3 [12.5, 30.9] | 26.7 [17.2, 36.5] | 27.0 [17.5, 37.0] | 168 | -0.54 (p=0.000) |
| Gemma-26B | tools, steered | 282 | 19.9 [10.0, 31.2] | 26.2 [15.7, 37.5] | 26.5 [16.0, 37.7] | 170 | -0.57 (p=0.000) |
| Qwen3.5-9B | no tools | 282 | 13.5 [6.3, 21.7] | 16.9 [9.1, 25.8] | 21.2 [13.3, 30.0] | 118 | -0.29 (p=0.000) |
| Qwen3.5-9B | tools, plain | 282 | 21.6 [11.3, 33.0] | 31.6 [20.1, 44.0] | 31.9 [20.2, 44.4] | 131 | -0.68 (p=0.000) |
| Qwen3.5-9B | tools, steered | 282 | 18.1 [9.6, 28.1] | 23.0 [14.2, 33.3] | 23.2 [14.3, 33.5] | 183 | -0.58 (p=0.000) |
| Qwen3.6-35B | no tools | 282 | 35.5 [22.0, 50.5] | 40.4 [26.6, 55.3] | 54.6 [41.7, 68.2] | 124 | -0.62 (p=0.000) |
| Qwen3.6-35B | tools, plain | 282 | 31.2 [18.9, 44.8] | 39.0 [26.7, 51.8] | 39.5 [27.2, 52.4] | 143 | -0.72 (p=0.000) |
| Qwen3.6-35B | tools, steered | 282 | 34.8 [22.0, 48.6] | 43.2 [29.9, 56.7] | 43.4 [30.1, 56.8] | 135 | -0.75 (p=0.000) |
| Claude Haiku 4.5 | no tools | 94 | 40.4 [24.2, 57.8] | 46.9 [29.5, 63.8] | 62.2 [46.4, 77.4] | 34 | -0.48 (p=0.000) |
| Claude Haiku 4.5 | tools | 94 | 54.3 [41.1, 67.7] | 60.9 [47.8, 73.5] | 72.4 [60.9, 83.3] | 31 | -0.65 (p=0.000) |
| Claude Sonnet 4.6 | no tools | 94 | 35.1 [20.2, 51.1] | 36.7 [22.0, 52.9] | 77.7 [64.9, 88.6] | 57 | -0.58 (p=0.000) |
| Claude Sonnet 4.6 | tools | 94 | 51.1 [37.9, 64.5] | 58.5 [48.3, 69.6] | 59.8 [49.3, 71.1] | 23 | -0.52 (p=0.000) |

#### Simulate: by trace length

| model | arm | bin | trials | exact trace | states, strict | states, lenient |
|---|---|---|---|---|---|---|
| Gemma-26B | no tools | 1–5 | 63 | 44.4 [18.2, 68.5] | 50.5 [25.4, 74.7] | 58.0 [31.1, 84.0] |
| Gemma-26B | no tools | 6–10 | 81 | 44.4 [21.7, 64.6] | 52.1 [29.7, 70.8] | 71.3 [50.9, 86.5] |
| Gemma-26B | no tools | 11–20 | 57 | 19.3 [9.3, 31.2] | 28.2 [14.7, 45.0] | 57.1 [42.2, 72.2] |
| Gemma-26B | no tools | 21–40 | 51 | 13.7 [0.0, 31.2] | 15.7 [0.0, 33.3] | 34.1 [13.3, 58.8] |
| Gemma-26B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 3.3 [0.0, 7.7] | 27.1 [5.7, 47.6] |
| Gemma-26B | tools, plain | 1–5 | 63 | 50.8 [30.7, 73.0] | 59.1 [37.9, 82.0] | 59.1 [37.9, 82.0] |
| Gemma-26B | tools, plain | 6–10 | 81 | 30.9 [12.5, 48.5] | 36.8 [20.3, 52.3] | 37.2 [20.6, 52.7] |
| Gemma-26B | tools, plain | 11–20 | 57 | 5.3 [0.0, 18.8] | 10.3 [0.0, 27.5] | 10.5 [0.0, 27.7] |
| Gemma-26B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 4.7 [0.0, 11.1] | 5.8 [0.0, 14.4] |
| Gemma-26B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Gemma-26B | tools, steered | 1–5 | 63 | 46.0 [25.8, 66.7] | 59.2 [41.5, 75.6] | 59.2 [41.5, 75.6] |
| Gemma-26B | tools, steered | 6–10 | 81 | 29.6 [9.3, 50.0] | 35.1 [16.4, 53.7] | 36.0 [17.6, 54.2] |
| Gemma-26B | tools, steered | 11–20 | 57 | 5.3 [0.0, 18.8] | 10.0 [0.0, 27.2] | 10.3 [0.0, 27.5] |
| Gemma-26B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 4.8 [0.0, 11.6] | 4.8 [0.0, 11.6] |
| Gemma-26B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 15.9 [5.8, 29.8] | 19.6 [9.0, 33.8] | 19.8 [9.4, 33.9] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 29.6 [14.0, 40.6] | 36.2 [20.1, 47.5] | 38.2 [23.3, 48.5] |
| Qwen3.5-9B | no tools | 11–20 | 57 | 7.0 [0.0, 17.5] | 8.5 [1.1, 19.2] | 23.1 [11.4, 35.2] |
| Qwen3.5-9B | no tools | 21–40 | 51 | 0.0 [0.0, 0.0] | 2.2 [0.1, 7.2] | 5.2 [1.8, 11.0] |
| Qwen3.5-9B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 0.4 [0.0, 0.6] | 1.8 [0.0, 3.7] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 55.6 [29.0, 80.4] | 69.6 [51.3, 87.0] | 69.6 [51.3, 87.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 28.4 [10.7, 46.2] | 46.0 [27.1, 64.8] | 46.6 [28.1, 65.0] |
| Qwen3.5-9B | tools, plain | 11–20 | 57 | 5.3 [0.0, 14.8] | 8.0 [2.0, 17.4] | 8.5 [2.1, 18.1] |
| Qwen3.5-9B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 6.6 [0.9, 15.6] | 6.6 [0.9, 15.6] |
| Qwen3.5-9B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 39.7 [21.7, 57.9] | 49.4 [38.9, 60.8] | 49.4 [38.9, 60.8] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 30.9 [11.1, 50.0] | 39.5 [20.4, 57.7] | 40.1 [21.6, 57.9] |
| Qwen3.5-9B | tools, steered | 11–20 | 57 | 1.8 [0.0, 6.2] | 2.7 [0.0, 7.5] | 2.7 [0.0, 7.5] |
| Qwen3.5-9B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 0.8 [0.0, 2.1] | 0.8 [0.0, 2.1] |
| Qwen3.5-9B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 61.9 [37.5, 84.2] | 67.4 [45.7, 87.6] | 67.4 [45.7, 87.6] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 64.2 [41.7, 82.7] | 69.5 [49.4, 85.8] | 74.8 [59.3, 87.3] |
| Qwen3.6-35B | no tools | 11–20 | 57 | 12.3 [3.2, 24.1] | 20.5 [6.9, 38.0] | 56.4 [43.9, 67.2] |
| Qwen3.6-35B | no tools | 21–40 | 51 | 3.9 [0.0, 14.3] | 5.8 [0.0, 21.2] | 25.8 [7.0, 48.3] |
| Qwen3.6-35B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 2.0 [0.0, 4.0] | 18.8 [1.2, 40.2] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 71.4 [56.1, 85.2] | 82.9 [72.1, 91.2] | 82.9 [72.1, 91.2] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 50.6 [24.4, 73.8] | 62.3 [41.4, 80.6] | 62.9 [42.6, 80.7] |
| Qwen3.6-35B | tools, plain | 11–20 | 57 | 3.5 [0.0, 12.5] | 4.5 [0.0, 13.2] | 6.4 [0.7, 15.9] |
| Qwen3.6-35B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 9.0 [0.0, 22.0] | 9.0 [0.0, 22.0] |
| Qwen3.6-35B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 81.0 [63.8, 96.3] | 91.9 [82.5, 98.3] | 91.9 [82.5, 98.3] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 51.9 [25.8, 74.4] | 64.8 [44.4, 82.2] | 65.4 [45.7, 82.3] |
| Qwen3.6-35B | tools, steered | 11–20 | 57 | 8.8 [0.0, 24.1] | 10.6 [0.9, 25.9] | 10.6 [0.9, 25.9] |
| Qwen3.6-35B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 10.6 [0.0, 24.8] | 10.6 [0.0, 24.8] |
| Qwen3.6-35B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Claude Haiku 4.5 | no tools | 1–5 | 21 | 52.4 [20.8, 84.2] | 59.9 [29.3, 90.7] | 59.9 [29.3, 90.7] |
| Claude Haiku 4.5 | no tools | 6–10 | 27 | 66.7 [39.1, 87.0] | 75.2 [51.8, 91.1] | 82.0 [63.8, 93.9] |
| Claude Haiku 4.5 | no tools | 11–20 | 19 | 26.3 [9.1, 47.4] | 37.8 [17.4, 63.2] | 67.5 [55.4, 78.8] |
| Claude Haiku 4.5 | no tools | 21–40 | 17 | 17.6 [0.0, 41.2] | 17.6 [0.0, 41.2] | 43.8 [22.7, 66.6] |
| Claude Haiku 4.5 | no tools | 41+ | 10 | 10.0 [0.0, 23.1] | 10.0 [0.0, 23.1] | 34.4 [3.7, 62.3] |
| Claude Haiku 4.5 | tools | 1–5 | 21 | 81.0 [58.3, 100.0] | 94.9 [87.1, 100.0] | 94.9 [87.1, 100.0] |
| Claude Haiku 4.5 | tools | 6–10 | 27 | 81.5 [63.2, 94.1] | 90.4 [79.3, 98.6] | 90.4 [79.3, 98.6] |
| Claude Haiku 4.5 | tools | 11–20 | 19 | 42.1 [17.6, 70.6] | 46.7 [22.2, 77.1] | 75.9 [61.4, 89.7] |
| Claude Haiku 4.5 | tools | 21–40 | 17 | 17.6 [0.0, 41.2] | 17.9 [0.0, 41.2] | 40.5 [14.5, 68.7] |
| Claude Haiku 4.5 | tools | 41+ | 10 | 10.0 [0.0, 23.1] | 10.0 [0.0, 23.1] | 24.2 [4.4, 47.7] |
| Claude Sonnet 4.6 | no tools | 1–5 | 21 | 57.1 [29.2, 93.8] | 60.3 [30.8, 96.1] | 79.4 [48.6, 100.0] |
| Claude Sonnet 4.6 | no tools | 6–10 | 27 | 70.4 [45.0, 90.0] | 73.6 [49.5, 92.4] | 95.2 [85.1, 100.0] |
| Claude Sonnet 4.6 | no tools | 11–20 | 19 | 10.5 [0.0, 29.4] | 10.5 [0.0, 29.4] | 85.9 [76.7, 96.0] |
| Claude Sonnet 4.6 | no tools | 21–40 | 17 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 56.3 [36.4, 77.8] |
| Claude Sonnet 4.6 | no tools | 41+ | 10 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 47.5 [15.4, 77.0] |
| Claude Sonnet 4.6 | tools | 1–5 | 21 | 76.2 [52.6, 100.0] | 76.2 [52.6, 100.0] | 76.2 [52.6, 100.0] |
| Claude Sonnet 4.6 | tools | 6–10 | 27 | 81.5 [63.6, 96.3] | 81.9 [64.7, 96.3] | 81.9 [64.7, 96.3] |
| Claude Sonnet 4.6 | tools | 11–20 | 19 | 42.1 [17.6, 72.2] | 65.8 [49.6, 82.9] | 65.8 [49.6, 82.9] |
| Claude Sonnet 4.6 | tools | 21–40 | 17 | 11.8 [0.0, 27.8] | 22.8 [5.8, 41.6] | 27.9 [7.7, 47.6] |
| Claude Sonnet 4.6 | tools | 41+ | 10 | 0.0 [0.0, 0.0] | 4.9 [0.0, 12.2] | 8.7 [1.5, 20.7] |

#### Plan length of the valid delivered plans

| model | arm | valid plans | mean length | mean reference | median ratio | shorter / equal / longer | max ratio | same length as the tool's plan |
|---|---|---|---|---|---|---|---|---|
| Claude Haiku 4.5 | no tools | 22 / 100 | 8.55 | 8.41 | 1.00 | 6 / 10 / 6 | 2.00 | 0 / 0 |
| Claude Haiku 4.5 | tools | 95 / 100 | 19.66 | 19.73 | 1.00 | 1 / 91 / 3 | 8.67 | 93 / 95 |
| Claude Sonnet 4.6 | no tools | 29 / 100 | 6.59 | 7.03 | 1.00 | 7 / 21 / 1 | 1.50 | 0 / 0 |
| Claude Sonnet 4.6 | tools | 95 / 100 | 23.56 | 18.92 | 1.00 | 4 / 85 / 6 | 61.40 | 94 / 95 |
| Gemma-26B | no tools | 162 / 300 | 10.48 | 14.17 | 1.00 | 50 / 97 / 15 | 2.00 | 0 / 0 |
| Gemma-26B | tools, plain | 277 / 300 | 16.89 | 16.81 | 1.00 | 5 / 259 / 13 | 1.21 | 269 / 277 |
| Gemma-26B | tools, steered | 286 / 300 | 17.38 | 17.35 | 1.00 | 4 / 270 / 12 | 1.07 | 280 / 286 |
| Qwen3.5-9B | no tools | 128 / 300 | 9.75 | 12.44 | 1.00 | 29 / 79 / 20 | 1.67 | 0 / 0 |
| Qwen3.5-9B | tools, plain | 276 / 300 | 15.54 | 15.57 | 1.00 | 8 / 260 / 8 | 1.07 | 272 / 276 |
| Qwen3.5-9B | tools, steered | 272 / 300 | 15.59 | 15.59 | 1.00 | 6 / 258 / 8 | 1.11 | 268 / 272 |
| Qwen3.6-35B | no tools | 207 / 300 | 13.05 | 14.11 | 1.00 | 58 / 109 / 40 | 5.20 | 0 / 0 |
| Qwen3.6-35B | tools, plain | 235 / 300 | 15.25 | 15.36 | 1.00 | 11 / 217 / 7 | 1.29 | 215 / 216 |
| Qwen3.6-35B | tools, steered | 263 / 300 | 15.32 | 15.21 | 1.00 | 4 / 249 / 10 | 8.67 | 258 / 263 |
<!-- END GENERATED: RQ1-CONTROL-METRICS -->

## Claude run — Haiku 5.5 and Sonnet 5.5, tools against no tools, five tasks (added 2026-11-26; registered, `reference/frontier55_prereg.md`; in tex as Table `tab:claude`, this PR, branch `paper/claude-section`)

> **Mark added 2026-12-02 (nothing below is rewritten):** this is the direct-API Claude run. Its table left the paper on 2026-12-02 (branch `paper/hub-frontier-table`): the paper's frontier rows are now the block "Hosted frontier runs" below, by Omer's decision of 2026-12-01. The figures here stay the frozen record of this run.

Provenance: `tools/reanalysis/frontier55.py` at package hash `0cbb69b7…`, frozen before
any row was read, run on `results/frontier55/` (2 models by 2 arms by 4,560 trials =
18,240; every request on 2026-11-26 UTC; spend 20.25 dollars for Haiku 5.5 and 294.49
for Sonnet 5.5). Readout: `reference/frontier55_readout.md`. A separate corpus: never
pooled with, ranked against or tested against the open models, the old Claude runs
(Haiku 4.5, Sonnet 4.6) or the pilot.

- **Quote this for the frontier models** (registration, section 8, rule 1): the rate of
  each arm, tools minus no tools with its interval and label, the verdict errors, the
  tool choice and the tool-right-answer-wrong share. The old Claude runs' figures (for
  example "22 to 29%" unaided solve) are an earlier record for the supplement and are
  **not** figures of these models.
- **State with every Claude row** the conditions that differ from the open models
  (registration, section 3): provider-default temperature; a window of about one
  million tokens; the output cap counted in the provider's tokens; hosted weights; the
  no-tools arm batched and the tool arm live; the tools run on the laptop.
- **Do NOT** rank a Claude model against an open model, pool the two Claude models, or
  set these rates beside the old Claude runs as one experiment.
- **Simulate, when quoted:** with tools most of Haiku 5.5's final answers are the trace
  written as prose (204 of 300 hold no JSON), which the registered grade does not
  accept; that count is a post hoc description of the answers' layout, not a registered
  figure (readout, section 5).
- One tripwire fired and was audited (six notes between tool calls in Sonnet's tool arm,
  for which the provider reports zero thinking tokens); the audit is at the top of the
  generated block. No refusal, no error row, no row cut by storage, no cell VOID.

<!-- BEGIN GENERATED: FRONTIER55 (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/frontier55.py` (live mode, package hash `0cbb69b7f810...`). The registered analysis of `development/reference/frontier55_prereg.md`. Two hosted models, Claude Haiku 5.5 and Claude Sonnet 5.5; two arms, no tools and tools offered; five tasks. A separate corpus: these rows are not pooled with, ranked against or tested against any other run. The grade is the final answer as the model wrote it: on solve and simulate the matched run's registered grade, on the three validation tasks the rerun's frozen grade. Error rows and refusals are wrong and stay in the denominator. Intervals are 95% domain-cluster bootstrap. The conditions that differ from the open models (section 3 of the registration) are stated wherever these rows are shown. Solve plans of the stored table checked on the validator route before any new plan: 740; plans validated in all: 1149.*

**Tripwires that fired and were audited:** T8:claude-sonnet-5-5:tools: claude-sonnet-5-5 tools: 6 notes between tool calls were returned and no usage block reports a thinking-token count. If the provider does not report thinking tokens separately, this fires by design. The audit must establish three things from the sidecar: that the notes are present, that no usage field of any turn counts them apart, and so that the notes' tokens are inside the output tokens. The count of section 5 is then reported as "not separable", with the number of notes (audit: Audited 2026-11-26 from the sidecars (development/reference/frontier55_t8_audit/audit.py; its output is filed beside it). (1) The notes are present: 6 thinking blocks in 6 of the 4,560 tool trials of Sonnet 5.5, each in the second turn of its trial, 122 to 212 characters long (1,049 characters in all). No other folder holds one. (2) The provider does report a separate count: every one of the 9,167 turns of this folder has usage.output_tokens_details.thinking_tokens, and it is 0 on every turn, the six turns with a note included. The analysis reads that field (any usage field whose name holds 'thinking', at any depth), so the zero is the provider's figure and not a misread field. (3) So the tokens of the six notes are not counted apart by the provider; they can only be inside the output tokens of their turns (358 to 2,424 output tokens per such turn). The count of section 5, 'for Sonnet, the thinking tokens between tool calls', is therefore reported as not separable, with the number of notes (6) and their length in characters. The notes were passed back unchanged in the next request of each trial (the analysis's own check, which did not halt). Six short notes in 4,560 trials cannot move a rate; no grade depends on them.)

**Readings that would be wrong, named in advance (section 5):** "the unaided model is as good as the tools" from an interval that includes 0; any ranking of a Claude model against an open model; a pooled figure over the two models; a comparison of this run's rates with the old Claude runs as if they were the same experiment.

#### Claude run: RQ1, right answers per arm

Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | task | arm | right / trials, rate [95% interval] |
|---|---|---|---|
| claude-haiku-5-5 | solve | no tools | 221/300, 73.7 [60.0, 85.7] |
| claude-haiku-5-5 | solve | tools | 285/300, 95.0 [89.0, 99.3] |
| claude-haiku-5-5 | validate_domain | no tools | 297/360, 82.5 [70.6, 92.2] |
| claude-haiku-5-5 | validate_domain | tools | 360/360, 100.0 [100.0, 100.0] |
| claude-haiku-5-5 | validate_problem | no tools | 530/600, 88.3 [83.5, 92.7] |
| claude-haiku-5-5 | validate_problem | tools | 583/600, 97.2 [95.5, 98.7] |
| claude-haiku-5-5 | validate_plan | no tools | 2828/3000, 94.3 [91.3, 96.9] |
| claude-haiku-5-5 | validate_plan | tools | 2853/3000, 95.1 [91.8, 98.0] |
| claude-haiku-5-5 | simulate | no tools | 124/300, 41.3 [26.0, 57.3] |
| claude-haiku-5-5 | simulate | tools | 63/300, 21.0 [11.7, 32.0] |
| claude-sonnet-5-5 | solve | no tools | 282/300, 94.0 [87.3, 99.3] |
| claude-sonnet-5-5 | solve | tools | 291/300, 97.0 [94.7, 99.0] |
| claude-sonnet-5-5 | validate_domain | no tools | 359/360, 99.7 [99.2, 100.0] |
| claude-sonnet-5-5 | validate_domain | tools | 360/360, 100.0 [100.0, 100.0] |
| claude-sonnet-5-5 | validate_problem | no tools | 574/600, 95.7 [94.0, 97.3] |
| claude-sonnet-5-5 | validate_problem | tools | 597/600, 99.5 [98.5, 100.0] |
| claude-sonnet-5-5 | validate_plan | no tools | 2971/3000, 99.0 [97.9, 99.8] |
| claude-sonnet-5-5 | validate_plan | tools | 2983/3000, 99.4 [98.5, 100.0] |
| claude-sonnet-5-5 | simulate | no tools | 165/300, 55.0 [41.7, 68.3] |
| claude-sonnet-5-5 | simulate | tools | 139/300, 46.3 [33.0, 60.0] |

#### Claude run: RQ1, tools minus no tools

Points, paired on the trial (task, domain, problem, plan label, wording). The sign-flip p is exact over the 20 domains, Holm-adjusted across the five tasks of a model. 10 contrasts. Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | no tools wrong, tools right | no tools right, tools wrong |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | solve | 300 | +21.3 [+7.7, +36.3] | tools ahead | 0.0112 | 0.0223 | 76 | 12 |
| claude-haiku-5-5 | validate_domain | 360 | +17.5 [+7.8, +29.4] | tools ahead | 0.000488 | 0.00195 | 63 | 0 |
| claude-haiku-5-5 | validate_problem | 600 | +8.8 [+4.2, +14.0] | tools ahead | 0.00101 | 0.00302 | 58 | 5 |
| claude-haiku-5-5 | validate_plan | 3000 | +0.8 [-1.6, +3.0] | no difference shown | 0.527 | 0.527 | 118 | 93 |
| claude-haiku-5-5 | simulate | 300 | -20.3 [-30.7, -11.0] | no tools ahead | 0.000305 | 0.00153 | 4 | 65 |
| claude-sonnet-5-5 | solve | 300 | +3.0 [-3.0, +10.7] | no difference shown | 0.477 | 1 | 18 | 9 |
| claude-sonnet-5-5 | validate_domain | 360 | +0.3 [+0.0, +0.8] | no difference shown | 1 | 1 | 1 | 0 |
| claude-sonnet-5-5 | validate_problem | 600 | +3.8 [+2.2, +5.7] | tools ahead | 0.000977 | 0.00488 | 24 | 1 |
| claude-sonnet-5-5 | validate_plan | 3000 | +0.4 [-0.5, +1.6] | no difference shown | 0.633 | 1 | 28 | 16 |
| claude-sonnet-5-5 | simulate | 300 | -8.7 [-17.0, +0.0] | no difference shown | 0.0779 | 0.312 | 12 | 38 |

#### Claude run: verdict errors on the validation tasks

Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | task | arm | valid inputs | called invalid | no verdict | of which error rows | invalid inputs | called valid | no verdict | of which error rows |
|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | validate_domain | no tools | 300 | 49 | 0 | 0 | 60 | 14 | 0 | 0 |
| claude-haiku-5-5 | validate_domain | tools | 300 | 0 | 0 | 0 | 60 | 0 | 0 | 0 |
| claude-haiku-5-5 | validate_problem | no tools | 300 | 25 | 0 | 0 | 300 | 45 | 0 | 0 |
| claude-haiku-5-5 | validate_problem | tools | 300 | 1 | 0 | 0 | 300 | 16 | 0 | 0 |
| claude-haiku-5-5 | validate_plan | no tools | 1500 | 105 | 0 | 0 | 1500 | 67 | 0 | 0 |
| claude-haiku-5-5 | validate_plan | tools | 1500 | 56 | 43 | 0 | 1500 | 11 | 37 | 0 |
| claude-sonnet-5-5 | validate_domain | no tools | 300 | 0 | 0 | 0 | 60 | 1 | 0 | 0 |
| claude-sonnet-5-5 | validate_domain | tools | 300 | 0 | 0 | 0 | 60 | 0 | 0 | 0 |
| claude-sonnet-5-5 | validate_problem | no tools | 300 | 0 | 0 | 0 | 300 | 26 | 0 | 0 |
| claude-sonnet-5-5 | validate_problem | tools | 300 | 0 | 0 | 0 | 300 | 3 | 0 | 0 |
| claude-sonnet-5-5 | validate_plan | no tools | 1500 | 19 | 0 | 0 | 1500 | 10 | 0 | 0 |
| claude-sonnet-5-5 | validate_plan | tools | 1500 | 12 | 1 | 0 | 1500 | 0 | 4 | 0 |

#### Claude run: RQ2, which tool was called (tool arm)

The classes of `tools/reanalysis/rq23_metrics.py`. A refusal, a pause and an unknown stop hold no tool calls; such a row is left out of the classes and counted beside them. The interval of a share is over the domains its trials reach, as for the open models; k is printed where it is under 20. Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | task | trials | no call | right only | right + other | other only | error rows left out | exactly the right tool, share of the classed trials [95% interval] | solve: called the other planner | solve: right planner + a plan check only |
|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | solve | 300 | 2 | 259 | 35 | 4 | 0 (–) | 86.3 [80.0, 92.3] | 12 | 21 |
| claude-haiku-5-5 | validate_domain | 360 | 0 | 360 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| claude-haiku-5-5 | validate_problem | 600 | 0 | 385 | 215 | 0 | 0 (–) | 64.2 [57.7, 70.2] | 0 | 0 |
| claude-haiku-5-5 | validate_plan | 3000 | 116 | 2584 | 295 | 5 | 0 (–) | 86.1 [81.8, 89.9] | 0 | 0 |
| claude-haiku-5-5 | simulate | 300 | 0 | 300 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| claude-sonnet-5-5 | solve | 300 | 1 | 274 | 22 | 3 | 0 (–) | 91.3 [84.7, 96.7] | 5 | 19 |
| claude-sonnet-5-5 | validate_domain | 360 | 0 | 360 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| claude-sonnet-5-5 | validate_problem | 600 | 0 | 572 | 28 | 0 | 0 (–) | 95.3 [93.5, 97.2] | 0 | 0 |
| claude-sonnet-5-5 | validate_plan | 3000 | 5 | 2963 | 32 | 0 | 0 (–) | 98.8 [98.0, 99.4] | 0 | 0 |
| claude-sonnet-5-5 | simulate | 300 | 0 | 297 | 3 | 0 | 0 (–) | 99.0 [97.3, 100.0] | 0 | 0 |

#### Claude run: RQ3, tool right and final answer wrong (tool arm)

Of the trials where the right tool returned the right result (the stored harness grade of the tool row, as for the open models), the trials whose final answer is wrong under the registered grade. A refusal, a pause and an unknown stop are left out of the set and counted beside it. "Tool right" is the run-time check of the open models' definition, which credits a trial when any call returned the right result, including a call to a tool other than the task's own. The interval of a share is over the domains its trials reach, as for the open models; k is printed where it is under 20. Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | task | trials | tool right | answer wrong | share [95% interval] | how the wrong answers ended | error rows left out |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | solve | 300 | 294 | 15 | 5.1 [0.7, 11.4] | no_plan_extracted 1; plan_invalid 14 | 0 |
| claude-haiku-5-5 | validate_domain | 360 | 360 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| claude-haiku-5-5 | validate_problem | 600 | 588 | 5 | 0.9 [0.3, 1.5] | verdict_stated_wrong 5 | 0 |
| claude-haiku-5-5 | validate_plan | 3000 | 2815 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| claude-haiku-5-5 | simulate | 300 | 286 | 223 | 78.0 [66.0, 88.0] | format_parse_fail 194; stopped at the cap with an answer 16; trajectory_mismatch 13 | 0 |
| claude-sonnet-5-5 | solve | 300 | 299 | 9 | 3.0 [1.0, 5.3] | no_plan_extracted 5; plan_invalid 4 | 0 |
| claude-sonnet-5-5 | validate_domain | 360 | 360 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| claude-sonnet-5-5 | validate_problem | 600 | 597 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| claude-sonnet-5-5 | validate_plan | 3000 | 2983 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| claude-sonnet-5-5 | simulate | 300 | 296 | 157 | 53.0 [39.0, 66.7] | format_parse_fail 52; stopped at the cap with an answer 21; trajectory_mismatch 84 | 0 |

#### Claude run: how the trials ended (descriptive)

A final turn that reached the output cap holding a note and no answer text is counted under "stopped at the cap with no answer", the label the same event gets for the open models. Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | arm | task | right by wording | stopped at the output cap | of which with no answer | of which the harness labelled think_overflow | loop exhausted | refused for length | refusals | other error rows | cut by storage | final answers no reader read |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | no tools | solve | v11 72/100; v12 73/100; v13 76/100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 1 |
| claude-haiku-5-5 | no tools | validate_domain | v11 99/120; v12 97/120; v13 101/120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | no tools | validate_problem | v11 178/200; v12 177/200; v13 175/200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | no tools | validate_plan | v11 937/1000; v12 943/1000; v13 948/1000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | no tools | simulate | v11 49/100; v12 33/100; v13 42/100 | 86 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | tools | solve | v11 93/100; v12 97/100; v13 95/100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 3 |
| claude-haiku-5-5 | tools | validate_domain | v11 120/120; v12 120/120; v13 120/120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | tools | validate_problem | v11 194/200; v12 196/200; v13 193/200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-haiku-5-5 | tools | validate_plan | v11 957/1000; v12 943/1000; v13 953/1000 | 79 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 1 |
| claude-haiku-5-5 | tools | simulate | v11 26/100; v12 10/100; v13 27/100 | 18 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | no tools | solve | v11 96/100; v12 94/100; v13 92/100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_domain | v11 119/120; v12 120/120; v13 120/120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_problem | v11 192/200; v12 190/200; v13 192/200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_plan | v11 992/1000; v12 988/1000; v13 991/1000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | no tools | simulate | v11 59/100; v12 44/100; v13 62/100 | 85 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 1 |
| claude-sonnet-5-5 | tools | solve | v11 99/100; v12 99/100; v13 93/100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 2 |
| claude-sonnet-5-5 | tools | validate_domain | v11 120/120; v12 120/120; v13 120/120 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | tools | validate_problem | v11 199/200; v12 199/200; v13 199/200 | 0 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | tools | validate_plan | v11 995/1000; v12 994/1000; v13 994/1000 | 5 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |
| claude-sonnet-5-5 | tools | simulate | v11 53/100; v12 35/100; v13 51/100 | 23 | 0 | 0 | 0 | 0 | 0 | 0 (–) | 0 | 0 |

#### Claude run: turns and tokens per trial (descriptive)

From the sidecar, every trial counted, the error rows included. Input and output tokens are summed over the turns of a trial; the output tokens include Sonnet's notes between tool calls. Per model and task, never pooled over models or tasks. Trials per model and arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| model | arm | task | turns, mean (max) | input tokens, mean | output tokens, mean | thinking tokens between tool calls, total | notes (thinking blocks) | trials with a note | tool calls | tool calls flagged as errors | trials with a tool call |
|---|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | no tools | solve | 1.00 (1) | 1627 | 985 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-haiku-5-5 | no tools | validate_domain | 1.00 (1) | 1108 | 603 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-haiku-5-5 | no tools | validate_problem | 1.00 (1) | 1586 | 615 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-haiku-5-5 | no tools | validate_plan | 1.00 (1) | 1899 | 945 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-haiku-5-5 | no tools | simulate | 1.00 (1) | 2046 | 3728 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-haiku-5-5 | tools | solve | 2.12 (7) | 17614 | 2207 | 0 | 0 | 0 | 354 | 0 | 298 |
| claude-haiku-5-5 | tools | validate_domain | 2.01 (3) | 13987 | 1199 | 0 | 0 | 0 | 371 | 0 | 360 |
| claude-haiku-5-5 | tools | validate_problem | 2.13 (6) | 17178 | 2169 | 0 | 0 | 0 | 868 | 0 | 600 |
| claude-haiku-5-5 | tools | validate_plan | 1.97 (3) | 20248 | 2295 | 0 | 0 | 0 | 3215 | 0 | 2884 |
| claude-haiku-5-5 | tools | simulate | 2.01 (3) | 54343 | 3977 | 0 | 0 | 0 | 307 | 0 | 300 |
| claude-sonnet-5-5 | no tools | solve | 1.00 (1) | 1627 | 745 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_domain | 1.00 (1) | 1108 | 637 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_problem | 1.00 (1) | 1586 | 401 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | no tools | validate_plan | 1.00 (1) | 1899 | 634 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | no tools | simulate | 1.00 (1) | 2046 | 3598 | 0 | 0 | 0 | 0 | 0 | 0 |
| claude-sonnet-5-5 | tools | solve | 2.09 (4) | 16995 | 2038 | 0 | 3 | 3 | 326 | 0 | 299 |
| claude-sonnet-5-5 | tools | validate_domain | 2.00 (2) | 13898 | 1120 | 0 | 0 | 0 | 360 | 0 | 360 |
| claude-sonnet-5-5 | tools | validate_problem | 2.01 (3) | 15356 | 1595 | 0 | 2 | 2 | 630 | 0 | 600 |
| claude-sonnet-5-5 | tools | validate_plan | 2.00 (4) | 17807 | 1917 | 0 | 0 | 0 | 3049 | 0 | 2995 |
| claude-sonnet-5-5 | tools | simulate | 2.01 (3) | 54067 | 4279 | 0 | 1 | 1 | 303 | 0 | 300 |

#### Claude run: rows cut by storage (registered expectation: none)

| model | arm | task | domain | problem | plan label | wording | characters | graded from | right |
|---|---|---|---|---|---|---|---|---|---|
| – | – | – | – | – | – | – | – | none | – |

#### Claude run: the same-day rule (section 6)

Both arms of a model count as the same day when the batch was sent and every tool trial was requested on one UTC date.

| model | batch sent (UTC date: trials) | batch ended (UTC date: trials) | tool trials | tool trials requested on a later date | share | same day |
|---|---|---|---|---|---|---|
| claude-haiku-5-5 | 2026-11-26 4560 | 2026-11-26 4560 | 4560 | 0 | 0.0% | yes |
| claude-sonnet-5-5 | 2026-11-26 4560 | 2026-11-26 4560 | 4560 | 0 | 0.0% | yes |

#### Claude run: failed batch items (section 6)

The batches of each no-tools folder in the order sent. Items that failed are sent again once, in a second batch; a model is run again when more than 1% of the arm's rows come from a third or later batch, or when the first batch expired as a whole.

| model | batch | requests | succeeded | errored | canceled | expired | rows in the folder |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | 1 (msgbatch_01P2zJGnqFsAQadU2qZWKHPg) | 4560 | 4560 | 0 | 0 | 0 | 4560 |
| claude-sonnet-5-5 | 1 (msgbatch_01VKEaEPUmdUHb5swNcH2Cx5) | 4560 | 4560 | 0 | 0 | 0 | 4560 |

| model | rows from a third or later batch | run again above |
|---|---|---|
| claude-haiku-5-5 | 0 | 45.6 |
| claude-sonnet-5-5 | 0 | 45.6 |

#### Claude run: corpus and apparatus

Rows per folder as read by the rerun's frozen loader, and what the sidecar shows of how each folder was collected. A folder is VOID above 1% error rows that are not refusals. The two per-folder counts of refusals and of error rows are bookkeeping for the VOID rule; the reported counts are the ones per model, arm and task in the table of how the trials ended.

| folder | read from | rows | refusals (bookkeeping for the VOID rule) | error rows that are not refusals (bookkeeping for the VOID rule) | VOID above | cut by storage | half-written lines (rows, sidecar) | sidecar lines of abandoned tries |
|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5_no-tools | /Users/omereliyahu/personal/pddl-copilot-experiments/results/frontier55/claude-haiku-5-5_no-tools | 4560 | 0 | 0 (–) | 45.6 | 0 | 0, 0 | 0 |
| claude-haiku-5-5_tools | /Users/omereliyahu/personal/pddl-copilot-experiments/results/frontier55/claude-haiku-5-5_tools | 4560 | 0 | 0 (–) | 45.6 | 0 | 0, 0 | 0 |
| claude-sonnet-5-5_no-tools | /Users/omereliyahu/personal/pddl-copilot-experiments/results/frontier55/claude-sonnet-5-5_no-tools | 4560 | 0 | 0 (–) | 45.6 | 0 | 0, 0 | 0 |
| claude-sonnet-5-5_tools | /Users/omereliyahu/personal/pddl-copilot-experiments/results/frontier55/claude-sonnet-5-5_tools | 4560 | 0 | 0 (–) | 45.6 | 0 | 0, 0 | 0 |

| folder | model ids returned | request dates (UTC date: requests) | requests | API version sent | SDK | hosts | cache tokens | notes returned / passed back unchanged | other content blocks | tools commit, validator, tool-list sha256 (run manifest) |
|---|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5_no-tools | claude-haiku-5-5 | 2026-11-26 4560 | 4560 | 2023-06-01 | 0.109.2 | – | 0 | 0 / 0 | – | – |
| claude-haiku-5-5_tools | claude-haiku-5-5 | 2026-11-26 9154 | 9154 | 2023-06-01 | 0.109.2 | api.anthropic.com | 0 | 0 / 0 | – | 5e4f9c0, 0.1.5, dd14507890d3... |
| claude-sonnet-5-5_no-tools | claude-sonnet-5-5 | 2026-11-26 4560 | 4560 | 2023-06-01 | 0.109.2 | – | 0 | 0 / 0 | – | – |
| claude-sonnet-5-5_tools | claude-sonnet-5-5 | 2026-11-26 9167 | 9167 | 2023-06-01 | 0.109.2 | api.anthropic.com | 0 | 6 / 6 | – | 5e4f9c0, 0.1.5, dd14507890d3... |
<!-- END GENERATED: FRONTIER55 -->

## Hosted frontier runs — GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5 through one gateway, tools against no tools, five tasks (added 2026-12-02; registered, `reference/hosted_gpt_qwen_prereg.md` on the local runner branches; in tex as Table `tab:frontier`, branch `paper/hub-frontier-table`)

Provenance: the frozen analysis of the hosted runs at package hash `8353f75e…` (frozen
2026-12-02 before any row was read; the analysis code and its output are kept outside
this repository for now), run on Runs A, C, D and E: 4 models by 2 arms by 4,560
trials = 36,480, every request on 2026-12-02 UTC. No tripwire fired. No run left out,
no error row, no cell VOID. Dollars at list prices: GPT 196.87, Gemini 423.24, Haiku
21.56, Sonnet 347.37 (the gateway's own cost figures: 137.51, 316.67, 14.94, 169.50).
Run B (the hosted Qwen3.6-35B) is not complete and Run F (Opus 5.5) is not run; neither
is in the tables below. The figures of A, C, D and E do not change when B is added.

- **Quote this for the frontier models in the paper** (Omer, 2026-12-01 and 2026-12-02):
  the paper's frontier rows, the Claude rows included, are these. The direct-API Claude
  run (block "Claude run" above) is no longer in the paper's table.
- **Each model is its own corpus.** Never pool the four, rank them, or test one against
  another or against an open model. In the paper they stand side by side as a block.
- **State with every row** the conditions that differ from the open models: reached
  through one inference gateway, live requests in both arms; provider-default
  temperature and thinking; hosted weights; the registered output cap applies to the
  visible answer and an answer over it is wrong whatever it holds (counted in its own
  column below).
- **Holding after Holm** (five tasks of a model): GPT validate_problem +11.2; Haiku
  validate_domain +10.6 and validate_problem +5.8. **Interval excludes zero, not after
  Holm:** GPT validate_domain +22.8; Gemini validate_domain +7.2; Sonnet
  validate_problem +1.5. No difference shown on the other 14.
- **Simulate, when quoted:** answers over the visible cap, no tools / tools, of 300: GPT
  66 / 50; Gemini 80 / 62; Haiku 92 / 61; Sonnet 102 / 72. They are wrong by the
  registered rule and are a large part of the misses on that task.
- **Stale after this block:** "tools help Haiku on solve" (+21.3) and "no tools is ahead
  for Haiku on simulate" (-20.3) are figures of the direct-API run, not of these rows
  (here: solve -3.3, simulate +0.0, no difference shown).
- The open-weight models hosted on the same gateway are a separate analysis (package
  `729e7e61…`), still running; their block is added when it is run.

*The tables below are the registered output of the frozen analysis for Runs A, C, D and
E, copied without change (the sections on apparatus, tokens, dates and storage are in
the output file and are left out here).*

#### Hosted runs: RQ1, right answers per arm

Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | model | task | arm | right / trials, rate [95% interval] |
|---|---|---|---|---|
| A | gpt-6.2-sol | solve | no tools | 299/300, 99.7 [99.0, 100.0] |
| A | gpt-6.2-sol | solve | tools | 298/300, 99.3 [98.3, 100.0] |
| A | gpt-6.2-sol | validate_domain | no tools | 275/360, 76.4 [59.7, 91.1] |
| A | gpt-6.2-sol | validate_domain | tools | 357/360, 99.2 [97.5, 100.0] |
| A | gpt-6.2-sol | validate_problem | no tools | 532/600, 88.7 [80.7, 95.7] |
| A | gpt-6.2-sol | validate_problem | tools | 599/600, 99.8 [99.5, 100.0] |
| A | gpt-6.2-sol | validate_plan | no tools | 2953/3000, 98.4 [96.2, 99.8] |
| A | gpt-6.2-sol | validate_plan | tools | 2957/3000, 98.6 [96.1, 100.0] |
| A | gpt-6.2-sol | simulate | no tools | 211/300, 70.3 [56.0, 83.3] |
| A | gpt-6.2-sol | simulate | tools | 198/300, 66.0 [53.7, 78.3] |
| C | gemini-3.1-pro-preview | solve | no tools | 299/300, 99.7 [99.0, 100.0] |
| C | gemini-3.1-pro-preview | solve | tools | 299/300, 99.7 [99.0, 100.0] |
| C | gemini-3.1-pro-preview | validate_domain | no tools | 334/360, 92.8 [84.7, 99.4] |
| C | gemini-3.1-pro-preview | validate_domain | tools | 360/360, 100.0 [100.0, 100.0] |
| C | gemini-3.1-pro-preview | validate_problem | no tools | 590/600, 98.3 [95.7, 100.0] |
| C | gemini-3.1-pro-preview | validate_problem | tools | 599/600, 99.8 [99.5, 100.0] |
| C | gemini-3.1-pro-preview | validate_plan | no tools | 2986/3000, 99.5 [99.0, 99.9] |
| C | gemini-3.1-pro-preview | validate_plan | tools | 2982/3000, 99.4 [98.6, 99.9] |
| C | gemini-3.1-pro-preview | simulate | no tools | 194/300, 64.7 [51.3, 78.0] |
| C | gemini-3.1-pro-preview | simulate | tools | 216/300, 72.0 [60.7, 83.3] |
| D | claude-haiku-5-5 | solve | no tools | 294/300, 98.0 [96.3, 99.3] |
| D | claude-haiku-5-5 | solve | tools | 284/300, 94.7 [88.0, 98.7] |
| D | claude-haiku-5-5 | validate_domain | no tools | 322/360, 89.4 [79.4, 96.9] |
| D | claude-haiku-5-5 | validate_domain | tools | 360/360, 100.0 [100.0, 100.0] |
| D | claude-haiku-5-5 | validate_problem | no tools | 560/600, 93.3 [90.7, 95.8] |
| D | claude-haiku-5-5 | validate_problem | tools | 595/600, 99.2 [98.2, 100.0] |
| D | claude-haiku-5-5 | validate_plan | no tools | 2913/3000, 97.1 [95.1, 98.9] |
| D | claude-haiku-5-5 | validate_plan | tools | 2923/3000, 97.4 [95.6, 99.1] |
| D | claude-haiku-5-5 | simulate | no tools | 144/300, 48.0 [34.0, 62.7] |
| D | claude-haiku-5-5 | simulate | tools | 144/300, 48.0 [34.3, 62.3] |
| E | claude-sonnet-5-5 | solve | no tools | 298/300, 99.3 [98.3, 100.0] |
| E | claude-sonnet-5-5 | solve | tools | 295/300, 98.3 [95.3, 100.0] |
| E | claude-sonnet-5-5 | validate_domain | no tools | 359/360, 99.7 [99.2, 100.0] |
| E | claude-sonnet-5-5 | validate_domain | tools | 360/360, 100.0 [100.0, 100.0] |
| E | claude-sonnet-5-5 | validate_problem | no tools | 588/600, 98.0 [96.8, 99.0] |
| E | claude-sonnet-5-5 | validate_problem | tools | 597/600, 99.5 [98.5, 100.0] |
| E | claude-sonnet-5-5 | validate_plan | no tools | 2977/3000, 99.2 [98.2, 100.0] |
| E | claude-sonnet-5-5 | validate_plan | tools | 2976/3000, 99.2 [98.2, 99.9] |
| E | claude-sonnet-5-5 | simulate | no tools | 170/300, 56.7 [42.3, 70.3] |
| E | claude-sonnet-5-5 | simulate | tools | 148/300, 49.3 [36.7, 62.7] |

#### Hosted runs: RQ1, tools minus no tools

Points, paired on the trial (task, domain, problem, plan label, wording). The sign-flip p is exact over the 20 domains, Holm-adjusted across the five tasks of a run. Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | no tools wrong, tools right | no tools right, tools wrong |
|---|---|---|---|---|---|---|---|---|
| A | solve | 300 | -0.3 [-1.7, +0.7] | no difference shown | 1 | 1 | 1 | 2 |
| A | validate_domain | 360 | +22.8 [+7.8, +39.7] | tools ahead (not after Holm) | 0.0234 | 0.0938 | 85 | 3 |
| A | validate_problem | 600 | +11.2 [+4.2, +19.3] | tools ahead | 0.00781 | 0.0391 | 67 | 0 |
| A | validate_plan | 3000 | +0.1 [-0.3, +0.6] | no difference shown | 0.664 | 1 | 24 | 20 |
| A | simulate | 300 | -4.3 [-9.0, +0.7] | no difference shown | 0.135 | 0.404 | 5 | 18 |
| C | solve | 300 | +0.0 [-1.0, +1.0] | no difference shown | 1 | 1 | 1 | 1 |
| C | validate_domain | 360 | +7.2 [+0.6, +15.3] | tools ahead (not after Holm) | 0.125 | 0.625 | 26 | 0 |
| C | validate_problem | 600 | +1.5 [+0.0, +4.0] | no difference shown | 0.25 | 0.75 | 10 | 1 |
| C | validate_plan | 3000 | -0.1 [-0.5, +0.1] | no difference shown | 0.625 | 1 | 12 | 16 |
| C | simulate | 300 | +7.3 [-0.3, +18.0] | no difference shown | 0.139 | 0.625 | 29 | 7 |
| D | solve | 300 | -3.3 [-9.3, +1.0] | no difference shown | 0.383 | 1 | 4 | 14 |
| D | validate_domain | 360 | +10.6 [+3.1, +20.6] | tools ahead | 0.00195 | 0.00781 | 38 | 0 |
| D | validate_problem | 600 | +5.8 [+3.5, +8.5] | tools ahead | 6.1e-05 | 0.000305 | 38 | 3 |
| D | validate_plan | 3000 | +0.3 [-0.8, +1.3] | no difference shown | 0.606 | 1 | 49 | 39 |
| D | simulate | 300 | +0.0 [-7.3, +9.3] | no difference shown | 1 | 1 | 23 | 23 |
| E | solve | 300 | -1.0 [-4.3, +1.3] | no difference shown | 0.875 | 1 | 2 | 5 |
| E | validate_domain | 360 | +0.3 [+0.0, +0.8] | no difference shown | 1 | 1 | 1 | 0 |
| E | validate_problem | 600 | +1.5 [+0.2, +2.8] | tools ahead (not after Holm) | 0.0742 | 0.371 | 11 | 2 |
| E | validate_plan | 3000 | -0.0 [-1.1, +0.9] | no difference shown | 1 | 1 | 20 | 21 |
| E | simulate | 300 | -7.3 [-15.0, +3.3] | no difference shown | 0.165 | 0.661 | 15 | 37 |

#### Hosted runs: verdict errors on the validation tasks

Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | task | arm | valid inputs | called invalid | no verdict | of which error rows | of which over the visible cap | invalid inputs | called valid | no verdict | of which error rows | of which over the visible cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | validate_domain | no tools | 300 | 81 | 0 | 0 | 0 | 60 | 4 | 0 | 0 | 0 |
| A | validate_domain | tools | 300 | 0 | 3 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| A | validate_problem | no tools | 300 | 64 | 0 | 0 | 0 | 300 | 3 | 1 | 0 | 0 |
| A | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 1 | 0 | 0 | 0 |
| A | validate_plan | no tools | 1500 | 34 | 1 | 0 | 0 | 1500 | 12 | 0 | 0 | 0 |
| A | validate_plan | tools | 1500 | 39 | 0 | 0 | 0 | 1500 | 4 | 0 | 0 | 0 |
| C | validate_domain | no tools | 300 | 26 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| C | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| C | validate_problem | no tools | 300 | 7 | 0 | 0 | 0 | 300 | 3 | 0 | 0 | 0 |
| C | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 0 | 1 | 0 | 0 |
| C | validate_plan | no tools | 1500 | 10 | 0 | 0 | 0 | 1500 | 4 | 0 | 0 | 0 |
| C | validate_plan | tools | 1500 | 12 | 0 | 0 | 0 | 1500 | 6 | 0 | 0 | 0 |
| D | validate_domain | no tools | 300 | 31 | 0 | 0 | 0 | 60 | 7 | 0 | 0 | 0 |
| D | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| D | validate_problem | no tools | 300 | 16 | 0 | 0 | 0 | 300 | 24 | 0 | 0 | 0 |
| D | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 5 | 0 | 0 | 0 |
| D | validate_plan | no tools | 1500 | 50 | 0 | 0 | 0 | 1500 | 37 | 0 | 0 | 0 |
| D | validate_plan | tools | 1500 | 49 | 0 | 0 | 8 | 1500 | 9 | 0 | 0 | 11 |
| E | validate_domain | no tools | 300 | 1 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| E | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| E | validate_problem | no tools | 300 | 0 | 0 | 0 | 0 | 300 | 12 | 0 | 0 | 0 |
| E | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 3 | 0 | 0 | 0 |
| E | validate_plan | no tools | 1500 | 3 | 0 | 0 | 0 | 1500 | 17 | 3 | 0 | 0 |
| E | validate_plan | tools | 1500 | 9 | 0 | 0 | 8 | 1500 | 2 | 0 | 0 | 5 |

#### Hosted runs: RQ2, which tool was called (tool arm)

The classes of `tools/reanalysis/rq23_metrics.py`. An error row holds no tool calls; it is left out of the classes and counted beside them. Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | task | trials | no call | right only | right + other | other only | error rows left out | exactly the right tool, share of the classed trials [95% interval] | solve: called the other planner | solve: right planner + a plan check only |
|---|---|---|---|---|---|---|---|---|---|---|
| A | solve | 300 | 0 | 267 | 26 | 7 | 0 (–) | 89.0 [76.7, 98.0] | 19 | 14 |
| A | validate_domain | 360 | 0 | 359 | 1 | 0 | 0 (–) | 99.7 [99.2, 100.0] | 0 | 0 |
| A | validate_problem | 600 | 0 | 599 | 1 | 0 | 0 (–) | 99.8 [99.5, 100.0] | 0 | 0 |
| A | validate_plan | 3000 | 0 | 3000 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| A | simulate | 300 | 0 | 300 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| C | solve | 300 | 19 | 258 | 11 | 12 | 0 (–) | 86.0 [74.0, 95.3] | 14 | 9 |
| C | validate_domain | 360 | 0 | 360 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| C | validate_problem | 600 | 0 | 598 | 2 | 0 | 0 (–) | 99.7 [99.2, 100.0] | 0 | 0 |
| C | validate_plan | 3000 | 450 | 2550 | 0 | 0 | 0 (–) | 85.0 [81.3, 88.5] | 0 | 0 |
| C | simulate | 300 | 4 | 295 | 1 | 0 | 0 (–) | 98.3 [97.0, 99.3] | 0 | 0 |
| D | solve | 300 | 22 | 214 | 17 | 47 | 0 (–) | 71.3 [58.7, 82.0] | 14 | 11 |
| D | validate_domain | 360 | 0 | 360 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| D | validate_problem | 600 | 0 | 414 | 186 | 0 | 0 (–) | 69.0 [63.7, 74.2] | 0 | 0 |
| D | validate_plan | 3000 | 4 | 2869 | 127 | 0 | 0 (–) | 95.6 [93.2, 97.7] | 0 | 0 |
| D | simulate | 300 | 0 | 296 | 4 | 0 | 0 (–) | 98.7 [97.0, 100.0] | 0 | 0 |
| E | solve | 300 | 9 | 250 | 36 | 5 | 0 (–) | 83.3 [77.0, 88.7] | 4 | 33 |
| E | validate_domain | 360 | 0 | 359 | 1 | 0 | 0 (–) | 99.7 [99.2, 100.0] | 0 | 0 |
| E | validate_problem | 600 | 0 | 600 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |
| E | validate_plan | 3000 | 23 | 2947 | 30 | 0 | 0 (–) | 98.2 [97.3, 99.1] | 0 | 0 |
| E | simulate | 300 | 0 | 300 | 0 | 0 | 0 (–) | 100.0 [100.0, 100.0] | 0 | 0 |

#### Hosted runs: RQ3, tool right and final answer wrong (tool arm)

Of the trials where the right tool returned the right result (the stored harness grade of the tool row), the trials whose final answer is wrong under the registered grade; a trial over the visible cap counts as wrong. Error rows are left out and counted beside. Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | task | trials | tool right | answer wrong | of which over the visible cap | share [95% interval] | how the wrong answers ended | error rows left out |
|---|---|---|---|---|---|---|---|---|
| A | solve | 300 | 300 | 2 | 0 | 0.7 [0.0, 1.7] | plan_invalid 2 | 0 |
| A | validate_domain | 360 | 360 | 3 | 0 | 0.8 [0.0, 2.5] | no_verdict_stated 3 | 0 |
| A | validate_problem | 600 | 599 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| A | validate_plan | 3000 | 2959 | 3 | 0 | 0.1 [0.0, 0.3] | verdict_stated_wrong 3 | 0 |
| A | simulate | 300 | 298 | 100 | 50 | 33.6 [20.9, 46.1] | format_parse_fail 15; over the visible cap 50; trajectory_mismatch 35 | 0 |
| C | solve | 300 | 281 | 1 | 0 | 0.4 [0.0, 1.1] | plan_invalid 1 | 0 |
| C | validate_domain | 360 | 360 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| C | validate_problem | 600 | 600 | 1 | 0 | 0.2 [0.0, 0.5] | loop exhausted 1 | 0 |
| C | validate_plan | 3000 | 2533 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| C | simulate | 300 | 292 | 79 | 57 | 27.1 [15.5, 38.6] | format_parse_fail 12; over the visible cap 57; stopped at the cap with an answer 10 | 0 |
| D | solve | 300 | 241 | 14 | 1 | 5.8 [1.1, 13.9] | no_plan_extracted 2; over the visible cap 1; plan_invalid 11 | 0 |
| D | validate_domain | 360 | 360 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| D | validate_problem | 600 | 595 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| D | validate_plan | 3000 | 2939 | 20 | 19 | 0.7 [0.1, 1.6] | over the visible cap 19; verdict_stated_wrong 1 | 0 |
| D | simulate | 300 | 287 | 143 | 58 | 49.8 [35.1, 64.2] | format_parse_fail 51; over the visible cap 58; refused for length (no room) 3; stopped at the cap with an answer 1; stopped at the cap with no answer 3; trajectory_mismatch 27 | 0 |
| E | solve | 300 | 287 | 5 | 0 | 1.7 [0.0, 4.8] | no_plan_extracted 1; plan_invalid 4 | 0 |
| E | validate_domain | 360 | 360 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| E | validate_problem | 600 | 597 | 0 | 0 | 0.0 [0.0, 0.0] | – | 0 |
| E | validate_plan | 3000 | 2967 | 14 | 13 | 0.5 [0.0, 1.3] | over the visible cap 13; verdict_stated_wrong 1 | 0 |
| E | simulate | 300 | 296 | 148 | 70 | 50.0 [36.6, 63.1] | format_parse_fail 12; over the visible cap 70; refused for length (no room) 3; trajectory_mismatch 63 | 0 |

#### Hosted runs: how the trials ended (descriptive)

Per run and task, never pooled over runs or tasks. Trials per arm: solve 300, validate_domain 360, validate_problem 600, validate_plan 3000, simulate 300 (three wordings, 20 domains).

| run | arm | task | right by wording | over the visible cap | visible count unknown (graded on content) | stopped at the cap (of which no text) | at the request cap: with text / thinking only | of them below the registered cap | loop exhausted | no room | clipped final turn | refusals | content filter | other error rows | cut by storage | final answers no reader read |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A | no tools | solve | v11 100/100; v12 100/100; v13 99/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | no tools | validate_domain | v11 92/120; v12 93/120; v13 90/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | no tools | validate_problem | v11 178/200; v12 171/200; v13 183/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| A | no tools | validate_plan | v11 986/1000; v12 982/1000; v13 985/1000 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| A | no tools | simulate | v11 74/100; v12 66/100; v13 71/100 | 66 | 0 | 8 (0) | 8 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 11 | 0 |
| A | tools | solve | v11 99/100; v12 100/100; v13 99/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | tools | validate_domain | v11 117/120; v12 120/120; v13 120/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| A | tools | validate_problem | v11 200/200; v12 200/200; v13 199/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | tools | validate_plan | v11 988/1000; v12 983/1000; v13 986/1000 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| A | tools | simulate | v11 72/100; v12 56/100; v13 70/100 | 50 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| C | no tools | solve | v11 100/100; v12 99/100; v13 100/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | no tools | validate_domain | v11 114/120; v12 111/120; v13 109/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | no tools | validate_problem | v11 196/200; v12 196/200; v13 198/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | no tools | validate_plan | v11 995/1000; v12 994/1000; v13 997/1000 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | no tools | simulate | v11 64/100; v12 67/100; v13 63/100 | 80 | 0 | 46 (0) | 46 / 0 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| C | tools | solve | v11 100/100; v12 100/100; v13 99/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | tools | validate_domain | v11 120/120; v12 120/120; v13 120/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | tools | validate_problem | v11 200/200; v12 200/200; v13 199/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | tools | validate_plan | v11 994/1000; v12 995/1000; v13 993/1000 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| C | tools | simulate | v11 73/100; v12 70/100; v13 73/100 | 62 | 0 | 27 (0) | 27 / 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 8 | 1 |
| D | no tools | solve | v11 98/100; v12 98/100; v13 98/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | no tools | validate_domain | v11 112/120; v12 104/120; v13 106/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | no tools | validate_problem | v11 189/200; v12 184/200; v13 187/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | no tools | validate_plan | v11 972/1000; v12 970/1000; v13 971/1000 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | no tools | simulate | v11 55/100; v12 43/100; v13 46/100 | 92 | 0 | 33 (5) | 28 / 5 | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| D | tools | solve | v11 94/100; v12 96/100; v13 94/100 | 1 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 6 |
| D | tools | validate_domain | v11 120/120; v12 120/120; v13 120/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | tools | validate_problem | v11 198/200; v12 199/200; v13 198/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | tools | validate_plan | v11 972/1000; v12 976/1000; v13 975/1000 | 19 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| D | tools | simulate | v11 54/100; v12 36/100; v13 54/100 | 61 | 0 | 20 (3) | 17 / 3 | 4 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 6 |
| E | no tools | solve | v11 99/100; v12 99/100; v13 100/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | no tools | validate_domain | v11 120/120; v12 119/120; v13 120/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | no tools | validate_problem | v11 197/200; v12 194/200; v13 197/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | no tools | validate_plan | v11 992/1000; v12 994/1000; v13 991/1000 | 0 | 0 | 3 (1) | 2 / 1 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | no tools | simulate | v11 59/100; v12 53/100; v13 58/100 | 102 | 0 | 27 (0) | 27 / 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| E | tools | solve | v11 98/100; v12 99/100; v13 98/100 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | tools | validate_domain | v11 120/120; v12 120/120; v13 120/120 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | tools | validate_problem | v11 199/200; v12 199/200; v13 199/200 | 0 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | tools | validate_plan | v11 992/1000; v12 992/1000; v13 992/1000 | 13 | 0 | 0 (0) | 0 / 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| E | tools | simulate | v11 53/100; v12 36/100; v13 59/100 | 72 | 0 | 21 (0) | 21 / 0 | 0 | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 3 |

## Hosted open models — Qwen3.6-35B, Qwen3.5-35B, Qwen3.5-122B, Qwen3.5-397B, Qwen3.6-27B and Nemotron-3-Nano-30B, tools against no tools (added 2026-12-04, four models added 2026-12-05; registered, `reference/hosted_gpt_qwen_prereg.md` sections 1 to 9 and 14)

> **Mark added 2026-12-05 (nothing below is rewritten):** in tex as Table `tab:hosted-open` with results bullets in Frontier Models (branch `paper/hosted-open-planbench`). Rows from `tools/reanalysis/hosted_open_runs_tex.py`; all 20 rows were compared with the two tables below, figure by figure, with no mismatch. Qwen3.6-27B and Nemotron-3-Nano-30B have a note row in the table and no number. **Later the same day** Qwen3.6-27B completed and was read (Run H below); its five rows joined the table (branch `paper/hosted-27b`), compared in the same way, and only Nemotron-3-Nano-30B keeps a note row. **In the evening** Nemotron-3-Nano-30B completed and was read (Run N below, after an audited tripwire); its rows joined the table and the figure (branch `paper/nemotron`), all 30 rows compared in the same way. The group of six is complete.

Provenance: the two frozen analyses, run on the complete runs. Hosted Qwen3.6-35B is Run B of
`tools/reanalysis/hosted_runs.py` (package hash `8353f75e…`, run 2026-12-04); Qwen3.5-35B, Qwen3.5-122B
and Qwen3.5-397B are Runs I, J and K of `tools/reanalysis/hosted_open_runs.py` (package hash
`729e7e61…`; K read on 2026-12-04, I and J on 2026-12-05 in a run that reproduced K's figures
exactly). Qwen3.6-27B is Run H of the same analysis, read on 2026-12-05 at about 14:34 UTC, after
its tools arm ended and the 13 missing rows of its no-tools arm were filled, in a run that
reproduced the figures of I, J and K exactly. Nemotron-3-Nano-30B is Run N, read on 2026-12-05 at
about 17:55 UTC (its run ended at 17:27 UTC), in a run that reproduced the figures of H, I, J and K
exactly.

**Tripwire fired and audited for Run N (T4, no-tools arm, solve):** the first run of the analysis
halted because 88 of the 300 unaided solve answers were answers that no reader read (the line is 15).
Audited before any readout sentence: the 88 hold a fenced block with grounded action schemas (45), a
`(:plan ...)` list (8) or other PDDL text with no action list (35), and the registered grade counts
each wrong. A post hoc generous reading that takes the schemas or the list as the plan and validates
it finds 4 of the 88 valid (all zenotravel-numeric): 5 right of 300 against 1 registered. The cell's
211 other wrong answers were read by the grader (180 of them plain action lists) and are invalid.
The registered figure stands; the analysis was run again with the audit note, which is in its output.
Record kept locally (`results/hosted-logs/audit_T4_N_2026-12-05/`). Every run: 4,560 trials per arm, thinking off, 16,384-token window, the cluster harness's
loop, collected 2026-12-02 to 2026-12-05 with pauses (every start under the same set-up). No tripwire
fired in any analysis. The outputs are
kept locally and are not in git (they hold the gateway's model ids and paths).

**Declared deviation (2026-12-04):** the frozen open-model file calls a function that reads the option
`--regrade-json`, which its own command line does not define, so live mode stopped with an error before
any row was read. It was run through a wrapper that supplies that one default (the one the frozen
single-task analysis uses); the function still checks the file against its recorded hash. No frozen file
was edited and no computation differs. The wrapper stands (Omer, 2026-12-04); it is a line of the run
record and is not mentioned in the paper.

Never pooled with the cluster runs or with the frontier models, and not ranked against them. Six hosted
open models are in the group, and all six are complete since 2026-12-05.

#### Right answers per arm and the paired difference (95% intervals over 20 domains; exact sign-flip test; Holm over the five tasks of a model)

| model | task | trials | no tools | tools | tools minus no tools | p | p (Holm) | reading |
|---|---|---|---|---|---|---|---|---|
| Qwen3.6-35B | solve | 300 | 68.3 [56.0, 79.7] (205) | 75.7 [69.0, 82.3] (227) | +7.3 [-0.7, +15.7] | 0.13 | 0.13 | no difference shown |
| Qwen3.6-35B | validate_domain | 360 | 77.5 [69.2, 85.3] (279) | 98.9 [97.5, 100.0] (356) | +21.4 [+13.3, +30.0] | 9.2e-05 | 0.00027 | tools ahead |
| Qwen3.6-35B | validate_problem | 600 | 72.8 [68.0, 77.0] (437) | 94.8 [92.5, 96.8] (569) | +22.0 [+18.5, +25.7] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.6-35B | validate_plan | 3,000 | 90.0 [87.0, 93.0] (2701) | 98.1 [97.1, 99.0] (2943) | +8.1 [+5.2, +11.1] | 1.9e-05 | 7.6e-05 | tools ahead |
| Qwen3.6-35B | simulate | 300 | 34.7 [20.7, 49.7] (104) | 24.3 [14.0, 35.7] (73) | -10.3 [-17.0, -3.7] | 0.013 | 0.027 | no tools ahead |
| Qwen3.5-35B | solve | 300 | 69.7 [57.0, 81.0] (209) | 74.3 [65.0, 83.0] (223) | +4.7 [-3.7, +12.7] | 0.33 | 0.33 | no difference shown |
| Qwen3.5-35B | validate_domain | 360 | 75.6 [66.1, 84.2] (272) | 96.4 [91.9, 99.4] (347) | +20.8 [+11.1, +31.1] | 0.00075 | 0.0022 | tools ahead |
| Qwen3.5-35B | validate_problem | 600 | 73.5 [69.3, 77.2] (441) | 95.3 [93.3, 97.2] (572) | +21.8 [+18.8, +25.2] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.5-35B | validate_plan | 3,000 | 90.0 [86.6, 93.1] (2700) | 98.4 [97.1, 99.3] (2951) | +8.4 [+5.4, +11.8] | 3.8e-06 | 1.5e-05 | tools ahead |
| Qwen3.5-35B | simulate | 300 | 35.7 [21.3, 50.7] (107) | 24.0 [15.3, 33.3] (72) | -11.7 [-20.7, -3.3] | 0.023 | 0.045 | no tools ahead |
| Qwen3.5-122B | solve | 300 | 71.7 [59.0, 83.0] (215) | 88.3 [81.0, 94.7] (265) | +16.7 [+8.3, +26.3] | 0.00098 | 0.002 | tools ahead |
| Qwen3.5-122B | validate_domain | 360 | 38.1 [24.7, 52.5] (137) | 99.7 [99.2, 100.0] (359) | +61.7 [+47.2, +74.7] | 7.6e-06 | 2.3e-05 | tools ahead |
| Qwen3.5-122B | validate_problem | 600 | 66.3 [59.8, 72.7] (398) | 96.3 [94.3, 98.2] (578) | +30.0 [+22.5, +37.5] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.5-122B | validate_plan | 3,000 | 91.7 [88.3, 94.7] (2751) | 99.6 [99.1, 100.0] (2989) | +7.9 [+4.9, +11.3] | 3.8e-06 | 1.5e-05 | tools ahead |
| Qwen3.5-122B | simulate | 300 | 32.3 [18.3, 47.7] (97) | 25.7 [17.0, 34.3] (77) | -6.7 [-20.0, +6.3] | 0.38 | 0.38 | no difference shown |
| Qwen3.5-397B | solve | 300 | 86.3 [78.0, 93.3] (259) | 93.3 [87.7, 98.0] (280) | +7.0 [-1.0, +15.7] | 0.15 | 0.29 | no difference shown |
| Qwen3.5-397B | validate_domain | 360 | 57.2 [42.5, 71.7] (206) | 100.0 [100.0, 100.0] (360) | +42.8 [+28.3, +57.5] | 3.1e-05 | 0.00012 | tools ahead |
| Qwen3.5-397B | validate_problem | 600 | 71.0 [66.5, 75.2] (426) | 97.3 [95.8, 98.7] (584) | +26.3 [+21.7, +31.2] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.5-397B | validate_plan | 3,000 | 94.0 [90.9, 96.6] (2819) | 99.2 [98.1, 99.9] (2975) | +5.2 [+2.8, +7.9] | 0.00024 | 0.00073 | tools ahead |
| Qwen3.5-397B | simulate | 300 | 35.0 [21.3, 50.0] (105) | 35.3 [24.0, 47.3] (106) | +0.3 [-10.0, +9.7] | 1 | 1 | no difference shown |
| Qwen3.6-27B | solve | 300 | 79.7 [69.7, 88.7] (239) | 92.7 [86.7, 97.7] (278) | +13.0 [+4.7, +23.0] | 0.0049 | 0.015 | tools ahead |
| Qwen3.6-27B | validate_domain | 360 | 42.2 [29.2, 56.4] (152) | 100.0 [100.0, 100.0] (360) | +57.8 [+43.6, +70.8] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.6-27B | validate_problem | 600 | 80.3 [76.7, 83.5] (482) | 98.8 [97.3, 100.0] (593) | +18.5 [+14.7, +22.7] | 1.9e-06 | 9.5e-06 | tools ahead |
| Qwen3.6-27B | validate_plan | 3,000 | 94.8 [92.0, 97.4] (2845) | 99.0 [97.6, 100.0] (2969) | +4.1 [+1.6, +7.0] | 0.005 | 0.015 | tools ahead |
| Qwen3.6-27B | simulate | 300 | 40.7 [25.0, 57.0] (122) | 42.0 [28.0, 56.0] (126) | +1.3 [-12.0, +16.3] | 0.9 | 0.9 | no difference shown |
| Nemotron-3-Nano-30B | solve | 300 | 0.3 [0.0, 1.0] (1) | 22.7 [12.3, 34.3] (68) | +22.3 [+12.0, +34.0] | 0.00012 | 0.00061 | tools ahead |
| Nemotron-3-Nano-30B | validate_domain | 360 | 54.4 [40.0, 68.9] (196) | 79.2 [66.9, 89.2] (285) | +24.7 [+7.5, +40.6] | 0.011 | 0.045 | tools ahead |
| Nemotron-3-Nano-30B | validate_problem | 600 | 65.0 [58.7, 71.0] (390) | 54.0 [44.7, 62.8] (324) | -11.0 [-21.2, -1.2] | 0.053 | 0.16 | no tools ahead (not after Holm) |
| Nemotron-3-Nano-30B | validate_plan | 3,000 | 53.1 [50.8, 55.8] (1593) | 41.1 [25.7, 57.1] (1232) | -12.0 [-26.7, +3.0] | 0.14 | 0.16 | no difference shown |
| Nemotron-3-Nano-30B | simulate | 300 | 2.3 [0.7, 4.3] (7) | 0.3 [0.0, 1.0] (1) | -2.0 [-3.7, -0.7] | 0.062 | 0.16 | no tools ahead (not after Holm) |

#### Tool choice and use of the tool's result (tools arm)

| model | task | the right tool was called | only the right tool | trials with no call | the tool was right | of those, the answer was wrong | main reasons |
|---|---|---|---|---|---|---|---|
| Qwen3.6-35B | solve | 77.3 [69.3, 85.0] | 24.0 | 40 / 300 | 227 | 32 (14.1%) | refused for length (no room) 19; plan_invalid 7; stopped at the allowance the window left 3 |
| Qwen3.6-35B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 358 | 2 (0.6%) | stopped at the cap with an answer 2 |
| Qwen3.6-35B | validate_problem | 95.0 [93.0, 96.8] | 91.5 | 30 / 600 | 556 | 13 (2.3%) | stopped at the cap with an answer 9; stopped at the allowance the window left 2; loop exhausted 1 |
| Qwen3.6-35B | validate_plan | 88.3 [80.6, 94.1] | 87.7 | 350 / 3000 | 2610 | 4 (0.2%) | loop exhausted 1; stopped at the allowance the window left 1; stopped at the cap with an answer 1 |
| Qwen3.6-35B | simulate | 91.3 [87.7, 94.7] | 86.0 | 26 / 300 | 259 | 199 (76.8%) | refused for length (no room) 130; format_parse_fail 34; trajectory_mismatch 19 |
| Qwen3.5-35B | solve | 72.0 [62.0, 82.0] | 27.0 | 50 / 300 | 214 | 21 (9.8%) | refused for length (no room) 14; no_plan_extracted 3; plan_invalid 2 |
| Qwen3.5-35B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 353 | 6 (1.7%) | verdict_stated_wrong 3; stopped at the cap with an answer 2; loop exhausted 1 |
| Qwen3.5-35B | validate_problem | 96.5 [95.2, 97.8] | 93.2 | 21 / 600 | 568 | 15 (2.6%) | stopped at the cap with an answer 8; verdict_stated_wrong 3; refused for length (no room) 2 |
| Qwen3.5-35B | validate_plan | 87.9 [80.0, 93.6] | 87.2 | 363 / 3000 | 2605 | 2 (0.1%) | loop exhausted 1; stopped at the allowance the window left 1 |
| Qwen3.5-35B | simulate | 91.7 [88.0, 95.0] | 85.0 | 25 / 300 | 257 | 198 (77.0%) | refused for length (no room) 124; format_parse_fail 43; trajectory_mismatch 16 |
| Qwen3.5-122B | solve | 93.7 [82.7, 100.0] | 12.0 | 0 / 300 | 300 | 35 (11.7%) | refused for length (no room) 26; stopped at the allowance the window left 7; loop exhausted 2 |
| Qwen3.5-122B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 360 | 1 (0.3%) | stopped at the cap with an answer 1 |
| Qwen3.5-122B | validate_problem | 100.0 [100.0, 100.0] | 99.7 | 0 / 600 | 579 | 1 (0.2%) | stopped at the cap with an answer 1 |
| Qwen3.5-122B | validate_plan | 100.0 [100.0, 100.0] | 100.0 | 0 / 3000 | 2989 | 0 (0.0%) | none |
| Qwen3.5-122B | simulate | 100.0 [100.0, 100.0] | 99.3 | 0 / 300 | 290 | 213 (73.4%) | refused for length (no room) 140; format_parse_fail 42; stopped at the allowance the window left 18 |
| Qwen3.5-397B | solve | 94.7 [84.3, 100.0] | 17.3 | 0 / 300 | 300 | 20 (6.7%) | refused for length (no room) 15; stopped at the allowance the window left 5 |
| Qwen3.5-397B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 360 | 0 (0.0%) | none |
| Qwen3.5-397B | validate_problem | 100.0 [100.0, 100.0] | 97.3 | 0 / 600 | 593 | 9 (1.5%) | stopped at the cap with an answer 9 |
| Qwen3.5-397B | validate_plan | 100.0 [100.0, 100.0] | 98.9 | 0 / 3000 | 2979 | 4 (0.1%) | refused for length (no room) 3; stopped at the allowance the window left 1 |
| Qwen3.5-397B | simulate | 99.3 [98.0, 100.0] | 99.3 | 2 / 300 | 294 | 188 (63.9%) | refused for length (no room) 144; format_parse_fail 19; stopped at the allowance the window left 19 |
| Qwen3.6-27B | solve | 93.7 [82.3, 100.0] | 27.0 | 0 / 300 | 300 | 22 (7.3%) | refused for length (no room) 12; plan_invalid 7; stopped at the allowance the window left 3 |
| Qwen3.6-27B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 360 | 0 (0.0%) | none |
| Qwen3.6-27B | validate_problem | 100.0 [100.0, 100.0] | 100.0 | 0 / 600 | 593 | 0 (0.0%) | none |
| Qwen3.6-27B | validate_plan | 100.0 [100.0, 100.0] | 100.0 | 0 / 3000 | 2970 | 1 (0.0%) | loop exhausted 1 |
| Qwen3.6-27B | simulate | 100.0 [100.0, 100.0] | 99.7 | 0 / 300 | 293 | 167 (57.0%) | refused for length (no room) 143; stopped at the allowance the window left 20; format_parse_fail 3 |
| Nemotron-3-Nano-30B | solve | 59.3 [45.0, 73.3] | 8.3 | 0 / 300 | 138 | 70 (50.7%) | loop exhausted 41; refused for length (no room) 14; no_plan_extracted 11 |
| Nemotron-3-Nano-30B | validate_domain | 100.0 [100.0, 100.0] | 100.0 | 0 / 360 | 292 | 7 (2.4%) | loop exhausted 5; verdict_stated_wrong 2 |
| Nemotron-3-Nano-30B | validate_problem | 94.5 [90.7, 97.5] | 54.5 | 0 / 600 | 450 | 128 (28.4%) | loop exhausted 107; verdict_stated_wrong 13; refused for length (no room) 8 |
| Nemotron-3-Nano-30B | validate_plan | 100.0 [99.9, 100.0] | 58.5 | 0 / 3000 | 1920 | 688 (35.8%) | loop exhausted 597; refused for length (no room) 70; verdict_stated_wrong 21 |
| Nemotron-3-Nano-30B | simulate | 91.7 [84.3, 97.7] | 30.3 | 0 / 300 | 80 | 79 (98.8%) | format_parse_fail 49; refused for length (no room) 23; trajectory_mismatch 4 |

#### Hosted Qwen3.6-35B beside its cluster run (hosted minus cluster, same grader; descriptive)

| task | arm | difference | reading |
|---|---|---|---|
| solve | no-tools | +0.0 [-4.3, +4.7] | criterion met |
| validate_domain | no-tools | +1.1 [-5.0, +7.5] | unresolved |
| validate_problem | no-tools | -1.8 [-4.2, +0.5] | criterion met |
| validate_plan | no-tools | -0.4 [-1.4, +0.7] | criterion met |
| simulate | no-tools | -0.7 [-5.7, +4.0] | unresolved |
| solve | tools | -3.7 [-9.0, +1.7] | unresolved |
| validate_domain | tools | +0.3 [-1.9, +3.3] | criterion met |
| validate_problem | tools | -1.3 [-3.0, +0.2] | criterion met |
| validate_plan | tools | +0.3 [-0.6, +1.1] | criterion met |
| simulate | tools | -6.0 [-10.7, -1.3] | a difference is shown (not after Holm) |

Reading aids, not registered readings: on simulate with tools the tool returned the right trace in 259
of 300 (Qwen3.6-35B), 257 (Qwen3.5-35B), 290 (Qwen3.5-122B), 294 (Qwen3.5-397B) and 293 (Qwen3.6-27B)
trials, and most of the lost answers ended with no room left in the 16,384-token window (130, 124, 140,
144 and 143 trials). Across the five models: tools ahead on the three validation tasks in all five
(after Holm); on solve tools ahead for Qwen3.5-122B (+16.7 [+8.3, +26.3]) and Qwen3.6-27B (+13.0
[+4.7, +23.0]), both after Holm, and no difference shown for the other three (+4.7 to +7.3, intervals
reaching zero); on simulate no model has tools ahead, and the unaided arm is ahead for Qwen3.6-35B and
Qwen3.5-35B. (The sentences above are about the five Qwen models.) **Nemotron-3-Nano-30B is unlike
them:** tools ahead on solve (0.3 to 22.7%) and on validate_domain (54.4 to 79.2%), both after Holm;
on validate_problem the unaided arm is ahead (-11.0 [-21.2, -1.2], not after Holm) and on
validate_plan no difference is shown (-12.0 [-26.7, +3.0]). It calls a tool in every trial and the
right tool in 91.7 to 100% on four tasks (59.3% on solve), but with the right result returned it
often goes on calling tools until the ten-turn limit: of its lost verdicts and plans, the loop ran
out in 5 of 7 (validate_domain), 107 of 128 (validate_problem), 597 of 688 (validate_plan) and 41 of
70 (solve). Do NOT fold Nemotron into a range quoted for the Qwen models.


## PlanBench through the gateway — GPT 6.2 Sol, Gemini 3.1 Pro, Claude Haiku 5.5, Claude Sonnet 5.5, tools against matched no tools (added 2026-12-03; registered, `reference/planbench_hub_prereg.md` on the local runner branch; in no tex yet)

> **Mark added 2026-12-05 (nothing below is rewritten):** in tex as Table `tab:pb-frontier` with results bullets in External Check on PlanBench (branch `paper/hosted-open-planbench`). Rows from `tools/reanalysis/planbench_hub_tex.py`, compared with the table below. The tables of the filed study (Haiku 4.5) and the published GPT-4 row are unchanged in the tex until Omer decides on them. **Decided 2026-12-05 (Omer): dropped.** They left `paper/main.tex` on branch `paper/drop-filed-planbench`; the filed study's figures stay in this file as the record of that study. **Hosted open models, first three read 2026-12-05 (about 19:56 UTC):** rows added to the table below and to Table `tab:pb-frontier` (branch `paper/nemotron`). **The last three read the same night (about 22:45 UTC):** rows added (branch `paper/narrative-reword`); all six hosted open models are read.

Provenance: the frozen analysis of PlanBench through the gateway at package hash
`5f508e9c…` (frozen 2026-12-02 before any graded request; code and output kept outside
this repository for now). Task t1 (plan generation), Blocksworld and Mystery Blocksworld,
600 instances per cell, two arms per model (matched no tools, tools), each model at its
single-task settings (provider-default thinking). Every request on 2026-12-02 UTC; graded
by the benchmark's patched script with VAL. All four models analysed; set-up identical in
both arms; no answer over the visible cap; no row missing. Dollars at list prices: GPT
25.30, Gemini 98.37, Haiku 3.97, Sonnet 52.32. Each model is its own corpus: never
pooled, ranked or tested against another model, the filed study (Haiku 4.5) or an open
model. The open models and Opus are not run yet.

| model | domain | no tools, right of 600 (%, Wilson 95%) | tools, right of 600 (%, Wilson 95%) | tools minus no tools, paired (points, 95%) | tools right only / no tools right only | exact McNemar p | Holm p (two tests of a model) | trials calling the planner (tools arm) |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | Blocksworld | 600, 100.0 [99.4, 100.0] | 600, 100.0 [99.4, 100.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 | 1 | 100.0% |
| GPT 6.2 Sol | Mystery | 600, 100.0 [99.4, 100.0] | 600, 100.0 [99.4, 100.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 | 1 | 100.0% |
| Gemini 3.1 Pro | Blocksworld | 600, 100.0 [99.4, 100.0] | 600, 100.0 [99.4, 100.0] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 | 1 | 47.0% |
| Gemini 3.1 Pro | Mystery | 598, 99.7 [98.8, 99.9] | 594, 99.0 [97.8, 99.5] | -0.7 [-1.6, +0.3] | 2 / 6 | 0.289 | 0.578 | 91.5% |
| Claude Haiku 5.5 | Blocksworld | 595, 99.2 [98.1, 99.6] | 600, 100.0 [99.4, 100.0] | +0.8 [+0.1, +1.6] | 5 / 0 | 0.0625 | 0.0625 | 96.0% |
| Claude Haiku 5.5 | Mystery | 576, 96.0 [94.1, 97.3] | 598, 99.7 [98.8, 99.9] | +3.7 [+2.0, +5.3] | 24 / 2 | 1.05e-05 | 2.1e-05 | 95.7% |
| Claude Sonnet 5.5 | Blocksworld | 597, 99.5 [98.5, 99.8] | 600, 100.0 [99.4, 100.0] | +0.5 [-0.1, +1.1] | 3 / 0 | 0.25 | 0.5 | 65.0% |
| Claude Sonnet 5.5 | Mystery | 598, 99.7 [98.8, 99.9] | 599, 99.8 [99.1, 100.0] | +0.2 [-0.4, +0.7] | 2 / 1 | 1 | 1 | 94.3% |
| Qwen3.6-35B (hosted) | Blocksworld | 155, 25.8 [22.5, 29.5] | 129, 21.5 [18.4, 25.0] | -4.3 [-8.1, -0.6] | 54 / 80 | 0.0304 | 0.0449 | 0.5% |
| Qwen3.6-35B (hosted) | Mystery | 7, 1.2 [0.6, 2.4] | 16, 2.7 [1.6, 4.3] | +1.5 [+0.3, +2.7] | 11 / 2 | 0.0225 | 0.0449 | 0.0% |
| Qwen3.5-35B (hosted) | Blocksworld | 161, 26.8 [23.4, 30.5] | 130, 21.7 [18.6, 25.1] | -5.2 [-8.7, -1.6] | 45 / 76 | 0.00615 | 0.00615 | 0.0% |
| Qwen3.5-35B (hosted) | Mystery | 7, 1.2 [0.6, 2.4] | 18, 3.0 [1.9, 4.7] | +1.8 [+0.8, +2.9] | 11 / 0 | 0.000977 | 0.00195 | 0.3% |
| Qwen3.5-122B (hosted) | Blocksworld | 252, 42.0 [38.1, 46.0] | 210, 35.0 [31.3, 38.9] | -7.0 [-10.4, -3.6] | 34 / 76 | 7.69e-05 | 0.000154 | 0.0% |
| Qwen3.5-122B (hosted) | Mystery | 29, 4.8 [3.4, 6.9] | 25, 4.2 [2.8, 6.1] | -0.7 [-2.4, +1.1] | 12 / 16 | 0.572 | 0.572 | 0.0% |
| Qwen3.5-397B (hosted) | Blocksworld | 370, 61.7 [57.7, 65.5] | 383, 63.8 [59.9, 67.6] | +2.2 [-2.3, +6.7] | 102 / 89 | 0.385 | 0.385 | 34.0% |
| Qwen3.5-397B (hosted) | Mystery | 22, 3.7 [2.4, 5.5] | 259, 43.2 [39.3, 47.2] | +39.5 [+35.4, +43.6] | 244 / 7 | 6.51e-63 | 1.3e-62 | 56.2% |
| Qwen3.6-27B (hosted) | Blocksworld | 240, 40.0 [36.2, 44.0] | 273, 45.5 [41.6, 49.5] | +5.5 [+1.5, +9.5] | 94 / 61 | 0.00993 | 0.00993 | 21.5% |
| Qwen3.6-27B (hosted) | Mystery | 28, 4.7 [3.2, 6.7] | 60, 10.0 [7.8, 12.7] | +5.3 [+2.8, +7.8] | 46 / 14 | 4.22e-05 | 8.45e-05 | 7.3% |
| Nemotron-3-Nano-30B (hosted) | Blocksworld | 43, 7.2 [5.4, 9.5] | 7, 1.2 [0.6, 2.4] | -6.0 [-8.0, -4.0] | 2 / 38 | 1.49e-09 | 2.99e-09 | 0.0% |
| Nemotron-3-Nano-30B (hosted) | Mystery | 2, 0.3 [0.1, 1.2] | 2, 0.3 [0.1, 1.2] | +0.0 [+0.0, +0.0] | 0 / 0 | 1 | 1 | 0.0% |

- **Hosted open models (all six read on 2026-12-05; thinking off, temperature 0, the 16,384
  window; free of charge; every calibration passed, record kept locally).** Unaided they
  are right on 7.2% (Nemotron-3-Nano-30B) and 25.8 to 61.7% (the five Qwen models) of
  Blocksworld and on 0.3 to 4.8% of Mystery. **Whether the planner is called differs by
  model:** 3, 2, 0 and 0 of 1,200 tool-arm trials for Qwen3.6-35B, Qwen3.5-35B,
  Qwen3.5-122B and Nemotron; 21.5% (Blocksworld) and 7.3% (Mystery) for Qwen3.6-27B; 34.0%
  and 56.2% for Qwen3.5-397B. **The two that call gain:** Qwen3.5-397B on Mystery 3.7 to
  43.2% (+39.5 [+35.4, +43.6]) and no difference shown on Blocksworld; Qwen3.6-27B +5.5 and
  +5.3, all three after Holm. **The four that do not call gain nothing:** their arms differ
  in the system message and the tool list, hardly in tool use (Blocksworld lower for all
  four, after Holm; Mystery higher for the two 35B models). Do NOT read the differences of
  those four as the effect of calling a planner. Each run of the frozen analysis
  reproduced the models read before it exactly.
- **Quote this:** all four models are right on 96.0 to 100.0% of instances without tools
  in both domains; the one difference that holds after Holm is Haiku on Mystery (+3.7
  points). The benchmark leaves these models no room for the tools to add.
- **Do NOT** set these rates beside the filed study's (Haiku 4.5: Mystery 0.0% without
  tools, 71.8% with) as one experiment: the model generation, the thinking setting and
  the output cap all differ. Do NOT rank the four models.
- No tool loop ran out of turns in any cell; the clean apparatus criterion passes for all
  four (extraction 600 of 600, right given extracted 100%).

## Output cap and response time — the four frontier gateway runs, post hoc (added 2026-12-03; post hoc, descriptive, not registered; in tex as a note for discussion in Frontier Models, branch `paper/cap-note`)

Provenance: `tools/reanalysis/hosted_cap_latency.py` on the stored records of the four
frontier models' single-task and PlanBench runs (the answers and grades are those of the
frozen analyses `8353f75e…` and `5f508e9c…`; nothing is graded again). Asked by Omer on
2026-12-03: does the PlanBench result hold under a conventional output cap, and do we
have a time to answer.

- **What the recount is:** an answer counts under a cap when it is right and every
  response of its trial is within the cap, thinking and answer together. It is a recount
  of the same answers. A model given a smaller budget might have answered differently, so
  it is not the result of a capped run. Say "recounted under a cap of", never "at a cap of".
- **Headline:** under 4,096 output tokens, unaided Mystery is GPT 600, Sonnet 597, Haiku
  453, Gemini 300 of 600; with tools 600, 599, 594, 585.
- **Time:** table D is the gateway's own count of the provider's time per request. The
  times between a request and its response as the client saw them include rate-limit
  waits and are not used.
- **Do NOT** rank the models by time or by cap, pool them, or quote a recounted figure
  as a registered result.

*Generated by `tools/reanalysis/hosted_cap_latency.py`. Post hoc and descriptive: a recount of stored answers and stored token and timing figures of the four frontier gateway runs. Not registered. Each model is its own corpus.*

#### A. PlanBench: right, and every response within an output cap (of 600)

The cap counts thinking and answer together, per response. A recount of the same answers; a model given a smaller budget might have answered differently.

| model | domain | arm | right as run | within 8,192 | within 4,096 | within 2,048 |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | Blocksworld | no tools | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Mystery | no tools | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Blocksworld | tools | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Mystery | tools | 600 | 600 | 600 | 600 |
| Gemini 3.1 Pro | Blocksworld | no tools | 600 | 600 | 600 | 569 |
| Gemini 3.1 Pro | Mystery | no tools | 598 | 486 | 300 | 105 |
| Gemini 3.1 Pro | Blocksworld | tools | 600 | 600 | 598 | 545 |
| Gemini 3.1 Pro | Mystery | tools | 594 | 590 | 585 | 490 |
| Claude Haiku 5.5 | Blocksworld | no tools | 595 | 595 | 595 | 595 |
| Claude Haiku 5.5 | Mystery | no tools | 576 | 539 | 453 | 231 |
| Claude Haiku 5.5 | Blocksworld | tools | 600 | 600 | 600 | 594 |
| Claude Haiku 5.5 | Mystery | tools | 598 | 598 | 594 | 566 |
| Claude Sonnet 5.5 | Blocksworld | no tools | 597 | 597 | 597 | 597 |
| Claude Sonnet 5.5 | Mystery | no tools | 598 | 598 | 597 | 558 |
| Claude Sonnet 5.5 | Blocksworld | tools | 600 | 600 | 600 | 600 |
| Claude Sonnet 5.5 | Mystery | tools | 599 | 599 | 599 | 599 |

#### B. PlanBench: thinking tokens per trial

| model | domain | arm | median | 90th percentile | largest |
|---|---|---|---|---|---|
| GPT 6.2 Sol | Blocksworld | no tools | 24 | 47 | 123 |
| GPT 6.2 Sol | Mystery | no tools | 105 | 211 | 592 |
| GPT 6.2 Sol | Blocksworld | tools | 0 | 0 | 23 |
| GPT 6.2 Sol | Mystery | tools | 0 | 0 | 87 |
| Gemini 3.1 Pro | Blocksworld | no tools | 853 | 1614 | 3369 |
| Gemini 3.1 Pro | Mystery | no tools | 4070 | 11234 | 23591 |
| Gemini 3.1 Pro | Blocksworld | tools | 1222 | 2121 | 5744 |
| Gemini 3.1 Pro | Mystery | tools | 1886 | 3183 | 30912 |
| Claude Haiku 5.5 | Blocksworld | no tools | 547 | 852 | 1267 |
| Claude Haiku 5.5 | Mystery | no tools | 2419 | 6381 | 24576 |
| Claude Haiku 5.5 | Blocksworld | tools | 680 | 1149 | 1651 |
| Claude Haiku 5.5 | Mystery | tools | 768 | 1311 | 4272 |
| Claude Sonnet 5.5 | Blocksworld | no tools | 207 | 301 | 449 |
| Claude Sonnet 5.5 | Mystery | no tools | 874 | 1667 | 7559 |
| Claude Sonnet 5.5 | Blocksworld | tools | 127 | 225 | 548 |
| Claude Sonnet 5.5 | Mystery | tools | 208 | 278 | 667 |

#### C. Single-task: trials with a response over an output cap

Largest response of a trial, thinking and answer together, in output tokens; whatever the answer's grade.

| model | task | arm | trials | median | 90th percentile | over 4,096 | over 8,192 |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools | 300 | 141 | 456 | 0 | 0 |
| GPT 6.2 Sol | validate_domain | no tools | 360 | 98 | 176 | 0 | 0 |
| GPT 6.2 Sol | validate_problem | no tools | 600 | 83 | 223 | 0 | 0 |
| GPT 6.2 Sol | validate_plan | no tools | 3000 | 88 | 173 | 0 | 0 |
| GPT 6.2 Sol | simulate | no tools | 300 | 2548 | 13034 | 104 | 47 |
| GPT 6.2 Sol | solve | tools | 300 | 809 | 1579 | 0 | 0 |
| GPT 6.2 Sol | validate_domain | tools | 360 | 649 | 1277 | 0 | 0 |
| GPT 6.2 Sol | validate_problem | tools | 600 | 909 | 1513 | 0 | 0 |
| GPT 6.2 Sol | validate_plan | tools | 3000 | 905 | 1829 | 0 | 0 |
| GPT 6.2 Sol | simulate | tools | 300 | 1903 | 7734 | 76 | 28 |
| Gemini 3.1 Pro | solve | no tools | 300 | 2615 | 7425 | 92 | 24 |
| Gemini 3.1 Pro | validate_domain | no tools | 360 | 2605 | 9364 | 111 | 45 |
| Gemini 3.1 Pro | validate_problem | no tools | 600 | 1167 | 4103 | 60 | 27 |
| Gemini 3.1 Pro | validate_plan | no tools | 3000 | 2086 | 5227 | 508 | 97 |
| Gemini 3.1 Pro | simulate | no tools | 300 | 7125 | 22524 | 213 | 132 |
| Gemini 3.1 Pro | solve | tools | 300 | 1409 | 2570 | 4 | 0 |
| Gemini 3.1 Pro | validate_domain | tools | 360 | 1294 | 2649 | 0 | 0 |
| Gemini 3.1 Pro | validate_problem | tools | 600 | 1488 | 2357 | 7 | 0 |
| Gemini 3.1 Pro | validate_plan | tools | 3000 | 1690 | 3019 | 95 | 6 |
| Gemini 3.1 Pro | simulate | tools | 300 | 4982 | 20358 | 177 | 87 |
| Claude Haiku 5.5 | solve | no tools | 300 | 1390 | 5731 | 52 | 15 |
| Claude Haiku 5.5 | validate_domain | no tools | 360 | 1286 | 2044 | 4 | 0 |
| Claude Haiku 5.5 | validate_problem | no tools | 600 | 1126 | 1879 | 8 | 1 |
| Claude Haiku 5.5 | validate_plan | no tools | 3000 | 1505 | 3288 | 162 | 7 |
| Claude Haiku 5.5 | simulate | no tools | 300 | 4958 | 22528 | 172 | 106 |
| Claude Haiku 5.5 | solve | tools | 300 | 1609 | 3589 | 15 | 1 |
| Claude Haiku 5.5 | validate_domain | tools | 360 | 967 | 1931 | 0 | 0 |
| Claude Haiku 5.5 | validate_problem | tools | 600 | 1597 | 3402 | 31 | 0 |
| Claude Haiku 5.5 | validate_plan | tools | 3000 | 2025 | 3667 | 231 | 5 |
| Claude Haiku 5.5 | simulate | tools | 300 | 3695 | 16240 | 129 | 65 |
| Claude Sonnet 5.5 | solve | no tools | 300 | 782 | 2279 | 0 | 0 |
| Claude Sonnet 5.5 | validate_domain | no tools | 360 | 563 | 964 | 0 | 0 |
| Claude Sonnet 5.5 | validate_problem | no tools | 600 | 382 | 663 | 0 | 0 |
| Claude Sonnet 5.5 | validate_plan | no tools | 3000 | 695 | 1832 | 27 | 20 |
| Claude Sonnet 5.5 | simulate | no tools | 300 | 4192 | 20854 | 152 | 91 |
| Claude Sonnet 5.5 | solve | tools | 300 | 1348 | 2661 | 6 | 0 |
| Claude Sonnet 5.5 | validate_domain | tools | 360 | 943 | 1931 | 0 | 0 |
| Claude Sonnet 5.5 | validate_problem | tools | 600 | 1274 | 2192 | 0 | 0 |
| Claude Sonnet 5.5 | validate_plan | tools | 3000 | 1525 | 3115 | 79 | 0 |
| Claude Sonnet 5.5 | simulate | tools | 300 | 2924 | 16515 | 106 | 64 |

#### D. Model time per trial, seconds

The gateway's count of the provider's time, summed over the trial's requests. Rate-limit waits and the tools' own time are not in it.

| model | task | arm | median | 90th percentile |
|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools | 2.7 | 6.7 |
| GPT 6.2 Sol | validate_domain | no tools | 2.5 | 4.4 |
| GPT 6.2 Sol | validate_problem | no tools | 2.1 | 5.0 |
| GPT 6.2 Sol | validate_plan | no tools | 2.2 | 3.7 |
| GPT 6.2 Sol | simulate | no tools | 28.9 | 144.8 |
| GPT 6.2 Sol | solve | tools | 13.2 | 26.7 |
| GPT 6.2 Sol | validate_domain | tools | 10.4 | 17.5 |
| GPT 6.2 Sol | validate_problem | tools | 12.8 | 19.8 |
| GPT 6.2 Sol | validate_plan | tools | 15.9 | 26.1 |
| GPT 6.2 Sol | simulate | tools | 48.4 | 153.1 |
| Gemini 3.1 Pro | solve | no tools | 24.2 | 64.6 |
| Gemini 3.1 Pro | validate_domain | no tools | 24.6 | 86.6 |
| Gemini 3.1 Pro | validate_problem | no tools | 13.3 | 40.7 |
| Gemini 3.1 Pro | validate_plan | no tools | 19.6 | 46.8 |
| Gemini 3.1 Pro | simulate | no tools | 56.7 | 169.3 |
| Gemini 3.1 Pro | solve | tools | 18.4 | 29.8 |
| Gemini 3.1 Pro | validate_domain | tools | 15.1 | 23.6 |
| Gemini 3.1 Pro | validate_problem | tools | 16.4 | 24.3 |
| Gemini 3.1 Pro | validate_plan | tools | 17.9 | 28.5 |
| Gemini 3.1 Pro | simulate | tools | 53.8 | 164.3 |
| Claude Haiku 5.5 | solve | no tools | 5.8 | 23.7 |
| Claude Haiku 5.5 | validate_domain | no tools | 6.2 | 9.6 |
| Claude Haiku 5.5 | validate_problem | no tools | 5.6 | 9.6 |
| Claude Haiku 5.5 | validate_plan | no tools | 6.1 | 12.8 |
| Claude Haiku 5.5 | simulate | no tools | 15.7 | 66.7 |
| Claude Haiku 5.5 | solve | tools | 8.2 | 18.2 |
| Claude Haiku 5.5 | validate_domain | tools | 4.9 | 8.6 |
| Claude Haiku 5.5 | validate_problem | tools | 7.3 | 15.1 |
| Claude Haiku 5.5 | validate_plan | tools | 8.6 | 13.8 |
| Claude Haiku 5.5 | simulate | tools | 17.4 | 59.5 |
| Claude Sonnet 5.5 | solve | no tools | 5.4 | 15.6 |
| Claude Sonnet 5.5 | validate_domain | no tools | 4.7 | 7.8 |
| Claude Sonnet 5.5 | validate_problem | no tools | 3.4 | 5.8 |
| Claude Sonnet 5.5 | validate_plan | no tools | 4.6 | 11.6 |
| Claude Sonnet 5.5 | simulate | no tools | 21.8 | 97.3 |
| Claude Sonnet 5.5 | solve | tools | 9.3 | 18.8 |
| Claude Sonnet 5.5 | validate_domain | tools | 5.9 | 10.2 |
| Claude Sonnet 5.5 | validate_problem | tools | 8.0 | 13.7 |
| Claude Sonnet 5.5 | validate_plan | tools | 9.4 | 16.9 |
| Claude Sonnet 5.5 | simulate | tools | 22.2 | 94.0 |
| GPT 6.2 Sol | PlanBench Blocksworld | no tools | 3.0 | 4.6 |
| GPT 6.2 Sol | PlanBench Mystery | no tools | 3.8 | 6.0 |
| GPT 6.2 Sol | PlanBench Blocksworld | tools | 7.9 | 11.1 |
| GPT 6.2 Sol | PlanBench Mystery | tools | 7.6 | 9.0 |
| Gemini 3.1 Pro | PlanBench Blocksworld | no tools | 10.2 | 17.9 |
| Gemini 3.1 Pro | PlanBench Mystery | no tools | 37.4 | 104.1 |
| Gemini 3.1 Pro | PlanBench Blocksworld | tools | 17.1 | 30.3 |
| Gemini 3.1 Pro | PlanBench Mystery | tools | 24.3 | 36.4 |
| Claude Haiku 5.5 | PlanBench Blocksworld | no tools | 3.0 | 4.6 |
| Claude Haiku 5.5 | PlanBench Mystery | no tools | 10.4 | 26.1 |
| Claude Haiku 5.5 | PlanBench Blocksworld | tools | 6.5 | 9.2 |
| Claude Haiku 5.5 | PlanBench Mystery | tools | 6.6 | 9.8 |
| Claude Sonnet 5.5 | PlanBench Blocksworld | no tools | 2.4 | 3.4 |
| Claude Sonnet 5.5 | PlanBench Mystery | no tools | 6.7 | 12.4 |
| Claude Sonnet 5.5 | PlanBench Blocksworld | tools | 5.6 | 7.3 |
| Claude Sonnet 5.5 | PlanBench Mystery | tools | 5.6 | 6.7 |


### Added 2026-12-06: the six hosted open models' PlanBench runs, output cap and tokens (post hoc; in tex as two bullets in External Check on PlanBench, branch `paper/hosted-runs-audit`)

Provenance: `tools/reanalysis/planbench_hub_open_cap_tokens.py` on the stored records of the
six hosted open-weight models' PlanBench runs (the answers and grades are those of the
frozen analysis `5f508e9c…`; nothing is graded again). It closes the item that STATUS
listed as not computed. The token sums are the rows' own figures and equal the totals in
the frozen analysis's output for every model and arm.

- **Headline:** recounted under a cap of 4,096 or 8,192 output tokens per response, no
  cell of the six models changes (under 2,048, four tool-arm cells lose 1 to 3 right
  answers). Thinking is off and the answers are short: the median trial writes 6 to 98
  output tokens in 23 of the 24 cells, and 1,259 for Qwen3.5-397B on Mystery with tools,
  where it writes the PDDL into its tool calls.
- **Tokens, tools over no tools:** 4.11 to 5.95 times for the four models that do not
  call the planner, at about one request per trial (the tool list is sent with the
  request); 6.03 to 26.56 times for the two that call (Qwen3.6-27B, Qwen3.5-397B).
- **Do NOT** rank the models by tokens or by cap, pool them, or quote a recounted figure
  as a registered result. Say "recounted under a cap of", never "at a cap of".

*Generated by `tools/reanalysis/planbench_hub_open_cap_tokens.py`. Post hoc and descriptive: a recount of stored answers and stored token figures of the six hosted open-weight models' PlanBench runs. Not registered. Each model is its own corpus.*

#### A. PlanBench, hosted open models: right, and every response within an output cap (of 600)

Thinking is off, so a response is its answer. A recount of the same answers; a model given a smaller budget might have answered differently.

| model | domain | arm | right as run | within 8,192 | within 4,096 | within 2,048 |
|---|---|---|---|---|---|---|
| Qwen3.6-35B | Blocksworld | no tools | 155 | 155 | 155 | 155 |
| Qwen3.6-35B | Mystery | no tools | 7 | 7 | 7 | 7 |
| Qwen3.6-35B | Blocksworld | tools | 129 | 129 | 129 | 128 |
| Qwen3.6-35B | Mystery | tools | 16 | 16 | 16 | 16 |
| Qwen3.5-35B | Blocksworld | no tools | 161 | 161 | 161 | 161 |
| Qwen3.5-35B | Mystery | no tools | 7 | 7 | 7 | 7 |
| Qwen3.5-35B | Blocksworld | tools | 130 | 130 | 130 | 130 |
| Qwen3.5-35B | Mystery | tools | 18 | 18 | 18 | 17 |
| Qwen3.5-122B | Blocksworld | no tools | 252 | 252 | 252 | 252 |
| Qwen3.5-122B | Mystery | no tools | 29 | 29 | 29 | 29 |
| Qwen3.5-122B | Blocksworld | tools | 210 | 210 | 210 | 210 |
| Qwen3.5-122B | Mystery | tools | 25 | 25 | 25 | 25 |
| Qwen3.5-397B | Blocksworld | no tools | 370 | 370 | 370 | 370 |
| Qwen3.5-397B | Mystery | no tools | 22 | 22 | 22 | 22 |
| Qwen3.5-397B | Blocksworld | tools | 383 | 383 | 383 | 383 |
| Qwen3.5-397B | Mystery | tools | 259 | 259 | 259 | 256 |
| Qwen3.6-27B | Blocksworld | no tools | 240 | 240 | 240 | 240 |
| Qwen3.6-27B | Mystery | no tools | 28 | 28 | 28 | 28 |
| Qwen3.6-27B | Blocksworld | tools | 273 | 273 | 273 | 270 |
| Qwen3.6-27B | Mystery | tools | 60 | 60 | 60 | 60 |
| Nemotron-3-Nano-30B | Blocksworld | no tools | 43 | 43 | 43 | 43 |
| Nemotron-3-Nano-30B | Mystery | no tools | 2 | 2 | 2 | 2 |
| Nemotron-3-Nano-30B | Blocksworld | tools | 7 | 7 | 7 | 7 |
| Nemotron-3-Nano-30B | Mystery | tools | 2 | 2 | 2 | 2 |

#### B. PlanBench, hosted open models: tokens per trial

Output tokens of a trial summed over its requests; all tokens are input and output together, the input summed over the trial's requests. The ratio is the tools arm's mean over the no-tools arm's mean.

| model | domain | arm | output tokens, median | output tokens, 90th percentile | requests per trial (mean) | all tokens per trial (mean) | tools over no tools |
|---|---|---|---|---|---|---|---|
| Qwen3.6-35B | Blocksworld | no tools | 77 | 102 | 1.00 | 855 |  |
| Qwen3.6-35B | Blocksworld | tools | 77 | 105 | 1.03 | 4,627 | 5.41 |
| Qwen3.6-35B | Mystery | no tools | 51 | 84 | 1.00 | 1,035 |  |
| Qwen3.6-35B | Mystery | tools | 50 | 78 | 1.00 | 4,259 | 4.11 |
| Qwen3.5-35B | Blocksworld | no tools | 77 | 102 | 1.00 | 869 |  |
| Qwen3.5-35B | Blocksworld | tools | 75 | 104 | 1.01 | 4,420 | 5.09 |
| Qwen3.5-35B | Mystery | no tools | 51 | 84 | 1.00 | 994 |  |
| Qwen3.5-35B | Mystery | tools | 50 | 78 | 1.00 | 4,287 | 4.31 |
| Qwen3.5-122B | Blocksworld | no tools | 81 | 115 | 1.00 | 845 |  |
| Qwen3.5-122B | Blocksworld | tools | 79 | 110 | 1.00 | 4,275 | 5.06 |
| Qwen3.5-122B | Mystery | no tools | 53 | 78 | 1.00 | 779 |  |
| Qwen3.5-122B | Mystery | tools | 59 | 79 | 1.00 | 4,186 | 5.38 |
| Qwen3.5-397B | Blocksworld | no tools | 81 | 117 | 1.00 | 852 |  |
| Qwen3.5-397B | Blocksworld | tools | 98 | 1519 | 2.01 | 10,694 | 12.54 |
| Qwen3.5-397B | Mystery | no tools | 47 | 71 | 1.00 | 732 |  |
| Qwen3.5-397B | Mystery | tools | 1259 | 3742 | 3.28 | 19,442 | 26.56 |
| Qwen3.6-27B | Blocksworld | no tools | 69 | 103 | 1.00 | 881 |  |
| Qwen3.6-27B | Blocksworld | tools | 81 | 1120 | 1.71 | 9,114 | 10.35 |
| Qwen3.6-27B | Mystery | no tools | 53 | 80 | 1.00 | 874 |  |
| Qwen3.6-27B | Mystery | tools | 59 | 933 | 1.15 | 5,276 | 6.03 |
| Nemotron-3-Nano-30B | Blocksworld | no tools | 70 | 99 | 1.00 | 823 |  |
| Nemotron-3-Nano-30B | Blocksworld | tools | 6 | 70 | 1.00 | 4,419 | 5.37 |
| Nemotron-3-Nano-30B | Mystery | no tools | 52 | 76 | 1.00 | 728 |  |
| Nemotron-3-Nano-30B | Mystery | tools | 6 | 60 | 1.00 | 4,335 | 5.95 |

### Added 2026-12-10: tool choice "called" for the frontier runs, how the lost traces ended and the verdict errors of the six hosted open models (frozen outputs, copied; in tex as Table `tab:frontier`, Table `tab:lost-traces` and one bullet under RQ1, branch `claude/ecstatic-rubin-nyms4p`)

Provenance: the two frozen outputs of the hosted runs, read and not recomputed: `hosted_runs.json`
and `hosted_runs.md` of package `8353f75e…` (the run of 2026-12-04, which holds Runs A, C, D, E and
B; its cells of A, C, D and E are identical to those of the run of 2026-12-02) and
`hosted_open_runs.json` and `hosted_open_runs.md` of package `729e7e61…` (the run of 2026-12-05
that read Runs H, I, J, K and N). No trial was read, no analysis was run again and no frozen file
was changed. Run letters: B Qwen3.6-35B, H Qwen3.6-27B, I Qwen3.5-35B, J Qwen3.5-122B,
K Qwen3.5-397B, N Nemotron-3-Nano-30B. Each model is its own corpus: never pooled or ranked.

#### Hosted runs: RQ2, the right tool was called, frontier runs (tool arm)

The field `right_called` of the frozen output: right only plus right with another tool, over the
classed trials. The counts are those of "Hosted runs: RQ2, which tool was called" above; the
interval is the output's (domain-cluster bootstrap). Rows of Table `tab:frontier`, column "called",
from `tools/reanalysis/hosted_runs_tex.py`, which halts unless the share is the share the counts give.

| run | task | right only | right + other | the right tool was called, share of the classed trials [95% interval] |
|---|---|---|---|---|
| A | solve | 267 | 26 | 97.7 [93.0, 100.0] |
| A | validate_domain | 359 | 1 | 100.0 [100.0, 100.0] |
| A | validate_problem | 599 | 1 | 100.0 [100.0, 100.0] |
| A | validate_plan | 3000 | 0 | 100.0 [100.0, 100.0] |
| A | simulate | 300 | 0 | 100.0 [100.0, 100.0] |
| C | solve | 258 | 11 | 89.7 [79.0, 98.0] |
| C | validate_domain | 360 | 0 | 100.0 [100.0, 100.0] |
| C | validate_problem | 598 | 2 | 100.0 [100.0, 100.0] |
| C | validate_plan | 2550 | 0 | 85.0 [81.3, 88.5] |
| C | simulate | 295 | 1 | 98.7 [97.3, 99.7] |
| D | solve | 214 | 17 | 77.0 [65.0, 87.0] |
| D | validate_domain | 360 | 0 | 100.0 [100.0, 100.0] |
| D | validate_problem | 414 | 186 | 100.0 [100.0, 100.0] |
| D | validate_plan | 2869 | 127 | 99.9 [99.7, 100.0] |
| D | simulate | 296 | 4 | 100.0 [100.0, 100.0] |
| E | solve | 250 | 36 | 95.3 [92.7, 97.7] |
| E | validate_domain | 359 | 1 | 100.0 [100.0, 100.0] |
| E | validate_problem | 600 | 0 | 100.0 [100.0, 100.0] |
| E | validate_plan | 2947 | 30 | 99.2 [98.6, 99.8] |
| E | simulate | 300 | 0 | 100.0 [100.0, 100.0] |

#### Hosted open models: verdict errors on the validation tasks

The table "Hosted runs: verdict errors on the validation tasks" of the two frozen outputs, rows
copied without change (Run B from the output of `8353f75e…`, the others from `729e7e61…`).
Registered output, not post hoc.

| run | task | arm | valid inputs | called invalid | no verdict | of which error rows | of which over the visible cap | invalid inputs | called valid | no verdict | of which error rows | of which over the visible cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B | validate_domain | no tools | 300 | 62 | 0 | 0 | 0 | 60 | 18 | 1 | 0 | 0 |
| B | validate_domain | tools | 300 | 2 | 0 | 0 | 0 | 60 | 0 | 2 | 0 | 0 |
| B | validate_problem | no tools | 300 | 32 | 0 | 0 | 0 | 300 | 131 | 0 | 0 | 0 |
| B | validate_problem | tools | 300 | 6 | 0 | 0 | 0 | 300 | 13 | 12 | 0 | 0 |
| B | validate_plan | no tools | 1500 | 136 | 21 | 0 | 0 | 1500 | 120 | 22 | 0 | 0 |
| B | validate_plan | tools | 1500 | 36 | 4 | 0 | 0 | 1500 | 15 | 2 | 0 | 0 |
| H | validate_domain | no tools | 300 | 199 | 1 | 0 | 0 | 60 | 8 | 0 | 0 | 0 |
| H | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| H | validate_problem | no tools | 300 | 21 | 0 | 0 | 0 | 300 | 97 | 0 | 0 | 0 |
| H | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 7 | 0 | 0 | 0 |
| H | validate_plan | no tools | 1500 | 54 | 42 | 0 | 0 | 1500 | 42 | 17 | 0 | 0 |
| H | validate_plan | tools | 1500 | 30 | 0 | 0 | 0 | 1500 | 0 | 1 | 0 | 0 |
| I | validate_domain | no tools | 300 | 66 | 1 | 0 | 0 | 60 | 20 | 1 | 0 | 0 |
| I | validate_domain | tools | 300 | 6 | 1 | 0 | 0 | 60 | 3 | 3 | 0 | 0 |
| I | validate_problem | no tools | 300 | 32 | 0 | 0 | 0 | 300 | 126 | 1 | 0 | 0 |
| I | validate_problem | tools | 300 | 2 | 1 | 0 | 0 | 300 | 14 | 11 | 0 | 0 |
| I | validate_plan | no tools | 1500 | 127 | 32 | 0 | 0 | 1500 | 123 | 18 | 0 | 0 |
| I | validate_plan | tools | 1500 | 28 | 1 | 0 | 0 | 1500 | 16 | 4 | 0 | 0 |
| J | validate_domain | no tools | 300 | 171 | 41 | 0 | 0 | 60 | 2 | 9 | 0 | 0 |
| J | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 1 | 0 | 0 |
| J | validate_problem | no tools | 300 | 82 | 5 | 0 | 0 | 300 | 110 | 5 | 0 | 0 |
| J | validate_problem | tools | 300 | 0 | 0 | 0 | 0 | 300 | 21 | 1 | 0 | 0 |
| J | validate_plan | no tools | 1500 | 115 | 39 | 0 | 0 | 1500 | 79 | 16 | 0 | 0 |
| J | validate_plan | tools | 1500 | 4 | 0 | 0 | 0 | 1500 | 7 | 0 | 0 | 0 |
| K | validate_domain | no tools | 300 | 134 | 4 | 0 | 0 | 60 | 14 | 2 | 0 | 0 |
| K | validate_domain | tools | 300 | 0 | 0 | 0 | 0 | 60 | 0 | 0 | 0 | 0 |
| K | validate_problem | no tools | 300 | 60 | 5 | 0 | 0 | 300 | 108 | 1 | 0 | 0 |
| K | validate_problem | tools | 300 | 1 | 0 | 0 | 0 | 300 | 6 | 9 | 0 | 0 |
| K | validate_plan | no tools | 1500 | 83 | 30 | 0 | 0 | 1500 | 48 | 20 | 0 | 0 |
| K | validate_plan | tools | 1500 | 20 | 1 | 0 | 0 | 1500 | 0 | 4 | 0 | 0 |
| N | validate_domain | no tools | 300 | 137 | 0 | 0 | 0 | 60 | 27 | 0 | 0 | 0 |
| N | validate_domain | tools | 300 | 39 | 10 | 0 | 0 | 60 | 21 | 5 | 0 | 0 |
| N | validate_problem | no tools | 300 | 81 | 0 | 0 | 0 | 300 | 129 | 0 | 0 | 0 |
| N | validate_problem | tools | 300 | 29 | 83 | 0 | 0 | 300 | 57 | 107 | 0 | 0 |
| N | validate_plan | no tools | 1500 | 1251 | 0 | 0 | 0 | 1500 | 156 | 0 | 0 | 0 |
| N | validate_plan | tools | 1500 | 118 | 788 | 0 | 0 | 1500 | 23 | 839 | 0 | 0 |

#### Hosted open models: RQ3 on simulate, how the wrong answers ended

The simulate rows of the table "Hosted runs: RQ3, tool right and final answer wrong (tool arm)" of
the two frozen outputs, copied without change. The other tasks' three main endings are in "Tool
choice and use of the tool's result" above.

| run | task | trials | tool right | answer wrong | of which over the visible cap | share [95% interval] | how the wrong answers ended | error rows left out |
|---|---|---|---|---|---|---|---|---|
| B | simulate | 300 | 259 | 199 | 0 | 76.8 [65.8, 86.7] | format_parse_fail 34; refused for length (no room) 130; stopped at the allowance the window left 16; trajectory_mismatch 19 | 0 |
| H | simulate | 300 | 293 | 167 | 0 | 57.0 [42.9, 71.3] | format_parse_fail 3; refused for length (no room) 143; stopped at the allowance the window left 20; trajectory_mismatch 1 | 0 |
| I | simulate | 300 | 257 | 198 | 0 | 77.0 [67.4, 86.1] | format_parse_fail 43; refused for length (no room) 124; stopped at the allowance the window left 15; trajectory_mismatch 16 | 0 |
| J | simulate | 300 | 290 | 213 | 0 | 73.4 [64.6, 82.5] | format_parse_fail 42; refused for length (no room) 140; stopped at the allowance the window left 18; trajectory_mismatch 13 | 0 |
| K | simulate | 300 | 294 | 188 | 0 | 63.9 [51.9, 75.5] | format_parse_fail 19; refused for length (no room) 144; stopped at the allowance the window left 19; trajectory_mismatch 6 | 0 |
| N | simulate | 300 | 80 | 79 | 0 | 98.8 [96.3, 100.0] (k = 14 domains) | format_parse_fail 49; refused for length (no room) 23; stopped at the allowance the window left 2; stopped at the cap with an answer 1; trajectory_mismatch 4 | 0 |

#### Hosted runs: how the lost traces ended, ten models (the rows of Table `tab:lost-traces`)

From `tools/reanalysis/hosted_lost_traces_tex.py`, which reads the two frozen outputs and halts
unless the endings of a row sum to its wrong answers. The columns group the endings of the frozen
column "how the wrong answers ended": trace differs = `trajectory_mismatch`; no readable trace =
`format_parse_fail`; stopped at the cap or no room = "stopped at the cap with an answer", "stopped
at the cap with no answer", "refused for length (no room)" and "stopped at the allowance the window
left", summed; turn limit, no answer = "loop exhausted". The four frontier rows are the rows of
"Hosted runs: RQ3, tool right and final answer wrong" above. No lost trace of any model ended at
the turn limit. Nemotron-3-Nano-30B reached the limit in 182 of its 300 simulate trials (frozen
output, "trials that ended at the tool-turn limit"); none of the 79 lost traces counted here is
one of them, and its tool returned the right trace in 80 trials.
**Later the same day (Omer):** the column "turn limit, no answer" is not in the tex table, whose
caption states that it is zero; the generator halts if it is ever not zero. It is kept below as
the record. In Table `tab:frontier` "alone" is shown without its interval; the intervals are in
"Hosted runs: RQ2, which tool was called" above.

| model | tool right | answer wrong | share (%) | over the visible cap | trace differs | no readable trace | stopped at the cap or no room | turn limit, no answer |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | 298 | 100 | 33.6 | 50 | 35 | 15 | 0 | 0 |
| Gemini 3.1 Pro | 292 | 79 | 27.1 | 57 | 0 | 12 | 10 | 0 |
| Claude Haiku 5.5 | 287 | 143 | 49.8 | 58 | 27 | 51 | 7 | 0 |
| Claude Sonnet 5.5 | 296 | 148 | 50.0 | 70 | 63 | 12 | 3 | 0 |
| Qwen3.6-35B | 259 | 199 | 76.8 | 0 | 19 | 34 | 146 | 0 |
| Qwen3.5-35B | 257 | 198 | 77.0 | 0 | 16 | 43 | 139 | 0 |
| Qwen3.5-122B | 290 | 213 | 73.4 | 0 | 13 | 42 | 158 | 0 |
| Qwen3.5-397B | 294 | 188 | 63.9 | 0 | 6 | 19 | 163 | 0 |
| Qwen3.6-27B | 293 | 167 | 57.0 | 0 | 1 | 3 | 163 | 0 |
| Nemotron-3-Nano-30B | 80 | 79 | 98.8 | 0 | 4 | 49 | 26 | 0 |

## Token consumption of the hosted runs — ten models, tools against no tools (added 2026-12-05; post hoc, descriptive, not registered; in tex as Table `tab:tokens` and the subsection Token Consumption, branch `paper/drop-filed-planbench`)

Provenance: `tools/reanalysis/hosted_token_consumption.py` on the stored per-request token
counts of ten complete hosted runs: the four frontier models (Runs A, C, D, E), the hosted
Qwen3.6-35B (B), Qwen3.6-27B (H), Qwen3.5-35B (I), Qwen3.5-122B (J), Qwen3.5-397B (K) and
Nemotron-3-Nano-30B (N, added the same evening; the nine earlier runs reproduce exactly).
"Right" is the registered grade of the frozen analyses (`8353f75e…`, `729e7e61…`), exported
per trial from the frozen code; the script reproduces the trial and right counts of every
cell and halts on a difference. Nothing is graded again. Asked by Omer on 2026-12-04
("I want this evaluation": tokens, not money, over a range of prices) and kept in the
paper on 2026-12-05. The outputs
are kept locally and are not in git.

- **Quote this:** a trial with tools uses more tokens than a trial without in all 50 cells:
  1.97 to 9.65 times for nine models (input alone 6.7 to 26.8 times) and 16.47 to 47.49
  times for Nemotron-3-Nano-30B (input 16.5 to 69.6 times; its tool-arm trials run to 2.3 to
  8.7 requests). With tools the four frontier models
  think less: 0.03 to 0.51 times the unaided thinking tokens off simulate (interval below
  1 in 15 of 16 cells; Sonnet validate_problem 0.46 [0.21, 1.05]), 0.19 to 0.76 on
  simulate.
- **Generated tokens** (thinking and answer): interval below 1 in 17 cells (Gemini solve,
  validate_domain, validate_plan; 14 hosted open cells, among them validate_plan and
  simulate for all five) and above 1 in 22 (all five tasks for Nemotron; GPT and Sonnet on the four tasks other than
  simulate, Haiku validate_problem and validate_plan, validate_problem for all five
  hosted open models, solve for the two 35B models).
- **Priced 5:1:** below 1 with its whole interval in one cell (Qwen3.5-397B simulate 0.82
  [0.69, 0.97]); point estimate below 1 in three more (Gemini validate_domain 0.78,
  Qwen3.5-122B simulate 0.85, Qwen3.6-27B simulate 0.84); up to 8.68 elsewhere for nine models
  and up to 65.26 for Nemotron.
- **Do NOT** write that the tools are cheaper in tokens (Omer, 2026-12-04). Do NOT quote a
  recounted figure as the result of a capped run: say "recounted under a cap of", never
  "at a cap of". Do NOT rank or pool the models. No caching discount is applied.

*Generated by `tools/reanalysis/hosted_token_consumption.py`. Post hoc and descriptive: stored token counts of the hosted runs, joined to the grades of the frozen analyses (every cell's trial and right counts reproduced). Not registered. Each model is its own corpus; tokens of different models are different units.*

#### 1. Tokens per trial (means)

Input is summed over the trial's requests. Answer = output that is not thinking (text and tool calls).

| model | task | arm | trials | right | requests | input | of it cached | thinking | answer |
|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools | 300 | 299 | 1.00 | 1,090 | 0 | 61 | 142 |
| GPT 6.2 Sol | solve | tools | 300 | 298 | 2.16 | 9,313 | 0 | 31 | 1,116 |
| GPT 6.2 Sol | validate_domain | no tools | 360 | 275 | 1.00 | 734 | 0 | 38 | 75 |
| GPT 6.2 Sol | validate_domain | tools | 360 | 357 | 2.04 | 7,392 | 0 | 1 | 771 |
| GPT 6.2 Sol | validate_problem | no tools | 600 | 532 | 1.00 | 1,052 | 0 | 30 | 84 |
| GPT 6.2 Sol | validate_problem | tools | 600 | 599 | 2.00 | 8,087 | 0 | 1 | 984 |
| GPT 6.2 Sol | validate_plan | no tools | 3000 | 2953 | 1.00 | 1,237 | 0 | 25 | 82 |
| GPT 6.2 Sol | validate_plan | tools | 3000 | 2957 | 2.00 | 9,432 | 0 | 2 | 1,080 |
| GPT 6.2 Sol | simulate | no tools | 300 | 211 | 1.00 | 1,343 | 0 | 107 | 4,477 |
| GPT 6.2 Sol | simulate | tools | 300 | 198 | 2.00 | 34,626 | 0 | 21 | 4,413 |
| Gemini 3.1 Pro | solve | no tools | 300 | 299 | 1.00 | 1,209 | 0 | 3,400 | 179 |
| Gemini 3.1 Pro | solve | tools | 300 | 299 | 1.97 | 9,612 | 683 | 672 | 1,410 |
| Gemini 3.1 Pro | validate_domain | no tools | 360 | 334 | 1.00 | 800 | 0 | 3,736 | 207 |
| Gemini 3.1 Pro | validate_domain | tools | 360 | 360 | 2.00 | 8,466 | 568 | 748 | 772 |
| Gemini 3.1 Pro | validate_problem | no tools | 600 | 590 | 1.00 | 1,165 | 0 | 1,803 | 149 |
| Gemini 3.1 Pro | validate_problem | tools | 600 | 599 | 2.02 | 9,562 | 767 | 617 | 1,136 |
| Gemini 3.1 Pro | validate_plan | no tools | 3000 | 2986 | 1.00 | 1,386 | 0 | 2,323 | 405 |
| Gemini 3.1 Pro | validate_plan | tools | 3000 | 2982 | 1.85 | 10,000 | 989 | 751 | 1,233 |
| Gemini 3.1 Pro | simulate | no tools | 300 | 194 | 1.00 | 1,498 | 0 | 5,048 | 4,520 |
| Gemini 3.1 Pro | simulate | tools | 300 | 216 | 2.00 | 31,487 | 1,715 | 3,445 | 5,634 |
| Claude Haiku 5.5 | solve | no tools | 300 | 294 | 1.00 | 1,628 | 0 | 1,884 | 495 |
| Claude Haiku 5.5 | solve | tools | 300 | 284 | 2.04 | 17,503 | 12,552 | 653 | 2,092 |
| Claude Haiku 5.5 | validate_domain | no tools | 360 | 322 | 1.00 | 1,109 | 668 | 982 | 433 |
| Claude Haiku 5.5 | validate_domain | tools | 360 | 360 | 2.00 | 13,768 | 12,497 | 154 | 1,156 |
| Claude Haiku 5.5 | validate_problem | no tools | 600 | 560 | 1.00 | 1,587 | 0 | 824 | 444 |
| Claude Haiku 5.5 | validate_problem | tools | 600 | 595 | 2.05 | 16,164 | 12,211 | 347 | 2,028 |
| Claude Haiku 5.5 | validate_plan | no tools | 3000 | 2913 | 1.00 | 1,900 | 682 | 1,194 | 636 |
| Claude Haiku 5.5 | validate_plan | tools | 3000 | 2923 | 2.00 | 19,583 | 12,832 | 449 | 2,128 |
| Claude Haiku 5.5 | simulate | no tools | 300 | 144 | 1.00 | 2,047 | 0 | 3,135 | 4,765 |
| Claude Haiku 5.5 | simulate | tools | 300 | 144 | 2.04 | 50,765 | 13,733 | 2,368 | 5,638 |
| Claude Sonnet 5.5 | solve | no tools | 300 | 298 | 1.00 | 1,628 | 0 | 473 | 557 |
| Claude Sonnet 5.5 | solve | tools | 300 | 295 | 2.10 | 17,067 | 12,787 | 55 | 2,011 |
| Claude Sonnet 5.5 | validate_domain | no tools | 360 | 359 | 1.00 | 1,109 | 629 | 194 | 449 |
| Claude Sonnet 5.5 | validate_domain | tools | 360 | 360 | 2.00 | 13,667 | 12,601 | 6 | 1,060 |
| Claude Sonnet 5.5 | validate_problem | no tools | 600 | 588 | 1.00 | 1,587 | 0 | 55 | 362 |
| Claude Sonnet 5.5 | validate_problem | tools | 600 | 597 | 2.02 | 15,182 | 11,965 | 25 | 1,486 |
| Claude Sonnet 5.5 | validate_plan | no tools | 3000 | 2977 | 1.00 | 1,900 | 679 | 497 | 472 |
| Claude Sonnet 5.5 | validate_plan | tools | 3000 | 2976 | 2.00 | 17,843 | 13,613 | 46 | 1,881 |
| Claude Sonnet 5.5 | simulate | no tools | 300 | 170 | 1.00 | 2,047 | 0 | 1,170 | 5,800 |
| Claude Sonnet 5.5 | simulate | tools | 300 | 148 | 2.01 | 48,640 | 12,110 | 563 | 6,670 |
| Qwen3.6-35B | solve | no tools | 300 | 205 | 1.00 | 1,182 | 0 | 0 | 3,825 |
| Qwen3.6-35B | solve | tools | 300 | 227 | 2.93 | 22,362 | 0 | 0 | 4,611 |
| Qwen3.6-35B | validate_domain | no tools | 360 | 279 | 1.00 | 794 | 0 | 0 | 1,234 |
| Qwen3.6-35B | validate_domain | tools | 360 | 356 | 2.02 | 9,328 | 0 | 0 | 899 |
| Qwen3.6-35B | validate_problem | no tools | 600 | 437 | 1.00 | 1,148 | 0 | 0 | 1,047 |
| Qwen3.6-35B | validate_problem | tools | 600 | 569 | 2.06 | 11,021 | 0 | 0 | 1,535 |
| Qwen3.6-35B | validate_plan | no tools | 3000 | 2701 | 1.00 | 1,354 | 0 | 0 | 2,095 |
| Qwen3.6-35B | validate_plan | tools | 3000 | 2943 | 1.93 | 11,595 | 0 | 0 | 1,623 |
| Qwen3.6-35B | simulate | no tools | 300 | 104 | 1.00 | 1,457 | 0 | 0 | 4,556 |
| Qwen3.6-35B | simulate | tools | 300 | 73 | 1.69 | 11,848 | 0 | 0 | 2,516 |
| Qwen3.6-27B | solve | no tools | 300 | 239 | 1.00 | 1,182 | 0 | 0 | 3,340 |
| Qwen3.6-27B | solve | tools | 300 | 278 | 2.85 | 18,253 | 0 | 0 | 2,721 |
| Qwen3.6-27B | validate_domain | no tools | 360 | 152 | 1.00 | 794 | 0 | 0 | 906 |
| Qwen3.6-27B | validate_domain | tools | 360 | 360 | 2.00 | 9,180 | 0 | 0 | 732 |
| Qwen3.6-27B | validate_problem | no tools | 600 | 482 | 1.00 | 1,148 | 0 | 0 | 862 |
| Qwen3.6-27B | validate_problem | tools | 600 | 593 | 2.00 | 10,212 | 0 | 0 | 1,096 |
| Qwen3.6-27B | validate_plan | no tools | 3000 | 2845 | 1.00 | 1,354 | 0 | 0 | 1,899 |
| Qwen3.6-27B | validate_plan | tools | 3000 | 2969 | 2.01 | 11,852 | 0 | 0 | 1,356 |
| Qwen3.6-27B | simulate | no tools | 300 | 122 | 1.00 | 1,457 | 0 | 0 | 4,451 |
| Qwen3.6-27B | simulate | tools | 300 | 126 | 1.50 | 9,863 | 0 | 0 | 2,012 |
| Qwen3.5-35B | solve | no tools | 300 | 209 | 1.00 | 1,182 | 0 | 0 | 3,917 |
| Qwen3.5-35B | solve | tools | 300 | 223 | 2.78 | 20,764 | 0 | 0 | 4,431 |
| Qwen3.5-35B | validate_domain | no tools | 360 | 272 | 1.00 | 794 | 0 | 0 | 1,326 |
| Qwen3.5-35B | validate_domain | tools | 360 | 347 | 2.09 | 10,008 | 0 | 0 | 972 |
| Qwen3.5-35B | validate_problem | no tools | 600 | 441 | 1.00 | 1,148 | 0 | 0 | 1,024 |
| Qwen3.5-35B | validate_problem | tools | 600 | 572 | 2.08 | 11,236 | 0 | 0 | 1,501 |
| Qwen3.5-35B | validate_plan | no tools | 3000 | 2700 | 1.00 | 1,354 | 0 | 0 | 2,098 |
| Qwen3.5-35B | validate_plan | tools | 3000 | 2951 | 1.93 | 11,546 | 0 | 0 | 1,618 |
| Qwen3.5-35B | simulate | no tools | 300 | 107 | 1.00 | 1,457 | 0 | 0 | 4,522 |
| Qwen3.5-35B | simulate | tools | 300 | 72 | 1.78 | 13,038 | 0 | 0 | 2,565 |
| Qwen3.5-122B | solve | no tools | 300 | 215 | 1.00 | 1,182 | 0 | 0 | 4,403 |
| Qwen3.5-122B | solve | tools | 300 | 265 | 4.52 | 31,680 | 0 | 0 | 4,243 |
| Qwen3.5-122B | validate_domain | no tools | 360 | 137 | 1.00 | 794 | 0 | 0 | 1,677 |
| Qwen3.5-122B | validate_domain | tools | 360 | 359 | 2.00 | 9,169 | 0 | 0 | 792 |
| Qwen3.5-122B | validate_problem | no tools | 600 | 398 | 1.00 | 1,148 | 0 | 0 | 617 |
| Qwen3.5-122B | validate_problem | tools | 600 | 578 | 2.00 | 10,230 | 0 | 0 | 1,164 |
| Qwen3.5-122B | validate_plan | no tools | 3000 | 2751 | 1.00 | 1,354 | 0 | 0 | 1,741 |
| Qwen3.5-122B | validate_plan | tools | 3000 | 2989 | 2.01 | 11,834 | 0 | 0 | 1,368 |
| Qwen3.5-122B | simulate | no tools | 300 | 97 | 1.00 | 1,457 | 0 | 0 | 4,454 |
| Qwen3.5-122B | simulate | tools | 300 | 77 | 1.55 | 10,102 | 0 | 0 | 2,012 |
| Qwen3.5-397B | solve | no tools | 300 | 259 | 1.00 | 1,182 | 368 | 0 | 3,475 |
| Qwen3.5-397B | solve | tools | 300 | 280 | 3.95 | 26,500 | 17,801 | 0 | 3,612 |
| Qwen3.5-397B | validate_domain | no tools | 360 | 206 | 1.00 | 794 | 376 | 0 | 760 |
| Qwen3.5-397B | validate_domain | tools | 360 | 360 | 2.00 | 9,181 | 8,162 | 0 | 799 |
| Qwen3.5-397B | validate_problem | no tools | 600 | 426 | 1.00 | 1,148 | 444 | 0 | 623 |
| Qwen3.5-397B | validate_problem | tools | 600 | 584 | 2.03 | 10,438 | 7,808 | 0 | 1,310 |
| Qwen3.5-397B | validate_plan | no tools | 3000 | 2819 | 1.00 | 1,354 | 721 | 0 | 1,739 |
| Qwen3.5-397B | validate_plan | tools | 3000 | 2975 | 2.03 | 11,981 | 8,950 | 0 | 1,487 |
| Qwen3.5-397B | simulate | no tools | 300 | 105 | 1.00 | 1,457 | 401 | 0 | 4,502 |
| Qwen3.5-397B | simulate | tools | 300 | 106 | 1.50 | 9,800 | 5,662 | 0 | 1,957 |
| Nemotron-3-Nano-30B | solve | no tools | 300 | 1 | 1.00 | 1,144 | 0 | 0 | 2,279 |
| Nemotron-3-Nano-30B | solve | tools | 300 | 68 | 8.68 | 79,688 | 0 | 0 | 7,732 |
| Nemotron-3-Nano-30B | validate_domain | no tools | 360 | 196 | 1.00 | 780 | 0 | 0 | 7 |
| Nemotron-3-Nano-30B | validate_domain | tools | 360 | 285 | 2.34 | 12,835 | 0 | 0 | 998 |
| Nemotron-3-Nano-30B | validate_problem | no tools | 600 | 390 | 1.00 | 1,116 | 0 | 0 | 7 |
| Nemotron-3-Nano-30B | validate_problem | tools | 600 | 324 | 4.75 | 38,629 | 0 | 0 | 3,588 |
| Nemotron-3-Nano-30B | validate_plan | no tools | 3000 | 1593 | 1.00 | 1,312 | 0 | 0 | 7 |
| Nemotron-3-Nano-30B | validate_plan | tools | 3000 | 1232 | 6.33 | 56,331 | 0 | 0 | 6,317 |
| Nemotron-3-Nano-30B | simulate | no tools | 300 | 7 | 1.00 | 1,413 | 0 | 0 | 2,982 |
| Nemotron-3-Nano-30B | simulate | tools | 300 | 1 | 7.34 | 64,543 | 0 | 0 | 7,826 |

#### 2. Tools over no tools, per trial

Generated = thinking + answer. Priced = input + 5 x generated. 95% intervals over domains.

| model | task | input | thinking | generated | all tokens | priced 5:1 |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | 8.55 [7.44, 9.95] | 0.51 [0.27, 0.76] | 5.66 [4.92, 6.62] | 8.09 [7.16, 9.24] | 7.15 [6.44, 8.02] |
| GPT 6.2 Sol | validate_domain | 10.07 [8.88, 11.60] | 0.03 [0.00, 0.08] | 6.85 [4.89, 9.17] | 9.65 [8.79, 10.68] | 8.68 [7.74, 9.45] |
| GPT 6.2 Sol | validate_problem | 7.68 [7.04, 8.52] | 0.03 [0.00, 0.06] | 8.67 [6.82, 11.28] | 7.78 [7.24, 8.48] | 8.03 [7.41, 8.71] |
| GPT 6.2 Sol | validate_plan | 7.63 [7.02, 8.42] | 0.06 [0.01, 0.13] | 10.11 [8.21, 12.33] | 7.83 [7.35, 8.45] | 8.38 [8.08, 8.72] |
| GPT 6.2 Sol | simulate | 25.78 [19.81, 31.80] | 0.19 [0.12, 0.26] | 0.97 [0.84, 1.13] | 6.59 [5.74, 7.78] | 2.34 [2.07, 2.72] |
| Gemini 3.1 Pro | solve | 7.95 [7.25, 8.83] | 0.20 [0.14, 0.27] | 0.58 [0.47, 0.72] | 2.44 [2.08, 2.89] | 1.05 [0.87, 1.28] |
| Gemini 3.1 Pro | validate_domain | 10.58 [9.40, 12.12] | 0.20 [0.16, 0.26] | 0.39 [0.30, 0.51] | 2.11 [1.72, 2.63] | 0.78 [0.62, 1.01] |
| Gemini 3.1 Pro | validate_problem | 8.21 [7.55, 9.06] | 0.34 [0.26, 0.45] | 0.90 [0.68, 1.16] | 3.63 [3.01, 4.26] | 1.68 [1.30, 2.10] |
| Gemini 3.1 Pro | validate_plan | 7.21 [6.59, 8.00] | 0.32 [0.27, 0.39] | 0.73 [0.65, 0.82] | 2.91 [2.64, 3.22] | 1.33 [1.19, 1.49] |
| Gemini 3.1 Pro | simulate | 21.02 [15.97, 26.00] | 0.68 [0.52, 0.86] | 0.95 [0.89, 1.00] | 3.67 [3.14, 4.20] | 1.56 [1.43, 1.68] |
| Claude Haiku 5.5 | solve | 10.75 [9.27, 12.72] | 0.35 [0.22, 0.56] | 1.15 [0.91, 1.54] | 5.05 [4.11, 6.34] | 2.31 [1.82, 3.06] |
| Claude Haiku 5.5 | validate_domain | 12.42 [10.80, 14.54] | 0.16 [0.11, 0.20] | 0.93 [0.81, 1.04] | 5.97 [5.57, 6.49] | 2.48 [2.33, 2.64] |
| Claude Haiku 5.5 | validate_problem | 10.19 [9.24, 11.38] | 0.42 [0.35, 0.50] | 1.87 [1.58, 2.18] | 6.49 [6.20, 6.84] | 3.54 [3.24, 3.80] |
| Claude Haiku 5.5 | validate_plan | 10.31 [9.24, 11.55] | 0.38 [0.28, 0.51] | 1.41 [1.27, 1.57] | 5.94 [5.43, 6.55] | 2.94 [2.69, 3.24] |
| Claude Haiku 5.5 | simulate | 24.80 [20.05, 29.28] | 0.76 [0.62, 0.90] | 1.01 [0.94, 1.10] | 5.91 [5.24, 6.53] | 2.19 [1.99, 2.39] |
| Claude Sonnet 5.5 | solve | 10.48 [9.44, 11.76] | 0.12 [0.07, 0.19] | 2.01 [1.75, 2.34] | 7.20 [6.57, 8.01] | 4.04 [3.63, 4.62] |
| Claude Sonnet 5.5 | validate_domain | 12.33 [10.72, 14.43] | 0.03 [0.01, 0.07] | 1.66 [1.38, 1.96] | 8.41 [7.69, 9.30] | 4.39 [4.02, 4.78] |
| Claude Sonnet 5.5 | validate_problem | 9.57 [8.65, 10.76] | 0.46 [0.21, 1.05] | 3.62 [3.21, 4.07] | 8.33 [7.73, 9.10] | 6.19 [5.91, 6.50] |
| Claude Sonnet 5.5 | validate_plan | 9.39 [8.53, 10.47] | 0.09 [0.05, 0.18] | 1.99 [1.53, 2.50] | 6.89 [6.18, 7.75] | 4.07 [3.38, 4.79] |
| Claude Sonnet 5.5 | simulate | 23.76 [19.31, 27.71] | 0.48 [0.31, 0.63] | 1.04 [0.95, 1.11] | 6.20 [5.51, 6.84] | 2.30 [2.08, 2.51] |
| Qwen3.6-35B | solve | 18.92 [16.32, 21.57] | – | 1.21 [1.09, 1.34] | 5.39 [4.64, 6.25] | 2.24 [1.97, 2.56] |
| Qwen3.6-35B | validate_domain | 11.74 [10.29, 13.58] | – | 0.73 [0.61, 0.86] | 5.04 [4.64, 5.51] | 1.98 [1.77, 2.21] |
| Qwen3.6-35B | validate_problem | 9.60 [8.64, 10.89] | – | 1.47 [1.24, 1.72] | 5.72 [5.23, 6.33] | 2.93 [2.61, 3.30] |
| Qwen3.6-35B | validate_plan | 8.57 [7.93, 9.36] | – | 0.77 [0.68, 0.89] | 3.83 [3.52, 4.20] | 1.67 [1.49, 1.86] |
| Qwen3.6-35B | simulate | 8.13 [6.40, 10.08] | – | 0.55 [0.46, 0.65] | 2.39 [1.92, 2.90] | 1.01 [0.83, 1.21] |
| Qwen3.6-27B | solve | 15.44 [13.68, 17.77] | – | 0.81 [0.71, 0.93] | 4.64 [4.19, 5.13] | 1.78 [1.59, 2.00] |
| Qwen3.6-27B | validate_domain | 11.56 [10.14, 13.35] | – | 0.81 [0.59, 1.16] | 5.83 [4.99, 6.93] | 2.41 [1.92, 3.19] |
| Qwen3.6-27B | validate_problem | 8.90 [8.09, 9.94] | – | 1.27 [1.07, 1.50] | 5.63 [5.27, 6.06] | 2.88 [2.60, 3.15] |
| Qwen3.6-27B | validate_plan | 8.76 [8.04, 9.69] | – | 0.71 [0.63, 0.81] | 4.06 [3.71, 4.47] | 1.72 [1.55, 1.91] |
| Qwen3.6-27B | simulate | 6.77 [5.25, 8.67] | – | 0.45 [0.39, 0.53] | 2.01 [1.62, 2.50] | 0.84 [0.70, 1.01] |
| Qwen3.5-35B | solve | 17.57 [15.01, 20.53] | – | 1.13 [1.00, 1.28] | 4.94 [4.17, 5.84] | 2.07 [1.79, 2.40] |
| Qwen3.5-35B | validate_domain | 12.60 [11.12, 14.44] | – | 0.73 [0.59, 0.91] | 5.18 [4.70, 5.78] | 2.00 [1.74, 2.33] |
| Qwen3.5-35B | validate_problem | 9.79 [8.92, 10.86] | – | 1.47 [1.22, 1.75] | 5.87 [5.27, 6.50] | 2.99 [2.60, 3.44] |
| Qwen3.5-35B | validate_plan | 8.53 [7.86, 9.35] | – | 0.77 [0.68, 0.88] | 3.81 [3.51, 4.17] | 1.66 [1.49, 1.84] |
| Qwen3.5-35B | simulate | 8.95 [6.43, 12.21] | – | 0.57 [0.47, 0.68] | 2.61 [1.94, 3.44] | 1.07 [0.84, 1.36] |
| Qwen3.5-122B | solve | 26.80 [23.36, 30.77] | – | 0.96 [0.82, 1.15] | 6.43 [5.59, 7.49] | 2.28 [1.96, 2.70] |
| Qwen3.5-122B | validate_domain | 11.54 [10.13, 13.34] | – | 0.47 [0.34, 0.69] | 4.03 [3.21, 5.27] | 1.43 [1.07, 2.03] |
| Qwen3.5-122B | validate_problem | 8.91 [8.10, 9.95] | – | 1.89 [1.50, 2.39] | 6.46 [6.01, 7.00] | 3.79 [3.30, 4.36] |
| Qwen3.5-122B | validate_plan | 8.74 [8.00, 9.71] | – | 0.79 [0.69, 0.90] | 4.27 [3.91, 4.70] | 1.86 [1.67, 2.09] |
| Qwen3.5-122B | simulate | 6.93 [5.36, 8.90] | – | 0.45 [0.39, 0.52] | 2.05 [1.65, 2.55] | 0.85 [0.71, 1.02] |
| Qwen3.5-397B | solve | 22.42 [19.64, 25.57] | – | 1.04 [0.89, 1.21] | 6.47 [5.58, 7.47] | 2.40 [2.06, 2.80] |
| Qwen3.5-397B | validate_domain | 11.56 [10.15, 13.35] | – | 1.05 [0.69, 1.73] | 6.42 [5.24, 7.89] | 2.87 [2.06, 4.16] |
| Qwen3.5-397B | validate_problem | 9.09 [8.28, 10.15] | – | 2.10 [1.44, 3.21] | 6.64 [5.67, 7.71] | 3.99 [3.00, 5.30] |
| Qwen3.5-397B | validate_plan | 8.85 [8.06, 9.89] | – | 0.85 [0.75, 0.97] | 4.35 [3.99, 4.81] | 1.93 [1.74, 2.16] |
| Qwen3.5-397B | simulate | 6.73 [5.22, 8.61] | – | 0.43 [0.38, 0.50] | 1.97 [1.60, 2.43] | 0.82 [0.69, 0.97] |
| Nemotron-3-Nano-30B | solve | 69.64 [62.81, 77.84] | – | 3.39 [2.26, 5.85] | 25.53 [19.23, 35.14] | 9.44 [6.49, 15.20] |
| Nemotron-3-Nano-30B | validate_domain | 16.46 [13.50, 20.26] | – | 142.64 [94.88, 199.81] | 17.58 [14.40, 21.60] | 21.88 [17.72, 26.94] |
| Nemotron-3-Nano-30B | validate_problem | 34.61 [30.18, 39.54] | – | 512.64 [386.54, 642.50] | 37.59 [32.75, 42.91] | 49.14 [42.63, 55.93] |
| Nemotron-3-Nano-30B | validate_plan | 42.93 [32.87, 53.87] | – | 902.43 [630.71, 1202.50] | 47.49 [36.63, 59.36] | 65.26 [50.18, 81.59] |
| Nemotron-3-Nano-30B | simulate | 45.66 [37.17, 54.76] | – | 2.62 [1.88, 3.58] | 16.47 [13.20, 20.15] | 6.35 [5.05, 7.90] |

#### 3. Per right answer, and the break-even output price

Break-even = the price of an output token, in input tokens, at which the two arms cost the same. Above it the tools arm is cheaper. "none" = the tools arm generates at least as much, so no output price makes it cheaper. No caching discount is applied.

| model | task | all tokens per right | priced 5:1 per right | break-even per trial | break-even per right |
|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | 8.12 [7.19, 9.29] | 7.18 [6.47, 8.03] | none [none, none] | none [none, none] |
| GPT 6.2 Sol | validate_domain | 7.43 [5.65, 9.26] | 6.68 [5.01, 8.41] | none [none, none] | none [none, none] |
| GPT 6.2 Sol | validate_problem | 6.91 [5.98, 7.92] | 7.13 [6.03, 8.30] | none [none, none] | none [none, none] |
| GPT 6.2 Sol | validate_plan | 7.81 [7.33, 8.44] | 8.37 [8.08, 8.71] | none [none, none] | none [none, none] |
| GPT 6.2 Sol | simulate | 7.02 [6.10, 8.28] | 2.49 [2.18, 2.87] | 220.6 [42.4, none] | none [58.2, none] |
| Gemini 3.1 Pro | solve | 2.44 [2.06, 2.90] | 1.05 [0.86, 1.28] | 5.6 [3.7, 10.3] | 5.6 [3.6, 10.4] |
| Gemini 3.1 Pro | validate_domain | 1.95 [1.47, 2.59] | 0.73 [0.53, 1.00] | 3.2 [2.2, 5.1] | 2.8 [1.7, 5.0] |
| Gemini 3.1 Pro | validate_problem | 3.58 [2.89, 4.24] | 1.65 [1.26, 2.09] | 42.1 [10.2, none] | 36.6 [9.1, none] |
| Gemini 3.1 Pro | validate_plan | 2.92 [2.64, 3.22] | 1.33 [1.19, 1.49] | 11.6 [7.9, 20.3] | 11.7 [7.9, 20.5] |
| Gemini 3.1 Pro | simulate | 3.29 [2.60, 4.00] | 1.40 [1.14, 1.63] | 61.3 [27.9, none] | 18.9 [7.5, 132.6] |
| Claude Haiku 5.5 | solve | 5.23 [4.18, 6.77] | 2.39 [1.85, 3.22] | none [53.2, none] | none [73.6, none] |
| Claude Haiku 5.5 | validate_domain | 5.34 [4.57, 6.11] | 2.22 [1.90, 2.49] | 120.1 [47.4, none] | 46.0 [22.8, 218.0] |
| Claude Haiku 5.5 | validate_problem | 6.11 [5.77, 6.51] | 3.33 [3.04, 3.60] | none [none, none] | none [none, none] |
| Claude Haiku 5.5 | validate_plan | 5.92 [5.44, 6.51] | 2.93 [2.69, 3.22] | none [none, none] | none [none, none] |
| Claude Haiku 5.5 | simulate | 5.91 [4.66, 7.11] | 2.19 [1.75, 2.60] | none [97.5, none] | none [26.6, none] |
| Claude Sonnet 5.5 | solve | 7.27 [6.56, 8.18] | 4.08 [3.64, 4.71] | none [none, none] | none [none, none] |
| Claude Sonnet 5.5 | validate_domain | 8.39 [7.67, 9.29] | 4.38 [4.00, 4.77] | none [none, none] | none [none, none] |
| Claude Sonnet 5.5 | validate_problem | 8.21 [7.61, 8.98] | 6.10 [5.82, 6.41] | none [none, none] | none [none, none] |
| Claude Sonnet 5.5 | validate_plan | 6.89 [6.18, 7.74] | 4.07 [3.38, 4.79] | none [none, none] | none [none, none] |
| Claude Sonnet 5.5 | simulate | 7.12 [5.74, 8.35] | 2.64 [2.16, 3.08] | none [130.4, none] | none [315.7, none] |
| Qwen3.6-35B | solve | 4.86 [3.75, 6.10] | 2.02 [1.60, 2.49] | none [none, none] | none [36.2, none] |
| Qwen3.6-35B | validate_domain | 3.95 [3.40, 4.50] | 1.56 [1.29, 1.83] | 25.4 [16.1, 55.5] | 12.3 [7.9, 21.0] |
| Qwen3.6-35B | validate_problem | 4.39 [3.93, 4.93] | 2.25 [1.99, 2.55] | none [none, none] | none [153.1, none] |
| Qwen3.6-35B | validate_plan | 3.52 [3.15, 3.93] | 1.53 [1.34, 1.74] | 21.7 [13.6, 48.0] | 15.3 [9.9, 28.6] |
| Qwen3.6-35B | simulate | 3.40 [2.53, 4.45] | 1.44 [1.09, 1.86] | 5.1 [3.3, 8.2] | 15.9 [6.3, none] |
| Qwen3.6-27B | solve | 3.99 [3.23, 4.77] | 1.53 [1.24, 1.85] | 27.6 [15.9, 82.3] | 14.5 [7.9, 36.6] |
| Qwen3.6-27B | validate_domain | 2.46 [1.71, 3.41] | 1.02 [0.69, 1.47] | 48.2 [18.2, none] | 5.2 [2.7, 10.8] |
| Qwen3.6-27B | validate_problem | 4.57 [4.14, 5.07] | 2.34 [2.05, 2.62] | none [none, none] | none [50.9, none] |
| Qwen3.6-27B | validate_plan | 3.89 [3.48, 4.34] | 1.65 [1.45, 1.86] | 19.3 [13.5, 32.5] | 16.7 [11.4, 28.0] |
| Qwen3.6-27B | simulate | 1.95 [1.27, 2.74] | 0.81 [0.54, 1.11] | 3.4 [2.4, 5.1] | 3.2 [1.5, 6.4] |
| Qwen3.5-35B | solve | 4.63 [3.62, 5.80] | 1.94 [1.54, 2.41] | none [none, none] | none [26.3, none] |
| Qwen3.5-35B | validate_domain | 4.06 [3.33, 4.81] | 1.57 [1.22, 1.97] | 26.0 [15.1, 82.4] | 12.5 [7.1, 28.9] |
| Qwen3.5-35B | validate_problem | 4.52 [3.94, 5.12] | 2.31 [1.95, 2.70] | none [none, none] | none [83.8, none] |
| Qwen3.5-35B | validate_plan | 3.49 [3.12, 3.89] | 1.52 [1.34, 1.71] | 21.2 [13.7, 44.2] | 14.9 [9.9, 26.1] |
| Qwen3.5-35B | simulate | 3.88 [2.57, 5.70] | 1.60 [1.10, 2.26] | 5.9 [3.4, 11.0] | 25.3 [6.4, none] |
| Qwen3.5-122B | solve | 5.22 [4.06, 6.57] | 1.85 [1.44, 2.35] | 190.4 [33.7, none] | 25.5 [11.1, 527.9] |
| Qwen3.5-122B | validate_domain | 1.54 [0.88, 2.50] | 0.55 [0.30, 0.95] | 9.5 [5.6, 23.4] | 2.0 [0.8, 4.6] |
| Qwen3.5-122B | validate_problem | 4.45 [3.80, 5.24] | 2.61 [2.15, 3.14] | none [none, none] | none [none, none] |
| Qwen3.5-122B | validate_plan | 3.93 [3.53, 4.38] | 1.71 [1.52, 1.93] | 28.1 [17.5, 70.5] | 19.8 [13.3, 36.7] |
| Qwen3.5-122B | simulate | 2.58 [1.49, 3.94] | 1.07 [0.63, 1.59] | 3.5 [2.5, 5.2] | 5.9 [2.0, 23.1] |
| Qwen3.5-397B | solve | 5.98 [4.76, 7.23] | 2.22 [1.75, 2.72] | none [54.9, none] | 174.0 [21.7, none] |
| Qwen3.5-397B | validate_domain | 3.67 [2.42, 5.34] | 1.64 [0.95, 2.83] | none [24.5, none] | 14.7 [4.6, none] |
| Qwen3.5-397B | validate_problem | 4.84 [4.04, 5.83] | 2.91 [2.17, 3.95] | none [none, none] | none [none, none] |
| Qwen3.5-397B | validate_plan | 4.13 [3.73, 4.61] | 1.83 [1.63, 2.07] | 42.1 [22.4, 256.9] | 30.3 [17.6, 86.6] |
| Qwen3.5-397B | simulate | 1.95 [1.35, 2.67] | 0.81 [0.58, 1.07] | 3.3 [2.3, 4.7] | 3.2 [1.7, 5.8] |
| Nemotron-3-Nano-30B | solve | 0.38 [0.23, 1.52] | 0.14 [0.08, 0.61] | none [none, none] | 0.0 [0.0, 2.2] |
| Nemotron-3-Nano-30B | validate_domain | 12.09 [8.87, 16.01] | 15.05 [11.07, 19.77] | none [none, none] | none [none, none] |
| Nemotron-3-Nano-30B | validate_problem | 45.25 [33.98, 61.87] | 59.15 [44.07, 80.92] | none [none, none] | none [none, none] |
| Nemotron-3-Nano-30B | validate_plan | 61.41 [35.18, 116.56] | 84.39 [48.22, 159.60] | none [none, none] | none [none, none] |
| Nemotron-3-Nano-30B | simulate | 115.26 [39.02, 199.95] | 44.46 [15.62, 76.57] | none [none, none] | none [none, none] |

#### 4. Right, and every response within an output cap

The cap counts thinking and answer together, per response. A recount of the same answers; a model given a smaller budget might have answered differently.

| model | task | arm | trials | right as run | within 8,192 | within 4,096 | within 2,048 |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools | 300 | 299 | 299 | 299 | 299 |
| GPT 6.2 Sol | solve | tools | 300 | 298 | 298 | 298 | 296 |
| GPT 6.2 Sol | validate_domain | no tools | 360 | 275 | 275 | 275 | 275 |
| GPT 6.2 Sol | validate_domain | tools | 360 | 357 | 357 | 357 | 357 |
| GPT 6.2 Sol | validate_problem | no tools | 600 | 532 | 532 | 532 | 532 |
| GPT 6.2 Sol | validate_problem | tools | 600 | 599 | 599 | 599 | 594 |
| GPT 6.2 Sol | validate_plan | no tools | 3000 | 2953 | 2953 | 2953 | 2953 |
| GPT 6.2 Sol | validate_plan | tools | 3000 | 2957 | 2957 | 2957 | 2807 |
| GPT 6.2 Sol | simulate | no tools | 300 | 211 | 211 | 174 | 121 |
| GPT 6.2 Sol | simulate | tools | 300 | 198 | 198 | 175 | 122 |
| Gemini 3.1 Pro | solve | no tools | 300 | 299 | 276 | 208 | 111 |
| Gemini 3.1 Pro | solve | tools | 300 | 299 | 299 | 295 | 235 |
| Gemini 3.1 Pro | validate_domain | no tools | 360 | 334 | 297 | 245 | 135 |
| Gemini 3.1 Pro | validate_domain | tools | 360 | 360 | 360 | 360 | 303 |
| Gemini 3.1 Pro | validate_problem | no tools | 600 | 590 | 568 | 536 | 455 |
| Gemini 3.1 Pro | validate_problem | tools | 600 | 599 | 599 | 593 | 475 |
| Gemini 3.1 Pro | validate_plan | no tools | 3000 | 2986 | 2895 | 2488 | 1474 |
| Gemini 3.1 Pro | validate_plan | tools | 3000 | 2982 | 2976 | 2887 | 1964 |
| Gemini 3.1 Pro | simulate | no tools | 300 | 194 | 156 | 86 | 18 |
| Gemini 3.1 Pro | simulate | tools | 300 | 216 | 192 | 116 | 52 |
| Claude Haiku 5.5 | solve | no tools | 300 | 294 | 279 | 244 | 191 |
| Claude Haiku 5.5 | solve | tools | 300 | 284 | 284 | 271 | 199 |
| Claude Haiku 5.5 | validate_domain | no tools | 360 | 322 | 322 | 321 | 297 |
| Claude Haiku 5.5 | validate_domain | tools | 360 | 360 | 360 | 360 | 339 |
| Claude Haiku 5.5 | validate_problem | no tools | 600 | 560 | 560 | 555 | 523 |
| Claude Haiku 5.5 | validate_problem | tools | 600 | 595 | 595 | 564 | 402 |
| Claude Haiku 5.5 | validate_plan | no tools | 3000 | 2913 | 2906 | 2759 | 2113 |
| Claude Haiku 5.5 | validate_plan | tools | 3000 | 2923 | 2921 | 2718 | 1534 |
| Claude Haiku 5.5 | simulate | no tools | 300 | 144 | 141 | 96 | 51 |
| Claude Haiku 5.5 | simulate | tools | 300 | 144 | 141 | 115 | 61 |
| Claude Sonnet 5.5 | solve | no tools | 300 | 298 | 298 | 298 | 253 |
| Claude Sonnet 5.5 | solve | tools | 300 | 295 | 295 | 289 | 249 |
| Claude Sonnet 5.5 | validate_domain | no tools | 360 | 359 | 359 | 359 | 359 |
| Claude Sonnet 5.5 | validate_domain | tools | 360 | 360 | 360 | 360 | 342 |
| Claude Sonnet 5.5 | validate_problem | no tools | 600 | 588 | 588 | 588 | 585 |
| Claude Sonnet 5.5 | validate_problem | tools | 600 | 597 | 597 | 597 | 535 |
| Claude Sonnet 5.5 | validate_plan | no tools | 3000 | 2977 | 2960 | 2954 | 2761 |
| Claude Sonnet 5.5 | validate_plan | tools | 3000 | 2976 | 2976 | 2910 | 2216 |
| Claude Sonnet 5.5 | simulate | no tools | 300 | 170 | 169 | 125 | 68 |
| Claude Sonnet 5.5 | simulate | tools | 300 | 148 | 148 | 129 | 88 |
| Qwen3.6-35B | solve | no tools | 300 | 205 | 205 | 155 | 80 |
| Qwen3.6-35B | solve | tools | 300 | 227 | 227 | 198 | 117 |
| Qwen3.6-35B | validate_domain | no tools | 360 | 279 | 279 | 278 | 270 |
| Qwen3.6-35B | validate_domain | tools | 360 | 356 | 356 | 356 | 350 |
| Qwen3.6-35B | validate_problem | no tools | 600 | 437 | 437 | 436 | 411 |
| Qwen3.6-35B | validate_problem | tools | 600 | 569 | 569 | 563 | 533 |
| Qwen3.6-35B | validate_plan | no tools | 3000 | 2701 | 2701 | 2538 | 1734 |
| Qwen3.6-35B | validate_plan | tools | 3000 | 2943 | 2943 | 2938 | 2501 |
| Qwen3.6-35B | simulate | no tools | 300 | 104 | 104 | 80 | 38 |
| Qwen3.6-35B | simulate | tools | 300 | 73 | 73 | 70 | 55 |
| Qwen3.6-27B | solve | no tools | 300 | 239 | 239 | 191 | 102 |
| Qwen3.6-27B | solve | tools | 300 | 278 | 278 | 278 | 244 |
| Qwen3.6-27B | validate_domain | no tools | 360 | 152 | 152 | 147 | 130 |
| Qwen3.6-27B | validate_domain | tools | 360 | 360 | 360 | 360 | 360 |
| Qwen3.6-27B | validate_problem | no tools | 600 | 482 | 482 | 478 | 458 |
| Qwen3.6-27B | validate_problem | tools | 600 | 593 | 593 | 593 | 578 |
| Qwen3.6-27B | validate_plan | no tools | 3000 | 2845 | 2845 | 2735 | 1949 |
| Qwen3.6-27B | validate_plan | tools | 3000 | 2969 | 2969 | 2969 | 2630 |
| Qwen3.6-27B | simulate | no tools | 300 | 122 | 122 | 98 | 38 |
| Qwen3.6-27B | simulate | tools | 300 | 126 | 126 | 124 | 107 |
| Qwen3.5-35B | solve | no tools | 300 | 209 | 209 | 159 | 78 |
| Qwen3.5-35B | solve | tools | 300 | 223 | 223 | 200 | 128 |
| Qwen3.5-35B | validate_domain | no tools | 360 | 272 | 272 | 268 | 250 |
| Qwen3.5-35B | validate_domain | tools | 360 | 347 | 347 | 347 | 346 |
| Qwen3.5-35B | validate_problem | no tools | 600 | 441 | 441 | 437 | 411 |
| Qwen3.5-35B | validate_problem | tools | 600 | 572 | 572 | 572 | 543 |
| Qwen3.5-35B | validate_plan | no tools | 3000 | 2700 | 2700 | 2549 | 1713 |
| Qwen3.5-35B | validate_plan | tools | 3000 | 2951 | 2951 | 2945 | 2514 |
| Qwen3.5-35B | simulate | no tools | 300 | 107 | 107 | 86 | 41 |
| Qwen3.5-35B | simulate | tools | 300 | 72 | 72 | 68 | 50 |
| Qwen3.5-122B | solve | no tools | 300 | 215 | 215 | 139 | 82 |
| Qwen3.5-122B | solve | tools | 300 | 265 | 265 | 265 | 250 |
| Qwen3.5-122B | validate_domain | no tools | 360 | 137 | 137 | 136 | 129 |
| Qwen3.5-122B | validate_domain | tools | 360 | 359 | 359 | 359 | 359 |
| Qwen3.5-122B | validate_problem | no tools | 600 | 398 | 398 | 396 | 393 |
| Qwen3.5-122B | validate_problem | tools | 600 | 578 | 578 | 577 | 562 |
| Qwen3.5-122B | validate_plan | no tools | 3000 | 2751 | 2751 | 2672 | 2048 |
| Qwen3.5-122B | validate_plan | tools | 3000 | 2989 | 2989 | 2989 | 2635 |
| Qwen3.5-122B | simulate | no tools | 300 | 97 | 97 | 78 | 35 |
| Qwen3.5-122B | simulate | tools | 300 | 77 | 77 | 74 | 63 |
| Qwen3.5-397B | solve | no tools | 300 | 259 | 259 | 188 | 107 |
| Qwen3.5-397B | solve | tools | 300 | 280 | 280 | 279 | 258 |
| Qwen3.5-397B | validate_domain | no tools | 360 | 206 | 206 | 202 | 198 |
| Qwen3.5-397B | validate_domain | tools | 360 | 360 | 360 | 360 | 359 |
| Qwen3.5-397B | validate_problem | no tools | 600 | 426 | 426 | 419 | 408 |
| Qwen3.5-397B | validate_problem | tools | 600 | 584 | 584 | 584 | 568 |
| Qwen3.5-397B | validate_plan | no tools | 3000 | 2819 | 2819 | 2752 | 2156 |
| Qwen3.5-397B | validate_plan | tools | 3000 | 2975 | 2975 | 2975 | 2638 |
| Qwen3.5-397B | simulate | no tools | 300 | 105 | 105 | 87 | 32 |
| Qwen3.5-397B | simulate | tools | 300 | 106 | 106 | 105 | 93 |
| Nemotron-3-Nano-30B | solve | no tools | 300 | 1 | 1 | 1 | 1 |
| Nemotron-3-Nano-30B | solve | tools | 300 | 68 | 68 | 68 | 68 |
| Nemotron-3-Nano-30B | validate_domain | no tools | 360 | 196 | 196 | 196 | 196 |
| Nemotron-3-Nano-30B | validate_domain | tools | 360 | 285 | 285 | 285 | 285 |
| Nemotron-3-Nano-30B | validate_problem | no tools | 600 | 390 | 390 | 390 | 390 |
| Nemotron-3-Nano-30B | validate_problem | tools | 600 | 324 | 324 | 323 | 315 |
| Nemotron-3-Nano-30B | validate_plan | no tools | 3000 | 1593 | 1593 | 1593 | 1593 |
| Nemotron-3-Nano-30B | validate_plan | tools | 3000 | 1232 | 1232 | 1222 | 1147 |
| Nemotron-3-Nano-30B | simulate | no tools | 300 | 7 | 7 | 6 | 5 |
| Nemotron-3-Nano-30B | simulate | tools | 300 | 1 | 1 | 1 | 1 |

## Output-cap curve of the hosted runs — ten models, right answers recounted under a ladder of caps (added 2026-12-12; post hoc, descriptive, not registered; in no tex)

> **Mark added 2026-12-12 (nothing below is rewritten):** in tex on Omer's word ("i want to merge it. and refer to it in the paragraphs we alread wrote"), branch `paper/cap-curve-refs`: one clause in Background and Related Work, three sentences in the Introduction's findings paragraph (the models that think or write at length lose right answers without tools as the limit shrinks; no comparison reverses down to 4,096), and outline bullets in Token Consumption and Scope of the Claims. The heading's "in no tex" is the state before this mark. The session re-ran the script on 2026-12-12 and all four of its checks passed.

Provenance: `tools/reanalysis/hosted_cap_curve.py` on the stored records of the ten
complete hosted runs of the five-task benchmark and of their PlanBench runs. It is the
recount of table 4 of "Token consumption of the hosted runs" and of table A of "Output cap
and response time", on a longer ladder (1,024, 2,048, 4,096, 6,144, 8,192, 16,384 output
tokens per response, and as run), with the functions of those scripts. "Right" is the
registered grade of the frozen analyses; nothing is graded again. The script halts unless
its counts equal the frozen analyses and the two older blocks (checks listed below). Asked
by Omer on 2026-12-12 (his note in `paper/main.tex`: how the results change with the
output-token cap). Draft figure, plan generation, shown to Omer and in no tex:
`results/paper-drafts-20261212/cap_curve_solve_draft.png` (local, not in git).

- **What the recount is:** an answer counts under a cap when it is right and every
  response of its trial is within the cap, thinking and answer together. A model given a
  smaller budget might have answered differently, so no column is the result of a capped
  run. Say "recounted under a cap of", never "at a cap of".
- **The runs' own caps:** hosted open models, thinking off, 8,192 output tokens on solve
  and 6,144 on the other tasks, so their rungs at or above those values are the run.
  Frontier models, the same caps on the visible answer and up to 16,384 thinking tokens
  on top. The two groups are not compared.
- **Quote this (no tools, plan generation, right of 300, as run / under 6,144 / 4,096 /
  2,048):** Gemini 299 / 254 / 208 / 111; Haiku 294 / 269 / 244 / 191; Sonnet 298 / 298 /
  298 / 253; GPT 299 at every cap down to 2,048 (298 under 1,024). The five Qwen models
  lose from the first rung below their own cap: 205 to 259 as run, 164 to 228 under 6,144,
  139 to 191 under 4,096, 78 to 107 under 2,048.
- **Quote this (tools, plan generation, right of 300, as run / under 4,096 / 2,048 /
  1,024):** GPT 298 / 298 / 296 / 220; Gemini 299 / 295 / 235 / 65; Haiku 284 / 271 / 199 /
  52; Sonnet 295 / 289 / 249 / 100; Qwen3.6-27B 278 / 278 / 244 / 109; Qwen3.5-122B 265 /
  265 / 250 / 103; Qwen3.5-397B 280 / 279 / 258 / 117; the two 35B models 227 / 198 / 117 /
  33 and 223 / 200 / 128 / 31.
- **Why the tool arm also needs room (table 5):** on the four tasks other than simulate
  the largest response of a tool-arm trial is a response that calls a tool in 243 to 296
  of 300 solve trials and in 85% or more of the trials of every validation cell, because
  the model writes the PDDL text into the call. Those responses have a median of 649 to
  2,105 output tokens and a 90th percentile of 1,277 to 5,648. So the tool arm keeps its
  right answers under 4,096 (largest loss on those four tasks for the nine models: Haiku
  validate_plan 2,923 to 2,718; Gemini validate_plan 2,982 to 2,887; Sonnet validate_plan
  2,976 to 2,910; Haiku validate_problem 595 to 564; Qwen3.6-35B solve 227 to 198), loses
  under 2,048 and loses most of them under 1,024.
- **Tools minus no tools (table 2, 3):** from 4,096 up to the run the reading of the
  interval is the same in 39 of 50 model and task pairs, and in no pair is one arm ahead
  under one cap and the other arm ahead under another. The 11 that change: Gemini on four
  tasks (interval includes zero as run, tools ahead under 8,192 and below; solve 0.0
  [-1.0, 1.0] as run, 7.7 [2.0, 15.3] under 8,192, 29.0 [16.7, 42.3] under 4,096); solve
  for Qwen3.6-35B, Qwen3.5-35B and Qwen3.5-397B (includes zero as run, tools ahead under
  4,096: 14.3 [6.3, 22.3], 13.7 [4.7, 22.0], 30.3 [19.7, 42.3]); simulate for the two 35B
  models (no tools ahead as run, -10.3 [-17.3, -3.7] and -11.7 [-20.7, -3.3]; includes zero
  under 4,096); Haiku validate_problem (tools ahead as run, 5.8 [3.5, 8.5]; includes zero
  under 4,096, 1.5 [-4.8, 7.0]) and Haiku validate_plan (tools ahead under 6,144 only).
  Under 2,048 the reading is opposite to another rung's in 3 pairs (Haiku validate_problem
  -20.2 [-34.2, -8.0] and validate_plan -19.3 [-30.0, -10.0], no tools ahead; Qwen3.6-35B
  simulate 5.7 [2.3, 9.0], tools ahead). Under 1,024 no tools is ahead in 14 pairs (4 as run):
  the call does not fit.
- **Frontier simulate:** both arms lose alike, because with tools the trace is still
  written in the answer (the largest response is the final answer in 238 to 288 of 300
  tool-arm trials). No tools / tools, right of 300, as run and under 4,096: GPT 211 / 198
  and 174 / 175; Gemini 194 / 216 and 86 / 116; Haiku 144 / 144 and 96 / 115; Sonnet 170 /
  148 and 125 / 129. The interval of the difference includes zero under every cap from
  2,048 up for GPT, Haiku and Sonnet; for Gemini it excludes zero under 8,192 and below
  (12.0 [4.7, 22.0] under 8,192; 7.3 [-0.3, 18.0] as run).
- **Nemotron-3-Nano-30B:** without tools its counts do not move under any cap on the four
  tasks other than simulate (its answers are short). With tools it loses under 2,048 on
  validate_problem (324 to 315) and validate_plan (1,232 to 1,147) and on every task but
  simulate under 1,024.
- **PlanBench (table 4):** the frontier Mystery cells without tools, as run / under 8,192
  / 4,096 / 2,048: Gemini 598 / 486 / 300 / 105; Haiku 576 / 539 / 453 / 231; Sonnet 598 /
  598 / 597 / 558; GPT 600 under every cap. With tools they hold under 2,048 (490, 566,
  599, 600) and Gemini and Haiku fall under 1,024 (10 and 61). No cell of the six hosted
  open models loses more than 11 right answers under any cap.
- **Intervals:** percentile bootstrap over the 20 domains with the function of
  `hosted_token_consumption.py`. As run, the estimate equals the frozen analyses' in all
  50 pairs and the interval in 46; in the other 4 one bound differs by at most 0.33 point
  (the frozen code interpolates the quantile). The registered intervals stay the ones of
  the frozen analyses.
- **Do NOT** quote a recounted figure as the result of a capped run or as a registered
  result. Do NOT rank or pool the models, or compare the frontier group with the hosted
  open group. Do NOT write that the tools are cheaper. Do NOT read table 2 as a test:
  there is no test and no adjustment.

*Generated by `tools/reanalysis/hosted_cap_curve.py`. Post hoc and descriptive: a recount of the stored answers of the ten hosted runs, joined to the grades of the frozen analyses. Not registered; nothing is graded again. An answer counts under a cap when it is right and every response of its trial is within the cap, thinking and answer together. A model given a smaller budget might have answered differently, so no column is the result of a capped run. Each model is its own corpus. The frontier models (thinking on) and the hosted open models (thinking off, own cap 8,192 on solve and 6,144 elsewhere) ran under different settings and are not compared.*

Checks passed:

- counts as run and under 8,192, 4,096 and 2,048 equal NUMBERS.md (Token consumption, table 4) in all 100 cells.
- trials over 4,096 and over 8,192 equal NUMBERS.md (Output cap and response time, table C) in all 40 frontier cells.
- tools minus no tools as run equals the frozen analyses' estimate in all 50 cells; the interval as run equals the frozen interval to 0.01 point in 46 of 50.
- PlanBench counts as run and under 8,192, 4,096 and 2,048 equal the two tables A of NUMBERS.md in all 40 cells.

#### 1. Right answers, recounted under each output cap

| model | task | arm | trials | 1,024 | 2,048 | 4,096 | 6,144 | 8,192 | 16,384 | as run |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools | 300 | 298 | 299 | 299 | 299 | 299 | 299 | 299 |
| GPT 6.2 Sol | solve | tools | 300 | 220 | 296 | 298 | 298 | 298 | 298 | 298 |
| GPT 6.2 Sol | validate_domain | no tools | 360 | 275 | 275 | 275 | 275 | 275 | 275 | 275 |
| GPT 6.2 Sol | validate_domain | tools | 360 | 309 | 357 | 357 | 357 | 357 | 357 | 357 |
| GPT 6.2 Sol | validate_problem | no tools | 600 | 532 | 532 | 532 | 532 | 532 | 532 | 532 |
| GPT 6.2 Sol | validate_problem | tools | 600 | 378 | 594 | 599 | 599 | 599 | 599 | 599 |
| GPT 6.2 Sol | validate_plan | no tools | 3000 | 2953 | 2953 | 2953 | 2953 | 2953 | 2953 | 2953 |
| GPT 6.2 Sol | validate_plan | tools | 3000 | 1780 | 2807 | 2957 | 2957 | 2957 | 2957 | 2957 |
| GPT 6.2 Sol | simulate | no tools | 300 | 62 | 121 | 174 | 206 | 211 | 211 | 211 |
| GPT 6.2 Sol | simulate | tools | 300 | 62 | 122 | 175 | 198 | 198 | 198 | 198 |
| Gemini 3.1 Pro | solve | no tools | 300 | 32 | 111 | 208 | 254 | 276 | 299 | 299 |
| Gemini 3.1 Pro | solve | tools | 300 | 65 | 235 | 295 | 298 | 299 | 299 | 299 |
| Gemini 3.1 Pro | validate_domain | no tools | 360 | 37 | 135 | 245 | 282 | 297 | 330 | 334 |
| Gemini 3.1 Pro | validate_domain | tools | 360 | 104 | 303 | 360 | 360 | 360 | 360 | 360 |
| Gemini 3.1 Pro | validate_problem | no tools | 600 | 261 | 455 | 536 | 555 | 568 | 586 | 590 |
| Gemini 3.1 Pro | validate_problem | tools | 600 | 69 | 475 | 593 | 599 | 599 | 599 | 599 |
| Gemini 3.1 Pro | validate_plan | no tools | 3000 | 549 | 1474 | 2488 | 2796 | 2895 | 2977 | 2986 |
| Gemini 3.1 Pro | validate_plan | tools | 3000 | 413 | 1964 | 2887 | 2962 | 2976 | 2982 | 2982 |
| Gemini 3.1 Pro | simulate | no tools | 300 | 1 | 18 | 86 | 121 | 156 | 193 | 194 |
| Gemini 3.1 Pro | simulate | tools | 300 | 9 | 52 | 116 | 164 | 192 | 214 | 216 |
| Claude Haiku 5.5 | solve | no tools | 300 | 102 | 191 | 244 | 269 | 279 | 294 | 294 |
| Claude Haiku 5.5 | solve | tools | 300 | 52 | 199 | 271 | 282 | 284 | 284 | 284 |
| Claude Haiku 5.5 | validate_domain | no tools | 360 | 73 | 297 | 321 | 322 | 322 | 322 | 322 |
| Claude Haiku 5.5 | validate_domain | tools | 360 | 211 | 339 | 360 | 360 | 360 | 360 | 360 |
| Claude Haiku 5.5 | validate_problem | no tools | 600 | 233 | 523 | 555 | 560 | 560 | 560 | 560 |
| Claude Haiku 5.5 | validate_problem | tools | 600 | 98 | 402 | 564 | 594 | 595 | 595 | 595 |
| Claude Haiku 5.5 | validate_plan | no tools | 3000 | 704 | 2113 | 2759 | 2875 | 2906 | 2913 | 2913 |
| Claude Haiku 5.5 | validate_plan | tools | 3000 | 166 | 1534 | 2718 | 2914 | 2921 | 2923 | 2923 |
| Claude Haiku 5.5 | simulate | no tools | 300 | 7 | 51 | 96 | 124 | 141 | 144 | 144 |
| Claude Haiku 5.5 | simulate | tools | 300 | 16 | 61 | 115 | 133 | 141 | 144 | 144 |
| Claude Sonnet 5.5 | solve | no tools | 300 | 192 | 253 | 298 | 298 | 298 | 298 | 298 |
| Claude Sonnet 5.5 | solve | tools | 300 | 100 | 249 | 289 | 295 | 295 | 295 | 295 |
| Claude Sonnet 5.5 | validate_domain | no tools | 360 | 335 | 359 | 359 | 359 | 359 | 359 | 359 |
| Claude Sonnet 5.5 | validate_domain | tools | 360 | 260 | 342 | 360 | 360 | 360 | 360 | 360 |
| Claude Sonnet 5.5 | validate_problem | no tools | 600 | 578 | 585 | 588 | 588 | 588 | 588 | 588 |
| Claude Sonnet 5.5 | validate_problem | tools | 600 | 215 | 535 | 597 | 597 | 597 | 597 | 597 |
| Claude Sonnet 5.5 | validate_plan | no tools | 3000 | 2053 | 2761 | 2954 | 2958 | 2960 | 2975 | 2977 |
| Claude Sonnet 5.5 | validate_plan | tools | 3000 | 645 | 2216 | 2910 | 2976 | 2976 | 2976 | 2976 |
| Claude Sonnet 5.5 | simulate | no tools | 300 | 19 | 68 | 125 | 163 | 169 | 170 | 170 |
| Claude Sonnet 5.5 | simulate | tools | 300 | 38 | 88 | 129 | 146 | 148 | 148 | 148 |
| Qwen3.6-35B | solve | no tools | 300 | 23 | 80 | 155 | 194 | 205 | 205 | 205 |
| Qwen3.6-35B | solve | tools | 300 | 33 | 117 | 198 | 213 | 227 | 227 | 227 |
| Qwen3.6-35B | validate_domain | no tools | 360 | 156 | 270 | 278 | 279 | 279 | 279 | 279 |
| Qwen3.6-35B | validate_domain | tools | 360 | 294 | 350 | 356 | 356 | 356 | 356 | 356 |
| Qwen3.6-35B | validate_problem | no tools | 600 | 316 | 411 | 436 | 437 | 437 | 437 | 437 |
| Qwen3.6-35B | validate_problem | tools | 600 | 251 | 533 | 563 | 569 | 569 | 569 | 569 |
| Qwen3.6-35B | validate_plan | no tools | 3000 | 493 | 1734 | 2538 | 2701 | 2701 | 2701 | 2701 |
| Qwen3.6-35B | validate_plan | tools | 3000 | 883 | 2501 | 2938 | 2943 | 2943 | 2943 | 2943 |
| Qwen3.6-35B | simulate | no tools | 300 | 4 | 38 | 80 | 104 | 104 | 104 | 104 |
| Qwen3.6-35B | simulate | tools | 300 | 32 | 55 | 70 | 73 | 73 | 73 | 73 |
| Qwen3.6-27B | solve | no tools | 300 | 31 | 102 | 191 | 220 | 239 | 239 | 239 |
| Qwen3.6-27B | solve | tools | 300 | 109 | 244 | 278 | 278 | 278 | 278 | 278 |
| Qwen3.6-27B | validate_domain | no tools | 360 | 116 | 130 | 147 | 152 | 152 | 152 | 152 |
| Qwen3.6-27B | validate_domain | tools | 360 | 306 | 360 | 360 | 360 | 360 | 360 | 360 |
| Qwen3.6-27B | validate_problem | no tools | 600 | 378 | 458 | 478 | 482 | 482 | 482 | 482 |
| Qwen3.6-27B | validate_problem | tools | 600 | 279 | 578 | 593 | 593 | 593 | 593 | 593 |
| Qwen3.6-27B | validate_plan | no tools | 3000 | 624 | 1949 | 2735 | 2845 | 2845 | 2845 | 2845 |
| Qwen3.6-27B | validate_plan | tools | 3000 | 1113 | 2630 | 2969 | 2969 | 2969 | 2969 | 2969 |
| Qwen3.6-27B | simulate | no tools | 300 | 8 | 38 | 98 | 122 | 122 | 122 | 122 |
| Qwen3.6-27B | simulate | tools | 300 | 46 | 107 | 124 | 126 | 126 | 126 | 126 |
| Qwen3.5-35B | solve | no tools | 300 | 21 | 78 | 159 | 185 | 209 | 209 | 209 |
| Qwen3.5-35B | solve | tools | 300 | 31 | 128 | 200 | 215 | 223 | 223 | 223 |
| Qwen3.5-35B | validate_domain | no tools | 360 | 142 | 250 | 268 | 272 | 272 | 272 | 272 |
| Qwen3.5-35B | validate_domain | tools | 360 | 287 | 346 | 347 | 347 | 347 | 347 | 347 |
| Qwen3.5-35B | validate_problem | no tools | 600 | 324 | 411 | 437 | 441 | 441 | 441 | 441 |
| Qwen3.5-35B | validate_problem | tools | 600 | 252 | 543 | 572 | 572 | 572 | 572 | 572 |
| Qwen3.5-35B | validate_plan | no tools | 3000 | 494 | 1713 | 2549 | 2700 | 2700 | 2700 | 2700 |
| Qwen3.5-35B | validate_plan | tools | 3000 | 889 | 2514 | 2945 | 2951 | 2951 | 2951 | 2951 |
| Qwen3.5-35B | simulate | no tools | 300 | 9 | 41 | 86 | 107 | 107 | 107 | 107 |
| Qwen3.5-35B | simulate | tools | 300 | 24 | 50 | 68 | 72 | 72 | 72 | 72 |
| Qwen3.5-122B | solve | no tools | 300 | 34 | 82 | 139 | 164 | 215 | 215 | 215 |
| Qwen3.5-122B | solve | tools | 300 | 103 | 250 | 265 | 265 | 265 | 265 | 265 |
| Qwen3.5-122B | validate_domain | no tools | 360 | 121 | 129 | 136 | 137 | 137 | 137 | 137 |
| Qwen3.5-122B | validate_domain | tools | 360 | 305 | 359 | 359 | 359 | 359 | 359 | 359 |
| Qwen3.5-122B | validate_problem | no tools | 600 | 375 | 393 | 396 | 398 | 398 | 398 | 398 |
| Qwen3.5-122B | validate_problem | tools | 600 | 273 | 562 | 577 | 578 | 578 | 578 | 578 |
| Qwen3.5-122B | validate_plan | no tools | 3000 | 790 | 2048 | 2672 | 2751 | 2751 | 2751 | 2751 |
| Qwen3.5-122B | validate_plan | tools | 3000 | 1140 | 2635 | 2989 | 2989 | 2989 | 2989 | 2989 |
| Qwen3.5-122B | simulate | no tools | 300 | 9 | 35 | 78 | 97 | 97 | 97 | 97 |
| Qwen3.5-122B | simulate | tools | 300 | 30 | 63 | 74 | 77 | 77 | 77 | 77 |
| Qwen3.5-397B | solve | no tools | 300 | 29 | 107 | 188 | 228 | 259 | 259 | 259 |
| Qwen3.5-397B | solve | tools | 300 | 117 | 258 | 279 | 280 | 280 | 280 | 280 |
| Qwen3.5-397B | validate_domain | no tools | 360 | 194 | 198 | 202 | 206 | 206 | 206 | 206 |
| Qwen3.5-397B | validate_domain | tools | 360 | 305 | 359 | 360 | 360 | 360 | 360 | 360 |
| Qwen3.5-397B | validate_problem | no tools | 600 | 399 | 408 | 419 | 426 | 426 | 426 | 426 |
| Qwen3.5-397B | validate_problem | tools | 600 | 285 | 568 | 584 | 584 | 584 | 584 | 584 |
| Qwen3.5-397B | validate_plan | no tools | 3000 | 741 | 2156 | 2752 | 2819 | 2819 | 2819 | 2819 |
| Qwen3.5-397B | validate_plan | tools | 3000 | 1083 | 2638 | 2975 | 2975 | 2975 | 2975 | 2975 |
| Qwen3.5-397B | simulate | no tools | 300 | 7 | 32 | 87 | 105 | 105 | 105 | 105 |
| Qwen3.5-397B | simulate | tools | 300 | 48 | 93 | 105 | 106 | 106 | 106 | 106 |
| Nemotron-3-Nano-30B | solve | no tools | 300 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Nemotron-3-Nano-30B | solve | tools | 300 | 44 | 68 | 68 | 68 | 68 | 68 | 68 |
| Nemotron-3-Nano-30B | validate_domain | no tools | 360 | 196 | 196 | 196 | 196 | 196 | 196 | 196 |
| Nemotron-3-Nano-30B | validate_domain | tools | 360 | 245 | 285 | 285 | 285 | 285 | 285 | 285 |
| Nemotron-3-Nano-30B | validate_problem | no tools | 600 | 390 | 390 | 390 | 390 | 390 | 390 | 390 |
| Nemotron-3-Nano-30B | validate_problem | tools | 600 | 204 | 315 | 323 | 324 | 324 | 324 | 324 |
| Nemotron-3-Nano-30B | validate_plan | no tools | 3000 | 1593 | 1593 | 1593 | 1593 | 1593 | 1593 | 1593 |
| Nemotron-3-Nano-30B | validate_plan | tools | 3000 | 577 | 1147 | 1222 | 1232 | 1232 | 1232 | 1232 |
| Nemotron-3-Nano-30B | simulate | no tools | 300 | 4 | 5 | 6 | 7 | 7 | 7 | 7 |
| Nemotron-3-Nano-30B | simulate | tools | 300 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

#### 2. Tools minus no tools, percentage points, recounted under each output cap

Above zero = more right answers with tools. 95% intervals over domains. Descriptive: no test and no adjustment.

| model | task | 1,024 | 2,048 | 4,096 | 6,144 | 8,192 | 16,384 | as run |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | -26.0 [-43.0, -10.7] | -1.0 [-2.7, 0.3] | -0.3 [-1.7, 0.7] | -0.3 [-1.7, 0.7] | -0.3 [-1.7, 0.7] | -0.3 [-1.7, 0.7] | -0.3 [-1.7, 0.7] |
| GPT 6.2 Sol | validate_domain | 9.4 [-12.5, 30.3] | 22.8 [7.8, 39.7] | 22.8 [7.8, 39.7] | 22.8 [7.8, 39.7] | 22.8 [7.8, 39.7] | 22.8 [7.8, 39.7] | 22.8 [7.8, 39.7] |
| GPT 6.2 Sol | validate_problem | -25.7 [-42.8, -9.7] | 10.3 [3.0, 18.7] | 11.2 [4.2, 19.3] | 11.2 [4.2, 19.3] | 11.2 [4.2, 19.3] | 11.2 [4.2, 19.3] | 11.2 [4.2, 19.3] |
| GPT 6.2 Sol | validate_plan | -39.1 [-57.1, -21.6] | -4.9 [-10.8, 0.0] | 0.1 [-0.3, 0.6] | 0.1 [-0.3, 0.6] | 0.1 [-0.3, 0.6] | 0.1 [-0.3, 0.6] | 0.1 [-0.3, 0.6] |
| GPT 6.2 Sol | simulate | 0.0 [-1.3, 1.7] | 0.3 [-2.0, 3.7] | 0.3 [-2.7, 4.0] | -2.7 [-7.7, 2.7] | -4.3 [-9.0, 0.7] | -4.3 [-9.0, 0.7] | -4.3 [-9.0, 0.7] |
| Gemini 3.1 Pro | solve | 11.0 [0.7, 21.3] | 41.3 [28.3, 54.3] | 29.0 [16.7, 42.3] | 14.7 [6.7, 24.7] | 7.7 [2.0, 15.3] | 0.0 [-1.0, 1.0] | 0.0 [-1.0, 1.0] |
| Gemini 3.1 Pro | validate_domain | 18.6 [5.6, 33.6] | 46.7 [29.7, 63.9] | 31.9 [17.2, 48.1] | 21.7 [9.4, 35.6] | 17.5 [6.9, 30.0] | 8.3 [1.1, 17.2] | 7.2 [0.6, 15.3] |
| Gemini 3.1 Pro | validate_problem | -32.0 [-36.5, -27.8] | 3.3 [-7.8, 13.5] | 9.5 [4.5, 16.7] | 7.3 [3.7, 12.8] | 5.2 [1.8, 10.3] | 2.2 [0.2, 5.7] | 1.5 [0.0, 4.0] |
| Gemini 3.1 Pro | validate_plan | -4.5 [-9.0, 0.1] | 16.3 [7.4, 25.2] | 13.3 [7.9, 19.3] | 5.5 [2.2, 9.8] | 2.7 [0.4, 6.0] | 0.2 [-0.3, 0.7] | -0.1 [-0.5, 0.1] |
| Gemini 3.1 Pro | simulate | 2.7 [0.3, 5.3] | 11.3 [6.0, 17.3] | 10.0 [3.7, 18.7] | 14.3 [7.0, 23.3] | 12.0 [4.7, 22.0] | 7.0 [-0.7, 17.7] | 7.3 [-0.3, 18.0] |
| Claude Haiku 5.5 | solve | -16.7 [-29.0, -5.7] | 2.7 [-4.3, 9.7] | 9.0 [-2.7, 21.7] | 4.3 [-5.3, 15.0] | 1.7 [-6.7, 10.3] | -3.3 [-9.3, 1.0] | -3.3 [-9.3, 1.0] |
| Claude Haiku 5.5 | validate_domain | 38.3 [23.1, 53.9] | 11.7 [0.0, 23.3] | 10.8 [3.3, 20.8] | 10.6 [3.1, 20.6] | 10.6 [3.1, 20.6] | 10.6 [3.1, 20.6] | 10.6 [3.1, 20.6] |
| Claude Haiku 5.5 | validate_problem | -22.5 [-29.2, -14.8] | -20.2 [-34.2, -8.0] | 1.5 [-4.8, 7.0] | 5.7 [3.2, 8.5] | 5.8 [3.5, 8.5] | 5.8 [3.5, 8.5] | 5.8 [3.5, 8.5] |
| Claude Haiku 5.5 | validate_plan | -17.9 [-25.8, -12.0] | -19.3 [-30.0, -10.0] | -1.4 [-7.6, 3.9] | 1.3 [0.1, 2.7] | 0.5 [-0.6, 1.5] | 0.3 [-0.8, 1.3] | 0.3 [-0.8, 1.3] |
| Claude Haiku 5.5 | simulate | 3.0 [0.7, 5.7] | 3.3 [-0.7, 7.3] | 6.3 [-0.3, 15.7] | 3.0 [-4.7, 13.0] | 0.0 [-7.7, 9.7] | 0.0 [-7.3, 9.3] | 0.0 [-7.3, 9.3] |
| Claude Sonnet 5.5 | solve | -30.7 [-47.3, -15.0] | -1.3 [-12.7, 9.3] | -3.0 [-7.0, 0.3] | -1.0 [-4.3, 1.3] | -1.0 [-4.3, 1.3] | -1.0 [-4.3, 1.3] | -1.0 [-4.3, 1.3] |
| Claude Sonnet 5.5 | validate_domain | -20.8 [-41.4, -1.1] | -4.7 [-15.0, 0.8] | 0.3 [0.0, 0.8] | 0.3 [0.0, 0.8] | 0.3 [0.0, 0.8] | 0.3 [0.0, 0.8] | 0.3 [0.0, 0.8] |
| Claude Sonnet 5.5 | validate_problem | -60.5 [-77.8, -41.7] | -8.3 [-21.0, 1.2] | 1.5 [0.2, 2.8] | 1.5 [0.2, 2.8] | 1.5 [0.2, 2.8] | 1.5 [0.2, 2.8] | 1.5 [0.2, 2.8] |
| Claude Sonnet 5.5 | validate_plan | -46.9 [-59.2, -34.7] | -18.2 [-33.0, -5.5] | -1.5 [-5.5, 1.9] | 0.6 [-0.9, 2.5] | 0.5 [-0.9, 2.3] | 0.0 [-1.1, 1.0] | -0.0 [-1.1, 0.9] |
| Claude Sonnet 5.5 | simulate | 6.3 [1.7, 12.0] | 6.7 [-0.3, 14.3] | 1.3 [-6.3, 11.0] | -5.7 [-13.7, 5.0] | -7.0 [-14.7, 3.7] | -7.3 [-15.0, 3.3] | -7.3 [-15.0, 3.3] |
| Qwen3.6-35B | solve | 3.3 [-4.7, 13.3] | 12.3 [5.0, 20.3] | 14.3 [6.3, 22.3] | 6.3 [-1.0, 13.3] | 7.3 [-0.7, 15.7] | 7.3 [-0.7, 15.7] | 7.3 [-0.7, 15.7] |
| Qwen3.6-35B | validate_domain | 38.3 [22.2, 53.1] | 22.2 [14.2, 30.8] | 21.7 [13.9, 30.0] | 21.4 [13.3, 30.0] | 21.4 [13.3, 30.0] | 21.4 [13.3, 30.0] | 21.4 [13.3, 30.0] |
| Qwen3.6-35B | validate_problem | -10.8 [-25.5, 4.0] | 20.3 [16.2, 24.2] | 21.2 [17.7, 25.0] | 22.0 [18.5, 25.7] | 22.0 [18.5, 25.7] | 22.0 [18.5, 25.7] | 22.0 [18.5, 25.7] |
| Qwen3.6-35B | validate_plan | 13.0 [2.7, 24.2] | 25.6 [15.6, 36.8] | 13.3 [8.0, 19.8] | 8.1 [5.2, 11.1] | 8.1 [5.2, 11.1] | 8.1 [5.2, 11.1] | 8.1 [5.2, 11.1] |
| Qwen3.6-35B | simulate | 9.3 [3.0, 17.3] | 5.7 [2.3, 9.0] | -3.3 [-9.0, 2.3] | -10.3 [-17.3, -3.7] | -10.3 [-17.3, -3.7] | -10.3 [-17.3, -3.7] | -10.3 [-17.3, -3.7] |
| Qwen3.6-27B | solve | 26.0 [10.0, 42.3] | 47.3 [38.0, 56.3] | 29.0 [19.0, 40.0] | 19.3 [10.0, 30.0] | 13.0 [4.7, 23.0] | 13.0 [4.7, 23.0] | 13.0 [4.7, 23.0] |
| Qwen3.6-27B | validate_domain | 52.8 [35.6, 68.9] | 63.9 [50.6, 75.6] | 59.2 [45.6, 71.4] | 57.8 [43.6, 70.8] | 57.8 [43.6, 70.8] | 57.8 [43.6, 70.8] | 57.8 [43.6, 70.8] |
| Qwen3.6-27B | validate_problem | -16.5 [-33.8, 0.7] | 20.0 [14.8, 25.5] | 19.2 [15.3, 23.3] | 18.5 [14.7, 22.7] | 18.5 [14.7, 22.7] | 18.5 [14.7, 22.7] | 18.5 [14.7, 22.7] |
| Qwen3.6-27B | validate_plan | 16.3 [2.0, 30.8] | 22.7 [13.2, 33.2] | 7.8 [2.9, 13.9] | 4.1 [1.6, 7.0] | 4.1 [1.6, 7.0] | 4.1 [1.6, 7.0] | 4.1 [1.6, 7.0] |
| Qwen3.6-27B | simulate | 12.7 [4.0, 23.0] | 23.0 [12.3, 35.3] | 8.7 [-3.3, 22.3] | 1.3 [-12.0, 16.3] | 1.3 [-12.0, 16.3] | 1.3 [-12.0, 16.3] | 1.3 [-12.0, 16.3] |
| Qwen3.5-35B | solve | 3.3 [-5.0, 12.7] | 16.7 [8.3, 25.0] | 13.7 [4.7, 22.0] | 10.0 [1.3, 18.3] | 4.7 [-3.7, 12.7] | 4.7 [-3.7, 12.7] | 4.7 [-3.7, 12.7] |
| Qwen3.5-35B | validate_domain | 40.3 [23.6, 55.6] | 26.7 [16.7, 38.1] | 21.9 [12.2, 32.5] | 20.8 [11.1, 31.1] | 20.8 [11.1, 31.1] | 20.8 [11.1, 31.1] | 20.8 [11.1, 31.1] |
| Qwen3.5-35B | validate_problem | -12.0 [-26.2, 2.2] | 22.0 [18.2, 26.2] | 22.5 [19.5, 25.8] | 21.8 [18.8, 25.2] | 21.8 [18.8, 25.2] | 21.8 [18.8, 25.2] | 21.8 [18.8, 25.2] |
| Qwen3.5-35B | validate_plan | 13.2 [2.8, 24.6] | 26.7 [16.8, 37.4] | 13.2 [8.1, 19.4] | 8.4 [5.4, 11.8] | 8.4 [5.4, 11.8] | 8.4 [5.4, 11.8] | 8.4 [5.4, 11.8] |
| Qwen3.5-35B | simulate | 5.0 [0.7, 10.7] | 3.0 [-1.0, 7.3] | -6.0 [-13.0, 0.7] | -11.7 [-20.7, -3.3] | -11.7 [-20.7, -3.3] | -11.7 [-20.7, -3.3] | -11.7 [-20.7, -3.3] |
| Qwen3.5-122B | solve | 23.0 [7.0, 39.3] | 56.0 [44.3, 66.7] | 42.0 [30.0, 54.3] | 33.7 [22.7, 45.3] | 16.7 [8.3, 26.3] | 16.7 [8.3, 26.3] | 16.7 [8.3, 26.3] |
| Qwen3.5-122B | validate_domain | 51.1 [27.8, 71.1] | 63.9 [50.0, 76.4] | 61.9 [47.5, 75.0] | 61.7 [47.2, 74.7] | 61.7 [47.2, 74.7] | 61.7 [47.2, 74.7] | 61.7 [47.2, 74.7] |
| Qwen3.5-122B | validate_problem | -17.0 [-35.0, 1.5] | 28.2 [20.7, 36.0] | 30.2 [22.7, 37.7] | 30.0 [22.5, 37.5] | 30.0 [22.5, 37.5] | 30.0 [22.5, 37.5] | 30.0 [22.5, 37.5] |
| Qwen3.5-122B | validate_plan | 11.7 [0.3, 23.4] | 19.6 [9.8, 29.4] | 10.6 [6.3, 15.4] | 7.9 [4.9, 11.3] | 7.9 [4.9, 11.3] | 7.9 [4.9, 11.3] | 7.9 [4.9, 11.3] |
| Qwen3.5-122B | simulate | 7.0 [2.0, 13.3] | 9.3 [2.7, 16.7] | -1.3 [-13.3, 10.3] | -6.7 [-20.0, 6.3] | -6.7 [-20.0, 6.3] | -6.7 [-20.0, 6.3] | -6.7 [-20.0, 6.3] |
| Qwen3.5-397B | solve | 29.3 [14.3, 44.7] | 50.3 [39.7, 60.7] | 30.3 [19.7, 42.3] | 17.3 [9.0, 27.7] | 7.0 [-1.0, 15.7] | 7.0 [-1.0, 15.7] | 7.0 [-1.0, 15.7] |
| Qwen3.5-397B | validate_domain | 30.8 [2.2, 56.1] | 44.7 [29.2, 60.3] | 43.9 [28.9, 58.9] | 42.8 [28.3, 57.5] | 42.8 [28.3, 57.5] | 42.8 [28.3, 57.5] | 42.8 [28.3, 57.5] |
| Qwen3.5-397B | validate_problem | -19.0 [-37.5, -0.5] | 26.7 [21.0, 32.5] | 27.5 [22.7, 32.5] | 26.3 [21.7, 31.2] | 26.3 [21.7, 31.2] | 26.3 [21.7, 31.2] | 26.3 [21.7, 31.2] |
| Qwen3.5-397B | validate_plan | 11.4 [-0.7, 24.0] | 16.1 [7.3, 25.7] | 7.4 [3.6, 11.9] | 5.2 [2.8, 7.9] | 5.2 [2.8, 7.9] | 5.2 [2.8, 7.9] | 5.2 [2.8, 7.9] |
| Qwen3.5-397B | simulate | 13.7 [6.0, 22.3] | 20.3 [11.7, 29.7] | 6.0 [-3.0, 14.3] | 0.3 [-10.0, 9.7] | 0.3 [-10.0, 9.7] | 0.3 [-10.0, 9.7] | 0.3 [-10.0, 9.7] |
| Nemotron-3-Nano-30B | solve | 14.3 [6.3, 23.7] | 22.3 [12.0, 34.0] | 22.3 [12.0, 34.0] | 22.3 [12.0, 34.0] | 22.3 [12.0, 34.0] | 22.3 [12.0, 34.0] | 22.3 [12.0, 34.0] |
| Nemotron-3-Nano-30B | validate_domain | 13.6 [-6.4, 32.2] | 24.7 [7.5, 40.6] | 24.7 [7.5, 40.6] | 24.7 [7.5, 40.6] | 24.7 [7.5, 40.6] | 24.7 [7.5, 40.6] | 24.7 [7.5, 40.6] |
| Nemotron-3-Nano-30B | validate_problem | -31.0 [-43.8, -17.5] | -12.5 [-23.3, -2.0] | -11.2 [-21.5, -1.2] | -11.0 [-21.2, -1.2] | -11.0 [-21.2, -1.2] | -11.0 [-21.2, -1.2] | -11.0 [-21.2, -1.2] |
| Nemotron-3-Nano-30B | validate_plan | -33.9 [-44.2, -21.9] | -14.9 [-29.7, 0.8] | -12.4 [-27.1, 2.8] | -12.0 [-26.7, 3.0] | -12.0 [-26.7, 3.0] | -12.0 [-26.7, 3.0] | -12.0 [-26.7, 3.0] |
| Nemotron-3-Nano-30B | simulate | -1.0 [-2.7, 0.0] | -1.3 [-3.0, 0.0] | -1.7 [-3.3, -0.3] | -2.0 [-3.7, -0.7] | -2.0 [-3.7, -0.7] | -2.0 [-3.7, -0.7] | -2.0 [-3.7, -0.7] |

#### 3. Cells whose reading changes along the ladder

Reading of the interval of table 2 under each cap. Only the model and task pairs whose reading is not the same under every cap are listed.

| model | task | 1,024 | 2,048 | 4,096 | 6,144 | 8,192 | 16,384 | as run |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| GPT 6.2 Sol | validate_domain | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| GPT 6.2 Sol | validate_problem | no tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| GPT 6.2 Sol | validate_plan | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Gemini 3.1 Pro | solve | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | interval includes zero | interval includes zero |
| Gemini 3.1 Pro | validate_problem | no tools ahead | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | interval includes zero |
| Gemini 3.1 Pro | validate_plan | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | interval includes zero | interval includes zero |
| Gemini 3.1 Pro | simulate | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | interval includes zero | interval includes zero |
| Claude Haiku 5.5 | solve | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Claude Haiku 5.5 | validate_domain | tools ahead | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Claude Haiku 5.5 | validate_problem | no tools ahead | no tools ahead | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead |
| Claude Haiku 5.5 | validate_plan | no tools ahead | no tools ahead | interval includes zero | tools ahead | interval includes zero | interval includes zero | interval includes zero |
| Claude Haiku 5.5 | simulate | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Claude Sonnet 5.5 | solve | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Claude Sonnet 5.5 | validate_domain | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Claude Sonnet 5.5 | validate_problem | no tools ahead | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Claude Sonnet 5.5 | validate_plan | no tools ahead | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Claude Sonnet 5.5 | simulate | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.6-35B | solve | interval includes zero | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.6-35B | validate_problem | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.6-35B | simulate | tools ahead | tools ahead | interval includes zero | no tools ahead | no tools ahead | no tools ahead | no tools ahead |
| Qwen3.6-27B | validate_problem | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.6-27B | simulate | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.5-35B | solve | interval includes zero | tools ahead | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.5-35B | validate_problem | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.5-35B | simulate | tools ahead | interval includes zero | interval includes zero | no tools ahead | no tools ahead | no tools ahead | no tools ahead |
| Qwen3.5-122B | validate_problem | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.5-122B | simulate | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.5-397B | solve | tools ahead | tools ahead | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero |
| Qwen3.5-397B | validate_problem | no tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.5-397B | validate_plan | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Qwen3.5-397B | simulate | tools ahead | tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Nemotron-3-Nano-30B | validate_domain | interval includes zero | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead | tools ahead |
| Nemotron-3-Nano-30B | validate_plan | no tools ahead | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero | interval includes zero |
| Nemotron-3-Nano-30B | simulate | interval includes zero | interval includes zero | no tools ahead | no tools ahead | no tools ahead | no tools ahead | no tools ahead |

The reading is the same under every cap in 15 of 50 model and task pairs.
From 2,048 up to the run: the same in 32 of 50; tools ahead under one cap and no tools ahead under another in 3.
From 4,096 up to the run: the same in 39 of 50; tools ahead under one cap and no tools ahead under another in 0.

#### 4. PlanBench: right answers, recounted under each output cap (of 600)

| model | domain | arm | 1,024 | 2,048 | 4,096 | 6,144 | 8,192 | 16,384 | as run |
|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | Blocksworld | no tools | 600 | 600 | 600 | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Mystery | no tools | 600 | 600 | 600 | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Blocksworld | tools | 600 | 600 | 600 | 600 | 600 | 600 | 600 |
| GPT 6.2 Sol | Mystery | tools | 600 | 600 | 600 | 600 | 600 | 600 | 600 |
| Gemini 3.1 Pro | Blocksworld | no tools | 361 | 569 | 600 | 600 | 600 | 600 | 600 |
| Gemini 3.1 Pro | Mystery | no tools | 10 | 105 | 300 | 422 | 486 | 581 | 598 |
| Gemini 3.1 Pro | Blocksworld | tools | 126 | 545 | 598 | 600 | 600 | 600 | 600 |
| Gemini 3.1 Pro | Mystery | tools | 10 | 490 | 585 | 589 | 590 | 593 | 594 |
| Claude Haiku 5.5 | Blocksworld | no tools | 548 | 595 | 595 | 595 | 595 | 595 | 595 |
| Claude Haiku 5.5 | Mystery | no tools | 71 | 231 | 453 | 509 | 539 | 569 | 576 |
| Claude Haiku 5.5 | Blocksworld | tools | 133 | 594 | 600 | 600 | 600 | 600 | 600 |
| Claude Haiku 5.5 | Mystery | tools | 61 | 566 | 594 | 598 | 598 | 598 | 598 |
| Claude Sonnet 5.5 | Blocksworld | no tools | 597 | 597 | 597 | 597 | 597 | 597 | 597 |
| Claude Sonnet 5.5 | Mystery | no tools | 342 | 558 | 597 | 597 | 598 | 598 | 598 |
| Claude Sonnet 5.5 | Blocksworld | tools | 599 | 600 | 600 | 600 | 600 | 600 | 600 |
| Claude Sonnet 5.5 | Mystery | tools | 593 | 599 | 599 | 599 | 599 | 599 | 599 |
| Qwen3.6-35B | Blocksworld | no tools | 155 | 155 | 155 | 155 | 155 | 155 | 155 |
| Qwen3.6-35B | Mystery | no tools | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| Qwen3.6-35B | Blocksworld | tools | 128 | 128 | 129 | 129 | 129 | 129 | 129 |
| Qwen3.6-35B | Mystery | tools | 16 | 16 | 16 | 16 | 16 | 16 | 16 |
| Qwen3.5-35B | Blocksworld | no tools | 161 | 161 | 161 | 161 | 161 | 161 | 161 |
| Qwen3.5-35B | Mystery | no tools | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| Qwen3.5-35B | Blocksworld | tools | 130 | 130 | 130 | 130 | 130 | 130 | 130 |
| Qwen3.5-35B | Mystery | tools | 16 | 17 | 18 | 18 | 18 | 18 | 18 |
| Qwen3.5-122B | Blocksworld | no tools | 252 | 252 | 252 | 252 | 252 | 252 | 252 |
| Qwen3.5-122B | Mystery | no tools | 29 | 29 | 29 | 29 | 29 | 29 | 29 |
| Qwen3.5-122B | Blocksworld | tools | 210 | 210 | 210 | 210 | 210 | 210 | 210 |
| Qwen3.5-122B | Mystery | tools | 25 | 25 | 25 | 25 | 25 | 25 | 25 |
| Qwen3.5-397B | Blocksworld | no tools | 370 | 370 | 370 | 370 | 370 | 370 | 370 |
| Qwen3.5-397B | Mystery | no tools | 22 | 22 | 22 | 22 | 22 | 22 | 22 |
| Qwen3.5-397B | Blocksworld | tools | 376 | 383 | 383 | 383 | 383 | 383 | 383 |
| Qwen3.5-397B | Mystery | tools | 248 | 256 | 259 | 259 | 259 | 259 | 259 |
| Qwen3.6-27B | Blocksworld | no tools | 240 | 240 | 240 | 240 | 240 | 240 | 240 |
| Qwen3.6-27B | Mystery | no tools | 28 | 28 | 28 | 28 | 28 | 28 | 28 |
| Qwen3.6-27B | Blocksworld | tools | 269 | 270 | 273 | 273 | 273 | 273 | 273 |
| Qwen3.6-27B | Mystery | tools | 60 | 60 | 60 | 60 | 60 | 60 | 60 |
| Nemotron-3-Nano-30B | Blocksworld | no tools | 43 | 43 | 43 | 43 | 43 | 43 | 43 |
| Nemotron-3-Nano-30B | Mystery | no tools | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| Nemotron-3-Nano-30B | Blocksworld | tools | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| Nemotron-3-Nano-30B | Mystery | tools | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

#### 5. The tools arm: trials whose largest response calls a tool

A response before the trial's last one called a tool, and the model writes the PDDL text into the call. Output tokens of those responses, thinking and answer together.

| model | task | trials | largest response calls a tool | its output tokens, median | 90th percentile |
|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | 300 | 296 | 807 | 1,579 |
| GPT 6.2 Sol | validate_domain | 360 | 360 | 649 | 1,277 |
| GPT 6.2 Sol | validate_problem | 600 | 600 | 909 | 1,513 |
| GPT 6.2 Sol | validate_plan | 3000 | 3000 | 905 | 1,829 |
| GPT 6.2 Sol | simulate | 300 | 62 | 827 | 2,515 |
| Gemini 3.1 Pro | solve | 300 | 274 | 1,420 | 2,429 |
| Gemini 3.1 Pro | validate_domain | 360 | 360 | 1,294 | 2,649 |
| Gemini 3.1 Pro | validate_problem | 600 | 596 | 1,488 | 2,347 |
| Gemini 3.1 Pro | validate_plan | 3000 | 2550 | 1,707 | 2,975 |
| Gemini 3.1 Pro | simulate | 300 | 12 | 1,275 | 1,776 |
| Claude Haiku 5.5 | solve | 300 | 270 | 1,593 | 3,585 |
| Claude Haiku 5.5 | validate_domain | 360 | 349 | 967 | 1,931 |
| Claude Haiku 5.5 | validate_problem | 600 | 586 | 1,586 | 3,098 |
| Claude Haiku 5.5 | validate_plan | 3000 | 2995 | 2,025 | 3,667 |
| Claude Haiku 5.5 | simulate | 300 | 40 | 1,431 | 2,308 |
| Claude Sonnet 5.5 | solve | 300 | 287 | 1,358 | 2,739 |
| Claude Sonnet 5.5 | validate_domain | 360 | 360 | 943 | 1,931 |
| Claude Sonnet 5.5 | validate_problem | 600 | 600 | 1,274 | 2,192 |
| Claude Sonnet 5.5 | validate_plan | 3000 | 2977 | 1,525 | 3,122 |
| Claude Sonnet 5.5 | simulate | 300 | 61 | 1,287 | 1,604 |
| Qwen3.6-35B | solve | 300 | 251 | 2,105 | 5,648 |
| Qwen3.6-35B | validate_domain | 360 | 348 | 698 | 1,293 |
| Qwen3.6-35B | validate_problem | 600 | 545 | 1,095 | 1,919 |
| Qwen3.6-35B | validate_plan | 3000 | 2633 | 1,306 | 2,391 |
| Qwen3.6-35B | simulate | 300 | 59 | 1,082 | 2,478 |
| Qwen3.6-27B | solve | 300 | 288 | 1,185 | 2,095 |
| Qwen3.6-27B | validate_domain | 360 | 360 | 696 | 1,293 |
| Qwen3.6-27B | validate_problem | 600 | 600 | 1,032 | 1,689 |
| Qwen3.6-27B | validate_plan | 3000 | 3000 | 1,177 | 2,118 |
| Qwen3.6-27B | simulate | 300 | 50 | 892 | 1,565 |
| Qwen3.5-35B | solve | 300 | 243 | 2,019 | 5,140 |
| Qwen3.5-35B | validate_domain | 360 | 351 | 715 | 1,293 |
| Qwen3.5-35B | validate_problem | 600 | 559 | 1,086 | 1,944 |
| Qwen3.5-35B | validate_plan | 3000 | 2622 | 1,309 | 2,393 |
| Qwen3.5-35B | simulate | 300 | 59 | 1,155 | 2,143 |
| Qwen3.5-122B | solve | 300 | 276 | 1,151 | 2,003 |
| Qwen3.5-122B | validate_domain | 360 | 359 | 696 | 1,293 |
| Qwen3.5-122B | validate_problem | 600 | 598 | 1,031 | 1,689 |
| Qwen3.5-122B | validate_plan | 3000 | 2999 | 1,158 | 2,118 |
| Qwen3.5-122B | simulate | 300 | 46 | 902 | 1,379 |
| Qwen3.5-397B | solve | 300 | 282 | 1,138 | 1,982 |
| Qwen3.5-397B | validate_domain | 360 | 358 | 656 | 1,293 |
| Qwen3.5-397B | validate_problem | 600 | 585 | 1,030 | 1,689 |
| Qwen3.5-397B | validate_plan | 3000 | 2994 | 1,179 | 2,142 |
| Qwen3.5-397B | simulate | 300 | 67 | 974 | 1,425 |
| Nemotron-3-Nano-30B | solve | 300 | 290 | 1,010 | 1,836 |
| Nemotron-3-Nano-30B | validate_domain | 360 | 360 | 663 | 1,313 |
| Nemotron-3-Nano-30B | validate_problem | 600 | 598 | 947 | 1,746 |
| Nemotron-3-Nano-30B | validate_plan | 3000 | 2997 | 1,131 | 2,703 |
| Nemotron-3-Nano-30B | simulate | 300 | 242 | 1,067 | 3,271 |

## Hosted simulate, the answers that are not an exact trace — ten models (added 2026-12-07; post hoc, descriptive, not registered; in no tex)

Provenance: `tools/reanalysis/hosted_simulate_states.py` on the simulate trials of the ten
complete hosted runs (Runs A, C, D, E, B, H, I, J, K, N; 300 trials per arm). "Right" is
the registered grade of the frozen analyses (`8353f75e…`, `729e7e61…`), exported per trial
from the frozen code; the script reproduces the trial and right counts of every simulate
cell and halts on a difference. Nothing is graded again. Asked by Omer on 2026-12-07: the
simulate grade is the exact trace everywhere in the paper, and the per-state description is
kept as a separate analysis to discuss later (how far into a trace an answer stays right).
The outputs are kept locally and are not in git.

- **The simulate grade is the exact trace.** Quote the column "exact trace" (it equals the
  hosted blocks above). The "states" and "right start" columns are **not** a simulate score
  and are in no table or figure of the paper.
- **No model has tools ahead under any of the three scores** (exact trace, states strict,
  states lenient): no paired interval lies above zero. Intervals below zero: exact trace
  for Qwen3.6-35B, Qwen3.5-35B and Nemotron (as in the hosted blocks); states strict also
  for Sonnet 5.5 (-17.6 [-28.9, -4.5]); states lenient also for GPT (-7.2 [-12.5, -1.5]).
- **Frontier models, the answers that are not exact (of 300 per cell):** 29 to 63 hold
  every state right and are wrong by the registered rule on the visible answer's length;
  12 to 74 differ from the key at the initial state (11 to 65 of them in the numeric
  values alone, the predicates being the key's); 1 to 10 have a right initial state and a
  wrong later state. An answer of a frontier model that starts right rarely goes wrong
  later.
- **Hosted Qwen models without tools (of 300 per cell):** 55 to 86 answers end early with
  every state they hold right (median 7.5 to 8 actions covered); 4 to 59 go wrong at a
  later state (median first wrong state after 2 to 3.5 actions); 37 to 88 differ at the
  initial state (27 to 84 in the numeric values alone). With tools 150 to 194 answers
  hold no readable trace.
- **Part of "initial state differs" is one fixture fact:** on parking the problem gives
  `(total-cost)` a value and the answer key's trace holds none, so an answer that writes
  it differs at the initial state. Measured in the next block ("Hosted simulate with
  `total-cost` ignored").
- **Added 2026-12-24, by trace length, in tex** (`paper/main.tex` abstract, Introduction, RQ1;
  supplement Table simulate-by-length; for Roni's question on long plans). Only the "exact
  trace" and "no trace" columns are used. The bins count the actions of the plan that is
  simulated (the plan of the answer key, `results/derived/gt_cache.json`): 2 to 111 actions,
  median 11, 12 of 100 above 40. On six problems it is not the plan of plan validation
  (`pNN_v1.plan`: 2 to 110, median 11.5, 11 above 40): barman/p01 28 against 30 actions,
  counters/p01 73 against 27, depot/p01 111 against 62, farmland/p01 16 against 19,
  pogo_stick/p01 10 against 12, sailing/p01 82 against 100. Do not quote 11.5 for plan
  simulation. No difference between the arms was tested or given an interval by bin.
- **Do NOT** quote a "states" figure as the simulate result, and never without the exact
  trace beside it. Do NOT pool or rank the models. The lenient score reads answers cut off
  by the output cap, which the unaided arm has and a tool-arm answer with no room left in
  the window does not: its size depends on the cap.

<!-- BEGIN GENERATED: HOSTED-SIMULATE-STATES (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_simulate_states.py`. Post hoc and descriptive (Omer, 2026-12-07); not registered. **The simulate grade is the exact trace** (the registered grade of the frozen analyses; every cell's trial and right counts reproduced). The other columns describe the answers that are not an exact trace and are never quoted as the simulate score. "States" = mean share of the answer key's states right at the same position; "lenient" also reads the complete leading steps of an answer cut off mid-trace; "right start" = mean share of the trace right before the first wrong or missing state. Intervals: 95% domain-cluster bootstrap. Each model is its own corpus; nothing is pooled or ranked. Problems left out (in every run the plan sent to the simulator is not the answer key's plan): none. Problems where one model's own calls sent another plan are kept (Claude Haiku 5.5 1; Qwen3.6-35B 1; Qwen3.6-27B 1; Qwen3.5-122B 1; Qwen3.5-397B 1; Nemotron-3-Nano-30B 8).*

#### Hosted simulate: exact trace and the per-state description

| model | arm | trials | exact trace | states, strict | states, lenient | right start, lenient | no trace (strict) | over the visible cap |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 300 | 70.3 [56.0, 83.3] | 86.2 [73.9, 95.3] | 88.4 [76.4, 97.1] | 88.3 [76.3, 97.0] | 11 | 66 |
| GPT 6.2 Sol | tools | 300 | 66.0 [53.7, 78.3] | 80.9 [70.9, 90.0] | 81.2 [71.3, 90.2] | 81.1 [71.3, 90.0] | 16 | 50 |
| Gemini 3.1 Pro | no tools | 300 | 64.7 [51.3, 78.0] | 80.5 [67.8, 91.7] | 87.0 [76.4, 95.5] | 86.9 [76.2, 95.4] | 41 | 80 |
| Gemini 3.1 Pro | tools | 300 | 72.0 [60.7, 83.3] | 87.6 [80.7, 93.6] | 88.7 [82.2, 94.2] | 88.7 [82.2, 94.2] | 9 | 62 |
| Claude Haiku 5.5 | no tools | 300 | 48.0 [34.0, 62.7] | 68.2 [54.8, 80.9] | 69.2 [55.5, 82.0] | 68.6 [55.2, 81.3] | 8 | 92 |
| Claude Haiku 5.5 | tools | 300 | 48.0 [34.3, 62.3] | 60.2 [49.4, 71.5] | 60.2 [49.4, 71.5] | 60.1 [49.3, 71.3] | 67 | 61 |
| Claude Sonnet 5.5 | no tools | 300 | 56.7 [42.3, 70.3] | 83.1 [70.4, 93.2] | 83.1 [70.4, 93.2] | 82.9 [70.3, 93.1] | 2 | 102 |
| Claude Sonnet 5.5 | tools | 300 | 49.3 [36.7, 62.7] | 65.5 [56.5, 74.7] | 65.5 [56.5, 74.7] | 65.4 [56.5, 74.6] | 17 | 72 |
| Qwen3.6-35B | no tools | 300 | 34.7 [20.7, 49.7] | 40.2 [26.0, 54.9] | 52.0 [38.0, 65.5] | 50.1 [35.9, 63.9] | 138 | 0 |
| Qwen3.6-35B | tools | 300 | 24.3 [14.0, 35.7] | 29.3 [19.3, 40.0] | 30.2 [20.2, 40.9] | 29.3 [19.4, 39.9] | 188 | 0 |
| Qwen3.6-27B | no tools | 300 | 40.7 [25.0, 57.0] | 41.9 [26.6, 58.1] | 54.5 [40.4, 68.7] | 54.5 [40.4, 68.7] | 126 | 0 |
| Qwen3.6-27B | tools | 300 | 42.0 [28.0, 56.0] | 44.6 [30.6, 58.3] | 45.6 [31.6, 59.5] | 45.4 [31.5, 59.2] | 161 | 0 |
| Qwen3.5-35B | no tools | 300 | 35.7 [21.3, 50.7] | 41.3 [26.8, 56.5] | 53.9 [39.4, 68.1] | 51.3 [36.6, 65.9] | 137 | 0 |
| Qwen3.5-35B | tools | 300 | 24.0 [15.3, 33.3] | 27.4 [18.6, 36.5] | 27.9 [19.2, 37.0] | 27.6 [18.9, 36.6] | 195 | 0 |
| Qwen3.5-122B | no tools | 300 | 32.3 [18.3, 47.7] | 37.0 [22.5, 52.7] | 46.2 [31.8, 61.3] | 44.2 [29.8, 59.4] | 125 | 0 |
| Qwen3.5-122B | tools | 300 | 25.7 [17.0, 34.3] | 30.2 [20.7, 39.5] | 30.5 [21.0, 39.9] | 29.7 [20.2, 38.9] | 198 | 0 |
| Qwen3.5-397B | no tools | 300 | 35.0 [21.3, 50.0] | 36.9 [23.2, 51.9] | 47.7 [34.1, 62.2] | 47.1 [33.4, 61.5] | 115 | 0 |
| Qwen3.5-397B | tools | 300 | 35.3 [24.0, 47.3] | 38.7 [26.4, 51.5] | 40.4 [27.9, 53.3] | 39.9 [27.7, 52.4] | 161 | 0 |
| Nemotron-3-Nano-30B | no tools | 300 | 2.3 [0.7, 4.3] | 8.9 [4.9, 13.7] | 9.4 [5.4, 14.2] | 8.7 [4.9, 13.3] | 87 | 0 |
| Nemotron-3-Nano-30B | tools | 300 | 0.3 [0.0, 1.0] | 0.7 [0.0, 1.7] | 1.0 [0.0, 2.1] | 0.7 [0.0, 1.7] | 294 | 0 |

#### Hosted simulate: tools minus no tools, same problem and wording (points)

| model | pairs | exact trace | states, strict | states, lenient | right start, lenient |
|---|---|---|---|---|---|
| GPT 6.2 Sol | 300 | -4.3 [-9.0, +0.7] | -5.3 [-10.5, +0.1] | -7.2 [-12.5, -1.5] | -7.1 [-12.4, -1.5] |
| Gemini 3.1 Pro | 300 | +7.3 [-0.3, +18.0] | +7.2 [-1.9, +18.8] | +1.7 [-6.2, +13.1] | +1.8 [-6.0, +13.2] |
| Claude Haiku 5.5 | 300 | +0.0 [-7.3, +9.3] | -8.0 [-18.0, +3.4] | -9.0 [-18.8, +2.5] | -8.5 [-18.3, +2.9] |
| Claude Sonnet 5.5 | 300 | -7.3 [-15.0, +3.3] | -17.6 [-28.9, -4.5] | -17.6 [-28.9, -4.5] | -17.5 [-28.8, -4.3] |
| Qwen3.6-35B | 300 | -10.3 [-17.0, -3.7] | -10.9 [-19.0, -3.2] | -21.7 [-30.7, -12.5] | -20.8 [-29.4, -12.0] |
| Qwen3.6-27B | 300 | +1.3 [-12.0, +16.3] | +2.6 [-11.1, +18.2] | -8.9 [-24.5, +8.5] | -9.1 [-24.7, +8.4] |
| Qwen3.5-35B | 300 | -11.7 [-20.7, -3.3] | -14.0 [-23.8, -5.0] | -26.0 [-36.0, -15.8] | -23.7 [-33.8, -13.4] |
| Qwen3.5-122B | 300 | -6.7 [-20.0, +6.3] | -6.8 [-21.3, +8.0] | -15.6 [-31.6, +1.0] | -14.5 [-30.4, +1.8] |
| Qwen3.5-397B | 300 | +0.3 [-10.0, +9.7] | +1.8 [-9.0, +12.1] | -7.3 [-20.5, +5.5] | -7.2 [-20.2, +5.3] |
| Nemotron-3-Nano-30B | 300 | -2.0 [-3.7, -0.7] | -8.1 [-13.1, -4.1] | -8.4 [-12.6, -4.6] | -8.0 [-11.9, -4.7] |

#### Hosted simulate: how the answers end (lenient read; trials)

"All right, over cap": every state right, wrong by the registered rule on the visible answer's length. "First wrong state" (answers whose first state is right and a later one is not) and "actions covered" (answers that end early) are medians, in actions from the start of the plan. "Numeric only": of the answers whose initial state differs, those whose predicates in that state are the key's, so only the numeric values differ.

| model | arm | trials | exact | all right, over cap | all right, other | ends early, right so far | initial state differs | wrong state later | no trace | initial state: numeric only | first wrong state (median) | actions covered when ending early (median) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 300 | 211 | 47 | 0 | 9 | 27 | 4 | 2 | 27 | 1 | 26 |
| GPT 6.2 Sol | tools | 300 | 198 | 44 | 0 | 1 | 41 | 1 | 15 | 41 | 38 | 26 |
| Gemini 3.1 Pro | no tools | 300 | 194 | 46 | 0 | 45 | 14 | 1 | 0 | 14 | 5 | 18 |
| Gemini 3.1 Pro | tools | 300 | 216 | 36 | 0 | 25 | 12 | 8 | 3 | 11 | 27 | 17 |
| Claude Haiku 5.5 | no tools | 300 | 144 | 41 | 5 | 22 | 73 | 10 | 5 | 65 | 18 | 14 |
| Claude Haiku 5.5 | tools | 300 | 144 | 29 | 0 | 10 | 47 | 3 | 67 | 29 | 7 | 21 |
| Claude Sonnet 5.5 | no tools | 300 | 170 | 63 | 0 | 22 | 38 | 5 | 2 | 37 | 37 | 28 |
| Claude Sonnet 5.5 | tools | 300 | 148 | 35 | 0 | 20 | 74 | 6 | 17 | 53 | 1 | 33.5 |
| Qwen3.6-35B | no tools | 300 | 104 | 0 | 2 | 63 | 37 | 59 | 35 | 27 | 2 | 8 |
| Qwen3.6-35B | tools | 300 | 73 | 0 | 1 | 17 | 12 | 14 | 183 | 11 | 3.5 | 4 |
| Qwen3.6-27B | no tools | 300 | 122 | 0 | 0 | 86 | 54 | 4 | 34 | 54 | 3.5 | 8 |
| Qwen3.6-27B | tools | 300 | 126 | 0 | 0 | 19 | 1 | 1 | 153 | 1 | 3 | 13 |
| Qwen3.5-35B | no tools | 300 | 107 | 0 | 3 | 64 | 44 | 49 | 33 | 34 | 2 | 8 |
| Qwen3.5-35B | tools | 300 | 72 | 0 | 0 | 10 | 14 | 14 | 190 | 13 | 3.5 | 3 |
| Qwen3.5-122B | no tools | 300 | 97 | 0 | 1 | 55 | 88 | 26 | 33 | 84 | 3 | 8 |
| Qwen3.5-122B | tools | 300 | 77 | 0 | 0 | 15 | 3 | 11 | 194 | 2 | 2 | 12 |
| Qwen3.5-397B | no tools | 300 | 105 | 0 | 0 | 68 | 82 | 21 | 24 | 79 | 3 | 7.5 |
| Qwen3.5-397B | tools | 300 | 106 | 0 | 0 | 19 | 18 | 7 | 150 | 18 | 2 | 12 |
| Nemotron-3-Nano-30B | no tools | 300 | 7 | 0 | 0 | 3 | 193 | 88 | 9 | 34 | 1 | 0 |
| Nemotron-3-Nano-30B | tools | 300 | 1 | 0 | 1 | 1 | 4 | 0 | 293 | 0 | – | 0 |

#### Hosted simulate: by trace length

| model | arm | bin (actions) | trials | exact trace | states, strict | states, lenient | all right, over cap | ends early | initial state differs | wrong state later | no trace |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 1–5 | 63 | 81.0 [50.0, 100.0] | 81.0 [50.0, 100.0] | 81.0 [50.0, 100.0] | 0 | 0 | 12 | 0 | 0 |
| GPT 6.2 Sol | no tools | 6–10 | 81 | 91.4 [79.6, 100.0] | 91.4 [79.6, 100.0] | 91.4 [79.6, 100.0] | 0 | 0 | 7 | 0 | 0 |
| GPT 6.2 Sol | no tools | 11–20 | 63 | 84.1 [69.7, 98.1] | 98.4 [94.4, 100.0] | 98.4 [94.4, 100.0] | 9 | 0 | 1 | 0 | 0 |
| GPT 6.2 Sol | no tools | 21–40 | 57 | 42.1 [14.0, 70.7] | 80.7 [58.3, 98.0] | 92.5 [84.8, 98.2] | 22 | 8 | 2 | 1 | 0 |
| GPT 6.2 Sol | no tools | 41+ | 36 | 25.0 [0.0, 53.3] | 70.9 [36.4, 95.6] | 70.9 [36.4, 95.6] | 16 | 1 | 5 | 3 | 2 |
| GPT 6.2 Sol | tools | 1–5 | 63 | 79.4 [57.1, 98.1] | 79.4 [57.1, 98.1] | 79.4 [57.1, 98.1] | 0 | 0 | 13 | 0 | 0 |
| GPT 6.2 Sol | tools | 6–10 | 81 | 92.6 [83.3, 100.0] | 92.6 [83.3, 100.0] | 92.6 [83.3, 100.0] | 0 | 0 | 6 | 0 | 0 |
| GPT 6.2 Sol | tools | 11–20 | 63 | 77.8 [65.3, 91.2] | 93.7 [86.3, 98.6] | 93.7 [86.3, 98.6] | 10 | 0 | 4 | 0 | 0 |
| GPT 6.2 Sol | tools | 21–40 | 57 | 33.3 [10.0, 57.6] | 68.4 [49.2, 84.2] | 70.1 [54.7, 84.2] | 20 | 1 | 9 | 0 | 8 |
| GPT 6.2 Sol | tools | 41+ | 36 | 13.9 [0.0, 31.0] | 54.8 [24.7, 77.0] | 54.8 [24.7, 77.0] | 14 | 0 | 9 | 1 | 7 |
| Gemini 3.1 Pro | no tools | 1–5 | 63 | 84.1 [58.3, 100.0] | 84.1 [58.3, 100.0] | 84.1 [58.3, 100.0] | 0 | 0 | 10 | 0 | 0 |
| Gemini 3.1 Pro | no tools | 6–10 | 81 | 96.3 [86.4, 100.0] | 96.3 [86.4, 100.0] | 96.3 [86.4, 100.0] | 0 | 0 | 3 | 0 | 0 |
| Gemini 3.1 Pro | no tools | 11–20 | 63 | 76.2 [55.2, 100.0] | 100.0 [100.0, 100.0] | 100.0 [100.0, 100.0] | 15 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | no tools | 21–40 | 57 | 19.3 [0.0, 38.1] | 60.3 [33.9, 87.0] | 82.6 [70.3, 94.5] | 22 | 23 | 0 | 1 | 0 |
| Gemini 3.1 Pro | no tools | 41+ | 36 | 11.1 [0.0, 28.6] | 36.3 [2.9, 73.8] | 55.6 [25.4, 84.2] | 9 | 22 | 1 | 0 | 0 |
| Gemini 3.1 Pro | tools | 1–5 | 63 | 96.8 [92.2, 100.0] | 96.8 [92.2, 100.0] | 96.8 [92.2, 100.0] | 0 | 0 | 2 | 0 | 0 |
| Gemini 3.1 Pro | tools | 6–10 | 81 | 96.3 [90.7, 100.0] | 96.3 [90.7, 100.0] | 96.3 [90.7, 100.0] | 0 | 0 | 3 | 0 | 0 |
| Gemini 3.1 Pro | tools | 11–20 | 63 | 84.1 [72.2, 96.3] | 96.8 [92.1, 100.0] | 96.8 [92.1, 100.0] | 8 | 0 | 1 | 0 | 1 |
| Gemini 3.1 Pro | tools | 21–40 | 57 | 33.3 [10.6, 57.9] | 75.4 [58.9, 91.9] | 77.8 [63.9, 92.3] | 18 | 14 | 1 | 4 | 1 |
| Gemini 3.1 Pro | tools | 41+ | 36 | 13.9 [0.0, 35.7] | 55.5 [27.5, 77.0] | 60.6 [33.5, 79.6] | 10 | 11 | 5 | 4 | 1 |
| Claude Haiku 5.5 | no tools | 1–5 | 63 | 73.0 [48.0, 95.2] | 73.0 [48.0, 95.2] | 73.0 [48.0, 95.2] | 0 | 0 | 17 | 0 | 0 |
| Claude Haiku 5.5 | no tools | 6–10 | 81 | 77.8 [58.9, 92.9] | 82.6 [63.3, 96.8] | 83.8 [64.0, 98.1] | 3 | 0 | 13 | 1 | 0 |
| Claude Haiku 5.5 | no tools | 11–20 | 63 | 49.2 [26.9, 74.6] | 79.7 [67.6, 90.3] | 82.8 [71.5, 92.4] | 20 | 0 | 10 | 1 | 0 |
| Claude Haiku 5.5 | no tools | 21–40 | 57 | 7.0 [0.0, 20.0] | 56.7 [42.9, 71.6] | 56.7 [42.9, 71.6] | 14 | 16 | 17 | 4 | 0 |
| Claude Haiku 5.5 | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 25.2 [6.8, 43.5] | 25.2 [6.8, 43.5] | 4 | 6 | 16 | 4 | 5 |
| Claude Haiku 5.5 | tools | 1–5 | 63 | 81.0 [72.9, 88.9] | 81.0 [72.9, 88.9] | 81.0 [72.9, 88.9] | 0 | 0 | 5 | 0 | 7 |
| Claude Haiku 5.5 | tools | 6–10 | 81 | 74.1 [55.6, 88.5] | 79.0 [66.7, 89.9] | 79.0 [66.7, 89.9] | 4 | 0 | 9 | 0 | 8 |
| Claude Haiku 5.5 | tools | 11–20 | 63 | 44.4 [22.7, 69.7] | 63.6 [45.2, 79.6] | 63.6 [45.2, 79.6] | 12 | 1 | 6 | 0 | 16 |
| Claude Haiku 5.5 | tools | 21–40 | 57 | 5.3 [0.0, 12.3] | 36.6 [23.1, 51.2] | 36.6 [23.1, 51.2] | 12 | 7 | 19 | 2 | 14 |
| Claude Haiku 5.5 | tools | 41+ | 36 | 5.6 [0.0, 14.3] | 13.2 [2.4, 23.9] | 13.2 [2.4, 23.9] | 1 | 2 | 8 | 1 | 22 |
| Claude Sonnet 5.5 | no tools | 1–5 | 63 | 79.4 [48.6, 100.0] | 79.4 [48.6, 100.0] | 79.4 [48.6, 100.0] | 0 | 0 | 13 | 0 | 0 |
| Claude Sonnet 5.5 | no tools | 6–10 | 81 | 88.9 [76.4, 98.0] | 90.1 [77.3, 100.0] | 90.1 [77.3, 100.0] | 1 | 0 | 8 | 0 | 0 |
| Claude Sonnet 5.5 | no tools | 11–20 | 63 | 57.1 [32.1, 85.2] | 96.5 [91.2, 100.0] | 96.5 [91.2, 100.0] | 24 | 0 | 2 | 1 | 0 |
| Claude Sonnet 5.5 | no tools | 21–40 | 57 | 15.8 [0.0, 36.8] | 81.2 [66.2, 94.1] | 81.2 [66.2, 94.1] | 31 | 11 | 6 | 0 | 0 |
| Claude Sonnet 5.5 | no tools | 41+ | 36 | 8.3 [0.0, 21.4] | 53.7 [21.7, 80.2] | 53.7 [21.7, 80.2] | 7 | 11 | 9 | 4 | 2 |
| Claude Sonnet 5.5 | tools | 1–5 | 63 | 82.5 [75.8, 90.9] | 82.5 [75.8, 90.9] | 82.5 [75.8, 90.9] | 0 | 0 | 10 | 0 | 1 |
| Claude Sonnet 5.5 | tools | 6–10 | 81 | 74.1 [58.3, 87.0] | 74.2 [58.7, 87.0] | 74.2 [58.7, 87.0] | 0 | 0 | 18 | 1 | 2 |
| Claude Sonnet 5.5 | tools | 11–20 | 63 | 46.0 [24.6, 70.6] | 63.7 [47.7, 78.0] | 63.7 [47.7, 78.0] | 11 | 0 | 15 | 2 | 6 |
| Claude Sonnet 5.5 | tools | 21–40 | 57 | 8.8 [0.0, 21.7] | 55.3 [42.8, 66.6] | 55.3 [42.8, 66.6] | 22 | 9 | 15 | 2 | 4 |
| Claude Sonnet 5.5 | tools | 41+ | 36 | 5.6 [0.0, 14.3] | 35.6 [12.7, 51.9] | 35.6 [12.7, 51.9] | 2 | 11 | 16 | 1 | 4 |
| Qwen3.6-35B | no tools | 1–5 | 63 | 63.5 [37.5, 88.3] | 71.0 [44.0, 93.7] | 71.0 [44.0, 93.7] | 0 | 0 | 14 | 8 | 1 |
| Qwen3.6-35B | no tools | 6–10 | 81 | 60.5 [36.2, 79.2] | 68.2 [48.6, 83.6] | 74.3 [58.3, 86.5] | 0 | 6 | 9 | 13 | 2 |
| Qwen3.6-35B | no tools | 11–20 | 63 | 20.6 [6.7, 36.5] | 29.5 [12.3, 48.7] | 59.3 [45.4, 71.9] | 0 | 26 | 3 | 20 | 1 |
| Qwen3.6-35B | no tools | 21–40 | 57 | 3.5 [0.0, 8.3] | 3.5 [0.0, 8.3] | 17.1 [5.2, 34.4] | 0 | 20 | 8 | 16 | 11 |
| Qwen3.6-35B | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 10.8 [0.5, 26.0] | 0 | 11 | 3 | 2 | 20 |
| Qwen3.6-35B | tools | 1–5 | 63 | 61.9 [40.0, 83.3] | 64.4 [43.9, 84.8] | 65.8 [45.4, 85.7] | 0 | 2 | 2 | 4 | 16 |
| Qwen3.6-35B | tools | 6–10 | 81 | 40.7 [21.4, 56.2] | 50.5 [35.2, 62.4] | 51.2 [36.4, 62.6] | 0 | 3 | 5 | 10 | 30 |
| Qwen3.6-35B | tools | 11–20 | 63 | 1.6 [0.0, 5.6] | 4.9 [0.4, 12.6] | 6.9 [1.5, 15.4] | 0 | 8 | 3 | 0 | 51 |
| Qwen3.6-35B | tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 4.2 [0.0, 10.5] | 4.2 [0.0, 10.5] | 0 | 4 | 2 | 0 | 51 |
| Qwen3.6-35B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 2.8 [0.0, 7.1] | 2.8 [0.0, 7.1] | 0 | 0 | 0 | 0 | 35 |
| Qwen3.6-27B | no tools | 1–5 | 63 | 68.3 [38.7, 100.0] | 68.3 [38.7, 100.0] | 68.3 [38.7, 100.0] | 0 | 0 | 18 | 0 | 2 |
| Qwen3.6-27B | no tools | 6–10 | 81 | 74.1 [52.2, 89.3] | 74.7 [53.0, 89.9] | 81.2 [65.2, 92.5] | 0 | 6 | 10 | 1 | 4 |
| Qwen3.6-27B | no tools | 11–20 | 63 | 30.2 [10.0, 54.4] | 31.2 [11.1, 55.1] | 67.1 [53.3, 80.8] | 0 | 36 | 7 | 1 | 0 |
| Qwen3.6-27B | no tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 3.5 [0.0, 12.9] | 16.9 [9.1, 27.4] | 0 | 34 | 12 | 2 | 9 |
| Qwen3.6-27B | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 1.9 [0.4, 3.8] | 7.7 [0.6, 17.1] | 0 | 10 | 7 | 0 | 19 |
| Qwen3.6-27B | tools | 1–5 | 63 | 98.4 [94.7, 100.0] | 98.4 [94.7, 100.0] | 98.4 [94.7, 100.0] | 0 | 0 | 0 | 0 | 1 |
| Qwen3.6-27B | tools | 6–10 | 81 | 74.1 [48.8, 94.7] | 75.8 [51.4, 95.9] | 76.6 [53.3, 95.9] | 0 | 2 | 1 | 1 | 17 |
| Qwen3.6-27B | tools | 11–20 | 63 | 6.3 [0.0, 17.5] | 6.7 [0.0, 17.5] | 10.6 [0.9, 26.1] | 0 | 8 | 0 | 0 | 51 |
| Qwen3.6-27B | tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 10.7 [0.0, 25.1] | 10.7 [0.0, 25.1] | 0 | 9 | 0 | 0 | 48 |
| Qwen3.6-27B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 36 |
| Qwen3.5-35B | no tools | 1–5 | 63 | 69.8 [40.6, 95.5] | 74.1 [45.8, 97.7] | 74.1 [45.8, 97.7] | 0 | 0 | 13 | 5 | 1 |
| Qwen3.5-35B | no tools | 6–10 | 81 | 63.0 [39.1, 80.7] | 73.8 [56.0, 87.2] | 79.3 [64.9, 90.1] | 0 | 5 | 10 | 14 | 0 |
| Qwen3.5-35B | no tools | 11–20 | 63 | 15.9 [6.1, 26.7] | 24.7 [10.5, 42.6] | 56.5 [42.3, 68.4] | 0 | 26 | 6 | 18 | 2 |
| Qwen3.5-35B | no tools | 21–40 | 57 | 3.5 [0.0, 13.3] | 3.5 [0.0, 13.3] | 20.5 [6.7, 38.6] | 0 | 24 | 8 | 12 | 10 |
| Qwen3.5-35B | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 9.5 [0.3, 23.3] | 0 | 9 | 7 | 0 | 20 |
| Qwen3.5-35B | tools | 1–5 | 63 | 54.0 [35.6, 75.0] | 57.2 [38.8, 77.9] | 57.2 [38.8, 77.9] | 0 | 0 | 3 | 4 | 22 |
| Qwen3.5-35B | tools | 6–10 | 81 | 42.0 [26.7, 56.2] | 49.3 [36.1, 62.5] | 50.0 [37.4, 62.5] | 0 | 3 | 5 | 8 | 31 |
| Qwen3.5-35B | tools | 11–20 | 63 | 4.8 [0.0, 13.3] | 5.3 [0.3, 14.0] | 6.0 [0.8, 14.7] | 0 | 3 | 2 | 1 | 54 |
| Qwen3.5-35B | tools | 21–40 | 57 | 1.8 [0.0, 6.7] | 4.8 [0.0, 16.1] | 6.0 [0.0, 16.5] | 0 | 4 | 4 | 0 | 48 |
| Qwen3.5-35B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.2 [0.0, 0.5] | 0.2 [0.0, 0.5] | 0 | 0 | 0 | 1 | 35 |
| Qwen3.5-122B | no tools | 1–5 | 63 | 52.4 [28.8, 77.8] | 55.6 [30.8, 81.6] | 55.6 [30.8, 81.6] | 0 | 0 | 23 | 3 | 3 |
| Qwen3.5-122B | no tools | 6–10 | 81 | 58.0 [31.9, 78.1] | 64.8 [40.3, 83.5] | 72.7 [50.6, 88.9] | 0 | 7 | 19 | 7 | 1 |
| Qwen3.5-122B | no tools | 11–20 | 63 | 25.4 [5.6, 48.6] | 31.6 [11.4, 55.1] | 52.8 [34.1, 69.2] | 0 | 21 | 15 | 11 | 0 |
| Qwen3.5-122B | no tools | 21–40 | 57 | 1.8 [0.0, 6.7] | 1.8 [0.0, 6.7] | 10.8 [5.2, 18.5] | 0 | 20 | 20 | 3 | 13 |
| Qwen3.5-122B | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 7.3 [0.4, 14.8] | 14.4 [0.7, 31.2] | 0 | 7 | 11 | 2 | 16 |
| Qwen3.5-122B | tools | 1–5 | 63 | 71.4 [64.3, 80.3] | 72.2 [65.8, 80.4] | 72.2 [65.8, 80.4] | 0 | 0 | 1 | 1 | 16 |
| Qwen3.5-122B | tools | 6–10 | 81 | 33.3 [17.5, 47.1] | 42.5 [29.1, 53.7] | 43.1 [30.5, 53.7] | 0 | 3 | 2 | 10 | 39 |
| Qwen3.5-122B | tools | 11–20 | 63 | 7.9 [0.0, 21.7] | 8.2 [0.0, 22.1] | 9.0 [0.6, 23.1] | 0 | 4 | 0 | 0 | 54 |
| Qwen3.5-122B | tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 9.8 [0.0, 23.4] | 9.8 [0.0, 23.4] | 0 | 8 | 0 | 0 | 49 |
| Qwen3.5-122B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 36 |
| Qwen3.5-397B | no tools | 1–5 | 63 | 58.7 [39.6, 77.8] | 59.0 [39.9, 78.0] | 59.0 [39.9, 78.0] | 0 | 0 | 23 | 1 | 2 |
| Qwen3.5-397B | no tools | 6–10 | 81 | 67.9 [45.3, 85.4] | 69.2 [46.7, 86.6] | 74.2 [53.9, 89.3] | 0 | 5 | 17 | 2 | 2 |
| Qwen3.5-397B | no tools | 11–20 | 63 | 17.5 [3.0, 34.9] | 23.6 [9.5, 40.0] | 51.4 [33.3, 66.7] | 0 | 30 | 15 | 7 | 0 |
| Qwen3.5-397B | no tools | 21–40 | 57 | 1.8 [0.0, 6.7] | 1.8 [0.0, 6.7] | 19.1 [8.9, 31.4] | 0 | 30 | 11 | 9 | 6 |
| Qwen3.5-397B | no tools | 41+ | 36 | 2.8 [0.0, 7.1] | 4.6 [0.0, 10.6] | 7.0 [0.0, 16.7] | 0 | 3 | 16 | 2 | 14 |
| Qwen3.5-397B | tools | 1–5 | 63 | 77.8 [69.7, 88.3] | 82.1 [73.0, 90.9] | 82.1 [73.0, 90.9] | 0 | 0 | 10 | 4 | 0 |
| Qwen3.5-397B | tools | 6–10 | 81 | 66.7 [43.2, 86.7] | 70.4 [48.4, 89.5] | 71.8 [51.6, 89.6] | 0 | 3 | 6 | 3 | 15 |
| Qwen3.5-397B | tools | 11–20 | 63 | 4.8 [0.0, 13.7] | 5.1 [0.0, 14.0] | 8.8 [0.7, 22.0] | 0 | 7 | 2 | 0 | 51 |
| Qwen3.5-397B | tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 7.5 [0.0, 17.6] | 10.1 [0.0, 23.8] | 0 | 9 | 0 | 0 | 48 |
| Qwen3.5-397B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 36 |
| Nemotron-3-Nano-30B | no tools | 1–5 | 63 | 3.2 [0.0, 7.2] | 16.1 [10.6, 23.4] | 16.1 [10.6, 23.4] | 0 | 0 | 37 | 22 | 2 |
| Nemotron-3-Nano-30B | no tools | 6–10 | 81 | 3.7 [0.0, 8.6] | 12.2 [4.5, 21.0] | 12.2 [4.5, 21.0] | 0 | 3 | 46 | 28 | 1 |
| Nemotron-3-Nano-30B | no tools | 11–20 | 63 | 1.6 [0.0, 5.0] | 8.7 [3.8, 14.4] | 10.2 [5.0, 15.3] | 0 | 0 | 35 | 26 | 1 |
| Nemotron-3-Nano-30B | no tools | 21–40 | 57 | 1.8 [0.0, 5.0] | 1.9 [0.1, 5.1] | 2.8 [0.6, 5.7] | 0 | 0 | 42 | 11 | 3 |
| Nemotron-3-Nano-30B | no tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.6 [0.0, 2.5] | 0 | 0 | 33 | 1 | 2 |
| Nemotron-3-Nano-30B | tools | 1–5 | 63 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 63 |
| Nemotron-3-Nano-30B | tools | 6–10 | 81 | 1.2 [0.0, 4.5] | 2.6 [0.0, 6.3] | 3.9 [0.3, 7.5] | 0 | 1 | 4 | 0 | 74 |
| Nemotron-3-Nano-30B | tools | 11–20 | 63 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 63 |
| Nemotron-3-Nano-30B | tools | 21–40 | 57 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 57 |
| Nemotron-3-Nano-30B | tools | 41+ | 36 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0 | 0 | 0 | 0 | 36 |
<!-- END GENERATED: HOSTED-SIMULATE-STATES -->

## Hosted simulate with `total-cost` ignored — sensitivity check, ten models (added 2026-12-07; post hoc, not registered; in no tex)

Provenance: `tools/reanalysis/hosted_simulate_total_cost.py` on the simulate trials of the
ten complete hosted runs. The five parking problems give `(total-cost)` the value 0 in
`:init` and no action changes it; the simulator's trace, and so the answer key, holds no
numeric value for it. An answer that writes `total-cost` in its states differs from the
key in every state and is wrong under the exact trace. The script finds such fluents from
the problem files and the key (parking is the only case among the 100 problems), rebuilds
the registered grade from the stored answers (equal to the exported grade on all 6,000
trials) and regrades with the fluent dropped from the answer. Asked by Omer on 2026-12-07.
The outputs are kept locally and are not in git.

- **The registered figures stand.** This block changes no grade. Quote a figure from it
  only as "with `total-cost` ignored", beside the registered figure.
- **Who is affected:** the 15 parking trials of an arm (5% of the task). Without tools the
  four frontier models write the fluent in 12 to 15 of them and are right in 0 to 3; with
  it ignored all 15 are right for each. With tools: GPT writes it in 11, Sonnet in 4,
  Gemini and Haiku in none.
- **Direction of the change:** every difference moves toward the unaided arm or stays (0.0
  to -4.3 points); none moves toward the tools. "No model has tools ahead" holds either
  way.
- **Intervals that cross a line (no test, no Holm adjustment on this grade):** with the
  fluent ignored the interval is below zero for GPT (-5.7 [-9.7, -2.0]; registered -4.3
  [-9.0, +0.7]) and Sonnet 5.5 (-11.0 [-15.3, -6.7]; registered -7.3 [-15.0, +3.3]).
  Gemini goes from +7.3 [-0.3, +18.0] to +3.0 [-1.7, +7.7], Haiku from +0.0 [-7.3, +9.3]
  to -4.0 [-9.0, +1.3].
- **Do NOT** replace a registered simulate figure with an "ignored" one, and do NOT write
  that the unaided arm is ahead for GPT or Sonnet on the registered grade. Not measured
  here: the cluster runs.

<!-- BEGIN GENERATED: HOSTED-SIMULATE-TOTAL-COST (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_simulate_total_cost.py`. Post hoc sensitivity check (Omer, 2026-12-07); not registered. **No grade is changed: the registered figures stand.** "Ignored" = the registered rule after the fluents the answer key lacks are dropped from the answer's states; nothing else is relaxed and an answer over the visible cap stays wrong. The registered grade is rebuilt from the stored answers and equals the exported grade on every trial. Intervals: 95% domain-cluster bootstrap; differences are tools minus no tools on the same problem and wording. No test and no Holm adjustment on the "ignored" grade. Each model is its own corpus.*

Problems whose `:init` sets a numeric fluent that no state of the answer key holds, of the 100 simulate problems: parking/p01 (total-cost); parking/p02 (total-cost); parking/p03 (total-cost); parking/p04 (total-cost); parking/p05 (total-cost). Trials on them: 15 of 300 per arm.

#### Hosted simulate: the trials on those problems (counts)

| model | arm | trials | right, registered | answer writes the fluent | right, fluent ignored |
|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 15 | 0 | 15 | 15 |
| GPT 6.2 Sol | tools | 15 | 4 | 11 | 15 |
| Gemini 3.1 Pro | no tools | 15 | 2 | 13 | 15 |
| Gemini 3.1 Pro | tools | 15 | 15 | 0 | 15 |
| Claude Haiku 5.5 | no tools | 15 | 3 | 12 | 15 |
| Claude Haiku 5.5 | tools | 15 | 13 | 0 | 13 |
| Claude Sonnet 5.5 | no tools | 15 | 0 | 15 | 15 |
| Claude Sonnet 5.5 | tools | 15 | 11 | 4 | 15 |
| Qwen3.6-35B | no tools | 15 | 1 | 9 | 3 |
| Qwen3.6-35B | tools | 15 | 2 | 1 | 3 |
| Qwen3.6-27B | no tools | 15 | 0 | 14 | 7 |
| Qwen3.6-27B | tools | 15 | 15 | 0 | 15 |
| Qwen3.5-35B | no tools | 15 | 1 | 12 | 5 |
| Qwen3.5-35B | tools | 15 | 2 | 0 | 2 |
| Qwen3.5-122B | no tools | 15 | 0 | 11 | 4 |
| Qwen3.5-122B | tools | 15 | 7 | 0 | 7 |
| Qwen3.5-397B | no tools | 15 | 7 | 6 | 11 |
| Qwen3.5-397B | tools | 15 | 9 | 0 | 9 |
| Nemotron-3-Nano-30B | no tools | 15 | 0 | 0 | 0 |
| Nemotron-3-Nano-30B | tools | 15 | 0 | 0 | 0 |

#### Hosted simulate: all 300 trials per arm, registered and with the fluent ignored

| model | no tools, registered | tools, registered | difference, registered | no tools, ignored | tools, ignored | difference, ignored | change in the difference |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | 70.3 [56.0, 83.3] | 66.0 [53.7, 78.3] | -4.3 [-9.0, +0.7] | 75.3 [63.0, 87.0] | 69.7 [57.7, 81.7] | -5.7 [-9.7, -2.0] | -1.3 |
| Gemini 3.1 Pro | 64.7 [51.3, 78.0] | 72.0 [60.7, 83.3] | +7.3 [-0.3, +18.0] | 69.0 [56.0, 81.7] | 72.0 [60.7, 83.3] | +3.0 [-1.7, +7.7] | -4.3 |
| Claude Haiku 5.5 | 48.0 [34.0, 62.7] | 48.0 [34.3, 62.3] | +0.0 [-7.3, +9.3] | 52.0 [37.0, 67.0] | 48.0 [34.3, 62.3] | -4.0 [-9.0, +1.3] | -4.0 |
| Claude Sonnet 5.5 | 56.7 [42.3, 70.3] | 49.3 [36.7, 62.7] | -7.3 [-15.0, +3.3] | 61.7 [48.0, 74.7] | 50.7 [37.3, 64.7] | -11.0 [-15.3, -6.7] | -3.7 |
| Qwen3.6-35B | 34.7 [20.7, 49.7] | 24.3 [14.0, 35.7] | -10.3 [-17.0, -3.7] | 35.3 [21.7, 50.0] | 24.7 [14.7, 35.7] | -10.7 [-17.3, -4.0] | -0.3 |
| Qwen3.6-27B | 40.7 [25.0, 57.0] | 42.0 [28.0, 56.0] | +1.3 [-12.0, +16.3] | 43.0 [28.0, 58.7] | 42.0 [28.0, 56.0] | -1.0 [-12.3, +10.3] | -2.3 |
| Qwen3.5-35B | 35.7 [21.3, 50.7] | 24.0 [15.3, 33.3] | -11.7 [-20.7, -3.3] | 37.0 [23.0, 51.7] | 24.0 [15.3, 33.3] | -13.0 [-22.0, -4.7] | -1.3 |
| Qwen3.5-122B | 32.3 [18.3, 47.7] | 25.7 [17.0, 34.3] | -6.7 [-20.0, +6.3] | 33.7 [20.0, 48.7] | 25.7 [17.0, 34.3] | -8.0 [-20.7, +4.0] | -1.3 |
| Qwen3.5-397B | 35.0 [21.3, 50.0] | 35.3 [24.0, 47.3] | +0.3 [-10.0, +9.7] | 36.3 [22.0, 51.7] | 35.3 [24.0, 47.3] | -1.0 [-11.0, +8.7] | -1.3 |
| Nemotron-3-Nano-30B | 2.3 [0.7, 4.3] | 0.3 [0.0, 1.0] | -2.0 [-3.7, -0.7] | 2.3 [0.7, 4.3] | 0.3 [0.0, 1.0] | -2.0 [-3.7, -0.7] | +0.0 |
<!-- END GENERATED: HOSTED-SIMULATE-TOTAL-COST -->

## Hosted simulate, two recounts: the rule on length waived, and what differs in the first state — ten models (added 2026-12-13; post hoc, not registered; in no tex)

Provenance: `tools/reanalysis/hosted_simulate_recounts.py` on the simulate trials of the ten
complete hosted runs (Runs A, C, D, E, B, H, I, J, K, N; 300 trials per arm). Asked by Omer on
2026-12-13 after three reviews of the full draft (`icaps_review_consolidated_2026-12-13.md`,
items 3 and 4). The script rebuilds the registered grade from the stored answers (equal to
the exported grade on all 6,000 trials), reproduces the trial and right counts of every
simulate cell and the tool-right and answer-wrong counts of the frozen outputs, and halts on
any difference. The outputs are kept locally (`results/hosted-logs/simulate_recounts_2026-12-13/`)
and are not in git.

- **The registered figures stand.** This block changes no grade. Quote a figure from it only
  with its label ("with the rule on length waived", "on the versions of the prompt that
  name the numeric part") and beside the registered figure.
- **Recount 1, the rule on length waived (an answer over the cap is graded on what it
  holds).** No model has the tools ahead: no interval lies above zero. The four frontier
  differences go from -4.3 to -5.3 [-10.7, +0.0] (GPT), from +7.3 to +4.0 [-5.0, +16.0]
  (Gemini), from +0.0 to -3.0 [-13.0, +7.7] (Haiku) and from -7.3 [-15.0, +3.3] to -16.3
  [-28.0, -3.0] (Sonnet). Each moves toward the arm without tools, because that arm has
  more exact answers over the cap (47 against 44, 46 against 36, 37 against 28, 62 against
  35). The open models have no answer over the cap, so their figures do not change.
- **Recount 1, tool right and answer wrong (tool arm).** With the rule waived the share is
  18.8% for GPT (56 of 298), 14.7% for Gemini (43 of 292), 40.1% for Haiku (115 of 287) and
  38.2% for Sonnet (113 of 296); registered 33.6, 27.1, 49.8 and 50.0.
- **Recount 2, the first state.** In the answers whose first state has the key's predicates
  and a different numeric part, **no frontier answer and no Qwen answer changes a value**
  (the column "a value differs" is 0 in all eighteen cells; Nemotron without tools has 9).
  The answers leave fluents out, or add `total-cost` on parking, or both. Frontier models
  with tools: GPT 30 leave out and 11 add; Gemini 11 leave out; Haiku 29 leave out; Sonnet 44
  leave out, 4 add and 5 do both.
- **What is left out.** GPT and Gemini write no numeric value at all in these answers (30 of
  30 and 11 of 11 with tools). Haiku and Sonnet mostly leave out only constants, fluents
  with one value in every state of the key such as `max_x` or `max_int` (25 of 29 and 34 of
  44 with tools; 50 of 50 and 22 of 22 without tools).
- **The version of the prompt.** The second of the three versions of the simulate prompt
  names `state.boolean` only and shows the numeric part as an empty map in its example; the
  first and the third add "`state.numeric` is the fluents map". Every answer of GPT and
  Gemini that leaves fluents out is under the second version (GPT 30 of 30 with tools, 12 of
  12 without; Gemini 11 of 11, 1 of 1). For Haiku it is 18 of 29 with tools and 30 of 50
  without; for Sonnet 33 of 44 and 16 of 22. No version says that every numeric fluent must
  be listed.
- **On the 200 pairs of the two versions that name the numeric part (a subset of the same
  trials, same registered grade):** GPT -1.5 [-3.0, +0.0], Gemini **+9.5 [+2.0, +21.0]**,
  Haiku +3.5 [-5.0, +14.5], Sonnet -2.5 [-9.5, +6.0]. Gemini's interval lies above zero on
  this subset; with the rule on length waived it is +6.5 [-2.5, +19.0]. No test and no
  correction were run on a subset. On the 100 pairs of the second version the differences
  are -10.0, +3.0, -7.0 and -17.0. For Qwen3.5-122B the split is +2.0 [-11.0, +14.5] against
  -24.0 [-41.0, -8.0], and for Qwen3.5-397B +6.0 [-8.5, +20.0] against -11.0 [-21.0, -2.0].
- **Stale after this block:** "in most of them only the numeric values differ" read as
  wrong values, and "the numeric values of the first state are converted wrongly" (RQ3 and
  Discussion of the draft of 2026-12-13). Nothing is converted wrongly; fluents are left
  out, most often under the version of the prompt that does not name them.
- **Do NOT** write "the tools help no model on plan simulation under any reading": on the
  subset above Gemini's interval is above zero. The registered statement (all 300 trials,
  Holm over five tasks) is that no difference with the tools ahead is established. Do NOT
  quote a subset figure as a result of a test. Do NOT pool or rank the models. Do NOT
  replace a registered simulate figure with a recounted one.

<!-- BEGIN GENERATED: HOSTED-SIMULATE-RECOUNTS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_simulate_recounts.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered. **No grade is changed: the registered figures stand** (the exact trace, and an answer over the cap on the visible answer is wrong). The registered grade is rebuilt from the stored answers and equals the exported grade on every trial; every cell's trial and right counts and every tool-right count equal the frozen outputs. "Rule waived" = the registered rule without the clause on the answer's length; nothing else is relaxed. "And `total-cost` ignored" also drops from the answer the fluents the answer key lacks (parking/p01; parking/p02; parking/p03; parking/p04; parking/p05). Intervals: 95% domain-cluster bootstrap; differences are tools minus no tools on the same problem and wording. No test and no Holm adjustment on a recounted grade. Each model is its own corpus; nothing is pooled or ranked.*

#### Hosted simulate, rule on length waived: right answers per arm (of 300)

| model | arm | right, registered | answers over the cap | of those, the exact trace | right, rule waived | right, rule waived and `total-cost` ignored |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 211 (70.3 [56.0, 83.3]) | 66 | 47 | 258 (86.0 [73.7, 95.3]) | 273 (91.0 [84.0, 97.0]) |
| GPT 6.2 Sol | tools | 198 (66.0 [53.7, 78.3]) | 50 | 44 | 242 (80.7 [70.7, 89.7]) | 253 (84.3 [76.3, 92.0]) |
| Gemini 3.1 Pro | no tools | 194 (64.7 [51.3, 78.0]) | 80 | 46 | 240 (80.0 [67.0, 91.3]) | 253 (84.3 [73.3, 94.0]) |
| Gemini 3.1 Pro | tools | 216 (72.0 [60.7, 83.3]) | 62 | 36 | 252 (84.0 [76.0, 91.3]) | 252 (84.0 [76.0, 91.3]) |
| Claude Haiku 5.5 | no tools | 144 (48.0 [34.0, 62.7]) | 92 | 37 | 181 (60.3 [46.3, 74.3]) | 193 (64.3 [50.7, 78.0]) |
| Claude Haiku 5.5 | tools | 144 (48.0 [34.3, 62.3]) | 61 | 28 | 172 (57.3 [45.7, 69.3]) | 172 (57.3 [45.7, 69.3]) |
| Claude Sonnet 5.5 | no tools | 170 (56.7 [42.3, 70.3]) | 102 | 62 | 232 (77.3 [64.3, 88.7]) | 247 (82.3 [72.3, 91.3]) |
| Claude Sonnet 5.5 | tools | 148 (49.3 [36.7, 62.7]) | 72 | 35 | 183 (61.0 [51.0, 71.3]) | 187 (62.3 [51.7, 73.0]) |
| Qwen3.6-35B | no tools | 104 (34.7 [20.7, 49.7]) | 0 | 0 | 104 (34.7 [20.7, 49.7]) | 106 (35.3 [21.7, 50.0]) |
| Qwen3.6-35B | tools | 73 (24.3 [14.0, 35.7]) | 0 | 0 | 73 (24.3 [14.0, 35.7]) | 74 (24.7 [14.7, 35.7]) |
| Qwen3.6-27B | no tools | 122 (40.7 [25.0, 57.0]) | 0 | 0 | 122 (40.7 [25.0, 57.0]) | 129 (43.0 [28.0, 58.7]) |
| Qwen3.6-27B | tools | 126 (42.0 [28.0, 56.0]) | 0 | 0 | 126 (42.0 [28.0, 56.0]) | 126 (42.0 [28.0, 56.0]) |
| Qwen3.5-35B | no tools | 107 (35.7 [21.3, 50.7]) | 0 | 0 | 107 (35.7 [21.3, 50.7]) | 111 (37.0 [23.0, 51.7]) |
| Qwen3.5-35B | tools | 72 (24.0 [15.3, 33.3]) | 0 | 0 | 72 (24.0 [15.3, 33.3]) | 72 (24.0 [15.3, 33.3]) |
| Qwen3.5-122B | no tools | 97 (32.3 [18.3, 47.7]) | 0 | 0 | 97 (32.3 [18.3, 47.7]) | 101 (33.7 [20.0, 48.7]) |
| Qwen3.5-122B | tools | 77 (25.7 [17.0, 34.3]) | 0 | 0 | 77 (25.7 [17.0, 34.3]) | 77 (25.7 [17.0, 34.3]) |
| Qwen3.5-397B | no tools | 105 (35.0 [21.3, 50.0]) | 0 | 0 | 105 (35.0 [21.3, 50.0]) | 109 (36.3 [22.0, 51.7]) |
| Qwen3.5-397B | tools | 106 (35.3 [24.0, 47.3]) | 0 | 0 | 106 (35.3 [24.0, 47.3]) | 106 (35.3 [24.0, 47.3]) |
| Nemotron-3-Nano-30B | no tools | 7 (2.3 [0.7, 4.3]) | 0 | 0 | 7 (2.3 [0.7, 4.3]) | 7 (2.3 [0.7, 4.3]) |
| Nemotron-3-Nano-30B | tools | 1 (0.3 [0.0, 1.0]) | 0 | 0 | 1 (0.3 [0.0, 1.0]) | 1 (0.3 [0.0, 1.0]) |

#### Hosted simulate, rule on length waived: tools minus no tools (points)

| model | pairs | registered | rule waived | rule waived and `total-cost` ignored |
|---|---|---|---|---|
| GPT 6.2 Sol | 300 | -4.3 [-9.0, +0.7] | -5.3 [-10.7, +0.0] | -6.7 [-11.0, -2.7] |
| Gemini 3.1 Pro | 300 | +7.3 [-0.3, +18.0] | +4.0 [-5.0, +16.0] | -0.3 [-6.3, +6.3] |
| Claude Haiku 5.5 | 300 | +0.0 [-7.3, +9.3] | -3.0 [-13.0, +7.7] | -7.0 [-15.0, +0.0] |
| Claude Sonnet 5.5 | 300 | -7.3 [-15.0, +3.3] | -16.3 [-28.0, -3.0] | -20.0 [-28.7, -11.7] |
| Qwen3.6-35B | 300 | -10.3 [-17.0, -3.7] | -10.3 [-17.0, -3.7] | -10.7 [-17.3, -4.0] |
| Qwen3.6-27B | 300 | +1.3 [-12.0, +16.3] | +1.3 [-12.0, +16.3] | -1.0 [-12.3, +10.3] |
| Qwen3.5-35B | 300 | -11.7 [-20.7, -3.3] | -11.7 [-20.7, -3.3] | -13.0 [-22.0, -4.7] |
| Qwen3.5-122B | 300 | -6.7 [-20.0, +6.3] | -6.7 [-20.0, +6.3] | -8.0 [-20.7, +4.0] |
| Qwen3.5-397B | 300 | +0.3 [-10.0, +9.7] | +0.3 [-10.0, +9.7] | -1.0 [-11.0, +8.7] |
| Nemotron-3-Nano-30B | 300 | -2.0 [-3.7, -0.7] | -2.0 [-3.7, -0.7] | -2.0 [-3.7, -0.7] |

#### Hosted simulate, rule on length waived: tool right and final answer wrong (tool arm)

| model | tool right | answer wrong, registered | share, registered | answer wrong, rule waived | share, rule waived | answer wrong, rule waived and `total-cost` ignored | share |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | 298 | 100 | 33.6 [20.9, 46.1] | 56 | 18.8 [9.7, 28.9] | 45 | 15.1 [7.5, 23.2] |
| Gemini 3.1 Pro | 292 | 79 | 27.1 [15.5, 38.6] | 43 | 14.7 [7.4, 22.8] | 43 | 14.7 [7.4, 22.8] |
| Claude Haiku 5.5 | 287 | 143 | 49.8 [35.1, 64.2] | 115 | 40.1 [28.2, 51.7] | 115 | 40.1 [28.2, 51.7] |
| Claude Sonnet 5.5 | 296 | 148 | 50.0 [36.6, 63.1] | 113 | 38.2 [27.7, 48.3] | 109 | 36.8 [25.9, 47.6] |
| Qwen3.6-35B | 259 | 199 | 76.8 [65.8, 86.7] | 199 | 76.8 [65.8, 86.7] | 199 | 76.8 [65.8, 86.7] |
| Qwen3.6-27B | 293 | 167 | 57.0 [42.9, 71.3] | 167 | 57.0 [42.9, 71.3] | 167 | 57.0 [42.9, 71.3] |
| Qwen3.5-35B | 257 | 198 | 77.0 [67.4, 86.1] | 198 | 77.0 [67.4, 86.1] | 198 | 77.0 [67.4, 86.1] |
| Qwen3.5-122B | 290 | 213 | 73.4 [64.6, 82.5] | 213 | 73.4 [64.6, 82.5] | 213 | 73.4 [64.6, 82.5] |
| Qwen3.5-397B | 294 | 188 | 63.9 [51.9, 75.5] | 188 | 63.9 [51.9, 75.5] | 188 | 63.9 [51.9, 75.5] |
| Nemotron-3-Nano-30B | 80 | 79 | 98.8 [96.3, 100.0] | 79 | 98.8 [96.3, 100.0] | 79 | 98.8 [96.3, 100.0] |

#### Hosted simulate: what differs when the first state differs in the numeric part (trials)

Base: the answers that are not right under the registered grade and whose first state is not the answer key's ("initial state differs" of the block on how the answers end), and of those the ones whose first state has the key's predicates ("numeric only"). "Leaves out": the answer lacks numeric fluents that the key holds and nothing else differs in that state. "Adds": it holds fluents the key lacks and nothing else differs. A constant is a fluent with one value in every state of the key. "Right but for constants left out": a reading of the answer equals the key in full once the constants it never writes are dropped from the key; the two columns split these by the answer's length. The count of "leaves out" is followed by its split over the three versions of the prompt, in their order (version 1 names the numeric part; version 2 shows it only as an empty map in its example; version 3 names the numeric part).

| model | arm | initial state differs | numeric only | leaves out (by version of the prompt) | of those, only constants | of those, no numeric value written | adds | of those, only fluents the key lacks | a value differs | leaves out and adds | right but for constants left out, within the cap | right but for constants left out, over the cap |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 27 | 27 | 12 (0 / 12 / 0) | 0 | 12 | 15 | 15 | 0 | 0 | 0 | 0 |
| GPT 6.2 Sol | tools | 41 | 41 | 30 (0 / 30 / 0) | 0 | 30 | 11 | 11 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | no tools | 14 | 14 | 1 (0 / 1 / 0) | 1 | 0 | 13 | 13 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | tools | 12 | 11 | 11 (0 / 11 / 0) | 0 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Haiku 5.5 | no tools | 73 | 65 | 50 (6 / 30 / 14) | 50 | 0 | 12 | 12 | 0 | 3 | 30 | 8 |
| Claude Haiku 5.5 | tools | 47 | 29 | 29 (5 / 18 / 6) | 25 | 4 | 0 | 0 | 0 | 0 | 19 | 2 |
| Claude Sonnet 5.5 | no tools | 38 | 37 | 22 (2 / 16 / 4) | 22 | 0 | 15 | 15 | 0 | 0 | 10 | 8 |
| Claude Sonnet 5.5 | tools | 74 | 53 | 44 (8 / 33 / 3) | 34 | 10 | 4 | 4 | 0 | 5 | 21 | 6 |
| Qwen3.6-35B | no tools | 37 | 27 | 4 (0 / 3 / 1) | 4 | 0 | 10 | 10 | 0 | 13 | 2 | 0 |
| Qwen3.6-35B | tools | 12 | 11 | 10 (0 / 10 / 0) | 10 | 0 | 1 | 1 | 0 | 0 | 8 | 0 |
| Qwen3.6-27B | no tools | 54 | 54 | 2 (0 / 1 / 1) | 2 | 0 | 14 | 14 | 0 | 38 | 1 | 0 |
| Qwen3.6-27B | tools | 1 | 1 | 1 (0 / 1 / 0) | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| Qwen3.5-35B | no tools | 44 | 34 | 13 (3 / 5 / 5) | 13 | 0 | 11 | 11 | 0 | 10 | 5 | 0 |
| Qwen3.5-35B | tools | 14 | 13 | 13 (0 / 11 / 2) | 11 | 2 | 0 | 0 | 0 | 0 | 8 | 0 |
| Qwen3.5-122B | no tools | 88 | 84 | 24 (5 / 12 / 7) | 24 | 0 | 13 | 13 | 0 | 47 | 10 | 0 |
| Qwen3.5-122B | tools | 3 | 2 | 2 (0 / 2 / 0) | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| Qwen3.5-397B | no tools | 82 | 79 | 15 (1 / 5 / 9) | 15 | 0 | 6 | 6 | 0 | 58 | 7 | 0 |
| Qwen3.5-397B | tools | 18 | 18 | 18 (0 / 18 / 0) | 0 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |
| Nemotron-3-Nano-30B | no tools | 193 | 34 | 14 (8 / 0 / 6) | 10 | 1 | 0 | 0 | 9 | 11 | 0 | 0 |
| Nemotron-3-Nano-30B | tools | 4 | 0 | 0 (0 / 0 / 0) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

#### Hosted simulate: by whether the version of the prompt names the numeric part (right answers, and tools minus no tools in points)

The same trials and the same grades, split by the version of the prompt. A subset of the registered trials, not a registered contrast.

| model | versions of the prompt | pairs | right, no tools / tools | difference, registered | right with the rule waived, no tools / tools | difference, rule waived |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | names the numeric part | 200 | 145 / 142 | -1.5 [-3.0, +0.0] | 178 / 177 | -0.5 [-1.5, +0.0] |
| GPT 6.2 Sol | does not | 100 | 66 / 56 | -10.0 [-24.0, +4.0] | 80 / 65 | -15.0 [-31.0, +1.0] |
| Gemini 3.1 Pro | names the numeric part | 200 | 127 / 146 | +9.5 [+2.0, +21.0] | 159 / 172 | +6.5 [-2.5, +19.0] |
| Gemini 3.1 Pro | does not | 100 | 67 / 70 | +3.0 [-7.0, +13.0] | 81 / 80 | -1.0 [-13.0, +12.0] |
| Claude Haiku 5.5 | names the numeric part | 200 | 101 / 108 | +3.5 [-5.0, +14.5] | 128 / 133 | +2.5 [-8.5, +14.5] |
| Claude Haiku 5.5 | does not | 100 | 43 / 36 | -7.0 [-16.0, +1.0] | 53 / 39 | -14.0 [-25.0, -3.0] |
| Claude Sonnet 5.5 | names the numeric part | 200 | 117 / 112 | -2.5 [-9.5, +6.0] | 160 / 139 | -10.5 [-20.0, +0.0] |
| Claude Sonnet 5.5 | does not | 100 | 53 / 36 | -17.0 [-31.0, +0.0] | 72 / 44 | -28.0 [-47.0, -8.0] |
| Qwen3.6-35B | names the numeric part | 200 | 68 / 47 | -10.5 [-19.5, -2.0] | 68 / 47 | -10.5 [-19.5, -2.0] |
| Qwen3.6-35B | does not | 100 | 36 / 26 | -10.0 [-20.0, -1.0] | 36 / 26 | -10.0 [-20.0, -1.0] |
| Qwen3.6-27B | names the numeric part | 200 | 80 / 85 | +2.5 [-11.0, +18.0] | 80 / 85 | +2.5 [-11.0, +18.0] |
| Qwen3.6-27B | does not | 100 | 42 / 41 | -1.0 [-16.0, +15.0] | 42 / 41 | -1.0 [-16.0, +15.0] |
| Qwen3.5-35B | names the numeric part | 200 | 71 / 49 | -11.0 [-20.5, -2.5] | 71 / 49 | -11.0 [-20.5, -2.5] |
| Qwen3.5-35B | does not | 100 | 36 / 23 | -13.0 [-25.0, -1.0] | 36 / 23 | -13.0 [-25.0, -1.0] |
| Qwen3.5-122B | names the numeric part | 200 | 65 / 69 | +2.0 [-11.0, +14.5] | 65 / 69 | +2.0 [-11.0, +14.5] |
| Qwen3.5-122B | does not | 100 | 32 / 8 | -24.0 [-41.0, -8.0] | 32 / 8 | -24.0 [-41.0, -8.0] |
| Qwen3.5-397B | names the numeric part | 200 | 72 / 84 | +6.0 [-8.5, +20.0] | 72 / 84 | +6.0 [-8.5, +20.0] |
| Qwen3.5-397B | does not | 100 | 33 / 22 | -11.0 [-21.0, -2.0] | 33 / 22 | -11.0 [-21.0, -2.0] |
| Nemotron-3-Nano-30B | names the numeric part | 200 | 7 / 1 | -3.0 [-5.5, -1.0] | 7 / 1 | -3.0 [-5.5, -1.0] |
| Nemotron-3-Nano-30B | does not | 100 | 0 / 0 | +0.0 [+0.0, +0.0] | 0 / 0 | +0.0 [+0.0, +0.0] |

#### Hosted simulate: the fluents left out most often (name: answers)

| model | arm | fluents left out, by name |
|---|---|---|
| GPT 6.2 Sol | no tools | `x`: 5, `y`: 5, `battery-level`: 4, `battery-level-full`: 4, `capacity`: 4, `distance`: 4, `fast-burn`: 4, `fuel`: 4 |
| GPT 6.2 Sol | tools | `x`: 15, `y`: 15, `max_int`: 9, `max_x`: 9, `max_y`: 9, `min_x`: 9, `min_y`: 9, `current_load`: 6 |
| Gemini 3.1 Pro | no tools | `xl`: 1, `yl`: 1, `zl`: 1 |
| Gemini 3.1 Pro | tools | `x`: 7, `y`: 6, `battery-level`: 4, `battery-level-full`: 4, `max_x`: 4, `max_y`: 4, `max_z`: 4, `min_x`: 4 |
| Claude Haiku 5.5 | no tools | `max_x`: 19, `max_y`: 19, `min_x`: 19, `min_y`: 19, `xl`: 15, `yl`: 15, `zl`: 15, `max_z`: 14 |
| Claude Haiku 5.5 | tools | `max_x`: 10, `max_y`: 10, `min_x`: 10, `min_y`: 10, `max_z`: 8, `min_z`: 8, `xl`: 8, `yl`: 8 |
| Claude Sonnet 5.5 | no tools | `xl`: 11, `yl`: 11, `zl`: 11, `max_x`: 10, `max_y`: 10, `max_z`: 10, `min_x`: 10, `min_y`: 10 |
| Claude Sonnet 5.5 | tools | `max_x`: 15, `max_y`: 15, `min_x`: 15, `min_y`: 15, `max_int`: 11, `max_z`: 10, `min_z`: 10, `x`: 10 |
| Qwen3.6-35B | no tools | `battery-level-full`: 3, `max_x`: 3, `max_y`: 3, `max_z`: 3, `min_x`: 3, `min_y`: 3, `min_z`: 3, `xl`: 3 |
| Qwen3.6-35B | tools | `max_x`: 5, `max_y`: 5, `min_x`: 5, `min_y`: 5, `distance`: 3, `capacity`: 2, `fast-burn`: 2, `slow-burn`: 2 |
| Qwen3.6-27B | no tools | `capacity`: 1, `distance`: 1, `fast-burn`: 1, `load_limit`: 1, `slow-burn`: 1, `zoom-limit`: 1 |
| Qwen3.6-27B | tools | `battery-level-full`: 1, `max_x`: 1, `max_y`: 1, `max_z`: 1, `min_x`: 1, `min_y`: 1, `min_z`: 1, `xl`: 1 |
| Qwen3.5-35B | no tools | `xl`: 7, `yl`: 7, `zl`: 7, `battery-level-full`: 6, `max_x`: 6, `max_y`: 6, `max_z`: 6, `min_x`: 6 |
| Qwen3.5-35B | tools | `max_x`: 8, `max_y`: 8, `min_x`: 8, `min_y`: 8, `capacity`: 3, `distance`: 3, `fast-burn`: 3, `slow-burn`: 3 |
| Qwen3.5-122B | no tools | `distance`: 9, `weight`: 9, `xl`: 6, `yl`: 6, `zl`: 6, `load_limit`: 4, `battery-level-full`: 2, `capacity`: 1 |
| Qwen3.5-122B | tools | `current_load`: 1, `fuel-cost`: 1, `load_limit`: 1, `max_x`: 1, `max_y`: 1, `min_x`: 1, `min_y`: 1, `weight`: 1 |
| Qwen3.5-397B | no tools | `battery-level-full`: 8, `max_x`: 8, `max_y`: 8, `max_z`: 8, `min_x`: 8, `min_y`: 8, `min_z`: 8, `xl`: 8 |
| Qwen3.5-397B | tools | `x`: 11, `y`: 9, `capacity`: 5, `distance`: 5, `fast-burn`: 5, `fuel`: 5, `onboard`: 5, `slow-burn`: 5 |
| Nemotron-3-Nano-30B | no tools | `weight`: 7, `x`: 3, `y`: 3, `distance`: 2, `xl`: 2, `yl`: 2, `zl`: 2, `capacity`: 1 |
| Nemotron-3-Nano-30B | tools | – |
<!-- END GENERATED: HOSTED-SIMULATE-RECOUNTS -->

## Four counts after the reviews: called and no right result, the planner's inputs on IPC 2026, checking against VAL, simulate and the cap (added 2026-12-13; post hoc, not registered; in no tex)

Asked by Omer on 2026-12-13 (rows 22 to 25 of the status doc; `icaps_review_consolidated_2026-12-13.md`).
Four generators, each of which reproduces the registered counts it touches or halts:
`tools/reanalysis/hosted_called_not_right.py`, `ipc26_planner_inputs.py`,
`hosted_verdicts_vs_val.py` and `hosted_simulate_cap_reach.py`. Outputs kept locally in
`results/hosted-logs/review_counts_2026-12-13/`. No grade is changed by any of them.

- **Called and no right result (tool arm).** For the four frontier models every such trial
  sent a text that is not the item's. On plan validation the plan in the call differs from
  the item's plan in all 41 trials of GPT, all 17 of Gemini, all 57 of Haiku and all 10 of
  Sonnet. On simulate it is the plan again (2, 4, 13 and 4 trials). On problem checking the
  domain or problem text differs (1, 0, 5 and 3 trials). No frontier call returned a tool
  error, and none ran on the item's own texts with a wrong result.
- **The five Qwen models** show the same kinds, in at most 39 trials of a cell. Calls with a
  missing argument occur for Qwen3.6-35B (5 trials) and Qwen3.5-35B (6). Two simulate
  trials of Qwen3.5-35B on pogo_stick ran on the item's texts and got a structure error
  (plans are compared there with case folded, so a change of case alone is not seen).
- **Nemotron-3-Nano-30B, plan validation:** 1,079 trials called the validator and got no
  right result: 380 calls arrived with a required argument missing, 355 carried a plan that
  is not the item's, 344 a domain or problem text that is not the item's. On simulate the
  195 such trials split 26, 65 and 104; on problem checking 117 split 12 and 105; on domain
  checking 68 split 2 and 66; on solve 76 split 24 missing arguments, 48 other errors and 4
  changed texts. **Stale after this:** "it keeps calling tools until the limit of ten
  rounds" as the whole reason for Nemotron's losses. On plan validation more trials are
  lost before a right tool result (1,079) than after one (688).
- **On an invalid domain a model can remove the fault while it copies.** The validator then
  answers "valid" for a text that is no longer the item's. In 19 trials Nemotron sent the
  valid domain in place of the invalid one, and Qwen3.5-35B did so in 1 (a count made while
  the script was written, by comparing the text sent with the valid file; the table counts
  these under "PDDL differs").
- **IPC 2026, 102 against 99.** The 99 is the count of one run of the planner alone. In the
  trials the same planner, given the instance's own files, returned a valid plan on three
  instances that run did not solve: `coins/pfile08` (8 trials, 51.3 to 59.1 s),
  `expedition/pfile3` (11 trials, 81.3 to 94.8 s) and `line-exchange-snp/4_5_25_50` (3
  trials, 111.3 to 116.9 s). Sonnet's steered arm has all three: 97 + 2 on instances the
  planner solves alone (2 with changed PDDL) and 3 on these. So the extra plans come from
  the planner's own run-to-run time on the same files, and for Sonnet and Haiku rarely from
  changed PDDL. GPT is different: with the steered message 83 of its 95 valid planner plans
  come from changed PDDL, 22 of them on instances the planner alone does not solve.
- **Checking against VAL.** VAL accepts 30 of the 60 trials' invalid domain files per arm
  (10 of 20 files) and 132 of the 300 invalid problem trials (44 of 100 files); 2 problem
  files crash it. **Every wrong answer of a frontier model on an invalid item is on a file
  that VAL accepts** (GPT 4 and 4, Gemini 0 and 3, Haiku 7 and 24, Sonnet 0 and 11, plus 1
  on a file VAL cannot read). The frontier models' other errors are valid files that they
  reject, where VAL agrees with the key.
- **On the trials where VAL agrees with the key** (330 of 360 on domain checking, 462 of
  600 on problem checking; a subset, no test): GPT on problem checking +13.9 [+4.6, +24.2]
  (registered +11.2); Haiku on domain checking +9.4 [+2.1, +20.3] (registered +10.6) and on
  problem checking +3.5 [+0.7, +6.9] (registered +5.8). Sonnet's +1.5 on problem checking
  is +0.0 there. The five Qwen models keep a gain on problem checking with an interval
  above zero, and it is smaller: +5.4 to +21.6 against +18.5 to +30.0 registered.
- **Simulate and the cap.** Of the 100 problems, 79 have at least one stored answer that is
  right within the cap (ten models, two arms, three versions). For 15 no stored answer is
  right and at least one frontier answer is the exact trace over the cap. For 6 no stored
  answer is the exact trace. A lower bound: a fitting answer may exist that no model wrote.
- **Mark on the `petri-net` set (nothing above is rewritten):** the IPC 2026 block says that
  no planner call returns a valid plan on `petri-net` for any model. The rows show one
  exception: GPT with the steered message has 4 valid planner plans there, all from PDDL
  that it changed. For the other five models the statement holds in both arms.
- **Do NOT** write that the tool returned a wrong result: in the frontier trials the tool was
  right about the text it was given. Do NOT quote a difference on the VAL subset as a tested
  result. Do NOT write "the planner solves 99" as the limit of the planner under 120
  seconds: it is the count of one run. Do NOT pool or rank the models.

<!-- BEGIN GENERATED: HOSTED-CALLED-NOT-RIGHT (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_called_not_right.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered. Tool arm of the hosted runs. "Tool right" is the stored grade of the tool row and equals the frozen outputs in every cell. "Called, no right result": the trials that called the task's tool (a planner on solve) and in which no call returned the right result; the reason is that of the last call to the task's tool. "No argument": the tool answered that a required argument is missing. "Plan differs": the tool ran on a plan that is not the item's. "PDDL differs": the plan is the item's (or the task has none) and the domain or problem text is not the item's. "As given": the tool ran on the item's own texts. Texts are compared with comments and spacing ignored and with the case of the letters kept, because the validator reads names as written; "case only" counts the differing texts that are the item's once case is ignored. On solve the last planner call is described, and "as given" there means that the planner ran on the item's own files and returned no valid plan. Each model is its own corpus.*

#### Hosted runs: the task's tool called and no right result (tool arm, trials)

| model | task | trials | called the task's tool | tool right | called, no right result | no argument | other error | plan differs | PDDL differs | of the differing, case only | as given |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | 300 | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GPT 6.2 Sol | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| GPT 6.2 Sol | validate_problem | 600 | 600 | 599 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| GPT 6.2 Sol | validate_plan | 3000 | 3000 | 2959 | 41 | 0 | 0 | 41 | 0 | 0 | 0 |
| GPT 6.2 Sol | simulate | 300 | 300 | 298 | 2 | 0 | 0 | 2 | 0 | 0 | 0 |
| Gemini 3.1 Pro | solve | 300 | 281 | 281 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | validate_problem | 600 | 600 | 600 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Gemini 3.1 Pro | validate_plan | 3000 | 2550 | 2533 | 17 | 0 | 0 | 17 | 0 | 0 | 0 |
| Gemini 3.1 Pro | simulate | 300 | 296 | 292 | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| Claude Haiku 5.5 | solve | 300 | 241 | 241 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Haiku 5.5 | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Haiku 5.5 | validate_problem | 600 | 600 | 595 | 5 | 0 | 0 | 0 | 5 | 0 | 0 |
| Claude Haiku 5.5 | validate_plan | 3000 | 2996 | 2939 | 57 | 0 | 0 | 57 | 0 | 0 | 0 |
| Claude Haiku 5.5 | simulate | 300 | 300 | 287 | 13 | 0 | 0 | 13 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | solve | 300 | 287 | 287 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | validate_problem | 600 | 600 | 597 | 3 | 0 | 0 | 0 | 3 | 0 | 0 |
| Claude Sonnet 5.5 | validate_plan | 3000 | 2977 | 2967 | 10 | 0 | 0 | 10 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | simulate | 300 | 300 | 296 | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| Qwen3.6-35B | solve | 300 | 232 | 227 | 5 | 3 | 0 | 0 | 2 | 0 | 0 |
| Qwen3.6-35B | validate_domain | 360 | 360 | 358 | 2 | 0 | 0 | 0 | 2 | 0 | 0 |
| Qwen3.6-35B | validate_problem | 600 | 570 | 556 | 14 | 0 | 0 | 0 | 14 | 0 | 0 |
| Qwen3.6-35B | validate_plan | 3000 | 2649 | 2610 | 39 | 1 | 0 | 32 | 6 | 0 | 0 |
| Qwen3.6-35B | simulate | 300 | 274 | 259 | 15 | 1 | 0 | 12 | 2 | 0 | 0 |
| Qwen3.6-27B | solve | 300 | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.6-27B | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.6-27B | validate_problem | 600 | 600 | 593 | 7 | 0 | 0 | 0 | 7 | 0 | 0 |
| Qwen3.6-27B | validate_plan | 3000 | 3000 | 2970 | 30 | 0 | 0 | 30 | 0 | 0 | 0 |
| Qwen3.6-27B | simulate | 300 | 300 | 293 | 7 | 0 | 0 | 7 | 0 | 0 | 0 |
| Qwen3.5-35B | solve | 300 | 216 | 214 | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5-35B | validate_domain | 360 | 360 | 353 | 7 | 0 | 0 | 0 | 7 | 0 | 0 |
| Qwen3.5-35B | validate_problem | 600 | 579 | 568 | 11 | 0 | 0 | 0 | 11 | 0 | 0 |
| Qwen3.5-35B | validate_plan | 3000 | 2636 | 2605 | 31 | 0 | 0 | 28 | 3 | 0 | 0 |
| Qwen3.5-35B | simulate | 300 | 275 | 257 | 18 | 4 | 0 | 10 | 2 | 0 | 2 |
| Qwen3.5-122B | solve | 300 | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5-122B | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5-122B | validate_problem | 600 | 600 | 579 | 21 | 0 | 0 | 0 | 21 | 0 | 0 |
| Qwen3.5-122B | validate_plan | 3000 | 3000 | 2989 | 11 | 0 | 0 | 11 | 0 | 0 | 0 |
| Qwen3.5-122B | simulate | 300 | 300 | 290 | 10 | 0 | 0 | 10 | 0 | 0 | 0 |
| Qwen3.5-397B | solve | 300 | 300 | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5-397B | validate_domain | 360 | 360 | 360 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Qwen3.5-397B | validate_problem | 600 | 600 | 593 | 7 | 0 | 0 | 0 | 7 | 0 | 0 |
| Qwen3.5-397B | validate_plan | 3000 | 3000 | 2979 | 21 | 0 | 0 | 14 | 7 | 0 | 0 |
| Qwen3.5-397B | simulate | 300 | 298 | 294 | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| Nemotron-3-Nano-30B | solve | 300 | 214 | 138 | 76 | 24 | 48 | 0 | 4 | 0 | 0 |
| Nemotron-3-Nano-30B | validate_domain | 360 | 360 | 292 | 68 | 2 | 0 | 0 | 66 | 0 | 0 |
| Nemotron-3-Nano-30B | validate_problem | 600 | 567 | 450 | 117 | 12 | 0 | 0 | 105 | 0 | 0 |
| Nemotron-3-Nano-30B | validate_plan | 3000 | 2999 | 1920 | 1079 | 380 | 0 | 355 | 344 | 0 | 0 |
| Nemotron-3-Nano-30B | simulate | 300 | 275 | 80 | 195 | 26 | 0 | 65 | 104 | 0 | 0 |
<!-- END GENERATED: HOSTED-CALLED-NOT-RIGHT -->

<!-- BEGIN GENERATED: IPC26-PLANNER-INPUTS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/ipc26_planner_inputs.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered; nothing graded. The trials of a tool arm in which a planner returned a valid plan (the counts of Table `tab:ipc26`, reproduced), split by whether the planner alone solves the instance within 120 seconds (99 of the 260), and by what the last planner call with a plan was given: the instance's own domain and problem (comments and spacing ignored) or changed PDDL. Each cell is "own files / changed PDDL". Each model is its own corpus.*

#### IPC 2026: valid planner plans by what the planner was given (trials)

| model | arm | valid planner plans | planner solves the instance alone: own files / changed PDDL | planner alone reaches its limit: own files / changed PDDL |
|---|---|---|---|---|
| GPT 6.2 Sol | plain | 4 | 1 / 2 | 1 / 0 |
| GPT 6.2 Sol | steered | 95 | 12 / 61 | 0 / 22 |
| Claude Sonnet 5.5 | plain | 85 | 76 / 6 | 2 / 1 |
| Claude Sonnet 5.5 | steered | 102 | 97 / 2 | 3 / 0 |
| Claude Haiku 5.5 | plain | 79 | 77 / 0 | 1 / 1 |
| Claude Haiku 5.5 | steered | 93 | 91 / 0 | 2 / 0 |
| Qwen3.5-397B | plain | 73 | 68 / 2 | 3 / 0 |
| Qwen3.5-397B | steered | 72 | 69 / 1 | 2 / 0 |
| Qwen3.5-122B | plain | 81 | 77 / 1 | 3 / 0 |
| Qwen3.5-122B | steered | 77 | 73 / 2 | 2 / 0 |
| Qwen3.5-35B | plain | 19 | 18 / 0 | 1 / 0 |
| Qwen3.5-35B | steered | 57 | 54 / 1 | 2 / 0 |

#### IPC 2026: the Claude trials with a valid planner plan on an instance the planner alone does not solve

| model | arm | instance | planner was given | planner time (s) |
|---|---|---|---|---|
| Claude Sonnet 5.5 | plain | coins/pfile08 | own files | 56.4 |
| Claude Sonnet 5.5 | plain | coins/pfile20 | changed PDDL | 0.5 |
| Claude Sonnet 5.5 | plain | expedition/pfile3 | own files | 84.1 |
| Claude Sonnet 5.5 | steered | coins/pfile08 | own files | 54.6 |
| Claude Sonnet 5.5 | steered | expedition/pfile3 | own files | 84.4 |
| Claude Sonnet 5.5 | steered | line-exchange-snp/4_5_25_50 | own files | 113.9 |
| Claude Haiku 5.5 | plain | coins/pfile08 | changed PDDL | 37.6 |
| Claude Haiku 5.5 | plain | expedition/pfile3 | own files | 84.5 |
| Claude Haiku 5.5 | steered | coins/pfile08 | own files | 54.6 |
| Claude Haiku 5.5 | steered | expedition/pfile3 | own files | 82.6 |

Instances that the planner alone does not solve and on which a planner call with the instance's own files returned a valid plan, over the six models and both arms: 3 (`coins/pfile08` in 8 trials, 51.3 to 59.1 s; `expedition/pfile3` in 11 trials, 81.3 to 94.8 s; `line-exchange-snp/4_5_25_50` in 3 trials, 111.3 to 116.9 s).
<!-- END GENERATED: IPC26-PLANNER-INPUTS -->

<!-- BEGIN GENERATED: IPC26-NOT-DELIVERED-BY-SET (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/ipc26_not_delivered_by_set.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered; nothing is graded. The trials of an arm with tools in which a planner returned a valid plan, and those among them whose final answer holds no valid plan ("not delivered"), on all 260 instances and on the 240 instances without the set `2048`, whose problem files hold a solution in a comment. The counts on all 260 instances equal the last four columns of Table `tab:ipc26`. Each model is its own corpus.*

#### IPC 2026: valid planner plans that were not delivered, with and without the set that holds a solution (trials)

| model | arm | planner plan valid, all 260 | not delivered, all 260 | planner plan valid, without the set | not delivered, without the set |
|---|---|---|---|---|---|
| GPT 6.2 Sol | plain | 4 | 0 | 4 | 0 |
| GPT 6.2 Sol | steered | 95 | 1 | 92 | 1 |
| Claude Sonnet 5.5 | plain | 85 | 21 | 65 | 15 |
| Claude Sonnet 5.5 | steered | 102 | 27 | 82 | 21 |
| Claude Haiku 5.5 | plain | 79 | 37 | 59 | 19 |
| Claude Haiku 5.5 | steered | 93 | 45 | 73 | 26 |
| Qwen3.5-397B | plain | 73 | 54 | 73 | 54 |
| Qwen3.5-397B | steered | 72 | 50 | 72 | 50 |
| Qwen3.5-122B | plain | 81 | 38 | 81 | 38 |
| Qwen3.5-122B | steered | 77 | 56 | 77 | 56 |
| Qwen3.5-35B | plain | 19 | 15 | 19 | 15 |
| Qwen3.5-35B | steered | 57 | 48 | 57 | 48 |
<!-- END GENERATED: IPC26-NOT-DELIVERED-BY-SET -->

<!-- BEGIN GENERATED: HOSTED-CAPITAL-PLANS-BOUND (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_capital_plans_bound.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered; nothing is graded again. Plan generation in the two domains that declare names with capital letters (`satellite`, `pogo_stick`; 30 of the 300 trials of an arm). "Wrong, and the plan writes a capital": an upper bound on the answers that the validator's capital-letter fault (release 0.1.5) can have graded wrong; such a plan can be wrong for another reason too. Tool calls are not looked at. Each model is its own corpus.*

#### Hosted runs: plan generation in the two domains with capital letters in their names (trials)

| model | arm | trials in the two domains | wrong | wrong, and the plan writes a capital |
|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 30 | 0 | 0 |
| GPT 6.2 Sol | tools | 30 | 0 | 0 |
| Gemini 3.1 Pro | no tools | 30 | 0 | 0 |
| Gemini 3.1 Pro | tools | 30 | 0 | 0 |
| Claude Haiku 5.5 | no tools | 30 | 0 | 0 |
| Claude Haiku 5.5 | tools | 30 | 1 | 0 |
| Claude Sonnet 5.5 | no tools | 30 | 0 | 0 |
| Claude Sonnet 5.5 | tools | 30 | 0 | 0 |
| Qwen3.6-35B | no tools | 30 | 5 | 5 |
| Qwen3.6-35B | tools | 30 | 5 | 3 |
| Qwen3.5-35B | no tools | 30 | 4 | 4 |
| Qwen3.5-35B | tools | 30 | 9 | 6 |
| Qwen3.5-122B | no tools | 30 | 2 | 2 |
| Qwen3.5-122B | tools | 30 | 0 | 0 |
| Qwen3.5-397B | no tools | 30 | 0 | 0 |
| Qwen3.5-397B | tools | 30 | 0 | 0 |
| Qwen3.6-27B | no tools | 30 | 1 | 1 |
| Qwen3.6-27B | tools | 30 | 0 | 0 |
| Nemotron-3-Nano-30B | no tools | 30 | 30 | 18 |
| Nemotron-3-Nano-30B | tools | 30 | 24 | 0 |
<!-- END GENERATED: HOSTED-CAPITAL-PLANS-BOUND -->

<!-- BEGIN GENERATED: HOSTED-VERDICTS-VS-VAL (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_verdicts_vs_val.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered; no grade is changed. The grades are the registered ones and every cell's counts equal the frozen outputs. VAL's verdict on each file is that of the cross-check of 2026-10-27. "VAL agrees": VAL judges the file as the answer key does. Per arm, on invalid items: validate_domain: 30 trials on invalid files that VAL rejects too, 30 on invalid files that VAL accepts, 0 on files VAL cannot read; validate_problem: 162 trials on invalid files that VAL rejects too, 132 on invalid files that VAL accepts, 6 on files VAL cannot read. Intervals: 95% domain-cluster bootstrap. The difference on a subset is not a registered contrast and no test is run on it. Each model is its own corpus.*

#### Hosted runs: wrong answers without tools on domain and problem checking, by what VAL says of the file (trials)

| model | task | wrong on valid files | wrong on invalid files that VAL rejects too | wrong on invalid files that VAL accepts | wrong on invalid files VAL cannot read |
|---|---|---|---|---|---|
| GPT 6.2 Sol | validate_domain | 81 | 0 | 4 | 0 |
| GPT 6.2 Sol | validate_problem | 64 | 0 | 4 | 0 |
| Gemini 3.1 Pro | validate_domain | 26 | 0 | 0 | 0 |
| Gemini 3.1 Pro | validate_problem | 7 | 0 | 3 | 0 |
| Claude Haiku 5.5 | validate_domain | 31 | 0 | 7 | 0 |
| Claude Haiku 5.5 | validate_problem | 16 | 0 | 24 | 0 |
| Claude Sonnet 5.5 | validate_domain | 1 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | validate_problem | 0 | 0 | 11 | 1 |
| Qwen3.6-35B | validate_domain | 62 | 2 | 17 | 0 |
| Qwen3.6-35B | validate_problem | 32 | 14 | 117 | 0 |
| Qwen3.6-27B | validate_domain | 200 | 4 | 4 | 0 |
| Qwen3.6-27B | validate_problem | 21 | 4 | 90 | 3 |
| Qwen3.5-35B | validate_domain | 67 | 5 | 16 | 0 |
| Qwen3.5-35B | validate_problem | 32 | 6 | 121 | 0 |
| Qwen3.5-122B | validate_domain | 212 | 0 | 11 | 0 |
| Qwen3.5-122B | validate_problem | 87 | 13 | 100 | 2 |
| Qwen3.5-397B | validate_domain | 138 | 2 | 14 | 0 |
| Qwen3.5-397B | validate_problem | 65 | 7 | 102 | 0 |
| Nemotron-3-Nano-30B | validate_domain | 137 | 12 | 15 | 0 |
| Nemotron-3-Nano-30B | validate_problem | 81 | 20 | 106 | 3 |

#### Hosted runs: tools minus no tools on all trials and on the trials where VAL agrees with the answer key (points)

| model | task | pairs | difference, all trials (registered) | pairs where VAL agrees | difference where VAL agrees |
|---|---|---|---|---|---|
| GPT 6.2 Sol | validate_domain | 360 | +22.8 [+7.8, +39.7] | 330 | +23.6 [+7.1, +43.5] |
| GPT 6.2 Sol | validate_problem | 600 | +11.2 [+4.2, +19.3] | 462 | +13.9 [+4.6, +24.2] |
| Gemini 3.1 Pro | validate_domain | 360 | +7.2 [+0.6, +15.3] | 330 | +7.9 [+0.6, +17.0] |
| Gemini 3.1 Pro | validate_problem | 600 | +1.5 [+0.0, +4.0] | 462 | +1.5 [+0.0, +4.6] |
| Claude Haiku 5.5 | validate_domain | 360 | +10.6 [+3.1, +20.6] | 330 | +9.4 [+2.1, +20.3] |
| Claude Haiku 5.5 | validate_problem | 600 | +5.8 [+3.5, +8.5] | 462 | +3.5 [+0.7, +6.9] |
| Claude Sonnet 5.5 | validate_domain | 360 | +0.3 [+0.0, +0.8] | 330 | +0.3 [+0.0, +0.9] |
| Claude Sonnet 5.5 | validate_problem | 600 | +1.5 [+0.2, +2.8] | 462 | +0.0 [+0.0, +0.0] |
| Qwen3.6-35B | validate_domain | 360 | +21.4 [+13.3, +30.0] | 330 | +18.8 [+9.8, +29.0] |
| Qwen3.6-35B | validate_problem | 600 | +22.0 [+18.5, +25.7] | 462 | +8.7 [+4.2, +13.9] |
| Qwen3.6-27B | validate_domain | 360 | +57.8 [+43.6, +70.8] | 330 | +61.8 [+45.5, +77.2] |
| Qwen3.6-27B | validate_problem | 600 | +18.5 [+14.7, +22.7] | 462 | +5.4 [+2.0, +9.4] |
| Qwen3.5-35B | validate_domain | 360 | +20.8 [+11.1, +31.1] | 330 | +19.7 [+9.3, +31.2] |
| Qwen3.5-35B | validate_problem | 600 | +21.8 [+18.8, +25.2] | 462 | +7.6 [+3.2, +12.8] |
| Qwen3.5-122B | validate_domain | 360 | +61.7 [+47.2, +74.7] | 330 | +64.2 [+48.0, +79.4] |
| Qwen3.5-122B | validate_problem | 600 | +30.0 [+22.5, +37.5] | 462 | +21.6 [+11.8, +31.8] |
| Qwen3.5-397B | validate_domain | 360 | +42.8 [+28.3, +57.5] | 330 | +42.4 [+25.5, +59.6] |
| Qwen3.5-397B | validate_problem | 600 | +26.3 [+21.7, +31.2] | 462 | +15.4 [+7.0, +24.6] |
| Nemotron-3-Nano-30B | validate_domain | 360 | +24.7 [+7.5, +40.6] | 330 | +27.6 [+7.4, +46.5] |
| Nemotron-3-Nano-30B | validate_problem | 600 | -11.0 [-21.2, -1.2] | 462 | -19.0 [-31.4, -7.0] |
<!-- END GENERATED: HOSTED-VERDICTS-VS-VAL -->

<!-- BEGIN GENERATED: HOSTED-REPEATED-REQUESTS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_repeated_requests.py`. Post hoc and descriptive (Omer, 2026-12-14); not registered; nothing is graded again. The grades are the registered ones. A group is a set of trials of one arm whose first request is the same, byte for byte; each trial of a group was sent and answered separately. Per arm: 300 groups on plan validation (the valid plan of a problem shown five times; 297 groups of five trials and 3 of four) and 60 on domain checking (the valid domain shown with each of its five problems). "Split": groups whose trials are not all graded the same. "Runs": the copies read as five runs (plan validation: the trials labelled v1 to v5, 300 each; domain checking: the valid-domain trials of p01 to p05, 60 each), with the lowest and the highest share of right answers among the five and their difference in points. Valid items of two tasks only: plan generation, problem checking and plan simulation repeat no request. In the arm with tools a group starts from the same request and the later requests depend on the model. Each model is its own corpus.*

#### Hosted runs: identical requests inside an arm and the spread of their grades

| model | arm | task | groups | split | trials in the groups | lowest run (%) | highest run (%) | range over the five runs (points) |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | validate_plan | 300 | 12 | 1,497 | 97.7 | 97.7 | 0.0 |
| GPT 6.2 Sol | no tools | validate_domain | 60 | 2 | 300 | 71.7 | 75.0 | 3.3 |
| GPT 6.2 Sol | tools | validate_plan | 300 | 12 | 1,497 | 97.0 | 98.0 | 1.0 |
| GPT 6.2 Sol | tools | validate_domain | 60 | 1 | 300 | 98.3 | 100.0 | 1.7 |
| Gemini 3.1 Pro | no tools | validate_plan | 300 | 7 | 1,497 | 98.7 | 99.7 | 1.0 |
| Gemini 3.1 Pro | no tools | validate_domain | 60 | 9 | 300 | 90.0 | 91.7 | 1.7 |
| Gemini 3.1 Pro | tools | validate_plan | 300 | 4 | 1,497 | 98.7 | 99.7 | 1.0 |
| Gemini 3.1 Pro | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Claude Haiku 5.5 | no tools | validate_plan | 300 | 13 | 1,497 | 96.3 | 97.3 | 1.0 |
| Claude Haiku 5.5 | no tools | validate_domain | 60 | 11 | 300 | 85.0 | 91.7 | 6.7 |
| Claude Haiku 5.5 | tools | validate_plan | 300 | 16 | 1,497 | 95.3 | 96.7 | 1.3 |
| Claude Haiku 5.5 | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Claude Sonnet 5.5 | no tools | validate_plan | 300 | 2 | 1,497 | 99.3 | 100.0 | 0.7 |
| Claude Sonnet 5.5 | no tools | validate_domain | 60 | 1 | 300 | 98.3 | 100.0 | 1.7 |
| Claude Sonnet 5.5 | tools | validate_plan | 300 | 12 | 1,497 | 97.7 | 100.0 | 2.3 |
| Claude Sonnet 5.5 | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Qwen3.6-35B | no tools | validate_plan | 300 | 50 | 1,497 | 87.7 | 91.0 | 3.3 |
| Qwen3.6-35B | no tools | validate_domain | 60 | 27 | 300 | 73.3 | 85.0 | 11.7 |
| Qwen3.6-35B | tools | validate_plan | 300 | 29 | 1,497 | 95.3 | 98.3 | 3.0 |
| Qwen3.6-35B | tools | validate_domain | 60 | 2 | 300 | 96.7 | 100.0 | 3.3 |
| Qwen3.5-35B | no tools | validate_plan | 300 | 44 | 1,497 | 87.0 | 90.7 | 3.7 |
| Qwen3.5-35B | no tools | validate_domain | 60 | 26 | 300 | 75.0 | 81.7 | 6.7 |
| Qwen3.5-35B | tools | validate_plan | 300 | 16 | 1,497 | 97.0 | 98.7 | 1.7 |
| Qwen3.5-35B | tools | validate_domain | 60 | 2 | 300 | 96.7 | 100.0 | 3.3 |
| Qwen3.5-122B | no tools | validate_plan | 300 | 53 | 1,497 | 88.3 | 91.3 | 3.0 |
| Qwen3.5-122B | no tools | validate_domain | 60 | 8 | 300 | 25.0 | 31.7 | 6.7 |
| Qwen3.5-122B | tools | validate_plan | 300 | 3 | 1,497 | 99.3 | 100.0 | 0.7 |
| Qwen3.5-122B | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Qwen3.5-397B | no tools | validate_plan | 300 | 32 | 1,497 | 92.0 | 93.0 | 1.0 |
| Qwen3.5-397B | no tools | validate_domain | 60 | 14 | 300 | 53.3 | 55.0 | 1.7 |
| Qwen3.5-397B | tools | validate_plan | 300 | 14 | 1,497 | 98.0 | 99.0 | 1.0 |
| Qwen3.5-397B | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Qwen3.6-27B | no tools | validate_plan | 300 | 17 | 1,497 | 93.3 | 94.3 | 1.0 |
| Qwen3.6-27B | no tools | validate_domain | 60 | 9 | 300 | 31.7 | 35.0 | 3.3 |
| Qwen3.6-27B | tools | validate_plan | 300 | 4 | 1,497 | 97.7 | 98.3 | 0.7 |
| Qwen3.6-27B | tools | validate_domain | 60 | 0 | 300 | 100.0 | 100.0 | 0.0 |
| Nemotron-3-Nano-30B | no tools | validate_plan | 300 | 9 | 1,497 | 16.0 | 17.0 | 1.0 |
| Nemotron-3-Nano-30B | no tools | validate_domain | 60 | 2 | 300 | 53.3 | 55.0 | 1.7 |
| Nemotron-3-Nano-30B | tools | validate_plan | 300 | 76 | 1,497 | 37.3 | 42.3 | 5.0 |
| Nemotron-3-Nano-30B | tools | validate_domain | 60 | 10 | 300 | 78.3 | 86.7 | 8.3 |
<!-- END GENERATED: HOSTED-REPEATED-REQUESTS -->

<!-- BEGIN GENERATED: HOSTED-SIMULATE-CAP-REACH (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_simulate_cap_reach.py`. Post hoc and descriptive (Omer, 2026-12-13); not registered; no grade is changed. Stored answers of the hosted runs on simulate, per problem (ten models, two arms, three versions of the prompt). "Within the cap": at least one answer is right under the registered grade. "Only over": none is right, and at least one answer of a frontier model is the exact trace and over the cap on the visible answer. "Neither": no stored answer is the exact trace. A lower bound on what is possible under the rule on length; no tokenizer is assumed.*

#### Hosted simulate: problems by whether a stored answer reaches the exact trace within the cap

| group | problems (of 100) | of them numeric | states in the trace, smallest to largest |
|---|---|---|---|
| within the cap | 79 | 38 | 3 to 83 |
| only over | 15 | 9 | 17 to 87 |
| neither | 6 | 3 | 28 to 112 |

#### Hosted simulate: the problems with no right answer in any stored trial

| problem | states in the trace | numeric fluents | answers | exact trace over the cap |
|---|---|---|---|---|
| barman/p03 | 35 | no | 60 | 16 |
| barman/p04 | 60 | no | 60 | 7 |
| barman/p05 | 66 | no | 60 | 7 |
| counters/p01 | 74 | yes | 60 | 12 |
| delivery/p03 | 31 | yes | 60 | 14 |
| delivery/p04 | 46 | yes | 60 | 5 |
| delivery/p05 | 47 | yes | 60 | 6 |
| depot/p04 | 32 | yes | 60 | 13 |
| drone/p03 | 40 | yes | 60 | 7 |
| farmland/p01 | 17 | yes | 60 | 16 |
| gardening/p03 | 87 | yes | 60 | 10 |
| pogo_stick/p02 | 24 | yes | 60 | 21 |
| rovers/p02 | 21 | no | 60 | 24 |
| tpp/p03 | 29 | no | 60 | 15 |
| tpp/p04 | 31 | no | 60 | 12 |
| depot/p01 | 112 | yes | 60 | 0 |
| drone/p04 | 65 | yes | 60 | 0 |
| drone/p05 | 111 | yes | 60 | 0 |
| rovers/p04 | 28 | no | 60 | 0 |
| rovers/p05 | 35 | no | 60 | 0 |
| tpp/p05 | 37 | no | 60 | 0 |
<!-- END GENERATED: HOSTED-SIMULATE-CAP-REACH -->

## Hosted runs, RQ2: the classes of tool choice, by what was called and by grade — ten models (added 2026-12-13; post hoc, descriptive, not registered; in tex with the RQ2 paragraphs, branch `paper/rq2-approved`)

Asked after a review of the RQ2 paragraphs (2026-12-13). The classes are the frozen ones
("Hosted runs: RQ2, which tool was called" and "Tool choice and use of the tool's result"
above); this block adds what the trials of each class called and how their final answers
were graded. Inputs: the tool-arm `trials.jsonl` of each run, the frozen outputs
`results/hosted-logs/analysis_2026-12-02_frontier4/hosted_runs.json`,
`analysis_2026-12-04_runB/hosted_runs.json` and `analysis_2026-12-05_open_6/hosted_open_runs.json`,
and the per-trial grades exported from the frozen code
(`results/hosted-logs/token_consumption_2026-12-04/frozen_grades_AtoF.json` and
`token_consumption_2026-12-05/frozen_grades_open*.json`). Output kept in
`results/hosted-logs/rq2_review_checks_2026-12-13/` (local, git-ignored).

Reading aids, each read from the two tables below (the paper's RQ2 paragraphs quote them;
the nine models of the prose are the four frontier models and the five Qwen models):

- **Share that called the task's tool, among the trials with a call, on solve:** GPT 293
  of 300 (97.7%), Gemini 269 of 281 (95.7%), Haiku 231 of 278 (83.1%), Sonnet 286 of 291
  (98.3%); Qwen3.6-35B 232 of 260 (89.2%), Qwen3.5-35B 216 of 250 (86.4%), Qwen3.5-122B 281,
  Qwen3.5-397B 284 and Qwen3.6-27B 281 of 300 (93.7%, 94.7%, 93.7%). On the other four
  tasks every trial with a call called the task's tool, except one validate_plan trial each
  of Qwen3.6-35B (2,649 of 2,650) and Qwen3.5-35B (2,636 of 2,637).
- **The misses on solve are of two kinds.** The numeric planner called on a classical
  domain: GPT 7, Gemini 12, Haiku 10, Sonnet 1, Qwen3.6-27B 19, Qwen3.5-122B 19,
  Qwen3.5-397B 16 trials. Added to the trials that called the right planner these give the
  "tool right" counts of the frozen RQ3 tables exactly (300, 281, 241, 287, 300, 300, 300),
  which is why "tool right" exceeds "called" on solve for these seven models. No planner
  called (only `validate_plan` or `save_plan`): Haiku 37 of 47, Sonnet 4 of 5, Qwen3.6-35B
  28 of 28, Qwen3.5-35B 34 of 34.
- **Trials with no call, right answers:** Gemini validate_plan 449 of 450; solve Gemini 19
  of 19, Haiku 21 of 22, Sonnet 9 of 9. Qwen3.6-35B and Qwen3.5-35B: validate_plan 337 of
  350 and 347 of 363; solve 13 of 40 and 13 of 50, beside 195 of 232 and 193 of 216 of the
  trials that called the right planner (right only plus right + other).
- **The right tool with another tool, frontier models outside solve:** Haiku
  validate_problem 186 (all `validate_domain`) and validate_plan 127 (`get_state_transition`
  in 120); Sonnet validate_plan 30 (`get_state_transition` in 28); every other cell 0 to 4.
- **The right planner with another tool, solve:** GPT 26, Gemini 11, Haiku 17, Sonnet 36
  (`validate_plan` among the others in 16, 9, 13, 33); the Qwen models 160, 135, 245, 232,
  200 (`validate_plan` in 141, 116, 242, 229, 200; `validate_domain` and `validate_problem`
  each in 204 for Qwen3.5-122B and in 162 for Qwen3.5-397B).
- **Solve, wrong final answers of the Qwen models, right + other beside right only:**
  Qwen3.6-35B 28 of 160 beside 9 of 72; Qwen3.5-35B 22 of 135 beside 1 of 81; Qwen3.5-122B
  28 of 245 beside 0 of 36; Qwen3.5-397B 15 of 232 beside 0 of 52; Qwen3.6-27B 16 of 200
  beside 0 of 81. Stopped for length among the wrong of right + other: 22, 15, 28, 15, 9.
- **Do NOT** read a difference between two classes as the effect of the extra call: the
  trials of a class are not a random set. Do NOT pool or rank the models. Do NOT fold
  Nemotron-3-Nano-30B into a figure quoted for the Qwen models.

<!-- BEGIN GENERATED: HOSTED-RQ2-CLASSES (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/hosted_rq2_classes.py`. Post hoc and descriptive (2026-12-13); not registered. The classes are those of `rq23_metrics.py`; the class counts and the tool-arm right counts of every cell of the frozen outputs are reproduced, or the script halts. "Right" is the registered grade, per trial, as exported from the frozen code. Each model is its own corpus: never pooled or ranked. The trials of a class are not a random set, so a difference between two classes of one model is a description.*

#### Hosted runs, RQ2: the final answer by class of tool choice (tool arm)

| model | task | class | trials | right with tools | wrong | of the wrong, stopped for length | right on the same trials without tools |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | solve | right only | 267 | 266 | 1 | 0 | 266 |
| GPT 6.2 Sol | solve | right + other | 26 | 25 | 1 | 0 | 26 |
| GPT 6.2 Sol | solve | other only | 7 | 7 | 0 | 0 | 7 |
| GPT 6.2 Sol | validate_domain | right only | 359 | 356 | 3 | 0 | 274 |
| GPT 6.2 Sol | validate_domain | right + other | 1 | 1 | 0 | 0 | 1 |
| GPT 6.2 Sol | validate_problem | right only | 599 | 598 | 1 | 0 | 531 |
| GPT 6.2 Sol | validate_problem | right + other | 1 | 1 | 0 | 0 | 1 |
| GPT 6.2 Sol | validate_plan | right only | 3000 | 2957 | 43 | 0 | 2953 |
| GPT 6.2 Sol | simulate | right only | 300 | 198 | 102 | 0 | 211 |
| Gemini 3.1 Pro | solve | no call | 19 | 19 | 0 | 0 | 19 |
| Gemini 3.1 Pro | solve | right only | 258 | 257 | 1 | 0 | 257 |
| Gemini 3.1 Pro | solve | right + other | 11 | 11 | 0 | 0 | 11 |
| Gemini 3.1 Pro | solve | other only | 12 | 12 | 0 | 0 | 12 |
| Gemini 3.1 Pro | validate_domain | right only | 360 | 360 | 0 | 0 | 334 |
| Gemini 3.1 Pro | validate_problem | right only | 598 | 598 | 0 | 0 | 588 |
| Gemini 3.1 Pro | validate_problem | right + other | 2 | 1 | 1 | 0 | 2 |
| Gemini 3.1 Pro | validate_plan | no call | 450 | 449 | 1 | 0 | 449 |
| Gemini 3.1 Pro | validate_plan | right only | 2550 | 2533 | 17 | 0 | 2537 |
| Gemini 3.1 Pro | simulate | no call | 4 | 3 | 1 | 0 | 3 |
| Gemini 3.1 Pro | simulate | right only | 295 | 212 | 83 | 26 | 191 |
| Gemini 3.1 Pro | simulate | right + other | 1 | 1 | 0 | 0 | 0 |
| Claude Haiku 5.5 | solve | no call | 22 | 21 | 1 | 0 | 22 |
| Claude Haiku 5.5 | solve | right only | 214 | 204 | 10 | 0 | 209 |
| Claude Haiku 5.5 | solve | right + other | 17 | 14 | 3 | 0 | 16 |
| Claude Haiku 5.5 | solve | other only | 47 | 45 | 2 | 0 | 47 |
| Claude Haiku 5.5 | validate_domain | right only | 360 | 360 | 0 | 0 | 322 |
| Claude Haiku 5.5 | validate_problem | right only | 414 | 411 | 3 | 0 | 393 |
| Claude Haiku 5.5 | validate_problem | right + other | 186 | 184 | 2 | 0 | 167 |
| Claude Haiku 5.5 | validate_plan | no call | 4 | 4 | 0 | 0 | 4 |
| Claude Haiku 5.5 | validate_plan | right only | 2869 | 2823 | 46 | 0 | 2801 |
| Claude Haiku 5.5 | validate_plan | right + other | 127 | 96 | 31 | 0 | 108 |
| Claude Haiku 5.5 | simulate | right only | 296 | 143 | 153 | 22 | 142 |
| Claude Haiku 5.5 | simulate | right + other | 4 | 1 | 3 | 1 | 2 |
| Claude Sonnet 5.5 | solve | no call | 9 | 9 | 0 | 0 | 9 |
| Claude Sonnet 5.5 | solve | right only | 250 | 246 | 4 | 0 | 248 |
| Claude Sonnet 5.5 | solve | right + other | 36 | 35 | 1 | 0 | 36 |
| Claude Sonnet 5.5 | solve | other only | 5 | 5 | 0 | 0 | 5 |
| Claude Sonnet 5.5 | validate_domain | right only | 359 | 359 | 0 | 0 | 358 |
| Claude Sonnet 5.5 | validate_domain | right + other | 1 | 1 | 0 | 0 | 1 |
| Claude Sonnet 5.5 | validate_problem | right only | 600 | 597 | 3 | 0 | 588 |
| Claude Sonnet 5.5 | validate_plan | no call | 23 | 23 | 0 | 0 | 23 |
| Claude Sonnet 5.5 | validate_plan | right only | 2947 | 2936 | 11 | 0 | 2924 |
| Claude Sonnet 5.5 | validate_plan | right + other | 30 | 17 | 13 | 0 | 30 |
| Claude Sonnet 5.5 | simulate | right only | 300 | 148 | 152 | 24 | 170 |
| Qwen3.6-35B | solve | no call | 40 | 13 | 27 | 18 | 20 |
| Qwen3.6-35B | solve | right only | 72 | 63 | 9 | 0 | 53 |
| Qwen3.6-35B | solve | right + other | 160 | 132 | 28 | 22 | 112 |
| Qwen3.6-35B | solve | other only | 28 | 19 | 9 | 3 | 20 |
| Qwen3.6-35B | validate_domain | right only | 360 | 356 | 4 | 2 | 279 |
| Qwen3.6-35B | validate_problem | no call | 30 | 26 | 4 | 0 | 28 |
| Qwen3.6-35B | validate_problem | right only | 549 | 527 | 22 | 8 | 404 |
| Qwen3.6-35B | validate_problem | right + other | 21 | 16 | 5 | 3 | 5 |
| Qwen3.6-35B | validate_plan | no call | 350 | 337 | 13 | 0 | 328 |
| Qwen3.6-35B | validate_plan | right only | 2631 | 2595 | 36 | 1 | 2354 |
| Qwen3.6-35B | validate_plan | right + other | 18 | 11 | 7 | 3 | 18 |
| Qwen3.6-35B | validate_plan | other only | 1 | 0 | 1 | 1 | 1 |
| Qwen3.6-35B | simulate | no call | 26 | 13 | 13 | 5 | 12 |
| Qwen3.6-35B | simulate | right only | 258 | 60 | 198 | 147 | 90 |
| Qwen3.6-35B | simulate | right + other | 16 | 0 | 16 | 12 | 2 |
| Qwen3.5-35B | solve | no call | 50 | 13 | 37 | 21 | 23 |
| Qwen3.5-35B | solve | right only | 81 | 80 | 1 | 1 | 61 |
| Qwen3.5-35B | solve | right + other | 135 | 113 | 22 | 15 | 99 |
| Qwen3.5-35B | solve | other only | 34 | 17 | 17 | 1 | 26 |
| Qwen3.5-35B | validate_domain | right only | 360 | 347 | 13 | 3 | 272 |
| Qwen3.5-35B | validate_problem | no call | 21 | 19 | 2 | 0 | 20 |
| Qwen3.5-35B | validate_problem | right only | 559 | 540 | 19 | 8 | 420 |
| Qwen3.5-35B | validate_problem | right + other | 20 | 13 | 7 | 3 | 1 |
| Qwen3.5-35B | validate_plan | no call | 363 | 347 | 16 | 1 | 338 |
| Qwen3.5-35B | validate_plan | right only | 2617 | 2587 | 30 | 2 | 2345 |
| Qwen3.5-35B | validate_plan | right + other | 19 | 17 | 2 | 0 | 16 |
| Qwen3.5-35B | validate_plan | other only | 1 | 0 | 1 | 1 | 1 |
| Qwen3.5-35B | simulate | no call | 25 | 13 | 12 | 5 | 11 |
| Qwen3.5-35B | simulate | right only | 255 | 58 | 197 | 140 | 91 |
| Qwen3.5-35B | simulate | right + other | 20 | 1 | 19 | 12 | 5 |
| Qwen3.5-122B | solve | right only | 36 | 36 | 0 | 0 | 26 |
| Qwen3.5-122B | solve | right + other | 245 | 217 | 28 | 28 | 179 |
| Qwen3.5-122B | solve | other only | 19 | 12 | 7 | 5 | 10 |
| Qwen3.5-122B | validate_domain | right only | 360 | 359 | 1 | 1 | 137 |
| Qwen3.5-122B | validate_problem | right only | 598 | 576 | 22 | 1 | 397 |
| Qwen3.5-122B | validate_problem | right + other | 2 | 2 | 0 | 0 | 1 |
| Qwen3.5-122B | validate_plan | right only | 3000 | 2989 | 11 | 0 | 2751 |
| Qwen3.5-122B | simulate | right only | 298 | 76 | 222 | 167 | 96 |
| Qwen3.5-122B | simulate | right + other | 2 | 1 | 1 | 1 | 1 |
| Qwen3.5-397B | solve | right only | 52 | 52 | 0 | 0 | 49 |
| Qwen3.5-397B | solve | right + other | 232 | 217 | 15 | 15 | 197 |
| Qwen3.5-397B | solve | other only | 16 | 11 | 5 | 5 | 13 |
| Qwen3.5-397B | validate_domain | right only | 360 | 360 | 0 | 0 | 206 |
| Qwen3.5-397B | validate_problem | right only | 584 | 571 | 13 | 6 | 423 |
| Qwen3.5-397B | validate_problem | right + other | 16 | 13 | 3 | 3 | 3 |
| Qwen3.5-397B | validate_plan | right only | 2967 | 2950 | 17 | 0 | 2788 |
| Qwen3.5-397B | validate_plan | right + other | 33 | 25 | 8 | 5 | 31 |
| Qwen3.5-397B | simulate | no call | 2 | 0 | 2 | 2 | 0 |
| Qwen3.5-397B | simulate | right only | 298 | 106 | 192 | 167 | 105 |
| Qwen3.6-27B | solve | right only | 81 | 81 | 0 | 0 | 64 |
| Qwen3.6-27B | solve | right + other | 200 | 184 | 16 | 9 | 164 |
| Qwen3.6-27B | solve | other only | 19 | 13 | 6 | 6 | 11 |
| Qwen3.6-27B | validate_domain | right only | 360 | 360 | 0 | 0 | 152 |
| Qwen3.6-27B | validate_problem | right only | 600 | 593 | 7 | 0 | 482 |
| Qwen3.6-27B | validate_plan | right only | 2999 | 2969 | 30 | 0 | 2844 |
| Qwen3.6-27B | validate_plan | right + other | 1 | 0 | 1 | 0 | 1 |
| Qwen3.6-27B | simulate | right only | 299 | 126 | 173 | 169 | 122 |
| Qwen3.6-27B | simulate | right + other | 1 | 0 | 1 | 1 | 0 |
| Nemotron-3-Nano-30B | solve | right only | 25 | 5 | 20 | 0 | 1 |
| Nemotron-3-Nano-30B | solve | right + other | 153 | 63 | 90 | 20 | 0 |
| Nemotron-3-Nano-30B | solve | other only | 122 | 0 | 122 | 5 | 0 |
| Nemotron-3-Nano-30B | validate_domain | right only | 360 | 285 | 75 | 0 | 196 |
| Nemotron-3-Nano-30B | validate_problem | right only | 327 | 268 | 59 | 4 | 227 |
| Nemotron-3-Nano-30B | validate_problem | right + other | 240 | 54 | 186 | 6 | 147 |
| Nemotron-3-Nano-30B | validate_problem | other only | 33 | 2 | 31 | 3 | 16 |
| Nemotron-3-Nano-30B | validate_plan | right only | 1755 | 1127 | 628 | 80 | 939 |
| Nemotron-3-Nano-30B | validate_plan | right + other | 1244 | 105 | 1139 | 94 | 653 |
| Nemotron-3-Nano-30B | validate_plan | other only | 1 | 0 | 1 | 0 | 1 |
| Nemotron-3-Nano-30B | simulate | right only | 91 | 1 | 90 | 37 | 1 |
| Nemotron-3-Nano-30B | simulate | right + other | 184 | 0 | 184 | 25 | 5 |
| Nemotron-3-Nano-30B | simulate | other only | 25 | 0 | 25 | 1 | 1 |

#### Hosted runs, RQ2: the other tools that were called

For "right + other": the trials that called each other tool beside the task's tool (a trial with two other tools counts under both). For "other only": the trials by the set of tools they called. On solve the task's tool is the planner that fits the domain, so `numeric_planner` in a row of solve is the numeric planner called on a classical domain.

| model | task | class | trials | tools |
|---|---|---|---|---|
| GPT 6.2 Sol | solve | right + other | 26 | `validate_plan` 16; `numeric_planner` 8; `classic_planner` 4 |
| GPT 6.2 Sol | solve | other only | 7 | `numeric_planner` 7 |
| GPT 6.2 Sol | validate_domain | right + other | 1 | `numeric_planner` 1 |
| GPT 6.2 Sol | validate_problem | right + other | 1 | `get_state_transition` 1 |
| Gemini 3.1 Pro | solve | right + other | 11 | `validate_plan` 9; `numeric_planner` 2 |
| Gemini 3.1 Pro | solve | other only | 12 | `numeric_planner` 11; `numeric_planner + validate_plan` 1 |
| Gemini 3.1 Pro | validate_problem | right + other | 2 | `validate_domain` 1; `numeric_planner` 1 |
| Gemini 3.1 Pro | simulate | right + other | 1 | `validate_plan` 1 |
| Claude Haiku 5.5 | solve | right + other | 17 | `validate_plan` 13; `classic_planner` 3; `validate_domain` 1; `get_state_transition` 1; `numeric_planner` 1 |
| Claude Haiku 5.5 | solve | other only | 47 | `validate_plan` 37; `numeric_planner` 6; `numeric_planner + validate_plan` 4 |
| Claude Haiku 5.5 | validate_problem | right + other | 186 | `validate_domain` 186 |
| Claude Haiku 5.5 | validate_plan | right + other | 127 | `get_state_transition` 120; `validate_problem` 4; `validate_domain` 2; `numeric_planner` 1 |
| Claude Haiku 5.5 | simulate | right + other | 4 | `validate_domain` 2; `classic_planner` 1; `numeric_planner` 1; `validate_problem` 1 |
| Claude Sonnet 5.5 | solve | right + other | 36 | `validate_plan` 33; `classic_planner` 2; `numeric_planner` 1 |
| Claude Sonnet 5.5 | solve | other only | 5 | `validate_plan` 4; `numeric_planner` 1 |
| Claude Sonnet 5.5 | validate_domain | right + other | 1 | `numeric_planner` 1 |
| Claude Sonnet 5.5 | validate_plan | right + other | 30 | `get_state_transition` 28; `validate_domain` 2 |
| Qwen3.6-35B | solve | right + other | 160 | `validate_plan` 141; `classic_planner` 31; `save_plan` 29; `validate_domain` 22; `validate_problem` 21; `get_state_transition` 3 |
| Qwen3.6-35B | solve | other only | 28 | `validate_plan` 15; `save_plan` 13 |
| Qwen3.6-35B | validate_problem | right + other | 21 | `validate_domain` 21; `classic_planner` 1 |
| Qwen3.6-35B | validate_plan | right + other | 18 | `validate_problem` 16; `validate_domain` 14; `get_state_transition` 4; `numeric_planner` 1 |
| Qwen3.6-35B | validate_plan | other only | 1 | `get_state_transition` 1 |
| Qwen3.6-35B | simulate | right + other | 16 | `validate_problem` 14; `validate_domain` 13; `validate_plan` 4 |
| Qwen3.5-35B | solve | right + other | 135 | `validate_plan` 116; `save_plan` 29; `validate_domain` 25; `classic_planner` 25; `validate_problem` 24; `get_state_transition` 4 |
| Qwen3.5-35B | solve | other only | 34 | `save_plan` 21; `validate_plan` 9; `save_plan + validate_plan` 4 |
| Qwen3.5-35B | validate_problem | right + other | 20 | `validate_domain` 20; `numeric_planner` 1 |
| Qwen3.5-35B | validate_plan | right + other | 19 | `validate_domain` 19; `validate_problem` 18; `numeric_planner` 1; `get_state_transition` 1 |
| Qwen3.5-35B | validate_plan | other only | 1 | `get_state_transition` 1 |
| Qwen3.5-35B | simulate | right + other | 20 | `validate_problem` 18; `validate_domain` 16; `validate_plan` 5; `numeric_planner` 1 |
| Qwen3.5-122B | solve | right + other | 245 | `validate_plan` 242; `validate_domain` 204; `validate_problem` 204; `save_plan` 17; `get_state_transition` 3; `classic_planner` 3 |
| Qwen3.5-122B | solve | other only | 19 | `numeric_planner + validate_domain + validate_plan + validate_problem` 13; `numeric_planner + save_plan + validate_domain + validate_plan + validate_problem` 6 |
| Qwen3.5-122B | validate_problem | right + other | 2 | `validate_domain` 2 |
| Qwen3.5-122B | simulate | right + other | 2 | `validate_domain` 2; `validate_problem` 1 |
| Qwen3.5-397B | solve | right + other | 232 | `validate_plan` 229; `validate_domain` 162; `validate_problem` 162; `get_state_transition` 1; `classic_planner` 1 |
| Qwen3.5-397B | solve | other only | 16 | `numeric_planner + validate_domain + validate_plan + validate_problem` 7; `numeric_planner` 4; `numeric_planner + validate_plan` 4; `numeric_planner + validate_domain + validate_problem` 1 |
| Qwen3.5-397B | validate_problem | right + other | 16 | `validate_domain` 16 |
| Qwen3.5-397B | validate_plan | right + other | 33 | `validate_domain` 26; `get_state_transition` 8; `validate_problem` 5 |
| Qwen3.6-27B | solve | right + other | 200 | `validate_plan` 200; `validate_domain` 8; `validate_problem` 8 |
| Qwen3.6-27B | solve | other only | 19 | `numeric_planner + validate_plan` 17; `numeric_planner + validate_domain + validate_plan + validate_problem` 2 |
| Qwen3.6-27B | validate_plan | right + other | 1 | `get_state_transition` 1; `validate_domain` 1; `validate_problem` 1 |
| Qwen3.6-27B | simulate | right + other | 1 | `validate_plan` 1 |
| Nemotron-3-Nano-30B | solve | right + other | 153 | `save_plan` 124; `validate_domain` 117; `validate_plan` 111; `validate_problem` 99; `classic_planner` 78; `get_state_transition` 5 |
| Nemotron-3-Nano-30B | solve | other only | 122 | `validate_domain` 58; `validate_domain + validate_problem` 25; `classic_planner + validate_domain + validate_problem` 17; `classic_planner` 13; `save_plan + validate_domain + validate_plan + validate_problem` 3; `classic_planner + validate_domain` 2; `classic_planner + validate_domain + validate_plan + validate_problem` 2; `get_state_transition + numeric_planner + save_plan + validate_domain + validate_plan + validate_problem` 1; `classic_planner + save_plan + validate_domain + validate_problem` 1 |
| Nemotron-3-Nano-30B | validate_problem | right + other | 240 | `validate_domain` 240; `classic_planner` 28; `validate_plan` 17; `numeric_planner` 4; `save_plan` 4 |
| Nemotron-3-Nano-30B | validate_problem | other only | 33 | `validate_domain` 33 |
| Nemotron-3-Nano-30B | validate_plan | right + other | 1244 | `validate_domain` 1239; `validate_problem` 688; `save_plan` 11; `classic_planner` 7; `get_state_transition` 6; `numeric_planner` 1; `validate` 1 |
| Nemotron-3-Nano-30B | validate_plan | other only | 1 | `validate_domain + validate_problem` 1 |
| Nemotron-3-Nano-30B | simulate | right + other | 184 | `validate_domain` 163; `validate_problem` 67; `validate_plan` 32; `save_plan` 23; `classic_planner` 7; `numeric_planner` 1 |
| Nemotron-3-Nano-30B | simulate | other only | 25 | `classic_planner` 9; `validate_domain + validate_problem` 7; `classic_planner + validate_domain + validate_plan + validate_problem` 3; `classic_planner + validate_domain + validate_problem` 2; `validate_domain` 2; `validate_plan` 1; `validate_domain + validate_plan` 1 |
<!-- END GENERATED: HOSTED-RQ2-CLASSES -->

## IPC 2026 numeric track — solve, no tools against two tool arms, six models through the gateway (added 2026-12-12; registered; in no tex)

> **Mark added 2026-12-12 (nothing below is rewritten):** in tex on Omer's word ("lets add these to the paper"), branch `paper/ipc26-bullets`: a new section "A Second Benchmark: the IPC 2026 Numeric Track" (`sec:ipc26`) with outline bullets and Table `tab:ipc26`, and pointer bullets in the Introduction, Experimental Setup, RQ1, RQ3, Token Consumption, Discussion, Scope of the Claims and Conclusion. The table rows were generated from the first three tables of this block by a one-off script (percentages recomputed from the counts to one decimal; the differences, intervals and p-values are this block's digits). The sub-block of 2026-12-12 below is in the same bullets, each marked post hoc. The headings' "in no tex" is the state before this mark. No generator for the table is on `main`; the analysis code and the rows are still not on `main`.

Provenance: the frozen analysis `tools/reanalysis/ipc26_numeric.py` (fifth freeze, package hash `64e3cb13…75e7`; registration `ipc26_numeric_prereg.md` with Amendments 1 to 3; both on the local branch of the hosted runs, not on `main`), run once on the complete runs on 2026-12-12 at 06:24 UTC, exit 0, six models read. Readout: `results/ipc26-numeric-readout/final-six-models-20261212/readout.json` (local, git-ignored); the three tables below are generated from that file, not transcribed. Rows: `results/ipc26-numeric/<model>_<arm>/trials.jsonl`, 18 folders of 260 rows. Record: `paper_notes_discussions.md`, entries 2026-12-07 to 2026-12-12.

**Checked on 2026-12-12 before this block was written:** (1) the analysis was run a second time and gave the same readout, 0 of 2,834 values different; (2) an independent recount straight from the rows (own code for the counts, the paired interval, exact McNemar and Holm) gave every figure of the first two tables for all six models; (3) the load-check flag on Qwen3.5-35B and Qwen3.5-122B was audited (see below). Files: `results/ipc26-numeric-readout/recheck-20261212/` and `load-flag-audit-20261212/`.

Design: the numeric track of IPC 2026, 13 sets of 20 instances, 260 instances, task solve. Three arms on the same 260 instances: no tools; tools with the bare system text ("plain"); tools with the steered system text. Unit: the instance. Primary reading: delivered (the final answer holds a plan the validator accepts). Each model is its own corpus; nothing is pooled or ranked across models. The frontier models ran 2026-12-07 to 2026-12-09; the open models 2026-12-10 to 2026-12-12 at their registered single-task settings (thinking off, 16,384-token window, answer cap 8,192). Gemini 3.1 Pro was left out (Omer). The planner alone (ENHSP through `numeric_planner`, 120 s) solves 99 of 260.

### Delivered and tool grade, of 260 (count, percent, Wilson 95%)

| model | arm | delivered | tool grade |
|---|---|---|---|
| GPT 6.2 Sol | no tools | 238/260 (91.54%) [87.52, 94.35] | - |
| GPT 6.2 Sol | tools, plain | 238/260 (91.54%) [87.52, 94.35] | 4/260 (1.54%) [0.6, 3.89] |
| GPT 6.2 Sol | tools, steered | 242/260 (93.08%) [89.32, 95.58] | 95/260 (36.54%) [30.92, 42.55] |
| Claude Sonnet 5.5 | no tools | 175/260 (67.31%) [61.39, 72.72] | - |
| Claude Sonnet 5.5 | tools, plain | 159/260 (61.15%) [55.11, 66.87] | 85/260 (32.69%) [27.28, 38.61] |
| Claude Sonnet 5.5 | tools, steered | 167/260 (64.23%) [58.24, 69.81] | 102/260 (39.23%) [33.49, 45.28] |
| Claude Haiku 5.5 | no tools | 126/260 (48.46%) [42.45, 54.51] | - |
| Claude Haiku 5.5 | tools, plain | 108/260 (41.54%) [35.71, 47.61] | 79/260 (30.38%) [25.11, 36.23] |
| Claude Haiku 5.5 | tools, steered | 97/260 (37.31%) [31.65, 43.33] | 93/260 (35.77%) [30.19, 41.76] |
| Qwen3.5-397B | no tools | 14/260 (5.38%) [3.23, 8.83] | - |
| Qwen3.5-397B | tools, plain | 20/260 (7.69%) [5.03, 11.58] | 73/260 (28.08%) [22.96, 33.83] |
| Qwen3.5-397B | tools, steered | 25/260 (9.62%) [6.6, 13.81] | 72/260 (27.69%) [22.61, 33.43] |
| Qwen3.5-122B | no tools | 5/260 (1.92%) [0.82, 4.42] | - |
| Qwen3.5-122B | tools, plain | 45/260 (17.31%) [13.19, 22.37] | 81/260 (31.15%) [25.83, 37.02] |
| Qwen3.5-122B | tools, steered | 22/260 (8.46%) [5.65, 12.48] | 77/260 (29.62%) [24.4, 35.43] |
| Qwen3.5-35B | no tools | 19/260 (7.31%) [4.73, 11.13] | - |
| Qwen3.5-35B | tools, plain | 9/260 (3.46%) [1.83, 6.45] | 19/260 (7.31%) [4.73, 11.13] |
| Qwen3.5-35B | tools, steered | 11/260 (4.23%) [2.38, 7.42] | 57/260 (21.92%) [17.32, 27.34] |

### Difference to no tools on delivered (paired by instance; Wald 95%; exact McNemar; Holm over the two tests of a model)

| model | arm | difference, points | Wald 95% | arm only right | no tools only right | exact p | Holm p |
|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | tools, plain | +0.0 | [-3.37, +3.37] | 10 | 10 | 1 | 1 |
| GPT 6.2 Sol | tools, steered | +1.54 | [-1.65, +4.73] | 11 | 7 | 0.481 | 0.961 |
| Claude Sonnet 5.5 | tools, plain | -6.15 | [-12.6, +0.29] | 29 | 45 | 0.0805 | 0.161 |
| Claude Sonnet 5.5 | tools, steered | -3.08 | [-9.46, +3.31] | 32 | 40 | 0.41 | 0.41 |
| Claude Haiku 5.5 | tools, plain | -6.92 | [-13.17, -0.67] | 26 | 44 | 0.0414 | 0.0414 |
| Claude Haiku 5.5 | tools, steered | -11.15 | [-17.89, -4.42] | 27 | 56 | 0.00193 | 0.00386 |
| Qwen3.5-397B | tools, plain | +2.31 | [-1.67, +6.29] | 17 | 11 | 0.345 | 0.345 |
| Qwen3.5-397B | tools, steered | +4.23 | [+0.35, +8.11] | 19 | 8 | 0.0522 | 0.104 |
| Qwen3.5-122B | tools, plain | +15.38 | [+10.75, +20.02] | 42 | 2 | 1.13e-10 | 2.25e-10 |
| Qwen3.5-122B | tools, steered | +6.54 | [+3.18, +9.9] | 19 | 2 | 0.000221 | 0.000221 |
| Qwen3.5-35B | tools, plain | -3.85 | [-6.83, -0.87] | 3 | 13 | 0.0213 | 0.0425 |
| Qwen3.5-35B | tools, steered | -3.08 | [-6.9, +0.75] | 9 | 17 | 0.169 | 0.169 |

After Holm at 0.05: Claude Haiku 5.5 is lower with tools in both arms; Qwen3.5-122B is higher with tools in both arms; Qwen3.5-35B is lower with the plain text; the other seven comparisons do not separate. Steered against plain is not a registered test.

### Endings and use of the planner (descriptive)

| model | arm | ended with an answer | loop exhausted | no room | answer ended at the output cap | a planner returned a plan | valid tool plan not delivered | delivered without a valid tool plan |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 260 | 0 | 0 | 0 | - | - | - |
| GPT 6.2 Sol | tools, plain | 260 | 0 | 0 | 0 | 6 | 0 | 234 |
| GPT 6.2 Sol | tools, steered | 260 | 0 | 0 | 0 | 256 | 1 | 148 |
| Claude Sonnet 5.5 | no tools | 260 | 0 | 0 | 2 | - | - | - |
| Claude Sonnet 5.5 | tools, plain | 257 | 1 | 0 | 0 | 89 | 21 | 95 |
| Claude Sonnet 5.5 | tools, steered | 257 | 1 | 0 | 0 | 112 | 27 | 92 |
| Claude Haiku 5.5 | no tools | 260 | 0 | 0 | 15 | - | - | - |
| Claude Haiku 5.5 | tools, plain | 254 | 5 | 0 | 2 | 85 | 37 | 66 |
| Claude Haiku 5.5 | tools, steered | 252 | 6 | 0 | 0 | 103 | 45 | 49 |
| Qwen3.5-397B | no tools | 260 | 0 | 0 | 201 | - | - | - |
| Qwen3.5-397B | tools, plain | 204 | 0 | 56 | 184 | 74 | 54 | 1 |
| Qwen3.5-397B | tools, steered | 212 | 0 | 48 | 187 | 76 | 50 | 3 |
| Qwen3.5-122B | no tools | 260 | 0 | 0 | 232 | - | - | - |
| Qwen3.5-122B | tools, plain | 144 | 60 | 56 | 96 | 83 | 38 | 2 |
| Qwen3.5-122B | tools, steered | 116 | 73 | 71 | 95 | 79 | 56 | 1 |
| Qwen3.5-35B | no tools | 260 | 0 | 0 | 190 | - | - | - |
| Qwen3.5-35B | tools, plain | 159 | 60 | 41 | 126 | 23 | 15 | 5 |
| Qwen3.5-35B | tools, steered | 112 | 67 | 81 | 89 | 61 | 48 | 2 |

"No room" is the open models' ending when the 16,384-token window leaves no room for the next request (Amendment 3); it counts as wrong on delivered.

### To state wherever these figures are used

- **Set `2048`:** each of its 20 problem files begins with a comment that gives a solution sequence; no other set has such a line (all 260 files searched). Delivered without that set, of 240 (post hoc; no tools / plain / steered): GPT 6.2 Sol 218 / 221 / 225; Claude Sonnet 5.5 158 / 145 / 153; Claude Haiku 5.5 116 / 106 / 96. The three open models deliver 0 of 20 on `2048` in every arm, so their counts are the same of 240.
- **The open models were added after the frontier readout was seen** (Amendment 3, 2026-12-10; runner and analysis frozen before any row of theirs existed). Two interim looks at finished Qwen arms were taken on Omer's request on 2026-12-11, before the final run; no row changed after them except the one row filled on 2026-12-12 (Qwen3.5-35B, steered, `coins/pfile17`, abandoned after two gateway time-outs).
- **The open models' 16,384-token window limits what can be sent and delivered** (the no-room, loop-exhausted and cap columns above). Frontier and open models differ in window, cap and thinking, so the two groups are not compared.
- **Load-check flag, audited 2026-12-12:** the analysis flagged both tool arms of Qwen3.5-35B (16 of 36 plain; 23 of 79 steered) and Qwen3.5-122B (21 of 99; 18 of 94): trials that called `numeric_planner` on an instance the planner alone solves and got no plan (limit 5; "audit before use", not a void). Audit of the 78 trials: in 73 no complete call reached the planner (the request was cut at the window and the arguments arrived empty; the tool answered `missing_required_arg` in under a second; 66 of the 78 are on `2048`, whose files leave about 5,400 tokens for a call that must repeat about 20,000 characters); in 5 the planner ran on PDDL the model had changed. No call on unchanged files failed, none timed out for load, none was stopped for memory. The flag is therefore the models' calls under the window, not machine load or tooling, and the flagged arms' figures stand as what the registered setting produces. Not determined: whether the endpoint's parser or the model produced the empty arguments.
- **Memory cap (Amendment 2):** 8 GB on each tool-server and grading process. 14 tool calls were stopped in the frontier runs (13 on `petri-net`; 12 `validate_plan`, 2 `classic_planner`); none in the open models' runs.
- **GPT 6.2 Sol and the planner:** it called a planner in 17 trials with the plain text and 260 with the steered text, and its planner calls never carried the instance's own files (it rewrote the PDDL).
- **Not in the paper.** Whether any of this enters `paper/` is Omer's decision; the analysis code and the rows are not on `main`.

### Added 2026-12-12 — post hoc description: tokens, the planner-solved split, plan length (not registered; in no tex)

Provenance: `results/ipc26-numeric-readout/posthoc-20261212/posthoc.py` (local, git-ignored, as the audit scripts are), output `posthoc.md` beside it. It reads the frozen `readout.json` and the rows, grades nothing again, and halts unless its counts of tool grade and of "valid tool plan not delivered" equal the readout's in all twelve tool arms. Asked by Omer on 2026-12-12 (the benefit of the tools, the tokens, and whether the result matches the earlier benchmarks). The registered tables above stay the primary reading.

- **Quote this, as post hoc:** the planner alone solves 99 of 260, fewer than the three frontier models deliver unaided (238, 175, 126). On the 99 the Claude models deliver fewer plans with tools than without (Sonnet 85 against 75 and 73; Haiku 60 against 47 and 48) although a planner returned a valid plan in 77 to 99 of them.
- **Plan length:** when the planner's valid plan has more than 150 steps, Haiku delivers 7 of 35 (plain) and 6 of 38 (steered) against 22 and 23 unaided on the same instances; Sonnet 25 of 37 and 29 of 43 against 32 and 39. At 1 to 50 steps Haiku delivers 19 of 22 and 24 of 25 against 13 and 16 unaided. In the Claude trials that lose a valid tool plan the final answer mostly holds a plan shorter than the planner's; in the Qwen trials it mostly holds no plan.
- **Tokens:** input per trial is 2.1 times the unaided input for GPT plain, 8.5 for GPT steered, 14.9 to 21.5 for the Claude models and 9.8 to 22.4 for the Qwen models; output 0.91 to 2.01 times. All tokens per delivered plan are higher with tools in 11 of the 12 tool arms (the exception: Qwen3.5-122B plain, whose unaided count is 5). The Claude medians of input are about half the means.
- **Set `2048` and the Haiku result:** without `2048` (240 instances) Haiku is -4.17 [-10.58, +2.24], p 0.253 (plain) and -8.33 [-15.28, -1.39], p 0.0265 (steered); with Holm over the two, 0.053. The registered "lower with tools in both arms" therefore rests in part on the set whose files carry a solution. State this beside the registered Haiku figure.
- **Set `petri-net` and the Qwen3.5-35B result:** no planner call returns a valid plan on `petri-net` for any model. Qwen3.5-35B goes 12 / 3 / 0 on it; on the other 240 instances it is 7 / 6 / 11, no difference shown. Do not write "tools lower Qwen3.5-35B" without this.
- **Against the hosted five-task runs (never pooled; a different corpus):** there the frontier models were at 98 to 99.7% on unaided solve, so the tools had no room; here Sonnet and Haiku have room and the tools still add nothing. Qwen3.5-122B gains on solve in both (+16.7 there, +15.4 plain here). The input ratio of GPT on solve is 8.5 in both.
- **Do NOT** quote the dollars of different models side by side (the price pairs in the table are the readout's, per model). Do NOT read the open models' unaided counts as capability: 190 to 232 of their 260 unaided answers ended at the output cap. Do NOT quote steered against plain as a test (not registered). One trial per instance: no measure of run-to-run change. The length bins (50, 150) were chosen after seeing the rows.

#### Tokens per trial (stored counts; input summed over the requests of a trial)

| model | arm | input, mean (median) | output, mean (median) | input, times no tools | output, times no tools | all tokens per trial | all tokens per delivered plan | dollars per trial |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 2,970 (2,420) | 2,743 (1,792) | - | - | 5,713 | 6,242 | 0.0334 (prices [2.0, 10.0]) |
| GPT 6.2 Sol | tools, plain | 6,100 (5,391) | 2,507 (1,673) | 2.1 | 0.91 | 8,607 | 9,403 | 0.0373 (prices [2.0, 10.0]) |
| GPT 6.2 Sol | tools, steered | 25,214 (20,501) | 5,208 (4,200) | 8.5 | 1.90 | 30,422 | 32,684 | 0.1025 (prices [2.0, 10.0]) |
| Claude Sonnet 5.5 | no tools | 4,378 (3,596) | 10,182 (6,616) | - | - | 14,560 | 21,633 | 0.1106 (prices [2.0, 10.0]) |
| Claude Sonnet 5.5 | tools, plain | 65,168 (42,522) | 14,518 (10,800) | 14.9 | 1.43 | 79,687 | 130,305 | 0.2755 (prices [2.0, 10.0]) |
| Claude Sonnet 5.5 | tools, steered | 76,694 (45,748) | 15,190 (10,686) | 17.5 | 1.49 | 91,884 | 143,052 | 0.3053 (prices [2.0, 10.0]) |
| Claude Haiku 5.5 | no tools | 4,378 (3,596) | 20,043 (13,140) | - | - | 24,421 | 50,393 | 0.0105 (prices [0.1, 0.5]) |
| Claude Haiku 5.5 | tools, plain | 73,103 (30,076) | 22,205 (16,750) | 16.7 | 1.11 | 95,307 | 229,443 | 0.0184 (prices [0.1, 0.5]) |
| Claude Haiku 5.5 | tools, steered | 94,001 (36,482) | 22,049 (15,918) | 21.5 | 1.10 | 116,050 | 311,062 | 0.0204 (prices [0.1, 0.5]) |
| Qwen3.5-397B | no tools | 3,296 (2,662) | 7,693 (8,192) | - | - | 10,990 | 204,096 | not priced |
| Qwen3.5-397B | tools, plain | 32,245 (33,224) | 8,118 (8,227) | 9.8 | 1.06 | 40,363 | 524,714 | not priced |
| Qwen3.5-397B | tools, steered | 33,826 (34,420) | 8,101 (8,068) | 10.3 | 1.05 | 41,926 | 436,034 | not priced |
| Qwen3.5-122B | no tools | 3,296 (2,662) | 7,920 (8,192) | - | - | 11,216 | 583,248 | not priced |
| Qwen3.5-122B | tools, plain | 59,247 (38,400) | 11,508 (9,600) | 18.0 | 1.45 | 70,754 | 408,803 | not priced |
| Qwen3.5-122B | tools, steered | 73,829 (54,712) | 12,398 (10,143) | 22.4 | 1.57 | 86,227 | 1,019,051 | not priced |
| Qwen3.5-35B | no tools | 3,296 (2,662) | 7,603 (8,192) | - | - | 10,899 | 149,148 | not priced |
| Qwen3.5-35B | tools, plain | 56,386 (33,274) | 13,363 (9,271) | 17.1 | 1.76 | 69,749 | 2,014,960 | not priced |
| Qwen3.5-35B | tools, steered | 68,400 (50,614) | 15,280 (10,042) | 20.8 | 2.01 | 83,681 | 1,977,912 | not priced |

#### Delivered and tool grade by whether the planner alone solves the instance (99 / 161)

| model | arm | delivered, 99 planner-solved | tool grade, 99 | delivered, 161 others | tool grade, 161 |
|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 95 | - | 143 | - |
| GPT 6.2 Sol | tools, plain | 93 | 3 | 145 | 1 |
| GPT 6.2 Sol | tools, steered | 94 | 73 | 148 | 22 |
| Claude Sonnet 5.5 | no tools | 85 | - | 90 | - |
| Claude Sonnet 5.5 | tools, plain | 75 | 82 | 84 | 3 |
| Claude Sonnet 5.5 | tools, steered | 73 | 99 | 94 | 3 |
| Claude Haiku 5.5 | no tools | 60 | - | 66 | - |
| Claude Haiku 5.5 | tools, plain | 47 | 77 | 61 | 2 |
| Claude Haiku 5.5 | tools, steered | 48 | 91 | 49 | 2 |
| Qwen3.5-397B | no tools | 9 | - | 5 | - |
| Qwen3.5-397B | tools, plain | 19 | 70 | 1 | 3 |
| Qwen3.5-397B | tools, steered | 22 | 70 | 3 | 2 |
| Qwen3.5-122B | no tools | 4 | - | 1 | - |
| Qwen3.5-122B | tools, plain | 43 | 78 | 2 | 3 |
| Qwen3.5-122B | tools, steered | 21 | 75 | 1 | 2 |
| Qwen3.5-35B | no tools | 6 | - | 13 | - |
| Qwen3.5-35B | tools, plain | 6 | 18 | 3 | 1 |
| Qwen3.5-35B | tools, steered | 9 | 55 | 2 | 2 |

#### Delivery by the length of the valid plan a planner returned (rows; last planner result with a non-empty plan)

| model | arm | planner plan length | trials | delivered with tools | same instances, no tools |
|---|---|---|---|---|---|
| GPT 6.2 Sol | tools, plain | 1 to 50 | 0 | 0 | 0 |
| GPT 6.2 Sol | tools, plain | 51 to 150 | 1 | 1 | 1 |
| GPT 6.2 Sol | tools, plain | over 150 | 3 | 3 | 3 |
| GPT 6.2 Sol | tools, plain | no valid tool plan | 256 | 234 | 234 |
| GPT 6.2 Sol | tools, steered | 1 to 50 | 40 | 40 | 36 |
| GPT 6.2 Sol | tools, steered | 51 to 150 | 37 | 37 | 36 |
| GPT 6.2 Sol | tools, steered | over 150 | 18 | 17 | 18 |
| GPT 6.2 Sol | tools, steered | no valid tool plan | 165 | 148 | 148 |
| Claude Sonnet 5.5 | tools, plain | 1 to 50 | 25 | 22 | 23 |
| Claude Sonnet 5.5 | tools, plain | 51 to 150 | 23 | 17 | 16 |
| Claude Sonnet 5.5 | tools, plain | over 150 | 37 | 25 | 32 |
| Claude Sonnet 5.5 | tools, plain | no valid tool plan | 175 | 95 | 104 |
| Claude Sonnet 5.5 | tools, steered | 1 to 50 | 27 | 22 | 25 |
| Claude Sonnet 5.5 | tools, steered | 51 to 150 | 32 | 24 | 24 |
| Claude Sonnet 5.5 | tools, steered | over 150 | 43 | 29 | 39 |
| Claude Sonnet 5.5 | tools, steered | no valid tool plan | 158 | 92 | 87 |
| Claude Haiku 5.5 | tools, plain | 1 to 50 | 22 | 19 | 13 |
| Claude Haiku 5.5 | tools, plain | 51 to 150 | 22 | 16 | 16 |
| Claude Haiku 5.5 | tools, plain | over 150 | 35 | 7 | 22 |
| Claude Haiku 5.5 | tools, plain | no valid tool plan | 181 | 66 | 75 |
| Claude Haiku 5.5 | tools, steered | 1 to 50 | 25 | 24 | 16 |
| Claude Haiku 5.5 | tools, steered | 51 to 150 | 30 | 18 | 17 |
| Claude Haiku 5.5 | tools, steered | over 150 | 38 | 6 | 23 |
| Claude Haiku 5.5 | tools, steered | no valid tool plan | 167 | 49 | 70 |
| Qwen3.5-397B | tools, plain | 1 to 50 | 26 | 15 | 6 |
| Qwen3.5-397B | tools, plain | 51 to 150 | 28 | 4 | 2 |
| Qwen3.5-397B | tools, plain | over 150 | 19 | 0 | 0 |
| Qwen3.5-397B | tools, plain | no valid tool plan | 187 | 1 | 6 |
| Qwen3.5-397B | tools, steered | 1 to 50 | 26 | 18 | 6 |
| Qwen3.5-397B | tools, steered | 51 to 150 | 28 | 4 | 2 |
| Qwen3.5-397B | tools, steered | over 150 | 18 | 0 | 0 |
| Qwen3.5-397B | tools, steered | no valid tool plan | 188 | 3 | 6 |
| Qwen3.5-122B | tools, plain | 1 to 50 | 26 | 22 | 2 |
| Qwen3.5-122B | tools, plain | 51 to 150 | 32 | 19 | 1 |
| Qwen3.5-122B | tools, plain | over 150 | 23 | 2 | 0 |
| Qwen3.5-122B | tools, plain | no valid tool plan | 179 | 2 | 2 |
| Qwen3.5-122B | tools, steered | 1 to 50 | 24 | 13 | 3 |
| Qwen3.5-122B | tools, steered | 51 to 150 | 31 | 7 | 1 |
| Qwen3.5-122B | tools, steered | over 150 | 22 | 1 | 0 |
| Qwen3.5-122B | tools, steered | no valid tool plan | 183 | 1 | 1 |
| Qwen3.5-35B | tools, plain | 1 to 50 | 10 | 2 | 1 |
| Qwen3.5-35B | tools, plain | 51 to 150 | 4 | 2 | 2 |
| Qwen3.5-35B | tools, plain | over 150 | 5 | 0 | 0 |
| Qwen3.5-35B | tools, plain | no valid tool plan | 241 | 5 | 16 |
| Qwen3.5-35B | tools, steered | 1 to 50 | 18 | 6 | 1 |
| Qwen3.5-35B | tools, steered | 51 to 150 | 25 | 3 | 3 |
| Qwen3.5-35B | tools, steered | over 150 | 14 | 0 | 0 |
| Qwen3.5-35B | tools, steered | no valid tool plan | 203 | 2 | 15 |

#### Valid tool plan not delivered: what the final answer held

| model | arm | trials | no plan in the answer | a plan shorter than the planner's | same length | longer |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | tools, plain | 0 | 0 | 0 | 0 | 0 |
| GPT 6.2 Sol | tools, steered | 1 | 1 | 0 | 0 | 0 |
| Claude Sonnet 5.5 | tools, plain | 21 | 4 | 13 | 2 | 2 |
| Claude Sonnet 5.5 | tools, steered | 27 | 7 | 17 | 1 | 2 |
| Claude Haiku 5.5 | tools, plain | 37 | 5 | 23 | 5 | 4 |
| Claude Haiku 5.5 | tools, steered | 45 | 5 | 30 | 2 | 8 |
| Qwen3.5-397B | tools, plain | 54 | 52 | 2 | 0 | 0 |
| Qwen3.5-397B | tools, steered | 50 | 50 | 0 | 0 | 0 |
| Qwen3.5-122B | tools, plain | 38 | 28 | 9 | 0 | 1 |
| Qwen3.5-122B | tools, steered | 56 | 53 | 3 | 0 | 0 |
| Qwen3.5-35B | tools, plain | 15 | 12 | 3 | 0 | 0 |
| Qwen3.5-35B | tools, steered | 48 | 47 | 1 | 0 | 0 |

#### Paired test without one set (exact McNemar; Wald 95%; not corrected)

| model | set left out | arm | no tools | arm | of | difference, points | Wald 95% | arm only right | no tools only right | exact p |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | 2048 | tools, plain | 218 | 221 | 240 | +1.25 | [-2.11, +4.61] | 10 | 7 | 0.629 |
| GPT 6.2 Sol | 2048 | tools, steered | 218 | 225 | 240 | +2.92 | [-0.22, +6.06] | 11 | 4 | 0.118 |
| Claude Sonnet 5.5 | 2048 | tools, plain | 158 | 145 | 240 | -5.42 | [-12.07, +1.23] | 27 | 40 | 0.142 |
| Claude Sonnet 5.5 | 2048 | tools, steered | 158 | 153 | 240 | -2.08 | [-8.76, +4.60] | 31 | 36 | 0.625 |
| Claude Haiku 5.5 | 2048 | tools, plain | 116 | 106 | 240 | -4.17 | [-10.58, +2.24] | 26 | 36 | 0.253 |
| Claude Haiku 5.5 | 2048 | tools, steered | 116 | 96 | 240 | -8.33 | [-15.28, -1.39] | 27 | 47 | 0.0265 |
| Qwen3.5-35B | petri-net | tools, plain | 7 | 6 | 240 | -0.42 | [-2.24, +1.41] | 2 | 3 | 1 |
| Qwen3.5-35B | petri-net | tools, steered | 7 | 11 | 240 | +1.67 | [-1.38, +4.72] | 9 | 5 | 0.424 |


### Added 2026-12-13: the trials that called a planner, by model and tool arm (post hoc; in tex in RQ2 and in the supplement's Table `tab:ipc26-calls`)

Asked after a review of the RQ2 paragraphs: the IPC 2026 paragraph gave the count for GPT 6.2 Sol only (17 and 260 of 260). Generator: `tools/reanalysis/ipc26_planner_calls.py`, run on the stored rows of the six models (`results/ipc26-numeric`, local and git-ignored). It halts unless the two ways of counting a planner call agree in every trial and unless the count of valid planner plans is the registered one of Table `tab:ipc26`. **Reading:** with the plain message five of the six models call a planner in at least 166 of the 260 trials; GPT 6.2 Sol calls in 17. Each model is its own corpus.

<!-- BEGIN GENERATED: IPC26-PLANNER-CALLS (do not edit by hand; rerun the generator) -->
Post hoc and descriptive (2026-12-13); a count over the stored rows, nothing graded. Trials of 260 per arm. "A planner": at least one call to `classic_planner` or `numeric_planner`. "Any tool": at least one tool call of any kind. "Both planners": the trial called both. "Valid planner plan": the registered count of Table `tab:ipc26`, reproduced as a check. Each model is its own corpus.

| model | plain: a planner | plain: any tool | plain: both planners | plain: valid planner plan | steered: a planner | steered: any tool | steered: both planners | steered: valid planner plan |
|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | 17 | 24 | 0 | 4 | 260 | 260 | 50 | 95 |
| Claude Sonnet 5.5 | 207 | 234 | 6 | 85 | 257 | 259 | 6 | 102 |
| Claude Haiku 5.5 | 216 | 226 | 12 | 79 | 246 | 255 | 15 | 93 |
| Qwen3.5-397B | 173 | 239 | 1 | 73 | 179 | 237 | 2 | 72 |
| Qwen3.5-122B | 260 | 260 | 1 | 81 | 241 | 260 | 3 | 77 |
| Qwen3.5-35B | 166 | 185 | 39 | 19 | 234 | 243 | 23 | 57 |
<!-- END GENERATED: IPC26-PLANNER-CALLS -->

## Matched run — solve and simulate, no tools and both tool arms collected in one job (added 2026-11-26; registered, `reference/matched_run_prereg.md`; in no tex yet)

> **Mark added 2026-12-07 (Omer; nothing above or below is rewritten):** the simulate grade in the paper is the exact trace, in every table and figure. The "states" columns of this block (share of states right, strict and lenient) are a separate description of the answers that are not exact, kept for a later discussion; since this date they are in no body table or figure and are not quoted as a simulate score.

Provenance: `tools/reanalysis/matched_run.py` at package hash `1f3d0f84…`, run once on
the complete run, on `results/matched-run/` (job 24502726, 2026-11-26 07:09 to 12:34
IST, six cells, 5,400 trials, no restart). Readout: `reference/matched_run_readout.md`.
A new corpus: never pooled with the rerun, the control, the May sweep or the smoke.

- **Quote this for RQ1 on solve and simulate, open models** (registration, section 6,
  rule 1): the rate of each arm under the registered grade, and M1, M2, M3 with their
  intervals and labels. It replaces the block "RQ1 solve and simulate on the control
  baseline" above in the body; that block and the control's move to the supplement.
- **Headline ranges from this block:** unaided solve 41.3 to 68.3%; solve with tools
  79.3 to 94.0% (plain) and 90.0 to 94.7% (steered); solve gaps (M1) +50.3, +36.0 and
  +11.0 [+2.3, +19.7], the last "tools ahead (not after Holm)".
- **Do NOT quote** the columns "frozen grade" and "not lower-cased", the continuity
  checks K1 to K3, or the tool-choice and tool-right-answer-wrong tables as body
  figures: they are for the supplement. RQ2 and RQ3 in the body stay on the rerun.
- **Do NOT quote** "the unaided model is as good as the tools" from an M1 interval that
  includes 0, or any figure pooled over the three models.
- The simulate by-length table uses 94 problems (282 trials per row); the rate table
  uses all 300, so 31.7 (300 trials) and 33.7 (282) are the same cell.
- No tripwire fired. One registered deviation (section 11 of the registration):
  Gemma-26B's cells were read early on Omer's request; this block is the record.

<!-- BEGIN GENERATED: MATCHED-RUN (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/matched_run.py` (live mode, package hash `1f3d0f84c755...`). The registered analysis of `development/reference/matched_run_prereg.md`. Three models, thinking off, solve and simulate. Arm N: no tools, the format-stated system message. Arm P: tools offered, plain wordings. Arm S: tools offered, steered wordings. Dates: this run 2026-11-26; the control 2026-11-23 to 2026-11-24; Part A of the rerun 2026-10-03 to 2026-10-09. The registered grade is delivered right: on solve the plan in the last closed code block when that block holds a plan, otherwise the plan the rerun's grader reads, sent to the validator in lower case; on simulate the trace the rerun's grader reads, or a trace written one JSON object per line, equal to the answer key. Intervals are 95% domain-cluster bootstrap. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks. Solve plans checked against the stored verdicts before any new plan was validated: 740; plans validated in all: 1995.*

#### Matched run: delivered right per arm

The registered grade, and beside it the two descriptive grades (the rerun's frozen grade; the registered grade without the lower-casing). No reading uses the descriptive grades. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | arm | trials | registered grade | frozen grade (descriptive) | not lower-cased (descriptive) | trials where the registered grade differs from the control's case-folded column |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | N (no tools, format stated) | 300 | 124/300, 41.3 [31.0, 51.7] | 96/300, 32.0 [22.3, 42.3] | 124/300, 41.3 [31.0, 51.7] | 0 |
| Qwen3.5-9B | solve | P (tools, plain wordings) | 300 | 275/300, 91.7 [85.0, 97.3] | 266/300, 88.7 [82.0, 94.7] | 275/300, 91.7 [85.0, 97.3] | 0 |
| Qwen3.5-9B | solve | S (tools, steered wordings) | 300 | 271/300, 90.3 [83.0, 96.7] | 265/300, 88.3 [81.3, 94.7] | 271/300, 90.3 [83.0, 96.7] | 0 |
| Qwen3.5-9B | simulate | N (no tools, format stated) | 300 | 38/300, 12.7 [5.3, 21.7] | 38/300, 12.7 [5.3, 21.7] | 38/300, 12.7 [5.3, 21.7] | 0 |
| Qwen3.5-9B | simulate | P (tools, plain wordings) | 300 | 59/300, 19.7 [10.3, 30.3] | 50/300, 16.7 [8.0, 26.7] | 59/300, 19.7 [10.3, 30.3] | 0 |
| Qwen3.5-9B | simulate | S (tools, steered wordings) | 300 | 48/300, 16.0 [7.7, 25.7] | 47/300, 15.7 [7.3, 25.7] | 48/300, 16.0 [7.7, 25.7] | 0 |
| Gemma-26B | solve | N (no tools, format stated) | 300 | 174/300, 58.0 [44.3, 71.3] | 103/300, 34.3 [24.0, 45.0] | 174/300, 58.0 [44.3, 71.3] | 0 |
| Gemma-26B | solve | P (tools, plain wordings) | 300 | 282/300, 94.0 [90.0, 97.3] | 282/300, 94.0 [90.0, 97.3] | 282/300, 94.0 [90.0, 97.3] | 0 |
| Gemma-26B | solve | S (tools, steered wordings) | 300 | 284/300, 94.7 [90.7, 98.0] | 284/300, 94.7 [90.7, 98.0] | 284/300, 94.7 [90.7, 98.0] | 0 |
| Gemma-26B | simulate | N (no tools, format stated) | 300 | 95/300, 31.7 [18.3, 45.7] | 95/300, 31.7 [18.3, 45.7] | 95/300, 31.7 [18.3, 45.7] | 0 |
| Gemma-26B | simulate | P (tools, plain wordings) | 300 | 53/300, 17.7 [9.7, 26.3] | 24/300, 8.0 [4.3, 12.7] | 53/300, 17.7 [9.7, 26.3] | 0 |
| Gemma-26B | simulate | S (tools, steered wordings) | 300 | 48/300, 16.0 [8.0, 25.7] | 24/300, 8.0 [3.7, 13.0] | 48/300, 16.0 [8.0, 25.7] | 0 |
| Qwen3.6-35B | solve | N (no tools, format stated) | 300 | 205/300, 68.3 [55.3, 80.7] | 200/300, 66.7 [53.3, 79.0] | 205/300, 68.3 [55.3, 80.7] | 0 |
| Qwen3.6-35B | solve | P (tools, plain wordings) | 300 | 238/300, 79.3 [70.7, 87.3] | 233/300, 77.7 [69.0, 85.7] | 238/300, 79.3 [70.7, 87.3] | 0 |
| Qwen3.6-35B | solve | S (tools, steered wordings) | 300 | 270/300, 90.0 [85.0, 94.7] | 270/300, 90.0 [85.0, 94.7] | 270/300, 90.0 [85.0, 94.7] | 0 |
| Qwen3.6-35B | simulate | N (no tools, format stated) | 300 | 106/300, 35.3 [21.7, 49.7] | 106/300, 35.3 [21.7, 49.7] | 106/300, 35.3 [21.7, 49.7] | 0 |
| Qwen3.6-35B | simulate | P (tools, plain wordings) | 300 | 91/300, 30.3 [18.7, 43.3] | 89/300, 29.7 [18.3, 42.3] | 91/300, 30.3 [18.7, 43.3] | 0 |
| Qwen3.6-35B | simulate | S (tools, steered wordings) | 300 | 97/300, 32.3 [20.0, 45.3] | 81/300, 27.0 [16.7, 38.0] | 97/300, 32.3 [20.0, 45.3] | 0 |

#### Matched run: simulate trials on the problems whose prompt plan can differ from the cached key (descriptive)

The answer key is the cached reference trace, as in every earlier readout. On these problems the plan placed in the prompt can differ from the plan of the cached key, so a correct simulation of the prompt's plan is graded wrong there: barman/p01, barman/p02, barman/p03, barman/p04, barman/p05, gripper/p03. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | arm | trials on those problems | right (registered grade) |
|---|---|---|---|
| Qwen3.5-9B | N | 18 | 0 |
| Qwen3.5-9B | P | 18 | 0 |
| Qwen3.5-9B | S | 18 | 0 |
| Gemma-26B | N | 18 | 0 |
| Gemma-26B | P | 18 | 0 |
| Gemma-26B | S | 18 | 0 |
| Qwen3.6-35B | N | 18 | 0 |
| Qwen3.6-35B | P | 18 | 0 |
| Qwen3.6-35B | S | 18 | 0 |

#### Matched run: contrasts M1 to M3, registered grade

Points, paired on the trial (task, domain, problem, plan label, wording); a steered wording is paired with its plain wording (v14 with v11, v15 with v12, v16 with v13). n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks. The sign-flip p is exact over the 20 domains, Holm-adjusted across the six contrasts of the same name.

| contrast | model | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | unpaired |
|---|---|---|---|---|---|---|---|---|
| M1 (P minus N) | Qwen3.5-9B | solve | 300 | +50.3 [+37.3, +63.3] | tools ahead | 3.81e-06 | 2.29e-05 | 0 |
| M1 (P minus N) | Qwen3.5-9B | simulate | 300 | +7.0 [-1.3, +15.7] | no difference shown | 0.153 | 0.307 | 0 |
| M1 (P minus N) | Gemma-26B | solve | 300 | +36.0 [+23.0, +49.7] | tools ahead | 3.05e-05 | 0.000153 | 0 |
| M1 (P minus N) | Gemma-26B | simulate | 300 | -14.0 [-25.3, -3.7] | no tools ahead (not after Holm) | 0.0264 | 0.105 | 0 |
| M1 (P minus N) | Qwen3.6-35B | solve | 300 | +11.0 [+2.3, +19.7] | tools ahead (not after Holm) | 0.0325 | 0.105 | 0 |
| M1 (P minus N) | Qwen3.6-35B | simulate | 300 | -5.0 [-13.3, +3.3] | no difference shown | 0.298 | 0.307 | 0 |
| M2 (S minus N) | Qwen3.5-9B | solve | 300 | +49.0 [+36.0, +61.7] | tools ahead | 7.63e-06 | 4.58e-05 | 0 |
| M2 (S minus N) | Qwen3.5-9B | simulate | 300 | +3.3 [-4.0, +10.3] | no difference shown | 0.421 | 0.843 | 0 |
| M2 (S minus N) | Gemma-26B | solve | 300 | +36.7 [+23.3, +51.0] | tools ahead | 7.63e-06 | 4.58e-05 | 0 |
| M2 (S minus N) | Gemma-26B | simulate | 300 | -15.7 [-28.0, -4.3] | no tools ahead (not after Holm) | 0.0211 | 0.0634 | 0 |
| M2 (S minus N) | Qwen3.6-35B | solve | 300 | +21.7 [+11.0, +33.7] | tools ahead | 0.000763 | 0.00305 | 0 |
| M2 (S minus N) | Qwen3.6-35B | simulate | 300 | -3.0 [-11.3, +4.7] | no difference shown | 0.531 | 0.843 | 0 |
| M3 (S minus P) | Qwen3.5-9B | solve | 300 | -1.3 [-3.7, +0.7] | no difference shown | 0.398 | 1 | 0 |
| M3 (S minus P) | Qwen3.5-9B | simulate | 300 | -3.7 [-7.7, -0.7] | naming the tool hurts (not after Holm) | 0.0547 | 0.273 | 0 |
| M3 (S minus P) | Gemma-26B | solve | 300 | +0.7 [-1.3, +3.0] | no difference shown | 0.781 | 1 | 0 |
| M3 (S minus P) | Gemma-26B | simulate | 300 | -1.7 [-4.7, +1.3] | no difference shown | 0.395 | 1 | 0 |
| M3 (S minus P) | Qwen3.6-35B | solve | 300 | +10.7 [+4.0, +17.7] | naming the tool helps (not after Holm) | 0.00941 | 0.0565 | 0 |
| M3 (S minus P) | Qwen3.6-35B | simulate | 300 | +2.0 [-1.0, +5.7] | no difference shown | 0.375 | 1 | 0 |

#### Matched run: registered readings (section 5, Q1)

Per model and task, never pooled. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | what the data say |
|---|---|---|
| Qwen3.5-9B | solve | tools offered: tools ahead (+50.3 [+37.3, +63.3]); tools offered and named: tools ahead (+49.0 [+36.0, +61.7]) |
| Qwen3.5-9B | simulate | tools offered: no difference shown (+7.0 [-1.3, +15.7]); tools offered and named: no difference shown (+3.3 [-4.0, +10.3]) |
| Gemma-26B | solve | tools offered: tools ahead (+36.0 [+23.0, +49.7]); tools offered and named: tools ahead (+36.7 [+23.3, +51.0]) |
| Gemma-26B | simulate | tools offered: no tools ahead (not after Holm) (-14.0 [-25.3, -3.7]); tools offered and named: no tools ahead (not after Holm) (-15.7 [-28.0, -4.3]) |
| Qwen3.6-35B | solve | tools offered: tools ahead (not after Holm) (+11.0 [+2.3, +19.7]); tools offered and named: tools ahead (+21.7 [+11.0, +33.7]) |
| Qwen3.6-35B | simulate | tools offered: no difference shown (-5.0 [-13.3, +3.3]); tools offered and named: no difference shown (-3.0 [-11.3, +4.7]) |

#### Matched run: continuity checks K1 to K3 (across runs, descriptive, no gate)

Registered grade on both sides; the earlier rows are graded again with it. Margin 5 points, endpoints included. Dates: this run 2026-11-26; the control 2026-11-23 to 2026-11-24; Part A 2026-10-03 to 2026-10-09. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| check | model | task | pairs | difference [95% interval] | reading | sign-flip p | Holm-adjusted p | unpaired | earlier run |
|---|---|---|---|---|---|---|---|---|---|
| K1 (N minus cell B of the control) | Qwen3.5-9B | solve | 300 | -1.3 [-6.3, +4.0] | unresolved | 0.712 | 1 | 0 | 2026-11-23 to 2026-11-24 |
| K1 (N minus cell B of the control) | Qwen3.5-9B | simulate | 300 | +0.0 [-2.3, +2.3] | criterion met | 1 | 1 | 0 | 2026-11-23 to 2026-11-24 |
| K1 (N minus cell B of the control) | Gemma-26B | solve | 300 | +4.0 [-1.7, +9.3] | unresolved | 0.213 | 1 | 0 | 2026-11-23 to 2026-11-24 |
| K1 (N minus cell B of the control) | Gemma-26B | simulate | 300 | +4.3 [+1.0, +8.0] | a difference is shown (not after Holm) | 0.0371 | 0.223 | 0 | 2026-11-23 to 2026-11-24 |
| K1 (N minus cell B of the control) | Qwen3.6-35B | solve | 300 | -0.7 [-6.3, +5.0] | unresolved | 0.911 | 1 | 0 | 2026-11-23 to 2026-11-24 |
| K1 (N minus cell B of the control) | Qwen3.6-35B | simulate | 300 | +2.0 [-1.3, +5.0] | criterion met | 0.324 | 1 | 0 | 2026-11-23 to 2026-11-24 |
| K2 (P minus Part A, plain) | Qwen3.5-9B | solve | 300 | -0.3 [-1.3, +0.7] | criterion met | 1 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K2 (P minus Part A, plain) | Qwen3.5-9B | simulate | 300 | -0.7 [-2.0, +0.0] | criterion met | 1 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K2 (P minus Part A, plain) | Gemma-26B | solve | 300 | +1.7 [-1.0, +5.0] | criterion met | 0.5 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K2 (P minus Part A, plain) | Gemma-26B | simulate | 300 | -2.3 [-4.7, -0.3] | criterion met; a difference is shown (not after Holm) | 0.0938 | 0.562 | 0 | 2026-10-03 to 2026-10-09 |
| K2 (P minus Part A, plain) | Qwen3.6-35B | solve | 300 | +1.0 [-4.3, +6.7] | unresolved | 0.815 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K2 (P minus Part A, plain) | Qwen3.6-35B | simulate | 300 | +1.0 [-1.7, +3.7] | criterion met | 0.641 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Qwen3.5-9B | solve | 300 | -0.3 [-1.7, +1.0] | criterion met | 1 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Qwen3.5-9B | simulate | 300 | -1.0 [-2.7, +0.0] | criterion met | 0.5 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Gemma-26B | solve | 300 | -0.7 [-3.0, +1.7] | criterion met | 0.781 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Gemma-26B | simulate | 300 | -2.7 [-6.0, +0.3] | unresolved | 0.188 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Qwen3.6-35B | solve | 300 | +2.3 [-0.7, +5.3] | unresolved | 0.241 | 1 | 0 | 2026-10-03 to 2026-10-09 |
| K3 (S minus Part A, steered) | Qwen3.6-35B | simulate | 300 | -0.3 [-3.0, +1.7] | criterion met | 1 | 1 | 0 | 2026-10-03 to 2026-10-09 |

Beside K1: the user texts of the N cell against those of the control's cell B, by sha256 (a difference does not halt; on simulate it would mean the plan placed in the prompt moved between the two runs).

| model | task | user texts in both | only in this run | only in the control |
|---|---|---|---|---|
| Qwen3.5-9B | solve | 300 | 0 | 0 |
| Qwen3.5-9B | simulate | 300 | 0 | 0 |
| Gemma-26B | solve | 300 | 0 | 0 |
| Gemma-26B | simulate | 300 | 0 | 0 |
| Qwen3.6-35B | solve | 300 | 0 | 0 |
| Qwen3.6-35B | simulate | 300 | 0 | 0 |

| model | task | check | reading (section 5, Q2) |
|---|---|---|---|
| Qwen3.5-9B | solve | K1 | this run does not meet the criterion against cell B of the control for arm N (unresolved, -1.3 [-6.3, +4.0]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Qwen3.5-9B | solve | K2 | this run reproduces Part A, plain for arm P within the margin (criterion met, -0.3 [-1.3, +0.7]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.5-9B | solve | K3 | this run reproduces Part A, steered for arm S within the margin (criterion met, -0.3 [-1.7, +1.0]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.5-9B | simulate | K1 | this run reproduces cell B of the control for arm N within the margin (criterion met, +0.0 [-2.3, +2.3]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Qwen3.5-9B | simulate | K2 | this run reproduces Part A, plain for arm P within the margin (criterion met, -0.7 [-2.0, +0.0]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.5-9B | simulate | K3 | this run reproduces Part A, steered for arm S within the margin (criterion met, -1.0 [-2.7, +0.0]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Gemma-26B | solve | K1 | this run does not meet the criterion against cell B of the control for arm N (unresolved, +4.0 [-1.7, +9.3]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Gemma-26B | solve | K2 | this run reproduces Part A, plain for arm P within the margin (criterion met, +1.7 [-1.0, +5.0]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Gemma-26B | solve | K3 | this run reproduces Part A, steered for arm S within the margin (criterion met, -0.7 [-3.0, +1.7]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Gemma-26B | simulate | K1 | this run does not meet the criterion against cell B of the control for arm N (a difference is shown (not after Holm), +4.3 [+1.0, +8.0]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Gemma-26B | simulate | K2 | this run reproduces Part A, plain for arm P within the margin (criterion met; a difference is shown (not after Holm), -2.3 [-4.7, -0.3]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Gemma-26B | simulate | K3 | this run does not meet the criterion against Part A, steered for arm S (unresolved, -2.7 [-6.0, +0.3]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.6-35B | solve | K1 | this run does not meet the criterion against cell B of the control for arm N (unresolved, -0.7 [-6.3, +5.0]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Qwen3.6-35B | solve | K2 | this run does not meet the criterion against Part A, plain for arm P (unresolved, +1.0 [-4.3, +6.7]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.6-35B | solve | K3 | this run does not meet the criterion against Part A, steered for arm S (unresolved, +2.3 [-0.7, +5.3]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.6-35B | simulate | K1 | this run reproduces cell B of the control for arm N within the margin (criterion met, +2.0 [-1.3, +5.0]); earlier run: 2026-11-23 to 2026-11-24; this run: 2026-11-26 |
| Qwen3.6-35B | simulate | K2 | this run reproduces Part A, plain for arm P within the margin (criterion met, +1.0 [-1.7, +3.7]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |
| Qwen3.6-35B | simulate | K3 | this run reproduces Part A, steered for arm S within the margin (criterion met, -0.3 [-3.0, +1.7]); earlier run: 2026-10-03 to 2026-10-09; this run: 2026-11-26 |

#### Matched run: contrasts under the rerun's frozen grade (descriptive)

For the supplement only; no reading of section 5 uses this table. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| contrast | model | task | pairs | difference [95% interval] |
|---|---|---|---|---|
| M1 (P minus N) | Qwen3.5-9B | solve | 300 | +56.7 [+45.0, +68.0] |
| M1 (P minus N) | Qwen3.5-9B | simulate | 300 | +4.0 [-4.3, +13.0] |
| M1 (P minus N) | Gemma-26B | solve | 300 | +59.7 [+49.7, +69.7] |
| M1 (P minus N) | Gemma-26B | simulate | 300 | -23.7 [-35.7, -12.7] |
| M1 (P minus N) | Qwen3.6-35B | solve | 300 | +11.0 [+1.3, +20.7] |
| M1 (P minus N) | Qwen3.6-35B | simulate | 300 | -5.7 [-14.0, +2.7] |
| M2 (S minus N) | Qwen3.5-9B | solve | 300 | +56.3 [+44.7, +67.7] |
| M2 (S minus N) | Qwen3.5-9B | simulate | 300 | +3.0 [-4.7, +10.3] |
| M2 (S minus N) | Gemma-26B | solve | 300 | +60.3 [+49.7, +71.3] |
| M2 (S minus N) | Gemma-26B | simulate | 300 | -23.7 [-35.7, -12.7] |
| M2 (S minus N) | Qwen3.6-35B | solve | 300 | +23.3 [+12.0, +36.0] |
| M2 (S minus N) | Qwen3.6-35B | simulate | 300 | -8.3 [-16.7, -0.7] |
| M3 (S minus P) | Qwen3.5-9B | solve | 300 | -0.3 [-2.3, +1.7] |
| M3 (S minus P) | Qwen3.5-9B | simulate | 300 | -1.0 [-4.3, +1.7] |
| M3 (S minus P) | Gemma-26B | solve | 300 | +0.7 [-1.3, +3.0] |
| M3 (S minus P) | Gemma-26B | simulate | 300 | +0.0 [-1.7, +1.3] |
| M3 (S minus P) | Qwen3.6-35B | solve | 300 | +12.3 [+5.7, +19.3] |
| M3 (S minus P) | Qwen3.6-35B | simulate | 300 | -2.7 [-6.0, +1.0] |
| K1 (N minus cell B of the control) | Qwen3.5-9B | solve | 300 | -1.0 [-5.7, +2.7] |
| K1 (N minus cell B of the control) | Qwen3.5-9B | simulate | 300 | +0.0 [-2.3, +2.3] |
| K1 (N minus cell B of the control) | Gemma-26B | solve | 300 | -3.3 [-10.3, +2.7] |
| K1 (N minus cell B of the control) | Gemma-26B | simulate | 300 | +4.3 [+1.0, +8.0] |
| K1 (N minus cell B of the control) | Qwen3.6-35B | solve | 300 | +0.3 [-5.0, +5.3] |
| K1 (N minus cell B of the control) | Qwen3.6-35B | simulate | 300 | +2.0 [-1.3, +5.0] |
| K2 (P minus Part A, plain) | Qwen3.5-9B | solve | 300 | +0.0 [-1.3, +1.3] |
| K2 (P minus Part A, plain) | Qwen3.5-9B | simulate | 300 | -0.7 [-2.0, +0.0] |
| K2 (P minus Part A, plain) | Gemma-26B | solve | 300 | +1.7 [-1.0, +5.0] |
| K2 (P minus Part A, plain) | Gemma-26B | simulate | 300 | -0.3 [-2.3, +1.3] |
| K2 (P minus Part A, plain) | Qwen3.6-35B | solve | 300 | +0.7 [-5.7, +7.3] |
| K2 (P minus Part A, plain) | Qwen3.6-35B | simulate | 300 | +1.3 [-1.0, +4.0] |
| K3 (S minus Part A, steered) | Qwen3.5-9B | solve | 300 | -0.7 [-2.3, +1.0] |
| K3 (S minus Part A, steered) | Qwen3.5-9B | simulate | 300 | -0.7 [-2.0, +0.0] |
| K3 (S minus Part A, steered) | Gemma-26B | solve | 300 | -0.7 [-3.0, +1.7] |
| K3 (S minus Part A, steered) | Gemma-26B | simulate | 300 | -0.3 [-3.0, +2.0] |
| K3 (S minus Part A, steered) | Qwen3.6-35B | solve | 300 | +2.7 [-0.3, +5.7] |
| K3 (S minus Part A, steered) | Qwen3.6-35B | simulate | 300 | +1.3 [-0.7, +3.7] |

#### Matched run: contrasts under registered grade without the lower-casing (descriptive)

For the supplement only; no reading of section 5 uses this table. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| contrast | model | task | pairs | difference [95% interval] |
|---|---|---|---|---|
| M1 (P minus N) | Qwen3.5-9B | solve | 300 | +50.3 [+37.3, +63.3] |
| M1 (P minus N) | Qwen3.5-9B | simulate | 300 | +7.0 [-1.3, +15.7] |
| M1 (P minus N) | Gemma-26B | solve | 300 | +36.0 [+23.0, +49.7] |
| M1 (P minus N) | Gemma-26B | simulate | 300 | -14.0 [-25.3, -3.7] |
| M1 (P minus N) | Qwen3.6-35B | solve | 300 | +11.0 [+2.3, +19.7] |
| M1 (P minus N) | Qwen3.6-35B | simulate | 300 | -5.0 [-13.3, +3.3] |
| M2 (S minus N) | Qwen3.5-9B | solve | 300 | +49.0 [+36.0, +61.7] |
| M2 (S minus N) | Qwen3.5-9B | simulate | 300 | +3.3 [-4.0, +10.3] |
| M2 (S minus N) | Gemma-26B | solve | 300 | +36.7 [+23.3, +51.0] |
| M2 (S minus N) | Gemma-26B | simulate | 300 | -15.7 [-28.0, -4.3] |
| M2 (S minus N) | Qwen3.6-35B | solve | 300 | +21.7 [+11.0, +33.7] |
| M2 (S minus N) | Qwen3.6-35B | simulate | 300 | -3.0 [-11.3, +4.7] |
| M3 (S minus P) | Qwen3.5-9B | solve | 300 | -1.3 [-3.7, +0.7] |
| M3 (S minus P) | Qwen3.5-9B | simulate | 300 | -3.7 [-7.7, -0.7] |
| M3 (S minus P) | Gemma-26B | solve | 300 | +0.7 [-1.3, +3.0] |
| M3 (S minus P) | Gemma-26B | simulate | 300 | -1.7 [-4.7, +1.3] |
| M3 (S minus P) | Qwen3.6-35B | solve | 300 | +10.7 [+4.0, +17.7] |
| M3 (S minus P) | Qwen3.6-35B | simulate | 300 | +2.0 [-1.0, +5.7] |
| K1 (N minus cell B of the control) | Qwen3.5-9B | solve | 300 | -1.3 [-6.3, +4.0] |
| K1 (N minus cell B of the control) | Qwen3.5-9B | simulate | 300 | +0.0 [-2.3, +2.3] |
| K1 (N minus cell B of the control) | Gemma-26B | solve | 300 | +4.0 [-1.7, +9.3] |
| K1 (N minus cell B of the control) | Gemma-26B | simulate | 300 | +4.3 [+1.0, +8.0] |
| K1 (N minus cell B of the control) | Qwen3.6-35B | solve | 300 | -0.7 [-6.3, +5.0] |
| K1 (N minus cell B of the control) | Qwen3.6-35B | simulate | 300 | +2.0 [-1.3, +5.0] |
| K2 (P minus Part A, plain) | Qwen3.5-9B | solve | 300 | -0.3 [-1.3, +0.7] |
| K2 (P minus Part A, plain) | Qwen3.5-9B | simulate | 300 | -0.7 [-2.0, +0.0] |
| K2 (P minus Part A, plain) | Gemma-26B | solve | 300 | +1.7 [-1.0, +5.0] |
| K2 (P minus Part A, plain) | Gemma-26B | simulate | 300 | -2.3 [-4.7, -0.3] |
| K2 (P minus Part A, plain) | Qwen3.6-35B | solve | 300 | +1.0 [-4.3, +6.7] |
| K2 (P minus Part A, plain) | Qwen3.6-35B | simulate | 300 | +1.0 [-1.7, +3.7] |
| K3 (S minus Part A, steered) | Qwen3.5-9B | solve | 300 | -0.3 [-1.7, +1.0] |
| K3 (S minus Part A, steered) | Qwen3.5-9B | simulate | 300 | -1.0 [-2.7, +0.0] |
| K3 (S minus Part A, steered) | Gemma-26B | solve | 300 | -0.7 [-3.0, +1.7] |
| K3 (S minus Part A, steered) | Gemma-26B | simulate | 300 | -2.7 [-6.0, +0.3] |
| K3 (S minus Part A, steered) | Qwen3.6-35B | solve | 300 | +2.3 [-0.7, +5.3] |
| K3 (S minus Part A, steered) | Qwen3.6-35B | simulate | 300 | -0.3 [-3.0, +1.7] |

#### Matched run: the earlier runs, graded again (descriptive)

The rows of the control's cell B and of Part A under the three grades. Their frozen grades reproduce the filed readouts (checked before any contrast). n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | rows | trials | registered grade | frozen grade (descriptive) | not lower-cased (descriptive) | trials where the registered grade differs from the control's case-folded column |
|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | cell B of the control | 300 | 128/300, 42.7 [31.7, 53.7] | 99/300, 33.0 [23.0, 43.0] | 128/300, 42.7 [31.7, 53.7] | 0 |
| Qwen3.5-9B | solve | Part A, plain | 300 | 276/300, 92.0 [85.3, 97.7] | 266/300, 88.7 [82.0, 94.7] | 276/300, 92.0 [85.3, 97.7] | 0 |
| Qwen3.5-9B | solve | Part A, steered | 300 | 272/300, 90.7 [84.3, 96.3] | 267/300, 89.0 [82.7, 94.3] | 272/300, 90.7 [84.3, 96.3] | 0 |
| Qwen3.5-9B | simulate | cell B of the control | 300 | 38/300, 12.7 [6.0, 20.7] | 38/300, 12.7 [6.0, 20.7] | 38/300, 12.7 [6.0, 20.7] | 0 |
| Qwen3.5-9B | simulate | Part A, plain | 300 | 61/300, 20.3 [10.3, 31.3] | 52/300, 17.3 [8.0, 27.7] | 61/300, 20.3 [10.3, 31.3] | 0 |
| Qwen3.5-9B | simulate | Part A, steered | 300 | 51/300, 17.0 [8.7, 26.7] | 49/300, 16.3 [8.0, 26.0] | 51/300, 17.0 [8.7, 26.7] | 0 |
| Gemma-26B | solve | cell B of the control | 300 | 162/300, 54.0 [38.3, 69.7] | 113/300, 37.7 [26.0, 49.7] | 162/300, 54.0 [38.3, 69.7] | 0 |
| Gemma-26B | solve | Part A, plain | 300 | 277/300, 92.3 [87.3, 97.0] | 277/300, 92.3 [87.3, 97.0] | 277/300, 92.3 [87.3, 97.0] | 0 |
| Gemma-26B | solve | Part A, steered | 300 | 286/300, 95.3 [91.3, 98.7] | 286/300, 95.3 [91.3, 98.7] | 286/300, 95.3 [91.3, 98.7] | 0 |
| Gemma-26B | simulate | cell B of the control | 300 | 82/300, 27.3 [15.3, 40.0] | 82/300, 27.3 [15.3, 40.0] | 82/300, 27.3 [15.3, 40.0] | 0 |
| Gemma-26B | simulate | Part A, plain | 300 | 60/300, 20.0 [11.3, 29.7] | 25/300, 8.3 [4.0, 13.3] | 60/300, 20.0 [11.3, 29.7] | 0 |
| Gemma-26B | simulate | Part A, steered | 300 | 56/300, 18.7 [9.0, 30.0] | 25/300, 8.3 [4.3, 13.0] | 56/300, 18.7 [9.0, 30.0] | 0 |
| Qwen3.6-35B | solve | cell B of the control | 300 | 207/300, 69.0 [55.0, 81.3] | 199/300, 66.3 [53.0, 78.3] | 207/300, 69.0 [55.0, 81.3] | 0 |
| Qwen3.6-35B | solve | Part A, plain | 300 | 235/300, 78.3 [71.3, 84.7] | 231/300, 77.0 [69.7, 83.7] | 235/300, 78.3 [71.3, 84.7] | 0 |
| Qwen3.6-35B | solve | Part A, steered | 300 | 263/300, 87.7 [82.0, 92.7] | 262/300, 87.3 [81.7, 92.3] | 263/300, 87.7 [82.0, 92.7] | 0 |
| Qwen3.6-35B | simulate | cell B of the control | 300 | 100/300, 33.3 [20.0, 47.7] | 100/300, 33.3 [20.0, 47.7] | 100/300, 33.3 [20.0, 47.7] | 0 |
| Qwen3.6-35B | simulate | Part A, plain | 300 | 88/300, 29.3 [17.3, 42.3] | 85/300, 28.3 [16.3, 41.3] | 88/300, 29.3 [17.3, 42.3] | 0 |
| Qwen3.6-35B | simulate | Part A, steered | 300 | 98/300, 32.7 [20.0, 46.0] | 77/300, 25.7 [15.0, 37.0] | 98/300, 32.7 [20.0, 46.0] | 0 |

#### Matched run: secondary, descriptive (section 8)

Right answers by wording under the registered grade; the layout of the answer; answers that stopped at the output cap (the answer ended at the cap and its final turn was not refused or clipped); trials whose final turn was refused or clipped because the prompt and the tool output filled the window; mean output tokens (in a tools arm, summed over the turns of a trial; the rows hold no per-turn count); the rerun's failure reason of each trial that is wrong under the registered grade. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | arm | right by wording | layout | stopped at the output cap | final turn refused or clipped (window full) | mean output tokens | exception rows | unread final answers | trials with a tool call | frozen reason of each wrong trial |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | N | v11 46/100; v12 37/100; v13 41/100 | action lines in the last block 227; no plan block 73 | 79 | 0 | 4029 | 0 | 1 | 0 | no_plan_extracted 9; plan_invalid 167 |
| Qwen3.5-9B | simulate | N | v11 19/100; v12 1/100; v13 18/100 | neither 269; one object per line 31 | 145 | 0 | 4514 | 0 | 10 | 0 | format_parse_fail 147; trajectory_mismatch 115 |
| Qwen3.5-9B | solve | P | v11 89/100; v12 93/100; v13 93/100 | action lines in the last block 235; no plan block 65 | 1 | 21 | 2996 | 0 | 0 | 300 | no_plan_extracted 3; no_room 18; plan_invalid 4 |
| Qwen3.5-9B | simulate | P | v11 22/100; v12 15/100; v13 22/100 | neither 209; one JSON object 16; one object per line 75 | 11 | 142 | 2800 | 0 | 0 | 244 | empty_stop 1; format_parse_fail 43; no_room 128; trajectory_mismatch 69 |
| Qwen3.5-9B | solve | S | v14 92/100; v15 93/100; v16 86/100 | action lines in the last block 214; no plan block 86 | 0 | 19 | 2731 | 0 | 1 | 300 | no_plan_extracted 5; no_room 17; plan_invalid 7 |
| Qwen3.5-9B | simulate | S | v14 22/100; v15 3/100; v16 23/100 | neither 239; one object per line 61 | 0 | 168 | 2642 | 0 | 1 | 300 | empty_stop 1; format_parse_fail 49; no_room 158; trajectory_mismatch 44 |
| Gemma-26B | solve | N | v11 58/100; v12 56/100; v13 60/100 | action lines in the last block 262; no plan block 38 | 52 | 0 | 2909 | 0 | 1 | 0 | no_plan_extracted 16; plan_invalid 110 |
| Gemma-26B | simulate | N | v11 30/100; v12 34/100; v13 31/100 | neither 292; one object per line 8 | 97 | 0 | 3871 | 0 | 43 | 0 | format_parse_fail 139; trajectory_mismatch 66 |
| Gemma-26B | solve | P | v11 92/100; v12 96/100; v13 94/100 | action lines in the last block 35; no plan block 265 | 0 | 15 | 2577 | 0 | 0 | 300 | empty_stop 1; no_plan_extracted 2; no_room 9; plan_invalid 6 |
| Gemma-26B | simulate | P | v11 23/100; v12 7/100; v13 23/100 | neither 221; one object per line 79 | 4 | 163 | 2325 | 0 | 18 | 299 | empty_stop 2; format_parse_fail 90; no_room 139; trajectory_mismatch 16 |
| Gemma-26B | solve | S | v14 95/100; v15 96/100; v16 93/100 | action lines in the last block 88; no plan block 212 | 0 | 9 | 2101 | 0 | 2 | 300 | no_plan_extracted 1; no_room 8; plan_invalid 7 |
| Gemma-26B | simulate | S | v14 22/100; v15 10/100; v16 16/100 | neither 218; one object per line 82 | 0 | 166 | 2367 | 0 | 15 | 300 | empty_stop 4; format_parse_fail 82; no_room 138; trajectory_mismatch 28 |
| Qwen3.6-35B | solve | N | v11 70/100; v12 70/100; v13 65/100 | action lines in the last block 269; no plan block 31 | 32 | 0 | 3593 | 0 | 0 | 0 | no_plan_extracted 7; plan_invalid 88 |
| Qwen3.6-35B | simulate | N | v11 36/100; v12 34/100; v13 36/100 | neither 299; one object per line 1 | 142 | 0 | 4541 | 0 | 0 | 0 | format_parse_fail 142; trajectory_mismatch 52 |
| Qwen3.6-35B | solve | P | v11 77/100; v12 82/100; v13 79/100 | JSON plan in the last block 1; action lines in the last block 233; no plan block 66 | 14 | 28 | 4350 | 0 | 3 | 264 | no_plan_extracted 10; no_room 22; plan_invalid 30 |
| Qwen3.6-35B | simulate | P | v11 35/100; v12 23/100; v13 33/100 | neither 231; one object per line 69 | 0 | 166 | 2189 | 0 | 0 | 299 | format_parse_fail 22; no_room 147; trajectory_mismatch 40 |
| Qwen3.6-35B | solve | S | v14 91/100; v15 95/100; v16 84/100 | action lines in the last block 237; no plan block 63 | 3 | 24 | 3627 | 0 | 1 | 297 | no_plan_extracted 3; no_room 21; plan_invalid 6 |
| Qwen3.6-35B | simulate | S | v14 33/100; v15 29/100; v16 35/100 | neither 174; one object per line 126 | 0 | 168 | 2089 | 0 | 0 | 300 | format_parse_fail 16; no_room 150; trajectory_mismatch 37 |

#### Matched run: which tool was called (section 6 rule 3, supplement)

The classes of `tools/reanalysis/rq23_metrics.py`, on this run's tool rows. A second sample on two tasks; it does not replace the rerun's figures. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | arm | trials | no call | right only | right + other | other only | exactly the right tool [95% interval] |
|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | plain | 300 | 0 | 118 | 182 | 0 | 39.3 [22.7, 57.0] |
| Qwen3.5-9B | solve | steered | 300 | 0 | 143 | 157 | 0 | 47.7 [29.0, 66.7] |
| Qwen3.5-9B | simulate | plain | 300 | 56 | 210 | 33 | 1 | 70.0 [60.7, 78.0] |
| Qwen3.5-9B | simulate | steered | 300 | 0 | 259 | 41 | 0 | 86.3 [74.0, 96.3] |
| Gemma-26B | solve | plain | 300 | 0 | 89 | 208 | 3 | 29.7 [18.0, 42.0] |
| Gemma-26B | solve | steered | 300 | 0 | 150 | 150 | 0 | 50.0 [37.0, 63.0] |
| Gemma-26B | simulate | plain | 300 | 1 | 277 | 22 | 0 | 92.3 [86.0, 97.7] |
| Gemma-26B | simulate | steered | 300 | 0 | 282 | 18 | 0 | 94.0 [87.7, 99.3] |
| Qwen3.6-35B | solve | plain | 300 | 36 | 79 | 173 | 12 | 26.3 [17.7, 35.3] |
| Qwen3.6-35B | solve | steered | 300 | 3 | 124 | 172 | 1 | 41.3 [29.0, 54.7] |
| Qwen3.6-35B | simulate | plain | 300 | 1 | 289 | 10 | 0 | 96.3 [92.7, 99.0] |
| Qwen3.6-35B | simulate | steered | 300 | 0 | 290 | 10 | 0 | 96.7 [92.0, 100.0] |

#### Matched run: tool right and final answer wrong (section 6 rule 3, supplement)

Among the trials whose tool returned the right result, the trials whose final answer is wrong under the registered grade. Beside it the same under the rerun's frozen grade (the measure of `rq23_metrics.py`) with its categories. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | task | arm | trials | tool right | answer wrong (registered grade) | share [95% interval] | answer wrong (frozen grade) | why (frozen grade) | not classified by the rerun's rules |
|---|---|---|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | P | 300 | 299 | 24 | 8.0 [2.3, 14.7] | 33 | REFUSED_OR_CLIPPED_FINAL 21; ABRIDGED 1; WRONG_FACTS 11 | 0 |
| Qwen3.5-9B | solve | S | 300 | 300 | 29 | 9.7 [3.3, 17.0] | 35 | REFUSED_OR_CLIPPED_FINAL 19; SUMMARY_ONLY 3; ABRIDGED 3; WRONG_FACTS 10 | 0 |
| Qwen3.5-9B | simulate | P | 300 | 206 | 156 | 75.7 [62.5, 88.0] | 156 | REFUSED_OR_CLIPPED_FINAL 107; ABRIDGED 1; WRONG_FACTS 37; NEEDS_READING 11 | 0 |
| Qwen3.5-9B | simulate | S | 300 | 261 | 213 | 81.6 [70.8, 90.9] | 214 | REFUSED_OR_CLIPPED_FINAL 130; ABRIDGED 1; NUMERIC_OMITTED 1; WRONG_FACTS 40; NEEDS_READING 42 | 0 |
| Gemma-26B | solve | P | 300 | 297 | 15 | 5.1 [2.0, 8.4] | 15 | REFUSED_OR_CLIPPED_FINAL 12; NO_FINAL_ANSWER 1; WRONG_FACTS 2 | 0 |
| Gemma-26B | solve | S | 300 | 299 | 15 | 5.0 [1.7, 9.0] | 15 | REFUSED_OR_CLIPPED_FINAL 8; WRONG_WRAPPER 1; WRONG_FACTS 6 | 0 |
| Gemma-26B | simulate | P | 300 | 271 | 218 | 80.4 [70.8, 89.2] | 247 | REFUSED_OR_CLIPPED_FINAL 148; WRONG_FACTS 16; NEEDS_READING 83 | 0 |
| Gemma-26B | simulate | S | 300 | 271 | 223 | 82.3 [71.6, 91.2] | 247 | REFUSED_OR_CLIPPED_FINAL 147; ABRIDGED 1; WRONG_FACTS 24; NEEDS_READING 75 | 0 |
| Qwen3.6-35B | solve | P | 300 | 251 | 31 | 12.4 [5.9, 20.5] | 34 | REFUSED_OR_CLIPPED_FINAL 23; ABRIDGED 5; WRONG_WRAPPER 2; WRONG_FACTS 4 | 0 |
| Qwen3.6-35B | solve | S | 300 | 297 | 27 | 9.1 [4.4, 14.4] | 27 | REFUSED_OR_CLIPPED_FINAL 22; SUMMARY_ONLY 1; ABRIDGED 1; WRONG_WRAPPER 1; WRONG_FACTS 2 | 0 |
| Qwen3.6-35B | simulate | P | 300 | 280 | 190 | 67.9 [54.9, 79.9] | 191 | REFUSED_OR_CLIPPED_FINAL 147; NUMERIC_OMITTED 7; WRONG_FACTS 27; NEEDS_READING 10 | 0 |
| Qwen3.6-35B | simulate | S | 300 | 296 | 199 | 67.2 [54.0, 79.6] | 215 | REFUSED_OR_CLIPPED_FINAL 164; ABRIDGED 1; NUMERIC_OMITTED 6; WRONG_FACTS 23; NEEDS_READING 21 | 0 |

#### Matched run: solved by reference plan length (section 6 rule 4, descriptive)

Registered grade; the bins of `rq1_metrics.py`. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | arm | bin | trials | solved |
|---|---|---|---|---|
| Gemma-26B | no tools | 1–5 | 63 | 84.1 [66.7, 100.0] |
| Gemma-26B | no tools | 6–10 | 81 | 66.7 [47.8, 87.5] |
| Gemma-26B | no tools | 11–20 | 63 | 55.6 [36.9, 75.4] |
| Gemma-26B | no tools | 21–40 | 57 | 33.3 [11.1, 57.9] |
| Gemma-26B | no tools | 41+ | 36 | 36.1 [10.0, 61.1] |
| Gemma-26B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, plain | 6–10 | 81 | 98.8 [96.2, 100.0] |
| Gemma-26B | tools, plain | 11–20 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, plain | 21–40 | 57 | 94.7 [89.4, 100.0] |
| Gemma-26B | tools, plain | 41+ | 36 | 61.1 [43.3, 75.8] |
| Gemma-26B | tools, steered | 1–5 | 63 | 98.4 [94.1, 100.0] |
| Gemma-26B | tools, steered | 6–10 | 81 | 98.8 [96.2, 100.0] |
| Gemma-26B | tools, steered | 11–20 | 63 | 98.4 [95.0, 100.0] |
| Gemma-26B | tools, steered | 21–40 | 57 | 94.7 [89.3, 100.0] |
| Gemma-26B | tools, steered | 41+ | 36 | 72.2 [51.3, 90.0] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 68.3 [52.4, 84.6] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 48.1 [34.5, 63.9] |
| Qwen3.5-9B | no tools | 11–20 | 63 | 36.5 [18.2, 59.3] |
| Qwen3.5-9B | no tools | 21–40 | 57 | 21.1 [8.8, 37.3] |
| Qwen3.5-9B | no tools | 41+ | 36 | 19.4 [2.6, 36.7] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 11–20 | 63 | 98.4 [95.0, 100.0] |
| Qwen3.5-9B | tools, plain | 21–40 | 57 | 93.0 [80.0, 100.0] |
| Qwen3.5-9B | tools, plain | 41+ | 36 | 44.4 [11.1, 78.8] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 98.8 [95.8, 100.0] |
| Qwen3.5-9B | tools, steered | 11–20 | 63 | 95.2 [88.9, 100.0] |
| Qwen3.5-9B | tools, steered | 21–40 | 57 | 89.5 [73.3, 100.0] |
| Qwen3.5-9B | tools, steered | 41+ | 36 | 47.2 [17.9, 80.0] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 90.5 [75.0, 100.0] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 81.5 [68.0, 91.0] |
| Qwen3.6-35B | no tools | 11–20 | 63 | 69.8 [54.2, 85.2] |
| Qwen3.6-35B | no tools | 21–40 | 57 | 40.4 [18.1, 66.7] |
| Qwen3.6-35B | no tools | 41+ | 36 | 41.7 [22.2, 66.7] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 95.2 [89.6, 100.0] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 91.4 [82.5, 97.8] |
| Qwen3.6-35B | tools, plain | 11–20 | 63 | 79.4 [66.7, 91.7] |
| Qwen3.6-35B | tools, plain | 21–40 | 57 | 70.2 [54.4, 85.5] |
| Qwen3.6-35B | tools, plain | 41+ | 36 | 38.9 [19.4, 63.6] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 98.4 [95.8, 100.0] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 96.3 [91.7, 100.0] |
| Qwen3.6-35B | tools, steered | 11–20 | 63 | 96.8 [92.1, 100.0] |
| Qwen3.6-35B | tools, steered | 21–40 | 57 | 87.7 [79.6, 95.8] |
| Qwen3.6-35B | tools, steered | 41+ | 36 | 52.8 [26.7, 73.3] |

#### Matched run: simulate by trace length and the lenient score (section 6 rule 4, descriptive)

Registered grade for the exact trace; per-state scores as `rq1_control_metrics.py` computes them. Problems left out, chosen by the rule of that script from this run's rows (the plan most tool rows passed to the simulate tool is not the reference plan): barman/p01, barman/p02, barman/p03, barman/p04, barman/p05, gripper/p03. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| model | arm | bin | trials | exact trace | states, strict | states, lenient |
|---|---|---|---|---|---|---|
| Gemma-26B | no tools | all | 282 | 33.7 [20.2, 47.9] | 40.1 [26.7, 54.1] | 56.7 [42.0, 71.0] |
| Gemma-26B | tools, plain | all | 282 | 18.8 [10.9, 27.7] | 24.5 [15.7, 33.5] | 25.0 [15.9, 34.3] |
| Gemma-26B | tools, steered | all | 282 | 17.0 [8.8, 27.0] | 23.3 [14.2, 33.1] | 23.5 [14.3, 33.3] |
| Qwen3.5-9B | no tools | all | 282 | 13.5 [5.7, 22.8] | 17.0 [9.2, 26.1] | 20.9 [13.1, 29.8] |
| Qwen3.5-9B | tools, plain | all | 282 | 20.9 [11.0, 31.9] | 31.0 [19.9, 42.9] | 31.2 [20.1, 43.3] |
| Qwen3.5-9B | tools, steered | all | 282 | 17.0 [8.5, 27.2] | 21.7 [13.0, 32.0] | 21.9 [13.1, 32.3] |
| Qwen3.6-35B | no tools | all | 282 | 37.6 [23.9, 52.0] | 43.7 [29.5, 58.6] | 56.7 [43.7, 70.0] |
| Qwen3.6-35B | tools, plain | all | 282 | 32.3 [20.4, 45.7] | 38.9 [26.5, 51.9] | 39.7 [27.2, 52.5] |
| Qwen3.6-35B | tools, steered | all | 282 | 34.4 [21.9, 48.0] | 42.1 [29.5, 55.0] | 42.3 [29.6, 55.2] |
| Gemma-26B | no tools | 1–5 | 63 | 49.2 [20.8, 74.7] | 52.9 [25.9, 77.8] | 63.9 [36.0, 87.8] |
| Gemma-26B | no tools | 6–10 | 81 | 50.6 [29.0, 68.5] | 61.1 [39.3, 77.3] | 69.9 [49.3, 85.1] |
| Gemma-26B | no tools | 11–20 | 57 | 24.6 [8.8, 45.1] | 33.5 [16.6, 55.2] | 60.8 [43.1, 77.7] |
| Gemma-26B | no tools | 21–40 | 51 | 17.6 [0.0, 39.2] | 19.6 [0.0, 42.6] | 38.5 [15.4, 66.4] |
| Gemma-26B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 3.7 [0.0, 7.9] | 28.7 [5.1, 56.0] |
| Gemma-26B | tools, plain | 1–5 | 63 | 44.4 [27.8, 64.9] | 52.5 [35.8, 73.1] | 52.5 [35.8, 73.1] |
| Gemma-26B | tools, plain | 6–10 | 81 | 28.4 [11.5, 45.3] | 36.1 [20.6, 50.9] | 36.1 [20.6, 50.9] |
| Gemma-26B | tools, plain | 11–20 | 57 | 3.5 [0.0, 12.5] | 6.7 [0.0, 18.1] | 8.2 [0.0, 21.7] |
| Gemma-26B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 5.6 [0.0, 12.7] | 6.7 [0.0, 15.5] |
| Gemma-26B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Gemma-26B | tools, steered | 1–5 | 63 | 42.9 [27.8, 61.4] | 52.3 [41.0, 65.9] | 52.3 [41.0, 65.9] |
| Gemma-26B | tools, steered | 6–10 | 81 | 22.2 [5.1, 41.7] | 31.4 [15.3, 49.1] | 31.7 [15.7, 49.3] |
| Gemma-26B | tools, steered | 11–20 | 57 | 5.3 [0.0, 18.8] | 8.6 [0.0, 23.6] | 8.8 [0.2, 23.8] |
| Gemma-26B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 4.8 [0.0, 11.6] | 4.8 [0.0, 11.6] |
| Gemma-26B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 14.3 [6.3, 26.2] | 21.9 [12.5, 32.7] | 21.9 [12.5, 32.7] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 32.1 [12.7, 46.3] | 34.4 [16.5, 47.5] | 37.3 [20.9, 49.1] |
| Qwen3.5-9B | no tools | 11–20 | 57 | 5.3 [0.0, 13.3] | 8.7 [2.2, 17.3] | 20.0 [10.2, 29.5] |
| Qwen3.5-9B | no tools | 21–40 | 51 | 0.0 [0.0, 0.0] | 0.7 [0.1, 1.2] | 3.6 [1.6, 6.1] |
| Qwen3.5-9B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 2.9 [0.0, 6.4] | 5.8 [0.0, 12.8] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 54.0 [27.5, 79.6] | 67.9 [49.7, 86.0] | 67.9 [49.7, 86.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 27.2 [10.0, 44.4] | 45.3 [26.6, 63.5] | 45.9 [27.7, 63.6] |
| Qwen3.5-9B | tools, plain | 11–20 | 57 | 5.3 [0.0, 14.8] | 8.1 [2.2, 17.5] | 8.6 [2.3, 18.2] |
| Qwen3.5-9B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 6.3 [0.9, 14.9] | 6.3 [0.9, 14.9] |
| Qwen3.5-9B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 38.1 [20.5, 57.4] | 46.7 [34.8, 60.5] | 46.7 [34.8, 60.5] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 28.4 [8.7, 48.6] | 36.9 [18.0, 56.3] | 37.5 [19.1, 56.4] |
| Qwen3.5-9B | tools, steered | 11–20 | 57 | 1.8 [0.0, 6.2] | 2.8 [0.0, 7.8] | 2.8 [0.0, 7.8] |
| Qwen3.5-9B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 0.7 [0.0, 1.9] | 0.7 [0.0, 1.9] |
| Qwen3.5-9B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 66.7 [40.3, 90.3] | 72.2 [47.4, 94.1] | 72.4 [47.7, 94.4] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 65.4 [44.0, 81.8] | 74.2 [54.9, 88.4] | 79.0 [65.3, 89.8] |
| Qwen3.6-35B | no tools | 11–20 | 57 | 15.8 [4.3, 29.4] | 24.3 [10.6, 40.7] | 56.1 [43.9, 67.6] |
| Qwen3.6-35B | no tools | 21–40 | 51 | 3.9 [0.0, 9.3] | 7.7 [0.0, 22.6] | 25.5 [7.2, 47.6] |
| Qwen3.6-35B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 17.8 [0.5, 37.9] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 73.0 [58.3, 88.5] | 84.1 [73.2, 93.3] | 84.1 [73.2, 93.3] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 50.6 [25.0, 74.4] | 61.2 [39.3, 81.0] | 62.5 [41.8, 81.2] |
| Qwen3.6-35B | tools, plain | 11–20 | 57 | 7.0 [0.0, 19.0] | 7.6 [0.0, 19.6] | 8.0 [0.5, 20.0] |
| Qwen3.6-35B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 5.2 [0.0, 17.4] | 7.4 [0.0, 19.5] |
| Qwen3.6-35B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 77.8 [58.9, 96.7] | 87.5 [76.7, 97.9] | 87.5 [76.7, 97.9] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 54.3 [27.2, 77.4] | 65.9 [44.7, 84.2] | 66.6 [46.1, 84.3] |
| Qwen3.6-35B | tools, steered | 11–20 | 57 | 7.0 [0.0, 19.0] | 9.9 [1.0, 23.6] | 9.9 [1.0, 23.6] |
| Qwen3.6-35B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 9.1 [0.0, 20.8] | 9.1 [0.0, 20.8] |
| Qwen3.6-35B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

#### Matched run: corpus

Rows per cell folder as read by the frozen loader. n = 300 trials per model, task and arm (three wordings, 20 domains); 18 contrasts and 18 continuity checks.

| cell folder | rows | exception rows (kept, graded as they are) | cut by storage (accepted: stopped at the output cap) | torn lines |
|---|---|---|---|---|
| slurm_vllm_Qwen3_5_9B_off_no-tools-sysformat_matched-run | 600 | 0 | 0 | 0 |
| slurm_vllm_Qwen3_5_9B_off_tools_all_minimal_matched-run | 1200 | 0 | 0 | 0 |
| slurm_vllm_gemma4_26b-a4b_off_no-tools-sysformat_matched-run | 600 | 0 | 0 | 0 |
| slurm_vllm_gemma4_26b-a4b_off_tools_all_minimal_matched-run | 1200 | 0 | 0 | 0 |
| slurm_vllm_qwen3_6_35b_off_no-tools-sysformat_matched-run | 600 | 0 | 0 | 0 |
| slurm_vllm_qwen3_6_35b_off_tools_all_minimal_matched-run | 1200 | 0 | 0 | 0 |
<!-- END GENERATED: MATCHED-RUN -->

## RQ1 solve and simulate on the matched run — tables rq1-matched, rq1-solve, rq1-simulate, rq1-planlen and the two by-length figures (added 2026-11-26; descriptive; in tex on branch `paper/rq1-matched-run`)

> **Mark added 2026-12-07 (Omer; nothing above or below is rewritten):** the simulate grade in the paper is the exact trace, in every table and figure. The "states" columns of this block (share of states right, strict and lenient) are a separate description of the answers that are not exact, kept for a later discussion; since this date they are in no body table or figure and are not quoted as a simulate score. The paper's simulate table (rq1-simulate) and its by-length figure were rebuilt on the exact trace on this date: quote "exact trace" and "rho (exact, trace length)" of the simulate table below (the second is new on this date, computed by this generator).

Provenance: `tools/reanalysis/rq1_matched_metrics.py` (not part of a frozen package; it
imports the frozen functions of `matched_run.py`, package hash `1f3d0f84…`, and before
writing checks the right count and the 300 trials of all 18 cells, and every by-length
cell to the printed decimal, against `tools/reanalysis/out/matched_run.json` and
`.md`). The three open-model rows of each table: arms N, P and S of the matched run,
right under its registered grade. Claude rows: as filed by `rq1_metrics.py`, unchanged
(checked against `out/rq1_control_metrics.json`).

- **Quote these** for the RQ1 solve, simulate and plan-length tables and the by-length
  figures (registration of the matched run, section 6, rules 1 and 4; rebuild approved
  by Omer 2026-11-26). It replaces the block "RQ1 solve and simulate on the control
  baseline" above in the body.
- **The rates and the paired differences M1 to M3** of Table rq1-matched are the block
  "Matched run" above (its tables "delivered right per arm" and "contrasts M1 to M3");
  the table's rows are built from `out/matched_run.json` with no recomputation.
- The simulate table uses 94 problems (282 trials per open-model row); the rate table
  uses all 300, so 31.7 (300 trials) and 33.7 (282) are the same cell.
- The planner-runtime column of the open-model rows uses the planner calls of the
  matched run; the Claude rows keep the rerun's planner calls, as filed.

> **Mark added 2026-11-26 (Claude rows out of the body; nothing above is rewritten):** on branch `paper/claude-section` the block below is generated with `--open-only` and holds the three open-weight models only, as the body tables and the two by-length figures now do. The lines above that speak of Claude rows describe the earlier form. The rows of the earlier Claude runs (Haiku 4.5, Sonnet 4.6) are in the block "RQ1 solve and simulate on the control baseline" above (the same Claude cells) and in `paper/supplement_source.tex`. The new Claude run is the block "Claude run".

<!-- BEGIN GENERATED: RQ1-MATCHED-METRICS (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/rq1_matched_metrics.py`. RQ1 solve and simulate on the matched run: for the three open-weight models the no-tools, plain and steered rows are arms N, P and S of that run, right under its registered grade (package hash `1f3d0f84c755...`); the Claude rows are left out (`--open-only`): the earlier Claude runs are in `paper/supplement_source.tex` and in `out/rq1_control_metrics.md`, the new Claude run in the block "Claude run". Descriptive. Intervals are 95% domain-cluster bootstrap. Checked before writing: the right count and the 300 trials of all 18 cells against `out/matched_run.json`; 108 by-length and overall cells against its breakdowns and the two tables of `out/matched_run.md`, to the printed decimal.*

#### Count check: right answers per cell, registered grade

| model | task | arm | right here | trials here | right, filed | trials, filed |
|---|---|---|---|---|---|---|
| Qwen3.5-9B | solve | N | 124 | 300 | 124 | 300 |
| Qwen3.5-9B | solve | P | 275 | 300 | 275 | 300 |
| Qwen3.5-9B | solve | S | 271 | 300 | 271 | 300 |
| Qwen3.5-9B | simulate | N | 38 | 300 | 38 | 300 |
| Qwen3.5-9B | simulate | P | 59 | 300 | 59 | 300 |
| Qwen3.5-9B | simulate | S | 48 | 300 | 48 | 300 |
| Gemma-26B | solve | N | 174 | 300 | 174 | 300 |
| Gemma-26B | solve | P | 282 | 300 | 282 | 300 |
| Gemma-26B | solve | S | 284 | 300 | 284 | 300 |
| Gemma-26B | simulate | N | 95 | 300 | 95 | 300 |
| Gemma-26B | simulate | P | 53 | 300 | 53 | 300 |
| Gemma-26B | simulate | S | 48 | 300 | 48 | 300 |
| Qwen3.6-35B | solve | N | 205 | 300 | 205 | 300 |
| Qwen3.6-35B | solve | P | 238 | 300 | 238 | 300 |
| Qwen3.6-35B | solve | S | 270 | 300 | 270 | 300 |
| Qwen3.6-35B | simulate | N | 106 | 300 | 106 | 300 |
| Qwen3.6-35B | simulate | P | 91 | 300 | 91 | 300 |
| Qwen3.6-35B | simulate | S | 97 | 300 | 97 | 300 |

#### Solve: solved, and Spearman rho with hardness

Planner runtime of the open-weight rows: the median `solve_time` of the planner calls of the matched run on the problem (100 problems timed, 0.16 s to 22.26 s; thirds cut at 0.19 s and 0.32 s).

| model | arm | solved | rho plan length | rho objects | rho planner time |
|---|---|---|---|---|---|
| Gemma-26B | no tools | 58.0 [44.3, 71.3] | -0.44 (p=0.000) | -0.48 (p=0.000) | -0.00 (p=0.972) |
| Gemma-26B | tools, plain | 94.0 [90.0, 97.3] | -0.40 (p=0.000) | -0.23 (p=0.021) | -0.31 (p=0.002) |
| Gemma-26B | tools, steered | 94.7 [90.7, 98.0] | -0.25 (p=0.011) | -0.18 (p=0.068) | -0.35 (p=0.000) |
| Qwen3.5-9B | no tools | 41.3 [31.0, 51.7] | -0.44 (p=0.000) | -0.41 (p=0.000) | -0.09 (p=0.375) |
| Qwen3.5-9B | tools, plain | 91.7 [85.0, 97.3] | -0.49 (p=0.000) | +0.10 (p=0.332) | -0.29 (p=0.003) |
| Qwen3.5-9B | tools, steered | 90.3 [83.0, 96.7] | -0.44 (p=0.000) | +0.11 (p=0.281) | -0.21 (p=0.041) |
| Qwen3.6-35B | no tools | 68.3 [55.3, 80.7] | -0.49 (p=0.000) | -0.37 (p=0.000) | -0.15 (p=0.150) |
| Qwen3.6-35B | tools, plain | 79.3 [70.7, 87.3] | -0.48 (p=0.000) | -0.22 (p=0.028) | -0.11 (p=0.277) |
| Qwen3.6-35B | tools, steered | 90.0 [85.0, 94.7] | -0.45 (p=0.000) | -0.11 (p=0.291) | -0.32 (p=0.001) |

#### Solve: solved by reference plan length

| model | arm | bin | trials | solved |
|---|---|---|---|---|
| Gemma-26B | no tools | 1–5 | 63 | 84.1 [66.7, 100.0] |
| Gemma-26B | no tools | 6–10 | 81 | 66.7 [47.8, 87.5] |
| Gemma-26B | no tools | 11–20 | 63 | 55.6 [36.9, 75.4] |
| Gemma-26B | no tools | 21–40 | 57 | 33.3 [11.1, 57.9] |
| Gemma-26B | no tools | 41+ | 36 | 36.1 [10.0, 61.1] |
| Gemma-26B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, plain | 6–10 | 81 | 98.8 [96.2, 100.0] |
| Gemma-26B | tools, plain | 11–20 | 63 | 100.0 [100.0, 100.0] |
| Gemma-26B | tools, plain | 21–40 | 57 | 94.7 [89.4, 100.0] |
| Gemma-26B | tools, plain | 41+ | 36 | 61.1 [43.3, 75.8] |
| Gemma-26B | tools, steered | 1–5 | 63 | 98.4 [94.1, 100.0] |
| Gemma-26B | tools, steered | 6–10 | 81 | 98.8 [96.2, 100.0] |
| Gemma-26B | tools, steered | 11–20 | 63 | 98.4 [95.0, 100.0] |
| Gemma-26B | tools, steered | 21–40 | 57 | 94.7 [89.3, 100.0] |
| Gemma-26B | tools, steered | 41+ | 36 | 72.2 [51.3, 90.0] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 68.3 [52.4, 84.6] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 48.1 [34.5, 63.9] |
| Qwen3.5-9B | no tools | 11–20 | 63 | 36.5 [18.2, 59.3] |
| Qwen3.5-9B | no tools | 21–40 | 57 | 21.1 [8.8, 37.3] |
| Qwen3.5-9B | no tools | 41+ | 36 | 19.4 [2.6, 36.7] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, plain | 11–20 | 63 | 98.4 [95.0, 100.0] |
| Qwen3.5-9B | tools, plain | 21–40 | 57 | 93.0 [80.0, 100.0] |
| Qwen3.5-9B | tools, plain | 41+ | 36 | 44.4 [11.1, 78.8] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 100.0 [100.0, 100.0] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 98.8 [95.8, 100.0] |
| Qwen3.5-9B | tools, steered | 11–20 | 63 | 95.2 [88.9, 100.0] |
| Qwen3.5-9B | tools, steered | 21–40 | 57 | 89.5 [73.3, 100.0] |
| Qwen3.5-9B | tools, steered | 41+ | 36 | 47.2 [17.9, 80.0] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 90.5 [75.0, 100.0] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 81.5 [68.0, 91.0] |
| Qwen3.6-35B | no tools | 11–20 | 63 | 69.8 [54.2, 85.2] |
| Qwen3.6-35B | no tools | 21–40 | 57 | 40.4 [18.1, 66.7] |
| Qwen3.6-35B | no tools | 41+ | 36 | 41.7 [22.2, 66.7] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 95.2 [89.6, 100.0] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 91.4 [82.5, 97.8] |
| Qwen3.6-35B | tools, plain | 11–20 | 63 | 79.4 [66.7, 91.7] |
| Qwen3.6-35B | tools, plain | 21–40 | 57 | 70.2 [54.4, 85.5] |
| Qwen3.6-35B | tools, plain | 41+ | 36 | 38.9 [19.4, 63.6] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 98.4 [95.8, 100.0] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 96.3 [91.7, 100.0] |
| Qwen3.6-35B | tools, steered | 11–20 | 63 | 96.8 [92.1, 100.0] |
| Qwen3.6-35B | tools, steered | 21–40 | 57 | 87.7 [79.6, 95.8] |
| Qwen3.6-35B | tools, steered | 41+ | 36 | 52.8 [26.7, 73.3] |

#### Simulate (94 problems; left out: barman/p01, barman/p02, barman/p03, barman/p04, barman/p05, gripper/p03)

The paper's simulate grade is the exact trace (Omer, 2026-12-07): quote "exact trace" and "rho (exact, trace length)". The two "states" columns (share of the answer key's states right at the same position; lenient also reads the complete leading steps of a cut-off answer) and "rho (strict, trace length)" belong to a separate analysis kept for a later discussion; they are not the simulate grade and are in no body table or figure.

| model | arm | trials | exact trace | no trace | rho (exact, trace length) | states, strict | states, lenient | rho (strict, trace length) |
|---|---|---|---|---|---|---|---|---|
| Gemma-26B | no tools | 282 | 33.7 [20.2, 47.9] | 124 | -0.35 (p=0.000) | 40.1 [26.7, 54.1] | 56.7 [42.0, 71.0] | -0.36 (p=0.000) |
| Gemma-26B | tools, plain | 282 | 18.8 [10.9, 27.7] | 178 | -0.46 (p=0.000) | 24.5 [15.7, 33.5] | 25.0 [15.9, 34.3] | -0.49 (p=0.000) |
| Gemma-26B | tools, steered | 282 | 17.0 [8.8, 27.0] | 170 | -0.44 (p=0.000) | 23.3 [14.2, 33.1] | 23.5 [14.3, 33.3] | -0.54 (p=0.000) |
| Qwen3.5-9B | no tools | 282 | 13.5 [5.7, 22.8] | 106 | -0.26 (p=0.000) | 17.0 [9.2, 26.1] | 20.9 [13.1, 29.8] | -0.26 (p=0.000) |
| Qwen3.5-9B | tools, plain | 282 | 20.9 [11.0, 31.9] | 129 | -0.49 (p=0.000) | 31.0 [19.9, 42.9] | 31.2 [20.1, 43.3] | -0.66 (p=0.000) |
| Qwen3.5-9B | tools, steered | 282 | 17.0 [8.5, 27.2] | 184 | -0.42 (p=0.000) | 21.7 [13.0, 32.0] | 21.9 [13.1, 32.3] | -0.57 (p=0.000) |
| Qwen3.6-35B | no tools | 282 | 37.6 [23.9, 52.0] | 127 | -0.59 (p=0.000) | 43.7 [29.5, 58.6] | 56.7 [43.7, 70.0] | -0.63 (p=0.000) |
| Qwen3.6-35B | tools, plain | 282 | 32.3 [20.4, 45.7] | 148 | -0.63 (p=0.000) | 38.9 [26.5, 51.9] | 39.7 [27.2, 52.5] | -0.72 (p=0.000) |
| Qwen3.6-35B | tools, steered | 282 | 34.4 [21.9, 48.0] | 135 | -0.65 (p=0.000) | 42.1 [29.5, 55.0] | 42.3 [29.6, 55.2] | -0.74 (p=0.000) |

#### Simulate: by trace length

| model | arm | bin | trials | exact trace | states, strict | states, lenient |
|---|---|---|---|---|---|---|
| Gemma-26B | no tools | 1–5 | 63 | 49.2 [20.8, 74.7] | 52.9 [25.9, 77.8] | 63.9 [36.0, 87.8] |
| Gemma-26B | no tools | 6–10 | 81 | 50.6 [29.0, 68.5] | 61.1 [39.3, 77.3] | 69.9 [49.3, 85.1] |
| Gemma-26B | no tools | 11–20 | 57 | 24.6 [8.8, 45.1] | 33.5 [16.6, 55.2] | 60.8 [43.1, 77.7] |
| Gemma-26B | no tools | 21–40 | 51 | 17.6 [0.0, 39.2] | 19.6 [0.0, 42.6] | 38.5 [15.4, 66.4] |
| Gemma-26B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 3.7 [0.0, 7.9] | 28.7 [5.1, 56.0] |
| Gemma-26B | tools, plain | 1–5 | 63 | 44.4 [27.8, 64.9] | 52.5 [35.8, 73.1] | 52.5 [35.8, 73.1] |
| Gemma-26B | tools, plain | 6–10 | 81 | 28.4 [11.5, 45.3] | 36.1 [20.6, 50.9] | 36.1 [20.6, 50.9] |
| Gemma-26B | tools, plain | 11–20 | 57 | 3.5 [0.0, 12.5] | 6.7 [0.0, 18.1] | 8.2 [0.0, 21.7] |
| Gemma-26B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 5.6 [0.0, 12.7] | 6.7 [0.0, 15.5] |
| Gemma-26B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Gemma-26B | tools, steered | 1–5 | 63 | 42.9 [27.8, 61.4] | 52.3 [41.0, 65.9] | 52.3 [41.0, 65.9] |
| Gemma-26B | tools, steered | 6–10 | 81 | 22.2 [5.1, 41.7] | 31.4 [15.3, 49.1] | 31.7 [15.7, 49.3] |
| Gemma-26B | tools, steered | 11–20 | 57 | 5.3 [0.0, 18.8] | 8.6 [0.0, 23.6] | 8.8 [0.2, 23.8] |
| Gemma-26B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 4.8 [0.0, 11.6] | 4.8 [0.0, 11.6] |
| Gemma-26B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.5-9B | no tools | 1–5 | 63 | 14.3 [6.3, 26.2] | 21.9 [12.5, 32.7] | 21.9 [12.5, 32.7] |
| Qwen3.5-9B | no tools | 6–10 | 81 | 32.1 [12.7, 46.3] | 34.4 [16.5, 47.5] | 37.3 [20.9, 49.1] |
| Qwen3.5-9B | no tools | 11–20 | 57 | 5.3 [0.0, 13.3] | 8.7 [2.2, 17.3] | 20.0 [10.2, 29.5] |
| Qwen3.5-9B | no tools | 21–40 | 51 | 0.0 [0.0, 0.0] | 0.7 [0.1, 1.2] | 3.6 [1.6, 6.1] |
| Qwen3.5-9B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 2.9 [0.0, 6.4] | 5.8 [0.0, 12.8] |
| Qwen3.5-9B | tools, plain | 1–5 | 63 | 54.0 [27.5, 79.6] | 67.9 [49.7, 86.0] | 67.9 [49.7, 86.0] |
| Qwen3.5-9B | tools, plain | 6–10 | 81 | 27.2 [10.0, 44.4] | 45.3 [26.6, 63.5] | 45.9 [27.7, 63.6] |
| Qwen3.5-9B | tools, plain | 11–20 | 57 | 5.3 [0.0, 14.8] | 8.1 [2.2, 17.5] | 8.6 [2.3, 18.2] |
| Qwen3.5-9B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 6.3 [0.9, 14.9] | 6.3 [0.9, 14.9] |
| Qwen3.5-9B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.1 [0.0, 0.3] | 0.1 [0.0, 0.3] |
| Qwen3.5-9B | tools, steered | 1–5 | 63 | 38.1 [20.5, 57.4] | 46.7 [34.8, 60.5] | 46.7 [34.8, 60.5] |
| Qwen3.5-9B | tools, steered | 6–10 | 81 | 28.4 [8.7, 48.6] | 36.9 [18.0, 56.3] | 37.5 [19.1, 56.4] |
| Qwen3.5-9B | tools, steered | 11–20 | 57 | 1.8 [0.0, 6.2] | 2.8 [0.0, 7.8] | 2.8 [0.0, 7.8] |
| Qwen3.5-9B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 0.7 [0.0, 1.9] | 0.7 [0.0, 1.9] |
| Qwen3.5-9B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | no tools | 1–5 | 63 | 66.7 [40.3, 90.3] | 72.2 [47.4, 94.1] | 72.4 [47.7, 94.4] |
| Qwen3.6-35B | no tools | 6–10 | 81 | 65.4 [44.0, 81.8] | 74.2 [54.9, 88.4] | 79.0 [65.3, 89.8] |
| Qwen3.6-35B | no tools | 11–20 | 57 | 15.8 [4.3, 29.4] | 24.3 [10.6, 40.7] | 56.1 [43.9, 67.6] |
| Qwen3.6-35B | no tools | 21–40 | 51 | 3.9 [0.0, 9.3] | 7.7 [0.0, 22.6] | 25.5 [7.2, 47.6] |
| Qwen3.6-35B | no tools | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 17.8 [0.5, 37.9] |
| Qwen3.6-35B | tools, plain | 1–5 | 63 | 73.0 [58.3, 88.5] | 84.1 [73.2, 93.3] | 84.1 [73.2, 93.3] |
| Qwen3.6-35B | tools, plain | 6–10 | 81 | 50.6 [25.0, 74.4] | 61.2 [39.3, 81.0] | 62.5 [41.8, 81.2] |
| Qwen3.6-35B | tools, plain | 11–20 | 57 | 7.0 [0.0, 19.0] | 7.6 [0.0, 19.6] | 8.0 [0.5, 20.0] |
| Qwen3.6-35B | tools, plain | 21–40 | 51 | 0.0 [0.0, 0.0] | 5.2 [0.0, 17.4] | 7.4 [0.0, 19.5] |
| Qwen3.6-35B | tools, plain | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |
| Qwen3.6-35B | tools, steered | 1–5 | 63 | 77.8 [58.9, 96.7] | 87.5 [76.7, 97.9] | 87.5 [76.7, 97.9] |
| Qwen3.6-35B | tools, steered | 6–10 | 81 | 54.3 [27.2, 77.4] | 65.9 [44.7, 84.2] | 66.6 [46.1, 84.3] |
| Qwen3.6-35B | tools, steered | 11–20 | 57 | 7.0 [0.0, 19.0] | 9.9 [1.0, 23.6] | 9.9 [1.0, 23.6] |
| Qwen3.6-35B | tools, steered | 21–40 | 51 | 0.0 [0.0, 0.0] | 9.1 [0.0, 20.8] | 9.1 [0.0, 20.8] |
| Qwen3.6-35B | tools, steered | 41+ | 30 | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] | 0.0 [0.0, 0.0] |

#### Plan length of the valid delivered plans

| model | arm | valid plans | mean length | mean reference | median ratio | shorter / equal / longer | max ratio | same length as the tool's plan |
|---|---|---|---|---|---|---|---|---|
| Gemma-26B | no tools | 174 / 300 | 11.17 | 14.14 | 1.00 | 51 / 94 / 29 | 1.67 | 0 / 0 |
| Gemma-26B | tools, plain | 282 / 300 | 16.92 | 16.90 | 1.00 | 5 / 261 / 16 | 1.11 | 274 / 282 |
| Gemma-26B | tools, steered | 284 / 300 | 17.62 | 17.61 | 1.00 | 6 / 264 / 14 | 1.07 | 276 / 284 |
| Qwen3.5-9B | no tools | 124 / 300 | 10.22 | 12.75 | 1.00 | 35 / 68 / 21 | 2.30 | 0 / 0 |
| Qwen3.5-9B | tools, plain | 275 / 300 | 15.47 | 15.48 | 1.00 | 7 / 260 / 8 | 1.11 | 272 / 275 |
| Qwen3.5-9B | tools, steered | 271 / 300 | 15.87 | 15.89 | 1.00 | 8 / 256 / 7 | 1.13 | 267 / 271 |
| Qwen3.6-35B | no tools | 205 / 300 | 13.56 | 15.09 | 1.00 | 56 / 110 / 39 | 2.09 | 0 / 0 |
| Qwen3.6-35B | tools, plain | 238 / 300 | 15.29 | 15.17 | 1.00 | 13 / 217 / 8 | 1.69 | 216 / 220 |
| Qwen3.6-35B | tools, steered | 270 / 300 | 15.97 | 15.99 | 1.00 | 5 / 258 / 7 | 1.07 | 265 / 270 |
<!-- END GENERATED: RQ1-MATCHED-METRICS -->

## nt-ster H4 — steering falsification control (CLOSED 2026-08-29; IN TEX 2026-09-12/13, `paper/aaai27` `6027d68` + `7c0502a`, pushed + Overleaf `2ab9bb5`)

Provenance for all rows: `reference/ntster_h4_final_readout_20260829.md`.
Design of record: `reference/ntster_h4_prereg.md`. Executed deviations: its §9.1.

**Paper-level branch = PASS** — all six units PASS, all 8 ELIGIBLE task cells
EQUIVALENT. Surface = delivered on **determinate** rows (censored rows excluded and
bounded, §2.3(C)), margin ±5pp, 90% clustered intervals, governing interval = the wider
of the domain (k=20) and size-weighted problem (realized k=220) clusterings.

**REVISED 2026-08-30** after the PR #96 correctness review (prereg §9.2 deviations
3–9): the code was fixed and re-frozen and every figure regenerated. Verdicts
unchanged; every Δ̂, rate and MDE below is the corrected value — the pre-revision
values (−3.03 4B, MDE 6.47–6.80/7.11, factorial +0.83/−0.00, "mechanism VOID",
4B simulate −14.00) are all stale, do not quote them.

| figure | **quote this** | line | do NOT quote |
|---|---|---|---|
| the attribution, matched cell | gemma `validate_plan` `think=off`: **+72.0pp with tools vs +0.63pp [−0.46, +1.73] without** | L64-65 | — *(this is the sentence the control exists to license; bit-identical across the 08-30 revision)* |
| Qwen3.5:4B off | **−1.07 [−2.32, +0.17]**, 60.32 → 58.75% | L36 | −3.03 [−4.83, −1.23] (pre-revision estimator) |
| Qwen3.5:9B off | **+1.25 [+0.01, +2.50]**, 65.58 → 66.71% | L37 | −0.18 [−1.89, +1.52] (pre-revision) |
| Qwen3.5:9B on | **+1.87 [+0.69, +3.06]**, 69.71 → 71.68% | L38 | +1.83 [−0.28, +3.94] (pre-revision); the 08-22 reading — **void**, 0% success |
| gemma4:26b-a4b off | **+0.53 [−0.29, +1.36]**, 77.83 → 78.33% | L39 | +0.52 [−0.95, +1.99] (pre-revision) |
| qwen3.6:35b off | **+0.16 [−0.89, +1.21]**, 78.05 → 77.98% | L40 | +1.34 [−0.40, +3.08] (pre-revision) |
| qwen3.6:35b on | **−0.46 [−1.33, +0.42]**, 83.57 → 83.11% | L41 | +0.49 [−1.37, +2.35] (pre-revision); the 08-22 reading — **void** |
| realized MDE | **5.82–6.25pp** per unit | L21-28 | 6.47–6.80 (stale, and it was wrong even pre-revision — the true pre-revision range was 6.47–7.11) |
| §4(b) factorial interaction | 9B **+8.12 [+4.61, +11.63]** (replicated; Δ_wt +8.54, Δ_nt +1.87, May ref +11.38) · 35b **+2.62 [+0.74, +4.50]** (excludes 0, sign-mismatch vs a −0.11pp May reference; Δ_wt +2.05, Δ_nt −0.47) — clause **DROPS**; matched fixtures **3,765** (9B, 788 dropped) / **4,417** (35b, 143 dropped); per-task validate_plan interaction (descriptive, no clause authority) 9B **+15.01 [+9.01, +21.00]**, 35b **+2.78 [+0.11, +5.44]** — IN TEX 2026-09-13 as the appendix "Within-corpus factorial diagnostic" | L367-368; frozen `ntster_factorial.md` (checkpoint) | +0.83 / −0.00 "neither excludes zero" (pre-revision, censored-as-success on both legs) |
| paper-level branch | **PASS** | L17 | **INCONCLUSIVE** — the 08-22 partial reading, when the two on-mode cells were void |

**Two use constraints.**

- **§5's PASS sentence does NOT carry the "replicated attribution" clause.** 9B now
  fully replicates and both interactions exclude zero, but 35b fails the sign-match half
  of the criterion against an essentially null (−0.11pp) May reference, so the
  pre-registered per-model conjunction is not met and the clause is *removed*, not
  weakened. The corrected factorial is directionally consistent with the attribution,
  which in any case rests on the matched cell above. **Tex wording (Omer, 2026-09-13):**
  the body says "All six pooled units and all eight eligible task cells met the ±5pp
  equivalence criterion; excluded task cells remain unresolved" and "This supports the
  interpretation that steering acts through tool use in the matched Gemma cell" — no
  stronger causal sentence; the 5 + half-width quantity is quoted only as the registered
  threshold for declaring non-equivalence (never as measurement resolution), and no
  sentence says tighter intervals make equivalence harder.
- **The mechanism decomposition is VALID after the 08-30 revision** (the shipped "VOID,
  APPARATUS 13.8–36.0%" was an artifact of reading fields the overlay lacks; true
  APPARATUS = 0.00% everywhere). No label is owed (no unit FAILs); component shares are
  descriptive only — readout §6.

Per-task cells labelled UNINFORMATIVE carry no verdict authority and must not be quoted
as steering effects. No NOT-EQUIVALENT label exists anywhere in the family after the
revision — the shipped 4B `simulate` −14.00 was largely the censoring artifact (true
determinate read −2.43 [−5.33, +0.47], INDETERMINATE).

### Tex cross-check rows (added 2026-09-12, Job 3)

Every figure below now appears in `paper/main.tex` (Results PASS paragraph, Limitations
note, Technical Appendix "The steering control" + `tab:ster-units` / `tab:ster-tasks` /
`tab:ster-drift`) and was not previously pinned in this block. The two appendix tables
were generated programmatically from the frozen report in
`checkpoints/ntster-h4-live/derived_reports.zip` (08-30 revised), not transcribed.

| figure | **quote this** | provenance | do NOT quote |
|---|---|---|---|
| unit anchor → steered, 1 dp (tex tables) | 4B off 60.3 → 58.8 · 9B off 65.6 → 66.7 · 9B on 69.7 → 71.7 · gemma off 77.8 → 78.3 · 35b off 78.0 → 78.0 · 35b on 83.6 → 83.1 | frozen report verdict vector | — |
| the 8 ELIGIBLE task cells (all EQUIVALENT) | 4B off vplan **−1.10 [−2.86, +0.66]**; 9B off vprob **+1.33 [−1.72, +4.39]**, vplan **+0.63 [−1.24, +2.50]**; 9B on vplan **+0.07 [−1.10, +1.23]**; gemma off vprob **−0.50 [−2.88, +1.88]**, vplan **+0.63 [−0.46, +1.73]**; 35b off vprob **+0.83 [−1.36, +3.02]**; 35b on vprob **+1.17 [−0.36, +2.70]** | readout §4; frozen report per-task tables | any UNINFORMATIVE cell as an effect |
| F gate ranges by task (anchor arm, max over 3 paraphrase pairs) | pooled **0.55–2.75**; solve **14.0–31.0** (UNINFORMATIVE ×6); simulate **5.56–36.33** (×6); validate_domain **5.00–14.17** (×6); validate_problem 1.0–6.5 (UNINFORMATIVE in 4B off 5.50, 9B on 6.50); validate_plan 0.6–2.5 (35b off/on UNINFORMATIVE by anchor > 90%: 90.5 / 92.6) | `ntster_f_gate.md` (checkpoint) | — |
| largest per-task movements (UNINFORMATIVE, no authority; tex quotes them as such) | gemma off simulate **+9.00 [+4.68, +13.32]**, F 36.33 (tex +9.0) · 9B on validate_domain **+10.28 [+3.30, +17.26]**, F 6.67 (tex +10.3) | readout §4 | either as a steering effect |
| censoring / pairing per unit | censored rows **105–152 (1.2–1.7%)**, all simulate; matched pairs **4,466–4,500** of 4,560 | readout §1 | — |
| drift check, Aug anchor − May canonical, think=off, 4 tasks, n=4,260/side | pooled 4B **+0.2** · 9B **+0.1** · gemma **+1.0** · 35b **+0.2**; per task 4B −1.0/+0.0/−0.5/+0.5, 9B −0.3/−0.3/+0.7/+0.1, gemma +2.7/+1.4/+2.8/+0.5, 35b +1.3/**+6.7**/−1.2/−0.4 (solve/vd/vp/vplan); 35b vd +6.7 sits at F 9.17 | readout §5; **recomputed 2026-09-12** from the checkpoint overlay + `results/sweep5v2-live` no-tools cells — matches to the decimal | simulate drift (unmeasurable, 500-char May storage) |
| void on-mode arm (parser ON, job 20392801) | **9,120/9,120** (35b) and **3,822/3,824** (9B) rows empty response; ~12,960 tok/row (tex "about 13K") | readout §2.1; prereg §9.1 dev 2 | — |
| on-mode rerun (parser OFF) vs June prediction | 9B **8.2% empty / 69.1% success** (pred. 8.8 / 68.4); 35b **3.9% / 82.5%** (pred. 4.1 / 82.0); format_parse_fail **0.0%** on all three validate_* tasks in all 4 on-mode arms | readout §2.1–2.2 | — |
| roster-gap with-tools think=off steering (tl-ster − tl-neut, mechanism layer, canonical) | 0.8B **+0.0** pooled · 4B **+6.9** pooled / **+9.6** vplan · 9B **+2.5** · gemma +47.4 / **+72.0** vplan · 35b +14.8 | prereg §9.1 dev 1; `archive/ntster/ntster_h4_partial_readout_20260822.md` §3 (deleted 2026-10-10, `git show 1fee730:<path>`); **recomputed 2026-09-12** from `results/sweep5v2-live/*_off_tools_all_minimal` — matches | — |

## Abstract — the four figures + the scale clause (verified 2026-09-18 for `paper/aaai27` `b27ef23` + `b045f07`)

> **Mark added 2026-11-25 (clean-up; nothing above or below is rewritten):** REPLACED. This block describes the abstract of September 2026 (four figures, the two-gate framing). The abstract was rewritten around the three research questions on 2026-11-22 (PR #139) and again on 2026-11-25 (PR #150), and Omer now writes it himself. The rule "nothing else may be added to the abstract without a row here" no longer holds. The rows stay as the record of how each figure was derived.

The abstract quotes exactly four numbers, one per role of the two-gate abstraction
(`reference/title_abstract_candidates.md` §5). Each was re-derived this session; nothing else
may be added to the abstract without a row here.

| abstract sentence | **quote this** | derivation | do NOT quote |
|---|---|---|---|
| frontier plan generation, unaided → with tool | **22–29% → 95%** (both tiers, delivered) | `pooled_e2e_table.csv`: solve tl-neut ok_strict 95/100 Sonnet and Haiku; nt-neut Haiku 22/100, Sonnet 86/300 = 28.7. Caveat (2026-11-09): the unaided figures use the stored grade, which the pyval case fault (ISS-027) lowers; under VAL they read Haiku 25.0 and Sonnet 32.7 (post hoc, "VAL on the Claude solve plans"). The 95% tool side agrees with VAL on every plan | the open-weight "+66 to +73 pp" lift (tool-verified; delivered cells censored/UNDECIDED) |
| invocation on plan checking, merely available → steered; correct when it calls | **21% → 94%; 99%** | `sweep5v2-live/slurm_vllm_gemma4_26b-a4b_off_tools_all_minimal/trials.jsonl`, validate_plan: called (`tool_selected`) 622/3000 = 20.7% (v11–13) vs 2808/3000 = 93.6% (v14–16); P(ok \| called) 617/622 = 99.2% (98.9% steered); 0 successes without a call | "−67 pp" as a success drop (mechanism layer; delivered ⟨6.6, 99.6⟩ UNDECIDED) |
| delivery gap by answer length, both frontier tiers | **≈0 on verdicts, 5 pp on plans, >33 pp on trajectories** | overlay table: vd/vp/vplan delivered vs tool-verified differ by ≤0.1 pp; solve 95 vs 100 = +5.0 both tiers; simulate Sonnet ⟨49, 62⟩ vs 99 (37–50), Haiku ⟨52, 64⟩ vs 97 (33–45) | any frontier simulate delivered *point* |
| PlanBench obfuscated (Mystery) benchmark, without → with tools | **0 → 72%** | `verify_promotion.py` ALL CHECKS PASS: NT 0/600, WT 431/600 = 71.8 [68.1, 75.3] | clean WT 69.7 (last-attempt) |
| scale clause (in the abstract since `b045f07`, after the PlanBench sentence) | **273,600 trials, five open-weight models, two corpora, anonymized domains as the contamination control** | Corpus scale block; advisor recommendation in paper_notes 2026-09-18 | 227k; "seven models"; any wording that folds in the 16,720 frontier trials |

## Benchmark fixtures — counts on the files under `domains/` (added 2026-12-10; counted for the review of that day; in tex as bullets in Tasks and Test Items and Scope of the Claims)

Provenance: counted on the 1,240 fixture files of this repository on 2026-12-10 (one-off
script in the session; file comparison by content, plan length by non-comment lines). No
model output is involved and no grade changes. The per-trial counts beside them are the
registered tables of the hosted frontier block above.

| figure | value | do NOT quote |
|---|---|---|
| valid-plan files that are distinct | **101 of 500**: the five `pNN_v1..v5.plan` of a problem hold the same plan in 99 of the 100 problems; one barman problem has two distinct plans. Classical domains included, though `domains/README.md` describes three planner strategies for them | "five different valid plans per problem"; "3,000 distinct validate_plan items" |
| broken-plan files that are distinct | **500 of 500** | |
| problems that are distinct | 100 of 100 (no duplicate `pNN.pddl` in a domain) | |
| invalid domains, by fault | **13 of 20** have an unbalanced parenthesis; **7 of 20** use a predicate that is not declared (barman, depots, rovers, counters, depot, farmland, sailing). One invalid domain per domain | "semantic domain faults" |
| invalid problems | five per domain, all changes of `p01.pddl` (the generator's six rules, `domains/README.md`) | |
| length of the first valid plan (`pNN_v1.plan`), 100 problems | 2 to 110 actions, **median 11.5**; 11 problems over 40 actions | as the planner's plan length in a given run (the run's plan can differ, ISS-029) |
| validate_domain trials per arm | 360 = **300 valid-input** (the valid domain once per problem, three wordings) **+ 60 invalid-input** (table "Hosted runs: verdict errors on the validation tasks"; `pddl_eval/runner.py`, the negative-domain job is emitted once per wording) | "360 domains" |

- **Reading that the review of 2026-12-10 got wrong and the frozen table corrects:** the
  frontier models' unaided misses on validate_domain are valid inputs called invalid (GPT
  81 of 300, Gemini 26, Haiku 31, Sonnet 1), not invalid inputs let through (4, 0, 7, 0 of
  60). So they are not explained by a lenient reading of the parenthesis faults.
- **Not computed:** the same split for the six hosted open models (their frozen output is
  outside the repository), and what the models object to in the valid files.

## Corpus scale

| figure | **quote this** | provenance | do NOT quote |
|---|---|---|---|
| open-weight trial count | **273,600** across two corpora, **five** open-weight models | `reference/title_abstract_candidates.md` §4 (L324) | **227k** — does not reproduce from disk; never pair any total with "seven models" |

`reference/journal_decisions_memo.md` still uses 227k in three places (§5, §8, and its revision
line); the memo carries a correction banner at its head. 273,600 = 5 models × 2
reasoning modes × 3 arms × 4,560 × 2 corpora.

## Run and query dates (added 2026-11-22; in tex, Models and Serving)

| what | dates | source |
|---|---|---|
| main sweep, canonical and renamed corpora (40 cells) | jobs **2026-05-24 to 2026-06-02** | `reference/serving_env_20260913.md` §2 |
| delivered rerun | **2026-10-03 to 2026-10-09** | run stamps in `results/delivered-rerun/*/summary_*.json`; `reference/delivered_rerun_prereg.md` §8 (freeze 10-03) and §8c (last cell completed 10-09) |
| Claude, unaided (Sonnet and Haiku canonical, Sonnet renamed) | queried **2026-06-25** | run stamps in `results/{sonnet,haiku}-frontier/sweep5v2` and `sonnet-frontier/sweep6`. The second stamp there, 2026-07-15, is a re-grade from the stored batch output, not a new query (`CHANGELOG.md` 2026-07-15) |
| Claude, with tools (both models); Haiku on the renamed corpus | queried **2026-07-12** | run stamps in `results/*-frontier/sweep5v2-with-tools`, `haiku-frontier/sweep6*` |
| Claude, PlanBench | **2026-08-01 to 2026-08-06** | `reference/planbench_wt_results_20260803.md` (with-tools run 08-01/02; the no-tools completion run 08-06) |
| Claude, output-budget probe | **2026-09-12** | `created_at` in `results/*-frontier/*budget64k/run_manifest.json` |

## Serving environment (audited 2026-09-13; tex `paper/aaai27` `4eb4751`, pushed 2026-09-14, Overleaf `d884bd3`)

Provenance for all rows: `reference/serving_env_20260913.md`.

| figure | **quote this** | do NOT quote |
|---|---|---|
| vLLM | **0.20.2** — container `vllm/vllm-openai:v0.20.2`, PyTorch 2.11.0+cu130, CUDA 13.0 runtime, Apptainer 1.4.5 | 0.22.0 as "the" version |
| host | Rocky Linux 9.7, kernel 5.14.0-611, NVIDIA driver 595.58.03 (driver CUDA API 13.2) | — |
| GPU / job | NVIDIA RTX 6000 Ada Generation **48 GB**, one per job, 6 CPU cores, 48 GB RAM | "48 GB and 96 GB" (pre-09-13 tex; no paper corpus ran on the 96 GB card) |
| cells served by vLLM 0.22.0 (2026-05-29 cache drift) | canonical: Qwen3.5-**4B off/on + 9B off/on** with-tools (4 cells, 36,480 trials); anonymized: Qwen3.5 0.8B off/on, 4B off/on, 9B off with-tools, 9B on for its first 7,240 rows, Gemma on with-tools. All no-tools, all Gemma/Qwen3.6 canonical, all later corpora: 0.20.2 | the 2026-05-31 "five cells, zero mixed" list (memory-only, superseded) |
| parser identity across 0.20.2 → 0.22.0 | `qwen3xml_tool_parser.py` and `qwen3_reasoning_parser.py` **byte-identical** (GitHub blob SHAs); `gemma4_tool_parser.py` **changed** (affects only the unquoted anon Gemma-on cell) | — |
| 0.20.2-vs-0.22.0 rerun check (Qwen3.5-0.8B off with-tools canonical, 9,120 vs 9,120) | pooled **+0.43 pp [−0.86, +1.71]**; 10/10 task×arm cells CI-overlapping; two 0.22.0 repeats differ by as much | as proof for the 4B/9B cells beyond "within run-to-run noise" |

## Single-tool suite — per-cell figures (generated, not transcribed)

The Job 2 block above pins every single-tool figure the prose quotes by value. The
remaining per-cell numbers (each model × task × arm × reasoning-mode success rate,
censoring bound and tool-verified count) are **deliberately not pinned row-by-row
here**: the tex draws them from one artifact and they are regenerated from it, never
copied from a deck, memo or earlier draft. Exception since 2026-10-27: the headline
models' thinking-off mechanism-layer and unaided cells are pinned in the Study 1 block,
generated from the scripts named there.

| what | **the one source** | how the tex gets it | do NOT quote |
|---|---|---|---|
| delivered rates (`ok_strict`), censoring bounds `⟨low, high⟩`, tool-verified counts (`tv_ok/tv_n`), every corpus × bank × arm | `results/derived/e2e_overlay/pooled_e2e_table.csv` (460 rows, 2026-09-12; the 2026-07-17 table, kept in `checkpoints/e2e-overlay/derived_reports.zip`, has 456), written by `.claude/skills/analyzer/scripts/e2e_pooled.py` over `results/derived/e2e_overlay/`; the paper's open-roster cells are the `sweep5v2-live` (+ `sweep6-live` twin) rows: `bank=neut` for arms `nt-neut` / `tl-neut`, `bank=ster` for arm `tl-ster` | figures: `paper/figures/make_paper_figures.py`, which reads the overlay JSONL through `e2e_overlay.load_e2e_cells`, the same aggregator used to generate the CSV; prose ranges and tables: `/verify-claims` against the same CSV | any per-cell number from `results/sweep5-cluster-20260530` (stale mirror), from the RQ decks (tool-verified surface, pre-reframe), or from `summary_*.json` `success_rate` (harness surface, not delivered) |
| availability verdicts (FAVORABLE / AGAINST / UNDECIDED), think=off, 25 cells | `reference/job2_delivered_reframe_worknote.md` §2 (the table) + §6 (the verbatim script that recomputes it from the CSV; rerun with `Z *= √2.7` for the design-effect check) | the scorecard verdict column and the "13/25 UNDECIDED" row above | the memo's 2/25 (mode-pooled) |
| invocation (CALL) rates | computed from the canonical `trials.jsonl` (`tool_selected` / `delegated` flags) by the figure generator; storage-exact in every corpus. The headline open-model rates, with domain-clustered intervals, are pinned in the Study 1 block (T2, T3) | funnel figure, mechanism-layer prose | the generator's Wilson interval as the uncertainty of a Study 1 rate (Study 1 block, "Intervals") |

Rule of thumb: a single-tool number that is not in the Job 2 block is re-derived from
the CSV (the §6 script or `/verify-claims`), not searched for in the docs.

## IPC 2026: VAL on the delivered plans (added 2026-12-14; post hoc, not registered)

Generator: `tools/reanalysis/ipc26_val_delivered.py` (run with the repo's `.venv` Python: `python -m tools.reanalysis.ipc26_val_delivered --out-dir DIR --jobs 5 --numbers`), over the stored rows of the six models (`results/ipc26-numeric`, local and git-ignored). It takes every trial that the frozen readout (`results/ipc26-numeric-readout/final-six-models-20261212/readout.json`) counts as delivered, re-extracts the graded plan text with the frozen code (`final_plan_lines` of `tools/hosted_runs/ipc26.py` (the frozen IPC 2026 code, kept local), i.e. `pddl_eval.scoring`), and runs KCL VAL on it as the frozen fallback ran it. It halts unless its delivered counts equal Table 2 and the readout, unless each re-extracted plan has the row's `delivered_plan_len` lines, and unless each domain and problem file has the sha256 the sidecar recorded. Calls no model; the paper's delivered counts stay the frozen ones (the tool validator, pddl-pyvalidator 0.1.5). Check of the set-up (by hand, 2026-12-14): 20 accepted plans drawn at random with their last action dropped were all rejected by VAL. **Reading:** VAL accepts 1,544 of the 1,546 delivered plans it can read; the 2 it rejects are Qwen3.5-35B no-tools answers on `onlycraft-sat`, whose action names are written with hyphens (`craft-plank`, `break`) where the domain has underscores (`CRAFT_PLANK`, `BREAK`); VAL reports "Bad plan description!". Not interpreted further; each model is its own corpus and nothing is pooled.

<!-- BEGIN GENERATED: IPC26-VAL-DELIVERED (do not edit by hand; rerun the generator) -->
Post hoc and descriptive (2026-12-14); not registered; no model called and no grade changed. KCL VAL (the registered fallback binary, sha256 `44a07d6d3b29…`, run as the frozen fallback ran it: `arch -x86_64 validate domain.pddl problem.pddl answer.plan`, no flags, so VAL's default tolerance; 600 s and 8 GB per plan) on the plan text of every trial that the frozen readout counts as delivered, re-extracted with the frozen code. `factory-robot` is not sent: VAL does not parse its domain. Each model is its own corpus.

#### IPC 2026: VAL on the delivered plans (plans)

| model | arm | delivered (paper) | delivered on the 12 sets VAL reads | VAL accepts | VAL rejects | VAL no verdict or time-out |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | no tools | 238 | 219 | 219 | 0 | 0 |
| GPT 6.2 Sol | plain | 238 | 219 | 219 | 0 | 0 |
| GPT 6.2 Sol | steered | 242 | 222 | 222 | 0 | 0 |
| Claude Sonnet 5.5 | no tools | 175 | 156 | 156 | 0 | 0 |
| Claude Sonnet 5.5 | plain | 159 | 139 | 139 | 0 | 0 |
| Claude Sonnet 5.5 | steered | 167 | 147 | 147 | 0 | 0 |
| Claude Haiku 5.5 | no tools | 126 | 109 | 109 | 0 | 0 |
| Claude Haiku 5.5 | plain | 108 | 90 | 90 | 0 | 0 |
| Claude Haiku 5.5 | steered | 97 | 82 | 82 | 0 | 0 |
| Qwen3.5-397B | no tools | 14 | 14 | 14 | 0 | 0 |
| Qwen3.5-397B | plain | 20 | 18 | 18 | 0 | 0 |
| Qwen3.5-397B | steered | 25 | 23 | 23 | 0 | 0 |
| Qwen3.5-122B | no tools | 5 | 5 | 5 | 0 | 0 |
| Qwen3.5-122B | plain | 45 | 43 | 43 | 0 | 0 |
| Qwen3.5-122B | steered | 22 | 22 | 22 | 0 | 0 |
| Qwen3.5-35B | no tools | 19 | 19 | 17 | 2 | 0 |
| Qwen3.5-35B | plain | 9 | 9 | 9 | 0 | 0 |
| Qwen3.5-35B | steered | 11 | 10 | 10 | 0 | 0 |

Plans sent to VAL: 1546; seconds per plan: median 0.02, longest 0.1. Wall time 9 s with 5 VAL processes.

**Rejected by VAL** (model, arm, set, instance, graded by, VAL's lines):

- Qwen3.5-35B, no tools, `onlycraft-sat`, `onlycraft-sat/P01_sat`, tool validator: Bad plan description!
- Qwen3.5-35B, no tools, `onlycraft-sat`, `onlycraft-sat/P07_sat`, tool validator: Bad plan description!
<!-- END GENERATED: IPC26-VAL-DELIVERED -->

## IPC 2026: the planner alone, instances solved within each time (added 2026-12-14; post hoc count of a run made before the trials)

Generator: `tools/reanalysis/ipc26_planner_times.py` (`python3 tools/reanalysis/ipc26_planner_times.py --numbers`), over the records of the planner-only run of 2026-12-05 (`external/ipc2026-numeric/runs/solve.jsonl`, local and not in git; notes log, 2026-12-05). No run with a longer limit was made (Omer, 2026-12-05: "Yes, keep 120 s"). For scale, the competition's report (Bonassi et al. 2026, arXiv 2612.01395, Sections 3.2 and 3.5.1, read 2026-12-14): Intel Xeon Gold 6138, 8 GB; agile 5 minutes, satisficing 30 minutes; ENHSP-NM 147 (agile, derived from "100 versus 147") and 164 (satisficing, stated); Panino 169 (agile, ranked first by IPC score); Panino-anytime 188 (satisficing, ranked first). ENHSP-NM is not our tool's configuration. **Reading:** 94 of the 99 instances are solved within 60 s; the count still rises near the limit, and past 120 s it is not known.

<!-- BEGIN GENERATED: IPC26-PLANNER-TIMES (do not edit by hand; rerun the generator) -->
Post hoc count (2026-12-14) of the planner-only run of 2026-12-05, made before any model ran on this benchmark; nothing graded. 260 instances of the 13 sets of the paper; every record is solved or at the limit of 120 s. Times as the planner reports them.

#### IPC 2026: instances that the planner alone solves within each time

| within (s) | 1 | 5 | 10 | 30 | 60 | 90 | 120 |
|---|---|---|---|---|---|---|---|
| instances solved | 42 | 58 | 62 | 85 | 94 | 96 | 99 |

Solved after 60 s: `gear-car/p08` 65.2 s, `rainbowttles-sat/p33` 69.0 s, `onlycraft-sat/P11_sat` 93.2 s, `gear-car/p09` 97.2 s, `gear-car/p10` 111.5 s.
<!-- END GENERATED: IPC26-PLANNER-TIMES -->

## IPC 2026: the portfolio gap, and what each LLM gave the planner (added 2026-12-17; planning data, post hoc)

Generator: `tools/reanalysis/ipc26_portfolio_gap.py` (`.venv/bin/python -m tools.reanalysis.ipc26_portfolio_gap --root results/ipc26-numeric --dataset external/ipc2026-numeric/dataset --numbers`), over the stored rows of the six models (local and git-ignored). Roadmap item 2. It halts unless the delivered counts and the counts of valid planner plans are the recorded ones. The intervals describe one answer per instance under the December setup; they are not a test.

<!-- BEGIN GENERATED: IPC26-PORTFOLIO-GAP (do not edit by hand; rerun the generator) -->
*Generated by `tools/reanalysis/ipc26_portfolio_gap.py`. Planning data from the stored answers of December 2026: post hoc, not registered, nothing graded again. 260 instances, one answer each. The planner alone solves 99 within 120 s, its limit inside the trials. Intervals: 95%, bootstrap over the 13 sets. Each LLM is its own corpus. The Qwen models ran in a 16,384-token window.*

#### IPC 2026: delivered plans with tools against what the LLM and the planner reach between them (instances)

| LLM | system message | LLM alone | LLM or planner alone | with tools | gap | interval | lost | new | gap without `2048` (240) | interval |
|---|---|---|---|---|---|---|---|---|---|---|
| GPT 6.2 Sol | plain | 238 | 242 | 238 | -4 | [-13, 6] | 11 | 7 | -1 | [-8, 8] |
| GPT 6.2 Sol | request | 238 | 242 | 242 | 0 | [-10, 10] | 7 | 7 | 3 | [-5, 11] |
| Claude Sonnet 5.5 | plain | 175 | 189 | 159 | -30 | [-56, -2] | 51 | 21 | -24 | [-49, 3] |
| Claude Sonnet 5.5 | request | 175 | 189 | 167 | -22 | [-47, 6] | 48 | 26 | -16 | [-39, 10] |
| Claude Haiku 5.5 | plain | 126 | 165 | 108 | -57 | [-100, -16] | 72 | 15 | -39 | [-69, -6] |
| Claude Haiku 5.5 | request | 126 | 165 | 97 | -68 | [-109, -32] | 81 | 13 | -49 | [-76, -22] |
| Qwen3.5-397B | plain | 14 | 104 | 20 | -84 | [-129, -44] | 85 | 1 | -64 | [-100, -34] |
| Qwen3.5-397B | request | 14 | 104 | 25 | -79 | [-126, -39] | 82 | 3 | -59 | [-96, -29] |
| Qwen3.5-122B | plain | 5 | 100 | 45 | -55 | [-100, -18] | 57 | 2 | -35 | [-63, -11] |
| Qwen3.5-122B | request | 5 | 100 | 22 | -78 | [-121, -41] | 79 | 1 | -58 | [-89, -32] |
| Qwen3.5-35B | plain | 19 | 112 | 9 | -103 | [-147, -63] | 104 | 1 | -83 | [-119, -51] |
| Qwen3.5-35B | request | 19 | 112 | 11 | -101 | [-146, -60] | 103 | 2 | -81 | [-118, -48] |

#### IPC 2026: the instances lost, by where the plan was lost

Each cell: no planner call / a call but no valid plan / a valid planner plan that the answer does not hold.

| LLM | system message | the planner alone solves it | only the LLM alone delivers it |
|---|---|---|---|
| GPT 6.2 Sol | plain | 6 / 0 / 0 | 3 / 2 / 0 |
| GPT 6.2 Sol | request | 0 / 5 / 0 | 0 / 1 / 1 |
| Claude Sonnet 5.5 | plain | 4 / 1 / 19 | 10 / 16 / 1 |
| Claude Sonnet 5.5 | request | 0 / 0 / 26 | 2 / 19 / 1 |
| Claude Haiku 5.5 | plain | 16 / 0 / 36 | 1 / 19 / 0 |
| Claude Haiku 5.5 | request | 7 / 0 / 44 | 0 / 30 / 0 |
| Qwen3.5-397B | plain | 29 / 0 / 51 | 0 / 5 / 0 |
| Qwen3.5-397B | request | 29 / 0 / 48 | 0 / 5 / 0 |
| Qwen3.5-122B | plain | 0 / 21 / 35 | 0 / 1 / 0 |
| Qwen3.5-122B | request | 5 / 19 / 54 | 0 / 1 / 0 |
| Qwen3.5-35B | plain | 54 / 25 / 14 | 6 / 5 / 0 |
| Qwen3.5-35B | request | 14 / 30 / 46 | 0 / 13 / 0 |

#### IPC 2026: delivered plans without and with tools, by whether the planner alone solves the instance

| LLM | system message | solves it (99): without | with | does not (161): without | with | interval of the difference on the 161 |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | plain | 95 | 93 | 143 | 145 | [-5, 10] |
| GPT 6.2 Sol | request | 95 | 94 | 143 | 148 | [-3, 13] |
| Claude Sonnet 5.5 | plain | 85 | 75 | 90 | 84 | [-28, 18] |
| Claude Sonnet 5.5 | request | 85 | 73 | 90 | 94 | [-19, 28] |
| Claude Haiku 5.5 | plain | 60 | 47 | 66 | 61 | [-24, 18] |
| Claude Haiku 5.5 | request | 60 | 48 | 66 | 49 | [-36, 2] |
| Qwen3.5-397B | plain | 9 | 19 | 5 | 1 | [-12, 0] |
| Qwen3.5-397B | request | 9 | 22 | 5 | 3 | [-14, 7] |
| Qwen3.5-122B | plain | 4 | 43 | 1 | 2 | [0, 3] |
| Qwen3.5-122B | request | 4 | 21 | 1 | 1 | [0, 0] |
| Qwen3.5-35B | plain | 6 | 6 | 13 | 3 | [-28, 0] |
| Qwen3.5-35B | request | 6 | 9 | 13 | 2 | [-36, 3] |

#### IPC 2026: what the planner was given (trials of 260, by the last call that returned a plan)

| LLM | system message | own files | changed, plan valid | changed, plan not valid | no plan back | no call |
|---|---|---|---|---|---|---|
| GPT 6.2 Sol | plain | 2 | 2 | 2 | 11 | 243 |
| GPT 6.2 Sol | request | 12 | 83 | 161 | 4 | 0 |
| Claude Sonnet 5.5 | plain | 78 | 7 | 4 | 118 | 53 |
| Claude Sonnet 5.5 | request | 100 | 2 | 10 | 145 | 3 |
| Claude Haiku 5.5 | plain | 78 | 1 | 6 | 131 | 44 |
| Claude Haiku 5.5 | request | 93 | 0 | 10 | 143 | 14 |
| Qwen3.5-397B | plain | 71 | 2 | 1 | 99 | 87 |
| Qwen3.5-397B | request | 71 | 1 | 4 | 103 | 81 |
| Qwen3.5-122B | plain | 80 | 1 | 2 | 177 | 0 |
| Qwen3.5-122B | request | 75 | 2 | 2 | 162 | 19 |
| Qwen3.5-35B | plain | 19 | 0 | 4 | 143 | 94 |
| Qwen3.5-35B | request | 56 | 1 | 4 | 173 | 26 |

Where the changed PDDL gave a plan that is not valid for the instance and the LLM still delivered a valid one, the planner's plan against the delivered one (shorter / same length / longer; the median of the planner's length over the delivered length), and the trials among them on instances that the LLM also delivers without tools: GPT 6.2 Sol, plain: 0 / 0 / 1, 1.66, 1 of 1; GPT 6.2 Sol, request: 98 / 36 / 14, 0.32, 142 of 148; Claude Sonnet 5.5, plain: 1 / 0 / 0, 0.02, 1 of 1; Claude Sonnet 5.5, request: 5 / 1 / 0, 0.07, 3 of 6; Claude Haiku 5.5, request: 2 / 0 / 0, 0.37, 1 of 2.

Planner calls that arrived without a domain, trials of the Qwen models, by whether the first such call was cut at the window or the answer cap (cut / not cut): Qwen3.5-397B, plain: 0 / 0; Qwen3.5-397B, request: 0 / 0; Qwen3.5-122B, plain: 62 / 0; Qwen3.5-122B, request: 61 / 0; Qwen3.5-35B, plain: 68 / 0; Qwen3.5-35B, request: 80 / 0.
<!-- END GENERATED: IPC26-PORTFOLIO-GAP -->
