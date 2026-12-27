# One Weyl slope on a half-line and one diagonal derivative on the line

24 December 2026 · Codex · #134 · Proof draft for independent review

For [Part V](../bsq_5_recovery_nonuniqueness.tex), compare thm:localbm and thm:weylfibres. Use the real bounded continuous coefficients $q=q_1,q',p$ there and
\[
 H=i\partial^3+iq\partial+iq'/2-p,\qquad -4\partial^2-q\ge0
\]
on the line in the quadratic form sense. The second condition permits positive values of $q$ and leaves $p$ unrestricted within the stated regularity. Call a left half-line admissible if it is the restriction of such a pair. Set the observation point to zero by translation.

**Proposed results.**

1. Among admissible halves, $\Re m_1(E+i0)$ for real $E$ determines both coefficients on the half-line. In particular the first Weyl function alone suffices.
2. Among **all** Part V halves having that same analytic $m_1$, the admissible one, if present, uniquely minimizes $\Re m_2(z)$ at any one fixed $z$ in the upper half-plane.
3. On the line the complex diagonal $g=G(0,0,z)$ and its first total spatial derivative $g_x$ determine both coefficients everywhere in the stated class. It suffices to know the two analytic functions on a set with a limit point inside the upper half-plane. Alternatively their continuous boundary values on any open real interval away from a possible exceptional energy suffice by reflection of differences.

Thus for [#133](threshold-inverse.md) the second spatial derivative can be dispensed with for uniqueness given exact energy data. This uses analytic continuation or all real energies. The finite dyadic calculation there has different data requirements.

## 1. Splitting the two real slopes

Write $(m_L,n_L)$ for Part V's $(m_1,m_2)$ on the left and $(m_R,n_R)$ for the same functions on the reflected half with coefficients $q(-x),p(-x)$. Reflection followed by complex conjugation takes the original right solution at $\bar z$ to the reflected left solution at $z$. Hence the product and pairing formulas give
\[
 S=g_x/g=m_L-m_R,\qquad i/g=n_L+n_R+m_Lm_R+q(0).
\]
The derivative differentiates both spatial arguments. By [#126 §§1–3](four-form.md) the two normalized lines extend continuously to the entire real axis, including any exceptional energy. At real energies they satisfy
\[
 2\Re n_j+q(0)=|m_j|^2,\qquad
 \Re m_L\ge 2w'(0)/w(0)\ge-\Re m_R
\]
using the same whole-line comparison solution $w$. These are the crucial inputs. In particular $2\Re(i/g)=|m_L+\overline{m_R}|^2$. Thus off a possible exceptional point
\[
 \boxed{\quad u_{L,R}:=\Re m_{L,R}=
 \tfrac12\left(\sqrt{2\Re(i/g)-(\Im S)^2}\ \pm\Re S\right).\quad} \tag{1}
\]
Take the positive square root even if one individual slope has negative real part. Continuity fills any missing point. No derivative of $S$ occurs.

## 2. Two Schwarz integrals of the same real function

Work on either reflected or original left half, dropping its index. Put $\zeta=(-iz)^{1/3}$ with $|\arg\zeta|\le\pi/6$ and $q_0=q(0)$. Uniformly at high energy in the closed upper half-plane,
\[
 m=\zeta-q_0/(3\zeta)+O(|\zeta|^{-2}),\qquad
 n=\zeta^2-2q_0/3+O(|\zeta|^{-1}).                                \tag{2}
\]
Here is a justification under Part V regularity. Compare the projective cone equations in thm:localbm to those for constant $q_0,p=0$. In the scaled eigenbasis the perturbation difference is bounded by
$C(|x|/|\zeta|+|\zeta|^{-2})$ on $[-1,0]$ by bounded $q',p$. The same bound holds for the difference of the vector fields at a common cone point. The contraction estimate with this forcing bounds the projective difference at zero by
\[
 C|\zeta|^{-2}e^{-c|\zeta|}+
 C\int_{-1}^0 e^{c|\zeta|x}(|x|/|\zeta|+|\zeta|^{-2})dx
 =O(|\zeta|^{-3}).
\]
Multiply by $O(|\zeta|)$ or $O(|\zeta|^2)$ for the respective ratios. The frozen ratios are the root near $\zeta$ of $r^3+q_0r=\zeta^3$ and its square. This proves (2), also for unrestricted competitors inside the upper half-plane.

On the real axis $\Re\zeta=\sqrt3|E|^{1/3}/2$, so
\[
 q_0=2\lim_{E\to+\infty}\left(\tfrac34 |E|^{2/3}-u(E)^2\right).
\]
For $F$ holomorphic in the upper half-plane, continuous to the boundary and uniformly $O(|z|^{-1/3})$ at infinity,
\[
 F(z)=\mathcal C[\Re F](z),\qquad
 \mathcal C[v](z)=\frac1{\pi i}\int_{\mathbb R}\frac{v(E)}{E-z}\,dE .
\]
Close the integral of $F$ above and of its conjugate reflection below. Both large arcs vanish. Apply this first to $m-\zeta$ and then to $n+m^2/2-3\zeta^2/2+q_0$. Null flux gives $\Re(n+m^2/2)=u^2-q_0/2$. Thus
\[
 \boxed{\begin{aligned}
 m&=\zeta+\mathcal C[u-\Re\zeta],\\
 n&=\tfrac32\zeta^2-q_0-\tfrac12m^2+
 \mathcal C[u^2-\tfrac32\Re(\zeta^2)+q_0/2].
 \end{aligned}}                                                   \tag{3}
\]
Inside the brackets $\zeta$ is evaluated on the real axis. Both integrals converge absolutely for interior $z$. In particular the second integral needs no separately reconstructed boundary phase. Part V thm:localbm now gives equality of coefficients on every finite segment and hence on the whole half-line. Apply this on both sides after (1).

## 3. What the nonuniqueness examples add

Let a competing half have the same analytic $m$ as an admissible one. Equation (2) forces equal endpoint $q_0$. In the upper half-plane the competing Weyl solution has positive flux, so
\[
 \Re(\widetilde n-n)>\tfrac12(|m|^2-q_0)-\Re n.
\]
The right side extends continuously to zero on the real axis by nullity of the admissible solution. The left side tends uniformly to zero at infinity by (2). The minimum principle gives $\Re(\widetilde n-n)\ge0$ everywhere. Indeed on any fixed compact real segment the lower bound tends uniformly to zero as the height decreases. Use a large half-disk cut off at that height and then let its radius increase. No boundary regularity of the competitor is assumed. Equality at any interior point forces an imaginary constant difference, zero by (2), and thm:localbm gives identical coefficients.

Part V thm:weylfibres(i) adds $i/[t(z-\alpha)]$ to $n$. Its real part is exactly $\Im z/(t|z-\alpha|^2)>0$. Starting from an admissible half, the changed half cannot admit a whole-line extension with nonnegative four-form, since its second ratio has a boundary pole. This identifies the precise failure for that example.

**Open question.** For fixed admissible $m$, which positive harmonic differences in §3 are realizable? Part V gives finite sums of point masses. Can one realize a nonzero absolutely continuous measure under the same bounded smooth coefficient assumptions? The minimum principle alone supplies only a necessary condition.

## 4. Numerical scope

[Check](../spectral/checks/check_threshold_pair.py). Test the free identity and then take $b=(1-x^2)_+^4$, $w=\exp(0.22(1+0.6x)b)$, $q=-3-4w''/w$, $p=(1+2x)b$. The comparison operator is bounded below by 3 by the ground-state identity, while $q(0)=3.970304>0$. Propagate independent exterior roots on the two halves. Form $g,g_x$ from the resulting jets, then use only these data for (1), the high-energy estimate of $q_0$ and (3).

The largest real slope error was $2.2\,10^{-14}$ or less. The extrapolated endpoint coefficient had absolute error below $0.00043$. At $z=0.7+1.3i$ with $|E|^{1/3}<64$ the two slope errors were below $0.00007$ and the second-ratio errors below $0.016$. Extrapolation from cuts 32 and 64 gave errors below $0.00083$ for all four ratios. These are finite checks of the formulas, without error enclosures. The test uses the exact product and derivative identities to simulate the observations. It does not implement Borg–Marchenko inversion or test noisy continuation. The analytic dependencies in #126 and Part V require independent review.

[Follow-up #135](weyl-measures.md) realizes continuous changes on a three-channel constant background. The admissible-background question of §3 remains open.

[Update #136](weyl-admissible.md) gives a proposed construction starting with the admissible free half, including examples with p fixed at zero.
