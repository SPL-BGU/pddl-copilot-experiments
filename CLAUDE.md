# pddl-copilot-experiments

Eval harness for the PDDL Planning Copilot paper. `run_experiment.py` orchestrates vLLM-served models with/without MCP planning tools across 5 PDDL tasks (`solve`, `validate_domain`, `validate_problem`, `validate_plan`, `simulate`). The Ollama backend was retired 2026-05-18 and its code removed 2026-05-23; the single supported inference client is `pddl_eval.vllm_client.VLLMClient`.

The active flow is **single-task only** as of 2026-05-05; the multi-task chain phase was archived 2026-05-05 and its code deleted 2026-05-25 (`development/CHANGELOG.md`, HARNESS-01). Nothing of it is left in `pddl_eval/` or `run_experiment.py`; bringing it back means restoring it from git history and re-wiring the dispatch. Don't add chain references to active code or docs without doing that first — see the `development/CHANGELOG.md` 2026-05-05 entry.

See `README.md` for the sibling-project (`../pddl-copilot/`) background, marketplace discovery, and additionalDirectories permission. The rules below are agent-routing guidance not duplicated elsewhere.

Paper-related decisions and bottom-line conclusions from our discussions are logged in `development/paper_notes_discussions.md` — append a dated, bulleted entry whenever a paper-related topic is decided.

`development/` is organised in two tiers where **the path carries the status**: root = live, `reference/` = stable spec or record (never a status). There is no archive: a doc that is no longer needed is deleted, and `MOVES.md` records the commit where it last existed (the cut of 2026-10-10 removed 60 files). Start at `development/README.md`; the work in progress follows `development/STATUS.md` and `development/paper_outline.md` (the goal is to complete the paper around three research questions; goals are set by the decisions of Omer and his advisors; the plan of 2026-11-22 is kept as `development/reference/roadmap.md`). Three files answer most questions: **`STATUS.md`** (what is left — stable name, edited in place, never write a dated successor), **`NUMBERS.md`** (the frozen value of every headline figure and the stale readings it replaces), **`MOVES.md`** (old→new paths from the 2026-08-29 and 2026-09-18 reorganisations and the commit of every file deleted on 2026-10-10, for the old paths still cited in the append-only logs and in hash-pinned scripts — never "repair" a path inside a pinned script).

## Paper writing & Overleaf sync

The paper (ICAPS 2027 main track: abstract 2026-12-07, paper 2026-12-14, 8 pages of main content plus references, with a supplementary PDF; the paper is also Omer's thesis, which is composed of his papers, so a long version continues beside the 8-page one; typeset with the AAAI-27 author kit, `aaai2027.sty`, which is the format ICAPS 2027 asks for; since 2026-11-25 Omer writes the prose himself and the session outlines and analyses, see `development/paper_outline.md`; never trim for length unless he asks) lives in `paper/` and syncs to an Overleaf project (owned by co-author Yarin) via a **clone-bridge, NOT git-subtree**. Before any paper-sync work, read `development/paper-git-overleaf-instructions.md`. Key rules: since 2026-09-18 there is **one line of work — `main`** (the old `paper/aaai27` branch and its worktree were merged in and removed; do not recreate a long-lived paper branch or a worktree). Paper edits go on a short branch off `main` and reach `main` by PR like everything else; merging a PR that touches the synced paper files fires the Overleaf auto-sync Action. The bridge (`development/sync_overleaf.sh`) only syncs `paper/`; **always `sync_overleaf.sh pull` (+ commit) before `push`** — a blind push clobbers coauthors' Overleaf web edits (the push guards against it). Never force-push to Overleaf (it's prohibited). `paper/` compiles standalone (`aaai2027.sty`/`.bst` live at `paper/` root; do not hand-edit them).

## Routing — where does a fix belong?

- MCP tool returns `{"error": ...}` or wrong-shape output → fix in `../pddl-copilot/plugins/<name>/server/` and rerun `bash ../pddl-copilot/plugins/<name>/tests/verify.sh`
- Plugin skill misbehaves, missing a tool, or wrong description → fix in `../pddl-copilot/plugins/<name>/skills/`
- Plugin venv / launch issue → fix in `../pddl-copilot/plugins/<name>/scripts/launch-server.sh` or `requirements.txt`
- Wrong scoring, prompt, ground-truth, or orchestration logic → fix in this repo (`run_experiment.py`, `pddl_eval/`, `domains/`)

## Commit discipline

Each repo has its own git remote (`SPL-BGU/pddl-copilot-experiments`, `SPL-BGU/pddl-copilot`). Commit in the repo whose tree you edited; never `git add` paths under `../pddl-copilot/` from this repo. When a single change spans both, make two separate commits in the two repos.

Never fast-forward or merge to main without a PR: branch first, open a PR, and merge only after review/checks. (Doc-only handoff/debug artifacts are the exception — no PR needed, they're read from the working tree.)

## Data rigor

Before reporting any experiment number: verify the aggregation field is correct for the task (delivered vs tool-verified, censoring/at-cap handling), and verify against the named corpora only. Since 2026-12-05 (Omer) the paper's lead data for RQ1, RQ2 and RQ3 are the runs made through the gateway on one set of trials: four frontier models and the hosted open-weight models (`results/hosted-*`, read with frozen analyses; `development/NUMBERS.md`, blocks "Hosted frontier runs" and "Hosted open models"). The cluster runs are a supporting block (the smaller models, the steered prompt, the breakdown by problem size): the October rerun (`results/delivered-rerun`, its frozen readout) for tool choice, use of the result and the three validation tasks, and the matched run (`results/matched-run`, registration `development/reference/matched_run_prereg.md`) for solve and simulate. The May sweep (`results/sweep5v2-live` + `*_sweep6`), the corrected-prompt control (`results/control-promptfix`), the pilots and the old Claude runs are supplement material. No two of these are ever pooled. For May-sweep numbers, any other sweep folder is a sync mirror and gives wrong numbers; the old mirrors were moved out of the repo on 2026-10-10 (`development/MOVES.md`). Check for existing runs before recommending a rerun. **Check `development/NUMBERS.md` before quoting any headline figure** — several exist at more than one value and it names the frozen one. Use `/verify-claims` before paper edits and `/resume-verify` when picking up from a handoff doc.

## Plugin-isolation rule (inherited from sibling)

When editing across `../pddl-copilot/plugins/`, do NOT cross-import between plugins. Each plugin must remain self-contained and installable standalone. See `../pddl-copilot/.claude/rules/marketplace.md` for the full rule set.

## Chat writing style

When chatting in a session with a user:
- explain topics simply.
- summarise what had been done without compressing the output into unreadable text consisting of tech terms, instead simplify the output so human developers can understand it.
