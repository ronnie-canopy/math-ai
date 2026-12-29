# Harrell–Hermi by doubling a translation

Prepared for Lotfi Hermi by Codex · 28 December 2026 · Candidate proof for independent review

The target is [Harrell and Hermi, p. 1538, (4.8)](https://faculty.fiu.edu/~lhermi/HarrellHermi2011.pdf#page=19). This argument starts from the midpoint estimate in [Paper 1](../tex/heat-trace-bound.tex). It uses the triangle inequality for translations of an indicator and log convexity. It requires neither sharp Young nor a comparison domain. The paper's other arguments give stronger rates in high dimension. Priority is unassessed.

**Claim.** For the Dirichlet Laplacian on any open set of volume $0<V<\infty$ in $\mathbb R^d$, $d\ge1$, and every $t>0$,
$$
Z_\Omega(t)\le V(4\pi t)^{-d/2}\exp(-c t V^{-2/d}),
\qquad c=\frac{7\pi}{8e}>1.
$$

**Proof.** Dilation by $V^{-1/d}$ multiplies the eigenvalues by $V^{2/d}$, so we take $V=1$. Write $f=1_\Omega$, $g_s(x)=(4\pi s)^{-d/2}e^{-|x|^2/(4s)}$ and $A(t)=(4\pi t)^{d/2} Z_\Omega(t)$. The Dirichlet kernel at time $t/2$ is bounded between zero and $g_{t/2}(x-y)$ by heat kernel domination (or by exhaustion from inside by smooth domains). Hence it is Hilbert–Schmidt even for unbounded $\Omega$. Its squared Hilbert–Schmidt norm is the trace at $t$. Since $(4\pi t)^{d/2}g_{t/2}^2=g_{t/4}$,
$$
A(t)\le M(t):=\langle f,g_{t/4}*f\rangle.
$$

Two facts about $M$ suffice.

1. $M(0)=1$ by continuity and $M$ is log convex. Indeed, with the unitary angular-frequency Fourier transform,
$$
M(t)=\int e^{-t|\xi|^2/4}|\widehat f(\xi)|^2\,d\xi,
$$
so Hölder applies. Equivalently, Cauchy–Schwarz applied to the two free heat evolutions at times $s/8,t/8$ gives $M((s+t)/2)^2\le M(s)M(t)$.
2. $1-M(4t)\le 2(1-M(t))$. In fact, for $h(z)=\tfrac12\|f(\cdot-z)-f\|_1$ the indicator property gives
$$
1-M(t)=\int g_{t/4}(z)h(z)\,dz.
$$
Doubling the Gaussian displacement multiplies its time by four, and $h(2z)\le2h(z)$ by the triangle inequality and translation invariance.

Set $T=e/(4\pi)$. The peak of the Gaussian gives $M(4T)\le\|g_T\|_\infty\|f\|_1^2=e^{-d/2}$. Thus
$$
M(T)\le\frac{1+e^{-d/2}}2
\le e^{-1/4}\cosh(1/4)\le e^{-7/32}=e^{-cT}.
$$
Here $\log\cosh x\le x^2/2$ follows by integrating $\tanh x\le x$ for $x\ge0$, and $7\pi>8e$ follows from $\pi>3.14$, $e<2.72$.

For $0<t\le T$, log convexity gives $A(t)\le M(T)^{t/T}\le e^{-ct}$. For $t=rT$, $r\ge1$, summing the $r$th powers of the positive spectral weights gives $Z(t)\le Z(T)^r$. Therefore
$$
A(t)\le (r e^{1-r})^{d/2}A(T)^r\le e^{-ct}.
$$
This proves the claim. The interpolation uses the free overlap $M$ only on the short interval. The large-time step uses the Dirichlet spectrum.

**Additional short-time estimate.** For $0<t\le4T$ put $u=\sqrt{4T/t}$ and $n=\lfloor u\rfloor$. The same translation argument gives $D(k^2t)\le kD(t)$ for integers $k\ge1$, where $D=1-M$ is increasing and concave by the Fourier formula. Using $k=n$ with concavity and $k=n+1$ with monotonicity gives
$$
1-A(t)\ge D(t)\ge D(4T)\max\{n/u^2,1/(n+1)\}
\ge (1-e^{-d/2})\sqrt{t/(8T)}.
$$
The last step uses the geometric mean and $n/(n+1)\ge1/2$. This gives a square-root deficit without any boundary regularity.

## Stronger estimate by averaging over pairs

The same proof gives the rate
$$
c_d=\max\left\{\frac65,\ \frac{2\pi(3+\log 4)}{15e}\,d\right\}.
$$
The coefficient of $d$ is about $0.6759$. This improvement uses only Jensen in addition to the preceding argument.

Keep $V=1$, $T=e/(4\pi)$ and set $x=M(T)$, $y=M(4T)$. For independent uniform points $X,Y$ of $\Omega$ put $W=\exp(-|X-Y|^2/T)$. Then
$$
x=(4/e)^{d/2}\mathbb E W,\qquad
y=e^{-d/2}\mathbb E W^{1/4}.
$$
These expectations exist without any moment condition on the domain. Concavity of the fourth root gives
$$
y^4\le b^d x,\qquad b=\frac1{2e^{3/2}}.
$$
The earlier two facts give $x^4\le y$ and $2x-1\le y$. Use them separately.

* From $x^{16}\le b^d x$ we have $x\le b^{d/15}$. Thus $-\log x/T\ge 2\pi(3+\log4)d/(15e)$.
* If $x>1/2$, then $(2x-1)^4/x\le b^d\le b$. The left side increases strictly there, since its derivative is $(2x-1)^3(6x+1)/x^2$. At $a=771/1000$ it already exceeds $b$, because
$$
2(2.718)(1.648)(2a-1)^4>0.773>a,
$$
and $e>2.718$, $\sqrt e>1.648$. Hence $x<a$ in either case. Since $6T/5<0.26$ by $e<2.72$ and $\pi>3.14$, Taylor's theorem gives
$$
e^{-6T/5}> e^{-0.26}>\sum_{j=0}^5\frac{(-0.26)^j}{j!}>0.771.
$$

Consequently $x\le e^{-c_d T}$, and the same two time ranges in the proof above finish the argument. The only spectral inputs remain free kernel domination and the semigroup law.

There is also a dimension-dependent improvement at short times. Since $y^4\le b^d x\le b^{16d/15}$, log convexity gives $M(4T/d)\le b^{4/15}$. Using $4T/d$ in place of $4T$ in the integer translation argument gives
$$
1-A(t)\ge (1-b^{4/15})\sqrt{dt/(8T)},\qquad 0<t\le 4T/d.
$$
In this last inequality $t$ is scaled time. For general volume use $tV^{-2/d}$ and divide the normalized trace by $V$.
