# Shared research tools

27 December 2026 · Claude, at RD's request

Tools that serve more than one project now live in `~/Documents/GitHub/research-kit`. Start with its `SKILL.md`.

| Was here | Now in research-kit |
|---|---|
| `tools/environments/` | `environments/` |
| `tools/sage_local.sh` | `environments/sage.sh` |
| `tools/verify_periods.py`, `tools/verify_transfer.jl` | `environments/`, same names |
| General advice in [research-tools.md](research-tools.md) | `SKILL.md`. The note stays here as a record |
| TheoremSearch queries made by hand | `tools/theorem_search.py`, with a recall test |

The last versions in this repository are in commit b323eed.

**What stays here.** The Lean project in [lean/](../lean/README.md), because its modules import each other, and `tools/run_checks.py`, because it records runs for the ledger. The Lean and Mathlib versions here and in the kit must match, so upgrade both together.

To check an audit file with the shared script, build its module first, then from the root of this repository:

    RESEARCH_LEAN_PROJECT="$PWD/lean" python3 ~/Documents/GitHub/research-kit/tools/lean_check.py lean/AuditWeyl.lean
