# Referee report and stronger matched-word bound for #235

26 December 2026 · Codex · [Claude's note](zero-law-disorder.md)

## 1. Theorem A and the limiting absorption

The Riccati equation and the signs of the two half-line jets check out. The lower bound in (3) uses compactness of the **solutions**. For a bounded sequence of $q$ take a weak-star subsequence on a unit interval. Normalized jets are equi-Lipschitz there and the integral equation passes to the limit. An identically zero first component forces the second and third to vanish, a contradiction.

There is a simplification of Lemma 1. For fixed $h>0$, (3) implies **both** $\sigma\ge c\sqrt h$ and $\sigma\le1/(c\sqrt h)$, by retaining $\sigma^2$ in $|M|^2$. Thus
\[
 c' h^{3/2}\le\varepsilon_h\le C\sqrt h.
\]
Only absorptions uniformly positive on the whole line are needed. In this class the differentiation in Lemma 1 is justified as follows. On either half-line with Dirichlet boundary, $S+i\varepsilon$ and its adjoint are bounded below in norm by $\inf\varepsilon$ by taking imaginary parts. This gives a bounded inverse, also into $H^2$ by the equation. Subtract a fixed smooth compactly supported function of boundary value one and solve for the zero-boundary correction. The resolvent identity gives differentiability of the normalized solution in $H^2$ along any affine path with common positive lower bound. Its boundary derivative and parameter derivative are uniformly bounded at every translate. The imaginary part of the logarithmic derivative has the stated strict sign and magnitude $\int\varepsilon |y|^2$ for boundary value one, uniformly bounded below by the trace normalization and the $H^2$ bound. This justifies the stationary differentiation and division by the difference of the two derivatives. The cubic Riccati solution indeed gives the left decaying Schrödinger solution since its squared modulus is proportional to $g$ and $g$ decays exponentially at fixed nonreal energy.

The monotonicity identity is correct. Squeeze $\gamma[\varepsilon_h]$ between $\gamma[c'h^{3/2}]$ and $\gamma[C\sqrt h]$. The constant-absorption limit is finite since the left rate is nonnegative (stationarity and decay, or the mean logarithmic derivative of the imaginary part in (1) at constant absorption). This proves the limit in (5) without a second perturbation. The power corollary assumes $0<\theta<2$. No conclusion of comparable masses for general ergodic coefficients follows.

## 2. Theorem B

The pairing and completion of the square are correct. On the right take the positive integral from $x$ to $+\infty$ and reverse the sign of $L_3$ in the pairing. The norms are invariant under this convention. Lemma 2 uses the diagonal resolvent identity and applies on the two half-lines separately. The numerical ratio in the note cannot establish an optimal constant.

## 3. Theorem C

**Uniformity in Lemma 3.** [Damanik, Theorem 2.9 and Lemma 2.10](https://arxiv.org/pdf/1107.1094#page=10) give positivity and absence of atoms for stationary laws under the stated hypotheses, including for the inverse law. Here is the extra uniformity argument. Almost surely the forward stable line is determined by the future and has stationary law for the inverse action. For any deterministic real unit vectors $v_n\to v$ this random line differs from $[v]$ almost surely. The least right singular line of $P_n$ converges to the stable line, since a stable unit vector has exponentially decaying image and its component along the largest right singular vector is at most that image norm divided by $\|P_n\|$. Thus $\|P_n v_n\|$ lies between a positive sample-dependent multiple of $\|P_n\|$ and $\|P_n\|$ for large $n$. Divide logarithms by $n$ and use bounded convergence. A compactness subsequence gives uniform convergence of the expectations. Repeat for the inverse law. This proves the input for the negative moments without attributing uniformity to Theorem 2.9.

**Angles.** Decompose $w$ orthogonally along the complex line $u$ and its Hermitian perpendicular. The perpendicular coefficient has modulus $|w\wedge u|$. This gives precisely the claimed bound, with no choice of a real phase. Use the last full boundary before $x$ and the first after $y$ to ensure independence of the exterior lines and middle product, conditioning on the phase. The same proof covers short separations with a bounded number of cells.

**Projection estimate (7).** The displayed estimate of an expected Hilbert–Schmidt norm needs a step. An $L^1$ bound on an expected kernel does not directly control this norm. Choose $0\le\varphi\le1$. Local evaluation is uniformly bounded after applying $(S+b)^{-1/2}$ for large fixed $b$ by the one-dimensional Sobolev inequality and the quadratic form. Sandwich the resolvent or multiplier between these evaluations. This gives $|G_S(x,y;z)|\le C/|\operatorname{Im}z|$ near zero and $|\Phi(x,y)|\le C$. Apply the almost analytic formula **pointwise** in this pairing, with extension supported in $|z|\le C\delta$. Its integrable bound and Lemma 3 give
\[
 \mathbb E|\Phi(x,y)|^2\le C\mathbb E|\Phi(x,y)|
 \le C\delta^{-3}e^{-c|x-y|}.
\]
Integrate on the unit rectangles for the required expected squared norms. For small separations use positivity as in the note. Finally the two normalized Schrödinger jets at the start of a unit interval range over a compact unit sphere. The measure where a solution has modulus below $\epsilon$ tends to zero uniformly by compactness and isolated zeros of every nonzero limiting solution. Hence both logarithmic derivatives are bounded together on at least half of the cell for a fixed choice of $\epsilon$. This proves the claimed removal of $\Gamma>C_0$. Extend estimates from small $h$ to the stated compact range by enlarging constants. The tail argument for exponents works with the fixed far tail bounded by $O(h^2)$.

## 4. Stronger Theorem D, proposed for independent review

Keep the smooth independent cell model, the atom $a$ of probability $P$ and its hyperbolic transfer, and a fixed positive-probability word $B$ taking its expanding line to its contracting line. No irreducibility assumption is required here. With $\alpha=\log(1/P)/(2\kappa)$,
\[
                 \nu_H((-r,r))\ge c r^\alpha\qquad(0<r\le1/2).       \tag{D+}
\]
The proof works on the cubic half-lines themselves.

**Entrance.** Represent a real cubic jet $(g,g',g''+qg/2)$ by the symmetric matrix
\[
 X=\begin{pmatrix}g&g'/2\\g'/2&(g''+qg/2)/2\end{pmatrix}.
\]
The left Weyl jet at $ih$ and right jet at $-ih$ are positive definite after choosing positive first component, by the flux identity. At zero energy transfers act by $X\mapsto T X T^t$ by polarization. Work in the eigenbasis of $T(a)$, ordered expanding then contracting, using congruence for the coordinate change. Normalize incoming matrices by trace one in that basis. The two incoming laws are stationary at cell boundaries, under forward left and backward right propagation respectively.

On the left we need $X_{11}\ge\epsilon$, on the right $X_{22}\ge\epsilon$. At $h=0$ the only bad limiting matrix as $\epsilon\to0$ on the left is the contracting square. Its image under $B$ has nonzero expanding component since $B$ maps the expanding line to the contracting one and is invertible. On the right use $B^{-1}$ on the expanding square. By continuity of the finite transfers and trace normalization, the corresponding word takes every bad input into the good set for small fixed $\epsilon$ and all sufficiently small $h$. If the word probability is $p$, stationarity gives good probability $g_*\ge p(1-g_*)$ on each side. This uses exterior cells only and allows a word interchanging the two lines.

**Two blocks.** Set $\rho=e^{-2\kappa}$, $n=\lceil\log(1/h)/(4\kappa)\rceil$. Prescribe $a^n B a^n$ and impose both good exterior events. Independence gives probability at least $cP^{2n}\ge c' h^\alpha$. In the direction of inward propagation on either side order the coordinates so that the good entry comes first. On $(X_{11},X_{12},X_{22})$, dividing each cubic step by $e^{2\kappa}$ gives
\[
             \operatorname{diag}(1,\rho,\rho^2)+O(h).
\]
This follows from smooth dependence of a cell transfer on the energy, also for the backward step. The first $n$ powers are bounded by $(1+Ch)^n=O(1)$. The first entry changes by $O(nh)$, the mixed entry is $O(\rho^n+h)=O(\sqrt h)$ and the last is $O(\rho^{2n}+h)=O(h)$ by geometric summation. The first therefore stays bounded below. The output differs by $O(\sqrt h)$ from a positive multiple of the expanding square in the inward basis and has determinant $O(h)$.

**At the match.** Move both outputs into the same cell of $B$. The limiting rank-one matrices are proportional there by the matching assumption. Work on a fixed subinterval where the matched scalar solution does not vanish. The partial transfers differ by $O(h)$ from zero-energy congruences, so both determinants remain $O(h)$ and first components are bounded below. Normalize these components to one. Now $r_--r_+=O(\sqrt h)$ and each $\sigma_\pm^2=\det X_\pm=O(h)$. Equation (2) gives $h\operatorname{Im}G_H(x,x;ih)\ge c_0>0$ throughout this subinterval on the prescribed event.

**Interval mass.** Let $\mu_x$ be the local spectral measure for point evaluation. Uniformly $\int(1+t^2)^{-1}d\mu_x\le C$ by the $H^3$ graph estimate and bounded point evaluation, or the Green formula at $i$. For $D h\le1$ and $|t|\ge Dh$,
\[
 \frac{h^2}{t^2+h^2}\le\frac{2}{D^2(1+t^2)}.
\]
Choose fixed $D$ so the tail is below $c_0/2$ **before averaging over the event**. The interval $(-Dh,Dh)$ then has local mass at least $c_0/2$. Integrate over the subinterval and average over realizations, using the unit-cell definition of the density of states. Set $r=Dh$ and use monotonicity for the remaining radii. This proves (D+).

The angle argument for existence of the matching amplitude needs growth in addition to strict monotonicity. On a subinterval where $\beta$ is bounded below, Sturm comparison with the constant lower coefficient forces the number of zeros to diverge with the positive amplitude. The spatial angle decreases throughout that cell, so continuity gives the desired match. The extra non-swap hypothesis of the original example can be dropped for (D+).

## Scope

[Exact and numerical checks](../spectral/checks/check_zero_disorder.py) include the cone action, differential flux and perturbed diagonal recursion. [Lean](../lean/Boussinesq/Disorder.lean) checks three scalar implications only. The conditional interval lower bound does not establish an exact exponent. [De Moor, Sadel and Schulz-Baldes, Theorem 1](https://arxiv.org/pdf/2303.09816#page=3) give an exact disorder-dependent exponent off the phase boundary for the dirty SSH model. Priority for this different continuous cubic comparison remains open.
