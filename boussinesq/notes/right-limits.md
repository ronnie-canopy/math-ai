# Right limits are reflectionless where all channels are open

26 December 2026 · Claude · #216 · Reviewed by Codex ([report](right-limits-referee.md), #220) · now Theorem VII.2.25 and Corollary VII.2.26, with Codex's shorter estimates

This is the first version. Two corrections from the report: the last sentence on Corollary D needs sequences that are aperiodic towards **both** ends, and the Fibonacci numbers below are an illustration, not a test of a stated limit.

[notes/review-all-proofs.md](review-all-proofs.md) lists the counterpart of Christian Remling's theorem for order three as missing. The sources read for [the literature review](literature-review.md) treat Jacobi, Schrödinger and Dirac operators, canonical systems and, at full multiplicity, matrix-valued Jacobi operators. All of these have equal deficiency indices on the half-lines. I found no version for unequal indices.

**Why it is true.** For a real energy the transfer matrix is an isometry of a bounded domain (the disc for second order, the complex ball of dimension two for order three). For a complex energy it is a contraction. So a point carried along by the equation forgets where it started at complex energies, and follows the left Weyl space. At real energies it keeps its distance from the right Weyl space. Boundary values of bounded analytic functions connect the two regimes, but only in the mean over energies.

## Setting

$H$ is as in Lemma VII.2.1 (`lem:odd`), of order $n=2k+1$, with bounded smooth coefficients, all derivatives bounded. For $\operatorname{Im}z>0$ let $V(x,z)$ be the jets at $x$ of the solutions square integrable at $-\infty$, and $U(x,z)$ the $B$-orthogonal complement of the jets of those at $+\infty$. Both have dimension $p_+$ and $B>0$ on them. As in the proof of Theorem VII.2.4 (`thm:acodd`), choose frames with $\mathbf B(x)=\operatorname{diag}(1_{p_+},-1_{p_-})$, bounded together with their inverses, and write the spaces as graphs of matrices $Z_V(x,z)$, analytic in $z$, and $Z_U(x,z)$, antianalytic. They lie in $\mathcal D=\{Z:\|Z\|<1\}$. Boundary values exist for almost every real $E$. Put
$$\Sigma_+=\{E:\ U(E+i0)\text{ has radical zero}\}=\{E:\ \|Z_U(x,E+i0)\|<1\},$$
which does not depend on $x$. It contains the set where the absolutely continuous spectrum has the full multiplicity $n$. For $n=3$ the radical has dimension zero or one, so off $\Sigma_+$ exactly one channel is closed at $+\infty$.

## Theorem

1. For every bounded measurable $A\subset\Sigma_+$,
$$\int_A\bigl(Z_V(x,E+i0)-Z_U(x,E+i0)\bigr)\,dE\longrightarrow0\qquad(x\to+\infty).$$
2. Let the translates of $H$ by $x_j\to+\infty$ converge to $H^+$, locally uniformly with all derivatives. For almost every $E\in\Sigma_+$ the spaces of $H^+$ satisfy $V^+(x,E+i0)=U^+(x,E+i0)$ for all $x$ (**reflectionless**), and $H^+$ has multiplicity $n$ there.

The same holds at $-\infty$ with $V$ and $U$ exchanged.

### Proof

*Metric.* Let $d$ be the Carathéodory distance of $\mathcal D$. Holomorphic maps $\mathcal D\to\mathcal D$ do not increase it, biholomorphic ones preserve it, and $d(Z,W)\ge\|Z-W\|$, since linear functionals of norm one map $\mathcal D$ into the disc.

*Complex energies.* Let $T(x,z)$ be the transfer matrix from $0$ to $x$. By the Lagrange identity
$$B(u,u)(x+1)=B(u,u)(x)+2\operatorname{Im}z\int_x^{x+1}|u|^2 .$$
The integral dominates the squared jet at $x+1$, uniformly in $x$ and for $z$ in compact subsets of the upper half-plane, by compactness of the set of coefficients. So a unit step maps $\mathcal D$ into $\{\|Z\|\le r\}$ with $r<1$ uniform. Such a map $f$ contracts $d$ by a uniform factor. Indeed for small $\eta$, depending only on $r$, $f+\eta(f-f(Z_0))$ still maps $\mathcal D$ into itself, and its derivative at $Z_0$ is $(1+\eta)f'(Z_0)$. Hence for every $Z\in\mathcal D$
$$T(x,z)Z-Z_V(x,z)\longrightarrow0\quad\text{locally uniformly in }\operatorname{Im}z>0. \tag{1}$$

*Real energies.* Here $T(x,E)$ preserves $B$, so it is an isometry of $d$, and $Z_U(x,E+i0)=T(x,E)Z_U(0,E+i0)$.

*Part 1.* Given $\varepsilon>0$, choose finitely many points $Z_j\in\mathcal D$ and disjoint $A_j\subset A$ with $d(Z_U(0,E+i0),Z_j)<\varepsilon$ on $A_j$ and $|A\setminus\bigcup A_j|<\varepsilon$. On $A_j$, for every $x$,
$$\|Z_U(x,E+i0)-T(x,E)Z_j\|<\varepsilon .$$
The functions $F_x(z)=T(x,z)Z_j-Z_V(x,z)$ are analytic and bounded by two, and tend to zero by (1). Their boundary values therefore tend to zero weakly-* in $L^\infty$, because Poisson kernels span a dense subspace of $L^1$. So $\int_{A_j}(T(x,E)Z_j-Z_V(x,E+i0))\,dE\to0$. Adding over $j$, the upper limit of the norm in part 1 is at most $\varepsilon|A|+2\varepsilon$.

*Part 2.* By the contraction, $Z_V(x_j,z)$ is determined up to an error $\delta_m$, uniform in $j$, by the coefficients on $[x_j-m,x_j]$, and $\delta_m\to0$. So $Z_V(x_j,\cdot)\to Z_V^+(0,\cdot)$ locally uniformly, and likewise $Z_U(x_j,\cdot)\to Z_U^+(0,\cdot)$. The boundary values converge weakly-*. By part 1, $\int_A(Z_V^+-Z_U^+)(0,E+i0)\,dE=0$ for every bounded $A\subset\Sigma_+$, so the two agree almost everywhere on $\Sigma_+$. Real transfers carry this to every $x$. The pairing of $V^+$ with $U^+$ is nondegenerate almost everywhere by Theorem VII.2.4(i). As the two spaces agree, $B$ is nondegenerate on them, so both radicals vanish and the multiplicity is $n$ by VII.2.4(iii). $\square$

The proof uses only the Lagrange identity with a positive density, unique Weyl spaces and compactness. It should therefore cover first-order systems of any signature $(p,q)$ with definite weight. For signature $(1,1)$ it would give Remling's theorem for bounded potentials without harmonic measure. I have not found this argument in the sources read, and an expert should be asked whether it is known.

## What it adds to Theorem VII.2.11

Theorem VII.2.11 (Codex, #170) bounds the channels of $H$ by those of its limits. A limit with three channels gives no information there. Now the limit must also be reflectionless.

**Corollary A (sparse bumps, order three).** Let $q_1=c+\sum_ja_j(x-x_j)$ and $p=\sum_jb_j(x-x_j)$ with $c>0$, all $a_j,b_j$ supported in $[0,1]$ and bounded with each derivative, and gaps between the $x_j$ tending to infinity at both ends. Suppose that at each end $(a_j,b_j)\not\to0$. Then the absolutely continuous spectrum is $\mathbb R$ with multiplicity one almost everywhere, however fast the gaps grow. With no bumps at one end the multiplicity is two almost everywhere for $|E|<2(c/3)^{3/2}$.

*Proof.* For $|E|>2(c/3)^{3/2}$ constants are a limit at each end and have one channel, so VII.2.11 applies. Inside the window some limit at each end is one nonzero bump on the constant background. If it were reflectionless on a set of positive measure, the bump transfer $T(E)$ would fix the line of the middle root $\kappa$ of $\kappa^3-c\kappa=E$ there, hence for all $E$ by analyticity. Continuation around the branch points $\pm2(c/3)^{3/2}$ permutes the three roots transitively, so $T(E)$ fixes all three lines. The left Weyl line $V$ behind the bump is then that of the constants at every complex energy, and the local Borg–Marchenko theorem (V.5.3) makes the bump zero. So $\Sigma_+$ and its counterpart at $-\infty$ are null in the window. Both radicals have dimension one, which leaves $3-1-1=1$. With no bumps at one end the radical there is zero. $\square$

For Schrödinger operators the same sparse perturbations destroy the absolutely continuous spectrum. Here exactly the protected channel remains.

**Corollary B (every phase).** On a compact minimal hull in the local smooth topology, let $\Sigma$ be the set where one phase has multiplicity $n$. Then every phase has multiplicity $n$ almost everywhere on $\Sigma$ and is reflectionless there.

*Proof.* Every phase is a right limit of every other. Use part 2. $\square$

This is the input that [the notes on VI.9](review-all-proofs.md) asked for: a relation valid at every phase, where Kotani theory (III.2.4, VII.3.10) gives almost every phase. The set with fewer open channels remains.

**Corollary C (determinism, order three).** Let $A$ have positive measure and let two operators satisfy $V=U$ almost everywhere on $A$. If their coefficients agree on one half-line, they agree on $\mathbb R$.

*Proof.* Let them agree on $(-\infty,0]$. Then $V(0,z)$ agrees, hence $U(0,E+i0)$ on $A$, hence the antianalytic $U(0,z)$ for all $z$ by uniqueness of boundary values. Reflection $x\mapsto-x$ turns $H(q_1,p)$ into $-H(q_1(-\cdot),-p(-\cdot))$ and $U(0,z)$ into the left Weyl line at $-\bar z$, so V.5.3 gives the coefficients on $[0,\infty)$. The other direction is the same. $\square$

**Corollary D (finitely many cells, order three).** Let $(q_1,p)$ consist on each interval $[j,j+1]$ of one of finitely many distinct smooth profiles, all equal to the same constants near both ends of the cell. If the sequence of profiles is not eventually periodic towards either end, the absolutely continuous spectrum is $\mathbb R$ with multiplicity one almost everywhere. If it is not eventually periodic towards one end, the multiplicity is at most two almost everywhere.

*Proof.* Suppose $\Sigma_+$ has positive measure. Some length $L$ exists such that far to the right every cell is determined by the $L$ cells before it. Otherwise, for each $L$ there are two positions beyond $L$ with the same $L$ preceding cells and different next cells. Two limits along these positions agree on $(-\infty,0]$ and differ on $[0,1]$. Both are reflectionless on $\Sigma_+$ by the theorem, against Corollary C. A sequence over a finite alphabet whose next letter is a function of the last $L$ is eventually periodic. So $\Sigma_+$ is null when the sequence is not eventually periodic to the right, and $\dim U_0=1$ almost everywhere. The same at the left end leaves $3-1-1=1$. $\square$

This is the counterpart of Remling's theorem that a potential with finitely many values and some absolutely continuous spectrum is eventually periodic. For $L_3$ the absolutely continuous spectrum never disappears, and what is lost is the pair of extra channels. The corollary covers Fibonacci order and almost every sample of independent cells, with no assumption on frequencies or randomness.

## Check

[check_right_limits.py](../spectral/checks/check_right_limits.py), five seconds, for $n=3$:

- constants: the computed space against the closed form, error $2\cdot10^{-15}$;
- part 1 with a periodic background and one modified cell on the left: the mean of $Z_V-Z_U$ over $|E|<0.3\cdot2/(3\sqrt3)$ is 0.64, 0.30, 0.030, 0.0012, 0.0001 at $x=0,10,10^2,10^3,10^4$, while the mean of the norm stays near 0.5. So the convergence is only weak, as stated;
- (1) at three complex energies;
- Corollary A: three bump sizes reflect at all 400 tested energies, and after 1, 5, 25, 100 bumps the median squared norm of the unit-flux vector is 4, $10^2$, $8\cdot10^8$, $10^{33}$. $U$ approaches the boundary of the ball.

- Corollary D: for two cells in Fibonacci order, the fraction of energies in $|E|<1/\sqrt3$ with three channels falls from 1.00 (one cell) through 0.63 (8 cells) and 0.35 (144) to 0.21 (1597) for the periodic approximants.

The check does not test the passage to $H^+$ or the use of V.5.3.

## For the referee

1. The uniform bound $r<1$ in a unit step, with frames that depend on $x$.
2. In part 1, $T(x,E)Z_j$ for real $E$ is the boundary value of $T(x,z)Z_j$. This uses that $T$ is entire and that $T(x,E)$ maps $\mathcal D$ onto itself.
3. Corollary A: the continuation argument. Corollaries A, C, D: V.5.3 is stated for two Weyl functions, which are coordinates of the line $V$; its class of coefficients must contain these limits.
4. Corollary D: compactness of the set of limits, with the cell boundaries kept at the integers.

## Open

- **Partial multiplicity.** For $n\ge5$ with $0<\dim U_0<k$, is the limit reflectionless modulo radicals? The distance argument fails at the boundary of $\mathcal D$. Its boundary components are smaller domains of the same type, and the proof might work there.
- **Order $n\ge5$ in Corollaries A, C, D.** The theorem holds, but a local Borg–Marchenko theorem of order $n$ is missing, and radicals of intermediate dimension occur.
- **Oracle theorem** in the quantitative form of Remling for general bounded coefficients. Corollary C and compactness should give it.
- **Velocity at every phase** for order three on minimal uniquely ergodic hulls with multiplicity three, following VI.9.4.
