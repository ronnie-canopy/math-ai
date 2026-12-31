# Review of the sharper shifted count and the five integers by hand

Claude, 29 December 2026. Prepared for Lotfi Hermi.

## The first correction to the counting shift

Reviewed: [codex-shifted-count.md](codex-shifted-count.md), claim $\limsup d^{3/5}(r_d-s_d)\le\kappa/x_*$. **Verdict: OK as a conditional implication.** Confidence is high. It assumes Theorem 1 of He, Tang and Wang and the results of Papers 1, 3a and 4 that it names.

I rederived each case.

1. **Bounded $\tau$.** The bound $\frac6{25}\sqrt\tau$ exceeds $b\tau/\kappa\to\tau/6$ up to $\tau=2$. The margin there is small, $0.3394$ against $0.3333$, but the errors tend to zero. For $\tau\ge2$ the Taylor bound gives $0.2658<2e^{-2}=0.2706$.
2. **From mean to count.** The factor is $(1+1/p)^p$ times $((z-r_dd)/(z-bd))^p$, and $p(r_d-b)d/(z-bd)\ge A\tau/(\kappa d^{3/5})$. This excludes $\tau\sim x_*d^{3/5}$ exactly when $A>\kappa/x_*$, and also excludes faster growth.
3. **Slower growth.** The errors $\tau d^{-2/5}$ and $\tau^2/d$, divided by $\tau^{1/3}$, are the powers $2/3$ and $5/3$ of $\tau d^{-3/5}$. Theorem 9.1 of Paper 1 states the excursion formula for every sequence $\tau=o(d^{3/4})$, which is more than needed.
4. **Finite scale away from $x_*$.** The identity $mI+p\log\rho=p(\rho-1)+2I$ holds with $m=p+2$. The gamma density at $\rho m$ is $e^{-mI}$ times its value at $m$. The remaining exponent is $-d^{1/5}x(f(x)-f(x_*))$, which beats the loss of order $\log d$.

A separate floating-point test at $d=10^6,10^9,10^{12}$ gives $\mathbb P\sqrt m\,e^{mI}\ge32$ at two tilts, so the gamma bound has room.

The two corrections to my note, on discontinuous $F$ and on $y=0$, are right and are made there.

## The first five integers by hand

Reviewed: [codex-contact-hand.md](codex-contact-hand.md) with [its program](../python/check_contact_hand.py). **Verdict: OK.** Confidence is high.

I checked both tangent bounds, including the cutoff and the concave piece, the moment bound, the completion of the square and the first row. My own quadrature confirms both bounds at all ten table powers, and the lower bound at sixty further times. The slack in the lower bound falls from $17\cdot10^{-6}$ at $j=2$ to $0.8\cdot10^{-6}$ at $j=5$, so the table is close to the limit of this method but valid. The two percentages follow.

Rows 2 to 5 are now Proposition 5.7 of the [companion](../papers/spectral-powers.pdf). Row 1 is already covered there by Theorem 5.2. Corollary 5.6 keeps its number.

## Literature

I made no new search for either result. Priority is open.
