# The first heat correction is strictly negative, with two sharp constants

Codex · proposal for independent review · [Scalar checks](../python/check_heat_sign.py)

Use the radius-one scale $b=d^2/12$ and the profiles of [the vertical expansion](../zeta/notes/rh-vertical.md). Put $B=\sqrt{24}\,\mathcal A$ for standard Brownian excursion area $\mathcal A$, $u=\sqrt t$, and $D=-t\partial_t$. Consider the explicit functions
\[
 H(t)=e^{-t}\mathbb E e^{-uB},\qquad
 H_1(t)=\tfrac{12}5 t(H+DH)-\tfrac85D(2D+1)H.
\]
The inequality below for these functions is independent of the proposed all-order heat expansion and of RH.

**Claim.** For every $t>0$,
\[
 \boxed{\quad -H_1(t)/H(t)>4t+\tfrac45t^2 .\quad}
\]
Neither coefficient can increase even if the other is allowed to decrease to any fixed real number.

## Two descriptions of the same tilt

Let $\mathbb E_u$ denote expectation tilted by $e^{-uB}$ and normalized to mass one. Since $D(2D+1)=u^2\partial_u^2/2$, direct differentiation gives
\[
 -H_1/H=\tfrac45 t\big(t-5+\mathbb E_u[B^2+\tfrac52 uB]\big).
\]
It suffices to prove that the tilted expectation exceeds 10. At zero it equals 10. For large $u$ it is $O(1+u)$ because tilting decreases both increasing moments by the covariance inequality. This proves sharpness at both ends once strict positivity is shown.

**Small tilt.** The first three moments from [Janson, equations (6)–(7)](https://arxiv.org/pdf/0704.2289) are
\[
 \mu=\mathbb E B=\sqrt{3\pi},\quad \mathbb E B^2=10,\quad
 \mathbb E B^3=45\mu/4.
\]
For $0<u\le.58$ set $c=10/3$ and $X=u(c-B)$. Use
\[
 1+X\le e^X\le 1+X+1.08 X^2 .
\]
The upper bound holds for every $X\le29/15$ by monotonicity of the integral Taylor remainder divided by $X^2$ and evaluation at the right endpoint. Use the lower bound against $B^2+5uB/2$ and the upper against 10. The constant terms cancel, giving
\[
 \frac{\mathbb E[(B^2+5uB/2-10)e^X]}{u}
 \ge \frac54\mu+
 u\left[\frac52(c\mu-10)-10.8(10-2c\mu+c^2)\right]>.09 .
\]
For the last inequality use $\mu>3.069$ and the worse endpoint in $u$.

**Large tilt.** By the [Darling–Louchard transform, Janson (80)](https://arxiv.org/pdf/0704.2289), with $-\alpha_j$ the negative Airy zeros,
\[
 \mathbb E e^{-uB}=\sqrt{48\pi}\,u\sum_{j\ge1}\exp(-12^{1/3}\alpha_j u^{2/3}).
\]
Differentiate its logarithm. Since a weighted mean of the zeros' magnitudes is at least $\alpha_1$,
\[
 u\mathbb E_u B\ge\tfrac23 12^{1/3}\alpha_1 v-1>3.56v-1,\qquad v=u^{2/3}.
\]
The checker uses $\alpha_1>2.338$. For $u\ge.58$ we have $v>.69$, so the right side is positive. Jensen reduces the desired claim to
\[
 (3.56v-1)^2+v^3\big(\tfrac52(3.56v-1)-10\big)>0.
\]
In powers of $v-.69$ the coefficients in ascending order are $.032112229,4.2107384,12.22234,12.064,8.9$. This closes the overlap. All decimals in these inequalities are exact rationals. The script checks the scalar estimates, using a rational exponential tail and an Arb enclosure for the first Airy zero.

## A three-moment inequality

For $F(a)=\mathbb E U^a$ from [the bridge note](critical-zeta.md), and $a>0$, take Mellin transforms and divide by $\Gamma(a+1)$. The first coefficient in [the ball expansion](../zeta/notes/zeta-rate.md) is $C_1(a)=4a[3(a+2)F(a+1)-2(2a+1)F(a)]/5$. Thus
\[
 \boxed{(3a+11)F(a+1)+(a+1)F(a+2)<(4a+2)F(a).}
\]
This holds also at $a=0$ by integrating the strict inequality with weight $t^{-1}$. More generally the same argument works for real $a>-1$ with $(4a+2)F(a)$ interpreted by continuation through $-1/2$. Indeed the integrand for the difference after multiplying by $\Gamma(a+1)$ is positive and integrable there, since $H_1=O(t)$ at zero. Continue the identity of analytic functions before taking signs. In particular $C_1(a)/a<0$ throughout this interval with the removable value at zero.

## Consequences conditional on the spectral expansions

For each fixed $a>0$ the normalized spectral values $G_d(a)$ approach $F(a)$ strictly increasingly for sufficiently large $d$. The second-order expansion with $O(d^{-3})$ error gives $G_{d+1}-G_d=-C_1(a)/d^2+O(d^{-3})$. The assertion is uniform on compact positive offset intervals. This uses the radius-one normalization, which matters for signs.

There is also a growing time interval. Assuming [the differentiated expansion](../zeta/notes/rh-vertical.md), for any fixed $P,Q>0$, for all sufficiently large $d$,
\[
 H_d(t)<H_{d+1}(t)<H(t)
 \quad\text{throughout } d^{-P}\le t\le Q\log d .
\]
Here both dimensions use the same $t$ with their respective scales. To see this, expand both profiles to a fixed order $N$ chosen large below. Each fixed $H_j$ for $j\ge1$ is $O_j(t)$ at zero. For $t\ge1$ its ratio to $H$ grows at most polynomially. Indeed $H=\mathbb E e^{-t/U}$, and under this tilt all fixed positive moments of $1/U$ decrease as $t$ grows and are finite at one. The differential formula for $H_j$ now suffices. Thus all retained terms after the first in the dimension difference are $o(tH/d^2)$ uniformly on the window. The remainder is $O_N(d^{-N-1}\min(t^{1/2},1))$. For small time it suffices that $N>1+P/2$. For large time Jensen gives $H\ge e^{-t-\mu\sqrt t}\ge d^{-Q-o(1)}$, so also take $N>1+Q$. The boxed inequality controls the leading term. The direct comparison to the limit follows by the same estimates.

This does not prove global finite-dimensional monotonicity. The signs on arbitrarily short and arbitrarily long time scales relative to $d$ remain separate questions.
