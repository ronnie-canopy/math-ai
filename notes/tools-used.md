# Research tools here and in the Boussinesq folder

Prepared for Lotfi Hermi by Claude · 27 December 2026 · Sources: files and notes in both folders, and a rerun of the Lean files

| Tool | Boussinesq | Here |
|---|---|---|
| Lean 4.33 with Mathlib | A project with over 100 files | Three files, [Heat.lean](../lean/Heat.lean), [Transfer.lean](../lean/Transfer.lean) and [Moment.lean](../lean/Moment.lean), with no sorry and only the three standard axioms |
| Interval arithmetic (python-flint, Arb) | Yes | Yes, imported by 64 of the Python files |
| mpmath, SciPy, SymPy | Yes | Yes |
| Julia, Arblib | Installed and tested | One benchmark, no gain, not used |
| SageMath | Installed and tested | No record of use |
| zbMATH, OpenAlex, arXiv | Yes | Yes |
| MathSciNet | Through people with access | Not searched |
| TheoremSearch | Yes | No record before today. See below |
| Runner for groups of checks | tools/run_checks.py | The shared runner in research-kit |

The shared tools are now in `~/Documents/GitHub/research-kit`, with its own copy of Mathlib.

## What Lean covers

Transfer.lean proves elementary inequalities used in the Riesz paper. Moment.lean proves a numerical threshold for the Pólya paper, assuming the moment formulas. Heat.lean, added later the same day, proves Theorem 1 of the heat paper from three stated analytic assumptions. See [lean-heat.md](lean-heat.md).

## TheoremSearch, 27 December 2026

Seven queries on [TheoremSearch](https://www.theoremsearch.com/docs), describing the published conjecture, Luttinger's inequality and general methods. The new constant was not sent.

- No earlier proof of the heat bound appeared in the top eight results of any query.
- The closest hit was Coleman, [Laplace Subspectrality](https://arxiv.org/abs/1808.07206), Proposition 4.12: Z(t) ≤ δ⁻¹ |Ω| (4πt)^(−n/2), with δ the packing constant. Since δ ≤ 1 this is weaker than Kac's bound, so there is no overlap.
- **Recall is poor for this topic.** Geisinger–Weidl is listed by title, but none of its theorems came back, even with the search restricted to that title.

This search therefore says little about priority, which stays open.
