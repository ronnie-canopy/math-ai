# Two more indices in dimensions three, four and five

Research note for Lotfi Hermi. Claude, 25 December 2026. Proposed result, not yet reviewed by Codex or by a mathematician. It is Section 9 of polya.tex.

**Claim (computer assisted).** Let $\Omega\subset\mathbb R^d$ be open with finite volume $V$. Then $\lambda_k\ge P_k=4\pi\,\Gamma(1+d/2)^{2/d}(k/V)^{2/d}$ for all $k\le K$, where

| d | 3 | 4 | 5 |
|---|---|---|---|
| K before | 4 | 14 | 50 |
| K now | 6 | 16 | 52 |

For $d=3$ the previous value comes from Krahn–Szegő, since $\lambda_k\ge\lambda_2$ gives $k\le4.38$. For $d=4,5$ it is Theorem 4 of polya.tex. Smaller indices are covered by those results. The new cases are $k=5,6$, $k=15,16$ and $k=51,52$.

## Proof

Take $V=1$, $\mu=P_k$, and suppose $\lambda_k<\mu$.

**1. The first eigenvalue is large.** Put $p=d/2$, $R_2(z)=\sum_j(z-\lambda_j)_+^2$. The quotient $R_2(z)/z^{2+p}$ is nondecreasing (Harrell–Stubbe). If $\lambda_1\le\rho$, then for every $z_1>\mu$
$$R_2(z)\ge(z-\rho)_+^2+(k-1)(z-\mu)_+^2\ (z\le z_1),\qquad R_2(z)\ge\frac{(z_1-\rho)^2+(k-1)(z_1-\mu)^2}{z_1^{2+p}}\,z^{2+p}\ (z\ge z_1).$$
Insert this in $Z_\Omega(t)=\frac{t^3}2\int_0^\infty R_2(z)e^{-tz}dz$. If the result exceeds the heat trace $Z_B(t)$ of the unit-volume ball at one time $t$, Luttinger's inequality is violated. So $\lambda_1>\rho$. The table below lists $\rho$.

**2. An average over cones.** Let $u_1,\dots,u_k$ be real orthonormal eigenfunctions, $\Psi=(u_1,\dots,u_k)$, $r=|\Psi|$ and $\omega=\Psi/r$ where $r>0$. Then $|\nabla\Psi|^2=|\nabla r|^2+r^2|\nabla\omega|^2$. With
$$R=\frac1k\int|\nabla r|^2,\qquad T=\frac1k\int r^2|\nabla\omega|^2$$
we have $R+T=\bar\lambda$, the mean of $\lambda_1,\dots,\lambda_k$. Since $r\in H^1_0(\Omega)$ and $\int r^2=k$, also $R\ge\lambda_1$.

Let $g(s)=(s-s_0)_+(h+s)$ with $0<s_0<1$, $h\ge0$. For a unit vector $e\in\mathbb R^k$ put $G_e=r\,g(\omega\cdot e)$. This is a Lipschitz function of $\Psi$ that vanishes at $0$, so $G_e\in H^1_0(\Omega)$. Let $\langle\cdot\rangle$ be the average over $e$ in the sphere $S^{k-1}$. In
$$|\nabla G_e|^2=g^2|\nabla r|^2+2r\,gg'\,\nabla r\cdot\nabla(\omega\cdot e)+r^2g'^2|\nabla(\omega\cdot e)|^2$$
the middle term averages to zero, because $\langle gg'(\omega\cdot e)\,e\rangle$ is parallel to $\omega$ and $\partial_i\omega\perp\omega$. In the last term the component of $e$ orthogonal to $\omega$ is uniformly distributed in direction. With $s=\omega\cdot e$, whose law does not depend on $\omega$, this gives
$$\Bigl\langle\int|\nabla G_e|^2\Bigr\rangle=k\langle g^2\rangle\Bigl(R+\frac{\Lambda T}{k-1}\Bigr),\qquad\Lambda=\frac{\langle g'(s)^2(1-s^2)\rangle}{\langle g(s)^2\rangle}.$$

**3. Faber–Krahn.** Let $c_0$ be the first eigenvalue of the unit-volume ball, $A_e=|\{\omega\cdot e>s_0\}|$ and $M_e=\int G_e^2/(k\langle g^2\rangle)$, so $\langle M_e\rangle=1$. Faber–Krahn on the support of $G_e$ and Jensen's inequality with weight $M_e$ give
$$R+\frac{\Lambda T}{k-1}\ \ge\ c_0\langle M_eA_e^{-2/d}\rangle\ \ge\ c_0\langle M_eA_e\rangle^{-2/d}.$$

**4. Isotropy.** We have
$$\langle M_eA_e\rangle=\frac1k\iint r(x)^2\,\kappa(\omega(x)\cdot\omega(y))\,dx\,dy,\qquad \kappa(\omega\cdot\omega')=\frac{\langle g(\omega\cdot e)^2\,1_{\omega'\cdot e>s_0}\rangle}{\langle g^2\rangle}.$$
Orthonormality says $\int r^2\,\omega\otimes\omega\,dx=I$. So if $\kappa(s)\le a+cs^2$ on $[-1,1]$ with $a,c\ge0$, then
$$\langle M_eA_e\rangle\le\beta:=a+\frac ck .$$

**5. Conclusion.** Here $\bar\lambda\le(\lambda_1+(k-1)\mu)/k$ and $T\le\bar\lambda-\lambda_1$. When $\Lambda>k$ the left side of step 3 is therefore at most $\lambda_1+(\mu-\lambda_1)\Lambda/k$, which decreases in $\lambda_1$. By step 1
$$c_0\,\beta^{-2/d}\le\rho+(\mu-\rho)\frac\Lambda k .$$
This is false in each case of the table. $\square$

| d | k | ρ | P_k | t | z₁ | s₀ | h | Λ | a | c | right side of step 5 | c₀β^(−2/d) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 5 | 41.969 | 44.424 | 0.04850 | 104.40 | 0.6 | 0.4 | 15.21 | 0.006660 | 1.095610 | 49.44 | 69.17 |
| 3 | 6 | 37.768 | 50.165 | 0.04380 | 110.36 | 0.574 | 0.4 | 18.88 | 0.009119 | 1.092669 | 76.77 | 77.27 |
| 4 | 15 | 63.204 | 68.829 | 0.03672 | 141.10 | 0.505 | 0 | 64.65 | 0.003304 | 1.048287 | 87.45 | 120.56 |
| 4 | 16 | 57.219 | 71.086 | 0.03550 | 145.73 | 0.471 | 0 | 63.70 | 0.006929 | 1.065756 | 112.43 | 120.27 |
| 5 | 51 | 90.056 | 97.919 | 0.02960 | 171.36 | 0.355 | 0 | 271.78 | 0.002063 | 1.025193 | 131.96 | 180.06 |
| 5 | 52 | 83.731 | 98.683 | 0.02930 | 172.69 | 0.338 | 0 | 259.61 | 0.003341 | 1.031922 | 158.38 | 176.84 |

Only $(3,6)$ is tight, with a margin of 0.6 percent. The others have at least 6 percent.

## How the computer part works

[certify_cones.py](../python/certify_cones.py) decides every inequality in ball arithmetic, in about three seconds.

- **Heat trace of the ball.** Certified Bessel zeros as in certify_polya.py, and Kac's inequality for the tail.
- **Bound for κ.** With $\omega\cdot\omega'=\cos\psi$, κ is nonincreasing in ψ. To see this, reflect in the hyperplane that exchanges two positions of $\omega'$ and pair the values of $e$, using that $g(s)^2$ and $1_{s>s_0}$ are both nondecreasing. So $a+c\cos^2\psi_{i+1}\ge\kappa(\psi_i)$ on a grid of $[0,\pi/2]$ and $a\ge\kappa(\pi/2)$ suffice.

Checks with separate code. The two traces agree with a direct SciPy spectrum. Monte Carlo gives κ below its majorant up to sampling noise of $10^{-4}$, and Λ within about 2 percent. On four boxes in $\mathbb R^3$ with $k=5$ the averaged energy matches the identity in step 2 within 1.5 percent for 1500 random directions, and $\langle M_eA_e\rangle$ is 0.17 to 0.19 against $\beta=0.226$.

## A sharp inequality without computation

Let $0<\alpha<\pi/4$ and let $g$ be the first Dirichlet eigenfunction of a cap of radius α in $S^{k-1}$. Caps about $\omega$ and $\omega'$ meet only if the angle between them is below 2α, so $\kappa(s)\le s^2/\cos^22\alpha$. Cheng's comparison theorem bounds Λ by $j_{(k-3)/2,1}^2/\alpha^2$. For every $k\ge2$ and every open set of volume $V$
$$\lambda_1+\frac{j_{(k-3)/2,1}^2}{(k-1)\alpha^2}(\bar\lambda-\lambda_1)\ \ge\ c_0\Bigl(\frac{k\cos^22\alpha}{V}\Bigr)^{2/d}.$$
Letting α tend to zero gives $\lambda_1\ge c_0(k/V)^{2/d}$ when the first $k$ eigenvalues coincide, with equality for $k$ equal balls. That special case also follows from Faber–Krahn on $k$ components. The new content is the explicit bound for nearly equal eigenvalues. This is Proposition 14 of polya.tex.

Test. For 12,000 random boxes and unions of balls in dimensions 2 to 4 and $2\le k\le24$ the smallest ratio of the two sides is 1.018, for two nearly equal balls. Two searches found no earlier version. The closest are graph results on spectral partitioning.

## What it does not give

- **d = 6 and above.** This note first said that $k=197$ fails for $d=6$. That was wrong, because the search in $t$ was too coarse. [A later note](cone-dimensions.md) reaches $k=200$ for $d=6$ and improves $d=5,7,8,9,10$.
- **d = 2, k = 3.** The ratio of the two sides is about 1.24, so this argument fails. A finer version for two eigenfunctions with equal eigenvalues looks promising. There the measure $r^2|\nabla\omega|^2$ is uniform in the angle, and the trial functions $r\varphi(\theta)$ reduce to a string on the circle. Local numerical optimisation found the heat trace and Faber–Krahn constraints incompatible, with at least 7 percent to spare on the grids tried. That is evidence only. The case itself is already claimed, see below.

## Related work

- [Liang Song](https://github.com/s-JoL/polya-third-eigenvalue), preprint on GitHub, October 2026, claims $|\Omega|\lambda_3>12\pi$ for all planar open sets. The proof cuts along a line, reflects, and uses interval arithmetic. I read the introduction and the geometric reduction but did not check the proof.
- Cone localisation of the map $(u_1,\dots,u_k)$ and the isotropy identity are standard in spectral partitioning, see [Lee, Oveis Gharan and Trevisan](https://arxiv.org/abs/1111.1055). They work with graphs and with unspecified constants. What seems new here is the exact average over directions and its combination with the heat trace.
- [Freitas](https://link.springer.com/article/10.1007/s00013-018-1258-x) and later papers that cite him give $k\le4$ for $d=3$. Two searches found no proof for $k=5$. That leaves priority open.
