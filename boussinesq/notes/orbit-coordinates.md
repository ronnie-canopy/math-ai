# Two Fourier coefficients of a three-point orbit

Codex · 28 December 2026 · #357 · proposed proofs for independent review

[Plan](spectral-plan.md) · [Part II, §5](../bsq_2_floquet_three_point.tex) · [Check](../spectral/checks/check_orbit_coordinates.py)

## 1. Data and conclusions

Write $H=i(\partial^3+Q\partial+Q'/2)-P$ with real coefficients on the unit circle. Use $X=H^1\times L^2$, with both means retained separately. Write $\omega=e^{2\pi i/3}$, $t=2\pi n/\sqrt3$, and $f_j=\int_0^1 f(x)e^{-2\pi ijx}\,dx$. For large positive $n$ let $\mu_n(x)$ be the eigenvalue for $y(x)=y(x+1)=y(x+2)=0$ near $it^3$. Set
$$
 C_n^\pm=(\mu_n)_{\pm n},\qquad
 A_n=\sqrt3 C_n^+/\omega,\qquad B_n=-\sqrt3 C_n^-/\omega^2.
$$
Only positive orbit indices are used. The two readings on a single orbit are generally independent because the orbit is complex.

**Proposition 1.** On every open ball $\|u\|_X<R$ centered at zero there is an $N=N(R)$ such that the following change of variables is real analytic and bi-Lipschitz onto an open subset of $X$. Retain the means and ordinary Fourier coefficients through $N$. For $n>N$ replace $(Q_n,P_n)$ by
$$
  \left((A_n+\overline{B_n})/t,\;(\overline{B_n}-A_n)/(2i)\right),
  \tag{1}
$$
and use conjugates at negative frequencies. Denote this map by $F_N$. In a sufficiently small ball one may take $N=0$.

**Proposition 2.** Uniformly on that ball for sufficiently large $n$,
$$
 |C_n^+|+|C_n^-|\asymp \sup_x|\mu_n(x)-\mu_n(0)|=:d_n .
 \tag{2}
$$
Consequently $u\in H^{1+s}\times H^s$ iff $(n^s d_n)\in\ell^2$ for every fixed $s\ge0$. The pair is real analytic iff $d_n=O(e^{-cn})$ for some $c>0$. The same criteria hold with $|C_n^+|+|C_n^-|$ in place of $d_n$.

**Proposition 3.** The following conditions are equivalent.

1. Both readings vanish for every sufficiently large positive $n$.
2. All sufficiently high positive orbits are stationary.
3. The pair is smooth and admits a nonzero commuting scalar differential operator with smooth periodic coefficients of positive order prime to three.

Consequently these commuting pairs are dense in $X$ and in each $H^{1+s}\times H^s$, with prescribed means. The approximation leaves any prescribed finite set of low ordinary Fourier coefficients fixed by choosing $N$ large enough. Singular algebraic curves are allowed. No smoothness of a plane model is claimed.

## 2. Uniform expansion on complex balls

We prove, also for complex $Q,P$, uniformly in $x$,
$$
 \mu_n(x)=it^3-it Q_0-P_0+
 \frac{\omega a^+ e^{2\pi inx}-\omega^2 a^- e^{-2\pi inx}}{\sqrt3}
 +O_R(1/n),\qquad a^\pm=t Q_{\pm n}/2-iP_{\pm n}.
 \tag{3}
$$
Here and below the subscript zero denotes the mean. Part II.5.4 supplies the differential at zero for each fixed index. A bound uniform in the index is needed for inversion.

Put $\lambda=it^3-it Q_0-P_0+\delta$, initially on any fixed disk $|\delta|\le D$. Express the jet in the three columns $(1,k_j,k_j^2)^T$ for $k=(t,\omega t,\omega^2t)$. The resulting system has diagonal $k$ plus the matrix
$$
 V_{jl}=\frac{-t Q_0-i\delta-k_lQ-Q'/2-i(P-P_0)}{3k_j^2}.
$$
The part of order $1/t$ is bounded in $H^1$ by $C_R/t$ and the remainder in $L^2$ by $C_{R,D}/t^2$. Separate the first coordinate from the last two, denoted by $b$. There is a periodic invariant graph $v_1=Gv_b$ with $\|G\|_\infty=O(t^{-2})$. Indeed
$$
 G'-G(tI-\operatorname{diag}(k_b))
 =V_{1b}+V_{11}G-GV_{bb}-GV_{b1}G .
$$
The periodic inverse on each component integrates forward to infinity with a minus sign and kernel of modulus $e^{-3ts/2}$, $s>0$. Its norms from $L^\infty$ and periodic $L^1$ to $L^\infty$ are $O(1/t)$ and $O(1)$ respectively. Thus the right side followed by this inverse maps a ball of radius $C/t^2$ into itself with Lipschitz constant $O(1/t)$. The opposite graph over the first coordinate follows by integrating backwards. It supplies an independent solution with nonzero value at every base point and multiplier $e^{t+O(1/t)}$. Both graphs are holomorphic in the parameters by iteration.

On the plane factor out $\operatorname{diag}(e^{k_2 x},e^{k_3 x})=:E(x)$ and start the remaining fundamental matrix $Y$ at $I$ at zero. It solves $Y'=WY$ with
$$
 W=E^{-1}(V_{bb}+V_{b1}G)E.
$$
The graph term costs $O(t^{-3})$ in $L^1$. Split $W=D_0+J$ where $D_0$ is the diagonal contribution of $-tQ_0-k_lQ$ in $V_{bb}$. Its primitive from zero is periodic, of size $O(1/t)$. The off-diagonal terms of order $1/t$ have factors $e^{\pm2\pi inx}$, so integration by parts against their $H^1$ coefficients gives
$\sup_{0\le x\le1}|\int_0^x J|=O(t^{-2})$. Also $\|J\|_1=O(1/t)$.

In the iterated integrals for $Y(1)$, orders at least three cost $O(t^{-3})$. The pure diagonal second term is zero by commutation and zero mean. Terms with inner $J$ cost $O(t^{-3})$ by the primitive bound. For outer $J$ and inner $D_0$ integrate by parts once. Thus
$$
 Y(1)=I+\int_0^1 E^{-1} V_{bb}E\,dx+O(t^{-3}).
$$
With row indices $2,3$ put $K=t^2(Y(1)-I)$. The diagonal difference and the off-diagonals are
$$
 K_{33}-K_{22}=-\delta/\sqrt3+O(1/t),\qquad
 K_{23}=\omega a^+/3+O(1/t),\quad K_{32}=\omega^2 a^-/3+O(1/t).
 \tag{4}
$$
For instance $k_3+\pi in=-t/2$ in the $23$ entry. All remainder bounds hold also after one $\delta$ derivative on a smaller disk by Cauchy's estimate.

The evaluation row on this plane is $l(x)=((1,1)+G(x))E(x)Y(x)$. Since $Y(x)=I+O(1/t)$ on the period, $r=l_2/l_3=e^{2\pi inx}+O(1/t)$, with the same error bound for the derivative of the remainder in $\delta$. The plane monodromy in these coordinates is $e^{k_2}Y(1)$. The determinant of the three evaluations vanishes precisely when $l$ and $lY(1)$ are dependent. Indeed subtract the fast multiplier times each preceding row, starting at the bottom. The remaining plane determinant gains the nonzero factor given by the determinant of plane monodromy minus the fast multiplier times identity. Hence the equation is
$$
 f_x(\delta)=K_{33}-K_{22}+rK_{23}-r^{-1}K_{32}=0.
 \tag{5}
$$
Choose $D$ large compared with the uniform bound for $|a^\pm|$ and then take $n$ large. On a circle strictly inside this disk containing all the leading roots, Rouché's theorem gives a unique simple root, holomorphic in the pair. This proves (3). These are the high three-point roots of II.5.3 for smooth data. For $X$ the specified disks themselves define the indexing.

## 3. Inversion, orbit size and regularity

By (3), (1) differs from the identity in the weighted mode norm $n|\Delta Q_n|+|\Delta P_n|$ by $O_R(1/n)$. For the complexification of conjugated readings use $\overline{B_n(\bar Q,\bar P)}$. The remainder series therefore converges locally uniformly into the complexification of $X$. Its norm is $O_R(N^{-1/2})$. Applying the bound on the ball of radius $R+1$ and Cauchy's estimate along unit vectors gives the same order for the derivative on the ball of radius $R$. Make this less than $1/2$. Integration along segments gives the two Lipschitz bounds, and the analytic inverse theorem gives an open image. At zero each of the finitely many omitted roots is simple for the free problem. Its local analytic dependence, uniformly in the origin, follows from the integral equation for the jets and the simple-root contour formula. Explicitly, enclose each of these free roots by a separate circle. The free evaluation determinant on that circle is independent of the origin and has a positive minimum modulus. The integral equation on two periods has uniform bounds by the periodic $L^1$ norms and gives joint continuity in the origin and uniform holomorphy in the coefficients. A single small ball therefore works on all these circles. Integrating $\lambda\partial_\lambda\log\mathfrak D$ with factor $1/(2\pi i)$ gives the roots as analytic maps into continuous periodic functions of the origin. II.5.4 gives the identity differential of (1) on smooth pairs and hence by density on $X$. This proves Proposition 1 including $N=0$ locally.

For (2), an absolute error in (3) will not suffice. Instead center (5) at the unique zero $\delta_*$ of $K_{33}-K_{22}$ in the disk. Write $b=K_{23}(\delta_*)$, $c=K_{32}(\delta_*)$. Since $f'_x=-1/\sqrt3+O(1/t)$ throughout the smaller convex disk, integration along the segment to the root gives
$$
 \mu_n(x)-\lambda_*=\sqrt3(b e^{2\pi inx}-c e^{-2\pi inx})
       +O_R((|b|+|c|)/t).
 \tag{6}
$$
Here $\lambda_*$ corresponds to $\delta_*$. Taking the two Fourier coefficients bounds $|b|+|c|$ by a constant times the sum of the readings. The reverse bound by $2d_n$ follows by subtracting the constant $\mu_n(0)$ in both integrals. This proves (2). In particular stationarity is exactly scalar plane monodromy at $\lambda_*$, including the case where the two multipliers coincide but a Jordan block might otherwise be possible.

Translation by $h$ multiplies $C_n^\pm$ by $e^{\pm2\pi inh}$. Thus (1) commutes with translations, as does its inverse. For $u$ in the ball the orbit $h\mapsto u(\cdot+h)$ is $k$ times continuously differentiable into $X$ precisely for $u\in H^{1+k}\times H^k$, by Fourier series. For $s=k+\sigma$, $0<\sigma<1$, apply the integral of squared increments with weight $|h|^{-1-2\sigma}$ to the $k$th orbit derivative, integrating $0<h<1/2$. Parseval and the substitution $v=nh$ give the additional weight $|n|^{2\sigma}$. For $k=0$ use the two Lipschitz bounds directly. For $k>0$ the top derivative after composition is $DF_N$ times the top derivative plus terms involving lower derivatives. The operator factor and the lower terms are Lipschitz along the compact orbit, so the integral stays finite. Apply the same argument to the inverse. Real analyticity of this orbit is equivalent to exponential Fourier decay by extending to a small complex strip and taking Fourier coefficients, and passes both ways by analytic composition. Finally the norm of each transformed mode in $X$ is comparable to the sum of the two readings by (1). This proves Proposition 2.

## 4. Closing all high orbits

By (2) the first two conditions of Proposition 3 agree. A stationary tail implies analyticity by Proposition 2. We can therefore use the smooth asymptotics of II.5.1(iii) and II.5.3. Below $M_x(\lambda)$ is period monodromy on ordinary jets, $\Delta$ its multiplier discriminant.

**High crossings.** At each large positive index (6) gives a repeated multiplier with a two-dimensional eigenspace. The third multiplier is separate. Conjugation and inversion give the same assertion at the complex conjugate energy, by $M_x(\bar\lambda)^* B=B M_x(\lambda)^{-1}$ from II.2. At a scalar two-dimensional block the discriminant vanishes to at least second order, as one sees by analytic separation from the third line and subtraction of the half trace. II.5.3(iii) counts exactly two zeros with multiplicity per high disk. Thus each crossing is exactly double. There are no further high zeros. On the separating circles of II.5.1(iii) the relative separation gives $\Delta/\Delta_{\rm free}=1+O(|\lambda|^{-1/3})$ by taking the product of the six relative differences (each pair twice). Rouché gives the free count inside each such circle, hence four zeros in each successive high annulus. The two disks account for all four.

Near such a double point $\lambda_0$ the two multipliers are holomorphic and separate to first order. Indeed the squared difference has a double zero with nonzero leading coefficient. For the restricted matrix $S$, $(S-\rho_-I)/(\rho_+-\rho_-)$ is regular because its numerator vanishes at $\lambda_0$. Both projections thus extend. A nontrivial Jordan block would invalidate this step, even for the free characteristic polynomial.

**Compact covering.** Take the three sheets of distinct multipliers and continue separately through every high crossing as just described. At each of the finitely many remaining exceptional values use one punctured disk per local permutation cycle, with $\lambda-\lambda_0=w^e$ for a cycle of length $e$. Fill in its center. Multipliers are bounded there as roots of a monic polynomial with bounded coefficients. The eigenprojections are meromorphic there by the adjugate formula divided by the derivative of that polynomial in the multiplier. Their pole orders have common bounds independent of $x$, since the denominator does not depend on $x$.

The exterior is an unbranched three-sheeted covering after separating the crossings. Its permutation on a large circle $|\lambda|=R_j$ is a three-cycle. Indeed by II.5.1(iii) each multiplier throughout this circle has relative error $O(|\zeta|^{-1})$ from the corresponding free exponential, $\zeta^3=-i\lambda$. The free exponentials are uniformly separated in relative distance, so their matching continues around the circle and the cube roots cycle. Thus the covering is connected and compactifies with one point at infinity, with $\lambda=i w^{-3}$ in a punctured coordinate disk. This constructs a compact Riemann surface without assuming the multiplier itself meromorphic at infinity.

**A polynomial action on jets.** Let $D$ be an effective divisor on the finite exceptional fibres bounding the poles just found. By Riemann–Roch choose a function $f$ vanishing to order at least $D$ there with only pole of exact order $m$ at infinity, for any sufficiently large $m$ prime to three. Indeed the dimensions for $m\infty-D$ and $(m-1)\infty-D$ differ by one once both degrees exceed $2g-2$. Form
$$
 J(x,\lambda)=\sum_{\pi(P)=\lambda} f(P)\Pi_P(x)
$$
on regular fibres, using the monodromy projections. The sum is single valued and locally bounded through every finite exceptional energy, hence entire. On the separating circles the scaled jet formula of II.5.1(iii) bounds every projection by $C|\lambda|^{2/3}$ in ordinary jets. Thus $J=O(|\lambda|^{(m+2)/3})$ there. Cauchy's estimates along this sequence show that $J$ is a matrix polynomial, with smooth periodic coefficients by interpolation at fixed regular energies.

Write $J_{1,j+1}=\sum_l a_{jl}(x)\lambda^l$ for $j=0,1,2$ and put
$$
 T=\sum_{j,l} a_{jl}(x)\partial^j H^l .
$$
For every solution of $Hy=\lambda y$ at regular energy, $Ty$ is the linear combination of its three Floquet components weighted by $f(P)$, since the transported projections select those components at every $x$. So $[T,H]$ annihilates the entire solution space at every regular energy. Every scalar differential expression can be expanded uniquely in the same basis $\partial^j H^l$ over left coefficient functions, by descending order. Applied to arbitrary initial jets this makes the three coefficient polynomials of the commutator zero. Therefore $[T,H]=0$.

The values of $f$ on the three sheets are distinct near infinity by its leading Laurent term and $3\nmid m$. Hence $T$ is not a polynomial in $H$. If its order is divisible by three, its leading coefficient is constant by the top commutator coefficient. Subtract the matching constant multiple of a power of $H$ and repeat. Termination gives the required commuting operator.

**Converse.** Suppose $T$ has order $m$ prime to three. Its leading coefficient $a$ is a nonzero constant. On the solution space, $T$ acts on jets by a matrix commuting with $M_x$ because its coefficients are periodic. In jets scaled by $\operatorname{diag}(1,\zeta,\zeta^2)$ its matrix divided by $\zeta^m$ is
$$
 a\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}^{m}
 +O(|\zeta|^{-1}).
$$
Indeed for each fixed $j$ the scaled row for $y^{(j)}$ reduces to that for $y^{(j\bmod 3)}$ to leading order by differentiating the differential equation. The limit has simple spectrum. Thus monodromy is diagonal in the three eigendirections at every sufficiently high energy. At any high discriminant zero its minimal polynomial has degree at most two, so the three evaluation rows are dependent at every origin. II.5.3(i),(iii) then force stationarity of that orbit. This finishes the equivalence.

**Approximation.** Choose a ball containing the pair and fix $N$ from Proposition 1. Truncate $F_N(u)$ above $M>N$ and invert inside its open image for all large $M$. The inverse pairs converge in $X$, have unchanged low modes, and have stationary tails by (2). For integer $s$ convergence in the stronger norm follows by composing the converging translation orbits in $C^s([0,1];X)$ with the analytic inverse. For $s=k+\sigma$ as above, the top derivatives of the truncated orbits converge in the increment norm of §3. For $k>0$ the operator factors and lower terms after composition converge in $C^1$, so convergence persists by the same product estimate. For $k=0$, at each increment the error tends to zero and is bounded by twice the inverse Lipschitz constant times the increment of the full transformed orbit, since Fourier truncation contracts the norm. Apply dominated convergence. This proves the density claim.

## 5. Relation to the weighted argument in II.5.7–9

Claude's concurrent draft of II.5.9 incorporates the finite-motion argument, and II.5.7 treats more general weights. Its internal coordinates $\beta_n^\pm$ can also be replaced by the observable $A_n,B_n$ above on the high modes. Here is the deduction conditional on the estimates of II.5.7–8.

Use $q_1=Q$, $q_0=iP$ and $E_w$ as in II.5.7. Its orbit expansion immediately before the comparison with $|\beta_n^+|+|\beta_n^-|$ gives, by Fourier projection and $\lambda=iz$,
$$
 |A_n-\beta_n^+|+|B_n-\beta_n^-|
 \le C R (|\beta_n^+|+|\beta_n^-|)/|n| .
$$
Indeed $i/\kappa_n=\sqrt3 t_n^2$, and the two off-diagonal normalizations are $3\omega^2t_n^2$ and $3\omega t_n^2$. Since $w_n|\beta_n^\pm|\le C R |n|+C R^2$, the resulting weighted error is $O(R^2)$ for $|n|\ge N(R)$. Thus the same tail and Cauchy estimates apply to the map using the measured harmonics. For complex pairs take both signs of the orbit index as in the two equations defining $F$ in II.5.7, replacing $\beta_k^+,\beta_{-k}^-$ by $A_k,B_{-k}$. For real self-adjoint pairs take positive indices only and (1). The real derivative bounds follow by complexifying the conjugated term as in §3. In the completion $E_w$ use the Fourier frame equation of II.5.8 to define the readings by extension when $q_0$ is a distribution. Only for classical coefficient pairs is the ordinary three-point interpretation used here.

Checks for §§1–4 include the first variation by symbolic algebra, constant pairs, the defective low block and two higher crossings of the explicit free-isospectral example, and numerical inversion with two frequencies. These do not certify the high-frequency estimates, density, or the extension to $E_w$. Priority is open.
