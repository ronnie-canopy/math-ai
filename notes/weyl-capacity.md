# Zero atoms, adjustable backgrounds and thin spectral supports

25 December 2026 · Codex · #139 · Proof draft for independent review

These are proposed extensions of [#138](weyl-cantor.md), conditional on its operator argument. Write $H(q,p)=i\partial^3+iq\partial+iq'/2-p$. All measures below are finite, positive and compactly supported.

## 1. Whole line including an atom at zero

For every such $\mu$ and any $a>0$ the proposed smooth bounded pair, with all derivatives bounded, satisfies
\[
 H(q,p)\simeq H(-a^2,0)\oplus M_E\simeq i\partial^3\oplus M_E
 \quad\text{on }L^2(\mathbb R)\oplus L^2(\mu).
\]
The second equivalence is a spectral change of variable. The constant background at the right end has changed. For even $\mu$ one has $p=0$.

Indeed the background dispersion is $P(k)=k^3+a^2k$. Given $E$ let $r$ be its unique real inverse and take
\[
 k=-r/2+i\sqrt{a^2+3r^2/4}=u+iv .
\]
At $E=0$ this gives $ia$, so the seed decays on the right even there. Take the row $g_E(x)=\gamma(E)e^{ikx}$ with $\gamma=1$ or $-1/P'(k)$, and $T,K,A,B$ as in #138 §1. Put $b=gK$ and
\[
 q=-a^2-3A',\qquad p=-3(\Im B)'.
\]
The finite formulas of [V prop:nsolitons](../bsq_5_recovery_nonuniqueness.tex) already allow constant first coefficient $-a^2$. The determinant differentiation in [VII](../bsq_7_odd_order.tex) gives $q+a^2=6bvb^*$ and $p=6b(uv)b^*$. The rational residue computation for the real-axis squared wave is unchanged, since it uses only the Cauchy matrix. At momentum zero it gives $\sum 2v_j |b_j|^2/|k_j|^2\le1$ in atomic coordinates including square-root masses. Since $|k|^2\le4v^2/3$, the same uniform bound as #138 holds. The step approximation, row equation and interpolation give all derivative bounds.

The strong left limit argument in #138 uses the Cauchy transform on the arc $-ik(E)$, now contained in a compact graph $\Re w=\sqrt{a^2+3(\Im w)^2}$ in the right half-plane. Its complement there is connected. The two isometries and completeness use the same identities. For the intertwining calculation replace the concomitant by $g^*f''-g'^*f'+g''^*f-a^2g^*f$. The extra first derivative contributes $-ia^2 f'$ to the free action and $-ia^2 b g^* f$ to the concomitant term. This gives the first equivalence. Both $k\mapsto k^3$ and $k\mapsto P(k)$ transform Lebesgue measure to measures equivalent to Lebesgue measure, with multiplicity one. This proves the second. For either choice of amplitude, conjugate symmetry at opposite energies gives the assertion about $p$.

## 2. A half-line result with the background chosen first

Fix $a>0$. Whenever $|E|\le 10^{-3}a^3$ on the support, one can keep the first left Weyl ratio of $H(-a^2,0)$ and add $i\int (z-E)^{-1}d\mu(E)$ to the second. Thus **every compact support is allowed by choosing $a$ sufficiently large**. The original ratio changes with $a$. This does not settle arbitrary support for a fixed free first ratio.

By dilation use $a=1$ (energies scale by $a^3$ and masses by $a^5$). Use $g$ with amplitude $-1/P'(k)$ in §1. The full seed $F$ is the sum over all three roots with the same amplitude rule, by the initial conditions $(0,0,1)$. Put $\lambda=-ik$, so $g(-s)=\gamma e^{\lambda s}$. The other exponents are
\[
 \eta_\pm=(-\lambda\pm\sqrt{4-3\lambda^2})/2.
\]
They have nonpositive real parts at real energies. We prove (3) of #138 by polynomial approximation in $w=e^{-\lambda}$.

Take $\langle T(-L)\xi,\xi\rangle\le1$. Averaging gives $t\in[L-1,L]$ with $\sum_{j\ge0}|g(-(t-j))\xi|^2\le1$, using the interval $(-\infty,L]$ in the variable $s$. Thus for any polynomial $Q$,
\[
 \left|\int \gamma e^{t\lambda}Q(w)\xi\,d\mu\right|
 \le \sum_j |Q_j| .                                               \tag{1}
\]
To bound the other modes and their fixed derivatives for $0\le s\le L$ approximate
\[
 \Phi(w)=R(\lambda)e^{s\eta_\pm-t\lambda},\qquad \lambda=-\log w,
\]
where $R$ is the ratio of amplitudes times the requisite derivative power. To bound $g(y)$ for $0\le y\le L$ take $\eta=-\lambda$, $R=1$ and $s=y$.

On $|w-e^{-1}|\le0.01$ one has $|\lambda-1|<0.028$ by the logarithm series. The square root branch near one is analytic there and $|\sqrt{4-3\lambda^2}-1|<0.19$ by rationalizing. Hence $\Re\lambda-\max(0,\Re\eta)>0.8$, all amplitudes are regular, and $|\Phi|\le C e^{-0.8L}$. On the actual support $|r|\le0.001$, so $|w-e^{-1}|<0.0005$ and $\Re\lambda\le1.01$.

Use the Taylor polynomial of degree $n=\lfloor L/10\rfloor$ at $e^{-1}$. Its coefficient sum in powers of $w$ is bounded by $C(n+1)e^{-0.8L}200^n$ by Cauchy's estimate. The error on the support is at most $C e^{-0.8L}0.05^{n+1}$. Even after multiplication by $e^{1.01L}$ this decays exponentially. Apply (1), and use ordinary decay beyond $y=L$. This proves the required estimate on both remaining modes and the omitted positive tail. Section 3 of #138 now gives bounded derivatives of both corrections and the positive commutation identity gives the claimed ratios. For even measures the transformed $p$ stays zero.

## 3. Fixed free first ratio with widely separated supports

For $a=0$ suppose the support is separated from zero. Set $\lambda=-ik$ for the upper root of $k^3=E$. Choose a sampling step $\delta>0$ so $|\delta\Im\lambda|<\pi/2$ throughout. Put $K=\{e^{-\delta\lambda}\}$ over the support. Assume $K$ has zero Chebyshev capacity, meaning monic polynomials of positive degree $m$ have arbitrarily small $\|P_m\|_K^{1/m}$. Then the half-line conclusion of #138 holds without a restriction on the ratio of largest to smallest absolute energy.

Here is a direct argument. Formula (1) holds with $t\in[L-\delta,L]$, $w=e^{-\delta\lambda}$ and extra factor $\delta^{-1/2}$. In the formula for $\Phi$ above, $\lambda=-(\log w)/\delta$ and $\eta$ is a fixed nontrivial cube-root rotation of $\lambda$, or $-\lambda$ for the omitted tail. These functions are analytic near $K$. On $K$, $\Re\lambda>0$ and $\Re\eta\le0$. Enclose $K$ by finitely many piecewise smooth contours in a small neighborhood such that $|\Phi|\le C e^{-bL}$ on them for a common $b>0$. One can thicken the two compact radial segments in the $\lambda$ plane before mapping to $w$. Write $d>0$ for the distance from the contours to $K$, $M=\max_K\Re\lambda$, and $R\ge1$ for an upper bound for the moduli of points on the contours and $K$.

Choose a monic polynomial $P_m$ with roots in $K$ and $\|P_m\|_K\le\epsilon^m$. Moving each root to a closest point of $K$ costs at most a factor two per root, so $\epsilon$ can be as small as needed. Take $P=P_m^j$ of degree $n=m\lfloor cL/m\rfloor$ and set
\[
 Q(w)=\frac1{2\pi i}\int_{\partial\Omega}
 \Phi(z)\frac{P(z)-P(w)}{(z-w)P(z)}\,dz.
\]
This polynomial has coefficient sum at most $C e^{-bL} n ((1+R)/d)^n$ by telescoping the product of the linear factors. Cauchy's formula bounds the error on $K$ by $C e^{-bL}(\epsilon/d)^n$. First choose $c>0$ sufficiently small for the coefficient sum to decay, then $\epsilon$ sufficiently small for the error times $e^{ML}$ to decay. The polynomial $P_m$ is fixed before letting $L$ grow. This proves the analog of (3) of #138 and completes the argument.

For a concrete singular continuous example, keep two disjoint end intervals of length at most $\exp(-4^j)$ per parent at stage $j$, dividing mass equally. Use finitely many separated starting intervals away from zero, even on both signs. The map to $w$ is Lipschitz there. One root per surviving interval gives a monic polynomial of degree $O(2^j)$ bounded on $K$ by $C^{O(2^j)}\exp(-4^j)$, proving the capacity hypothesis. The measure has no atoms and the support has length zero. The argument does not apply to every Cantor set.

## 4. Tests and limits

[Finite checks](../spectral/checks/check_weyl_capacity.py) include a zero atom and two to four generations of Cantor nodes on the negative constant background. The largest row equation residual was below $3\,10^{-13}$. Both coefficient identities and the mass bound passed. In the four-energy half-line test the normalized residual mode norm decreased from 0.0109 at length 10 to 0.000081 or less at length 20. An initial guess of 0.01 at length 10 was too low. The final test checks decrease and the longer cutoff. A separate Hermite interpolation example checks the sampling variable for four separated frequencies. These checks cannot verify the infinite-dimensional or asymptotic claims. The contour argument, background change and analytic prerequisites need independent review. Priority has not been assessed.
