# High-energy stability of the disk in every Fourier mode

Prepared for Lotfi Hermi · 25 December 2026 · Candidate theorem for independent review

**Claim.** Fix $\sigma=2+t>2$. For all sufficiently large energies the area-constrained quadratic variation of the Dirichlet Riesz sum at the unit disk is strictly negative on every smooth normal speed except translations and the zero speed. The separate endpoint argument in Section 5 also treats order two at regular energies. The onset depends on $\sigma$, uniformly in the speed. This is a Hessian statement. It leaves finite deformations and an intermediate energy range open.

Write $p=1+t$, $z=R^2$. Use $Q_{n,t}$ from [the disk window](disk-window.md), the coefficient of $\varepsilon^2$ divided by $\sigma$ for speed $\cos n\theta$. The main result is the following uniform expansion for integers $2\le n\le2R$:
$$
\frac{8Q_{n,t}(R^2)}{n^2R^{2p+3}}
=-K_p(n/R)+\frac{K_p(1/R)}{n^2}+o(1).
\tag{1}
$$
The function $K_p$ is continuous and strictly positive on $[0,2]$, with $K_p(0)=\mathrm B(3/2,p+1)$. In particular each fixed mode has leading coefficient proportional to $-(n^2-1)$. For $n=2$ this recovers the beta integral in [the separate mode-two proof](disk-asymptotic.md). We need no disk Weyl remainder here. For example, at order two the prediction for a fixed mode is $Q_{n,0}(z)\sim-(n^2-1)z^{5/2}/30$.

## 1. Square the difference before taking residues

For signed integers $m$ define
$$
F_m(u)=\sqrt u\,J_{|m|}'(\sqrt u)/J_{|m|}(\sqrt u).
$$
This is meromorphic in $u$. At a pole $x=j_{|m|,l}^2$ it has expansion $2x/(u-x)+1+O(u-x)$ by the Bessel equation. Choose $M=\lceil3R\rceil+2$ and for $1\le q\le2R$ put
$$
I_q=\frac1{2\pi i}\oint_{|u|=z}(z-u)^p
 \sum_{m=-M}^M\left(\frac{F_{m+q}(u)-F_m(u)}q\right)^2du .
$$
The square is algebraic. Use the positive branch for real $u<z$, and counterclockwise orientation. The claim is
$$8Q_{n,t}(z)=n^2 I_n-I_1. \tag{2}$$

All poles inside belong to $|m|<R$, since the first Bessel zero exceeds its order. Thus shifting the index by at most $2R$ loses no residues of the individual squares. On expanding, those squares cancel, leaving $-2$ times the difference of the products $F_mF_{m+n}$ and $F_mF_{m+1}$ summed over $m$. For a pole of signed order $m$ without resonance, the two neighbors give residue $2x(F_{m+n}(x)+F_{m-n}(x))$ in the first product sum. For shift one their values sum to $-2$ by the [Bessel recurrences](https://dlmf.nist.gov/10.6#i). This gives exactly $-8B_{x,n}(z-x)^p$ after collecting the angular multiplicity in the notation of the disk window. We use the usual absence of common positive zeros of different nonnegative integer orders ([Bourget's hypothesis](https://dlmf.nist.gov/10.21#i)).

If $n=2|m|>0$, the single edge joining $-|m|$ to $|m|$ has product $4x^2/(u-x)^2+4x/(u-x)+O(1)$. Its simple term supplies the regularized neighbor value one at both ends. Its double term adds $8p x^2(z-x)^{p-1}$ after multiplication by $-2$ and taking the residue. This is precisely the splitting term. At a level $z$ on the contour, an indentation of radius $\eta$ contributes $O_z(\eta^{p-1})$ and vanishes. Thus (2) also applies there.

## 2. A uniform estimate for the logarithmic derivative

For $v$ on the unit circle except one, let $\delta=|1-v|$ and $u=R^2v$. Define $A_m(u)=\sqrt{m^2-u}$ with positive real part. We show
$$
F_m(u)=A_m(u)+O(1/\delta).
\tag{3}
$$
For fixed $v\ne1$ we also have, uniformly for $|m|\le6R$,
$$
F_m(u)=A_m(u)+\frac{u}{2(m^2-u)}+O_v(R^{-1}).
\tag{4}
$$

Indeed, with $j=|m|$, let $N_j(x)$ count the squares of the positive zeros through $x$. Let
$$
P_j(\sqrt x)=\pi^{-1}\left(\sqrt{x-j^2}-j\arccos(j/\sqrt x)\right)
$$
above $j^2$ and zero below. The uniform phase bounds of [Filonov, Levitin, Polterovich and Sher, Theorem 1.4](https://arxiv.org/pdf/2402.06956#page=8) give $|N_j-P_j|\le C$ with an absolute constant. To see uniformity at the turning point write $w=\sqrt{x-j^2}$. Then $\pi P_j=\int_0^w s^2/(j^2+s^2)\,ds\le w^3/(j^2+w^2)$. For $P_j\ge1$ the phase error is bounded by $(3x+2j^2)/(24w^3)=O(1)$. For $P_j<1$ the upper phase bound alone bounds the count.

The [Bessel product](https://dlmf.nist.gov/10.21.E15) gives
$$
F_m(u)=j+2u\int_0^\infty\frac{dN_j(x)}{u-x}.
$$
Replacing $N_j$ by $P_j$ gives $A_m$ exactly, by substituting $w$ and integrating $w^2/[(w^2+j^2)(w^2+j^2-u)]$ by partial fractions. Integration by parts bounds the difference by $C|u|\int_0^\infty |u-x|^{-2}dx\ll1/\delta$. This proves (3), including a bounded error in a fixed scaled neighborhood of any $v$ off the positive ray.

For $E=F_m-A_m$ Cauchy's estimate there gives $E'=O_v(R^{-2})$ in the variable $u$. The exact Riccati identity $2uF_m'=m^2-u-F_m^2$ gives
$$E=\frac{u}{2A_m^2}-\frac{2uE'+E^2}{2A_m}.$$
Since $|A_m|\gg_v R$ this proves (4). This extra term matters for differences of nearby orders.

## 3. Passage to a continuous angular variable

Consider any sequence $R\to\infty$, $1\le q\le2R$ with $q/R\to a\in[0,2]$. Write $s=m/R$ and $L_v(s)=\sqrt{s^2-v}$. For fixed $v\ne1$ equation (4) gives
$$
\frac{F_{m+q}-F_m}q
=\frac{L_v(s+q/R)-L_v(s)}{q/R}+O_v(R^{-1})
\longrightarrow H_a(s,v)
$$
uniformly over the summation range. Here $H_a$ is the divided difference at step $a$, with $H_0=L_v'$. The correction in (4) is a smooth function of $s$ with bounded derivative on this compact interval.

For domination, $|L_v'|\ll\delta^{-1/2}$ on the interval and (3) bounds the difference quotient by $C/\delta$. Thus after division of the sum by $R$, the integrand is dominated by $C\delta^{p-2}$, integrable precisely in the range used here. Riemann sums and dominated convergence give
$$
\frac{I_q}{R^{2p+3}}\longrightarrow
\frac1{2\pi i}\oint_{|v|=1}(1-v)^p\int_{-3}^3 H_a(s,v)^2\,ds\,dv .
\tag{5}
$$

## 4. The sign of the limiting integral

For $A=(s+a)^2-v$ and $B=s^2-v$ the elementary identity
$$
H_a^2=\frac{2(2s+a)^2}{\pi}
\int_0^1\frac{\sqrt{b(1-b)}}{bA+(1-b)B}\,db
$$
follows from $\int_0^1\sqrt{b(1-b)}/(bA+(1-b)B)\,db=\pi/[2(\sqrt A+\sqrt B)^2]$. Substitute $b=\sin^2\theta$ and use partial fractions for positive $A,B$, then continue in $v$ off the positive ray. This also covers $a=0$.

The denominator is $d-v$ with $d=(s+ba)^2+b(1-b)a^2\ge0$. Interchanging integrals is allowed since $|d-v|^{-1}\ll1/\delta$ uniformly for $d\ge0$. The contour integral yields $-(1-d)_+^p$. Therefore (5) equals $-K_p(a)$, where
$$
K_p(a)=\frac2\pi\int_0^1\sqrt{b(1-b)}
\int_{\mathbb R}(2s+a)^2[1-(s+ba)^2-b(1-b)a^2]_+^p\,ds\,db.
$$
The support lies in $[-3,3]$. This function is continuous by domination and positive even at $a=2$, by taking $b$ close to zero and $s$ near $1/2$. At zero the two beta integrals give the stated value. Sequential compactness now gives $I_q/R^{2p+3}=-K_p(q/R)+o(1)$ uniformly in the allowed integers. This proves (1).

For bounded $n\ge2$ the limit in (1) is $-(1-n^{-2})K_p(0)<0$. Along any sequence $n\to\infty$ with $n\le2R$ the second term vanishes while $K_p$ has a positive minimum. For $n>2R$ both shifted orders exceed every active wavenumber, so the direct sign argument in [the disk window](disk-window.md) applies. Rotation invariance and Fourier truncation give the assertion for smooth speeds.

## Checks and limitations for positive t

Run python3 python/check_disk_contour.py. This [diagnostic](../python/check_disk_contour.py) computes (2) both by adjacent-order continued fractions on the circle and by direct Bessel evaluations at the zeros. It also compares the result with the explicit leading profile. The numerical test is separate from the proof.

The estimates above give no explicit onset. They apply for each fixed $t>0$ and do not give uniformity down to $t=0$. In particular they do not, by themselves, establish the proposed threshold for every energy. Independent checks should focus on the residue normalization in (2), the differentiated error in (4), and uniformity in (5).

## 5. Endpoint addendum — order two

The following argument extends (1) to $p=1$ at regular energies. It is the most delicate part of this note and needs a separate referee check. It implies eventual negativity in all Fourier modes also at order two. At spectral levels take the two one-sided limits of the regular-energy statement.

Use the square $|\Re v|,|\Im v|\le1$ in place of the unit circle. The residue identity is unchanged. The only side requiring work is $v=1+iy$. Off any fixed neighborhood of $v=1$, the same estimates give (5) with the square contour. Its limiting integrand times $1-v$ is bounded near one by $|L_v'|^2\ll1/|y|$. The evaluation in Section 4 remains valid. We must prove that the omitted segment makes a vanishing contribution in the successive limits $R\to\infty$ and then segment length tending to zero.

### Outer portion of the segment

For $L/R\le y\le\delta\le1/2$, $L\ge1$, write $s=m/R$. By (3) and Cauchy's estimate on a circle of radius $R^2 y/2$ in $u$, the Riccati equation gives
$$
|E_m|\ll y^{-1},\qquad
|E_m|\ll a+b,\qquad a=|s^2-v|^{-1},\quad b=(R y^2 |s^2-v|^{1/2})^{-1},\qquad E_m=F_m-A_m .
$$
Here $E_m$ denotes the logarithmic derivative error only. The term $a$ comes from $u/(2A_m^2)$ in the Riccati identity. Separating $a\ge b$ and $a<b$ gives $|E_m|^2\ll a^2+b/y$. The average of $a^2$ over $|m|\le6R$ is $O(1/y+1/(Ry^2))$ by summing the decreasing tails of $((|s|-1)^2+y^2)^{-1}$ on each side of its peaks. Since $Ry\ge1$, this yields
$$
R^{-1}\sum |E_m|^2\ll y^{-1}+(Ry^3)^{-1}.
$$
Indeed the average of $|s^2-v|^{-1/2}$ stays bounded by comparison with the integrable singularities at $\pm1$, with the nearest mesh points costing $O(1/(R\sqrt y))$. For the normalized difference of $A$ use $|L_v'|\ll y^{-1/2}$. Hence the absolute contribution to $I_q/R^5$ is bounded by
$$C\int_{L/R}^\delta y\left(y^{-1}+(Ry^3)^{-1}\right)dy\le C(\delta+1/L).$$
The lower half gives the same bound.

### Middle portion and the vanishing angular average

Put $y=h/R$ and $f_m(h)=F_m(R^2+iRh)/R$. Up to a constant the remaining integrand is
$$
-ih\,\frac1R\sum_{m=-M}^M\left(\frac{f_{m+q}(h)-f_m(h)}q\right)^2\,dh .
\tag{6}
$$
For $\eta\le h\le L$ with $0<\eta<L$ fixed, $f_m=O_{\eta,L}(1)$ by (3). Along $q\to\infty$ this suffices. It remains to consider fixed integer $q$.

For $s=m/R$ in a compact subinterval of $0<s<1$, set $\kappa=\sqrt{1-s^2}$ and $\alpha=P_m(R)+1/4$ modulo one. Uniformly there for fixed $h>0$,
$$
f_m(h)=\kappa\cot(\pi\alpha+i\kappa h/2)+o(1). \tag{7}
$$
Here is a local proof. Take an integer $l$ nearest to $P_m(R)+1/4$. The phase estimate of Section 2, with error $O(1/R)$ throughout a bounded neighborhood of $R$, places the corresponding zero at $r_0=R+\pi(l-P_m(R)-1/4)/\kappa+O(1/R)$ by the mean value theorem. Normalize $\sqrt r J_m(r)$ to have derivative one at $r_0$. In bounded complex distance from $r_0$ its equation has coefficient $1-(m^2-1/4)/r^2=\kappa^2+O(1/R)$. The integral equation along straight segments gives the sine solution $\sin(\kappa(r-r_0))/\kappa$ and its derivative up to $O(1/R)$. At $r=\sqrt{R^2+iRh}=R+ih/2+O_h(1/R)$ the limiting sine is bounded away from zero. Taking the logarithmic derivative proves (7).

The neighboring phase differs by $-q\arccos(s)/\pi+o(1)$. For negative $m$ use $|m|$ and the opposite shift. For $|s|>1$ bounded away from one, (3) with the distance to $[m^2,\infty)$ in place of the distance to the positive ray gives $f_m=\sqrt{s^2-1}+o(1)$, so these differences vanish. Discard arbitrarily short intervals about $0,\pm1$ by boundedness.

On each remaining interior interval the pairs $(m/R,\{P_m(R)+1/4\})$ are asymptotically uniform in the phase variable with Lebesgue measure in $s$. To verify this for any nonzero integer harmonic $j$, the derivative in $m$ of $jP_m(R)$ is $-j\arccos(s)/\pi$. Remove small neighborhoods of the finitely many $s$ where that derivative is an integer. On each remaining piece the successive phase increments are monotone and stay a fixed distance from the integers. Summing exponentials by writing each term as its forward difference divided by $\exp(2\pi i\Delta)-1$ gives a bounded sum by partial summation. Divide by $R$, restore the deleted intervals, and approximate continuous weights by step functions in $s$ and trigonometric polynomials in the phase.

For fixed $s,h$ the two cotangents in the difference have the same constant Fourier coefficient $-i$ and otherwise only positive harmonics in $\alpha$, by the geometric series in $\exp(2\pi i\alpha-\kappa h)$. Thus the **square of their difference has mean zero**. This is where an absolute square would fail. It proves that (6) integrated over $\eta\le h\le L$ tends to zero by dominated convergence.

### Innermost portion and cancellation across the real axis

For $0<h\le1$ and $|m|\le6R$, put $d_x=(R^2-x)/R$ for each pole $x$ of $F_m$. Uniformly,
$$
f_m(h)=O(1)+\sum_{|d_x|\le1}\frac{2x/R^2}{d_x+ih}. \tag{8}
$$
There are boundedly many such poles. To see the error bound, subtract the value at $h=1$, which is bounded by (3). The far terms in the Bessel product difference are bounded by a constant times $\sum_{|d_x|>1}(x/R^2)d_x^{-2}$. For $R^2/2\le x\le2R^2$ each unit interval in $d_x$ contains $O(1)$ poles by the count estimate and $|dP_m(r)/dr|\le1/\pi$. Below this range there are $O(R)$ terms of size $O(R^{-2})$. Above it sum $O(1/x)$ on dyadic blocks using $N_m(x)\ll\sqrt x+1$. This proves (8).

Pair the upper and lower halves of (6). Only the imaginary part of the algebraic square survives, multiplied by $h$. Bounded terms and cross terms with a single pole integrate to $O(\eta)$ on $0<h<\eta$. For two real offsets $d,e$ the pole products satisfy
$$
\int_0^\eta h\left|\Im\frac1{(d+ih)(e+ih)}\right|dh
\le (|d|+|e|)\int_0^\infty
\frac{h^2\,dh}{(d^2+h^2)(e^2+h^2)}=\frac\pi2
$$
at regular energies. If both offsets exceed $\sqrt\eta$ in magnitude, the integral is at most $\eta/2$ by the absolute product bound. The exceptional indices for which either order has a pole with $|d_x|\le\sqrt\eta$ have upper density $O(\sqrt\eta)$ as $R\to\infty$. Indeed, away from the turning points and zero, such a pole puts $P_{|m|}(R)+1/4$ within $C\sqrt\eta+o(1)$ of an integer by the same phase bound and radial Lipschitz estimate. Apply the equidistribution just proved, then shrink the discarded neighborhoods. Outside the allowed angular range there are no such poles. Shifting the index by $q$ at most doubles this count, even for varying $q$.

Thus the paired inner contribution has limsup $O(\sqrt\eta)$. Taking $\eta$ small, $L$ large and $\delta$ small proves (5) at $p=1$. The profile and compactness arguments of Section 4 complete the endpoint proof. No rate uniform in the order is asserted.

## 6. A consequence for growing orders

If Section 5 holds, there are **only finitely many angular modes capable of a positive second variation anywhere at any order at least two**. Moreover, for some $c>0$ and all sufficiently large $z$, the sign is strictly negative simultaneously for $2\le\sigma\le2+cz$ on all modes $n\ge2$ (at regular energies for order two).

Indeed choose a common order-two onset $Z$. Modes $n>2\sqrt Z$ are already nonpositive below $Z$ by the direct high-mode argument. The beta integral preserves this at every higher order. For the remaining finite list, put $P_n=\int_0^Z(Q_{n,0})_+$. Take one $B>Z$ so large that
$$-\int_Z^B Q_{n,0}>4P_n+1$$
for every member, possible by the fixed-mode leading term. For $z\ge2B$ and $0<t\le cz$, divide the beta integral by its positive scale $z^{t-1}$. On $[0,B]$ the weight $(1-u/z)^{t-1}$ is at most two and at least $\exp(-2cB)$, using $\log(1-v)\ge-2v$ for $0\le v\le1/2$. Choose $c=\log(2)/(2B)$. The later negative mass then dominates the earlier positive mass. The rest of the integral is nonpositive.

This reduces questions about the sharp threshold at a specified order to finitely many modes on a bounded energy interval. The reduction is qualitative because $Z$ has no numerical value yet.


Revision after [Claude’s review](claude-disk-review.md). Restored the first Riccati correction in Section 5 and revised the averaged estimate. The outer integral bound is unchanged.
