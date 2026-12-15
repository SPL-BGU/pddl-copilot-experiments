# pddl-copilot-experiments

Eval harness for the PDDL Planning Copilot study. `run_experiment.py` and `pddl_eval/` run LLMs with and without MCP planning tools on PDDL tasks. Two sibling repositories belong to the same study, and Omer owns all three: the tool suite `../pddl-copilot/` (`SPL-BGU/pddl-copilot`) and the validation library `../pyvalidator/` (`SPL-BGU/pyvalidator`).

## Where the project stands (reset of 2026-12-15)

- **Objective:** one new experiment on a rebuilt benchmark. It measures how far an LLM that is given sound PDDL tools falls below what the tools can do, where the loss happens, and which choices of interface close it.
- **The plan, its dates and Omer's decisions are in a live Claude Doc** that he annotates. The link is in `development/STATUS.md`. Read its Roadmap tab before any work. The specification of an item is written when the item is picked up, and not before.
- **Everything before the reset is history.** The ICAPS 2027 paper in the AAAI-27 kit, its plans, reviews and records are frozen at the git tag `aaai27-freeze-2026-12-15`. Do not work from their goals or rules, and do not bring them back unless Omer asks.
- **Research questions,** set by Omer's advisors: RQ1, do the tools help; RQ2, does the LLM call the right tool; RQ3, does it carry the tool's result into its final answer. Goals are set by Omer and his advisors. A change to them is offered as a suggestion.
- **Terms:** LLM; setting (with tools, without tools); accuracy; domain, problem and plan validation.

## Runs and numbers

- A new run needs two things first: an itemised cost estimate, and an analysis plan that is registered and frozen before any answer is read (skill `freeze-protocol`). Omer gives the go-ahead.
- Never put answers from runs made under different setups into one table or figure.
- The stored answers of the earlier runs (`results/`, and their figures in `development/NUMBERS.md`) are planning data and material for items. They are not results of the new experiment. Quote a stored figure only from `development/NUMBERS.md`.
- Model requests go through a gateway. Write "the gateway". Never write its name or its operator's name into anything that is pushed.
- The cluster is not used in this iteration. Any SSH or SLURM action needs Omer's go-ahead first.

## `paper/`

`paper/` holds the frozen ICAPS text. Do not edit it. A merged change to its synced files starts the sync to a coauthor's Overleaf project (`development/paper-git-overleaf-instructions.md`), and Overleaf is never force-pushed. The format of the new paper and who writes its text are open: ask Omer before drafting any paper prose.

## Routing: where does a fix belong?

- An MCP tool returns `{"error": ...}` or output of the wrong shape → fix in `../pddl-copilot/plugins/<name>/server/` and rerun `python3 ../pddl-copilot/plugins/<name>/tests/verify.py`
- A plugin skill misbehaves, lacks a tool, or has a wrong description → fix in `../pddl-copilot/plugins/<name>/skills/`
- A plugin venv or launch issue → fix in `../pddl-copilot/plugins/<name>/scripts/launch-server.sh` or `requirements.txt`
- A wrong verdict, state or diagnostic of the validator or the simulator → fix in `../pyvalidator/` and release
- Wrong scoring, prompt, reference answer or orchestration → fix in this repo (`run_experiment.py`, `pddl_eval/`, `domains/`)

## Commit discipline

- Each repository has its own git remote. Commit in the repository whose tree you edited, and never `git add` paths of a sibling repository from this one. A change that spans repositories is one commit in each.
- Code, scripts and paper changes reach `main` only by pull request. Branch before the first edit, open the pull request, and let Omer merge after review and checks. Merge yourself only when Omer says "merge" for that pull request.
- Doc-only records (STATUS and similar) are the exception. Commit them straight to `main`.
- Commit messages carry no Claude or Anthropic credit line in any of the repositories. This is Omer's standing rule.

## Old code

Several files of the earlier analyses are under frozen hashes (`tools/`, parts of `pddl_eval/`). New code goes into new files beside them. Never repair a path inside a pinned script: the edit changes its hash. `development/MOVES.md` resolves old paths.

## Plugin-isolation rule

When editing across `../pddl-copilot/plugins/`, do NOT cross-import between plugins. Each plugin must remain self-contained and installable standalone. See `../pddl-copilot/.claude/rules/marketplace.md`.

## Chat writing style

When chatting in a session with a user:
- explain topics simply.
- summarise what had been done without compressing the output into unreadable text consisting of tech terms, instead simplify the output so human developers can understand it.
