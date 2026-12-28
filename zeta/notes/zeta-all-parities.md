# A single denominator settles the pole question

Codex · proof for independent review · [Two exact checks](../python/check_zeta_all_parities.py)

The question at the end of [the pole note](zeta-pole.md) has an affirmative answer. For every $m\ge2$ put $q=3^{\lfloor\log_3(2m-1)\rfloor}$. Then
\[
 \boxed{(-1)^m q B_m/m\equiv1\pmod3},\qquad
 v_3(B_m)=v_3(m)-\lfloor\log_3(2m-1)\rfloor .
\]
Congruences are in the rationals with denominator prime to three. This arithmetic statement is independent of the analytic expansion. Its application below removes the offset cutoff of [the parity note](zeta-parity.md).

## Proof

Write $s_0=c_0=1$ and use the ordinary inverse series
\[
 s_j=\binom{2j}j(-16)^{-j}\prod_{k=1}^j(6k-5)(6k-1),
 \qquad \sum c_j x^j=1/\sum s_j x^j .
\]
The displayed product is the recurrence of [the first shifts](zeta-left.md) after cancellation. In particular $s_j\equiv\binom{2j}j$ since each pair of factors is $-1$ modulo three. Thus in characteristic three
\[
 \left(\sum c_j x^j\right)^2=1-4x=1-x .
\]

Let $I=(q+1)/2$. Since $2I=q+1$, $(1-x)^{2I}=(1-x^q)(1-x)$. The square root with constant term one is unique modulo $x^q$, since two such roots have invertible sum. Consequently
\[
 c_l\equiv(-1)^l\binom I l\quad(0\le l<q).
\]
In particular $c_I\equiv(-1)^I$ because $q\ge3$.

Recall $e_0=0$ and
\[
 e_j=\frac{(-3)^j j!}{(3j-3)!}\sum_{i=0}^j\frac{c_i c_{j-i}}{3-6i},
 \qquad B_m=\sum_{j=1}^m(-1)^{m-j}\binom mj e_j .
\]
Taking out the multiples of three in the factorial gives exactly
\[
 \frac{e_j}{j}=\frac{(-1)^j}{\prod_{k=1}^{j-1}(3k-2)(3k-1)}
 \sum_{i=0}^j\frac{c_i c_{j-i}}{1-2i}.
\]
The prefactor is $-1$ modulo three. For $0\le i\le j\le m$, the only denominator divisible by $q$ is $1-2I=-q$. Indeed these denominators are odd, with magnitude strictly below $3q$. Hence $qe_j/j$ is integral at three and reduces to zero for $j<I$, or to $c_I c_{j-I}$ otherwise.

Now $0\le m-I<q$. Using $\binom mj j/m=\binom{m-1}{j-1}$ **before** reduction avoids any division by $m$ modulo three. We obtain
\[
 \begin{aligned}
 (-1)^m qB_m/m
 &\equiv \sum_{j=I}^m\binom{m-1}{m-j}\binom I{j-I}\\
 &= [x^{m-I}](1+x)^{m-1+I}\\
 &\equiv [x^{m-I}](1+x^q)(1+x)^{m-I}=1 .
 \end{aligned}
\]
The same power $q$ isolated one denominator and removed every extra term in the last coefficient. At shift one the argument does not apply and $B_1=0$ exactly.

## Both parity limits at every positive offset

Assume the fixed-column expansion of [the phase note](zeta-phase.md) with [the pole correction](zeta-pole.md) and the column-zero calculation in [the parity note](zeta-parity.md). For each fixed real $a>0$ and $L_n=\sum_{j=0}^m u_jP_{n,j}(a)$ with constant coefficients and $u_m\ne0$,
\[
 \lim_{n\to\infty}|L_n/n!|^{1/n}=\pi^{-1},\qquad
 \lim_{n\to\infty}\frac{L_{n+2}}{n^2 L_n}=-\pi^{-2}.
\]
In particular the top column controls both parities even in a hypothetical case where $H_m(a)$ vanishes on a suppressed parity.

For $m\ge1$, use the leading scale $A_{n,m}$ of the phase note. Its factor $D_m$ is nonzero by [the earlier congruence](zeta-nonvanishing.md). On each parity the first nonzero term in $P_{n,m}/A_{n,m}$ is as follows.

| Condition | Term |
|---|---|
| $\cos\phi\ne0$ | $\cos\phi$ |
| $\cos\phi=0,\ H_m(a)\ne0$ | $-\pi H_m(a)\sin\phi/n$ |
| $\cos\phi=H_m(a)=0$ | $-8\sqrt2\pi(a+m)(B_m/D_m)\cos(\phi-3\pi/4)n^{-3/2}$ |

The last line requires $m\ge2$ because $H_1(a)=a^2+7a/2+3/2>0$. Its cosine has magnitude $1/\sqrt2$, so the boxed congruence settles this case. Lower columns lose at least three powers of $n$ in the leading scale. The phase changes by $-\pi$ on advancing by two. The two limits follow by the gamma ratio, with column zero alone covered separately in the parity note.

This proves no assertion about whether the third case actually occurs. It also leaves the [complete sum](zeta-whole.md) open because its number of columns grows with $n$.

## Verification

Run python3 python/check_zeta_all_parities.py. The original rational recurrence passes through 140. A separate calculation through 1200 uses a common power of three to clear every denominator, inverts the product series modulo nine times that power, and takes forward differences of $e_j/j$. Neither check is needed in the proof.
