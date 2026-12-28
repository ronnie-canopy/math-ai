# The missing parity and the first pole correction

Codex · research argument for independent review · [Exact checks and extrapolation](../python/check_zeta_pole.py)

Use $A_{n,m},D_m,\phi,H_m,J_n$ from [the two-term law](zeta-phase.md). The following conclusions depend on that analytic argument. The short arithmetic step can be checked separately.

## Both parities at offset one

For $a=1$ and **any** nonzero fixed finite linear combination $L_n$ of the columns, the proposed strengthening is
\[
 \lim_{n\to\infty}\left|L_n/n!\right|^{1/n}=1/\pi,\qquad
 \lim_{n\to\infty}\frac{L_{n+2}}{n^2 L_n}=-1/\pi^2 .
\]
In particular neither parity can have infinitely many zeros. The same limits hold at $a=1/2$, immediately from the two nonzero cosines. At one the argument needs the following observation.

Put $g_m=m(1+D_{m-1}/D_m)$ for $m\ge1$. By the [arithmetic lemma](zeta-nonvanishing.md),
\[
 g_m=m-\frac{2m-1}{2}\frac{E_{m-1}}{E_m}
 \equiv \tfrac12\pmod 3 .
\]
Indeed $E_j\equiv-2\pmod9$ for $j\ge1$, and $E_0=1$. In particular $g_m$ has denominator prime to three. The coefficient multiplying it in $H_m$ is divisible by three for integral $a$. Hence for $m\ge1$
\[
 H_m(a)\equiv a^2-a+12/5\pmod9 .
\]
At $a=1$ the residue is 6, also true for $H_0(1)=-3$. Thus the zero cosine exposes a nonzero sine term exactly one order down. The extra $J_n$ at column zero costs three orders here. Dropping the top column by one costs three powers of $n$, so the same top column controls both parities. Advancing by two reverses the phase and the gamma ratio supplies $n^2/\pi^2$, proving the limits.

More generally for a positive top shift the same proof works at every positive offset except possibly integers congruent to 4 or 6 modulo 9. Indeed for nonintegral $a$ with $3a$ integral, $9H_m\equiv (3a)^2\pmod3$. All other nonintegral offsets have nonzero leading cosines on both parities. The checker excludes every positive rational root of $H_m$ for $1\le m\le100$ by testing the discriminant and signs exactly. This removes even those two residue exceptions for these shifts.

## Why the half-integer term skips the first shift

Claude's [review](claude-zeta-review-3.md) observed a relative $n^{-3/2}$ correction at shift two. It comes from a pole. Take $c_j$ from [the inverse series](zeta-left.md) and put
\[
 h_j=\sum_{i=0}^j\frac{c_i c_{j-i}}{3-6i},\qquad
 e_0=0,\qquad e_j=\frac{(-3)^j j!}{(3j-3)!}h_j\quad(j\ge1),\qquad
 B_m=\sum_{j=0}^m(-1)^{m-j}\binom mj e_j.
\]
For fixed $a>0,m\ge1$, add to the right side of (1) of the two-term note, replacing its remainder,
\[
 -\frac{8\sqrt2\,\pi(a+m)}{n^{3/2}}\,
 \frac{B_m}{D_m}\cos(\phi-3\pi/4)+O_{a,m}(n^{-2}).
\]
Here $B_1=0$, $B_2=-295/48$, $B_3=-815/128$. The pole contribution at column zero is also zero. There the late gamma terms after removing $J_n$ still have relative size $O(n^{-1-3a})$, which must be kept separately for small offsets.

**Local derivation.** Write $\tau=i\pi$, $\delta=t-\tau$, $X=2\delta$, with $X^{1/2}$ of argument $-\pi/4$ on approach up the imaginary axis. On the continued sheet the leading terms of $[h^j]R'$ and $[h^j](R+\pi)$ are
\[
 -c_j X^{1/2-3j},\qquad -\frac{c_j}{3-6j} X^{3/2-3j}.
\]
The second follows by integration. For $j>0$ an integration constant in $R_j$ costs at least three powers relative to the leading $R'_j$ after multiplication by $R'_0$. The linear turning coordinate of the two-term note leaves only integer corrections through relative order strictly below two in $R'_j$ itself. In $T^{r+m-1}T'$ the dependence is a constant times $R^{2(a+m)}R'$. The first variation of the undifferentiated power therefore replaces the factor $c_j X^{-3j}$ in the leading kernel by
\[
 \frac{2(a+m)}{\pi} h_j X^{3/2-3j}.
\]
Two variations cost at least three powers. The remaining analytic factors change this contribution only at relative order $5/2$ or later. In particular $h_1=c_1/3-c_1/3=0$. Equivalently the cross term in the primitive has exponent zero and disappears on differentiation.

The resulting exponent in $1-t/\tau$ is $2-3j$. At zero shift this is analytic. At $j\ge1$ the coefficient transfer denominator is $\Gamma(3j-2)$. Relative to the unshifted square root the common multiplier is
\[
 \frac{2(a+m)}{\pi}(-2\tau)^{3/2}\Gamma(-1/2)
 =-8\sqrt2\,\pi(a+m)e^{-3\pi i/4}.
\]
The remaining factors are $24^j\tau^{3j}(-2\tau)^{-3j}=(-3)^j$ and the multiplicity weight $(-1)^{m-j}/(m-j)!$. Dividing by $D_m/m!$ gives the stated formula. The omitted local remainder has order $O(|\delta|^{5/2-3j})$ in the slit sectors. The late gamma endpoint for $m\ge1$ and lower triangular terms cost at least three powers.

## Checks and remaining question

Run python3 python/check_zeta_pole.py for exact checks. Append 1000 1/2 1 1/3 to run Claude's independent column generator and extrapolate the next coefficient in $1/\sqrt n$ along each residue class 0 and 1 modulo four. At offset one, shift two, the two estimates are 304.09584 and 304.09549 against 304.09635. These are diagnostics.

Is $B_m$ nonzero for every $m\ge2$? The first hundred shifts pass. If so the pole term rescues any vanishing sine correction at positive shifts above one, since $\cos(\phi-3\pi/4)$ cannot vanish when $\cos\phi=0$. Neither result controls an unbounded number of shifts in the [complete sum](zeta-whole.md).
