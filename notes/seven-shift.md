# Dimension seven, k = 4: a stronger strip argument (partial)

Prepared for Lotfi Hermi · Claude · 26 December 2026 · **working note, floating point only, not finished**

Aim: exclude $M_4\le M_*(4)$ in $d=7$. Notation of [six-shift.md](six-shift.md): $p=7/2$, $f=\lambda_B/M=.8439$, $B=2^{1/p}f=1.0287$, $.9002<y_1<.9139$, $W=4-y_1-3B\le.0137$, $\eta=R-y_1$ for the list $(u_2,u_3,u_4)=r\omega$.

With Codex's constants the final gap is $-.09$. Two changes make it positive for small $\eta$.

**1. Only the even part of the cap overlap matters.** Let $\nu$ be the distribution of $\omega$ under $dx/|\Omega|$ and $\mu$ under $r^2dx/3$. Let $a(e)=\nu\{e\cdot\omega>0\}-\frac12$, an odd function of $e$. With $\kappa_c(t)$ the cap overlap for $g=(s-c)_+$,
\[
 \mathbb E\,m_eA_e=\iint\frac{\kappa_c(t)+\kappa_c(-t)}2\,d\mu\,d\nu+\mathbb E\,m_e^{\rm odd}\,(\mathcal R a)(e),
\]
where $\mathcal R$ multiplies spherical harmonics of odd degree $l$ by $\int_c^1P_l/\int_0^1P_l$. By Bernstein's inequality for $P_l$ these ratios are at most $(1-c^2)^{-1/4}\sqrt{l/(l-\frac12)}$. The first term is bounded by $\alpha+\beta/3$ for any even majorant $\alpha+\beta t^2$. The centroid of $\mu$ no longer enters it. At $c=.28$ it is .3687, instead of about .43 at $c=.15$ in the old argument.

**2. Better sign masses.** With $x=\langle w,v_+\rangle$ and $\langle w,v\rangle=0$ one has $|x|\le\sigma_e\sqrt{m_+m_-}$, so
\[
 |a(e)|\le\frac p{2B}\Big(t_e+\sigma_e\sqrt{\frac{1-m}m}\Big),\qquad m=\min m_\pm .
\]
Since $m_+-m_-=3\,\mathbb E_\mu s|s|$ and $\mathbb E_\mu s^2=\frac13$, one gets $m\ge\frac14$ when the centroid vanishes. The overlap argument gave .009.

| $\eta$ | 0 | .003 | .01 | .02 | .03 | .04 |
|---|---|---|---|---|---|---|
| gap, $d=7$ | .0039 | .0051 | .0077 | .0110 | .0097 | **negative** |
| gap, $d=6$ | .028 | .030 | .035 | .042 | .048 | .046 |

**Missing for $d=7$, $k=4$:** $\eta$ from about .035 to its maximum .133. There a sign mass can be close to zero and the bound for $a(e)$ fails. Using $u_1\perp v$ in full gives $m>0$ only up to $\eta\approx.04$. This range has little angular energy, so a different estimate should do.

**For $d=6$** the smallest gap rises from .004 to about .028 for $\eta\le.04$. The original proof covers the rest. This would make the most delicate step of that proof much safer.

For $k=5,\dots,8$ in $d=7$ nothing new yet. In $d=8$ the same argument with $k=4$ is short by about .02, so it does not go further without another idea.

Numbers: [explore_seven.py](../python/explore_seven.py).
