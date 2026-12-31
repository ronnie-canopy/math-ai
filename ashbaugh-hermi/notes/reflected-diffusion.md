# Diffusion in a closed pore and a conjecture about memory

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

[Tests](../python/check_reflected_diffusion.py) · [The absorbing case](polarizability.md)

## Two walls, one question

A particle diffuses in a domain Ω. How long does it remember where it started? Let $c_\Omega(t)$ be the covariance of its positions at times 0 and $t$, summed over the $d$ coordinates, in the stationary state.

| | Walls | Stationary density | Held fixed |
|---|---|---|---|
| D | Absorbing, conditioned to survive | $\psi_1^2$ | $\lambda_1$ |
| N | Reflecting | $1/\lvert\Omega\rvert$ | Volume |

In both cases, with $\Delta_m$ the gaps above the ground state $\psi$,

$$c_\Omega(t)=\sum_{i,m}W_{im}e^{-\Delta_mt},\quad W_{im}=|\langle\psi_m,x_i\psi\rangle|^2,\quad F_\Omega(s)=\int_0^\infty e^{-st}c_\Omega(t)\,dt=\sum_{i,m}\frac{W_{im}}{\Delta_m+s}.$$

Case D is treated in [polarizability.md](polarizability.md): $F_\Omega\ge F_B$ for $s>-G$, where $B$ is the comparison ball and $G$ its first gap. Here is case N. It is simpler and needs no Bessel functions.

## Theorem 1. Reflecting walls

Let Ω be a bounded Lipschitz domain, $B$ the ball of the same volume and $\mu_1$ the first nonzero Neumann eigenvalue. Set $F_\Omega(s)=\infty$ for $s\le-\mu_1(\Omega)$. Then $F_\Omega(s)\ge F_B(s)$ for every $s>-\mu_1(B)$. If $F_\Omega(s)$ is finite, equality holds only for the ball up to a null set.

| s | What it says |
|---|---|
| s → −μ₁(B) | $\mu_1(\Omega)\le\mu_1(B)$, the Szegő–Weinberger theorem |
| s = 0 | Diffusion in a magnetic field gradient dephases least in a ball (below) |
| s → ∞ | The moment of inertia is least for the ball |

*Proof.* Let $f_i=g(r)x_i/r$ solve $(-\Delta+s)f_i=x_i$ in $B$ with Neumann conditions. Put $g=rk$ and $p=g'$, and extend $g$ by a constant outside $B$. Write $R$ for the radius of $B$. The equation is

$$(r^{d+1}k')'=r^{d+1}(sk-1),\qquad p(R)=0 .$$

1. $k>0$. On a half ball $f_i$ solves a problem with positive source, zero data on the flat side and lowest eigenvalue $\mu_1(B)>-s$.
2. $sk\le1$. This is clear for $s\le0$. For $s>0$ the function $v=sk-1$ satisfies $v''+\frac{d+1}rv'=sv$. So $v$ has no positive maximum at the center or inside. At the wall $v'(R)=-sk(R)/R<0$ rules one out too.
3. $k'\le0$, by integrating the equation from 0.
4. $p\ge0$. We have $(r^{d-1}p)'=r^d\big[(\frac{d-1}{r^2}+s)k-1\big]$. The bracket changes sign at most once, from plus to minus. The flux is nonnegative at 0 and zero at $R$.
5. Put $\Phi=2rg-g'^2-(d-1)g^2/r^2-sg^2$. Inside $B$
 $$\tfrac12\Phi'=g+2rp(1-sk)+(d-1)r\,k'^2>0 ,$$
 and outside $\Phi'=2g+2(d-1)g^2/r^3>0$.

Choose the origin by Weinberger's argument, so that the functions $f_i$ have mean zero on Ω. If $s>-\mu_1(\Omega)$ they are admissible in the variational formula for $F_\Omega(s)$. This gives

$$F_\Omega(s)\ge\frac1{|\Omega|}\int_\Omega\Phi\ge\frac1{|B|}\int_B\Phi=F_B(s).$$

The second step holds because Φ increases with $r$ and the volumes agree. $\square$

## The bridge to magnetic resonance

Spins in a closed pore precess at a rate proportional to their position along a field gradient. Diffusion averages the phases. In the motional narrowing regime the signal decays at a rate proportional to $(\text{gradient})^2/D$ times $\frac1{|\Omega|}\langle x,(-\Delta_N)^{-1}x\rangle$, with $x$ measured from the center of mass. Averaged over gradient directions this is $F_\Omega(0)/d$. For a ball of radius $R$, $k=\frac{3R^2-r^2}{2(d+2)}$ and

$$\frac{F_B(0)}d=\frac{d+5}{(d+2)^2(d+4)}\,R^4 .$$

For $d=2,3$ this is 7/96 and 8/175 times $R^4$. For $d=1$ and width $L=2R$ it is $L^4/120$. These are the three constants quoted by [Grebenkov, p. 27](https://pmc.polytechnique.fr/pagesperso/dg/publi/dMRI.pdf#page=27). Theorem 1 says that among pores of a given volume the spherical one gives the slowest averaged decay. The average matters. A pore flattened along one gradient direction decays more slowly in that direction.

## The time conjecture

The [earlier note](polarizability.md) conjectured $c_\Omega(t)\ge c_B(t)$ for all $t\ge0$. The tests support more.

**Conjecture.** In both cases $c_\Omega(t)/c_B(t)$ is nondecreasing in $t$. Equivalently the rate of forgetting $\Lambda_\Omega(t)=-c_\Omega'(t)/c_\Omega(t)$ is largest for the ball at every time.

At $t=0$ this is the bound on the spread. As $t\to\infty$ it is the Szegő–Weinberger or Ashbaugh–Benguria bound. The last statement needs care. The long time rate is the smallest gap with nonzero weight, and symmetry can hide the first gap (Codex, [covariance-review.md](covariance-review.md)). In that case the conjecture says more than the classical bound. So the conjecture would connect two known theorems through time. Theorem 1 connects them through $s$.

**Theorem 2.** The conjecture holds for every Ω with $c_\Omega(0)\ge d/G$. Here $G=\mu_1(B)$ in case N and $\lambda_2(B)-\lambda_1(B)$ in case D.

*Proof.* The rate $\Lambda_\Omega(t)$ is the mean of $\Delta_m$ with weights $W_{im}e^{-\Delta_mt}$, so it decreases in $t$. The sum rule $\sum_m\Delta_mW_{im}=1$ gives $\Lambda_\Omega(0)=d/c_\Omega(0)\le G$. The rate of the ball is a mean of gaps that are at least $G$. $\square$

In the plane the condition is that the spread $c_\Omega(0)$ exceeds that of the disk by 18% in case N, or by 3.1% in case D. So only nearly round domains, in this sense, are left. The square is among them in both cases.

**Near the disk.** For the images of the disk under $z+\varepsilon z^k$ the ratio is $1+\varepsilon^2h_k(t)+\dots$. The computed $h_k$ increases in $t$ for every $k$ from 3 to 9 in both cases. The two sizes ε = 0.01 and 0.05 give similar values. For $k=2$ the image is a disk to this order and $h_2=0$.

## What fails

A field gradient that oscillates at frequency ν measures $\sum W\Delta/(\Delta^2+\nu^2)$. This is not least for the ball at every ν. The lowest ratio to the disk found in the tests is 0.98 for the square and 0.73 for a 5:1 rectangle in case N. So a proof must use the exponential weight and not only the size of the gaps.

## Tests

All shapes are planar. The columns give ratios to the disk.

| Shape | N: F(0) | N: c(0) | D: F(0) | D: c(0) |
|---|---|---|---|---|
| Square | 1.128 | 1.047 | 1.049 | 1.023 |
| Equilateral triangle | 1.70 | 1.21 | 1.25 | 1.10 |
| Half disk | 2.20 | 1.28 | 2.06 | 1.30 |
| L shape | 2.40 | 1.28 | 3.34 | 1.60 |
| Annulus | 1.33 | 1.08 | 23.9 | 4.06 |

The ratio $c_\Omega/c_B$ increased between all 60 sampled times in all 44 cases, including a dumbbell and mixed perturbations. The signs in Theorem 1 were checked for d = 1, 2, 3, 6, 20. The irregular shapes use a 50-point grid, so their values are approximate. These tests do not certify the proofs.

## Prior work

- Weinberger's 1956 proof is the limit $s\to-\mu_1(B)$ of this one. The choice of origin and the constant extension are his.
- He, Li and Tang ([arXiv 2606.08271](https://arxiv.org/abs/2606.08271)) proved the sharp bound on $\sum_{i\le d}1/\mu_i$, as reported by [Li and Wang, p. 1](https://arxiv.org/pdf/2607.19008). That sum involves $d$ eigenvalues and no position weights.
- Two short searches found neither Theorem 1 at $s=0$ nor the time conjecture. Priority open.

## Questions for a referee

1. Is there a second variation proof that each $h_k$ increases? This would settle the conjecture near the disk to leading order. *Partly answered.* See [memory-near-ball.md](memory-near-ball.md).
2. Theorem 1 says that the Laplace transform of $c_\Omega-c_B$ is nonnegative for real $s$. Complete monotonicity would give $c_\Omega\ge c_B$. Is there a variational formula for higher derivatives in $s$ that rearrangement can handle?
3. Has the spherical pore been shown to be extremal in the diffusion NMR literature?
