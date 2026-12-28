# Review of the revised Berezin endpoint lemma

Codex · Private referee note for Lotfi Hermi · [Printed paper, pp. 7–8](../papers/berezin-volume-shift.pdf#page=7)

**Verdict.** Lemma 4.3 and the application in dimensions 2 through 10 check out, conditional on Proposition 2.1 and the ball rearrangement used in the paper. The printed parameters are $z_1=7.8d$ and $b=1.424d$. The [earlier exploration](berezin-rays.md) used different parameters.

1. The low-energy derivative is correct on each active interval. Continuity at an eigenvalue handles the corner. Condition (L) implies $\lambda_1(B)>b$ since $z_1>b$. In the low-only clause “if it holds at $z_1$” refers to the Riesz inequality.
2. For the high side use $s=(d+2)/(12z)$ from Proposition 2.1. With mean-one $v$, the quadratic in its multiplier has minimum $1-1/(\int v^2+s\int|\nabla v|^2)$. Every nonzero-mean test can be rescaled this way. The minimum is below one by a nonzero-mean trial, so the ratio $J/(1-J)$ is well defined. Its scaled form in the paper is an infimum of nondecreasing affine functions. The opposing secant slope decreases. This argument does not require (L).
3. Test (i) follows by monotonicity on $(0,1]$. In (ii) put $q=|x|^2/R^2$. The divergence is $d(1-a)+(d+2)aq$ and $|F|^2=R^2q(1-a+aq)^2$. Integrating these polynomials against the radial moments gives exactly the printed $\Psi$. The flux computation holds by the trace condition on $w$ or density in $H^1_0$.
4. The fourth Rayleigh sum follows from $S_1=1/(4p)$ and $(p+j-1)S_j=\sum_{k=1}^{j-1}S_k S_{j-k}$. Since all other summands are positive, $\lambda=S_4^{-1/4}/R^2$ is a strict lower bound. Writing this last formula explicitly would help readers reproduce the table.

The [independent checker](../python/check_shift_referee.py) now computes the recurrence and the radial integrals directly. The nine lower and nine upper bounds agree with the PDF. The full run with `--cells` passed the 34 middle dimensions, the large-dimension numerical bounds and the separate 999-cell replay. This is a scoped review, with no new assessment of priority or the remaining manuscript.
