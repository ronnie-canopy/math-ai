# Research kit

Shared tools and guidance for the mathematics projects in [math-ai](../README.md). Started 27 December 2026 from what worked in boussinesq and ashbaugh-hermi.

[SKILL.md](SKILL.md) is the guide. Claude and Codex can both read it.

| Tool | Purpose |
|---|---|
| [lean_check.py](tools/lean_check.py) | Compile Lean files against the shared Mathlib, and report sorry and axioms |
| [run_checks.py](tools/run_checks.py) | Run a folder of check scripts in parallel |
| [theorem_search.py](tools/theorem_search.py) | Search published theorem statements, with a recall test |
| [ps_text.py](tools/ps_text.py) | Extract the text of a PostScript preprint |
| [wolfram_bench.py](tools/wolfram_bench.py) | Compare local Python and [Wolfram Language](tools/wolfram_bench.wls) on four synthetic problems |
| [lean](lean/) | Shared Lean 4.33.0 project, and the one copy of Mathlib |
| [environments](environments/README.md) | SageMath and Julia, pinned |

## Local Wolfram evaluation

On an Apple silicon Mac with Wolfram Engine installed, double-click [Run-Wolfram-Benchmarks.command](tools/Run-Wolfram-Benchmarks.command) in Finder. The launcher tests local execution first. If that fails, it checks [Wolfram Cloud](https://www.wolframcloud.com/) before opening WolframScript’s sign-in prompt. A network failure stops the launcher before sign-in. While the cloud returns HTTP 5xx, it asks for an activation key instead. Once local execution works the comparison runs and prints the temporary results path. See the [activation FAQ](https://www.wolfram.com/engine/faq/) for help with license keys.

From the repository root, run `.venv.nosync/bin/python research-kit/tools/wolfram_bench.py` after activating a local Wolfram Engine. Pass `--python-only` for a baseline or `--json /private/tmp/wolfram-bench.json` to save the individual times and checks. The benchmark uses no project data.

Each median covers three in-process runs. Startup, input construction and result checks are outside the timer. The systems can use different algorithms and internal caches. For Katsura-4, SymPy computes a graded basis then converts to lexicographic order. Wolfram is asked for lexicographic order directly. The checks compare the basis size and a univariate polynomial signature, expansion statistics, exact linear residuals and solution residues, and 20 Bessel zeros rounded to 50 decimal places. These are performance tests, not proof certificates.

First results on 31 December 2026, medians of three runs on the iMac while other checks were running. All answers agreed.

| Calculation | Python | Wolfram 15.0 | Faster |
|---|---:|---:|---|
| Gröbner basis, Katsura-4, lexicographic | 166 ms | 18 ms | Wolfram, 9 times |
| Expansion of a polynomial power | 46 ms | 219 ms | Python (FLINT), 5 times |
| Rational linear system of size 220 | 28 ms | 81 ms | Python (FLINT), 3 times |
| Twenty Bessel zeros to 50 places | 20 ms | 2242 ms | Python (FLINT), 110 times |

Use Wolfram for elimination and for symbolic work that SymPy does slowly. Keep certified numerics in Arb.

See the [free engine terms](https://legal.wolfram.com/terms/wolfram-engine/) before using it beyond evaluation.

## Use it in a project

Add one line to the project's AGENTS.md:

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
