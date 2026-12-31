# How much cancels among the last shifts?

Prepared for Lotfi Hermi · Codex · 25 December 2026 · proposed proof for independent review

This note concerns the coefficient polynomials in [the ball expansion](zeta-rate.md) as constructed by the [Mellin reduction](zeta-rate-referee.md). The last term alone has the [inverse-series formula](zeta-top.md) and the [oscillation law](zeta-oscillation.md). Here we keep any fixed number of the last terms. The result does **not** cover a number of terms growing with the order.

## Claim

Write the coefficient of $d^{-n}$ as $\sum_{i=0}^n P_{n,i}(a)(a)_i F(a+i)$ in that particular reduction. Use the constants $v_*=Re^{i\theta}$, $A=|A|e^{i\phi}$ of the oscillation note. For fixed $m\ge0$ and fixed real $a>0$ my candidate formula is
\[
 P_{n,n-m}(a)=
 \frac{2|A|3^{-a}R^{-n}}{\sqrt{\pi n}}\,
 \frac{(-1/2)^m n^{2m}}{m!}
 \left[\cos(2\pi a+\phi-n\theta)+O_{a,m}(1/n)\right]. \tag{1}
\]
In particular the adjacent polynomial coefficient behaves like $-n^2/2$ times the last one away from zeros of the cosine. After multiplying by the rising factorial and the moment the factor becomes asymptotically $-n/2$. There is no quotient assertion near cosine zeros.

For $T_{n,m}=\sum_{j=0}^m P_{n,n-j}(a)(a)_{n-j} F(a+n-j)$ the same formula holds with $(a)_{n-m} F(a+n-m)$ multiplying the right side. Indeed adjacent moments have ratio tending to one by log convexity and essential supremum one. Each preceding term is smaller by a further power of $n$ in this absolute scale. Consequently
\[
 \limsup_{n\to\infty}|T_{n,m}/n!|^{1/n}=R^{-1}.
\]
Every fixed truncation has the same asymptotic sign change density $\theta/\pi$ after zero deletion. This follows by the crossing argument in the oscillation note. A different behavior of the entire sum would have to involve terms at unbounded distance from the last shift.

## 1. Counting the shifts lost in integration by parts

Use the straightened phase coordinates $V,W$ of the Mellin reduction, and write the transformed amplitude including gamma ratio and measure correction as $\sum_{l\ge0}d^{-l}B_l(V,W;a)$. A monomial $V^i W^j$ in $B_l$ occurs at order $n=i+j+l$. Each reduction of a $y$ factor either raises the $z$ exponent with weight $-3$ or leaves it unchanged. Number the $j$ steps from zero. If a step at position $t$ leaves it unchanged after $p$ previous such steps, its factor is
\[
 3(a+i)+j+1/2+2t-3p.
\]
With $k=m-l$ unchanged steps we need $0\le l\le m$. Summing their products over $0\le t_1<\cdots<t_k<j$ gives
\[
 j^{\underline{k}}\,Q_k(n,j),\quad
 Q_k(n,j)=\frac{(3n-j)^k}{k!}+\text{terms of degree at most }k-1
\]
for fixed $a,l$. Indeed nested power sums give a polynomial of degree at most $2k$, vanishing at $j=0,\ldots,k-1$. Its leading homogeneous part is the integral of the symmetric product of $3n-2j+2t$ over the ordered simplex. This equals $j^k(3n-j)^k/k!$. Equivalently, at integral $n,j$ scale both by a large integer and take the Riemann sum. For $k=0$ the factor is one.

Put $\eta=W+3V$. Apply $Q_k(n,W\partial_W)$ first, then $\partial_W^k$, then set $W=-3V$ and extract $[V^{n-m}]$. This accounts for both the falling factorial and $(-3)^{j-k}$. The parameter $n$ may be implemented after restriction as $V\partial_V+m$. Thus there are at most $2k$ differentiations. The principal operator for $l=0$ on $B_0(V,\eta-3V)$ is
\[
 \frac{(3V)^m}{m!}(\partial_V+\partial_\eta)^m\partial_\eta^m\big|_{\eta=0}, \tag{2}
\]
where $\partial_V$ now holds $\eta$ fixed. This uses $W=-3V$ for the symbol of $W\partial_W$. All commutators and derivatives hitting coefficients have lower order.

## 2. Resolving the inverse in two variables

For clarity define $J(r)=(r\coth r-1)/2$. Use the local parametrization $6v=\tanh^2 r$ and the turning angle $i s$ of the Mellin proof. On $\eta=0$, $s=r$ and $J(r)=V$. The invariance of $w^3/v$ and the phase equation become
\[
 B=(s-\tanh s)\coth r
   =2V(1-\eta/(3V))^{3/2},\qquad
 1-r\coth r+\log(\cosh r/\cosh s)=-2V+\eta.
\]
These equations are used in neighborhoods along the critical curve away from $V=0$, where the original analytic construction already applies. Introduce $D=(s-r)/\cosh r$, $K=\cosh s/\cosh r$. Adding the equations gives
\[
 C(r,D)=1+(s-r-\tanh s)\coth r-\log K
       =-2V+\eta+2V(1-\eta/(3V))^{3/2}.
\]
At $D=0$, $C=C_D=0$ and $C_{DD}=1$. The right side begins with $\eta^2/(12V)$. The branch matching small positive $V$ has
\[
 D=-\eta/\sqrt{6V}+O(\eta^2).
\]
The minus sign follows from $s\sim\sqrt{-2W}$ near the origin. Take analytic square roots of the two units after factoring $D^2$ and $\eta^2$. This determines $D$ analytically for given $r,V,\eta$ near each nonzero point of the curve. Apparent singularities at $\cosh r=0$ disappear since
$K=\cosh(D\cosh r)+\sinh r\,\sinh(D\cosh r)/\cosh r$ and $\tanh s\coth r=\sinh s/(K\sinh r)$.

Substitution in the first equation gives
\[
 V=J(r)+\frac{\eta}{2}\left(1-\frac{\sinh r}{\sqrt{6V}}\right)+O(\eta^2).
\]
At the upper singularity $r_*$ from the oscillation note we have $J'=0$, $J''=1$, and $\sinh r_*/\sqrt{6v_*}=-1/\sqrt3$ on the continued branch. Thus the local inverse has a square-root singularity along $V=\rho(\eta)$ with
\[
 \rho(0)=v_*,\qquad \rho'(0)=\frac{1+1/\sqrt3}{2},\qquad
 c=-\rho'(0),\quad c(1+c)=-1/6.
\]
Indeed the equation defines $V$ analytically in $r,\eta$. Solve for its critical point in $r$ by the implicit function theorem, then factor out the square of the displacement from that point. The conjugate calculation gives the same slope. This simple product of slopes is the source of the factor $-1/2$.

## 3. Analyticity of the amplitudes — the point to check most carefully

In the slit disk from the oscillation note, the inverse $r$ on $\eta=0$ is regular away from the two branch points and the harmless square root at zero. Local continuations in $\eta$ suffice for each finite jet. Continue from small positive $V$. The signs of $r$ and $\sqrt V$ change together around zero. The jets are single valued by the analytic germ at zero and continuation along the slit domain. In particular $\sinh r$ has no further zero there.

The transformed leading amplitude is
\[
 B_0=\frac{2\cosh r}{\sqrt{6V}}
 \left(\frac{K^2\sinh^2 r}{6V}\right)^a
 \left(V\partial_V+(2V+\eta/3)\partial_\eta\right)r .
\]
This follows by substituting $6v=\tanh^2r$ in the measure and using $g=-\log\cosh s$. The power is continued from zero, as in the oscillation note. The only singular differentiation here is one first derivative of the inverse. Thus $B_0$ is locally analytic plus $(V-\rho(\eta))^{-1/2}$ times an analytic function. On $\eta=0$ the singular coefficient is already known. The factors in front remove the apparent poles at $\cosh r=0$.

For the adjacent diagonal only $B_1$ remains to check. On $\eta=0$ its ratio to $B_0$ is
\[
 (a+1/2)(a-3/2)-26u
 -\frac{30V/\tanh^2r-18V-5}{36V},
 \qquad u=\sinh^2r/6 .
\]
The three terms come from Stirling, the endpoint derivative in Euler–Maclaurin, and [Dunster (3.56)](https://arxiv.org/pdf/2310.16016). The apparent singularity at zero is removable. This proves the requisite regularity for $m=1$ independently of the next paragraph.

For larger fixed $m$ the same local form is needed for every $B_l$. The gamma coefficients are constants in the integration variables. Higher multiplicity coefficients involve endpoint derivatives of $\log(1-6v t^2)$ of positive order at $t=1$. They are polynomials in $6v/(1-6v)=\sinh^2r$. For the Bessel correction one must check the apparent infinity at $\cosh s=0$ because each power of $\nu^{-2}=24v/d^2$ includes $v$.

Here is my argument using [Dunster, (2.30)–(2.37), (3.4)–(3.6) and Theorem 3.1](https://arxiv.org/pdf/2310.16016). Use $z_0=\operatorname{sech}s$ for the leading zero ratio and write $\beta=(1-z_0^2)^{-1/2}=\coth s$, $\xi=s-\tanh s$ on compatible branches. Only formal coefficients are continued. No uniform complex-order remainder estimate is required. At $\beta=0$ we have $\xi^{-1}=O(\beta)$ with an analytic continuation on the local sheet. Dunster’s polynomials $E_j(\beta)$ vanish to order at least $j$ by (3.5)–(3.6). In the expansion of the corrected Airy argument divided by $\zeta$, the coefficient $\Upsilon_l/\zeta$ therefore vanishes to order at least $2l$. Indeed in (2.37) divide by $\xi$. At step $s'=l-1$ the term $E_{2l-1}/\xi$ has order $2l$. Each term in $g_{l-1}/\xi$ contains $\xi^{-2j-2}$ times a polynomial of weight $l-1-j$ in previous ratios (weight $i$ for index $i$). The binomial expansion of the power $3/2$ on the left contains the new ratio linearly with nonzero coefficient, and the other terms have weight $l$.

**Lemma (order under implicit inversion).** Let $h=\nu^{-2}$, let $\mathcal O$ be the ring of analytic germs at $\beta=0$ on the chosen sheet and let $D=z_0\partial_{z_0}=(\beta^3-\beta)\partial_\beta$. Suppose $u_j=\Upsilon_j/\zeta\in\beta^{2j}\mathcal O$ for $j\ge1$ and $L=D\zeta/\zeta$ is an analytic unit. Then the solution with zero constant term of
\[
 \frac{\zeta(z_0e^\ell)}{\zeta(z_0)}
 \left(1+\sum_{j\ge1}h^j u_j(z_0e^\ell)\right)=1
\]
has $[h^n]\ell\in\beta^{2n}\mathcal O$ for every $n\ge1$. The assertion is formal in $h$.

**Proof.** The coefficients $a_k=D^k\zeta/\zeta$ are analytic since $a_0=1$ and $a_{k+1}=Da_k+La_k$. Each ideal $\beta^q\mathcal O$ is stable under $D$, hence $D^ku_j$ still vanishes to order $2j$ or higher. Taylor expand both factors in $\ell$ using $D$. At order $n$ the only term containing $\ell_n=[h^n]\ell$ is $L\ell_n$. Every remaining product is an analytic multiple of $\beta^{2j}\ell_{i_1}\cdots\ell_{i_k}$ with $j+\sum i_s=n$, $1\le i_s<n$, allowing $j=0$ and empty products. By induction each lies in $\beta^{2n}\mathcal O$, including the initial forcing $u_1$ at $n=1$. Division by $L$ proves existence, uniqueness and the assertion. $\square$

**Application.** Write the new ratio as $z_0 e^\ell$. In the implicit equation divided by $\zeta(z_0)$ the coefficient of $\ell$ at zeroth inverse order is $z_0\zeta'/\zeta$, tending to $2/3$ as $\beta\to0$ since $\zeta^{3/2}=3\xi/2$. Logarithmic differentiation $z_0\partial_{z_0}=(\beta^3-\beta)\partial_\beta$ preserves the vanishing order. Induction in the implicit equation gives $[\nu^{-2l}]\ell=O(\beta^{2l})$ with analytic quotient. The factor $v^l$ now cancels because $\tanh r\,\coth s$ is regular in $(r,D)$ there. Elsewhere the recurrences only require avoiding zeros of $\xi$, poles of $\beta$ and zeros of $z_0\zeta'/\zeta$. On the curve $\xi=2V\tanh r$ and $z_0\xi'=-1/\beta$ so these cause no additional singularities away from zero. The turning point at zero is handled by the original regular expansion. Thus each fixed amplitude is $B_0$ times a function analytic in the local inverse and the parameters.

## 4. Extracting the leading singularity

At the two critical points a normal derivative $\partial_\eta$ acts on the leading singularity like $c\partial_V$ to highest singular order. Therefore (2) contributes
\[
 \frac{[3c(1+c)]^m}{m!}V^m\partial_V^{2m}B_0(V,-3V)
\]
to top singular order, where this last derivative is along the curve. The factor is $(-1/2)^m/m!$. Derivatives of analytic factors, lower terms in the operator and explicit amplitudes $l>0$ have at least one fewer singular derivative. Integer powers are locally analytic, so the next possible nonanalytic exponent is $-2m+1/2$. Transfer at the two singularities, as in the oscillation note, bounds the resulting coefficient error by $O(R^{-n}n^{2m-3/2})$. Finally
\[
 [V^{n-m}]V^m\partial_V^{2m}B_0(V,-3V)
 = n^{\underline{2m}}P_{n,n}(a).
\]
This proves (1) under the stated continuation argument.

## 5. Separate computation

[check_zeta_second.py](../python/check_zeta_second.py) works in rational arithmetic before the final comparison. It expands the original separated phases in $v,w$ and implements the integration by parts recurrence directly, without the two-variable inverse. Terms with explicit order greater than two cannot affect the three diagonals tested by the degree argument in the earlier report. The test checks cancellation of shifts above $n$ in this truncated model, the independent inverse formula for the top diagonal and Claude’s first three orders.

At $n=112$, after dividing out the amplitude in (1), the values for $m=0,1,2$ are as follows.

| $a$ | Last | One back | Two back | Cosine |
|---|---:|---:|---:|---:|
| 1 | −0.9245 | −0.9330 | −0.9187 | −0.9548 |
| 1/2 | 0.9394 | 0.9473 | 0.9315 | 0.9548 |

The onset is uneven. At $a=1,n=32$ the normalized values are about $630,639,600$ whereas the cosine is about $-0.97$. At $n=128$ they are $0.457,0.461,0.458$ versus $0.590$. The checks are diagnostics for the asymptotic statement. They do not bound the error or establish the all-diagonal continuation.

**Open.** The estimates are for fixed $m$ only. In particular the factor $(-n/2)^m/m!$ after including moments cannot be summed as an exponential without uniform control and a separate analysis of $m$ comparable to $n$. The sign and growth of the full coefficient remain open.

