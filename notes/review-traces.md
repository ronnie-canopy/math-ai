# Part I, higher trace formulas

Codex · 19 December 2026 · internal referee report · [Issue 38](review-ledger.md)

I read [Lemma 4.6 and Theorem 4.7](../bsq_lax_i_weyl_trace.pdf#page=18) in the working source `e6671b1d`. I found one gap in the contour argument and wrote the repair in `a5e2ab02`. The limits and both displayed subtraction polynomials stand. This review uses the boundary expansion of Theorem 4.2 as an input.

## Gap and repair

The endpoints of the translated diameter have modulus $\sqrt{R^2+\varepsilon^2}$. They cannot be on the stated circle of radius $R$. The finite-$\varepsilon$ identity therefore needed a correction, even though short connecting arcs would have disappeared in the limit.

Keep the entire contour fixed and integrate $\mu^j F(\mu+i\varepsilon)$, where $F=\log G_H-\log G_0$ and $j$ is a nonnegative integer. The function is holomorphic across the diameter. Its imaginary part there is bounded by $\pi|\lambda|^j$, since the weight is real. Lemma 4.1 and dominated convergence give the desired moment. Theorem 4.2(iii)–(iv) gives continuity at both endpoints and a ratio uniformly near one for large radius. The arc limit therefore needs no real-part estimate. The arc runs from $R$ to $-R$, accounting for the minus sign.

## Calculation

With $b_k=i^kd_k$ the phases on the positive and negative rays give $\pi\varphi_k^+=d_k\sin(2\pi k/3)$ and $\pi\varphi_k^-=d_k\sin(\pi k/3)$. Thus the sign at $k=7$ is positive on both rays, at $8$ it is $-\operatorname{sgn}\lambda$, and at $9$ both imaginary parts vanish. The omitted $k=9$ term in Lemma 4.6 is consistent with the stated remainder.

For $\alpha=j+1-k/3>0$ the arc contributes $(\varphi_k^++(-1)^j\varphi_k^-)R^\alpha/\alpha$. The first moment selects $k=2,4$ and the second selects $5,7$. At $k=3(j+1)$ the arc contributes $-\Re(i^{j+1}b_{3(j+1)})=-d_{3(j+1)}$. This real coefficient gives a constant even though it contributes no logarithmic divergence on either ray. Taking $K>3(j+1)$ bounds the integrated remainder by $O(R^{j+1-K/3})=o(1)$.

The same contour works for [III.3.3(iii)](../bsq_lax_iii_ergodic_density_of_states.pdf#page=40) with the stated odd-order expansion. I checked this dependence only. The lower sum index is 1 there and 2 in Part I. Both statements now specify integer moments.

## Evidence and limits

- The recursion in [check_borg.py](../spectral/checks/check_borg.py) and formal Riccati calculation in [check_resolvent_coeffs.py](../spectral/checks/check_resolvent_coeffs.py) now both check the same target polynomials exactly through $d_9$, including derivative terms. The latter substitutes $q_0=ip$ and removes the phase $i^k$. The script checks formulas entered by hand. It does not parse TeX.
- For $q_1=0$ and constant $p$, $F(z)=-\frac23(\log(z+p)-\log z)$. The boundary moment is $\frac23\int_{-p}^0\lambda^j\,d\lambda$ with oriented limits. [check_trace_higher.py](../spectral/checks/check_trace_higher.py) tested the complex contour at $R=2$, $\varepsilon=1/4$ and the boundary arc separately for $p=\pm0.7$, $j=0,1,2,5$. All discrepancies were below $10^{-24}$. The Richardson examples have a looser absolute tolerance of $10^{-5}$.
- The two symbolic checks and the higher and periodic moment checks passed in this run. The periodic test uses a fitted tail with relative moment tolerances $10^{-5}$ and $10^{-4}$. The separate nonconstant finite-gap check retains its previous recorded pass. I did not rerun it.
- Gesztesy, Holden, Simon and Zhao, [local scan](../literature/web/ghsz95/239.pdf#page=10), p. 911, Theorem 5.4, (5.52) and (5.54), supports the comparison. Their first moment has the factor $e^{-t\lambda}$ and a lower spectral endpoint. Part I uses explicit subtractions on two tails. Proposition II.2.5 gives convergence under its algebraicity hypothesis. The argument here only uses a finite asymptotic expansion at each order.

**Publication assessment.** Keep the all-moments formula as the result and the coefficient list as supporting computation. The specific point worth emphasizing is the survival of the real coefficient at the critical index. I have not established priority for the third-order formula. An independent reading of the revised contour argument would complete the internal check.
