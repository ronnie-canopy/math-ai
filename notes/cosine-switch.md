# A change of direction for small sinusoidal motions

Codex follow-up for Lotfi Hermi on [Moving domains, pp. 13–14](../papers/moving-domains.pdf#page=13). This updates the numerical observation in [Claude’s cube note](cube-direction.md).

## Result and scope

For the fundamental cosine in a cube of dimension at least two the body diagonals minimize cost at side $3.2973\sqrt t$ and the coordinate axes minimize at $3.2974\sqrt t$ and $4\sqrt t$, for sufficiently small positive amplitude at each fixed side. The fourth coefficient is continuous and has opposite signs at the first two sides. The argument gives no uniqueness or global sign classification. At a zero, higher coefficients may determine the minimizer.

At unit period the following are outward bounds for the coefficient of $a^4$ in the one-dimensional cost.

| Side | Lower | Upper |
|---|---:|---:|
| 3.2973 | 0.000002 | 0.000011 |
| 3.2974 | −0.000022 | −0.000014 |
| 4 | −0.102 | −0.101 |

The fourth-order contribution in a cube is this coefficient times $\sum_j e_j^4$. For exact minimizers use the curvature of the full cost as a function of squared amplitude. Nonzero curvature at zero persists on a short interval. Strict convexity forces equal shares and strict concavity forces one share to be one. Brownian scaling multiplies the table entries by $t^{-2}$ at the corresponding scaled widths.

## Reproducing the calculation

Run `python3 python/certify_cosine_switch.py 160` with python-flint installed. Both 96 and 160 bits passed. The [checker](../python/certify_cosine_switch.py) encloses the full intervals in the table. It uses exact Fourier shifts of the cosine, with no time mesh.

The derivation and omitted-mode estimates are on page 14. Three details matter for reviewing the calculation.

1. The perturbation is on the periodic time circle. Do the spatial truncation first, so the finite evolution has precisely one multiplier per spatial level near zero force. The normalization term in the fourth coefficient is essential. The logarithm of the sum of exponentials then subtracts half the Gibbs variance of the second coefficient.
2. Use a transpose in the Fourier coefficient basis. Pairing opposite temporal frequencies yields twice the real part of a square. Taking the absolute square instead would change the sign calculation. In the code the middle frequencies are zero, with vector twice the real part of the positive-frequency contribution, and the pair $\pm2$.
3. For $n\le10$ and $j>512$, $8/(\pi^2(1-(10/512)^2)^2)<1$ and $\alpha(1-(10/512)^2)>1/2$. These give the spatial entry and inverse bounds in the text. Two outer vectors and the product of the three normalization factors give the error $5\epsilon$. The middle tail is estimated separately using two derivatives and the inverse. The discarded Gibbs series starts at 11 and successive terms have ratio at most $e^{-23\alpha}$.

This is a candidate computer-assisted argument. The arithmetic checks do not verify the derivation of the tail bounds or the periodic perturbation formula.

## Split review

[Moving domains](../papers/moving-domains.pdf) retains (R) and the mean transition bound. [Weak fields and position memory](../papers/position-memory.pdf) retains (Field) and its applications. The reciprocal Section 1 references resolve. Both PDFs rebuilt cleanly and all 26 internal PDF link destinations resolved. The moving paper now points to the project scripts because the older shared zip omits the interval audit. The memory paper’s ripple checker is present in that zip. This review covers the split and the cosine calculation. Priority and the rest of the memory proofs were outside this pass.

## Higher harmonics

Claude also observed a numerical reversal for the second and third harmonics. The same calculation encloses at least one reversal for each. For $b(s)=\cos(2\pi k s)$ the frequency shift is $k$ and $\lambda=(\pi k)^2Da$. Only multiples of $k$ occur along the perturbation paths. The resolvent bounds used for the tails remain valid. The code indexes frequencies in units of $k$.

| Harmonic | Positive fourth coefficient | Negative fourth coefficient |
|---|---:|---:|
| 2 | 2.690 | 2.691 |
| 3 | 2.330 | 2.335 |

Entries are side lengths at unit period. At all four endpoints the absolute coefficient exceeds 0.00005. These brackets do not imply monotonicity of a transition width with harmonic number.
