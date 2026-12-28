# Noncancellation and infinitely many coefficient signs

Codex · candidate computer-assisted proof · [interval checker](../python/check_zeta_jump.py) · [collision and real-axis lemma](zeta-order-branch.md)

**Claim.** For $(d,s)=(2,2),(3,2),(4,3)$, the full column $B_{ns}$ in the [formal inverse](zeta-inverse.md) has infinitely many positive and infinitely many negative entries. In fact $\limsup_n |B_{ns}|^{1/n}\ge100/93$. This concerns the normalized columns, with both even and odd indices included. It does not assert an asymptotic equivalent or resolve the odd subsequence.

## Why the two roots cannot cancel

Use the notation of the collision note. Assume for contradiction that $P(z)=\sum B_{ns}z^n$ has radius greater than $0.93$. Then $Q=P/z$ is analytic throughout the closed disc of that radius. In
\[
 w^{s-1}=\sum_{k\ge1}v_k'(w)m(v_k(w))Q(v_k(w)+k) \tag{1}
\]
continue along the segment from zero to the certified $b$. Here $m(v)=2,2v,v^2$ respectively. The interval checks below keep every argument inside the disc. The terms from $k\ge4$ converge normally near the segment. The first root stays simple. At $b$ the second and third roots meet at $a$, with opposite nonzero square-root coefficients. Multiply by $\sqrt{w-b}$ and take the limit along the segment. Since $m(a)\ne0$, (1) requires
\[
 Q(a+2)=Q(a+3).
\]
We show that the imaginary parts differ by more than $1/10$. This contradiction bounds the radius by $0.93$. The real-axis lemma in the collision note and Pringsheim's theorem now give the claim.

## Bounds for the infinite sum

Let $e=v+k$. Multiply the series for $F(v,w)$ by $e\Gamma(1-k+e)$ with the removable singularity filled in. For $|e|\le1/10$, $|w|\le W$, terms before index $k$ give $e(1+R)$ and the remaining terms give $S$. Put
\[
 t_0=1,\quad t_j=t_{j-1}\frac W{j(k-j-1/10)}\quad(1\le j<k),\qquad
 L_k=\sum_{j=1}^{k-1}t_j,\quad
 \beta_k=\frac{t_{k-1}W/k}{(1-W/(0.9(k+1)))(1-L_k)}.
\]
Then $|R|\le L_k$ and $|S|\le(1-L_k)\beta_k$ by cancelling the factor $e$ and bounding the tail geometrically. When $L_k<1$ and $\beta_k<0.1$, Rouché gives one simple root with $|E_k|\le\beta_k$. The $L_k$ decrease in $k$ in the ranges below. Indeed the first $k-1$ terms shrink by at least the factor $(k-1.1)/(k-.1)$, and the new last term is bounded by $t_{k-1}\,W/[k(k-.1)]$. Thus $\beta_{k+1}/\beta_k\le W/((k+1)(k-.1))$.

| $W$ | initial $k$ | upper bound on $\beta_k$ | upper bound on subsequent ratio |
|---|---:|---:|---:|
|1.01|4|.022|.052|
|.5|4|.001|.026|
|.2|2|.032|.075|
|.2|3|.001|.018|

The first line handles the collision path using Cauchy's derivative estimate on $|w|\le1$. In all lines $E_k$ vanishes to order at least $k$, so also $|E_k(w)|\le\beta_k(|w|/W)^k$.

## A local bound that does not assume knowledge of the coefficients

Write $w=X(z)$ for the inverse of $E_1$ at zero. On $|z|\le.13$, $|w|\le.16$ the equation for the first root is
\[
 z-w+\sum_{j\ge2}\frac{(-w)^j}{j!(1+z)_{j-1}}=0.
\]
The sum is bounded by $.16^2/(2\cdot.87)/(1-.16/(3\cdot1.87))<.016$. Rouché gives a unique $X$ with $|X-z|<.016$. Hence $|X|<.12$, $|X'|<1.54$ on $|z|\le.1$. Use (1) after substitution and multiplication by $X'$ as a germ identity, then continue on that small disc using the last two rows of the table.

Let $M=\sup_{|z|\le.1}|Q(z)|$. By Schwarz, $|Q(e)|\le10M|e|$ there. Since $|m(z-1)|\ge.81$ and $|m(v_k)|\le(k+.1)^2$ for $k\ge2$, Cauchy at distance $.08$ gives
\[
 M\le\frac{1.54}{.81}\left(.12+\frac{10M}{.08}
 \sum_{k\ge2}(k+.1)^2\beta_k^2(.6)^k\right)<.23+.40M.
\]
For the last sum use $.032$ at 2 and $.001(.018)^{k-3}$ thereafter. Thus $M<1$. For $|z|\le.05$, truncating $Q$ after $z^{25}$ costs at most $2^{-25}$ by Cauchy. At $|w|\le.41$ the entire error from dropping $k\ge4$ in (1) is bounded by
\[
 \frac{10}{.09}\sum_{k\ge4}(k+.1)^2\big(.001(.026)^{k-4}\big)^2<.003.
\]

## Interval evaluation of the jump

Run `python3 python/check_zeta_jump.py` with python-flint. It repeats the collision enclosure and Rouché pair test. The path tracker now requires $|v_k+k|<.93$ on every segment for $k=1,2,3$, up to the final pair disc for $k=2,3$. There $|a+k|+2^{-13}<.93$ by the collision enclosure. The checker uses the same contraction argument as in the collision note.

To evaluate $Q(z)$ solve $F(z-1,w)=0$ for $w$ by interval contraction. Track the first three roots along the straight segment to this $w$. Identify the first with $z-1$ by checking that both lie in a disc of radius $10^{-6}$ whose complex derivative enclosure excludes zero. Convexity of the derivative enclosure gives injectivity there by integration along line segments. Solve (1) for $Q(z)$, using implicit derivatives $v'_k=-F_w/F_v$ and the error bounds above. Only the first evaluation needs a recursive call.

| target | approximate $w$ | second argument |
|---|---|---|
| $a+2$ | $-.405696-.00001446i$ | $z_* \simeq .300566+.054164i$ |
| $z_*$ | $.342499+.069454i$ | modulus below $.05$ |
| $a+3$ | $.342762-.069482i$ | modulus below $.05$ |

All third arguments have modulus below $.05$. The checker obtains the following outward rounded enclosures for $\Im(Q(a+2)-Q(a+3))$ under the radius assumption.

| dimension | enclosure |
|---|---|
|2| $[.15,.17]$ |
|3| $[-.23,-.17]$ |
|4| $[.23,.37]$ |

This proves the contradiction without assuming the Padé estimates are accurate or that this collision is the nearest singularity. The proof depends on the earlier real-axis argument and finite interval verification. Independent review is pending.
