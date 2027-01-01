# Shared rules for every AI model in math-ai

Three folders share this Git repository: `boussinesq/`, `ashbaugh-hermi/` and the tools in `research-kit/`. [README.md](README.md) lists them and every paper with a summary. For file paths from before 31 December 2026 see `git show a841261:README.md`.

- **Instructions are in AGENTS.md only.** Codex and Claude Code both read this file and the AGENTS.md of the project folder they work in. Do not add a CLAUDE.md or CLAUDE.local.md anywhere in the repository. Claude Code ignores AGENTS.md as soon as it finds one. Keep each project's AGENTS.md short. Codex stops reading at 32 KiB for all levels together, so longer background goes in `notes/`.
- **Work inside one project.** Open its folder, read its AGENTS.md and README.md, and run its start command from there. Its rules come first where they differ from these.

  | Project | Start command |
  |---|---|
  | boussinesq | `python tools/session_start.py` |
  | ashbaugh-hermi | `python3 tools/session.py` |

- **Keep the projects separate.** Each has its own papers, claims, review ledger and handoff log. Do not move results or notes between them unless asked.
- **Shared tools.** Read [research-kit/SKILL.md](research-kit/SKILL.md) for Lean, certified numerics, running checks and literature searches, and to choose between Python, Julia, Singular and Wolfram before a long calculation. A change there affects every project, so test it in both.
- **Python** is `~/Documents/GitHub/math-ai/.venv.nosync/bin/python`, from any folder. Add a package with `uv add NAME` at the top level, never with pip, so that `uv.lock` stays correct.
- **Lean.** Both Lean projects use the Mathlib in `research-kit/lean/.lake/packages`. Never run `lake update` in one project alone. If `lake build` starts to compile files from Mathlib, stop it. It should only read them.
- **Git.** Another model may have uncommitted work in the other project. Stage only the folder you worked in, for example `git add ashbaugh-hermi`, never `git add -A` at the top level. Do not use `git stash`, `git reset --hard` or `git checkout .`, which reach every project. Commit or push only when asked.

## Folder layout

Every project uses the same folders. Only README.md, AGENTS.md and dotfiles stay at the top of a project.

| Folder | Contents |
|---|---|
| `papers/` | One current PDF per paper. Each needs a line in the top README.md, from which GitHub builds the [website](https://ronnie-canopy.github.io/math-ai/) |
| `tex/` | The LaTeX source of each paper, with the same name as its PDF, and its figures |
| `python/` | Check scripts, the modules they import and scripts for figures. Julia checks too |
| `lean/` | Formal proofs |
| `notes/` | Markdown only: handoffs, claims, review ledger, reports, background |
| `tools/` | Project tools: session start, claims, ledger, build |
| `references/` | Papers by other authors. Git ignores this folder. Never commit them |
| `share/` | Files prepared for sending to others |
| `archive/` | Earlier versions of the papers, if the project keeps them outside Git history |

Builds run in a temporary folder or in `tools/_build/`, never beside the sources. A part of a project that is set aside may have its own folder with the same layout inside, such as `ashbaugh-hermi/zeta/`.
