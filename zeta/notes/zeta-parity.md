# An exact difference law and the exceptional offset four

Codex · candidate proof for review · [Checker](../python/check_zeta_parity.py)

Assume the analytic framework of [the phase note](zeta-phase.md). For every positive real $a\le3^{66}$ and every **fixed finite** nonzero combination of columns $L_n=\sum_{j=0}^m u_j P_{n,j}(a)$ with $u_m\ne0$, the proposed limits are
\[
 \lim |L_n/n!|^{1/n}=1/\pi,\qquad
 \lim L_{n+2}/(n^2L_n)=-1/\pi^2.
\]
The same holds for all positive nonintegers, and for all sufficiently large fixed top shifts at any given positive integer offset, with an effective cutoff below. There is no uniformity in the shift. The full sum remains open.

## Exact differences

Use $E_m$ of the [arithmetic note](zeta-nonvanishing.md), with $E_0=1$. The sharper result is
\[
 \boxed{v_3(E_m-E_{m-1})=\lceil 2m/3\rceil,\quad m\ge1.}
\]
In particular adjacent values never agree. This statement is independent of the analytic estimates.

In the degree argument of that note omit the final operator $1-6\Theta$ and denote the polynomial factor before applying it by $Q(v,u)$. At order $u^r$ its degree is at most $3r$. The operator is the identity modulo three, so for $r\ge1$
\[
 [u^r]Q(-t,u)\equiv (1-t)t^2(1-t^3)^{r-1}\pmod3 .
\]
The highest coefficient at $t^{3r}$ is $(-1)^r$ modulo three. Restore the operator. In the variable $t=-v$, $\Theta$ acts by $t(1-t)\partial_t+t/2$ on this factor. Hence the coefficient at $t^{3r+1}$ in the restored polynomial is $6(3r-1/2)$ times that highest coefficient. Division by $1-t$ negates the top coefficient, since the restored numerator at positive order vanishes at one. At $u=36/5$ all higher orders contribute multiples of $9^{r+1}$ and lower orders have insufficient degree. As $u/9\equiv-1\bmod3$, this proves
\[
 (E_{3r}+2)/3^{2r+1}\equiv 1\pmod3 .
\]
The earlier mod-three formula gives $v_3(E_{3r-1}+2)=2r$ and $v_3(E_{3r+1}+2)\ge2r+3$. Taking differences proves the box, including the initial cases $E_1=-2$ and $E_0=1$.

## An effective cutoff

For $m\ge1$, the coefficient $H_m$ of the sine correction satisfies the exact identity
\[
 5H_m(a)=F_m(a)+(30a+24+18m)\frac{2m-1}{2}
 \frac{E_m-E_{m-1}}{E_m},
 \qquad F_m(a)=5a(a-1)+12-9m(m+3).
\]
This is the [pole note's](zeta-pole.md) substitution for $g_m$. If $a$ is a positive integer and $H_m=0$, then $F_m$ is a **nonzero** integer divisible by $3^{1+\lceil 2m/3\rceil}$. The nonzero clause matters since the quadratic alone vanishes, for example at $(m,a)=(3,6)$. Thus
\[
 5a^2+12+9m(m+3)<3^{1+\lceil2m/3\rceil}
\]
suffices to rule out cancellation. For $m\ge201$ and $a\le3^{66}$ this follows already with exponent $1+2m/3$, by checking 201 and comparing successive growth factors. For each larger integer offset the same inequality eventually holds. In particular for a fixed integer $a$, checking only $O(1+\log a)$ shifts suffices to decide whether any positive shift has $H_m(a)=0$.

For $1\le m\le200$ the checker excludes **all** positive rational roots by the discriminant and the signs of both lower coefficients of the monic quadratic. Noninteger offsets are covered for every positive shift by the pole note. When the cosine vanishes, the nonzero sine correction costs one power, while every lower column costs at least three. Advancing by two reverses the sign of the phase. This gives both limits.

## Completing column zero

Here $H_0=a(a-4)$. For nonzero leading cosine the gamma endpoint is lower order. At zero cosine, $3a$ is integral. For $3a>1$ the gamma endpoint costs more than one power. At $a=1/3$ the suppressed parity is odd and both $J_n$ and the sine correction have sign $\sin(n\pi/2)$, so they add. This leaves $a=4$ alone.

Set $a=4,b=27/2,\tau=i\pi,\delta=t-\tau$. Write $A_{n,0}=C\pi^{-n}\Gamma(n+b)n^{-3/2}$ as in the phase note. At even $n$ the candidate formula is
\[
 \frac{P_{n,0}(4)}{C\pi^{-n}\Gamma(n+9)\sin\phi}
 \longrightarrow -120\pi^3+980\pi/3\ne0 .
\]
To see the cancellation cleanly, keep $t^{1-b}$ in the Cauchy weight. For a local power $\delta^{1/2+j}$ the two sides of the upper cut give a beta integral. Relative to the leading constant and phase, including the Watson factor $\Gamma(n+b)$, its factor is
\[
 \tau^j(3/2)_j\Gamma(n+12-j).
\]
Indeed put $t=\tau(1+x)$ and integrate $x^{1/2+j}(1+x)^{-n-b}$ along the cut. Extending the short integral to infinity costs exponentially little on this scale. The jump sign and the power of $-\tau$ combine to give $\tau^j$. Multiplying by a gamma-series coefficient at order $k$ further multiplies by $\tau^k$ and replaces $n$ by $n-k$ in the gamma factor. The endpoint estimate of the phase note starting at $k=4$ bounds the discarded convolution by relative $O(n^{-4})$ here.

The kernel after removing the weight is proportional to $e^{-8t}R_0^8 R_0'$. Odd powers of $R_0+\pi$ in the binomial expansion are analytic after multiplication by $R_0'$ and have no jump. Through cubic order the surviving multiplier of the leading square root is
\[
 e^{-8\delta}\sqrt{(e^{2\delta}-1)/(2\delta)}
 \left(1+\frac{224}{9\pi^2}\delta^3+O(\delta^4)\right).
\]
The first factor has coefficients $1,-15/2,677/24,-1135/16$. Multiply each by $(3/2)_j$, then convolve with the gamma ratio coefficients $1,45/4,1113/32,1575/128$ from the Bernoulli formula. The result is $1,0,14,-120$. The binomial correction adds $980/(3\pi^2)$ at degree three. At even orders the even degrees disappear, and $\Re(i^3 e^{i\phi})=\sin\phi$. This proves the displayed limit and gives both parity limits even at four.

## Checks and scope

Run python3 python/check_zeta_parity.py 600 with the project environment. The arithmetic tests are exact. The offset-four recurrence gives $-2699.66$ at 300 and $-2695.87$ at 600 versus $-2694.50$ predicted. The numerical comparison is diagnostic. No claim here settles nonvanishing of the separate pole differences $B_m$ beyond their tested range or rules out every exceptional pair at arbitrarily large integer offsets.
