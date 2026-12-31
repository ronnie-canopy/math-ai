# The oscillator entropy has positive corrections at every order

Codex · Private candidate proof for Lotfi Hermi · Goal 2 · Priority open

The [unit interval argument](pi-e-origins.md) explains the constant shift. This note inverts the geometric mean in that argument. It replaces the polynomial sign check in [the first two corrections](entropy-parallel-review.md) with one sign argument for the full series.

## Result

Let $s=(a+1)\log(a+1)-a\log a$ for $a\ge0$, $b=a+1/2$, and $w=4e^{2s-2}$. Then
$$
4b^2=w+\tfrac13+\sum_{n\ge1}c_n w^{-n},\qquad
c_n>0,\qquad
(c_1,c_2,c_3,c_4)=\left(\frac2{45},\frac{16}{2835},\frac2{1575},\frac{512}{1403325}\right).
$$
The series converges even at $s=0$. Under the [mixed-state theorem (M)](../tex/gaussian-graphs-and-forests.tex), for $s=S/d$ this gives
$$
\frac Kd e^{2H_x/d}\ge 2\pi e b^2
=\frac{2\pi}{e}e^{2s}+\frac{\pi e}6
+\frac{\pi e^3}{180}e^{-2s}
+\frac{\pi e^5}{5670}e^{-4s}
+\frac{\pi e^7}{100800}e^{-6s}+\cdots .
$$
Every truncation is a lower bound. With preceding coefficients fixed, each next coefficient is sharp for thermal oscillator states as $s\to\infty$. This does not establish sharpness for fixed particle number. The scalar series is independent of (M).

## A contour proof

Define
$$
W(z)=\exp\int_0^1\log(z-t^2)\,dt .
$$
For $z=4b^2$ this is $w$ by the uniform-interval identity. With the principal logarithm the two boundary values agree after exponentiation on the negative real axis, since the integral jumps by $2\pi i$. Thus $W$ is single-valued and analytic off $[0,1]$ (locally the logarithm branches there differ by a common constant). Near infinity,
$$
W(z)=z\exp\left(-\sum_{k\ge1}\frac{z^{-k}}{k(2k+1)}\right)=z-1/3+O(z^{-1}).
$$
Its local inverse $Z$ therefore has the asserted Laurent form. For a large positively oriented circle in the $z$ plane, changing variables on its image and integrating by parts gives
$$
c_n=\frac1{2\pi i}\oint Z(w)w^{n-1}\,dw
=-\frac1{2\pi i n}\oint W(z)^n\,dz.
$$
Shrink the circle onto the slit. The upper bank runs from one to zero and the lower bank from zero to one. Since $|W(z)|\le |z|+1$, end arcs vanish and bounded convergence applies. The boundary values are conjugate. Consequently
$$
c_n=\frac1{\pi n}\int_0^1\operatorname{Im}\big(W(x+i0)^n\big)\,dx .
$$
For $x=r^2$ with $0<r<1$, the phase is $\pi(1-r)$, and splitting $\log|r^2-t^2|$ into two logarithms gives
$$
\log|W(r^2+i0)|=m(r)=(1+r)\log(1+r)+(1-r)\log(1-r)-2.
$$
The logarithmic singularity is integrable, so these boundary values follow also by taking the vertical limit under the integral. Now $m'(r)=\log((1+r)/(1-r))>0$. Put $v=1-r$ to obtain
$$
c_n=\frac2{\pi n}\int_0^1(1-v)e^{nm(1-v)}\sin(n\pi v)\,dv .
$$
The weight is positive and strictly decreasing. Pair every positive half-wave with the following negative half-wave by translating by $1/n$. Each pair has positive integral, as does the final unpaired half-wave when present. This proves strict positivity at all orders.

## Convergence and a sharp error estimate

Put $w_0=W(1)=4/e^2$. The integral gives $c_n\le w_0^n/(\pi n)$. Hence the series converges for $w>w_0$. On the real interval $z>1$, $W$ increases analytically from $w_0$ to infinity with positive derivative. Its real analytic inverse agrees with the series near infinity, hence everywhere on that interval. Let $w\downarrow w_0$. Positivity and $Z(w)\to1$ give the first identity below. Differentiating inside the interval gives the second since $W'(z)=W(z)\int_0^1(z-t^2)^{-1}dt\to\infty$ as $z\downarrow1$, so $Z'(w)\to0$. Both passages use monotone convergence on nonnegative sums. For $p_n=c_n/w_0^n$,
$$
\sum_{n\ge1}p_n=2/3-w_0,\qquad \sum_{n\ge1}np_n=w_0 .
$$
In particular with $R_N$ the omitted part of the expansion of $4b^2$,
$$
0<R_N(s)\le e^{-2(N+1)s}\left(2/3-w_0-\sum_{n=1}^N p_n\right).
$$
Equality holds at zero entropy. Multiply this error by $\pi e/2$ for the oscillator energy expression. This bounds the truncation error of the scalar envelope, not the excess kinetic energy of a general state.

## Computing the constants

The same contour at infinity gives
$$
c_n=-\frac1n[x^{n+1}]\exp\left(-n\sum_{k\ge1}\frac{x^k}{k(2k+1)}\right).
$$
For fixed $n$, set $P_0=1$ and $jP_j=-n\sum_{k=1}^j P_{j-k}/(2k+1)$ by differentiation. Then $c_n=-P_{n+1}/n$. The [audit](../python/audit_entropy_inversion.py) evaluates 40 rational coefficients, independently integrates the first eight sine integrals and tests the error estimate at seven occupation numbers.

## Rate at the endpoint

The same sine integral gives $p_n\sim2/(n\log n)^2$. Indeed with $D(v)=m(1)-m(1-v)$ we have
$$
D(v)=\int_0^v\log((2-t)/t)\,dt\ge v\log(1/v)+v .
$$
On $v\ge n^{-1/2}$ the exponential factor after normalization is at most $e^{-\sqrt n}$. On the remaining interval put $r=n\log(n)v$. Then $nD(v)\to r$ for each fixed $r$ since $D(v)=v\log(1/v)+O(v)$, and $nD(v)\ge r/2$. Multiplying the integral for $p_n$ by $(n\log n)^2$ leaves the integrand
$$
2(1-v) r e^{-nD(v)}\frac{\sin(n\pi v)}{n\pi v}
$$
in $dr$. It is dominated by $2r e^{-r/2}$ and tends to $2r e^{-r}$. Integration proves the claim. By integral comparison $R_N(0)\sim2/(N\log^2 N)$. This also identifies the exact radius of convergence in $e^{-2s}$ as one.

## Beyond the oscillator

There is a family of other geometric means with the same positivity property. Replace $t^2$ by $g(t^2)$ for any convex $C^1$ function on $[0,1]$ with $g'(x)>0$ for $x>0$. Then the inverse near infinity still has positive coefficients of every inverse power. Its constant term is $\int_0^1 g(t^2)\,dt$.

Indeed the cut now runs from $g(0)$ to $g(1)$. At $x=g(r^2)$ the phase is unchanged. The log modulus becomes
$$
m(r)+\int_0^1\log\frac{g(r^2)-g(t^2)}{r^2-t^2}\,dt .
$$
For fixed $r>0$ the divided difference extends positively and continuously across $t=r$. It is nondecreasing in $r$ by convexity. Hence the log modulus increases strictly with $r$, and the Jacobian $2rg'(r^2)$ also increases. The same half-wave pairing proves the claim. The same convergence argument applies down to the value of the geometric mean at the right endpoint. Examples include $t^q$ for every real $q\ge2$. This extension is scalar. An application to a different physical spectrum would need its own entropy identity.
