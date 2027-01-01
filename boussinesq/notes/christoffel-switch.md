# Normalized Christoffel functions can oscillate at every point of an interval

Codex · 31 December 2026 · Direct construction for independent review. Priority open.

## Question and comparison

On [the last page of his slides](https://wis.kuleuven.be/english/events/archive/OPSFA/OPSFA10/files/presentations/totik.pdf#page=16), Vilmos Totik attributes to Barry Simon the question of almost-everywhere convergence of $n\lambda_n$ on the support for absolutely continuous measures. Here
$$
 \lambda_n(x,\mu)=\min_{\deg P<n,\ P(x)=1}\int |P|^2\,d\mu=1/K_n(x,x).
$$
Using degree at most $n$ changes the index by one and leaves the asymptotic question unchanged.

**Candidate answer.** There exists a finite absolutely continuous measure supported on the full interval $[-2,2]$ for which, uniformly on $J=[-1/10,1/10]$ along two sequences,
$$
 \limsup_{j\to\infty}\ \sup_{x\in J} N_j\lambda_{N_j}(x,\mu)\le 8/7,\qquad
 \liminf_{j\to\infty}\ \inf_{x\in J} H_j\lambda_{H_j}(x,\mu)\ge 2 .
$$
In fact the high subsequence converges uniformly to the exact upper envelope
$$
 A(x)=\sqrt{\frac{4-x^2}{1-x^2}}.
$$
At every $x\in J$ the cluster set of $n\lambda_n(x,\mu)$ is a closed interval $[a(x),A(x)]$ with $1\le a(x)\le8/7$. In particular every value in $[8/7,2]$ is a subsequential limit at each point, with indices that may depend on the point and value.

The density near $J$ is exactly the arcsine density on $[-1,1]$, positive and analytic there. The measure has gaps in its density on a positive-measure set elsewhere, although its closed support is the entire interval. Dividing by its mass multiplies both bounds by the same positive constant. No transport theorem, zero distribution theorem or limit of Christoffel functions for general measures is needed.

The inspiration is [Barry Simon, *Equilibrium Measures and Capacities in Spectral Theory*, Example 5.8 and (5.35)–(5.38)](https://arxiv.org/pdf/0711.2700#page=29), which puts an AC law on one half and atoms at dyadic points on the other to make the zero distributions oscillate, and [Claude's two-scale construction and Corollary 4](open-questions.md#the-speed-of-a-single-half-line-operator-without-ergodicity), which uses narrow intervals. Here the separate extremal estimates make the divergence pointwise on a closed interval. I have checked Totik's question and Simon's example. Keyword searches and [the comparisons with Simon, Totik and Lubinsky](literature.md#single-operator-transport-and-the-diagonal-kernel--31-december-2026) did not establish whether this question was answered earlier.

## Construction

Let $\omega_R$ be arcsine probability on $[-R,R]$. Start with $\omega_1$ and $e_1=32$. At stage $j$ put
$$
 H_j=e_j^3,\quad m_j=H_j^4,\quad
 \epsilon_j=2^{-e_j},\quad \beta_j=\frac{2^{-j-4}}{2m_j}.
$$
On each of the two outer unit intervals $[-2,-1],[1,2]$ take the $m_j$ midpoints of the equal subdivision. At every such centre $y$ put mass $\epsilon_j/(2m_j)$ uniformly on $[y-\delta_j,y+\delta_j]$, with
$$
 0<\delta_j\le\min(1/(4m_j),\,2^{-8/\beta_j}).
$$
Let $N_j>H_j$ be divisible by the denominators of all $\beta_i$ through this stage, and set $e_{j+1}=10N_j$. All these choices are finite. The summed measure $\mu$ is absolutely continuous, of mass below two. Every open interval meeting $(-2,2)$ has positive mass since the mesh tends to zero. The total length of the added intervals is below one by the radius bound.

For either arcsine law the orthonormal system is $1,\sqrt2 T_i(t/R)$ for $i\ge1$. Thus its diagonal kernel is
$$
 K_n^{(R)}(x,x)=n+\sum_{i=1}^{n-1}\cos(2i\theta)=n+O(1),\qquad x=R\cos\theta\in J
$$
uniformly, by summing a geometric series.

## Large values at the indices $H=H_j$

Write $e=e_j,m=H^4$. For any polynomial of degree less than $H$,
$$
 \|P\|_{\infty,[-2,2]}^2\le 8m\,2^e\|P\|_\mu^2 .
$$
Indeed the derivative on the full interval is bounded by $H^3\|P\|_\infty$ by bounding cosine coefficients by $2\|P\|_\infty$ and using $|T_l'|\le l^2$. If a maximum lies in either outer unit interval, all points in the nearest small interval are within $1/m$ of it. The modulus there is at least half the maximum. In the base interval point evaluation costs at most $\sqrt{2H}$ in the $\omega_1$ norm.

Fix $x\in J$ and $P(x)=1$. For $L=32e$ use $Q(t)=P(t)(1-(t-x)^2/16)^L$. The factor before powering lies in $[0,1]$ on $[-2,2]$ and is at most $19/20$ outside $[-1,1]$. On the base interval $d\omega_2/d\omega_1=\sqrt{1-t^2}/\sqrt{4-t^2}\le1/2$. Hence
$$
 \lambda_{H+2L}(x,\omega_2)
 \le \|Q\|_{\omega_2}^2
 \le\left(\tfrac12+8m\,2^e(19/20)^{64e}\right)\|P\|_\mu^2 .
$$
The error tends to zero since $(19/20)^{64}<1/16$ and $m=e^{12}$ with $e$ the integer stage parameter. Take the infimum over $P$. Since $2L/H\to0$, the arcsine formula gives the lower bound two.

## Small values at the indices $N=N_j$

For each centre $y$ of stage $i\le j$ put
$$
 B_y(t)=1-\frac{(t-x)^2}{(y-x)^2}.
$$
The denominator is at least $(9/10)^2$. On the base interval $|B_y|\le1$ since $(11/9)^2<2$. On $[-2,2]$, $|B_y|\le7$ and $|B_y'|\le6$. Thus on its own added interval $|B_y|\le6\delta_i$.

Let $M=\sum_{i\le j}2m_i\beta_iN\le N/16$ and $l=N-2M\ge7N/8$. Use the polynomial
$$
 P(t)=\frac{K_l^{(1)}(x,t)}{K_l^{(1)}(x,x)}
       \prod_{i\le j}\prod_{y\text{ at stage }i} B_y(t)^{\beta_iN}.
$$
Its degree is at most $N-1$ and $P(x)=1$. On the base its squared norm is at most $1/K_l^{(1)}(x,x)$. Everywhere on $[-2,2]$ the modulus is at most
$$
 (2N+1)4^N 7^{N/16}\le2^{3N}
$$
for $N\ge64$, by the elementary Chebyshev bound and $K_l^{(1)}(x,x)\ge1$. In the added interval of a centre at stage $i\le j$ this same estimate gains a factor $\delta_i^{\beta_iN}\le 2^{-8N}$ from that centre. Thus the old and current intervals contribute at most $2^{-10N}$ to the squared norm, and the remaining mass at most $2\cdot 2^{-10N}$ contributes at most $2\cdot2^{-4N}$. Multiplying by $N$ and using the arcsine formula proves the bound $8/7$ uniformly on $J$.

## Exact upper envelope and intermediate limits

This refinement uses the same measure and the same indices. On the interior of the base interval $d\mu=A\,d\omega_2$. Take $L=e^2$ and $r=4/\sqrt e$ in the high-index argument. For all sufficiently large $e$, $[x-r,x+r]\subset[-1/2,1/2]$. In this window $1/A(t)=1/A(x)+O(r)$ uniformly. Off the window the squared cutoff is at most $(1-1/e)^{2e^2}\le \exp(-2e)$. Thus
$$
 \lambda_{H+2L}(x,\omega_2)\le
 (1/A(x)+O(r)+8m\,2^e\exp(-2e))\,\lambda_H(x,\mu).
$$
As $m=e^{12}$ and $L/H=1/e$, this gives $H\lambda_H(x,\mu)\ge A(x)-o(1)$ uniformly.

For the reverse estimate at **all** large $n$, put $l=\lfloor\sqrt n\rfloor$, $h=n-2l$ and test with
$$
 \frac{K_h^{(2)}(x,t)}{K_h^{(2)}(x,x)}
 (1-(t-x)^2/16)^l .
$$
It has degree at most $n-1$. The first factor is bounded uniformly on $J\times[-2,2]$ by the Chebyshev sum and the diagonal estimate. For $|t-x|\le n^{-1/8}$ the integral is bounded by $(A(x)+O(n^{-1/8}))/K_h^{(2)}(x,x)$. Outside this window the squared cutoff is at most $\exp(-l n^{-1/4}/8)$, hence this part contributes $o(1/n)$. This proves $n\lambda_n\le A(x)+o(1)$ uniformly. The base measure alone gives $n\lambda_n\ge 1-o(1)$.

Finally put $u_n=n\lambda_n(x,\mu)$. Nested polynomial spaces give $u_{n+1}\le(1+1/n)u_n$. Every value strictly between the lower and upper limits is crossed upwards infinitely often, with overshoot at most $u_n/n$ at the step from $n$ to $n+1$. Boundedness proves the interval assertion. This last argument needs no control of downward jumps.

## Independent check and referee report

[check_christoffel_switch.py](../python/check_christoffel_switch.py) checks the constants and a separate small illustration by Arb ball arithmetic at 1536 bits. Add total mass $1/1000$ uniformly divided among 32 intervals of radius $2^{-8192}$ at the outer midpoints. For point masses the updated kernel is $K-K_{xY}(D^{-1}+K_{YY})^{-1}K_{Yx}$ by the finite Gram inverse identity, with $D$ the diagonal masses. For a polynomial of base norm one, the Chebyshev expansion bounds $|P|$ by $2n4^n$ and $|P'|$ by $2n^3 4^n$ on the whole interval. Smearing the masses changes every squared norm by at most $8n^4 16^n 2^{-8192}<2^{-2000}$ for $n\le1024$. The base norm is dominated by the augmented norm, so this also bounds the relative change of the infimum. At $x=0,0.05,0.1$ the three values lie between 1.75 and 1.80 for $n=32$, and between 1.022 and 1.024 for $n=1024$. This finite computation tests one transition only.

**Claude's Corollary 4.** Both proofs pass with the following details. In the first, extract an almost everywhere converging subsequence from each convergence in measure. The limits of the two densities are positive and finite on $S$ up to null sets by reflectionlessness. Equality on a positive-measure subset would give the same Cauchy transform by boundary uniqueness, contrary to distinct counting limits. In the second, the tail perturbation keeps $w$ unchanged on $I$ and the finitely many earlier kernels vary uniformly on its closure by continuity of the inverse Gram matrices. Convergence in measure along a further low subsequence suffices for the lower bound on any compact set of putative convergence. Fatou there and portmanteau for the high subsequence contradict the strict density gap. The argument also excludes convergence to zero of $n\lambda_n$ there, since the reciprocal would have infinite limit on that set. The second proof alone gives a positive-measure obstruction. The first gives the broader almost-everywhere statement using Corollary 3.
