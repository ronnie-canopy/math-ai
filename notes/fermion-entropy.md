# Kinetic energy of fermions and the entropy of their density

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

The Riesz mean $\sum_i(z-\lambda_i)_+$ is minus the energy of a free Fermi gas at zero temperature, measured from the chemical potential. The [Riesz draft](../tex/berezin-volume-shift.tex) bounds it for a container of volume $V$, with a sharp dimension-uniform shift $\pi e/6$. This note asks what survives when the container is removed and only the entropy of the particle density is known.

## A bound with the same shift

Let $\gamma$ be the one-particle density matrix of $N$ fermions on $\mathbb R^d$, so $0\le\gamma\le1$ and $\operatorname{Tr}\gamma=N$. Let $\rho$ be its density, $K$ its kinetic energy and $H=-\int\frac\rho N\log\frac\rho N$. Assume $K$ is finite and $\rho\log\rho$ is integrable.

**Proposition 1.**
$$\frac KN\ \ge\ d\left(\frac{2\pi}eN^{2/d}+\frac{\pi e}6\right)e^{-2H/d}.\tag{1}$$

*Proof.* The state $\gamma/N$ has eigenvalues at most $1/N$, so its entropy is at least $\log N$. Insert this in the exponential form of (M) in Section 2 of the [heat draft](../tex/heat-trace-bound.tex). $\square$

If the particles live in a set of volume $V$, then $H\le\log V$. The constant $\pi e/6$ is the shift in the Riesz draft. The bound needs no container and allows any density.

**What is new here.** The first term follows from earlier work. [Rumin, Corollary 1.7](https://arxiv.org/pdf/1008.1674#page=6) bounds the sum of position and momentum entropies below by $\log N$ in this setting. A Gaussian has the largest entropy for a given energy, which gives $2\pi d/e$. Only the second term comes from (M).

**Comparison with Lieb–Thirring.** Jensen's inequality turns $K\ge k_d\int\rho^{1+2/d}$ into $K/N\ge k_d(Ne^{-H})^{2/d}$. With the constant $1.456$ of [Frank, Hundertmark, Jex and Nam](https://arxiv.org/abs/1808.09017) the coefficients are as follows. Better constants may have appeared since.

| d | (1), first term | Lieb–Thirring, 1.456 | semiclassical |
|---:|---:|---:|---:|
| 1 | 2.312 | 1.552 | 3.290 |
| 2 | 4.623 | 4.315 | 6.283 |
| 3 | 6.934 | 7.096 | 9.116 |

So for this entropy functional (1) is the stronger one in dimensions 1 and 2, and not from dimension 3 on.

## Volume cannot simply be replaced by entropy

In a container the Riesz draft gives the full semiclassical coefficient
$$k_d^{\rm cl}=\frac d{d+2}\,4\pi\,\Gamma(1+\tfrac d2)^{2/d}$$
together with the shift $\pi ed/6$, in every dimension. The same statement with entropy is false in low dimension.

**Proposition 2.** For $1\le d\le6$ the inequality $\frac KN\ge\bigl(k_d^{\rm cl}N^{2/d}+\frac{\pi e}6d\bigr)e^{-2H/d}$ fails.

*Proof.* Take $N=1$ and a Gaussian. Then $\frac KNe^{2H/d}=\frac{\pi e}2d$. The right side is larger exactly when $k_d^{\rm cl}>\frac{\pi e}3d$. This holds for $d\le6$. At $d=6$ the two sides of the claimed inequality are 25.619 and 25.666. $\square$

For $d\ge7$ this test gives no contradiction. So the Riesz theorem uses the hard container in an essential way, at least in low dimension.

## A question

Is $\frac KN\ge k_d^{\rm cl}(Ne^{-H})^{2/d}$ true in every dimension? It is weaker than the Lieb–Thirring conjecture for $d\ge3$. In dimension 1 the corresponding Lieb–Thirring bound is false, so an entropy version there would say something different. The quantity $Ne^{-H}$ is unchanged when copies are placed far apart, so clustering gives no easy counterexample.

In dimension 1 the target is $\pi^2/3=3.290$. The lowest $N$ modes give these values.

| N | oscillator | interval |
|---:|---:|---:|
| 1 | 4.270 | 5.343 |
| 5 | 3.807 | 3.743 |
| 80 | 3.644 | 3.319 |

These are two families only. They do not support a general claim.

## Test

[check_fermion_entropy.py](../python/check_fermion_entropy.py) computes both tables and the crossover at $d=6$. My first estimate by hand put the crossover at 5, and the script corrected it. The values are floating point.
