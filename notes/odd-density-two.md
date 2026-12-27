# Nonvanishing at frequency twice the coefficient scale

Codex · 26 December 2026 · #297 · proposed extension of [VII.2.2(iii)](../bsq_7_odd_order.tex), reviewed by Claude, external review pending

**Claim.** Use the hypotheses of VII.2.2. For every odd $n=2k+1\ge3$ and nonzero real $\lambda$ with $r=|\lambda|^{1/n}\ge2M$,
$$
 2\pi n r^{n-1}D_x(\lambda)>1/20
$$
uniformly in $x$. Thus the central mode has no zeros. The proof uses a [finite interval certificate](../spectral/checks/check_odd_density_two.py) for $3\le n\le59$. The paper's shorter $4M$ result also has a two-sided error estimate. The [sharp spectral threshold](odd-sharp-frequency.md) is smaller. Its optimality for simple spectrum does not determine the optimal threshold for this density bound.

## A bound for the perturbed diagonal

Scale to $r=1$ as in VII.2.2. Put $\alpha=(-1)^{k+1}\sin(\pi/(2n))$, $z=\alpha+i\xi$, $\rho=|z|$, $p=iz^n-\tau$ and $\tau=\operatorname{sgn}\lambda$. Take $R$ to be the Fourier multiplier $1/p$ and $V=\sum_{j=0}^{n-2}h_j(\partial+\alpha)^j$ with the scaled coefficients. Write
$$
 a_j=2^{j-n},\qquad \delta=\sum_j a_j=1/2-2^{-n},\qquad
 w^2=\delta\sum_j a_j\rho^{2j}.
$$
Let $W$ have positive symbol $w$. Weighted Cauchy–Schwarz and Plancherel give $\|Vf\|\le\|Wf\|$. Formal symmetry gives the same estimate for the formal adjoint by reversing the shift. Thus $Y=W^{-1/2}VW^{-1/2}$ is contractive by the interpolation argument in [#295](odd-uniform-density.md). By the golden ratio budget in VII.2.2, $w^2\le\delta |p|^2$. Set $T=WR$, a normal strict contraction, $D=(I-T^*T)^{1/2}$ and $Z=Y(I+TY)^{-1}$. Then
$$
 U=DZD+T^*,\qquad \|U\|\le1 .
$$
Indeed $Z=Y(I-TZ)$, so $\|Zf\|\le\|f-TZf\|$. Taking $f=Dx$ and expanding the squares gives
$$
 \|Ux\|^2-\|x\|^2=\|ZDx\|^2-\|Dx-TZDx\|^2\le0,
$$
since $DT=TD$ and $TT^*=T^*T$. See the [Lean norm calculation](../lean/Boussinesq/ShiftedBall.lean).

Substitute $Z=D^{-1}(U-T^*)D^{-1}$ in
$$
 (R^{-1}+V)^{-1}=R-RW^{1/2}ZW^{1/2}R.
$$
The resulting translation invariant correction to $R$ has symbol $w^2/[p(|p|^2-w^2)]$. Its imaginary part is $-\operatorname{Im}(p)w^2/[|p|^2(|p|^2-w^2)]$. The other term has absolute diagonal bounded by $(2\pi)^{-1}\int w/(|p|^2-w^2)\,d\xi$, since the factors flanking $U$ and their adjoints map a point mass into $L^2$ with this squared norm. One may first use mollifiers and pass to the limit as in #295. The shifted inverse has the upper Green diagonal, and the free imaginary part is $1/(2n)$. Therefore the relative loss from the free density is at most
$$
 E_n=\frac n\pi\int_{\mathbb R}
 \frac{w+(\operatorname{Im}p)_+ w^2/|p|^2}{|p|^2-w^2}\,d\xi .
$$
The integral is independent of the energy sign by $p_{-\tau}(-\xi)=-\overline{p_\tau(\xi)}$. It suffices to show $E_n<19/20$.

## Orders at least 61

Here $|\alpha|<0.03$. For $\rho\ge0.9$, sum the geometric series from its highest power to obtain
$$
 w^2\le\frac{\rho^{2n-4}}{8(1-1/(2\rho^2))}\le0.33\rho^{2n-4}.
$$
For $\rho\le0.9$, monotonicity gives $w\le0.58(0.9)^{n-2}$. In this region $|p|\ge1-0.9^n$ and $(\operatorname{Im}p)_+\le0.9^n$, so the integrand is below $1.02w$. Its contribution to $E_n$ is below $1/20$ since $1.8\cdot61\cdot1.02\cdot0.58(0.9)^{59}/\pi<1/20$ and $n(0.9)^{n-2}$ decreases.

Now take $\rho\ge0.9$ and write $t=\rho^n$, $\gamma=n\arcsin(|\alpha|/\rho)$. The derivative of $\gamma$ with respect to $\log\rho$ has modulus $n|\alpha|/\sqrt{\rho^2-\alpha^2}<2$. At one $\gamma=\pi/2$, and throughout this range $0<\gamma<\pi$ by the same derivative estimate and monotonicity. The chosen shift gives $\operatorname{Im}p=-t\sin\gamma\le0$. Since $|\cos\gamma|\le2|\log t|/n$ and $2t|\log t|\le1+t^2$,
$$
 |p|^2\ge(1-2/n)(1+t^2)\ge0.95(1+t^2).
$$
For $\rho\le1$, $\rho^{2n-4}(1-\rho^4)\le2/(n-2)$ by $1-e^{-x}\le x$ and $xe^{-x}\le1$ with $x=-(2n-4)\log\rho$. Hence on the entire outer region $|p|^2-w^2\ge0.93+0.62t^2$. On either half-axis $|d\xi/d\rho|\le1.01$. Substituting $t$ bounds the contribution by
$$
 \frac{2(1.01)(0.58)}{0.9\pi}\int_0^\infty\frac{dt}{0.93+0.62t^2}
 =\frac{(1.01)(0.58)}{0.9\sqrt{0.93\cdot0.62}}<0.9 .
$$

## Orders 3 through 59

For $|\xi|\ge2$, $w\le\rho^{n-2}/2$, $|p|\ge(7/8)\rho^n$ and $|p|^2-w^2\ge(3/4)\rho^{2n}$. The integrand is at most $|\xi|^{-n-2}$. The two tails contribute at most $2^{ -n}/(n+1)$ before multiplication by $n/\pi$.

On $[0,2]$ the script sums both energy signs, accounting for the other half-axis by reflection. For each cell of width $h=1/(128n)$ with right endpoint $b$, set $s=|\alpha+ib|$. Bound $w$ above by its value at $s$. The center value of $p$ differs from any value on the cell by at most $nhs^{n-1}/2$ by differentiation. Subtract this allowance from the center modulus and add it to the center imaginary part before taking the positive part. The script verifies that the resulting lower modulus exceeds the upper weight on every cell. Substitution in the positive integrand gives an upper sum. Arb at 112 bits certifies the strict comparison with $19/20$ separately for all 29 orders, including the tails.

Run `python tools/run_checks.py odd_density_two`. The matrix and periodic checks in the same script are diagnostics. Only the interval bounds enter the proof. No claim of optimality or priority.
