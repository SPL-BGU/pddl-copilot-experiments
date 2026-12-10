---
name: analyzer
description: "Quick tables, plots and drift checks on cluster results folders, built for the May main sweep: aggregate summary JSONs, render sweep figures and the master pivot, compare an in-flight run against a baseline. Use for requests like plot results, aggregate summaries, compare sweeps, drift check, when the data is a cluster folder. Not for paper figures (those come from tools/reanalysis/) and not for the gateway runs, the paper's lead data. Read-only over results; cluster-ops gets results onto disk, this skill turns them into tables and figures."
argument-hint: [aggregate | plot | table | drift | observations]
---

> **Archived on 2026-12-10 (Omer).** This file was `.claude/skills/analyzer/SKILL.md` and is no longer loaded by sessions: it had not been used since 2026-11-26. Its scripts and data stay at `.claude/skills/analyzer/scripts/` and `.claude/skills/analyzer/data/`, because the paper figure generator, tests and frozen analyses import them from there. To use it again, move it back to its old path (`development/MOVES.md`).

> User asked for: $ARGUMENTS — pick the matching recipe below.

## Why this skill exists

**What these scripts cover.** They were built for the May main sweep (`results/sweep5v2-live`, `results/sweep6-live`), which is supplement material in the paper. Since 2026-12-05 the paper leads with the runs made through the gateway (`results/hosted-*`), and the cluster block follows (the October rerun, `results/delivered-rerun`, and the matched run). The paper's tables and figures for all of these come from frozen, registered code: the `hosted_*` generators under `tools/reanalysis/` for the gateway runs, `python -m tools.delivered_rerun.run` for the rerun, and the other generators under `tools/reanalysis/` (`development/NUMBERS.md` names the script behind each block). An analysis request that names no data means the gateway runs, not this skill. Use this skill for quick tables, plots and drift checks on a cluster results folder, and for the May sweep's supplement figures. Never use its output as a paper figure for the gateway runs, the rerun or the matched run.

**Skill boundary.** This skill is **read-only** over experiment state — it produces Markdown / PNG / CSV / TeX into output dirs under each results root and never edits `run_experiment.py`, sbatch scripts, or result JSONs. For queue queries, rsync, preflight, sacct postmortem, and destructive cleanup, delegate to the sibling `cluster-ops` skill.

## Conventions

All paths below are relative to the repo root `/Users/omereliyahu/personal/pddl-copilot-experiments`.

- **Results root**: a directory under `results/`. **Quote figures only from the corpora `development/NUMBERS.md` and `CLAUDE.md` name.** For the main sweep these are `results/sweep5v2-live` (public domains) and `results/sweep6-live` (renamed domains, the `*_sweep6` cells). For the gateway runs, the October rerun, the control and the matched run they are the run's own folder and its frozen readout. Corpora are never pooled. Any other sweep folder, including a dated sync folder written by `sync.sh`, is a working mirror and gives wrong numbers; never quote from one. (The old sync mirrors were moved out of the repo on 2026-10-10, see `development/MOVES.md`.) Each root contains one `slurm_vllm_<model>_<think>_<cond>[_<run-tag>]/` subdir per cell. Before quoting a headline figure, check `development/NUMBERS.md`.
- **Per-cell layout**: `summary_*.json` (aggregated single_task; the legacy `chains` array is always empty) is the canonical analysis input. `trials.jsonl` (per-trial JSONL, post 2026-05-01) is read by `drift_check.py` as a mid-sweep fallback when no `summary_*.json` exists yet.
- **Cell dirname shapes** (handled transparently by `parse_dirname`):
  - Cell-keyed (current, post 2026-05-01): `slurm_<model>_<think>_<cond>` — one dir per cell, resubmits accumulate timestamped summaries inside.
  - With-jobid (pre 2026-05-01): `slurm_<model>_<think>_<cond>_<jobid>` — one dir per submission.
  - Pre-think-axis legacy: `slurm_<model>_<cond>_<jobid>` — treated as `think=default` with a header warning.
- **Wilson 95% CIs** are the standard interval everywhere — never raw stderrs. Canonical impl: `pddl_eval.summary.wilson_ci`. `plot.py` and `drift_check.py` import it directly (each adds the repo root to `sys.path` once at import time so they remain runnable as standalone scripts from the repo root).

## Helper scripts (all live under `scripts/`)

### `scripts/aggregate.py` — summary.json → Markdown

Walks a results root, loads every `summary_*.json`, emits Markdown tables: single-task success-rate matrix and failure-reason totals.

```bash
python3 .claude/skills/analyzer/scripts/aggregate.py results/sweep5v2-live
```

**Always pass the root.** With no argument, `aggregate.py`, `plot.py` and `table.py` look for `results/cluster-*` or `results/full-cluster-run*`. Neither exists any more, so a no-argument call exits with an error. `plot_focused.py` defaults to `checkpoints/cluster-26042026`, which is also gone.

Legacy dirs (no `<think>` segment) are treated as `think=default` with a header warning.

### `scripts/plot.py` — sweep plots

Auto-discovers series from dir names + summary meta; dynamically builds the SERIES list. Five figures in `<root>/plots/` (figures 2 and 7 no longer exist; the numbering is kept):

- `fig1_single_task.png` — task × series success-rate bars with Wilson 95% CI whiskers
- `fig3_tool_selection.png` — classical vs numeric planner-selection rate on `solve`
- `fig4_failure_breakdown.png` — 1×5 grid of 100%-stacked failure-reason bars per task
- `fig5_domain_heatmap.png` — 1×5 heatmap grid, rows=series × cols=10 domains, cell=`k/n`
- `fig6_tool_adherence.png` — per-task `tool_selected_rate` with CI whiskers (with-tools only)

```bash
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live               # plots → <root>/plots/
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --group-by think
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --figs 1,4,5  # subset
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --no-ci       # drop CI whiskers
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --merge       # pooled (model, think) → plots/merged/
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --by-arm         # four-arm split → plots/by_arm/
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --by-arm --arms nt-neut,tl-neut  # tools vs no tools, plain wordings
python3 .claude/skills/analyzer/scripts/plot.py results/sweep5v2-live --by-arm --arms tl-neut,tl-ster  # steered vs plain wordings
```

`--figs` accepts `all` (default) or a comma list over `1, 3, 4, 5, 6` (passing `2` or `7` is a hard error). `--no-ci` disables error bars on figs 1, 6. `--merge` pools `tool_filter × prompt_style` into a single `tools_merged` series per `(model, think)` (counts summed, Wilson CIs recomputed on the pooled n); `no-tools` series pass through unchanged.

`--by-arm` (sweep-5 arm-aware mode) re-derives one series per `(cell, arm)` from each summary's `per_variant` dict. Arms come from `pddl_eval.summary.arm_for(with_tools, prompt_variant)`: `nt-neut` / `nt-ster` / `tl-neut` / `tl-ster` for sweep-5 (v11-v16); `nt-legacy` / `tl-legacy` for sweep-3/4 (v0-v10). Wilson CIs are recomputed on the pooled arm n. The `--arms` filter accepts a comma list of arm tags. Two pairs matter: `nt-neut,tl-neut` compares tools against no tools on the same plain wordings, and `tl-neut,tl-ster` compares the steered wordings against the plain ones (the prompt-bank design, `development/reference/sweep_prompt_bank_design.md` §0, calls these H1 and H2). `fig4` (failure breakdown) auto-skips under `--by-arm` because per-variant cells in `summary_*.json` don't carry arm-tagged FR counts — use `build_deck.py` / `plot_focused.py` (which read trials.jsonl directly) for per-arm FR breakdowns.

### `scripts/plot_focused.py` — supervisor-friendly subset

Companion to `plot.py`: each focused figure answers ONE question with at most two bars per model. Outputs to `<root>/plots/focused/`.

```bash
python3 .claude/skills/analyzer/scripts/plot_focused.py results/sweep5v2-live
python3 .claude/skills/analyzer/scripts/plot_focused.py <root> --figs 1,5,7
python3 .claude/skills/analyzer/scripts/plot_focused.py <root> --figs h1   # tools vs no tools, plain wordings
```

`--figs h1` (the option keeps its old name) renders the tools-versus-no-tools comparison per task: two bars per model (nt-neut vs tl-neut on `result_correct`) at byte-identical prompt content. Skipped silently on sweep-3/4 corpora (no v11-v13 records). For steered against plain wordings use the build_deck path or `plot.py --by-arm --arms tl-neut,tl-ster` (that panel lives in plot.py because it carries the FR_WRONG_TOOL secondary outcome).

### `scripts/table.py` — master pivot (md + csv + tex)

One large pivot per run root covering all measured axes. Rows: `(model, think, tool_filter, prompt_style, cond, arm, host, jobid)` — one per `(cell × arm)` so the sweep-5 four-arm matrix reads directly as 3 rows per `(model, think)` for a main-only sweep (nt-neut + tl-neut + tl-ster) or 4 with the control. Wilson 95% CIs are recomputed on the arm-pooled n. Columns: per-task `{succ% [lo–hi], tool_sel%, trunc%, out-med}` × 5 tasks + ST-mean + total n. `out-med` is the output-token median (n-weighted across the arm's variants — see CHANGELOG 2026-05-24). The `.tex` output uses `booktabs` + `\multicolumn` group headers. It is a working table, not a paper table: the paper's table rows come from the generators in `tools/reanalysis/`; the `.csv` flattens CI cells to three columns per task (`_succ`, `_ci_lo`, `_ci_hi`) and adds `_out_med`.

Sweep-3/4 corpora collapse to `*-legacy` arm rows, so the table renders unchanged from pre-arm-axis times (one row per cell, arm=`nt-legacy` or `tl-legacy`).

```bash
python3 .claude/skills/analyzer/scripts/table.py results/sweep5v2-live
python3 .claude/skills/analyzer/scripts/table.py results/sweep5v2-live --formats md,csv
python3 .claude/skills/analyzer/scripts/table.py results/sweep5v2-live --out /tmp/tables
python3 .claude/skills/analyzer/scripts/table.py results/sweep5v2-live --e2e        # + e2e-strict column
python3 .claude/skills/analyzer/scripts/table.py results/iss024d-e2e-live --run-tag iss024d-e2e --e2e
```

Reuses `parse_dirname` / `load_summaries` / `host_tag` from `aggregate.py` (same dir).

**`--e2e`:** joins the delivered-answer overlay
(`results/derived/e2e_overlay/<root-name>/`, built by `tools/e2e_regrade.py`)
and inserts an `e2e-strict` column after each task's `succ%`. Exact cells
render `62 [58.1–64.3]` (Wilson CI); snapshot-censored cells render bounds
`a–b (ck/n)`. In tools arms `succ%` is tool-verified, so `succ%` vs
`e2e-strict` reads directly as the tool-call-vs-delivered gap. The join is
aggregated once in `scripts/e2e_overlay.py` (shared, single source — see
below); `--e2e-overlay DIR` overrides the overlay root. With the flag off the table is
byte-identical to the table without the e2e column.
`--run-tag TAG` selects run-tagged corpora (default: untagged cells only).

### `scripts/e2e_overlay.py` + `scripts/e2e_pooled.py` — delivered-answer (e2e) layer

`e2e_overlay.load_e2e_cells(corpus, overlay_root)` is the ONLY sanctioned
reader of `results/derived/e2e_overlay/` aggregates — every builder that
shows e2e numbers must go through it so the overlay stays one rule set
(D7/D7b, `e2e_strict` headline; grading itself lives in
`tools/e2e_regrade.py`, never here). Cells are keyed
`(model, think, cond, run_tag, arm, task)` and carry structured
`{n, ok, cens, low, high, exact, tv_ok, tv_n}` — bounds stay numeric until
render time (`fmt_e2e`). Frontier corpora (non-`slurm_*` cell names like
`sweep5v2-with-tools`) map to model=corpus-name with the prompt-corpus
prefix in `run_tag`, so canonical and anon cells cannot pool.

`e2e_pooled.py` renders the corrected pooled table — all overlay corpora,
one block per corpus, neutral bank primary + steered section marked
diagnostic-only — to
`results/derived/e2e_overlay/pooled_e2e_table.{md,csv}`:

```bash
python3 .claude/skills/analyzer/scripts/e2e_pooled.py            # defaults
python3 .claude/skills/analyzer/scripts/e2e_pooled.py --out /tmp # elsewhere
```

Its `IN_FLIGHT` dict lists runs that are still pending, so their blocks carry a banner.
Leave it empty unless a run is in flight.

### `scripts/filter_variants.py` — restrict trials.jsonl to a prompt-variant set

When the on-cluster `trials.jsonl` files mix variants across sweeps (e.g. sweep-5 cells resumed sweep-4 in place; v5/v6/v7 carry-over rows sit alongside v11..v16, and the sweep-5 control `(no-tools × v14-16)` lands in the same no-tools cell dirs as the main sweep), this script projects to one variant set and regenerates `summary_*.json` + `single_task_*.json` per cell into a fresh synthetic results root. Cell dirs whose names contain retired-axis substrings (`per-task`, `guided`) are skipped automatically. `--min-out` gates cells below a kept-trial threshold so partials don't enter a published checkpoint.

**Sweep-5 split is explicit, not implicit.** The `--arm` flag is the ergonomic front door: `--arm neutral` (v11-13, the plain wordings), `--arm steered` (v14-16, the steered wordings and the no-tools steered control), `--arm both` (default) for the full active set. Per-arm cells complete at 4560 trials; the with-tools full-active cell completes at 9120 (3 variants per arm × 1520 trials/variant × 2 arms = 9120).

```bash
# Sweep-5 full active set (default --arm both); useful for getting all rows
# in one place. Apply the --arm filters below for per-arm checkpoints.
python3 .claude/skills/analyzer/scripts/filter_variants.py \
    --src <sync-dir> --dst <name>-main \
    --model-glob 'slurm_vllm_*'

# Plain wordings only (byte-identical prompt across no-tools and
# with-tools, the tools-versus-no-tools comparison):
python3 .claude/skills/analyzer/scripts/filter_variants.py \
    --src <sync-dir> --dst <name>-neutral \
    --model-glob 'slurm_vllm_*' --arm neutral --min-out 4560

# Steered wordings only (the steering effect within with-tools; also use
# this filter to extract the no-tools steered control if its trials were
# merged into the main no-tools dirs):
python3 .claude/skills/analyzer/scripts/filter_variants.py \
    --src <sync-dir> --dst <name>-steered \
    --model-glob 'slurm_vllm_*' --arm steered --min-out 4560
```

For other variant sets, pass `--variants` explicitly; the `--arm` presets only encode
the sweep-5 indices (v11-16).

`filter_variants.py` writes into an existing `--dst` without wiping it, so move or delete
an old destination first. It also stops on a cell folder that has no `trials.jsonl`
yet; move that folder out of the source before running.

### `scripts/build_deck.py` — render a PPTX deck from a filtered root

Reads a small `deck_config.py` (model order, captions, results path) and writes a self-contained ~16-slide deck on a sweep-5 corpus (~14 slides on a sweep-3/4 replay — the two arm-comparison slides are skipped when the relevant arms are absent): success-by-arm (off/on), a tools-versus-no-tools slide (nt-neut vs tl-neut on result_correct at byte-identical prompts), a steered-versus-plain slide (tl-neut vs tl-ster on tool_selected with FR_WRONG_TOOL share annotation), tool-selection per task, tool-selection vs successful-tool-use, confusion-matrix grids (nt-neut), validation-metric tables, simulate failure-proof slides, output-token note + 7 output-token slides (input tokens dropped 2026-05-24), and 2 latency slides. Chart functions and slide order are baked into the script — per-checkpoint customization is config-only. The deck's figures are main-sweep run-time grades; per-cell numbers are never copied from a deck into the paper (`development/NUMBERS.md`). See `checkpoints/sweep5v2-live/deck_config.py` for the worked example (`checkpoints/sweep6-live/deck_config.py` is the anonymized-corpus twin).

**Arm-axis behavior.** `build_deck.py` re-keys each cell's trials.jsonl into `(model, think, arm)` buckets via `pddl_eval.summary.arm_for()`. A sweep-5 `tools_all_minimal` dir splits into two arm buckets (`tl-neut` from v11-13, `tl-ster` from v14-16); a sweep-3/4 dir collapses into one `tl-legacy` bucket. `ARM_ORDER` is derived from data unless the deck_config sets it explicitly; empty arms are dropped (no reserved slot). Input tokens are no longer plotted — `TOKEN_NOTE_BULLETS` documents the policy and the 2-turn structural multiplier.

```bash
python3 .claude/skills/analyzer/scripts/build_deck.py \
    --config checkpoints/<name>/deck_config.py \
    --out    checkpoints/<name>/pddl_copilot_<name>.pptx     # --out overrides config.OUT_PPTX
```

**Run-tag handling (only `table.py` takes `--run-tag`).**
The cell-name parsers (`_constants.parse_dirname_*`) now understand a trailing
run-tag (`slurm_vllm_..._<cond>_<runtag>`, e.g. `_sweep5v2` / `_iss024d-e2e`)
and return it as `run_tag`. `iter_cells` filters on it: the default keeps only
untagged cells (differently-tagged dirs are distinct corpora and must never
pool), `run_tag="<tag>"` selects one corpus, `run_tag="*"` disables the filter.
`table.py` exposes this as `--run-tag`. `build_deck.py` / `plot.py` /
`plot_focused.py` do NOT plumb it yet — for decks/plots over a tagged corpus,
either strip the tag from the (synthetic, post-`filter_variants`) dst dirnames
as before, or plumb `run_tag` through the loader you need:

```bash
for d in results/<root>/slurm_vllm_*; do mv "$d" "$(echo "$d" | sed -E 's/_(sweep5v2|sweep6)$//')"; done
```

### `scripts/build_compare_deck.py` — canonical-vs-anon contamination deck

Compares **two** filtered roots (a canonical corpus vs an anonymised one) cell-by-cell over `(model, think, arm, task)` and renders the canonical−anon success delta: a Δ heatmap per think, per-task paired bars (canonical vs anon, Wilson CIs, `*` = CI-disjoint), and an ST-mean summary table. Imports `build_deck`'s `load_all` / `task_success_rate` so the metric is byte-identical to the per-experiment decks. Metric is the runner-scored `success` (each trial judged against its OWN corpus's ground truth) — never re-derive `truth_for` on the anon side, which renames `problem_name`/`plan_label`. Δ>0 = canonical advantage = consistent with memorisation of the non-anonymised domains; the clean probe is the `nt-neut` arm (with-tools arms can still carry an edge — read the failure-reason split before attributing it to leakage). Dumps the matched / canonical-only / anon-only `(model, think, arm)` key sets to stdout so silent mispairing surfaces. No config module — driven entirely by CLI args.

```bash
python3 .claude/skills/analyzer/scripts/build_compare_deck.py \
    --canon results/sweep5v2-live --anon results/sweep6-live \
    --out   checkpoints/contamination-live/pddl_copilot_contamination_live.pptx \
    --canon-label "canonical (sweep-5v2)" --anon-label "anon (sweep-6)" --min-n 50
```

### `scripts/drift_check.py` — flag cells diverging from a baseline

Compares a `--current` results root (in-flight or finished) against a `--baseline` root, aligns per-cell rows by `(model, think, cond, task)`, and flags any cell where the current point estimate falls outside the baseline's Wilson 95% CI. For each current cell, prefers the latest `summary_*.json`; falls back to aggregating `trials.jsonl` so mid-sweep cells (no `save_results` yet) still surface a current estimate.

```bash
python3 .claude/skills/analyzer/scripts/drift_check.py \
    --baseline results/sweep5v2-live \
    --current  results/<synced-dir>

# Bound to specific tasks:
python3 .claude/skills/analyzer/scripts/drift_check.py --baseline ... --current ... \
    --tasks solve validate_plan

# Suppress the "no drift detected" note (only print drifted rows):
python3 .claude/skills/analyzer/scripts/drift_check.py --baseline ... --current ... --quiet
```

Exit code is `1` if any `direction=below` rows surface (current notably worse than baseline), `0` otherwise. Use this in scripted gating.

## Recipes

### "Sync, aggregate, plot, table"

The standard end-of-sweep flow. Step 1 lives in `cluster-ops`; the rest in this skill.

1. `bash .claude/skills/cluster-ops/scripts/sync.sh results/<run-tag>-sync-<today>` — rsync into a working mirror (with no argument the script writes `results/cluster-sync-<today>/`; prefer naming the folder after the run tag).
2. `python3 .claude/skills/analyzer/scripts/aggregate.py <that-dir>` — print success-rate tables.
3. `python3 .claude/skills/analyzer/scripts/plot.py <that-dir>` — write the 5 PNG figures (fig 1, 3, 4, 5, 6).
4. `python3 .claude/skills/analyzer/scripts/table.py <that-dir>` — write `tables/master.{md,csv,tex}`, a working pivot. Paper tables come from `tools/reanalysis/`.
5. (Optional) `bash .claude/skills/cluster-ops/scripts/postmortem.sh` — sacct memory headroom; surface OOMs / near-`--time` jobs.
6. Report to user with the plot paths and 3–5 key numbers from the aggregate table. Compare against the frozen values in `development/NUMBERS.md`, never against a dated sync folder or the old arXiv paper.

### "Checkpoint a sweep (in-flight or finished)"

End-to-end recipe that turns a cluster sync into a tracked `checkpoints/<name>/` artifact bundle: per-model trial zips, master pivot, plots, deck. This is the recipe the main sweep's checkpoints were built with. The rerun's checkpoint has its own layout (`checkpoints/delivered-rerun/README.md`).

Variables: `<sync>` = synced cluster dirname; `<name>` = checkpoint name; `<variants>` = the prompt-variant ids the run used (sweep-5 bank: `11,12,13,14,15,16`).

```bash
# 1. Sync from cluster
bash .claude/skills/cluster-ops/scripts/sync.sh results/<sync>

# 2. Filter to active variants + regen summaries. Sweep-5 has asymmetric
#    completion thresholds within a single dir: a complete with-tools cell
#    holds v11-13 (4560 trials) AND v14-16 (4560), so `--arm both` +
#    `--min-out 4560` would admit half-finished cells (4560-9119 trials).
#    Run the filter TWICE — once per arm with uniform 4560 — and merge
#    the resulting roots, or analyze the two arms independently.
python3 .claude/skills/analyzer/scripts/filter_variants.py \
    --src <sync> --dst <name>-neutral \
    --model-glob 'slurm_vllm_*' --arm neutral --min-out 4560
python3 .claude/skills/analyzer/scripts/filter_variants.py \
    --src <sync> --dst <name>-steered \
    --model-glob 'slurm_vllm_*' --arm steered --min-out 4560

# 3. Aggregate / plot / table on EACH filtered root. Repeat for <name>-neutral
#    and <name>-steered (steps below shown for one — substitute the other to
#    produce the paired checkpoint).
mkdir -p checkpoints/<name>/{plots,tables}
python3 .claude/skills/analyzer/scripts/aggregate.py     results/<name> > checkpoints/<name>/aggregate.md
python3 .claude/skills/analyzer/scripts/plot.py          results/<name>
python3 .claude/skills/analyzer/scripts/plot_focused.py  results/<name>
python3 .claude/skills/analyzer/scripts/table.py         results/<name>
cp -r results/<name>/plots/* checkpoints/<name>/plots/
cp    results/<name>/tables/* checkpoints/<name>/tables/

# 4. One trials.zip per model (sweep-4+ rule)
for model in $(ls results/<name> | sed -E 's/^slurm_(vllm_)?(.+)_(on|off)_.*$/\2/' | sort -u); do
    safe=$(echo "$model" | tr ':' '_' | tr '-' '_')
    (cd results/<name> && zip -r ../../checkpoints/<name>/${safe}_trials.zip \
        slurm_*${model}_*/{trials.jsonl,summary_*.json,single_task_*.json})
done

# 5. Deck — first checkpoint needs a deck_config.py; copy from a previous one and edit
#    MODEL_ORDER / MODEL_DISP / COND_ORDER / TITLE / SUBTITLE / SLIDE_CAPTIONS.
#    Since 2026-11-09 (PR #129) checkpoints keep corpora only: the deck is a local
#    build for sharing and is NOT committed (no .pptx.zip). Commit deck_config.py so
#    the deck can be rebuilt from the zips.
python3 .claude/skills/analyzer/scripts/build_deck.py \
    --config checkpoints/<name>/deck_config.py \
    --out    checkpoints/<name>/pddl_copilot_<name>.pptx   # leave untracked

# 6. Hand-write FOOTNOTE.md — scope, headline findings, caveats.
#    NO template. FOOTNOTE.md is gitignored under checkpoints/**, so no tracked example exists.

# 7. Commit tracked files (trials zips + csv + tex + deck_config). Never the deck.
#    .png and .md under checkpoints/** are gitignored by design — they rebuild from the zip + scripts.
```

### "Is the in-flight sweep consistent with the last one?"

Drift gate before letting a long sweep continue chewing GPU-hours. Combines `cluster-ops` (status + sync) with this skill's `drift_check.py`.

1. `bash .claude/skills/cluster-ops/scripts/status.sh` — confirm jobs are actually running (not stuck, not OOM-killed).
2. `bash .claude/skills/cluster-ops/scripts/sync.sh results/<synced-dir>` — pull whatever cells have started writing. Cells without a `summary_*.json` yet still ship `trials.jsonl` (PR-30) so partial progress is captured.
3. Pick a baseline **from the same apparatus** (same harness commit or tag, vLLM version and storage settings). A run under a prereg uses the anchor its prereg names. Never compare across the apparatus split in `development/STATUS.md` "Rules that bind": a difference there is the apparatus, not drift. Only when the run is a repeat of the main sweep's setup is the baseline `results/sweep5v2-live` (canonical domains) or `results/sweep6-live` (anonymized).
4. `python3 .claude/skills/analyzer/scripts/drift_check.py --baseline <baseline> --current results/<synced-dir>`.
5. **Interpret the output:**
   - "No drift detected" → green light, sweep is on the same surface as baseline.
   - Rows with `direction=below` and `src=trials` → mid-sweep cells trending worse than baseline. Often the early samples just haven't covered the easier domains yet (sweep order is stable but per-trial rate varies). Re-run the drift check after another `sync.sh` pass; if `below` persists across two pulls separated by ≥30 min of further progress, surface to the user with the affected cells and the candidate causes (recent code change, model swap, num_ctx bump).
   - Rows with `direction=below` and `src=summary` → finished cells drifting from baseline. This is real divergence; report to the user with the cell list and offer hypotheses (compare `meta.host`, `meta.num_ctx`, model versions across baseline vs current).
   - Rows with `direction=above` → uniformly good news, surface as a positive headline.
6. If any `below` rows surface and aren't explained by sweep-order coverage, **stop** before the sweep finishes — every additional GPU-hour is potentially burning compute on a regression. The user can then `scancel` the affected cells or let them finish for diagnostics.

### "Pull observations and conclusions out of a sweep"

For a finished sweep, after step 1–4 of the standard flow:

1. Read `<root>/aggregate.md` (printed by `aggregate.py`) for the success-rate matrix and failure-reason totals.
2. Cross-reference against the frozen values in `development/NUMBERS.md` — flag any cell ≥10pp off its frozen value, and check first that both come from the same apparatus. Always express deltas with Wilson CIs.
3. Look at `fig4_failure_breakdown.png` for failure-mode distribution; comment on shifts since the prior sweep (e.g. truncation rates falling after a num_predict bump).
4. Look at `fig5_domain_heatmap.png` for domain-stratified breakdowns; note any cliff (e.g. `validate_domain` succeeds on `counters` but fails on `blocksworld` / `depots` — the size-cliff in `ISS-008`).
5. When reporting: comparison to the frozen values, CIs on every percentage, implications. Avoid bare percentages without n.

## Things this skill does NOT do

- SSH to the cluster, submit/cancel jobs, refresh venvs — that's `cluster-ops`. Compose the two skills via the recipes above.
- Edit `run_experiment.py`, plugin code, sbatch scripts, or domain PDDLs — see CLAUDE.md routing rules.
- Open issues / PRs (model tool-use failures are findings to report in analysis, not ISS-### to file — see `tool-adherence = data` memory).
- Compute new metrics (e.g. cost-per-correct, latency percentiles) from scratch — extend `summary.summarize_single_task` in the runner if a new metric is needed across all sweeps; this skill consumes whatever the runner emits.
