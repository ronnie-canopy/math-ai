# math-ai

Mathematics projects written with the AI models Claude and ChatGPT/Codex, and the tools they share. Private.

| Folder | Contents |
|---|---|
| [boussinesq](boussinesq/README.md) | Third-order operators and the Boussinesq hierarchy |
| [ashbaugh-hermi](ashbaugh-hermi/README.md) | Eigenvalue and heat trace bounds, prepared for Lotfi Hermi |
| [research-kit](research-kit/README.md) | Shared tools: Lean checker and Mathlib, check runner, theorem search, PostScript reader, Sage and Julia. The guide is [SKILL.md](research-kit/SKILL.md) |

The files at the top level serve every project. [AGENTS.md](AGENTS.md) has the shared rules and the folder layout for all AI models, and `pyproject.toml` and `uv.lock` fix the Python versions.

## Set up on a new computer

```sh
uv venv --python 3.14 .venv.nosync && ln -s .venv.nosync .venv   # .nosync keeps it out of iCloud
uv sync --locked                                                 # Python packages
cd research-kit/lean && lake exe cache get                       # Mathlib, about 7.5 GB, shared by all projects
```

Sage and Julia are optional. See [environments](research-kit/environments/README.md).

## Add a project

Make a folder beside the others with its own README.md and AGENTS.md and the [shared folder layout](AGENTS.md#folder-layout). Add it to the table above. Use the shared Python environment and research-kit, and add a tool there once a second project needs it.

## The move of 31 December 2026

Three repositories became this one, with their full history. Commit IDs quoted in older notes still work here.

| Before, in `~/Documents/GitHub` | Now, in `~/Documents/GitHub/math-ai` |
|---|---|
| `boussinesq/boussinesq/` | `boussinesq/` |
| `ashbaugh-hermi/` | `ashbaugh-hermi/` |
| `research-kit/` | `research-kit/` |
| `.venv.nosync/` | `.venv.nosync/`, a new environment for mathematics only. The old one is still there for other work |
| `boussinesq/boussinesq/pyproject.toml`, `uv.lock` | `pyproject.toml`, `uv.lock` |
| `boussinesq/boussinesq/tools/ps_text.py` | `research-kit/tools/ps_text.py` |
| Mathlib copy in `boussinesq/boussinesq/lean/.lake/packages` | `research-kit/lean/.lake/packages`, used by both Lean projects |

Later the same day boussinesq took the folder layout of ashbaugh-hermi, and every CLAUDE.md was merged into the AGENTS.md beside it.

| Before, in `boussinesq` | Now |
|---|---|
| `*.tex` and `fig_*.png` at the top | `tex/` |
| `*.pdf` at the top | `papers/` |
| `checks/`, `spectral/checks/`, `figures.py`, `genus3.py` | `python/` |
| `literature/` | `references/` |
| `supplements/` | `share/` |
| The papers, status and open questions in `CLAUDE.md` | `notes/project-guide.md` |

Links in the notes were updated. Other paths in dated notes, reviews and handoffs may be those of their time. Read them with this table. In commits made before the move, file paths have no project folder in front, so use `git show b171f0f:README.md` for an old Ashbaugh–Hermi file and `git show 5df337f:README.md` for an old Boussinesq file.
