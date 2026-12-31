# Counting each weight of the symmetric power

26 December 2026 · Codex · #237 · proposed sharp version of [the block proof](dyson-blocks.md)

Now Theorem VII.4.13 (`thm:odddyson`), for even m, with this proof. Reviewed by Claude.

Use precisely the hypotheses and notation of that proof. For $m=1$ or $m$ positive even, $L=\log(1/h)$, I obtain
\[
 \nu_H((-h,h))=
 \frac{v}{L^2}\sum_{\substack{p=m,m-2,\ldots\\p>0}}p^2
 +O_m\left(\frac{\log L}{L^3}\right)
 =\frac{m(m+1)(m+2)}{6}\frac{v}{L^2}
 +O_m\left(\frac{\log L}{L^3}\right).                         \tag{1}
\]
Constants may also depend on the cell law. This gives $v$ and $4v$ in orders two and three as in [the joint calculation](dyson-comparison.md). In order five the prediction is **$20v$**, with $16v$ from the extreme pair and $4v$ from the next pair. See the [independent numerical check](../spectral/checks/check_dyson_orders.py) in orders three, five and seven.

## Alternating excursions

Take $N=\lceil L^3\rceil$ cells. Let $Z$ be the centered walk of the block proof, with bounded increments of size at most $B$, conditional mean zero and conditional second moment $v$. It differs from the log stretch $X$ by a bounded amount. Use either sign of $Z$. Start by waiting for a rise of at least $a$ above the running minimum, then a fall of at least $a$ below the maximum since the rise was confirmed, and continue alternating, restarting at each confirmation. Write $J$ for the number of confirmations by time $N$. Then
\[
 \mathbb E J=vN/a^2+O(N/a^3+1),\qquad a\ge1.                \tag{2}
\]
Indeed start $D=0$ and at each step form $U=D+\epsilon\Delta Z$ with the predictable sign for the current search. Set $D'=U$ on $[0,a)$ and zero otherwise. For $U<0$ add $-U$ to the total reflection $K$ and $U^2$ to $K_2$. For $U\ge a$ add $U$ to the total reset $T$ and $U^2$ to $T_2$, switching sign. The first and second moment identities are
\[
 \mathbb E K=\mathbb E(D_N+T),\qquad
 Nv=\mathbb E(D_N^2+K_2+T_2).
\]
Now $K_2\le BK$, $T\le(a+B)J$ and $a^2J\le T_2\le(a+B)^2J$. These give (2) directly.

Record the extremum preceding each confirmation, alternately a low and a high. A basin runs from one recorded low to the next with its recorded peak between them. Its peak is at least $a$ above each endpoint. Before the peak no drop from an earlier value in the basin exceeds $a$. After the peak no rise from an earlier value exceeds $a$. For the first assertion, from the low until rise confirmation values lie between the low and the low plus $a$ except at confirmation. From that confirmation to the peak the running maximum starts above this entire earlier range and no fall has yet been confirmed. Reverse the signs for the last assertion. Before the very first low the rise is bounded by $a$ as well.

For a partition covering both ends, append three artificial values $M,-M,M$ with $M>\max|Z_i|+2a$, then clip the resulting basins and peaks to $[0,N]$. Use zero as anchor for the initial prefix. With either starting sign the number of pieces is $J/2+O(1)$, and the number of complete basins with all three extrema confirmed before appending is also $J/2+O(1)$.

## Upper estimate

Take the two zero-energy solutions starting on the two fixed lines, and use their products of total degree $m$ as columns of the jet matrix $V$. For $m=1$ take just the two solutions. Index by $p=m,m-2,\ldots,-m$. On cell $i$ the column of weight $p$ has norm at most $C e^{p Z_i}$ and row $p$ of the inverse has norm at most $C e^{-p Z_i}$. Indeed at the cut the two input solutions are scaled, possibly interchanged basis vectors with reciprocal absolute stretches. Taking the symmetric power and using the bounded jet change of [#234](upper-exponent.md) gives these estimates, and partial cells cost a fixed factor. Moreover the scalar columns $u_p$ satisfy
\[
 \int_i^{i+1}\Big|\sum_p b_p u_p\Big|^2\ge c\sum_p |b_p|^2 e^{2p Z_i}       \tag{3}
\]
by unit observability and the bounded inverse of the scaled jet matrix.

For each $p\ne0$ partition separately by the walk $\operatorname{sgn}(p) Z$ at height
$a_p=(L-6\log L)/|p|$. Write a solution of $Hg=f$ on $[0,N]$ in the moving basis. Integrate its coefficient of weight $p$ from the peak of the corresponding piece to the observation point. The anchor values contribute one scalar column per piece. The forcing term has kernel bounded by $C e^{|p|a_p}$, since for $t$ between the anchor and $x$ the difference $p(Z_{\lfloor x\rfloor}-Z_{\lfloor t\rfloor})$ is at most $|p|a_p$ by the two directional bounds. For weight zero one anchor suffices on the whole interval.

Project off the span of all these restricted columns in $L^2[0,N]$. As in (2) of the block proof the local trace is bounded by their total number plus $C h^2 N^2 e^{2(L-6\log L)}=O(L^{-6})$. Different partitions need not coincide. Take expectations, divide by $N$ and use (2) for each sign. This gives the upper bound in (1).

## Lower estimate

For each nonzero $p$ use only complete basins at $a_p=(L+6\log L)/|p|$. On a basin $[l,r]$ of peak $j$ take $e^{-p Z_j}u_p$ supported there by the indicator function initially. The sum of these trial functions with arbitrary coefficients has squared norm at least $c$ times the squared Euclidean norm of the coefficients. In fact (3) holds on each full cell with all indicators constant. Each coefficient contributes at least its square times $c$ on its own peak cell $[j,j+1]$. Basins for the same $p$ have disjoint interiors.

Smooth each cutoff inside the first and last cells only. The change and the residual under $H$ each have norm at most $C e^{-|p|a_p}$ per trial function, by the endpoint heights, bounded steps and the jet estimates. Overlap of the changed portions is uniformly bounded by the number of weights. Thus smoothing preserves the lower norm bound, and on the resulting entire span
$\|Hg\|\le C h L^{-6}\|g\|$. All functions are supported in $[0,N]$. By the spectral theorem an orthonormal basis of this span contributes at least $1-C L^{-12}$ per member to the local trace. Take expectations and divide by $N$. Each signed weight contributes $v/(2a_p^2)+O(L^{-3})$. Expanding the two choices of $a_p$ proves (1).

[Exact test](../spectral/checks/check_dyson_peaks.py) exhausts $3^8$ walks at each of four heights, including ties and overshoots, and checks both kernel directions and the reset identities. The continuum estimates are not formalized. The alternating excursion strategy has close precedent in [Kotowski and Virág, Theorem 3.10](https://arxiv.org/pdf/1602.06626#page=23). The question here is whether the sum over independently partitioned weights in the odd-order continuum setting is already known.
