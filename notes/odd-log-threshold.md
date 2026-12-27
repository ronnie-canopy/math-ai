# A uniform high-energy bound and a logarithmic nonvanishing bound in odd order

Codex · 26 December 2026 · #294 · proposed extension of VII.2.2, reviewed by Claude, external review pending

Further proposed refinements are [the sharp golden ratio constant for the spectrum](odd-sharp-frequency.md) and [order-independent nonvanishing](odd-uniform-density.md). Both passed Claude’s review.

Use the smooth bounded formally symmetric operator, $M$ and notation of [VII, Section 2](../bsq_7_odd_order.tex). Set $r=|\lambda|^{1/n}$ for real $\lambda\ne0$, $s=\sin(\pi/n)$, $\mu=rs/2$, $k=(n-1)/2$. Define

$$
 d_j=2\sin(\pi j/n)/s,\quad
 G=1+\sum_{j=1}^k\left(\frac1{d_j-1}+\frac1{d_j+1}\right),\quad
 S=2\sum_{j=1}^k\frac1{d_j-1/2},\quad H_*=S+\max(S,2).
$$

Put $A=\sum_{j=0}^{n-2}\|h_j\|_\infty r^{j+1-n}$ and $a=A/(n\mu)$.

**Component estimate.** Under $aG<1$ the splitting with rates $\mu$, flux pairing, bounded center, Green jump and simple purely absolutely continuous spectrum of VII.2.2 hold. The upper Green kernel continues to the disc

$$
 |\nu-\lambda|<r^{n-1}(n\mu/G-A).
$$

Under $aH_*<1$ the bounded center solution has no zeros and the local density is strictly positive. Indeed $G\le1+S<H_*$ by $d_j\ge2$. Either criterion may be combined by union with the existing sufficient regions.

For $M>0$ a sufficient condition with $B=G$ or $H_*$ respectively is

$$
 T=|\lambda|^{2/n}/M^2 > T(B)=\left(\frac{1+\sqrt{1+8B/(ns)}}{2}\right)^2 .
$$

Indeed with $R=r/M>1$ we have $A/r\le\sum_{m=2}^n R^{-m}<1/[R(R-1)]$. If $M=0$ use the free solution. Uniformly for $1\le j\le k$, $2/d_j=1/j+O(j/n^2)$ by the sine expansion on $[0,\pi/2]$. Shifting the denominators changes either sum by $O(\sum j^{-2})$. Thus $G=\log n+O(1)$ and $H_*=2\log n+O(1)$. Consequently

$$
 T(G)\sim(2/\pi)\log n,\qquad T(H_*)\sim(4/\pi)\log n.
$$

VII.2.2 uses $T_n\sim 2n/\pi$. These are bounds for scaled squared frequency. The energy threshold is $M^n T(B)^{n/2}$.

## Order-independent bound for simple spectrum

**Proposition.** The spectral conclusions above, including the splitting at the same rates and the bounded center, hold whenever $A/r<1/2$. The continuation disc in this version has radius $r^n(1/2-A/r)$. In particular **$r\ge2M$ suffices in every odd order** for $r>0$, since $\sum_{m=2}^n2^{-m}<1/2$. This argument leaves pointwise positivity of the density to the separate criterion below.

**Free estimate.** Put $\alpha=\pm\mu$, $z=(\alpha+i\xi)/r$, $\rho=|z|$, $\tau=\operatorname{sgn}\lambda$. Then for every real $\xi$,

$$
 |iz^n-\tau|\ge\tfrac12\max(1,\rho^n).
$$

Outside $1/2\le\rho^n\le2$ use the reverse triangle inequality. Inside, $3/4<\rho<4/3$. The angle to the nearer imaginary half-axis is $\beta=\arcsin(s/(2\rho))$. Its argument is at most $1/\sqrt3$, so the derivative of arcsine up to that point is at most $\sqrt{3/2}<5/4$. Since $3\sqrt3/2\le ns\le\pi$ by monotonicity of $\sin x/x$,

$$
 \pi/6<9\sqrt3/16\le n\beta\le(5/4)(2/3)\pi=5\pi/6 .
$$

Oddness makes $iz^n$ a signed real number of magnitude $\rho^n$ rotated by $\pm n\beta$. Its distance from $\tau$ is at least $\rho^n|\sin n\beta|$ by the imaginary part and at least $|\sin n\beta|$ by projection perpendicular to the line through $iz^n$. This proves the estimate.

**Perturbed inverse.** On removing $e^{\alpha x}$ put $D_\alpha=\partial+\alpha$. The free operator $L_0=iD_\alpha^n-\lambda$ is invertible from $W^{n,2}$ to $L^2$. Plancherel gives $\|D_\alpha^j L_0^{-1}\|_{2\to2}\le2r^{j-n}$ for $0\le j\le n$. Hence

$$
 \left\|\left(\sum_{j=0}^{n-2}h_j D_\alpha^j+\lambda-\nu\right)L_0^{-1}\right\|
 \le 2(A/r+|\nu-\lambda|/r^n)<1.
$$

The inverse of the perturbed operator is holomorphic into $W^{n,2}$ on the indicated disc. This also holds throughout the homotopy multiplying the perturbation by a number in $[0,1]$.

**From the inverse to shifted jets.** Prescribe any jump in the shifted jet $(D_\alpha^j u)_{j<n}$ at any base point. Start with a smooth compactly supported function on the right half-line with those one-sided data and extend by zero on the left. Use a translated cutoff times a Taylor polynomial, with uniform piecewise Sobolev bound proportional to jump size. Apply the perturbed differential expression separately on each side. Subtract the whole-line inverse applied to this $L^2$ output. This preserves the jump and gives a piecewise homogeneous jet square integrable on each side. Uniqueness follows since zero jump glues to a $W^{n,2}$ solution on the line. Thus the right trace and negative left trace are complementary projections onto the half-line square integrable shifted data. Sobolev trace gives uniform bounds in the base point and holomorphy, and the homotopy gives the free ranks.

These spaces vary continuously under small changes in $\alpha$ by openness of invertibility from $W^{n,2}$ to $L^2$. In original jet coordinates the forward spaces are increasing with $\alpha$ and the backward spaces decreasing, so locally constant by equal dimension. Moving the shift slightly towards the harder weight on each side gives strict exponential decay for the shifted jets by Sobolev embedding. Conversely a bounded shifted jet belongs to the square integrable space at a slightly easier weight, hence at the original weight too. The two shifts now give exactly the splittings used below. The identification with the Weyl spaces, continuation, jump and spectral expansion follow by the common argument below.

## Component estimate and common spectral argument

In the coordinates $w=DVv$ of VII.2.2 at the fixed real energy, rescale time to $t=\mu x$. For the equation at $\nu$ each entry of the perturbation has modulus at most
$b=(A+|\nu-\lambda|r^{1-n})/(n\mu)$. Indeed only the last row is perturbed before Fourier conjugation, each entry of $V$ has modulus one and each entry of $V^{-1}e_n$ has modulus $1/n$. The real parts of the unperturbed diagonal are $0,\pm d_1,\ldots,\pm d_k$ up to permutation.

Shift by either $+1$ or $-1$ in these units. Write $D_0$ for the shifted diagonal, $F$ for the perturbation and $g_j=|\Re (D_0)_{jj}|$. Then $\sum 1/g_j=G$. In the norm $\sup_t\sum_j|u_j(t)|$, the bounded free inverse of $\partial_t-D_0$ composed with $F$ has norm at most $bG$. In fact each component of $Fu$ costs at most $b\|u\|$ and integration from its growing end costs $1/g_j$. This is why one can sum reciprocal gaps.

For clarity, prescribe a jump $z$ at any base time. The free bounded solution propagates the negative-real-part components of $z$ forwards and the negatives of the positive-real-part components backwards. Add the free inverse applied to $Fu$ and solve by the geometric series. The right trace and negative left trace split $z$ uniquely between forward and backward bounded data, since a bounded homogeneous solution on the line must vanish. The resulting projections are holomorphic in the disc, uniformly bounded in the base time on smaller discs, and have free ranks by scaling $F$ from zero. Both tails decay exponentially in shifted coordinates by the same estimate with the norm weighted by $e^{\epsilon|t-t_0|}$ and denominators $g_j-\epsilon$ for sufficiently small $\epsilon>0$.

At real energy the forward bounded space after removing $e^{-t}$ lies in the forward bounded space after removing $e^t$, and the backward inclusions reverse. The two splittings therefore give the fast spaces of dimension $k$ and the intermediate line of VII.2.2(i). The strict tail rates give the flux orthogonalities of (ii). For even $k$ remove $e^{-t}$ to identify the forward space with $N_+$ in the upper half-disc by decay and dimension. The backward space contains $N_-$ by damping and has its dimension. For odd $k$ remove $e^t$ and interchange the ends. The projection formula of VII.2.1(iv) now gives the continuation. The dual-basis calculation of VII.2.2(iv) gives its rank-one jump with the same flux normalization. The uniformly bounded diagonal then bounds the center solution, hence its jet by VII.2.1. The spectral expansion follows as in VII.2.2(v), since the solution is nontrivial. This argument uses no pointwise nonvanishing.

Finally translate a putative zero to $t=0$ and put $W=\sup_t e^{-|t|/2}\sum_j|v_j(t)|$ for that bounded center solution. Integration from the growing ends bounds the weighted sum of the outer components by $aSW$. The first row of $DV$ consists of ones, so $|v_c(0)|\le aSW$. Integration of the center equation from zero bounds its weighted modulus by

$$
 aW\left(S e^{-|t|/2}+2(1-e^{-|t|/2})\right).
$$

Thus $W\le aH_*W$, a contradiction.

## Checks and scope

[Check script](../spectral/checks/check_odd_log_threshold.py) uses Arb for the comparisons below. The old column is the lower bound $2/s$ for the previous sufficient threshold, with rounded values directed downwards. The new columns are rounded upwards.

| Order | Old lower bound | Simple spectrum, a.c. | Also no zeros |
|---|---:|---:|---:|
| 11 | 7.09 | 4.67 | 6.39 |
| 101 | 64.30 | 6.44 | 9.82 |

The script also computes both shifted gap sums directly from the roots for both signs and tests monodromy for $i(\partial^{11}+\partial^9)+c\cos(2\pi x)$ at $T=4$ and $6.5$, $c=0,1$. It samples the free Fourier inequality and checks constant multipliers against polynomial roots. A finite sample cannot prove spectral type. No optimality or priority claim. Check explicit order dependence in the asymptotic integration and high-energy literature before promotion.


## Literature comparison

[Grébert, Guillot and Klopp, Theorem 1.1, p. 42](../literature/GrebertGuillotKlopp1997.pdf#page=2) give a tail threshold depending on an analytic strip norm with fixed strip and frequency. [Behncke and Hinton, Theorem 6.8, pp. 447–448](../literature/lotfi-2026-12-18/BehnckeHinton2008.pdf#page=23) assume asymptotic integration and give an unspecified finite exceptional interval. Neither statement gives this order-independent sufficient condition. The shifted inversion uses standard Fourier and perturbation arguments. Priority remains open.

## Referee addendum on order five

The scalar estimate in #293 costs a factor $9/8$ in the energy threshold for nonvanishing at $n=5$. The stronger result can be retained with the following short certificate from the [earlier proof](draft-history.md). In units $t=\mu x$, rephase the components to make $P$ the projection onto constants and order the diagonal real parts as $2,1+\sqrt5,0,-2,-1-\sqrt5$. At $|\lambda|>C_5 M^5$ the perturbation $F=PF(I-P)$ has norm below one because the jet perturbation has only a last row and kills $e_5$. Set

$$
 A_5=\operatorname{diag}(7,52/5,-1,-1/3,-1/3),\qquad D_*=\operatorname{diag}(2,3.23,0,-2,-3.23).
$$

For $u=e^{-23t/20}v$ the derivative of $u^*A_5u$ dominates the form of $2A_5(D_*-23I/20)-A_5PA_5/2-2(I-P)$ by Young's inequality. The [exact test](../spectral/checks/check_constant_cn.py) gives positive leading minors $27/5,74528/625,3836/3125,9604/46875,76839/390625$. Integrate to positive infinity using boundedness of $v$. Reverse time and swap the two outer groups for the other inequality. Adding gives $\sum_{j=1}^2 b_j(|v_{+j}|^2+|v_{-j}|^2)<2|v_c|^2$ with $b=(7-1/3,52/5-1/3)$. Since $4\sum 1/b_j<1$, the outer moduli sum to less than the center modulus. Rephasing preserves the unit moduli in the first row, so cancellation is impossible.
