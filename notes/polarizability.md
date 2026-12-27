# One inequality from the eigenvalue ratio to the polarizability

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

[Tests](../python/check_polarizability.py) · [Shaken domains](large-shakes.md) · [Slow shakes](moving-traps.md)

## The question

Put a quantum particle in a box and switch on a weak electric field. The ground state energy drops by an amount quadratic in the field. The coefficient is the polarizability. Which shape is hardest to polarize? At fixed ground state energy the answer is the ball. The same proof gives a one-parameter family of inequalities. One end of the family is the sharp Ashbaugh–Benguria bound on λ₂/λ₁.

## Statement

Let $\Omega\subset\mathbb R^d$ be a bounded domain, $H=-\Delta$ with Dirichlet conditions, eigenvalues $\lambda_1<\lambda_2\le\dots$, unit eigenfunctions $\psi_m$, $\psi=\psi_1>0$, and $\Delta_m=\lambda_m-\lambda_1$. Define

$$F_\Omega(s)=\sum_{i=1}^d\sum_{m\ge2}\frac{|\langle\psi_m,x_i\psi\rangle|^2}{\Delta_m+s},\qquad s>-(\lambda_2-\lambda_1).$$

Set $F_\Omega(s)=+\infty$ for $s\le-(\lambda_2-\lambda_1)$. Let $B$ be the ball with $\lambda_1(B)=\lambda_1(\Omega)=\lambda$ and let $G=\lambda_2(B)-\lambda_1(B)$.

**Theorem 1.** $F_\Omega(s)\ge F_B(s)$ for every $s>-G$. Equality at one such $s$ holds only for the ball, up to a set of capacity zero.

| s | What it says |
|---|---|
| s → −G | $F_B(s)\to\infty$, so $\lambda_2(\Omega)\le\lambda_2(B)$. This is the sharp Ashbaugh–Benguria theorem. |
| s = 0 | The polarizability $P=F(0)$ is least for the ball. |
| s → ∞ | The spread $\int\lvert x-\bar x\rvert^2\psi^2$ is least for the ball. This follows directly from Chiti's theorem. |

The first line needs an argument. If $\lambda_2(\Omega)>\lambda_2(B)$ then $F_\Omega$ would stay bounded as $s\downarrow-G$, while $F_B$ does not. This contradicts the theorem.

## Proof

**1. A lower bound by trial functions.** Fix $s>-G$. If $s\le-(\lambda_2-\lambda_1)$ there is nothing to prove. Otherwise $H-\lambda+s$ is positive on the complement of ψ. Hence for real φᵢ in $H^1_0$ orthogonal to ψ

$$F_\Omega(s)\ge\sum_i\Big(2\langle x_i\psi,\varphi_i\rangle-\langle\varphi_i,(H-\lambda+s)\varphi_i\rangle\Big).$$

Take $\varphi_i=g(r)\frac{x_i}{r}\psi$ with $g\ge0$ bounded, Lipschitz and $g(0)=0$. Use the usual Weinberger–Brouwer choice of origin to make every φᵢ orthogonal to ψ. Since $\langle Q\psi,(H-\lambda)Q\psi\rangle=\int|\nabla Q|^2\psi^2$, the sum is

$$\int_\Omega\Phi(r)\psi^2,\qquad \Phi=2rg-g'^2-\frac{(d-1)g^2}{r^2}-sg^2 .\tag{1}$$

**2. The choice of g.** Let $z$ be the radial ground state of $B$, with radius $R$. Let $g\,\frac{x_i}{r}z$ solve $(H_B-\lambda+s)f=x_iz$. This is solvable because $s>-G$. On the ball (1) is then an equality. In terms of $q=-z'/z$,

$$g''+\Big(\frac{d-1}r-2q\Big)g'-\Big(\frac{d-1}{r^2}+s\Big)g=-r,\qquad g'(R)=0 .$$

Extend $g$ by the constant $g(R)$ for $r>R$.

**3. Φ increases.** Put $g=rk$, $p=g'$, $q=rm$ and

$$V=2mp+sk-1=k''+\frac{d+1}rk' .$$

By the product formula for Bessel functions $m(r)=2\sum_j(\rho_j^2-r^2)^{-1}$, where $\rho_j$ are the zeros of $z$. So $m$, $m'$ and $m''$ are nonnegative, $m(0)=\lambda/d$ and $q'\ge\lambda/d$. The Payne–Pólya–Weinberger bound for the ball gives $s>-G\ge-4\lambda/d$. Four signs follow.

- *k > 0.* The function $x_ikz$ solves a Dirichlet problem on a half ball. Its lowest eigenvalue there is $\lambda_2(B)>\lambda-s$, and the source is positive.
- *k′ ≤ 0.* Differentiating the equation for $k$ gives
 $$-k'''-\Big(\frac{d+1}r-2q\Big)k''+\Big(\frac{d+1}{r^2}+2q'+2m+s\Big)k'=-2m'k\le0 .$$
 The last coefficient is positive, so $k'$ has no positive interior maximum. Also $k'(0)=0$ and $k'(R)=-k(R)/R<0$.
- *p ≥ 0.* We have $(r^{d-1}z^2p)'=r^dz^2\big[(\frac{d-1}{r^2}+s)k-1\big]$. The bracket changes sign at most once, from plus to minus, since $k$ decreases. The flux $r^{d-1}z^2p$ is nonnegative at 0 and zero at $R$.
- *V ≤ 0.* At the origin $V=(d+2)k''(0)\le0$. At the wall the equation gives $V(R)=-\frac13(1-sk)-\frac23\frac{(d-1)k}{R^2}\le0$. In between one computes
 $$V''+\frac{d+1}rV'-2qV'=(2m+s+4q')V+2p\Big(m''+\frac{(3-d)m'}r\Big)+\frac{4(d-1)km'}r .\tag{2}$$
 As $k'\le0$ we have $p\le k$. The last two terms are therefore at least $2pm''+(2d+2)pm'/r\ge0$. Also $2m+s+4q'\ge6\lambda/d+s>0$. At a positive interior maximum the left side of (2) would be at most zero and the right side positive. This is impossible.

Finally, on $(0,R)$

$$\tfrac12\Phi'=g+2rp\,(1-sk-mp)+(d-1)r\,k'^2,\qquad 1-sk-mp=mp-V\ge0 .\tag{3}$$

So $\Phi'\ge g>0$. Beyond $R$ we have $\Phi=2rg-(d-1)g^2/r^2-sg^2$ with $g$ constant, which also increases.

**4. Chiti's comparison.** Let ψ* be the decreasing rearrangement of ψ. As Φ increases, $\int_\Omega\Phi\psi^2\ge\int\Phi(\psi^*)^2$. By [Chiti's theorem](https://arxiv.org/pdf/math/0008088#page=25) ψ* and $z$, with equal $L^2$ norms, cross once. The function ψ* is smaller near the center and larger outside. Hence $\int\Phi(\psi^*)^2\ge\int_B\Phi z^2=F_B(s)$. Equality forces $\psi^*=z$, so $|\Omega|=|B|$ and the Faber–Krahn equality case applies. $\square$

**Only one function has to be monotone.** Ashbaugh and Benguria need $g$ increasing and $g'^2+(d-1)g^2/r^2$ decreasing. Here (3) handles the single combination Φ by a maximum principle. No separate study of Bessel quotients is used beyond the signs of $m'$ and $m''$. The centering and Chiti steps are theirs.

## Consequences

**Field shift.** For the energy of $-\Delta+E\cdot x$, the second order drop averaged over directions of $E$ is $|E|^2P/d$. At given λ₁ it is least for the ball. In the plane $\lambda_1^2P\ge0.815265$.

**A bound on λ₂ from any s.** The sum rule $\sum_{i,m}\Delta_m|\langle\psi_m,x_i\psi\rangle|^2=d$ gives $F_\Omega(s)\le d/(\Delta_2(\Delta_2+s))$. So each value of $F_B(s)$ bounds the gap. Polarizability alone gives $\lambda_2/\lambda_1\le2.566$ in the plane, against the sharp 2.539. In dimension 10 it gives 1.3399 against 1.3361.

**Shaken domains.** By the response formula in [moving-traps.md](moving-traps.md), a slow small shake of frequency ν saves the fraction $\nu^2P/d$ of the free cost, to leading order and averaged over directions. At fixed λ₁ the ball saves least, so it is the most expensive shape to shake slowly. This fails at higher frequencies. At ν = 3.8λ₁ a 5:1 rectangle saves only 0.964 times as much as the disk.

**A particle that never leaves.** Condition Brownian motion to stay in Ω forever. This is a stationary process with density ψ², and $F_\Omega(s)$ is the Laplace transform of its position autocovariance $c_\Omega(t)=\sum_{i,m}|\langle\psi_m,x_i\psi\rangle|^2e^{-\Delta_mt}$. Theorem 1 says that this transform is least for the ball.

**Conjecture.** $c_\Omega(t)\ge c_B(t)$ for every $t\ge0$. This is stronger than Theorem 1 for $s\ge0$. It holds at both ends of the time axis. It also holds in tests on rectangles with side ratios 1, 1.05, 1.3, 2 and 5. A stronger form, and a proof except for nearly round domains, are in [reflected-diffusion.md](reflected-diffusion.md).

**Not at fixed area.** The square has a smaller $P$ than the disk of the same area, 0.00219 against 0.00247. Thin spikes use up area while hardly changing ψ, so $P$ can be made as small as one likes. The fixed quantity must be λ₁.

## Tests

The identities (2) and (3) are checked by computer algebra. All the signs in step 3 hold numerically for d = 1, 2, 3, 4, 6, 10, 30 and nine values of $s$ from −0.999G to 1000λ₁. The table shows $\lambda_1^2F(s)$ on a 160-point grid.

| Shape | s = −1.385λ₁ | s = 0 | s = 10λ₁ |
|---|---|---|---|
| Disk (exact) | 8.144 | 0.8153 | 0.1090 |
| Disk with four thin spikes | 8.240 | 0.8167 | 0.1091 |
| Square | 11.14 | 0.8552 | 0.1119 |
| Equilateral triangle | ∞ | 1.016 | 0.1215 |
| Half disk | ∞ | 1.715 | 0.1486 |
| L shape | ∞ | 2.828 | 0.1882 |

These are floating point checks and do not certify the proof.

## Prior work

- [Ashbaugh and Benguria's hemisphere paper](https://arxiv.org/pdf/math/0008088) sets out the method that this proof follows, including Chiti's comparison on pp. 25–28.
- [Li, Tang and Zhang](https://arxiv.org/pdf/2607.01135) proved the Ashbaugh–Benguria reciprocal-gap conjecture in July 2026 (Theorem 1.2, p. 2). They bound $\sum_{i\le d}\lambda_1/\Delta_{i+1}$ below by its value for the ball. That sum has $d$ terms and no matrix elements. Neither result seems to imply the other. Both contain the sharp ratio.
- Two short searches found no isoperimetric statement about polarizability or the Stark shift. Priority open.

## Questions for a referee

1. Is the argument for $V\le0$ complete at the wall, where $q$ is singular? *Answered.* Codex gives a regular formula for $V(R)$ in the heat draft, p. 56, and a closed form for $P(B)$. In the plane it is $\lambda_1^2P=(j_{0,1}^2+4)/12$.
2. Is a proof of the Ashbaugh–Benguria ratio through a single monotone function already known?
3. Is there a proof of the conjecture for $c_\Omega(t)$? The trial function method gives only its Laplace transform.
4. Does the method carry over to domains in a hemisphere, where the comparison step is already available?
