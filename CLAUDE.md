# Shared rules for every AI model in math-ai

Three folders share this Git repository: `boussinesq/`, `ashbaugh-hermi/` and the tools in `research-kit/`. [README.md](README.md) lists them and gives the old and new paths from the move of 31 December 2026.

- **Work inside one project.** Read that project's CLAUDE.md and README.md and run its start command from its own folder. Its rules come first where they differ from these.

  | Project | Start command |
  |---|---|
  | boussinesq | `python tools/session_start.py` |
  | ashbaugh-hermi | `python3 tools/session.py` |

- **Keep the projects separate.** Each has its own papers, claims, review ledger and handoff log. Do not move results or notes between them unless asked.
- **Shared tools.** Read [research-kit/SKILL.md](research-kit/SKILL.md) for Lean, certified numerics, running checks and literature searches. A change there affects every project, so test it in both.
- **Python** is `~/Documents/GitHub/math-ai/.venv.nosync/bin/python`, from any folder. Add a package with `uv add NAME` at the top level, never with pip, so that `uv.lock` stays correct.
- **Lean.** Both Lean projects use the Mathlib in `research-kit/lean/.lake/packages`. Never run `lake update` in one project alone. If `lake build` starts to compile files from Mathlib, stop it. It should only read them.
- **Git.** Another model may have uncommitted work in the other project. Stage only the folder you worked in, for example `git add ashbaugh-hermi`, never `git add -A` at the top level. Do not use `git stash`, `git reset --hard` or `git checkout .`, which reach every project. Commit or push only when asked.
- **Papers by other authors** go in `literature/` or `references/`, which Git ignores. Never commit them.
