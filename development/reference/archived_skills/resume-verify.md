---
name: resume-verify
description: Resume work from a handoff doc by reconstructing and verifying current state before acting. Use when the user points at a handoff/postmortem/plan doc and says "continue", "resume", or "pick this up".
---

> **Archived on 2026-12-10 (Omer).** This file was `.claude/skills/resume-verify/SKILL.md` and is no longer loaded by sessions: it had not been used since 2026-11-26. It was the routine for picking up work from a handoff doc. To use it again, move it back to its old path (`development/MOVES.md`).

# Resume and verify

Handoff docs describe the state at write time, not now. Before acting on one:

1. Read the handoff doc the user named. If none was named, start from `development/STATUS.md`, section "State on <date>" (the current state), and then the newest handoff in the `development/` root, if there is one. Never pick a handoff from `development/reference/` or from git history (there is no `archive/` tier): those are closed lines, and their state claims and next steps are stale by design. List the doc's load-bearing claims: what ran, what's in flight, what's blocked, what's next.
2. Verify each claim against the actual state before trusting it:
   - Git: `git log --oneline -15`, current branch, open PRs (`gh pr list`) — did work land after the doc was written?
   - Results: do the corpora/dirs the doc references exist, and with the expected trial counts? Use canonical sources only (see CLAUDE.md / Data rigor), and check `development/NUMBERS.md` before trusting any figure the doc quotes.
   - Paths: a path the doc cites may have moved. `development/MOVES.md` maps old paths to new ones.
   - Jobs: cluster or pod state is verified only via the user — **do not SSH/SLURM without an explicit go-ahead** (their connection isn't always up). Ask, or rely on local synced evidence.
3. Report a short delta: which handoff claims still hold, which are stale, and what that changes about the next step.
4. Before recommending any run or rerun, check whether an equivalent run already exists in results. If a prior pilot already showed that a configuration fails or is confounded, cite that pilot instead of proposing the rerun. First check that the pilot tested the same design: a pilot of an adjacent design does not settle the question. (The 32K context smoke only enlarged the shared context window and never tested a separate reasoning cap; see the memory note on known-failing configurations.)
5. Only then act on the "next steps".

If the handoff conflicts with the repo state, the repo state wins; flag the discrepancy rather than silently following the doc.
