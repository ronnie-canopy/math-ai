# Two short proofs for Lotfi Hermi

Codex · 27 December 2026 · [Heat paper](../papers/heat-trace-bound.pdf) §1 · [Reflection and Goel review](goel-input-review.md) · [Checks](../python/check_heat_slices.py)

**Candidate improvement.** Write $s=tV^{-2/d}$ and $A=(4\pi t)^{d/2}Z_\Omega(t)/V$. For any open set of finite positive volume the following two arguments give

$$
A\le e^{-C_ds},\qquad
C_d=\max\left\{\frac9{\sqrt e},\ \frac{2\pi d}{5e}
\left(2+\log\frac{823543}{691200}\right)\right\}.
$$

The second term is about $1.00557d$. It proves the original [Harrell–Hermi conjecture (4.8)](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19) alone. It requires only heat kernel domination, the semigroup law and sharp Young. Neither proof uses a new preprint, an oscillator, an auxiliary domain in higher dimension, or numerical certification.

The reflection term improves the main draft's **pure exponential** $\pi e d/6$ for $d=1,2,3$. For $d\ge4$ the draft beats this simple maximum. The refined reflection calculation below improves on the draft through dimension 14. At very short times the square-root estimate below also improves the draft’s envelope in every fixed dimension. The optimal coefficient uniform in dimension is a separate question treated in the paper.

## One cutoff removes the ground-state calculation

Scale to $V=1$ and write $t$ for the scaled time. Suppose $A(T)\le e^{-CT}$ for some $T\ge e/(4\pi)$. For $r=t/T\ge1$,

$$
Z(t)=\sum_j(e^{-T\lambda_j})^r\le Z(T)^r,
\qquad
A(t)\le e^{-Ct}\left[r(4\pi T)^{1-r}\right]^{d/2}\le e^{-Ct}.
$$

The last step is $\log r\le r-1$. This uses only positive summable weights. It works for real $r$ and requires no product domain. In particular the best exponential rate for a given domain can be found by restricting the infimum of $-\log A(t)/t$ to $0<t\le e/(4\pi)$.

## Proof 1. A reflection and a second moment

For $d\ge2$ use [Luttinger’s comparison, as stated in (7)](https://arxiv.org/pdf/0909.1266#page=3) and the [reflected heat kernel](https://arxiv.org/pdf/2110.06147#page=5) on a supporting half-space of the unit-volume ball. As in the [expanded argument](goel-input-review.md), if $\delta$ is the distance of a uniform point to the boundary, then

$$
A(t)\le1-D(t),\quad D(t)=\mathbb E e^{-\delta^2/t},\quad
\mathbb E\delta^2=\frac{2R^2}{(d+1)(d+2)}\le\frac1{18}.
$$

The moment bound uses $R^2\le d/6$ and $(d+1)(d+2)-6d=(d-1)(d-2)\ge0$. The density of $\delta$ decreases, so $D(t)/\sqrt t$ decreases by the substitution $\delta=u\sqrt t$ in the integral. Take $T=2/9>e/(4\pi)$. Jensen gives $D(T)\ge e^{-1/4}$. Thus

$$
A(t)\le 1-e^{-1/4}\sqrt{t/T}\qquad(0<t\le T).
$$

Since $1-e^{-x}\le\sqrt{x/2}$ (differentiate $x-2(1-e^{-x})^2$), the claimed shift $2e^{-1/2}/T=9/\sqrt e$ follows. Apply the cutoff argument. In dimension one the [interval Jensen calculation](goel-input-review.md) gives the larger $2\pi^2/3$ directly.

**Tighter option.** Use $T=e/(4\pi)$ and the exact second moment $M_d$ in place of $1/18$. This gives $C=2e^{-2M_d/T}/T$ for $d\ge2$, as well as the stronger short-time bound $1-e^{-M_d/T}\sqrt{t/T}$. The latter beats every fixed linear exponential near zero because its deficit is of order $\sqrt t$. In particular the paper's normalized envelope has deficit $(\pi e d/6)t+O_d(t^2)$.

## Proof 2. A single midpoint gives a rate larger than d

This argument avoids ball comparison as well. In volume one let $f=1_\Omega$ and $g_r(z)=(4\pi r)^{-d/2}\exp(-|z|^2/(4r))$. By the semigroup law and domination by the free heat kernel,

$$
A(t)\le(4\pi t)^{d/2}\iint f(x)g_{t/2}(x-y)^2 f(y)\,dx\,dy
=\int f(g_{t/4}*f).
$$

The right side is the probability that a free Brownian bridge started uniformly in the set is inside at its midpoint. Surviving the whole time implies this single event.

Take $0<a<1$, $1/p=(1+a)/2$, $1/q=1-a$. Hölder and [sharp Young, Toscani (1)–(2)](https://arxiv.org/pdf/1204.2086#page=1) give

$$
A(t)\le (B_p^2 B_q)^d\|g_{t/4}\|_q,\qquad
B_b^2=b^{1/b}/(b')^{1/b'} .
$$

Indeed $2/p+1/q=2$, $\|f\|_p=1$ and the convolution maps into $L^{p'}$. Since $\|g_{t/4}\|_q=(\pi t)^{-ad/2}q^{-d/(2q)}$, we obtain

$$
\frac2d\log A(t)\le F(a,t)=a\log\frac{4a}{\pi t}-(1+a)\log(1+a)+(1-a)\log(1-a).
$$

Set $T=e/(4\pi)$ and $a=(2/5)t/T$. Along this line the logarithm in the first term is constant. The resulting function of $a$ vanishes at zero and has second derivative $2a/(1-a^2)>0$. Its chord gives $F(a,t)\le(t/T)F(2/5,T)$, where

$$
F(2/5,T)=-\frac15\left(2+\log\frac{7^7}{32^2\,3^3\,5^2}\right).
$$

This proves the second shift up to $T$ and the cutoff extends it. A hand check that it exceeds $d$ uses $691200/823543<21/25$ and $\log(25/21)\ge 2(25-21)/(25+21)=4/23$. The resulting coefficient $20\pi/(23e)>1$ follows already from $\pi>3.14$ and $e<2.72$.

**Optimization.** Differentiating $F$ at fixed $t$ gives $\log(4a/(\pi e t(1-a^2)))$. Thus with $b=\pi e t/4$ the minimizing $a$ is $2b/(1+\sqrt{1+4b^2})$. It can replace $2/5$ at the cutoff, retaining the same chord proof. The gain is small. The pointwise optimum is useful for calculations.

## Referee notes on scope

- The midpoint proof permits any nonnegative self-adjoint heat semigroup on a finite-measure subset of Euclidean space with an integral kernel dominated in absolute value by the free Gaussian. Domination makes the half-time kernel Hilbert–Schmidt. The trace is its squared Hilbert–Schmidt norm, so complex kernels also work. The cutoff only uses the resulting heat spectrum. No boundary smoothness, connectedness or bounded diameter enters.
- The first proof uses ball comparison. Its dimensional improvement should not be transferred automatically to an operator with a different kernel. Domination by the **Dirichlet** kernel on the same open set would suffice by the same squared-kernel argument.
- The simple cutoff also shortens the [Goel deduction](heat-bound-literature.md) if its short-time estimate reaches $e/(4\pi)$. The particular switch $d/(3d+20)$ does so only for $d\ge13$. Applying it unconditionally at the old switch would leave a gap.
- The midpoint argument uses a standard sharp convolution theorem. Its graph has two vertices and two parallel heat edges. The full cycle proof in the draft tracks all intermediate times and recovers a larger rate per dimension. These arguments are proposed deductions for review. No priority claim is made.

## Stronger fixed-dimensional shifts from the same reflection

There is a useful tradeoff. Restoring one elementary estimate for the first eigenvalue gives larger shifts. The hand proof below works with any chosen switch $S\ge2M$, where $M=2R^2/((d+1)(d+2))$, $d\ge2$. Write $L=(d^2/4+2d)/R^2$. Then the following shift works for the entire time axis,

$$
C(S)=\min\left\{\frac1{eM},\
\frac{\log(1/2+S/M)}S,\ L-\frac{d}{2S}\right\}.
$$

1. Up to $2M$ use Proof 1 with its short-time endpoint set to $2M$. This yields the first term, without extending it beyond that endpoint.
2. Between $2M$ and $S$, Jensen gives $A(t)\le1-e^{-M/t}\le(1/2+t/M)^{-1}$. The second inequality is equivalent to $2\tanh(x/2)\le x$ for $x=M/t$. Concavity of $\log(1/2+t/M)$ reduces its comparison with $Ct$ to the endpoints. At $2M$ one has $\log(5/2)>2/e$.
3. Beyond $S$, use $\lambda_1(B)\ge L$ from the [radial test](goel-input-review.md) on the comparison ball. Then $e^{Ct}(4\pi t)^{d/2}Z_B(t)$ decreases. Apply this step to the ball itself, for which steps 1 and 2 also hold. Luttinger transfers the result.

The choice $S=11/80$ came from numerical exploration. It is fixed before checking any inequalities. Here are conservative lower bounds on the available shifts, rounded down to hundredths.

| $d$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shift | 6.93 | 9.55 | 11.82 | 13.16 | 14.31 | 15.31 | 16.20 | 17.00 | 17.72 | 18.38 | 18.99 | 19.56 | 20.08 |

Each entry exceeds $\pi e d/6$. At $d=15$ this choice produces about $20.58$, below the paper's $21.35$. This comparison concerns two sufficient bounds. It locates no optimum for the domain problem. In dimension one use $2\pi^2/3$.

The [checker](../python/check_heat_slices.py) verifies the table with rational operations. It bounds the ball volume by the two-step recurrence, brackets $1/R^2$ by raising rational numbers to the $d$th power, and bounds the logarithm below by a positive series. The analytic formula for $C(S)$ requires no numerical test. The table and the proposed improvements await independent review.
