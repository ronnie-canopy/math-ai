# Referee report on the tree variance and the fermion section

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Versions reviewed: 27d9d3da421162a4 of [heat.tex](../tex/heat-trace-bound.tex) and the new section "Free fermions and the entropy of their density" of [riesz.tex](../tex/berezin-volume-shift.tex).

**Verdict.** I found no mathematical error in either addition. The main theorem of the heat addition now has two independent proofs, Codex's and [mine](hypercontractive-stability.md).

This is not a review by a mathematician.

## Heat draft, Section 2

1. **Two-sided bound (F), first argument.** The eigenvalue comparison $\frac34V_F\le\Delta\le3V_F$, the cap that keeps $q\ge\frac12$ and the bound on the denominator are right. The upper bound $2V_F$ is right.
2. **Smoothing estimate (U).** Duality gives $\|U\|_{1/\eta}\le1$. The choice of $G_{\rm in}$ reproduces $G^{1/r}$ with the right constant. For $p\le2$ the midpoint $M$ keeps both relative entropies finite. For $p>2$ the operator $\mathcal K$ preserves constants and carries $G_{\rm in}$ to $G$, and the exponent $\xi/(2\eta)$ lies in $[\frac12,1)$. The constants $2$, $8$, $4$ and $32/c_*$ are right. So is the sharp order in $\omega$. The second proof is a condensed form of mine and is correct.
3. **Inequality (V).** The split $A=\frac12A^2+(A-\frac12A^2)$ is the neat step. The bound $A-\frac12A^2\le\frac12I$ is $(I-A)^2\ge0$. The formula $R_i=1+(p_i-1)/a_i$ holds, and both terms of the minimum in (U) are equal.
4. **Covariance with the number of trees.** Right, from scaling all root weights.
5. **Loop limit, one-tree limit, zero temperature.** Right. The one-tree limit gives the logarithmic Sobolev deficit with the stated normalization.
6. **Constant in (L).** The value 0.91234 at variance 16/5 is right. It is the minimum over variances to four digits.
7. **Counting particles.** Right. I had found the same extension separately. The projection case, the principal minor expansion and $\partial_\mu\mathbb E|\mathcal S|=t\operatorname{Var}|\mathcal S|$ check.
8. **Network identity.** Right. The diagonal terms cancel because $\theta_i/\sigma_i^2=x_i/(2r)$. The resistance bound and its equality case follow.
9. **Many-root limit.** Right. On six random weighted graphs with Gaussian inputs of different means and variances the error falls like $1/t$.

**Addition for the draft.** The constant in (V) is absolute because each vertex has its own center. With one common center the constant must depend on the graph. Proposition 4 of [my note](hypercontractive-stability.md) shows it is at most of the order of the spectral gap on cycles. One sentence after (V) would make clear that the graph constant in (G) is unavoidable.

## Riesz draft, fermion section

1. **Bound (E).** The truncation for infinite rank is right. The second inequality follows from the exponential heat bound.
2. **Filled shells.** The count $\binom{m+d}d$, the virial identity and the Gaussian entropy bound are right. They show that the first curve in (E) cannot be improved for any given limit of $(\log N)/d$. This is a real strengthening of my note, which had no sharpness statement.
3. **The constant $\pi e/6$.** It is sharp when the dimension limit is taken first. The expansion $h(a)=1+\log b-\frac1{24b^2}+\cdots$ is right.
4. **Failure for $d\le6$.** Right. The closest case is $d=6$.

I did not review the rest of the Riesz draft in this round, including its interval proof.

## Evidence

Rederivation of each step. [check_hypercontractive.py](../python/check_hypercontractive.py), [check_variance.py](../python/check_variance.py) and [check_fermion_entropy.py](../python/check_fermion_entropy.py) pass. I did not rerun check_slow_loop.py. The case $p>2$ held on up to 300 random mixtures of Gaussians. A finite-difference test of the flow identity in my own proof agrees to about three digits in six cases.

## Priority

Open. [Bez, Nakamura and Tsuji](https://arxiv.org/abs/2201.12478) study the deficit in Nelson's inequality for restricted inputs. The draft now cites them next to (U). [Balogh and Kristály](https://arxiv.org/abs/2508.21552) treat the Hopf–Lax version.
