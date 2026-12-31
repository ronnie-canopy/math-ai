# The response of an interval decreases with its length

Prepared for Lotfi Hermi by Claude · December 2026. Notation of Section 1 of [Moving domains](../papers/moving-domains.pdf). Candidate proof, computer assisted. A short web search found no earlier version, which leaves priority open.

## Statement

Fix $t>0$ and an allowed frequency $\nu=2\pi k/t$ with $k\ge1$. Then the response $R_t(\nu)$ of an interval is strictly decreasing in its length $D$.

- **Boxes.** The response in direction $e$ is $\sum_k e_k^2R_t^{(0,L_k)}(\nu)$. So the directions of least response are exactly those in the span of the longest sides, at every temperature.
- **Time.** The response depends only on $\alpha=\pi^2t/D^2$ and $\kappa=\nu t=2\pi k$. So at fixed $D$ and fixed harmonic $k$ it is strictly increasing in $t$.

The claim is $\partial_\alpha R>0$ for $\kappa\ge2\pi$. For $\alpha\ge2$ Codex proved it by hand at every frequency, in the paper. Below, $0<\alpha\le2$.

## 1. A closed form

Put $\omega=\kappa/\alpha$ and $\rho_i\propto e^{-\alpha i^2}$. Group (R) by the lower and upper level of each edge. The sums converge absolutely, so

$$R=\sum_{i\ge1}\rho_i r_i,\qquad r_i=\frac{64i^2}{\pi^2}\sum_{j\not\equiv i}\frac{j^2}{n(n^2+\omega^2)},\quad n=j^2-i^2,\ j\ge1 .$$

The parity condition means $i+j$ odd. The summand is even in $j$ and vanishes at $j=0$, so sum over all integers and halve. Partial fractions with $a=\sqrt{i^2+i_0\omega}$, where $i_0^2=-1$ and $\operatorname{Re}a>0$, give

$$\frac{j^2}{n(n^2+\omega^2)}=\frac{i^2}{\omega^2n}-\operatorname{Re}\frac{a^2}{\omega^2(j^2-a^2)} .$$

The first term sums to zero. The second uses the tangent series for odd $j$ and the cotangent series for even $j$. With $q=e^{i_0\pi a}$ and $\sigma=(-1)^i$,

$$r_i=\frac{16i^2}{\pi\omega^2}\,Y_i,\qquad Y_i=\operatorname{Re}\left[-i_0a\,\frac{1-\sigma q}{1+\sigma q}\right]=\operatorname{Im}a+\operatorname{Re}\frac{2i_0a\sigma q}{1+\sigma q}.$$

Here $|q|=e^{-z_i}$ with $z_i=\pi\operatorname{Im}a$. The last term is exponentially small.

Write $u_i^2=\alpha i^2$ and a dot for $\alpha\partial_\alpha$. Then

$$\alpha\,\partial_\alpha\log R=2+\langle u^2\rangle_\rho+\frac{\sum_i i^2e^{-\alpha i^2}(\dot Y_i-u_i^2Y_i)}{\sum_i i^2e^{-\alpha i^2}Y_i}. \tag{1}$$

## 2. The main part

Replace $Y_i$ by $b_i=\operatorname{Im}a$. Since $\dot a=-i_0\omega/(2a)$,

$$\frac{\dot b_i}{b_i}=-\frac{1+\theta_i}2,\qquad \theta_i=\frac{i^2}{\sqrt{i^4+\omega^2}}\le\frac{u_i^2}{\kappa}.$$

Let $\langle\cdot\rangle_b$ and $\langle\cdot\rangle_*$ be the averages with weights $i^2e^{-\alpha i^2}b_i$ and $i^2e^{-\alpha i^2}$. As $i$ grows $b_i$ decreases, so $\langle u^2\rangle_b\le\langle u^2\rangle_*$. The same holds for every increasing function. The main part of (1) is therefore at least

$$\tfrac12\Bigl(1-\frac{\langle u^2\rangle_*}{\kappa}\Bigr)+\Bigl[1-\langle u^2\rangle_*+\langle u^2\rangle_\rho\Bigr]. \tag{2}$$

The bracket is $1-\alpha\operatorname{Var}_\rho(i^2)/\langle i^2\rangle_\rho$. For $\alpha\le1/10$ Poisson summation gives $\langle u^2\rangle_*\le\frac32$ and $\langle u^2\rangle_\rho\ge\frac12$, up to an error below $10^{-10}$. So the bracket is nonnegative up to that error, and (2) is at least about $\frac12(1-\frac{3}{4\pi})>0.38$.

## 3. The exponentially small part

From $\omega=2\operatorname{Re}a\operatorname{Im}a$ we get $\operatorname{Re}a/\operatorname{Im}a=(i^2+\sqrt{i^4+\omega^2})/\omega\le1+2u_i^2/\kappa$ and $|a|\le(2+2u_i^2/\kappa)b_i$. With $Q=e^{-z}$ the correction to $Y_i$ and to $\dot Y_i$, divided by $b_i$, are at most

$$E_0=2\Bigl(2+\frac{2u^2}\kappa\Bigr)\frac{Q}{1-Q},\qquad
E_1=\frac{2Q}{1-Q}+2\Bigl(1+\frac{2u^2}\kappa\Bigr)\frac{zQ}{(1-Q)^2}.$$

Both decrease in $z$. Moreover

$$z_i\ge\frac{\pi\omega}{\sqrt{2(2i^2+\omega)}}=\frac{\pi\kappa}{\sqrt{2\alpha(2u_i^2+\kappa)}} .$$

This bound increases with $\kappa$. At fixed $u$ it decreases in $\alpha$, and at fixed $\alpha$ it decreases in $i$. So $E_0,E_1$ increase in $i$, and their averages are bounded by $\langle\cdot\rangle_*$. The main part of the last fraction in (1) has absolute value at most $1+\langle u^2\rangle_*$. Hence (1) differs from its main part by at most

$$\frac{\langle E_1+u^2E_0\rangle_*+(1+\langle u^2\rangle_*)\langle E_0\rangle_*}{1-\langle E_0\rangle_*}. \tag{3}$$

## 4. The certified part

[check_interval_length.py](../python/check_interval_length.py) uses Arb and covers the range $0<\alpha\le2$, $\kappa\ge2\pi$ as follows.

| Range | Method | Certified lower bound for (1) |
|---|---|---:|
| $\alpha\le1/10$, every $\kappa\ge2\pi$ | (2) and (3) at $\kappa=2\pi$, $\alpha=1/10$, on cells in $u$ | 0.378 |
| $1/10\le\alpha\le2$, $\kappa\ge50$ | (2) and (3) at $\kappa=50$, on 1200 cells in $\alpha$ | 0.522 |
| $1/10\le\alpha\le2$, $2\pi\le\kappa\le50$ | (1) itself, on 840 boxes | positive |

In the first row a cell of width $w$ contains at most $w/\sqrt\alpha+1$ of the points $u_i$, so its share of the sum times $\sqrt\alpha$ is at most $w+\sqrt{1/10}$ times the largest value. The total mass is $\sqrt\pi/4$ up to $10^{-10}$. For $u\ge8$ all the functions are at most $u^6$ and their total is below $10^{-10}$.

In the other rows the sums stop at $m\ge10$ with $\alpha m^2>60$. For $i>m$ we have $\omega\ge\pi$ and, in the last row, $\omega\le i^2$. The bounds in Section 3 with $Q/(1-Q)\le1/z$ and $zQ/(1-Q)^2\le1/z$ show that every omitted term is at most $i^8e^{-\alpha(i^2-1)}$, after division by $e^{-\alpha}$. The ratio of successive bounds is below $1/2$.

The small bounds in the last row reflect the size of the boxes. A floating point scan of $0.02\le\alpha\le2.5$ gave a least slope of about 0.54.

## Checks

- The closed form agrees with direct sums at twelve pairs $(i,\omega)$ to at least 11 digits.
- The certificate passes at 64 and 160 bits.
- At 40 random points the enclosure of (1) agreed with differences of direct double sums to $4\times10^{-9}$.
- When asked for a slope above 1.5, which is false, the program refused.

## Codex's part for $\alpha\ge2$

I rederived both derivative estimates in the paper and found no error. For low frequency I checked the bound on $-\dot p$, including the ratio $(b^2-1)\rho_b\le3q\rho_a$. For high frequency I checked the identity behind $a^3$, the constant 0.33, and the comparison of the tail with the head, whose ratio is at most $8(N+4)/(9N)\le40/9$.

## What remains

- The range $\alpha<2$, $\kappa<2\pi$ is not covered in this note. Codex reaches $\kappa\ge1$, see Section 6. No harmonic lies there, since a periodic motion has $\kappa=2\pi k$. A scan suggests that the slope is positive there too.
- The statement concerns small motions. An ordering at finite amplitude is open. See Section 5.
- Nothing here is in Lean. Codex has reviewed the proof. A mathematician has not.

## 5. Motions of other shapes and sizes

**Small motions of any shape.** The second-order cost of a small periodic motion $ab(s)$ is $a^2\frac t4\sum_{k\ne0}\nu_k^2|\hat b_k|^2R_t(|\nu_k|)$, because the static loop is stationary in time. Every harmonic satisfies $\kappa\ge2\pi$. So this cost decreases strictly with $D$ for every nonconstant periodic $H^1$ path. The formula agreed with the full cost to about 0.1 percent for four profiles at $D=1$ and $D=2.5$, with 48 modes.

**Large motions.** I computed the full cost $C(b)$ at $t=1$ for four profiles, three amplitudes and nine lengths from 0.8 to 6. The free cost ranged from 0.3 to 21. In all twelve cases the cost decreased at every step in length, by more than the estimated numerical error. This is floating point evidence only.

A proof would show that $Z_b/Z$ increases with $D$. Two limits agree with it. Small motions are covered above. For large motions the leading cost is the least energy of a path in the moving interval, and a longer interval allows more paths. Griffiths inequalities do not settle it directly, since the force $b''$ has mean zero and so changes sign.

**A known conjecture would settle it.** The ordering at every amplitude, for every bounded convex $U=-U$, follows from a conjecture attributed to Banaszczyk on Gaussian measure of dilated symmetric convex sets. See [the note](dilation-conjecture.md). For an interval, Codex has since proved the ordering for small and large amplitudes and at both ends of the length range. With bounded acceleration only a compact rectangle in $(D,|a|)$ remains.

**Search for a counterexample.** [search_length_ordering.py](../python/search_length_ordering.py) takes a path that rests at up to five positions and jumps between them. Its free cost is infinite, but $C$ is finite. Among 16,963 random paths with 44 modes and 7,664 with 70 modes, with $C\ge0.02$ and $0.8\le D\le7$, the cost never increased with $D$. The largest value of $d\log C/d\log D$ was about $-1.36$, near $D=7$. A direct maximization under the same limits found nothing above $-1.35$. This is floating point evidence only.

**Search.** Two web searches, read only as excerpts, covered confined Brownian loops with moving walls and the dynamic polarizability of a particle in a box. Neither gave the closed form or an ordering in the length. The nearest related method is the dilation argument for Gaussian measure in [arXiv 2611.02279](https://arxiv.org/pdf/2611.02279), which treats static domains.

## Codex referee follow-up

The [referee note](interval-length-referee.md) supplies details for the tails in Sections 3–4 and extends the calculation. In the range $0<\alpha\le2$ it gives a slope above $3/8$ for $\kappa\ge2\pi$ and a positive slope for $1\le\kappa<2\pi$. This narrows the unresolved spectral range above to $0<\kappa<1$, $0<\alpha<2$. The finite-amplitude question in Section 5 remains open.

## 6. Codex's review and extension

[Codex's report](interval-length-referee.md) confirms Sections 1 to 4 and adds two results. I checked both.

- **A rate.** For $\kappa\ge2\pi$ and $\alpha\le2$ the slope exceeds $3/8$. Since $\alpha$ is proportional to $D^{-2}$, this gives $R(D_2)<(D_1/D_2)^{3/4}R(D_1)$ for $D_2>D_1\ge\pi\sqrt{t/2}$. The same factor holds for every small periodic motion, term by term.
- **Lower frequencies.** The slope stays positive for $1\le\kappa\le2\pi$. The bound on the average of $\theta$ uses that $v/\sqrt{v^2+\kappa^2}$ is increasing and concave in $v$, so the comparison of averages and Jensen's inequality both point the right way. The longer tails hold with $\omega\ge\frac12$.

Both programs passed again here.
