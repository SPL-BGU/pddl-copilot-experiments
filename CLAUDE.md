# pddl-copilot-experiments

Eval harness for the PDDL Planning Copilot paper. `run_experiment.py` orchestrates vLLM-served models with/without MCP planning tools across 5 PDDL tasks (`solve`, `validate_domain`, `validate_problem`, `validate_plan`, `simulate`). The Ollama backend was retired 2026-05-18 and its code removed 2026-05-23; the single supported inference client is `pddl_eval.vllm_client.VLLMClient`.

The active flow is **single-task only** as of 2026-05-05; the multi-task chain phase was archived 2026-05-05 and its code deleted 2026-05-25 (`development/CHANGELOG.md`, HARNESS-01). Nothing of it is left in `pddl_eval/` or `run_experiment.py`; bringing it back means restoring it from git history and re-wiring the dispatch. Don't add chain references to active code or docs without doing that first — see the `development/CHANGELOG.md` 2026-05-05 entry.

See `README.md` for the sibling-project (`../pddl-copilot/`) background, marketplace discovery, and additionalDirectories permission. The rules below are agent-routing guidance not duplicated elsewhere.

Paper-related decisions and bottom-line conclusions from our discussions are logged in `development/paper_notes_discussions.md` — append a dated, bulleted entry whenever a paper-related topic is decided.

`development/` is organised in two tiers where **the path carries the status**: root = live, `reference/` = stable spec or record (never a status). There is no archive: a doc that is no longer needed is deleted, and `MOVES.md` records the commit where it last existed (the cut of 2026-10-10 removed 60 files). Start at `development/README.md`; the work in progress follows `development/STATUS.md` and `development/paper_outline.md` (the goal is to complete the paper around three research questions; goals are set by the decisions of Omer and his advisors; the plan of 2026-11-22 is kept as `development/reference/roadmap.md`). Four files answer most questions: `STATUS.md` (what is left; a stable name, edited in place, never a dated successor), `paper_outline.md` (the paper's outline and Omer's open choices), `NUMBERS.md` (the frozen value of every headline figure and the stale readings it replaces) and `MOVES.md` (old path to new path from the reorganisations of 2026-08-29 and 2026-09-18 and the clean-ups of 2026-11-22 and 2026-11-25, and the last commit of every deleted file). MOVES.md resolves the old paths still cited in the append-only logs and in hash-pinned scripts. Never repair a path inside a pinned script: the edit changes its hash.

## Paper writing & Overleaf sync

- The paper is for ICAPS 2027, main track: abstract 2026-12-07, paper 2026-12-14, 8 pages of main content plus references, and a supplementary PDF. It uses the AAAI-27 author kit (`aaai2027.sty`), which is the format ICAPS 2027 asks for.
- The paper is also Omer's thesis, which is composed of his papers.
- Since 2026-11-25 Omer writes the prose himself. The session outlines and analyses (`development/paper_outline.md`). Do not trim for length unless he asks.
- Since 2026-12-13 the paper is the 8-page text (Omer). `paper/main.tex` is the paper, with no comments, no TODO marks and no note macros. `paper/main_with_notes.tex` is the same text with the working comments, the TODO marks and the notes of Omer and his colleagues. A change of the paper goes into both files; `tests/test_paper_copies.py` checks that they hold the same text. `paper/supplement.tex` is the supplementary document. The long text that was `main.tex` until that day is legacy and has one file since 2026-12-15: `paper/main_long_with_notes.tex` (`main_long.tex` was deleted on Omer's word; `development/MOVES.md`). Do not develop it further unless Omer asks, and do not delete it: it carries Roni's notes on the earlier abstract, and the paper's Table 1, its two results figures and several tables of the supplement are generated from its tables. `paper/main_roni_comments_2026-12-14.tex` is a frozen reference copy: the 8-page text as Roni and his AI helper commented on it, before the rewrites that answer them. Do not edit it and do not sync it. `main.tex`, `main_with_notes.tex`, `supplement.tex` and `main_long_with_notes.tex` sync to Overleaf.
- The paper lives in `paper/`. It syncs to an Overleaf project owned by co-author Yarin through a clone-bridge (`development/sync_overleaf.sh`), not git-subtree. Read `development/paper-git-overleaf-instructions.md` before any sync work.
- There is one line of work: `main`. The old `paper/aaai27` branch and its worktree were merged (PR #101) and removed on 2026-09-18, because a second long-lived branch split the paper's history. Do not recreate a long-lived paper branch or a permanent paper worktree. A temporary worktree for one short branch is fine when another session holds the main checkout; remove it after the PR merges.
- Paper edits go on a short branch off `main` and reach `main` by PR. Merging a PR that touches the synced paper files starts the Overleaf auto-sync Action.
- Run `sync_overleaf.sh pull` and commit before every `push`. A push without a pull overwrites coauthors' edits on Overleaf; the push script guards against it.
- Never force-push to Overleaf. Overleaf forbids forced pushes ("forced push prohibited").
- `paper/` compiles on its own. `aaai2027.sty` and `aaai2027.bst` at the `paper/` root are copies of the AAAI kit; do not hand-edit them.

## Routing — where does a fix belong?

- MCP tool returns `{"error": ...}` or wrong-shape output → fix in `../pddl-copilot/plugins/<name>/server/` and rerun `python3 ../pddl-copilot/plugins/<name>/tests/verify.py`
- Plugin skill misbehaves, missing a tool, or wrong description → fix in `../pddl-copilot/plugins/<name>/skills/`
- Plugin venv / launch issue → fix in `../pddl-copilot/plugins/<name>/scripts/launch-server.sh` or `requirements.txt`
- Wrong scoring, prompt, ground-truth, or orchestration logic → fix in this repo (`run_experiment.py`, `pddl_eval/`, `domains/`)

## Commit discipline

- Each repo has its own git remote (`SPL-BGU/pddl-copilot-experiments`, `SPL-BGU/pddl-copilot`). Commit in the repo whose tree you edited, and never `git add` paths under `../pddl-copilot/` from this repo. A change that spans both repos is two commits.
- Code, scripts and paper changes reach `main` only by PR. Branch before the first edit, open the PR, and let Omer merge after review and checks. Merge yourself only when Omer says "merge" for that PR.
- Doc-only records (STATUS, the notes log, handoffs, debug notes) are the exception. Commit them straight to `main`, because Omer reads them from the working tree. Skill and agent `.md` text counts as doc-only only when Omer says so for the session.
- Commit messages carry no Claude or Anthropic credit line (no `Co-Authored-By: Claude`) in either repo, even when the harness suggests one. This is Omer's standing rule.

## Data rigor

- Before reporting any experiment number, check that the aggregated field fits the task (delivered against tool-verified, and how censored or at-cap rows are handled). Check it against the named corpus only.
- Check `development/NUMBERS.md` before quoting any headline figure. Several figures exist at more than one value, and NUMBERS.md names the frozen one.
- Lead data (Omer, 2026-12-05): the runs made through the gateway on one set of trials, four frontier models and the hosted open-weight models (`results/hosted-*`, read with frozen analyses; NUMBERS.md blocks "Hosted frontier runs" and "Hosted open models").
- Supporting block, from the cluster: the October rerun (`results/delivered-rerun`, its frozen readout) for tool choice, use of the result and the three validation tasks, and the matched run (`results/matched-run`, registration `development/reference/matched_run_prereg.md`) for solve and simulate. This block covers the smaller models, the steered prompt and the breakdown by problem size. Since 2026-12-12 this block is out of the paper (Omer): no sentence, table or figure of the three local models. It stays on record in `NUMBERS.md`; do not write it into the paper.
- Supplement: the May sweep (`results/sweep5v2-live` and `*_sweep6`), the corrected-prompt control (`results/control-promptfix`), the pilots and the old Claude runs. For May-sweep numbers, any other sweep folder is a sync mirror and gives wrong numbers (the old mirrors were moved out on 2026-10-10, `development/MOVES.md`).
- Never pool two of these corpora. Each ran under its own setup, so a pooled figure measures no single configuration.
- Check for existing runs before recommending a rerun. Use `/verify-claims` before paper or outline edits that carry a number.
- The cluster and May-sweep manuals are archived under `development/reference/archived_skills/` and are not loaded as skills (unused since 2026-11-26; archived 2026-12-10). Read `cluster-ops.md` there before any cluster work, and get Omer's go-ahead before any SSH or SLURM action. Their scripts stay under `.claude/skills/analyzer/` and `.claude/skills/cluster-ops/`: paper figures, tests and frozen analyses import them, so do not move those folders.

## Plugin-isolation rule (inherited from sibling)

When editing across `../pddl-copilot/plugins/`, do NOT cross-import between plugins. Each plugin must remain self-contained and installable standalone. See `../pddl-copilot/.claude/rules/marketplace.md` for the full rule set.

## Chat writing style

When chatting in a session with a user:
- explain topics simply.
- summarise what had been done without compressing the output into unreadable text consisting of tech terms, instead simplify the output so human developers can understand it.
