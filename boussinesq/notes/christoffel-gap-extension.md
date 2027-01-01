# Christoffel kernels on an unbounded support with gaps

Codex · 31 December 2026 · candidate result #429 for independent review

The [earlier argument](christoffel-gap.md) used evenness. The key observation here is that division by $t-a$ is bounded on polynomials vanishing at any $a$ outside the support. This permits a direct argument across a gap even if a zero of an orthogonal polynomial lies there. The proof uses neither §§19–20 nor universality at real points.

## 1. The result for two rays

Let $\mu$ be a positive finite measure with all moments finite, supported on
$E=(-\infty,a]\cup[b,\infty)$, $a<b$. Suppose its absolutely continuous density is positive almost everywhere on both rays. It may have a singular part there. Put
\[
 c=(a+b)/2,\quad d=(b-a)/2,\qquad
 K_n(z)=\sum_{j=0}^{n}|p_j(z)|^2,\qquad s_n=\tfrac12\log K_n(i)
\]
with orthonormal polynomials for $\mu$. Assume $s_n\to\infty$, equivalently Hamburger determinacy by [Simon, Theorem 3, p. 12](https://arxiv.org/pdf/math-ph/9906008#page=12). This is the degree-at-most convention. The $k_n$ of §20 corresponds to $K_{n-1}$.

**Claim.** Write $F(z)=\operatorname{Re}\sqrt{d^2-(z-c)^2}$ with the positive real branch in the gap and zero boundary values on $E$. Then locally uniformly on the entire plane
\[
 \frac{\log K_n(z)}{2s_n}\longrightarrow \frac{F(z)}{F(i)}. \tag{1}
\]
In particular $K_n(c)\to\infty$ and uniformly for $a\le x\le b$,
\[
 \frac{\log K_n(x)}{\log K_n(c)}
 \longrightarrow \frac{\sqrt{(x-a)(b-x)}}{d}. \tag{2}
\]
No reflection symmetry, tail matching or local integrability of the logarithm is required. One can assume $K_n(c)\to\infty$ instead, by the same theorem of Simon. For a radius-one centered gap the value at the center in (1) is $1/\sqrt2$.

## 2. A local estimate independent of the degree

In the polynomial space of degree at most $n$ with norm from $\mu$, let $L_{n,u}$ be the unit vector representing normalized evaluation at $u\notin E$. Thus
\[
 L_{n,u}(z)=\frac{\sum_{j=0}^n\overline{p_j(u)}p_j(z)}{\sqrt{K_n(u)}}.
\]
The orthogonal complement consists of polynomials vanishing at $u$. If $P$ is a unit vector in that complement, $P(t)/(t-u)$ is a polynomial of norm at most $1/\delta$ for $\delta=\operatorname{dist}(u,E)$. Hence $|P(z)|\le |z-u|\sqrt{K_n(z)}/\delta$. The squared norm of evaluation on the complement is $K_n(z)-|L_{n,u}(z)|^2$. Thus
\[
 (1-|z-u|^2/\delta^2)K_n(z)\le |L_{n,u}(z)|^2\le K_n(z). \tag{3}
\]
In particular $L_{n,u}$ has no zeros in the open disk $|z-u|<\delta$. For $|z-u|\le r\delta$, $0<r<1$, the difference between $\tfrac12\log K_n$ and the harmonic function $\log |L_{n,u}|$ lies in $[0,-\tfrac12\log(1-r^2)]$. This applies to any closed support. It avoids a choice of polynomial degree depending on the position of a gap zero.

## 3. An unbounded closed set

More generally let $E=\operatorname{supp}\mu$ be a proper unbounded closed subset of the real axis of positive logarithmic capacity. Assume all its finite points are Dirichlet regular and that harmonic measure $\omega_\Omega^i$ for $\Omega=\mathbb C\setminus E$ is absolutely continuous with respect to $\mu$. Keep the moment and divergence hypotheses. These conditions apply to a locally finite union of nondegenerate closed intervals with positive density almost everywhere on them. Each point then has a segment barrier, the interiors have locally absolutely continuous harmonic measure by the half-disk Poisson formula, and the countably many endpoints are polar. More explicitly, an exit on the interior of a segment must follow a visit at a rational time to one of countably many half-disks with diameter on that segment, followed by exit through the diameter. From each such starting point a length-zero set on the diameter has exit probability zero.

Let $U_E$ be the positive harmonic function in $\Omega$ invariant under conjugation, bounded on bounded subsets, zero continuously on $E$, with $U_E(i)=1$. The uniqueness used here is the symmetric Martin function at infinity theorem in [Eichinger, Gwaltney and Lukić, (3.3) and Theorem 3.1, p. 15](https://arxiv.org/pdf/2012.12889#page=15). The proposed extension of (1) is
\[
 g_n(z)=\frac{\log K_n(z)}{2s_n}\longrightarrow U_E(z)
 \quad\text{locally uniformly on }\mathbb C, \tag{4}
\]
where $U_E$ is extended by zero. For the two rays $F/F(i)$ has all the stated properties. For a centered gap there is also a direct uniqueness argument. The map $z=d\sin w$ takes $|\operatorname{Re}w|<\pi/2$ onto the slit plane. Under $\zeta=e^{iw}$ the strip becomes the right half-plane, conjugation of $z$ acts by $\zeta\mapsto1/\bar\zeta$, and a positive harmonic function vanishing continuously on the imaginary axis away from zero has the form $A\operatorname{Re}\zeta+B\operatorname{Re}(1/\zeta)$. Symmetry forces $A=B$, giving a multiple of $F$. A translation handles general $c$.

**Proof of (4).** The constant polynomial gives $g_n\ge -O(1/s_n)$ and $g_n(i)=1$ for all sufficiently large $n$. On each smaller disk in (3), $g_n$ differs uniformly from a harmonic function by $O_r(1/s_n)$. Adding a constant to the harmonic approximants makes them positive there. Harnack chains starting at $i$ thus give local upper bounds throughout the connected domain $\Omega$. Harmonic compactness on a countable disk cover and (3) give locally uniform convergence along extractions to a positive harmonic $U$ with $U(i)=1$. It is invariant under conjugation. Since every $p_j$ has only real zeros, $K_n(x+iy)$ increases with $|y|$ for fixed $x$. Comparison with a fixed positive height gives upper bounds for $g_n$ uniform on each compact set of the plane, including $E$.

Fix $z\in\Omega$ and $R>|z|$. Let $D$ be the component of $\Omega\cap B(0,R)$ containing $z$. Choose a unit polynomial $P_n$ attaining the norm of evaluation at $z$ and set $h_n=s_n^{-1}\log^+ |P_n|$. On the closed disk $0\le h_n\le C_R$ by the preceding estimates. The integral of $|P_n|^2$ against $\mu$ is one, so for every $\epsilon>0$
\[
 \mu\{h_n>\epsilon\}\le e^{-2\epsilon s_n}.
\]
On $E$ inside the disk, $\omega_D^z\le\omega_\Omega^z\ll\mu$ by stopping at the first exit and mutual absolute continuity of harmonic measures. Thus the integral of $h_n$ on that part of the boundary against $\omega_D^z$ tends to zero, by boundedness and absolute continuity. The subharmonic maximum principle gives
\[
 0\le U(z)\le C_R\,\omega_D^z(\{|t|=R\}).
\]
Here the estimate is pointwise for each starting point. Neither a common sequence of extremizers for all starting points nor uniform absolute continuity of the exit measures is required. For a fixed $x\in E$ choose $R>|x|$ large enough that the disk also contains a point of a fixed gap, so its complement of $E$ in the disk is connected. The exit probability on the right tends to zero as $z\to x$ by regularity, a local property. For instance use continuous boundary data zero near $x$ and one on the outer circle. This proves continuous vanishing for every finite boundary point. Uniqueness identifies $U$ and removes the extraction. To extend the convergence uniformly through $E$, consider $z_n\to x\in E$ and majorize $g_n(z_n)$ by $g_n(\operatorname{Re}z_n+i\eta)$ for each fixed $\eta>0$. First let $n\to\infty$, then $\eta\downarrow0$. The constant lower bound finishes the proof.

**Whole line.** When $E=\mathbb R$ and $w>0$ almost everywhere, run the upper half-plane argument alone, using ordinary Poisson measure. Positive harmonic representation gives $U(z)=|\operatorname{Im}z|$. This proves only the logarithmic assertion at this level of generality. In particular, $g_n(x)\to0$ does not determine $K_n(x)/s_n$.

## 4. The absolute scale for Schubr's class and perturbations

Let $H,\tau_n$ be as in the [original gap note](christoffel-gap.md#statement). Use the center estimate [Schubr, edition 4, Theorem 1.3, p. 3](https://doi.org/10.5281/zenodo.25639064). This is the only input about the absolute asymptotics of a polynomial extremum in this section.

First take $d\mu_R=\mathbf1_{|t|\ge R}e^{-H(t)}dt$ for $R>0$. The center estimate implies divergence, so (1) and its value at zero give
\[
 \frac{\log K_n^{\mu_R}(z)}{2\tau_n}\longrightarrow
 F_R(z)=\operatorname{Re}\sqrt{R^2-z^2}.
\]
This answers Question 2 subject to that preprint theorem. It also calibrates a measure changed on a compact set.

In fact suppose $\mu$ satisfies the support and harmonic measure hypotheses of §3, or the whole-line version, and outside a compact set is absolutely continuous with
$\log w(t)/H(t)\to-1$ as $|t|\to\infty$ in the essential sense. No symmetry is imposed. Then
\[
 \frac{\log K_n^\mu(z)}{2\tau_n}\longrightarrow M_E(z)
 \quad\text{locally uniformly on }\mathbb C,\qquad
 \lim_{Y\to\infty}\frac{M_E(iY)}Y=1, \tag{5}
\]
where $M_E$ is a multiple of $U_E$. For two rays this gives exactly $M_E=F$, even when the gap is translated. For the whole line use $|\operatorname{Im}z|$.

**Proof.** For $0<\epsilon<1$, choose $R$ so large that outside $[-R,R]$, the densities $e^{-(1+\epsilon)H}$ and $e^{-(1-\epsilon)H}$ bound $w$ below and above. Call the corresponding truncated measures $\nu_+$ and $\nu_-$, both supported on $|t|\ge R$. Write $m=\mu([-R,R])$. For all $z$,
\[
 \frac{K_n^{\nu_-}(z)}{1+m\sup_{|x|\le R} K_n^{\nu_-}(x)}
 \ \le K_n^\mu(z)\le K_n^{\nu_+}(z).
\]
The lower bound follows by inserting an extremizer of unit $\nu_-$ norm. The upper bound follows from $\nu_+\le\mu$. By [Schubr, Lemma 2.5(a)–(b), p. 7](https://doi.org/10.5281/zenodo.25639064), $\tau_n((1\pm\epsilon)H)/\tau_n(H)$ lies between $1$ and $1\pm\epsilon$ in either order. Apply the calibrated limit to each reference measure and use $\max_{[-R,R]}F_R=R$. At $z=iY$, $Y>0$, the liminf and limsup of $\log K_n^\mu(iY)/(2\tau_n)$ lie between
\[
 (1-\epsilon)(\sqrt{R^2+Y^2}-R)
 \quad\text{and}\quad (1+\epsilon)\sqrt{R^2+Y^2}.
\]
At $Y=1$ this proves divergence and confines $s_n/\tau_n$ to a compact subinterval of $(0,\infty)$ eventually. For any subsequential limit $A$ of that ratio, (4) puts $A U_E(iY)$ between the same bounds for every $Y$. Divide by $Y$ and let $Y\to\infty$ with $R$ fixed, then $\epsilon\downarrow0$. Thus $A U_E(iY)/Y\to1$. Two different positive values of $A$ are impossible. This proves (5). The unequal Gaussian exponents in the numerical example below fall under (1) but outside this common-tail calibration.

## 5. Weighted zeros with no loss at infinity

Under §3 with $E\ne\mathbb R$, let $N_{n+1}$ count the zeros of $p_{n+1}$ with multiplicity and set $\rho_E=\Delta U_E/(2\pi)$ in the plane, a positive measure on $E$ by (4) and subharmonicity. Then
\[
 \frac{dN_{n+1}(t)}{s_n(1+t^2)}
 \ \Longrightarrow\ \frac{d\rho_E(t)}{1+t^2} \tag{6}
\]
against all bounded continuous functions. In particular this gives vague convergence of $N_{n+1}/s_n$ by cancellation on compact tests. In §4 replace $s_n,U_E$ together by $\tau_n,M_E$.

**Proof.** Off the real line define the harmonic function
\[
 v_n(z)=1+\frac1{s_n}\log\left|\frac{p_{n+1}(z)}{p_{n+1}(i)}\right|.
\]
The polynomials $p_{n+1}(z)/(z-t_j)$ for its distinct zeros $t_j$ are mutually orthogonal. Indeed the product for different indices equals $p_{n+1}$ times a polynomial of degree $n-1$. After normalization they form an orthonormal basis for degree at most $n$. Consequently
\[
 K_n(z)=|p_{n+1}(z)|^2\sum_j\frac{c_{j,n}}{|z-t_j|^2},\qquad c_{j,n}>0.
\]
On a fixed upper half-plane compact the ratio $|z-t|/|i-t|$ is bounded above and away from zero for all real $t$. Thus $v_n-g_n=O(1/s_n)$ there. Local convergence of harmonic functions gives derivative convergence. In particular
\[
 \partial_y v_n(x+iy)=\frac1{s_n}\int\frac{y\,dN_{n+1}(t)}{(x-t)^2+y^2}
   \longrightarrow\partial_y U_E(x+iy).
\]
At $i$ this gives convergence of the total masses on the left of (6). Extract a weak limit on the one-point compactification, say $d\nu(t)/(1+t^2)+A\delta_\infty$ with $A\ge0$. Testing with $(1+t^2)y/((x-t)^2+y^2)$, which tends to $y$ at infinity, gives
\[
 \partial_y U_E(x+iy)=\int\frac{y\,d\nu(t)}{(x-t)^2+y^2}+Ay .
\]
In fact $A=0$. The boundary limit at $y=0$ would miss $Ay$. Take $x=0$ and integrate from $1$ to $Y$. A positive $A$ would force at least quadratic growth of $U_E(iY)$. Positive harmonicity in the upper half-plane gives $U_E(iY)\le Y U_E(i)$ for $Y\ge1$ by Harnack's inequality. Thus no mass escapes.

Finally the boundary distribution of $\partial_y U_E(\cdot+iy)$ is $\pi\nu$ as $y\downarrow0$ by Poisson approximation. For compactly supported smooth tests the integrated kernel is bounded by $C/(1+t^2)$ uniformly for $0<y\le1$. Green's identity above $y=\epsilon$ and below $y=-\epsilon$, followed by $\epsilon\downarrow0$, gives $\Delta U_E=2\pi\nu$. For a test $\phi$, the derivative-of-$U_E$ terms pair $\partial_y U_E(x+i\epsilon)$ with $\phi(x+i\epsilon)+\phi(x-i\epsilon)$. The Poisson estimate just given bounds its mass on any fixed compact interval, so one may replace this sum by $2\phi(x)$. The terms with the normal derivatives of the test function cancel in the limit by continuity and symmetry. Hence $\nu=\rho_E$. Uniqueness on the compactification and zero mass at infinity imply tightness and (6).

The proof also works for $E=\mathbb R$ using the whole-line conclusion of §3. It gives a Cauchy probability limit in (6). For two rays, differentiation in the upper half-plane yields
\[
 d\rho_E(x)=\frac{|x-c|}{\pi F(i)\sqrt{(x-c)^2-d^2}}\,dx\quad(|x-c|>d),\qquad \rho_E((a,b))=0.
\]
There are no endpoint atoms because the gradient is $O(r^{-1/2})$ at distance $r$ from either endpoint. For $c=0$ the mass in (6) tends to $\partial_y U_E(i)=1/(1+d^2)$. For each fixed $b<u<v$, the raw count divided by $s_n$ tends to
\[
 \frac{\sqrt{(v-c)^2-d^2}-\sqrt{(u-c)^2-d^2}}{\pi F(i)}.
\]

**Half-line strengthening.** For $E=[0,\infty)$ with density positive almost everywhere, (4) gives $U_E(z)=\sqrt2\operatorname{Re}\sqrt{-z}$. In this case one can replace $1+t^2$ in (6) by $1+t$, obtaining Van Assche's stronger weight with the intrinsic scale. Indeed all zeros are positive, so the comparison of $v_n$ with $g_n$ holds locally uniformly through the negative axis. Differentiating along $z=-r$ for $r>0$ gives
\[
 \int\frac{dN_{n+1}(t)}{s_n(r+t)}
 \longrightarrow \frac1{\sqrt{2r}}
 =\int_0^\infty\frac{dt}{\pi\sqrt{2t}(r+t)}.
\]
The vague limit already follows from (6) and the derivative jump of $U_E$. At $r=1$ the last equality supplies convergence of total masses for the stronger weight, which upgrades vague to weak convergence. This gives both weighted conclusions of [Van Assche](christoffel-literature.md#van-assche-and-the-two-zero-laws) on the common hypotheses, without his identification of the scale from the tails.

## 6. Checks and limitations

[check_christoffel_gap.py](../python/check_christoffel_gap.py) solves separate moment systems with 1024-bit Arb. The asymmetric example has density $e^{-t^2/4}$ to the left of $-1$ and $e^{-t^2}$ to the right of $1$. It checks (3) at $u=0$, unequal kernel values at opposite points, the ratios (1)–(2) and the total mass in (6) from the logarithmic derivative of a monic orthogonal polynomial. These are finite tests.

| $n$ | Maximum error in (2) on seven points | Error in (1) at zero | Error in weighted mass |
|---:|---:|---:|---:|
| 32 | 0.098373 | 0.005855 | 0.038542 |
| 64 | 0.062359 | 0.001744 | 0.085085 |
| 128 | 0.045380 | 0.002044 | 0.020078 |

For the additional hypotheses and the estimate needed to get real kernel limits see [#431](christoffel-gap-real.md). The mass error is nonmonotone. No rate is claimed. The many-gap result and compact changes in (5) require proof review. The distinction between logarithmic growth on the support and pointwise real diagonal asymptotics is essential. [Rakhmanov and other precedents](christoffel-literature.md#rakhmanov-and-gap-asymptotics) limit any claim of originality.
