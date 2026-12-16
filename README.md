# Burchnall–Chaundy curves, Green's functions, and sigma functions for the Boussinesq hierarchy

Draft paper by Ronnie Dickson, December 2026. Private; not yet shown to anyone.

## What the paper does

It continues two 1999 papers by Dickson, Gesztesy and Unterkofler on the Boussinesq hierarchy
(Math. Nachr. 198, 51–108; Rev. Math. Phys. 11, 823–879, arXiv:solv-int/9809004).

- `L_3` is the third-order operator of the hierarchy, and `P_m` commutes with it. They satisfy `F(L_3, P_m) = 0` for
  a curve `F(z, y) = y^3 + S_m(z) y - T_m(z) = 0`.
- **Main result:** on the diagonal, the Green's function of `L_3` is `(F_m y + alpha_m) / F_y`.
  - `F_y` is the derivative of the curve's polynomial in `y`.
  - The numerator vanishes exactly at the Dirichlet divisors of `L_3` and of its adjoint.
  - On a nonsingular curve the numerator is the first of the functions that solve the Jacobi inversion problem.
- The Green's function and a companion function satisfy a nonlinear differential system. It gives the high-energy
  expansion that Karl Unterkofler conjectured in 1999, with a proof.
- The solutions of the hierarchy are written with the sigma function of the curve, for `m = 3n + 1` and `m = 3n + 2`.
- Real curves with the maximal number of ovals give real bounded solutions. This answers a question of Bernatska and
  Skrypnyk (arXiv:2507.19179) and decides part of two of their conjectures.

What is new and what was already known is set out in the paper's introduction ("What was known") and, in short form,
in `CLAUDE.md`.

## Files

| File | What it is |
|---|---|
| `boussinesq_curves_green_sigma.tex` | The paper (amsart). Needs the two `.png` files beside it. The source of truth. |
| `boussinesq_curves_green_sigma.pdf` | Reading copy, 23 pages. Made through HTML, not LaTeX, so equations are numbered (1), (2), … throughout. |
| `genus3.py` | The real genus-3 example: moves three points on the curve and checks the equations. |
| `figures.py` | Makes both figures (about a minute). |
| `checks/` | One script per group of statements; see below. |
| `tools/build_pdf.ps1`, `tools/tex2html.py` | Build the PDF from the `.tex`. |
| `CLAUDE.md` | Notes for a later session with Claude: rules, notation, what is new, what is open. |

Papers by other authors saved in this folder for reference are not in the repository (see `.gitignore`).

## Building the PDF

```powershell
pwsh -NoProfile -File tools\build_pdf.ps1
```

- It converts the `.tex` to HTML with MathJax and prints it with headless Edge. It needs an internet connection.
- The converter lists uncited references and any LaTeX command it did not understand. Both lists should be empty.
- The `.tex` has not been compiled with LaTeX itself. Do that once before submitting anywhere.

## Checks

Run the scripts with Python 3, sympy, mpmath, numpy, scipy and matplotlib installed. Run the checks from inside `checks/`.

| Script | Statement checked | How |
|---|---|---|
| `check_theorem31.py` | Theorem 3.1 | symbolic |
| `check1.py`, `check2.py` | S_m, T_m and the Wronskian formulas for low m; signs for zero potentials | symbolic |
| `check_green_m2.py` | Theorem 4.1 for m = 2 | direct numerical resolvent |
| `check_nonlinear.py` | Theorem 5.1 (first part), Theorem 5.5 of Unterkofler's Habilitationsschrift, the recursion for j ≤ 3 | symbolic |
| `check_rest.py` | Proposition 4.3 for p ≤ 5, the m = 4 relations, Theorem 6.3 for a potential with no curve | exact and numerical |
| `check_tau.py` | Theorem 7.1 | symbolic |
| `check_sigma.py` | Theorem 7.2 for m = 4 and m = 5 | exact rational arithmetic |
| `check_hierarchy.py` | Theorem 7.3 (all flows in sigma-function form) for m = 4, 5, 7, 8, also without the normalization for m = 5; the m = 5 relations | exact rational arithmetic |
| `check_reality.py` | Theorem 8.2(ii) and Conjecture 3 of Bernatska and Skrypnyk (arXiv:2507.19179), on the two curves in that paper | numerical, from the periods printed there (about 2 minutes) |
| `check_conjecture3.py` | The counterexample to Conjecture 3 of Bernatska and Skrypnyk | numerical, all periods computed from the curve |
| `check_matveev_smirnov.py` | The application of Theorem 8.2 to the curve of Matveev and Smirnov (1987) | symbolic and numerical |

Not tested numerically:

- Proposition 7.4 (operators of any order). It rests on its proof and on Theorem 2 of Bernatska and Leykin
  (arXiv:2212.14492).
- The comparisons with other papers' formulas were made by hand: Baldwin, Eilbeck, Gibbons and Ônishi
  (arXiv:math/0612654) for m = 5, and Buchstaber, Enolskii and Leykin (Funct. Anal. Appl. 34, 2000) for the three
  inversion polynomials and the Boussinesq equation.

## Before this goes to anyone

- Fritz Gesztesy and Karl Unterkofler should read it. Karl's 1999 conjecture and formula are central to it.
- Write to Julia Bernatska and Taras Skrypnyk first: the paper says their Conjecture 3 fails on one of their own
  examples, and that evidence is numerical.
- The full list of open points is in `CLAUDE.md`.
