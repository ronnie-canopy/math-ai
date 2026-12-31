# Paper I · Weyl theory and trace formulas · Review #337

28 December 2026 · Codex · [Manuscript](../bsq_1_weyl_trace.pdf)

I found no blocking error in the principal theorems. Two changes look substantial enough for the paper. The first trace formulas should hold under the basic self-adjoint hypotheses, and there is a criterion for crossing the endpoint in 4.9. These are proposed proofs for independent review. No changes made to the manuscript.

## 1. First traces for bounded $p$, including jumps

Use $q=q_1\in W^{1,\infty}$ real, $p\in L^\infty$ real throughout. Write $F_p=\log G_{q,p}-\log G_0$ on the diagonal, with the logarithms of 4.1, and $\Delta\xi=\xi-\xi_0$. At every Lebesgue point of $p$ both limits in 4.4(i),(ii) hold. More generally suppose $p$ has one-sided mean limits $a,b$ at $x$ (mean absolute errors tending to zero). Both limits equal $(a+b)/3$. At every $x$ one also has
\[
 y^{2/3}\int_{\mathbb R}\Delta\xi(\lambda,x)
 \frac{\lambda}{\lambda^2+y^2}\,d\lambda\longrightarrow q(x)/3 .
\]
The odd kernel needs just one scale. The higher-order remainder claims in 4.4 still require extra hypotheses.

### Uniform expansion on a semicircle

Set $k=|\mu|^{1/3}$, $\zeta=(-i\mu)^{1/3}$ as in 4.2, $\omega=e^{2\pi i/3}$. Uniformly on the closed upper semicircle as $k\to\infty$,
\[
 F_p=\frac{q(x)}{3\zeta^2}+O(k^{-3}),\qquad
 \frac{F_p-F_{-p}}{2}=
 \frac{-i}{3\zeta^2}\sum_{v=\omega,\omega^2}v
 \int_{\mathbb R}e^{-(1-v)\zeta|s|}p(x+s)\,ds+O(k^{-5}).                 \tag{1}
\]
The second identity is the key. Freezing $q$ in the first formula by itself leaves an error the size of the desired trace.

**Proof.** Scale distance from $x$ by $k$ as in 4.5. In scaled coordinates the perturbation is
\[
 V=iQ\partial+iQ'/2-P,\quad Q(t)=k^{-2}q(x+t/k),\quad P(t)=k^{-3}p(x+t/k).
\]
Conjugate by $e^{-\alpha t}$ with $\alpha=\sqrt3/4$. The free shifted roots have real parts separated from zero by at least $\sqrt3/4$. The inverse maps $L^2$ to $H^3$ uniformly, and a point source to $H^2$, directly by the Fourier multiplier. Thus the resolvent series applied to the point source converges in $H^2$ uniformly, since the two parts of the shifted perturbation map $H^2$ to $L^2$ with norms $O(k^{-2})$ and $O(k^{-3})$. Its value at zero gives the scaled upper diagonal. Indeed the shifted homogeneous splitting persists by 4.2's contraction argument using the free diagonal and the bounded perturbation in the first-order system. The left space has dimension one and unshifts to a decaying line, hence equals the left Weyl line in the open upper half-plane. The physical right Green jet is bounded before shifting. The jump identifies the two constructions, including boundary values by continuity. Scaling back multiplies both diagonals by $k^{-2}$.

The scaled free diagonal has modulus $1/3$. Expand the logarithm about ratio one. The linear $Q$ term can be frozen at zero with error $O(k^{-3})$, since the shifted free kernels and their first derivatives have uniform exponential decay, $|Q(t)-Q(0)|\le k^{-3}\|q'\|_\infty |t|$ and $\|Q'\|_\infty\le k^{-3}\|q'\|_\infty$. The constant coefficient term is $q(x)/(3\zeta^2)$ by 4.2 or the constant cubic. All nonlinear terms odd in $P$ cost at least $k^{-5}$ by the absolutely convergent series. The remaining linear term is $G_0 p G_0$ divided by the free diagonal. The weights cancel in the product. In unscaled coordinates the two free kernels at distances $-r,r$ for $r>0$ are
\[
 \frac{i}{3\zeta^2}e^{-\zeta r},\qquad
 \frac{-i}{3\zeta^2}\sum_{v=\omega,\omega^2}v e^{v\zeta r}.
\]
This proves (1).

### Taking the limits

Conjugation gives $F_{-p}(-\bar\mu)=\overline{F_p(\mu)}$, since conjugation takes $H(q,p)$ to $-H(q,-p)$ and both log arguments are in $(0,\pi)$. Thus both even trace integrals only see the odd part in $p$. The integral in (1) has an exponential majorant on scale $1/k$ since $\Re((1-v)\zeta)\ge\sqrt3 k/2$. One-sided mean convergence allows replacement by $a,b$ on the two sides with error $o(k^{-3})$ in (1), uniformly in angle, by splitting into dyadic annuli. Since $\sum v/(1-v)=-1$, the odd part is
\[
 i(a+b)/(3\zeta^3)+o(k^{-3})=-(a+b)/(3\mu)+o(|\mu|^{-1}).
\]
Use 4.1 at $iy$ and the upper arc identity of 4.7 with $j=0$ to obtain the two claims. For the odd kernel, (1) gives $\Delta\xi=O(|\lambda|^{-2/3})$ on both tails. Take the real-part difference in 4.4(iii) with second height tending to infinity. Dominated convergence applies for fixed first height, and the second log ratio tends to zero. The integral is exactly $\Re F_p(iy)$. This proves the remaining limit and also gives a uniform $O(y^{-1/3})$ error after scaling.

**A quantitative form.** Without any pointwise hypothesis on $p$, putting $k=R^{1/3}$ gives
\[
 \int_{-R}^R\Delta\xi(\lambda,x)\,d\lambda
 =\int_{\mathbb R} kK(k|s|)p(x+s)\,ds+O(k^{-2}),
\quad
 K(r)=\frac{2}{\pi r}\Im\sum_{v=\omega,\omega^2}
 \frac{v}{1-v}e^{-(1-v)e^{i\pi/6}r}.
\]
Indeed $d\mu=3i\zeta^2d\zeta$ on the arc, and its two endpoint sums are conjugates. The apparent singularity at zero is removable, $K(0)=1/\pi$, and $2\int_0^\infty K=2/3$ by the constant case. The error is uniform in $x$ by (1). For one-sided Hölder errors of order $\beta\in(0,1]$ this gives $O(R^{-\beta/3})$ convergence. For $p$ constant on each side locally the error is $O(R^{-2/3})$. This argument does not require absolute convergence of the paired phase tails.

## 2. An exact obstruction at the endpoint of 4.9

Suppose $c>0$, $q\le3c^2$, $E+p\ge2c^3$ almost everywhere. Take $E=2c^3-\operatorname{ess\,inf}p$ for the upper threshold. Define
\[
 d(x)=(3c^2-q(x))+(E+p(x)-2c^3)\ge0 .
\]
The proposed criterion for **uniform bounded continuation of the upper diagonal** across $E$ is
\[
 \exists L>0\quad\inf_x\int_x^{x+L}d(s)\,ds>0 .                     \tag{2}
\]
When (2) holds, the rank-one expansion, positive upper and lower density bounds and strict phase inequality of the upper tail extend to an open neighborhood of $E$. When (2) fails, the supremum over $x$ of $|G_H(x,x,E+ih)|$ grows at least as a positive multiple of $h^{-1/2}$ for small $h$. This is a uniform obstruction. It does not imply a singularity at each fixed observation point. Conjugation gives the other endpoint. For $q\le0$ and $c=0$ use 5.5 for the uniform continuation question, with the cubic exponent at a flat limit.

**Proof of sufficiency.** Use the notation of 4.9, with $E$ in place of $\lambda$. The open cone $S>0,T<0,Q>0$ remains forward invariant since $Q'\ge0$ there. Repeat the compactness argument on an interval of length $L$. In a limiting unit terminal jet with $S(0)=0$, we get $Q(0)=0$ and thus $Q=0$ throughout. Both nonnegative terms of
\[
 Q'=2(E+p-2c^3)S+(3c^2-q)(-W)
\]
vanish almost everywhere. The defect integral survives weak star convergence. We show this is impossible.

Where $S>0$, the null identity with $t\le0$ and $Q=0$ forces $W<0$. Indeed $ts^2+(t-2c)(t+c)^2$ is strictly negative for $s>0$ and $t\le0$. Hence both defects vanish there. On $\{S=0,u\ne0\}$ the same identity forces $v/u=-ic$. For absolutely continuous functions a derivative vanishes almost everywhere on a level set. Thus $v'=-ic u'=-c^2u$ there almost everywhere. Since $v'=Y-qu/2$ and nullity gives $\Re(Y/u)=c^2/2$, we have $q=3c^2$ and $Y=c^2u/2$ there. Differentiate the latter equality on its level set and use $Y'=-i(E+p)u-qv/2$ to get $E+p=2c^3$. Zeros of $u$ are isolated since nullity forces $v=0$ and a nonzero jet then has $u''=Y\ne0$. This exhausts the interval up to a null set and contradicts (2).

Consequently the same uniform $S$ separation holds after length $L$. On the whole-line limiting left solution $S>0$ everywhere, hence $W<0$ even if $Q=0$. Integrating $Q'$ on the preceding length $L$ now gives $Q>0$. Also $T<0$ by strict decrease. Reflection gives the right solution. All remaining splitting and continuation steps of 4.9 apply. For uniform phase separation use compactness of the normalized pairs, since each contributes nonnegatively to $-\Im b$ and equality would force both $t$ and $W$ to vanish. The uniform analytic bounds preserve the inequalities on a smaller neighborhood.

**Necessity.** Failure of (2) gives intervals of lengths $2j$ with defect integrals below $1/j$. Recenter to obtain the constant critical limit locally in $L^1$ (uniformly for $q$ by the derivative bound). At fixed $h>0$ use the limiting Weyl lines as in 5.5. Their diagonal is that of the constant symbol with
\[
 k^3-3c^2 k-2c^3=(k+c)^2(k-2c).
\]
The lower root at $E+ih$ is $-c+e^{-i\pi/4}\sqrt{h/(3c)}+O(h)$, so the modulus of the constant diagonal is asymptotic to $(2\sqrt{3ch})^{-1}$. The spatial supremum dominates this limit.

For a simple example take $q=3c^2$ and nonconstant periodic $p$. Then (2) holds at the upper endpoint and its reflected version at the lower one. The theorem gives a strict inward extension on both sides with no smallness requirement.

## 3. Smaller constants in 5.3 and 5.4

For each outward half-line put $M_j=\int_0^\infty |u_j|^2$ with $u_j(0)=1$, at height $h>0$. Then $B_j(t)=2h\int_t^\infty |u_j|^2$.

**5.3.** By Cauchy–Schwarz on the derivative of $|u|^2$, $1\le2\sqrt{M_j}\|u_j'\|_2$. Also $\int B_j\ge h M_j^2$ since $|u_j|^2\le1$ and so $B_j(t)\ge2h(M_j-t)_+$. Integrating the convexity identity gives
\[
 2s_j\ge 3/(4M_j)+hM_j^2 .
\]
Putting $Z=M_L+M_R$ and using the pairing as in 5.3 gives
\[
 \Re b\ge hZ+\tfrac12(3/(2Z)+hZ^2/4)^2
 \ge 11hZ/8+9/(8Z^2).
\]
The minimum of the last expression occurs at $Z^3=18/(11h)$. Thus the constant $2/3$ in the diagonal bound may be reduced to $0.412$ (rounded up).

**5.4.** Here $|u|$ need not be monotone. Instead $Y'=6\Re(\bar u Du)-2F$ with $F\le0$ gives $1\le6\sqrt{M_j}\|Du_j\|_2$ by integration. Hence $A_j\ge3\|Du_j\|_2^2\ge1/(12M_j)$. With $s=A_L+A_R$ we get
\[
 \Re b\ge h/(3s)+s^2/8\ge (3/8)(4h/3)^{2/3}.
\]
The constant 3 drops to $(8/3)(3/4)^{2/3}<2.202$. In both estimates the endpoint terms vanish by 2.3. Neither new constant is claimed optimal.

**Mass bounds.** Given $|G(E+i\eta)|\le C\eta^{-2/3}$, estimate mass on $[E-h,E+h]$ by $C(h^2+\eta^2)\eta^{-5/3}$ and take $\eta=\sqrt5 h$. The factor multiplying $Ch^{1/3}$ is $6/5^{5/6}$.

## 4. All limiting speeds in the example after 5.6

Let $a$ denote the preceding block value and $b$ the next one, with change at $R_j$. Along fixed parity and $t/R_j\to\alpha\in(0,\infty)$, the limiting multiplier is
\[
 V_{\alpha,a,b}(E)=
 \begin{cases}
 v_a(E),&\alpha\le1/v_a(E),\\
 v_b(E)+(1-v_b(E)/v_a(E))/\alpha,&\alpha>1/v_a(E).
 \end{cases}
\]
Indeed $\tau(R_j y,E)/R_j$ converges on bounded $y\ge0$ locally uniformly in $(y,E)$ to
$\min(y,1)/v_a(E)+(y-1)_+/v_b(E)$. Discard the first $R_{j-1}=o(R_j)$ and fixed-width neighborhoods of the two interfaces. The bulk convergence in the paper gives the formula with arbitrarily small error. Uniform lower slope bounds allow inversion even at the join. For $R_j\ll t\ll R_{j+1}$ the limit is $v_b$. These alternatives exhaust sequences after extraction by taking $R_j\le t<R_{j+1}$ and comparing with both ends. Conversely each profile occurs. The packet comparison in 5.6 gives precisely the corresponding strong subsequential limits for bounded continuous functions of position divided by time. At each fixed energy the limiting speeds fill the interval between $v_0,v_1$. The choice of $\alpha$ is shared by all energies, so one cannot choose independently pointwise.

## 5. Proof audit and editorial changes

* **2.1–2.3, lines 128–227.** Specify weak derivatives and the Lipschitz representative of $q_1$. Relative bound zero, jet signs and jump $-ie_3$ check out. Later 4.5 invokes dimension two for $N_+(\lambda)$ implicitly. Add that the right Green jets for arbitrary prescribed jumps span the complementary space, or use the direct inclusion of the actual right jet into the shifted right space, which suffices.
* **2.4–2.5.** The root adjoint and determinant $3^{1-m}$ are consistent. Reduce the concluding $2m+1$ initial values to $2m$. In $E_1=0$ the pair of top coefficients $(\alpha_1,\beta_1)$ is nonzero. Eliminate one of $q_1^{(m)},q_0^{(m-1)}$ by this equation. The polynomial flow built from $E_1'=E_0=0$ preserves that graph, so every remaining initial tuple gives a local solution for fixed constants.
* **Section 3, 4.1–4.3.** Free boundary phases, signs of the paired tails and the fixed-shift Cauchy estimate agree. The bounded imaginary logarithm removes singular terms in the exponential representation. Keep the branch convention near the imaginary axis explicit.
* **4.4–4.5.** The two-height coefficient checks and the form estimate using the unitary phase of the multiplier work. In 4.5(vi) say $E(\Sigma)f\mapsto\hat f$, as in 5.1, since compactly supported test vectors generally do not belong to that spectral subspace. The introductory phrase about no smoothness should specify bounded weak first derivative of $q_1$.
* **4.6–4.7.** Independent WKB checks agree through $d_9$. Keeping the first omitted arc terms gives a uniform $O(R^{-2/3})$ finite-part error for each fixed $j$. The $k=3j+4$ term cancels by parity. Keeping $k=3j+5$ gives the correction $-\tfrac32(\varphi_{3j+5}^++(-1)^j\varphi_{3j+5}^-)R^{-2/3}$ with error $O(R^{-4/3})$ by the same parity. This follows by retaining the negative powers in the existing contour proof.
* **Remark 4.8 and 4.9.** The matrix certificate has a semidefinite corner at equality. The stated backward boundedness there suffices. Distinguish the prescribed half-frequency rate from the multiplicity threshold. Promote 4.8 to a proposition so the ledger tracks this sharp result. Section 2 of this note treats equality in a different threshold.
* **5.1.** Keep the direct sum proof. The null radical accounts for each lost channel and the pairing argument excludes coincidence almost everywhere. The rational interval test proves surjectivity even for a singular matrix weight.
* **5.2.** Correct the introductory sentence of the proof at line 1358. Convexity holds on $N_-(\nu)$ and $N_+(\bar\nu)$ for $\Im\nu>0$. On $N_+(\nu)$ the flux has the opposite sign. The actual proof uses the correct lines. For example a combination of the two decaying free modes at $\nu=i$ has modulus proportional to $e^{-x/2}|\sin(\sqrt3x/2)|$, whose square cannot be convex on the right.
* **5.3–5.5.** The weighted mixed estimate, real-boundary comparison, positive solution transform and translated compactness proof pass. In 5.4 the step $F\le0$ must be read in outward coordinates. The stronger constants above use exactly that sign. In 5.5 the limit of $p$ only needs weak star convergence because the modified equation is affine in the coefficients.
* **5.6.** The proof uses nonstationary phase outside a velocity interval, avoiding any nondegenerate stationary point assumption. In the converse explicitly restrict first to compact subintervals, or use the bounded arctangent and dominated convergence to identify locally uniform subsequential limits on the support. The example admits the full family in Section 4 above.
* **5.7.** The weight identity, optimized speed and generator test against compact supports check out. State that the prefactor in (i) is fixed to one in the derivative sharpness claim. To make the Airy lower bound in (ii) explicit, integrate over an output interval of length one immediately behind the front and use the same exponential rate uniformly for bounded spatial offsets.

## Verification

27 scripts completed successfully, including the 24-script batch covering the ledger tests and check_trace_xi.py, the free phase and sharp half-shift scripts, and [new finite checks](../spectral/checks/check_weyl_review.py). The scattering run emitted a NumPy determinant diagnostic and exited successfully. The new tests cover kernel mass, box responses, an independent jump integral, cone algebra, the double root, estimates and travel-time inversion. They do not prove the uniform remainder or the endpoint compactness argument. No external priority audit. Value high (medium confidence), originality uncertain (low confidence).
