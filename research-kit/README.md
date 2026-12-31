# Research kit

Shared tools and guidance for the mathematics projects in [math-ai](../README.md). Started 27 December 2026 from what worked in boussinesq and ashbaugh-hermi.

[SKILL.md](SKILL.md) is the guide. Claude and Codex can both read it.

| Tool | Purpose |
|---|---|
| [lean_check.py](tools/lean_check.py) | Compile Lean files against the shared Mathlib, and report sorry and axioms |
| [run_checks.py](tools/run_checks.py) | Run a folder of check scripts in parallel |
| [theorem_search.py](tools/theorem_search.py) | Search published theorem statements, with a recall test |
| [ps_text.py](tools/ps_text.py) | Extract the text of a PostScript preprint |
| [lean](lean/) | Shared Lean 4.33.0 project, and the one copy of Mathlib |
| [environments](environments/README.md) | SageMath and Julia, pinned |

## Use it in a project

Add one line to the project's CLAUDE.md and AGENTS.md:

    For Lean, certified numerics and literature searches, read ~/Documents/GitHub/math-ai/research-kit/SKILL.md first.

The guide is offered in every Claude and Codex session through these links, made on 27 December 2026:

    mkdir -p ~/.claude/skills/research-kit && ln -s ~/Documents/GitHub/math-ai/research-kit/SKILL.md ~/.claude/skills/research-kit/
    mkdir -p ~/.codex/skills/research-kit && ln -s ~/Documents/GitHub/math-ai/research-kit/SKILL.md ~/.codex/skills/research-kit/

Link only the guide file. The folder holds all of Mathlib and should not be scanned.

## Projects using it

| Project | What stays there |
|---|---|
| boussinesq | Its Lean modules, `tools/run_checks.py` with its run records, ledger and claims |
| ashbaugh-hermi | Its Lean files, `tools/session.py`, check history and review ledger |

Use a project's own check runner when it has one, so that runs are recorded.

## Depends on

- `~/Documents/GitHub/math-ai/.venv.nosync` for Python with python-flint, mpmath, SciPy and SymPy, fixed by `pyproject.toml` and `uv.lock` at the top of math-ai
- Lean through elan. On a new computer run `lake exe cache get` in `lean/` to download Mathlib, about 7.5 GB. It is not kept in Git

Claims, handoffs and review ledgers stay in each project, because they track that project's papers.
