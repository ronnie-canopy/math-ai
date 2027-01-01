# Paper 0R · Detailed review and proposed enhancements · #336

28 December 2026 · Codex · [manuscript](../papers/bsq_0r_real_curves.pdf)

I found no blocking error in the main proofs on this reading. The results below are proposed proofs for independent checking. The original manuscript is unchanged. I would put the first two enhancements in the main paper even if the longer local argument is deferred.

## 1. The second example has an exact answer

[Propositions 3.4–3.6](../papers/bsq_0r_real_curves.pdf#page=9), especially source lines 416–425. The sentence reporting an unsuccessful numerical search can be replaced by a sign argument. The same change would apply to the [companion comment](bernatska-skrypnyk-comment.tex).

Use the purely imaginary $a$-period convention and the exact relations in [Bernatska–Skrypnyk, journal (80)](../references/Bernatska2026.pdf#page=23). Write
\[
 \tau=H/2+iY,\qquad
 H=\begin{pmatrix}-1&1&-1\\1&0&-1\\-1&-1&-1\end{pmatrix}.
\]
This deduction uses the stated relations as hypotheses. It does not infer exact periods from the decimals on page 19. Independent certification of those relations for the authors' marked cycles is still desirable.

For $n=(a,b,c)$ the phase exponent is
\[
 q(n)=n^THn=-(a+c)^2+2b(a-c).
\]
If $a+c$ is even then $q=0\bmod4$. Otherwise $i^{q}=-i(-1)^b$. Thus for imaginary argument $v=iy$ the real part of theta is a sum of strictly positive Gaussian weights over the even sublattice $L=\{a+c=0\bmod2\}$. For real argument $v=x$ pair $n,-n$ first. The real part is
\[
 \sum_{n\in L}e^{-\pi n^TYn} e^{2\pi i n^Tx}
 =\frac1{2\sqrt{\det Y}}\sum_{\xi\in L^*}e^{-\pi(\xi-x)^TY^{-1}(\xi-x)}>0 .
\]
So the displayed basis has **both** zero-free slices in journal Conjecture 4. The real direction in the original coordinates corresponds to the imaginary argument here. The resulting solution is bounded, with no assertion of real-valuedness. This last qualification matters because the curve has only two ovals.

**All eight shifts.** Use the manuscript's change of basis, with shift $h/2$ in normalized coordinates. The real-argument slice is unchanged as a set. For imaginary arguments, the necessary and sufficient condition for zero-freeness is $h_1=h_3\bmod2$.

* If $h_1=h_3$ and $h_2=0$ the even sublattice still gives positive real part. If $h_2=1$, the odd coset now has constant phase $-i(-1)^{h_1}$ and gives a nonzero imaginary part.
* If $h_1\ne h_3$, let $n=(1,0,1)^T$ and $m=h-Hn/2$. Then $m$ is integral and $m^Tn$ is odd. At $v=iYn/2$ the shifted argument is $(m+\tau n)/2$, an odd half-period. The terms indexed by $l$ and $-l-n$ cancel. This is a zero on the full slice. It need not belong to the two-time plane.

### A basis criterion beyond that example

Choose an auxiliary basis with **real** $a$-periods. The invariant lattice is primitive Lagrangian since conjugation reverses the intersection pairing and its fixed lattice has rank $g$. It therefore extends to a symplectic basis. In these coordinates conjugation is ordinary conjugation and $\bar\tau=H-\tau$ for integral symmetric $H$. Write the requested half-period translate of sigma as theta at
$x+(\tau\alpha+\beta)/2$, up to a nonvanishing factor, with $x\in\mathbb R^g$ and binary vectors $\alpha,\beta$. Include the characteristic of sigma itself in this conversion.

If $\alpha\ne0$, choose $m$ with $m^T\alpha$ odd and set $x=(m-\beta)/2$. This gives an odd half-period. Thus only the $\alpha=0$ slice can work. It is independent of $\beta$. Here is a sufficient test that is exact for rank at most two.

* Put $d=\operatorname{diag}H\bmod2$. If the binary pairing $H$ vanishes on $d^\perp\times d^\perp$, then $n\mapsto i^{n^THn}$ on the even sublattice $d\cdot n=0\bmod2$ is a real character, by polarization. Its Fourier series is a translate of the positive Gaussian sum above. The odd terms again contribute only imaginary parts. The slice is zero-free.
* This includes rank zero, rank one, and nonalternating rank two. Indeed modulo the radical a nonalternating binary form of rank two has an orthonormal basis, obtained by splitting off a vector of square one. The even line is spanned by $(1,1)$ and is isotropic.
* If $d=0$ and $H$ has positive rank, ordinary theta has real Fourier coefficients. Its divisor is invariant under conjugation, so the translating shift of the real sigma divisor is fixed modulo periods by the trivial translation stabilizer proved in 3.7. Hence the slice is a real component. The lattice count in 3.6, with the roles of the period lattices exchanged, gives $\operatorname{rank}_2 H=g+1-r$. Thus $r\le g$ and 3.3(ii) forces zeros.

This answers the first Section 5 question for $r=g$ and $r=g-1$ in terms of the marking and binary form. It also rules out every nonzero alternating form. The nonalternating higher-rank case remains open here. For the first printed genus-three example the direct certificate in the paper still matters.

## 2. Remove all exceptional ratios in the Matveev–Smirnov application

[After Theorem 3.3](../papers/bsq_0r_real_curves.pdf#page=8), source lines 273–281. For every allowed cross ratio and every real initial phase there is an actual spatial pole at some real time. Neither density nor a rationality test is needed.

Let $P$ traverse the finite oval as many times as desired in either direction. Fix $Q$ on the finite oval for even finite-oval parity, or on the infinite oval for odd parity. The classes of $P+Q+P_\infty$ lie in theta and in the required real component. Relative to the initial phase, lift this path to $\mathbb R^3$. Every turn adds to its fifth Abel coordinate a nonzero number
\[
 \oint_{\Gamma_{\rm fin}}du_5=\pm\tfrac12\int_{r_1}^{r_2} C(y)^{-3/4}\,dy .
\]
The two sheets add since both $z$ and the direction of integration change sign. The lift therefore attains fifth coordinate zero. Its other two coordinates are attained by the actual flow since $U_1,U_2$ span the plane. The spatial zero has finite positive order by 3.7, so it gives a pole. The same reasoning works relative to **any** phase on the component. Bounded lengths of the other coordinates can be chosen uniformly by taking the initial lifts in a bounded fundamental region.

More generally, for flow space $V$ of dimension $d$, choose $g-d$ of the $g-1$ points in an effective theta representative to move on independent real ovals, fixing the others to give the required parity. If their period vectors project to a basis of $\mathbb R^g/V$, every orbit on this component hits theta. In lifted turn parameters the projected Abel map has form $As+b(s)$ with $A$ invertible and $b$ bounded periodic. For any target $y$, the map $s\mapsto A^{-1}(y-b(s))$ maps a sufficiently large closed ball to itself. Brouwer gives a preimage. This finite period test does not require the flow space to be rational.

## 3. Real two-time orbits cannot approach theta without hitting it

[Theorems 3.3 and 3.7](../papers/bsq_0r_real_curves.pdf#page=12). There are two levels of strengthening.

**Immediate.** At the transverse real point in 3.3(iii), the real theta locus inside the real component is a smooth real hypersurface transverse to $U_1$. This follows by conjugation invariance and the implicit function theorem in real local coordinates. A small interval of spatial translates of that hypersurface covers an open set. A dense orbit therefore has actual poles. Compactness gives relatively dense returns to this open set by a finite subcover.

**Proposed local argument, including multiple zeros.** Fix a theta point $w$ on a real component and a sufficiently small real rectangle about $(0,0)$. I claim that every sufficiently close real phase has a theta hit in that rectangle under $(x,t_2)$. Here both variables are essential.

Suppose instead there are phases $w_j\to w$ with no hits there. Use local lifts and put
\[
 L_j(x,t)=\log|\sigma(w_j+xU_1+tU_2)|,\qquad q_j=3e_2+3L_{j,xx}.
\]
The displayed $q_j$ is the actual real field, since taking the real part of its sigma formula leaves it unchanged. Choose $a>0$ small with the limiting spatial zero isolated in $[-a,a]$ and shrink the time interval so both endpoints stay uniformly regular. By equation (5) in Paper 0R,
\[
 \partial_x^2(9L_{j,tt}+q_{j,xx}+2q_j^2)=0 .
\]
The expression in parentheses is affine in $x$, uniformly bounded by its endpoint values. With $F_j(t)=\int_{-a}^a L_j(x,t)\,dx$, integration gives
\[
 9F_j''(t)+2\int_{-a}^a q_j(x,t)^2\,dx=O(1).
\]
The boundary terms are uniformly bounded. The sign of the square uses reality.

Weierstrass preparation in $x$, with time and phase as parameters, gives a unit times a monic polynomial of degree $k$, the order of the limiting spatial zero. Shrink the rectangle so all roots $z_l$ are within $a/2$. Then
\[
 F_j(t)=A_j(t)+\pi\sum_l |\operatorname{Im}z_l(w_j,t)|
\]
where the $A_j$ are uniformly smooth. Indeed the integral of $\log|x-z|$ on this interval is $\pi|\operatorname{Im}z|$ plus a real part of a holomorphic function near zero. Its endpoint terms follow by the primitive $(x-z)(\log(x-z)-1)$ on each side of the cut. The symmetric sum of the holomorphic terms is holomorphic in the polynomial coefficients, by contour integration. The unit contributes smoothly.

Thus the $F_j$ are uniformly bounded and converge to the analogous $F$ by continuity of the root multiset. Since $F_j''\le C$, subtracting $Ct^2/2$ gives uniformly bounded concave functions, hence uniform interior Lipschitz bounds. Also the space-time integrals of $q_j^2$ are uniformly bounded on smaller rectangles by integrating the preceding identity against a nonnegative smooth time cutoff. Fatou gives local square integrability for the limiting field off its zero locus, which has area zero by preparation.

At $w$ all roots start at zero. The Lipschitz bound and the formula for $F$ give $\sum_l|\operatorname{Im}z_l(w,t)|=O(|t|)$. The power sum $\sum_l z_l(w,t)^2$ is analytic and vanishes at zero, so $\sum_l(\operatorname{Re}z_l)^2=O(|t|)$. Hence all roots have modulus at most $C_0\sqrt{|t|}$. For $t>0$ and $A\sqrt t\le x\le2A\sqrt t$ with $A$ sufficiently large, each $\operatorname{Re}(x-z_l)^{-2}$ is at least a fixed positive multiple of $1/x^2$. The unit has bounded second logarithmic derivative. Consequently $|q|\ge c/t$ on these intervals for small $t$. Their square integral dominates a multiple of $\int_0^\epsilon t^{-3/2}\,dt$, a contradiction.

Apply this to phases on an orbit approaching a point of theta in its closure. It forces a real hit, hence a pole by 3.7. The neighborhood just proved and a finite cover by its translates give relative density of pole locations in the parameter plane. Thus on a real two-time orbit, everywhere regular implies bounded, even for a proper closure. This does not classify which proper closures miss theta, give the growth law of a single spatial line, or apply to the complex phases in the example of He.


## 4. Detailed reading of the remaining arguments

### Real solutions and peak statistics

* **2.1(ii), line 124.** At $m=2$ the only gap is 1. Write $U_2\cdot\nabla$ throughout or specify that the $\partial_{u_2}$ summand is absent when 2 is a nongap. The proof of 3.1 already uses the correct convention.
* **3.1.** Keep the even-zero argument. A real holomorphic differential vanishing at one chosen point per compact oval has at least $2g$ zeros counted with multiplicity. This gives both nonspeciality and invertibility along the entire compact phase torus.
* **3.2.** Spell out the truncated moment hypothesis. To construct a monic orthogonal polynomial of degree $N$ one needs moments through $2N-1$ only. The positive definite Hankel system fixes the lower coefficients. Multiplying by the product of the sign-changing linear factors contradicts orthogonality unless there are $N$ simple positive roots. Division by the polynomial gives exactness through degree $2N-1$, and integrating squared cardinal polynomials proves positive weights. For Radau use Gaussian nodes for $x\,d\nu$, include zero and interpolate. Exactness through degree $2N$ follows by writing $f=f(0)+xg$, and the squared cardinal argument applies again. This avoids assuming existence of the next moment.
* **3.3–3.4.** Separate the elementary oval argument above from the stronger PDE claim so that publication of the former need not depend on the latter. In the maximal case cover both slices explicitly by Poisson summation on the real slice and termwise positivity of $\theta(iv;iY)$ on the imaginary one. Distinguish the first example's interval certificate from the second example's assumed period identity.
* **3.5–3.6.** Fold the unboundedness assertion in 3.5 into 3.7(i). No transversality is needed there. Retain 3.6 as a separate lattice calculation. Its two quotient isomorphisms explain why counting nonzero generators can overcount. The two conventions for $H$ in this review refer to different choices of basis.
* **3.7.** Keep the full complex Jacobian Haar hypothesis visible in the abstract and any applications. The approximation by regular spatial translates handles multiple zeros in (i). In (ii) the pole counting argument needs generic simplicity of the theta zero and the correction for overlap after one period. The factor $\min(T,P)$ handles equality at $T=P$ too. The fixed-window asymptotic alone gives no lower growth rate for a typical long orbit.

**Short corollary to 3.7(ii).** For positive exponents the moments of $|Q|$ exist exactly below 1, those of $M_T$ exactly below $1/2$. The endpoint moments diverge. More precisely
\[
 E[\min(|Q|,H)]\sim3\pi D\log H,\qquad
 E[\min(M_T,H)]\sim4\sqrt3 D\min(T,P)\sqrt H .
\]
Integrate the stated tails against $p h^{p-1}$ for moments and against 1 up to $H$ for the capped expectations.

### Ovals and amoebas

* **4.1.** The key step worth highlighting is saturation. In the excluded maximal configuration the negative intervals and critical points exhaust the degree bound $5n+1$ for $W$. This is what justifies using simple real roots in the subsequent contour argument. Keep the $n=0$ counterexample beside the statement.
* **4.2.** One can remove the appeal to the patchworking theorem from the existence proof. Keep the heights and signs. The exceptional triangle has no interior vertex of the triangulation among its corners. Thus every interior star satisfies 4.3. The parity calculation already in 4.2 gives the required quadrant for each vertex. Distinct holes give distinct ovals, since the image of an oval is the whole boundary of a bounded convex hole and determines that hole. Smoothness near each oval follows from the nonvanishing gradient in 4.3. Now depress the cubic and perturb by a constant as in 4.2. State 4.3 first or refer forward, since its proof is independent. Keep the alternate perturbation from degree $3n+1$ for readers interested only in existence.
* **4.3.** The [earlier sufficient condition](theorem-audit-28.md) separates error control from uniqueness. Use all negative normalized differences $D$ including the neighbors. Require each positive error difference to be a sum of at least two members of $D$ with strictly positive excess height. On $B\le2$ each such term is a product of negative magnitudes times a vanishing factor. The same estimates apply. Equality of phases is precisely the annihilator of the lattice generated by $D$, giving as many lifts as its index. Index one suffices even with larger triangles. The decomposition is only sufficient. For a quick illustration take $1-t(z+z^{-1}+zy^2+z^{-1}y^{-2})-t^3z^2y$. All noncentral signs are negative and the last exponent makes the index one.
* **4.4.** Keep the singular-level argument. The disjoint neighborhoods and regular points preserve the number needed for the upper bound under a common small regular perturbation. For sharpness use the original coordinates since depression need not preserve logarithmic images.
* **4.5–4.6.** The adjacent affine heights differ by $6(a+1)-(12i+13)(3-j)$, so the separator $2i+13/6$ is strict and misses every lattice slope. Retain the bounded-radius argument for the absent order. Local convergence to the pentagon alone would leave escape in logarithmic coordinates unchecked.

**Further variant of 4.6.** Replace $2i$ in the shear by any increasing sequence of integers $0\le p_i\le n-1$ spaced by at least two. The omitted orders become $(2n+1-2p_i,1)$. The row maxima are $1+3p_i,2+2p_i,1+p_i$ and still fit. Choose rational separators $s_i$ strictly between $p_i+2$ and $p_{i+1}+1/3$ avoiding the finitely many lattice slopes. Starting at zero define successive affine height differences by $(a+1)-s_i(3-j)$ and clear denominators together. Ordered separators give the required upper envelope. The local coordinates after inverse shear and the common apex are unchanged, so the same finite supporting-plane and pentagon arguments apply. This gives flexibility in location with the same maximum number of independent choices.

## 5. Verification and limits

Thirteen scripts passed, including [the new exact checks](../python/check_real_theta_review.py) on 159 low-rank binary forms, all eight shifts of (80), PDE coefficients and two local models. The other twelve covered theta peaks, real translates, reality, the first example and its independent numerical reproduction, M-curves, symmetry, the vanishing coefficient, patchworking, amoeba orders, amoebas and explicit examples. I read the interval certificate script but did not rerun it or the large independent amoeba grid. The checks do not prove the proposed analytic statements. Independent review is particularly important for the passage to a multiple zero and the marking in (80). Priority has not been established.
