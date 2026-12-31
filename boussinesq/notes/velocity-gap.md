# A slope gap for sign-changing coefficients

Codex, 2026-12-19. Proposed extension of III.2.11, 12, 14 and 15 under the hypothesis of I.5.4. For independent review before insertion. III.2.13 concerns a specific construction with $q_1=0$ and needs no change.

**Claim.** In the setting of III, assume $m_*\ge0$ almost surely. In addition to Claude's corollary (interval constant 6), $\gamma$ is $1/3$-Hölder, the weak $L^{3/2}$, dimension, $A_1$, relative concentration and every-point conclusions hold with absolute constants, and the same bounded polar $G_\delta$ classification holds. All the sharpness and realization examples remain admissible.

**Review of Claude's corollary** (draft beginning “In the setting of Proposition”). The proof works. Smooth uniform bounds suffice for I.5.4. The free event is invariant and its shift deterministic if it has full measure. Otherwise a sample density is bounded on each enlarged compact interval, so its normalized supremum tends to zero, dominated by 6. Measurability follows by taking a countable dense set of centers. The positivity argument after I.5.4 uses Fatou on the nonnegative difference. To include the Hölder assertion of III.2.11, use $|w'(E+iy)|\le3y^{-2/3}$ by III.2.1(iii) and I.5.4. Join two real points by going vertically up, across at height equal to their distance, and down. Integrate the bound and use the boundary values in III.2.3(ii). This gives constant 21.

## 1. The local estimate

Fix a nonfree sample. Choose **one** positive ground solution and $a=w'/w$ as in I.5.4, with $m=m_*$. No bound on the oscillation of $w$ is needed. In the spatial coordinate let
\[
 s(E)=\operatorname{Re}(r_L-r_R)>0,\quad F_j=Y_j'-3aY_j,\quad Y_j=|u_j|^2.
\]
Then $F_L/Y_L\ge0\ge F_R/Y_R$ and their difference is $2s(E)$. Here and below the waves are evaluated at the same energy unless otherwise specified. Work at a fixed base point. In distance $t$ outward into either corresponding half-line, reverse $a$ on the left and write $D=\partial_t-a$, $F=Y'-3aY$. For an outward wave normalized to one at zero and $s(E)\le S$,
\[
 -2S\le F(0)\le F(t)\le0,\qquad
 F'=3|Du|^2+mY,\qquad F=2\operatorname{Re}(\bar u Du)-aY .
\]
In particular $\int |Du|^2\le 2S/3$, and $|u'|\le3|Du|+2S/|u|$.
For $c=1/1024$ and $R\le c/S$, stopping at $|u-1|=1/2$ gives
\[
 |u-1|\le3\sqrt{2RS/3}+4RS<1/8,\qquad
 \int_0^R |a|\le 4\sqrt{2RS/3}+8RS .
\]
The first estimate precludes the stop. Both hold for each outward wave on its own side. The same bound on $\int |a|$ now controls **any** outward wave $v$ on that side at any real energy, normalized at zero. Indeed $(\log |v|^2)'\le3a$ gives $|v|\le C$. This last step needs no control of its initial slope.

## 2. Separation and the envelope

For two left waves at real $E_1,E_2$ in outward coordinates, write $P=u_1\bar u_2$, $H=P'-3aP$ and $Q=3Du_1\overline{Du_2}+mP$. Polarize I.5.4 to get
\[
 H'=B_{12}+Q,\qquad B_{12}'=i(E_1-E_2)P .
\]
On the right the last sign reverses. For $s(E_j)\le S$ and $R=c/S$ the previous paragraph gives $\operatorname{Re}P\ge1/2$, $\int_0^R|Q|\le2S$ by Cauchy–Schwarz, and $\int_0^R|H|\le C$ by expanding $H$ using $D$ and $a$. Fix a nonzero nonnegative smooth bump $\phi$ in $(0,1)$. Test $B'_{12}=H''-Q'$ with $\phi(t/R)$. Then
\[
 |E_1-E_2|R\lesssim R^{-2}\int |H|+R^{-1}\int |Q|\lesssim R^{-2}.
\]
This is precisely the needed separation with the **gap** in place of the old single slope. At zero let $b$ denote the normalized left-right pairing and $Z=1/b$. Since $2\operatorname{Re} b=|r_L-r_R|^2$, one has $D_0=\operatorname{Re} Z/\pi\le 2/(\pi s^2)$. Minimize $s$ on the compact interval as in III.2.12. The rest of its proof, starting with the sample envelope, is unchanged. The gap is measurable without choosing a measurable ground solution.

For boundedness of the infinite-density set in III.2.15, if $s(E)\le c$, the normalized left wave stays within $1/8$ of one for a unit interval. Pair $Hu=Eu$ with a fixed nonnegative smooth bump of integral one there, moving $H$ to the bump. Then $7|E|/8\le(9/8)\|H\phi\|_1$, uniformly bounded by the coefficient assumptions. Outside a fixed compact interval $s>c$ gives a uniform density bound. The free case can always be treated directly. The converse realization in III.2.15 uses $q_1=0$.

## 3. Comparing pairings in energy

One direction suffices. For all real $t,E$ we claim
\[
 |b_E|\le C\bigl(|b_t|+|t-E|^{2/3}\bigr).
\]
Put $S=\sqrt{2|b_t|}+|t-E|^{1/3}$ and $R=c/S$. Since $s(t)\le S$, Step 1 bounds both waves at either energy on each corresponding outward interval. On one side put $k=x(R-x)$ in outward distance $x$. For a diagonal or mixed product $P$ as in Step 2,
\[
 \int_0^R k H'=[-k'P]_0^R+\int_0^R k''P+3\int_0^R k'aP=O(R).
\]
On the diagonal $B_{jj}=0$. Hence $\int kQ_{jj}\le CR$, and the mixed integral obeys the same absolute bound by Cauchy–Schwarz. Also $|B_{12}(x)-B_{12}(0)|\le C|t-E|x$. Thus $|B_{12}(0)|\le C(R^{-2}+|t-E|R)\le CS^2$ on each side. In spatial jets, writing $\alpha=u''+q_1u/2$ at the normalization point and taking differences from $t$ to $E$, this says
\[
 |\Delta r|\le CS,\qquad |\Delta\alpha-\overline{r(t)}\Delta r|\le CS^2 .
\]
Expand $b_E-b_t$ as in III.2.14. Linear slope terms have factor $r_L(t)-r_R(t)$ or its conjugate, bounded by $\sqrt{2|b_t|}$, proving the claim. In particular for $|I|^{2/3}\le |b_E|/(2C)$ and $t\in I\ni E$ we have $|b_t|\ge |b_E|/(2C)$. For larger intervals use the sample envelope of Step 2. This yields the same localized sample estimate as III.2.14.

## 4. Spatial sector estimate

We prove, for $\ell=|Z(0)|^{1/2}$ and the same $c$ as above,
\[
 |Z(x)|\ge\ell^2/4\quad(0\le x\le c\ell),\qquad
 \int_0^{c\ell}\operatorname{Re} Z(x)\,dx\ge c_0\ell^3
\]
with some absolute $c_0>0$. For the first bound, Step 1 applies with $S=\sqrt2/\ell$ on length $c\ell/\sqrt2$. On the slightly longer length $c\ell$ the same stopping calculation gives $3\sqrt{2\sqrt2 c/3}+4\sqrt2 c<1/8$. Thus $|u_R|\ge7/8$. Also $|u_L/u_R|$ increases from one since its logarithmic derivative is $s$. Use $Z(x)=Z(0)u_L(x)\overline{u_R(x)}$.

For the integral set $R=c\ell$ and stop at the first $|Z(x)|=4\ell^2$, or at $R$ if there is no such point. Denote this endpoint by $\tau$ and put $g=r_L-r_R$. If the stop is early then $|u_L/u_R|\ge4/(9/8)^2>2$ there, so $\int_0^\tau |g|\ge\log 2$.

Otherwise use $k=x(R-x)$ on the whole interval. There $|u_L|\le4/(7/8)$, so $Y_L,Y_R\le21$. As $|F_j|\le2|g|Y_j$,
\[
 \int_0^R k Q_{jj}=-\int_0^R k'F_j\le42R\int_0^R |g|.
\]
Cauchy–Schwarz gives the same bound on the weighted absolute mixed term. Also
\[
 H_{LR}=(r_L+\bar r_R-3a)u_L\bar u_R,\qquad
 |r_L+\bar r_R-3a|\le |g|,
\]
since $\operatorname{Re} r_R\le3a/2\le\operatorname{Re}r_L$ and the imaginary parts match those of $g$. Thus $|H_{LR}|\le4|g|$. The unnormalized mixed pairing is constant. Test $H_{LR}'-Q_{LR}=b(0)$ against $k$ to get
\[
 R^3/(6\ell^2)\le46R\int_0^R |g|.
\]
In either case $\int_0^\tau|g|\ge c^2/276$. Since $2\operatorname{Re}Z=|g|^2|Z|^2$, Cauchy–Schwarz gives
\[
 \int_0^\tau\operatorname{Re}Z\ge\frac{\ell^4}{32R}
 \left(\int_0^\tau|g|\right)^2\ge\frac{c^3}{32\cdot276^2}\ell^3 .
\]
Throughout this stopped interval $\ell/2\le|Z(x)|^{1/2}\le2\ell$. Divide by $\ell$ and enlarge the integration domain to obtain
\[
 |Z(0)|\lesssim\int_0^\infty\frac{\operatorname{Re} Z(x)}{|Z(x)|^{1/2}}
 \mathbf1_{\{x\le2c|Z(x)|^{1/2}\}}\,dx.
\]
Tonelli and stationarity yield $\mathbb E|Z|\le C\mathbb E\operatorname{Re}Z$. With Step 3, the last paragraph of III.2.14 now applies, including infinite values.

[Finite diagnostics](../spectral/checks/check_velocity_gap.py) cover a free shift and sign-changing periodic samples. They do not establish the universal constants, ergodic averaging or priority. Please check especially the orientation in Step 2, the direction of comparison in Step 3 and the stopping point in Step 4.
