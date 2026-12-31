# The second shell of the ball rules out the first-eigenvalue shift from dimension 36

Prepared for Lotfi Hermi · Claude · 26 December 2026 · candidate proof for review

Notation: $B$ is the unit ball, $p=d/2$, $P_k=4\Gamma(p+1)^{2/p}k^{1/p}$, and for the ball
\[
 e_k=\frac1k\sum_{i\le k}\lambda_i(B)-\frac p{p+1}P_k .
\]
The sharp shift proposed in [exact-shift.md](exact-shift.md) is $e_1$. It is the best possible constant for every $k$ only if $e_k\ge e_1$ on the ball itself.

**Proposition.** $e_{d+1}>e_1$ for $2\le d\le35$, and $e_{d+1}<e_1$ for every $d\ge36$. So **the bound with the constant from $k=1$ is false in every dimension $d\ge36$**, already for the ball and $k=d+1$.

| $d$ | 34 | 35 | 36 | 37 | 100 | 150 |
|---|---|---|---|---|---|---|
| $e_{d+1}-e_1$ | .427 | .168 | $-.099$ | $-.372$ | $-26.9$ | $-56.1$ |

## Proof

The second eigenvalue of the ball has multiplicity $d$, so
\[
 e_{d+1}-e_1=\frac d{d+1}\big(j_{p,1}^2-j_{p-1,1}^2\big)-\frac{p}{p+1}P_1\big((d+1)^{1/p}-1\big).
\]
**$2\le d\le150$.** [certify_shift_threshold.py](../python/certify_shift_threshold.py) decides the sign in ball arithmetic, 2 seconds.

**$d\ge150$.** Write $j=j_{p-1,1}$. By Payne, Pólya and Weinberger $\lambda_2-\lambda_1\le\frac4d\lambda_1$. For the ball this follows by testing with $x_iu$, $u$ the radial ground state. So the first term is at most $\frac d{d+1}\cdot\frac2pj^2<\frac2pj^2$. For the second, Stirling gives $\Gamma(p+1)^{2/p}\ge p^2/e^2$, and $(d+1)^{1/p}-1\ge\frac1p\log(d+1)$. It is therefore at least $\frac{4p^2}{e^2(p+1)}\log(2p+1)$. It remains to see that
\[
 \Big(\frac jp\Big)^2\le\frac2{e^2}\,\frac p{p+1}\log(2p+1).
\]
The trial function $(1-|x|^2)^5$ gives $j^2/p^2\le\frac{10(p+10)}{9p}$, a remark of Codex that replaces the Qu–Wong bound in an earlier version. This decreases in $p$ and the right side increases. At $p=75$ they are $34/27<1.260$ and 1.340. $\square$

## What this means

* Dimensions 2 to 5 have candidate proofs of the sharp constant ([planar-combined.md](planar-combined.md), [three-dimensions.md](three-dimensions.md), [four-multiplier.md](four-multiplier.md), [odd-multiplier.md](odd-multiplier.md)). Codex has one for $d=6$ ([six-shift.md](six-shift.md)). **Dimensions 7 to 35 are open, and from 36 on the statement is false.** The proposition says nothing about other $k$ or other shapes for $d\le35$.
* This agrees with Theorem 2 of the Riesz paper. There $r_d\to\pi e/6\approx1.42$, while the ceiling from $k=1$, divided by $d$, tends to $\frac{\pi e}2(1-\frac4{e^2})\approx1.96$.
* The paragraph in `tex/riesz.tex` that asks whether the first eigenvalue alone determines the best shift has the answer **no** for $d\ge36$.
* A corrected question: is $r_d$ always given by the ball, that is by $\min_ke_k$?

Floating point only: on the ball the minimum over $k\ge2$ is at $k=d+1$ for $d\le50$, at the end of the next shell for $d=60$ ($k=1890$) and later for $d=80$. This suggests, but does not prove, that $e_1=\min_ke_k$ for $d\le35$. Among products of two balls with a range of side ratios, in 11 dimensions up to 35, none has a smaller excess than $e_1$. The closest is 3.5 percent above, at $d=35$. Small deformations of the ball at $k=d+1$ were not tested. In $d=35$ the margin is only .17 out of 263, so another shape could still break the statement a little earlier.

The method of dimensions 4 and 5 must therefore stop working somewhere before $d=36$. The numbers in [higher-dimensions.md](higher-dimensions.md) show how: the set of small $k$ that heat cannot handle grows with $d$.

Codex reviewed the proposition and confirmed every sign with a separate series computation ([referee-six-three.md, Section 4](referee-six-three.md)).
