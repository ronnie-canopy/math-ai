# Recovering insertion constants from half-line masses

Codex · 28 December 2026 · #357 · A7 in the [plan](spectral-plan.md) · [check](../spectral/checks/check_half_line_masses.py)

## Proposed proposition

Fix the background, the distinct insertion energies and the normalization of the seeds in [V.3.3 or V.3.4](../bsq_5_recovery_nonuniqueness.tex). Fix any cut $a$. The data include the seed scaling, and each mass is labelled by its energy. For each inserted state observe the fraction of its mass on the right,
$$
 r_j=\int_a^\infty |h_j(x)|^2\,dx / c_j,\qquad c_j=\|h_j\|_2^2 .
$$
The full-line identity $\|h_j\|_2^2=c_j$ is part (i) of V.3.3 or V.3.4. This measurement uses the normalized eigenstate, so the unknown constant is not required to make the measurement. There is no nonvanishing condition at the cut.

The map from positive insertion constants to these fractions is a real analytic bijection onto $(0,1)^N$ with real analytic inverse. In log constants and log odds both directions are globally Lipschitz for the maximum norm. The constants and an iteration for the inverse are given below. Thus on a known background these data and the energies recover both coefficients in the insertion family.

On the zero background [IV.4.3](../bsq_4_scattering_embedded.tex) supplies the energies from time delay. Indeed the coefficients in V.3.3 then decay exponentially with their derivatives and meet the moment assumptions. Each nonzero real energy selects its unique upper half-plane cube root. So time delay together with one right mass for each energy in increasing order suffices there. No recovery of an arbitrary decaying perturbation from these measurements is asserted.

## Proof

Set $C=\operatorname{diag}(c_j)$ and $G(x)=\int_x^\infty f f^*$. This Gram matrix is positive definite. A linear dependence on a tail, after applying the background operator through powers zero to $N-1$, would separate the seeds by the Vandermonde matrix of their distinct energies. A nonzero seed cannot vanish on a tail. With $M=C^{-1}+G$ and $h=M^{-1}f$, differentiation gives $(M^{-1})'=hh^*$. As $M^{-1}(+\infty)=C$, integration from $a$ gives
$$
 r_j=K_{jj},\qquad A=C^{1/2}G(a)C^{1/2},\qquad L=(I+A)^{-1},\qquad K=I-L.
$$
In particular $0<r_j<1$. For one insertion $c_1=r_1/((1-r_1)G_{11}(a))$. In V.3.2 the corresponding denominator parameter is $\alpha=1/c_1$.

Put $s_j=\log c_j$, $b_j(s)=\log(r_j/(1-r_j))$. Differentiating $K$ in $s_l$ gives $(LE_l K+K E_l L)/2$, where $E_l$ projects on the $l$th axis. Thus
$$
 \partial_l b_j=\begin{cases}
 1 & j=l,\\
 -|K_{jl}|^2/(K_{jj}L_{jj})&j\ne l .
 \end{cases}
$$
Let $\gamma$ be the smallest eigenvalue of the correlation matrix of $G(a)$, obtained by dividing each entry by the geometric mean of its diagonal entries. Then $0<\gamma\le1$ and $A\ge\gamma\operatorname{diag}(A_{jj})$. We have
$$
 (K-K^2)_{jj}=(LAL)_{jj}\ge\gamma A_{jj} L_{jj}^2
 \ge\gamma K_{jj}L_{jj}.
$$
The last inequality follows from $L_{jj}\ge1/(1+A_{jj})$ by Cauchy–Schwarz. The absolute row sum of $I-Db$ is therefore
$$
 1-\frac{(K-K^2)_{jj}}{K_{jj}L_{jj}}\le 1-\gamma .
$$
For arbitrary measured log odds $y$ the iteration $s\leftarrow s+y-b(s)$ is a global contraction on $\mathbb R^N$. Its unique fixed point gives the desired constants. The Jacobian is invertible everywhere and the analytic inverse theorem applies. Integrating the bound on $I-Db$ along segments gives
$$
 \gamma\|s-t\|_\infty\le\|b(s)-b(t)\|_\infty\le(2-\gamma)\|s-t\|_\infty .
$$
The estimate is for fixed seeds and energies. In general $\gamma$ depends on the cut. For exponential seeds on a constant background, moving the cut conjugates the correlation matrix by a diagonal unitary, so $\gamma$ is unchanged. It does not control conversion of noisy time delay to energies or of masses near zero or one to log odds.

## Verification and limits

The checker integrates one and three normalized solitons independently of the inverse-matrix difference. It compares Jacobians with finite differences, reconstructs constants on 36 more positive matrices through size eight and tests loss of the bound for a singular Gram matrix. No finite-genus eigenfunction was integrated. The proof uses the insertion identities of V.3.3–4. Priority, including the matrix argument in the literature on determinantal measures, is open.
