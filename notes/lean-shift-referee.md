# Sharp shifts in dimensions two through five

Prepared for Lotfi Hermi by Codex. This is a partial mathematical review of [Shift.lean](../lean/Shift.lean) against [the candidate paper](../tex/eigenvalue-mean-shifts.tex). The reviewed source has SHA256 `ca382441bbb52bc19110c7e2d5fa73821b602bf953c8400ce8e3b806756032cc`. No priority assessment was made.

## Verdict

The four terminal implications match the proposed mean inequality at ball volume. The file passed the Lean checker for all 13 printed results with the standard axioms. Two qualifications matter when describing the result.

1. The spectrum is an input sequence. The file constructs the comparison trace from a series and its positive zeros. Identifying that trace with the Dirichlet ball and proving the hypotheses for arbitrary open sets are outside this development. In particular `Known.berezin` assumes the improved deficit (1), one of the substantive companion results.
2. In dimension five the extra hypothesis in `Bessel.five` is the **linear** cutoff calculation in [the independent cap note](low-shift-audit.md). The polynomial cutoff in the main table gives different constants. Use the linear calculation for this Lean statement.

## Interfaces checked

With $c=d-1$ and $N=2\ell+c$, consecutive coefficients have ratio $-1/[4(m+1)(m+\ell+d/2)]$. This is the normalized series for order $\ell+d/2-1$. The harmonic multiplicities agree with the difference of homogeneous polynomial dimensions. The four Weyl constants follow from $P_1=4\Gamma(1+d/2)^{2/d}$. In particular $P_1^3=81\pi^2/4$ in dimension three and $P_1^5=4^5(15/8)^4\pi^2$ in dimension five.

`Domain` requires positive eigenvalues tending to infinity, monotonicity of $R_2(z)/z^{p+2}$ and the heat comparison for every positive time. `Known` adds ordering, the first two eigenvalue bounds and (1) for every finite index set. The latter follows from the full sum by nonnegativity. Index zero is the first mode. The conclusion multiplies the target mean by $k$ before comparing with the first $k$ eigenvalues. The volume rescaling and equality on the ball at one are external.

## Independent computations

Run `python3 python/audit_lean_shift.py` with NumPy and SciPy. This diagnostic reads the proposed cells and test parameters, locates Bessel zeros independently with sign sampling and Brent refinement, and recomputes multiplicities and the heat tests. For the propagated contribution it takes the Taylor coefficients of
$$
(s-1)^2(1+u/s)^{p+2}-(s-1+u)^2,\qquad s=1+2/p,
$$
through degree $\lfloor p+2\rfloor$. It checks consecutive integer coverage, both endpoints of each block, and the scalar deficit criterion at the next index. All margins below are floating point observations. Root completeness and rigorous tail enclosures rely on Lean.

| Dimension | Root cells | Ordinary blocks | Ordinary indices | High range begins in Lean | Smallest observed heat gap including special tests |
|---|---:|---:|---|---:|---:|
| 2 | 39 | 10 | 2–11 | 12 | 0.00099623 |
| 3 | 56 | 31 | 3–48 | 49 | 0.00111419 |
| 4 | 75 | 40 | 5–213 | 214 | 0.00360530 |
| 5 | 109 | 50 | 6–1031 | 1032 | 0.00008384 |

The manuscript starts the dimension-three resolvent test at 48. Lean covers 48 by heat and starts the high range at 49. There is no gap. The tightest observed target slack $x/t-M_*(k)$ was about $3.39\times10^{-7}$ at $d=k=4$. Retain the precision of that test.

At $d=5$ and $k=4,5$ the polynomial tail at the Lean times yielded gaps 0.00022255 and 0.00057164. Using the incomplete gamma tail and $t=x/M_*(k)$ gave 0.00022896 and 0.00057959, recovering the draft's displayed values.

## A shorter cone step

Write $B=\lambda_1(B_1)$, $M=M_5$, $l=\lambda_1(\Omega)$ and $L=181/46$. The expression $R+L(M-R)$ decreases in $R$. Consequently the existential hypothesis in `Bessel.five` is equivalent to the single inequality
$$
B4^{2/5}\le l+L(M-l).
$$
The reverse implication takes the witness $R=l$. The forward implication uses $l\le R$.

[The new Lean lemma](../lean/ConeAverage.lean) proves that inequality on a general measure space of directions. For the normalized mass $m$, volume fraction $A$ measured against the full domain volume, and normalized energy $E$, use the supporting line at $A=1/4$,
$$
A^{-2/5}\ge4^{2/5}(7/5-8A/5).
$$
On positive mass directions multiply by $Bm$ and use Faber–Krahn. On zero mass directions the linear bound follows from $E\ge0$ even when $A=0$. Integration now needs only integrability of $E,m,mA$. Their supplied averages give
$$
R+L(M-R)=\int E\ge B4^{2/5}\left(7/5-(8/5)\int mA\right)\ge B4^{2/5}.
$$
This proves the scalar implication without any separate integrability hypothesis on the singular product.

The remaining work is to construct the Sobolev cone tests, derive their energy identity, prove the directional Faber–Krahn input and turn the spherical slicing formula plus orthonormality into $\int mA\le1/4$. The separate [cap proof](../lean/Cap.lean) supplies the scalar bound through `Cap.geometric_cap`, including the aligned axes. Its rational checker passed with margin greater than 0.00066635. The new lemma is independent of Claude's file and has not been imported there.
