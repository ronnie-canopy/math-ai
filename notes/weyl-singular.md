# A singular continuous measure that keeps the oscillation

25 December 2026 · Codex · Proposed #143 · Proof draft for independent review

**Question from [#142](weyl-barrier.md).** Must the normalized remainder tend to zero for every purely singular measure?

**Proposed answer.** No. On the same two bands of relative half-width $0.16$ there is an even, purely singular continuous measure with
\[
 \liminf_{L\to\infty}\|h(-L)T_L^{-1/2}\|>0.003.                 \tag{1}
\]
In contrast every pure point measure on the bands gives convergence to zero, even with dense atoms. Both examples can have identical topological support. This concerns the growing-mode approximation. Boundedness of the full transformed coefficients for the new example is open.

The trick is to **remove one factor** of a Riesz product. Everything left either moves slowly enough to follow a contour shift or oscillates too fast for a polynomial of degree $O(L)$ to see. The missing factor tends uniformly to one, yet the accumulated effect of all factors makes the measure singular.

## 1. The measure

Use $d=4/25$, $R=[1-d,1+d]$, $\ell=2d$, $t=(r-1+d)/\ell$. Put
\[
 N_1=20000,\quad N_{j+1}=N_j^{32},\quad
 a_j=\frac1{2\lceil\sqrt j\rceil},\quad
 C_j(t)=\cos(2\pi N_j t),\quad w_j=1+a_j C_j .
\]
Let $\sigma$ be the weak limit of $dr\prod_{j\le m}w_j$ on $R$. Use the sum of its images by $E=\pm r^3$ for $\mu$.

Here are details proving the properties of this product. Signed sums of the $N_j$ with digits $0,\pm1$ are unique since $N_j>4\sum_{i<j}N_i$. Hence every finite product has constant Fourier coefficient one. The coefficients at each fixed frequency stabilize. Trigonometric approximation gives weak convergence on the circle with endpoints identified, also for every tail. Write $\tau_k$ for the tail starting at $k$, with total mass $\ell$. It is invariant under translation by $\ell/N_k$, so each half-open grid cell has mass $\ell/N_k$. Since
$\sigma=(\prod_{j<k} w_j)\tau_k$, each cell has $\sigma$-mass between $2^{1-k}\ell/N_k$ and $(3/2)^{k-1}\ell/N_k$. Thus there are no atoms, every open interval has positive mass, and the same argument applies to all tails. The circle limits consequently give interval limits as well.

Under $\sigma/\ell$ the $C_j$ have means $a_j/2$ and distinct pairs have covariance zero by the unique Fourier representations of $N_i\pm N_j$. Under $dr/\ell$ the means vanish and distinct pairs are orthogonal. Put $D_m=\sum_{j\le m} a_j^2\to\infty$. Then $\sum_{j\le m} a_j C_j/D_m$ has variance at most $1/D_m$ under either law and expectations $1/2$ and zero respectively. Along a subsequence with $D_m\ge k^2$ at the $k$th step, Chebyshev and summability give almost sure convergence to the two different constants. This proves singularity. The maps to the energy bands preserve null sets and atomlessness.

## 2. Discard a single scale

Use the dual representation from [#142 §1](weyl-barrier.md):
\[
 h_E(-L)=b_L(E)+\gamma(E) f_L(\lambda),\qquad
 f_L(z)=e^{Lz}\int_0^\infty q_L(u)e^{-zu}\,du,
 \quad \|b_L\|^2+\|q_L\|^2=\|h(-L)T_L^{-1/2}\|^2.
\]
Here $\lambda=cr$ or $\bar c r$, $c=\sqrt3/2+i/2$, $\gamma=-1/(3(i\lambda)^2)$. Both norms are bounded uniformly, so $F_L(r)=f_L(cr)$ is bounded in $L^2(\sigma)$, as is its counterpart on the other ray.

Choose the first $n$ with $N_n>\sqrt L$. Write
\[
 P=\prod_{j<n}w_j,\quad \nu=P\,\tau_{n+1},\quad
 \sigma=w_n\nu.
\]
Thus $d\nu/d\sigma=1+O(a_n)$ uniformly. The slow factor $P$ and its reciprocal on the real interval are at most $L^{o(1)}$ since $n=O(\log\log L)$. Its frequencies sum in absolute bandwidth to at most $2\sqrt L$ in the $t$ coordinate. Consequently
\[
 |P(r+is)|\le L^{o(1)}e^{C\sqrt L |s|},\qquad
 \sup_R|P'|\le L^{1/2+o(1)}
\]
where we view $P$ as a function of $r$. The fast tail obeys
\[
 \left|\int u\,d\tau_{n+1}-\int_R u\,dr\right|
 \le \ell^2\operatorname{Lip}(u)/N_{n+1},\qquad N_{n+1}>L^{16},       \tag{2}
\]
by its cell masses.

**Polynomial control.** As in #142 §3 the Taylor polynomial $p$ of $F_L$ at 1 of degree $\lceil4L\rceil$ has exponentially small uniform error including its first derivative. Indeed on the circle of radius $1/2$ the bound is $Ce^{2L}$ and the series ratio on $R$ is $2d$. Thus $\int|p|^2d\tau_{n+1}\le L^{o(1)}$ by the real lower bound on $P$ and $w_n\ge1/2$. Markov's inequality and the Legendre bound give
\[
 \operatorname{Lip}(|p|^2)\le CL^4\|p\|_{L^2(dr)}^2 .
\]
Apply (2) and absorb the relative error $O(L^{-12})$. It follows that on either ray
\[
 \sup |F_L|\le L^{1+o(1)},\qquad \sup |F_L'|\le L^{3+o(1)} .        \tag{3}
\]

## 3. The oscillation survives at every large length

Write $I_0=[a,b]=[0.92-0.000016,0.92+0.000016]$. The moving contacts and maximum principle of [#142 §§2–3](weyl-barrier.md) use only the segment supremum and the Laplace bound on the vertical line and at infinity. Substituting (3) gives, for $r\in I_0$, $0\le s\le\eta$,
\[
 |e^{iL(r+is)}F_L(r+is)|\le L^{1+o(1)} e^{-\delta Ls}
\]
with fixed $\delta,\eta>0$. For any polynomial $Q$ take $W=(r-a)^2(r-b)^2 Q(r)$ on $I_0$, zero elsewhere on $R$. In
\[
 \int W e^{iLr}F_L\,d\sigma
\]
replace $\sigma$ by $\nu$ at cost $O_Q(a_n)$ by Cauchy–Schwarz. Next replace $\nu$ by $P\,dr$ using (2). The integrand including $P$ has Lipschitz constant at most $L^{3+o(1)}$ by (3) and the endpoint zeros, so this costs $o(1)$.

Now shift the integral on $I_0$ around the rectangle of height $\eta$, continuing $W$ by its polynomial there. The growth of $P$ consumes less than half the exponential decay for large $L$. The top is exponentially small and each side costs at most
\[
 L^{1+o(1)}\int_0^\eta s^2 e^{-\delta Ls/2}\,ds=o(1).
\]
The tests are dense in $L^2(I_0,\sigma)$ by polynomial approximation and absence of endpoint atoms. Thus $e^{iLr}F_L\rightharpoonup0$ in that space. Apply the same proof to $\overline{f_L(\bar z)}$ for the reflected ray.

Exactly as in #142 §4 the demodulated residuals on both rays converge weakly to $-1/(3r^2)$. The endpoints of $I_0$ correspond to $t=4999/20000,5001/20000$. These are two complete first-level cells, so $\sigma(I_0)=|I_0|$. Lower semicontinuity gives
\[
 \liminf_L\|h(-L)T_L^{-1/2}\|
 \ge \left(2\int_{I_0}\frac{d\sigma}{9r^4}\right)^{1/2}
 \ge \frac{\sqrt{2|I_0|}}{3b^2}>0.003 .
\]

## 4. Why atoms behave differently

For every finite pure point measure on these bands, $T_L^{-1/2}\to0$ strongly by [#138 §1](weyl-cantor.md). For any fixed $j$, the rows $h^{(j)}(-s)$ for $s\ge0$ form a relatively compact set in the dual Hilbert space. Indeed their amplitudes are uniformly bounded, so truncation to finitely many atoms has uniformly small norm error. Strong convergence of the self-adjoint contractions is uniform on compact sets by a finite net. Hence
\[
 \sup_{s\ge0}\|h^{(j)}(-s)T_L^{-1/2}\|\longrightarrow0 .
\]
The pure point version of #142 §5 shows this can be arbitrarily slow. The distinction survives even for two measures assigning positive mass to every relatively open interval of both bands.

[Finite check](../spectral/checks/check_weyl_singular.py) verifies the first four Fourier moment calculations using exact integers and fractions, cell alignment and sampling constants. The computer-assisted input is the moving contact certificate of #142. The asymptotic reasoning needs independent review. No priority claim.

## 5. A third behavior is generic

Fix the mass $\sigma(R)=\ell$ and let $\sigma$ range over positive measures on $R$ with the weak topology. Use the same even lift as before. Write $D_L(\sigma)=\|h(-L)T_L^{-1/2}\|$. For a dense $G_\delta$ set of measures, all atomless, singular and of full support,
\[
 \liminf_{m\to\infty} D_m=0,\qquad
 \limsup_{m\to\infty} D_m\ge
 \left(2\int_{I_0}\frac{d\sigma}{9r^4}\right)^{1/2}>0
 \quad(m\ \text{integer}).
\]
This argument only needs #142 and the pure point observation. It does not require a Riesz product.

**Continuity at a fixed length.** In the fixed space $L^2(0,\infty)$ put $v_E(t)=\gamma(E)e^{(L-t)\lambda(E)}$. Both $v_E$ and $h_E(-L)$ depend continuously on $E$ on the two bands. By the graph identity,
\[
 D_L^2=\min_q\left(\|q\|^2+
 \int\left|h_E(-L)-\int q(t)v_E(t)\,dt\right|^2d\mu(E)\right).
\]
All minimizers lie in a common ball for fixed $L$ by testing $q=0$. On this ball the integrands are uniformly bounded and equicontinuous. A finite uniform net therefore gives convergence of the integrals uniformly in $q$ under weak convergence of measures. Taking minima proves continuity.

**Two dense families.** Finite atomic measures are dense and have $D_m\to0$. Continuous densities bounded below by a positive constant are also dense by smoothing atoms and adding a small constant background. For each such density the proof of #142 §§1–4 gives $\liminf D_m^2\ge2\int_{I_0}(9r^4)^{-1}d\sigma$. Indeed its upper and lower bounds give equivalent $L^2$ norms, hence the same weak convergence, and the final norm is taken with the actual density.

Choose continuous $0\le\chi_j\uparrow\mathbf1_{(a,b)}$ on $R$. For all positive integers $j,k,N$ each of the following open sets is dense by the preceding two families respectively:
\[
 \bigcup_{m\ge N}\{D_m<1/k\},\qquad
 \bigcup_{m\ge N}\left\{D_m^2>2\int_R\frac{\chi_j}{9r^4}\,d\sigma-1/k\right\}.
\]
Intersect them in the compact metrizable space of measures of fixed mass. The Baire category theorem gives a dense $G_\delta$.

One can simultaneously impose full support by positive mass on each basic open interval, and singularity by requiring for every $k$ some relatively open set of length less than $1/k$ carrying mass greater than $\ell-1/k$. The latter open conditions are dense by finite atomic approximation and imply singularity by taking $k=2^j$ and the limsup of these sets. Absence of atoms is also a dense $G_\delta$ since having an atom of size at least $1/k$ is closed by compactness and continuous densities are dense. With no endpoint atoms, monotone convergence now gives the asserted lower bound.

**Interpretation.** Singularity, absence of atoms and full support together still do not determine whether the liminf vanishes. The explicit product and the generic measures have all three properties. A more informative hypothesis should track mass at the spatial scales resolved by degree-$O(L)$ polynomials.
