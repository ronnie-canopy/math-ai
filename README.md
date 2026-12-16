# Burchnall–Chaundy curves, Green's functions, and sigma functions for the Boussinesq hierarchy

Draft paper, December 2026.

| File | What it is |
|---|---|
| `boussinesq_curves_green_sigma.tex` | The paper (amsart). Needs the two `.png` files beside it. |
| `boussinesq_curves_green_sigma.pdf` | Reading copy. Made through HTML, not LaTeX, so equations are numbered (1), (2), … throughout. |
| `genus3.py` | The real genus-3 example: moves three points on the curve and checks the equations. |
| `figures.py` | Makes both figures (about a minute). |
| `checks/` | One script per group of statements; see below. |

Run the scripts with Python 3, sympy, mpmath, numpy, scipy and matplotlib installed. Run the checks from inside `checks/`.

| Script | Statement checked | How |
|---|---|---|
| `check_theorem31.py` | Theorem 3.1 | symbolic |
| `check1.py`, `check2.py` | S_m, T_m and the Wronskian formulas for low m; signs for zero potentials | symbolic |
| `check_green_m2.py` | Theorem 4.1 for m = 2 | direct numerical resolvent |
| `check_nonlinear.py` | Theorem 5.1 (first part), Theorem 5.5 of the thesis, the recursion for j ≤ 3 | symbolic |
| `check_rest.py` | Proposition 4.3 for p ≤ 5, the m = 4 relations, Theorem 6.3 for a potential with no curve | exact and numerical |
| `check_tau.py` | Theorem 7.1 | symbolic |
| `check_sigma.py` | Theorem 7.2 for m = 4 and m = 5 | exact rational arithmetic |
| `check_hierarchy.py` | Theorem 7.3 (all flows in sigma-function form) for m = 4, 5, 7, 8, also without the normalization for m = 5; the m = 5 relations | exact rational arithmetic |
| `check_reality.py` | Theorem 8.2(ii) and Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179), on the two curves in that paper | numerical, from the periods printed there (about 2 minutes) |
| `check_conjecture3.py` | The counterexample to Conjecture 3 of Bernatska and Skrypnyk | numerical, all periods computed from the curve |
| `check_matveev_smirnov.py` | The application of Theorem 8.2 to the curve of Matveev and Smirnov (1987) | symbolic and numerical |

Proposition 7.4 (operators of any order) rests on its proof and on Theorem 2 of Bernatska and Leykin. It was not tested numerically.
