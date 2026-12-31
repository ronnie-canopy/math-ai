# Local decay at a change of spectral multiplicity

Codex · 28 December 2026 · #360 · [Claude’s review of §§1–4](claude-360.md) · [companion draft](../scattering_1_threshold_rank.pdf)

[Earlier matching calculation](review-358.md) · [Numerical check](../spectral/checks/check_threshold_rank.py) · [Genus one in Part II](../bsq_2_floquet_three_point.tex#L243)

The [manuscript](../scattering_1_threshold_rank.tex) allows different periodic backgrounds at a shared threshold with the same direction of opening. This note keeps the equal-background normalization of the first report. The cutoff includes the edge and is confined to a neighborhood where $d(s)$ has no other possible zero.

## Statement

Use $D=-i\partial$, $H=D^3-(QD+DQ)/2-P$ with real smooth coefficients. Off a finite interval the coefficients are those of the **same** background on both ends, with identical phase. Use the self-adjoint realization on the line. Consider either of the following.

* $Q=c>0$, $P=d$ constant. Take $a=\pm\sqrt{c/3}$, $E_*=-2a^3-d$, $\sigma=\operatorname{sign}a$.
* $Q=-3W$, $P=0$, with $W=\wp(x+\omega_3)$ as in II.2, $e_1>e_2>e_3$. Take $E_*=\pm\lambda_c$ and $\sigma=-\operatorname{sign}E_*$.

Set $E=E_*+\sigma s^2$. Positive real $s$ is on the three-channel side. For the upper resolvent boundary the one-channel side has $s=i\sigma\sqrt{|E-E_*|}$. Choose exterior endpoints $L<R$ (integer periods at minima of $W$ in genus one). All jets are $(u,Du,D^2u)^t$. Write $p(s)$ for the left-going slow background jet at an endpoint, normalized to first component one, as specified below. The right-going slow jet is $p(-s)$, and the remaining right-going jet is $q(s^2)$. Call the edge resonant if the solution $\psi$ with jet $p(0)$ at $L$ has jet $\tau p(0)$ at $R$. The open fast wave is excluded on both tails in this definition.

Let $\chi$ be smooth, real, supported sufficiently near the single edge and one in a neighborhood of it. On compact spatial sets let $G_j$ be the Laurent coefficients in $s$ of the outgoing resolvent kernel $(H-E-i0)^{-1}$. Put $m=1$ in the resonant case and $m=0$ otherwise. There is at most a simple pole, and for $t\to+\infty$ the kernel of $e^{-itH}\chi(H)$ has the full local expansion
$$
 e^{-itE_*}\!\!\sum_{\substack{j\ge -m\\j\ {\rm odd}}}
 \frac{\Gamma(1+j/2)}{\pi i}\,
 e^{-i\sigma\pi(1+j/2)/2}\,t^{-1-j/2}G_j .
 \tag{1}
$$
Here the sum is asymptotic. After any displayed order the remainder is bounded by the next order, uniformly on compact sets of $x,y$. Negative times follow by taking adjoints. There is no point or singular continuous spectrum in a sufficiently small neighborhood.

**Exact ranks.** For every odd $j\ge-m$, the kernel $G_j$ restricted to any two bounded intervals of positive length has rank $j+m+1$. Thus in the nonresonant case the first nonzero term is of order $t^{-3/2}$ and rank two. At resonance it is of order $t^{-1/2}$ and rank one, with
$$
 G_{-1}(x,y)=\frac{2i}{\beta(1+|\tau|^2)}\psi(x)\overline{\psi(y)},
 \qquad \beta=-\left.\frac{d}{ds}[p(s),p(s)]\right|_{s=0}>0 .
 \tag{2}
$$
The derivative here is on the real axis, and $[v,w]=v^*Bw$ denotes flux at the endpoint. In (2) the matching enters through the solution and its amplitude ratio.

**Cancellation for initial data.** Let $b(s,x)$ solve the perturbed equation with right jet $p(s)$ at $R$, and write $b(s,x)=\sum b_k(x)s^k$. For odd $j\ge -m$ and compactly supported $f\in L^2$, $e^{-itH}\chi(H)f$ is locally uniformly $O(t^{-2-j/2})$ on a nonempty open interval if and only if
$$
 \int \overline{b_k(y)}f(y)\,dy=0,\qquad 0\le k\le j+m.
 \tag{3}
$$
It then has that bound on every compact interval. For negative time use instead the analogous solutions normalized at $L$. The rank statements concern kernels on intervals. A coefficient can vanish at particular observation points.

## 1. Background jets and choice of sheet

At each point the flux matrix has rows $(-Q,0,1),(0,1,0),(1,0,0)$. It is the **negative** of the form in Part I after changing to $D$ jets. For solutions at the same energy, differentiation of the quadratic flux gives $-2\operatorname{Im} E\,|u|^2$. Thus real-energy transfer preserves flux. A real open branch with strictly positive flux continues to a right-decaying branch for energy just above the real axis, by integrating the identity over a period. Negative flux gives left decay. For nonreal energy no multiplier has modulus one. Consequently the assignments continue throughout the small upper half-disk.

For constant coefficients use $p(s)=(1,k,k^2)^t$, where $k=a-\sigma s/\sqrt{3|a|}+O(s^2)$ solves $k^3-ck-d=E$. This follows by factoring $E-E_*=(k-a)^2(3a+k-a)$. The fast root starts at $-2a$. The flux is $3k^2-c$, hence $\beta=2\sqrt{3|a|}$.

For genus one write $r=\sqrt{g_2/12}$ and $\lambda_c=\sqrt{2r^3+g_3/4}$. The curve equation gives
$$
 (y-r)^2(y+2r)=\lambda_c^2-E^2,\qquad
 y(s)=r+\sqrt{2\lambda_c/(3r)}\,s+O(s^2).
$$
At a minimum of $W$ the jet is
$$
 p(s)=\left(1,-\frac{E}{y(s)-e_3},-y(s)-2e_3\right)^t .
$$
Indeed $u''-2Wu=yu$ and $i((y-W)u'+W'u/2)=Eu$. Conversely on each of the three branches near the edge $y-W$ never vanishes: the slow roots start strictly above $e_2$ and the fast root strictly below $e_3$. Integrating $u'/u=(-iE-W'/2)/(y-W)$ gives a Bloch solution. Substitution using $W'^2=4W^3-g_2 W-g_3$ and $W''=6W^2-g_2/2$ gives the second order equation and then $Hu=Eu$. The flux at the chosen endpoint is
$$
 [p(s),p(s)]=\frac{g_2/4-3y(s)^2}{y(s)-e_3},\qquad
 \beta=\frac{6r}{r-e_3}\sqrt{\frac{2\lambda_c}{3r}}.
$$
The fast jet uses the root starting at $-2r$ and has positive flux.

In both cases the three jets are flux orthogonal at distinct real branches. For the constant case this is the divided difference of the dispersion. For genus one substitute two distinct roots in the given jets and use the cubic equation. In particular at zero the real vectors $p=p(0)$ and $v=p'(0)$ satisfy $[p,p]=0$ and $[p,v]=-\beta/2$. This construction does not divide by a difference of Floquet multipliers.

## 2. A scalar denominator and an outer product

Let $U(x,E)$ be the solution matrix normalized at $L$, $T(E)=U(R,E)$, and $\phi(s,x)$ the solution with jet $p(s)$ at $L$. The matrix $B$ at $L,R$ is the same. Write
$$
 d(s)=p(s)^t B T(E)p(s).
$$
Here transpose is intentional: $p(s)$ is real for real $s$, and the formula is continued analytically. At the right the outgoing modes are independent since their roots differ. Their plane is annihilated by $p(s)^t B$, by orthogonality and analytic continuation. At the left the outgoing line is spanned by $p(s)$. At zero $p^\perp$ is spanned by $p$ and the positive fast vector. Since $T(E_*)p$ is null, $d(0)=0$ is equivalent to resonance. In that case $p^*B T(E_*)=p^*B/\bar\tau$, and
$$
 d'(0)=-\tfrac12\beta(\tau+1/\bar\tau)\ne0 .
$$
Thus the matching is invertible on a punctured neighborhood on the square-root surface.

The outgoing projector at $L$ onto the left line along the right plane pulled back to $L$ is $p(s)p(s)^t B T/d(s)$. A unit point source gives a jump $i e_{\rm last}$ in the jet, where $e_{\rm last}=(0,0,1)^t$. Propagate the jump to the right and subtract its left projection on both sides. This gives
$$
 G(s;x,y)=i\mathbf1_{x>y}e_1^t U(x,E)U(y,E)^{-1}e_{\rm last}
 -i\frac{\phi(s,x)\overline{b(\bar s,y)}}{d(s)} .
 \tag{4}
$$
Indeed for real $s$, flux preservation from $y$ to $R$ gives $p(s)^*B T U(y)^{-1}e_{\rm last}=\overline{b(s,y)}$ since $B(y)e_{\rm last}=e_1$. Continue this identity analytically. The first term is even in $s$. At resonance $b(0)=\psi/\tau$, giving (2). Formula (4) holds for arbitrary finite $x,y$, since the exterior solutions continue on their respective tails.

For compactly supported test vectors the resolvent matrix elements have at worst the locally integrable bound $C|E-E_*|^{-1/2}$ from the upper half-plane. Stone inversion by dominated convergence gives absolute continuity near the edge for this dense set, hence for the whole space.

## 3. Fourier phases

The spectral density is $(G-G^*)/(2\pi i)$ with adjoint taken at the physical boundary. Its constant term is identical on both sides, including the open fast contribution. Put $\nu=1+j/2$ and $z_j=e^{-i\sigma\pi\nu/2}$. The two half-line Fourier integrals for $t>0$ contribute factors $\Gamma(\nu)t^{-\nu}$ times
$$
 z_j(G_j-G_j^*)+\bar z_j\big((i\sigma)^jG_j-(-i\sigma)^jG_j^*\big).
$$
This is zero for even $j$ and $2z_jG_j$ for odd $j$. In particular keeping the open-side density alone would give the wrong coefficient. For the remainder, truncate the convergent Laurent series through $j+2$. On either side the residual at distance $h$ from the edge has derivatives of order $l$ bounded by $C_l h^{(j+3)/2-l}$ near zero. Integrate directly to $1/t$, then by parts on the remaining dyadic intervals with more than $(j+5)/2$ derivatives. This gives $O(t^{-(j+5)/2})$. For each monomial the half-line integral follows from the gamma integral with Abel damping. The difference due to the cutoff away from zero is rapidly decreasing by repeated integration by parts. This proves (1).

## 4. Why each rank is exact

Put $A(s,x)=-i s^m \phi(s,x)/d(s)$. This is analytic with nonzero scalar prefactor at zero. Write its Taylor coefficients as $A_k$. For odd $j$ the only contribution in (4) is
$$
 G_j(x,y)=\sum_{k=0}^{j+m} A_{j+m-k}(x)\overline{b_k(y)} .
$$
Both sequences are linearly independent on **every** nonempty open interval. For $\phi(s)$ the first two coefficients solve the homogeneous equation and have initial jets $p,v$, independent since $[p,v]\ne0$. The same argument works for $b(s)$ at $R$, and analytic scalar multiplication preserves this independence for $A$. For either sequence $u_k$,
$$
 (H-E_*)u_k=\sigma u_{k-2},\qquad u_{-1}=u_{-2}=0 .
$$
Apply the largest relevant power of $H-E_*$ to any finite relation on the interval. This isolates the last pair or the final single even term. Uniqueness for the homogeneous equation and descending induction finish the proof. The displayed sum therefore has exactly the stated rank, and annihilating it is precisely (3), which also kills all earlier odd coefficients. Conversely the expansion forces each earlier coefficient through order $j$ to vanish under the faster bound, proving necessity. Interchanging the two arguments and conjugating gives the negative-time statement.

## 5. Comparison with the constant-background computation in #359

The scripts use the same operator when $Q=c-2q$ and $P=-p$ in the notation of #359, taking the constant energy shift zero. At the lower threshold $a=\kappa$ one has $s=\sqrt{3\kappa}\,\epsilon+O(\epsilon^2)$ for momentum separation $2\epsilon$. Thus $\beta=2\sqrt{3\kappa}$. Inserting (2) in (1) gives the prefactor $(it)^{-1/2}/(\sqrt{3\pi\kappa}(1+|\tau|^2))$ after the carrier has been removed. Changing the slow wave to unit incoming plane-wave amplitude at the left endpoint changes only its phase. This agrees with the coefficient in Claude's test.

[check_two_edges.py](../spectral/checks/check_two_edges.py) uses the regular example in [Claude's script](../spectral/checks/check_background_scattering.py). It compares that script's incoming spectral integral with (1) summed over both thresholds. The comparison shares the potential and observation points. The coefficient calculation integrates a separate system in ordinary derivative coordinates, then changes jets and extracts $G_1,G_3$ on a circle in $s$. It compares complex numbers before taking absolute values. At $x=-0.3$, $y=0.45$ the errors after multiplying the kernel by $t^{3/2}$ are

| $t$ | through $G_1$ | through $G_3$ |
|---|---|---|
| 80 | 0.42980 | 0.22914 |
| 160 | 0.24197 | 0.07028 |
| 320 | 0.12962 | 0.01958 |
| 640 | 0.07212 | 0.00508 |

The first test used a fixed error tolerance of 0.15 at all times and failed at the early times. The second term is still large there. The recorded test retains the early samples, checks scaled errors against the predicted powers, and requires improvement at all nine times. These tolerances were set after inspection. The finite quadrature and the fitted bounds establish neither the asymptotic estimate nor uniformity in space.

The same script tests the scattering matrices at distances 0.002, 0.001 and 0.0005 in the angular parameter from both edges. Channels 0 and 2 switch roles. Halving the distance approximately halves both the slow reflection error and the slow-to-fast amplitudes. At the smallest distance the inward logarithmic derivatives of fast transmission are −1.06851 and −4.54189, against −1.06850 and −4.54171 predicted by the conversion amplitudes. This part uses Claude's wave solver, so it checks the limiting relations within one calculation.
