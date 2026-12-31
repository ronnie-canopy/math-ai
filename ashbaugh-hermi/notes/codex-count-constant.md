# The constant in the count and the location of each transition

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for independent review

This continues [the proof by bands](interval-monotonicity.md) and [Theorems 5.4–5.5](../tex/spectral-powers.tex) of the companion. The constant follows from one simple profile. The further corrections and numerical examples are optional.

## Candidate statements

For fixed $0<h<1$ and $m\to\infty$,
$$
 \boxed{\displaystyle
 \frac{2hm}{N_h(m)^2}=\log m+\log\log m+\log(2/h)+2-2\gamma+o(1)}. \tag{1}
$$
Here $\gamma$ is Euler's constant. For $h=e/(6\pi)$ the last constant is $\log(12\pi)+1-2\gamma=3.4752052058\ldots$.

For every such $h$, the bands fail in strict order and one at a time **from $m=400$ onward**, in the sense proved below. The question about earlier powers for general $h$ remains open here. Write $m_j$ for the power at which band $j$ first fails, with the convention that at the contact itself there is equality. For large $j$, let $A>1$ solve
$$
 A-\log A=\log(2j/h)+1-\gamma,\qquad M=\frac{j^2 A}{h},\qquad B=A-1.
$$
The function on the left is strictly increasing above one. Then
$$
 \boxed{\displaystyle m_j=M-\frac{j}{4B}+\frac{B}{2}+
                   \frac{\pi^2/6-1}{4B}+O_h(B^{-2}).} \tag{2}
$$
In particular, stopping after $B/2$ gives an error tending to zero in the power itself. No claim about rounding to the nearest integer for every $j$ follows.

## 1. The band argument for arbitrary fixed shifts

For the companion shift this section may be skipped in favor of Theorem 5.5. For the general case the following are the changes to [Sections 1–5 of the longer proof](interval-monotonicity.md). Use the same notation $D_j=P_j-T_j$, with $y=\tau j^{2m}$, $z=\tau(j+1)^{2m}$, $b=m/j$. Let $m\ge400$, $J=\lfloor\sqrt m\rfloor$. Thus $b\ge20$ and $b^2\ge m$ on the retained bands.

**Short times.** For $r=J+1$ we have
$$
 I_r\le\frac{r}{m+1}\exp((m+1)h/r^2)<.15 .
$$
Use $r\le\sqrt m+1$ and $(m+1)/r^2\le401/400$. The same holds at $m=j^2$ for $r=j$ on entry of each new band. Since $.15<1-e^{-1}$ the short-time argument applies unchanged.

**Ends at levels $r\ge2$.** Both $y=1$ for $j\ge2$ and $1\le z\le b$ for $j\ge1$ are covered by $r=j$ and $r=j+1$ respectively. Put $u=\tau r^{2m}$, so $1\le u\le b$, $m/r\ge b/2$. The trace is below $r-.63$ as before. Put $L=r-1/2$. The phase integral through $L$ is at least
$$
 L-\frac{uL}{m+1}\left(1+\frac{h}{L^2}\right)
       \left(\frac{L^2+h}{r^2}\right)^m .
$$
Indeed use $e^{-t}\ge1-t$ and $x^2\le Lx$. The subtracted term is below $3\exp(-3b/16)<.08$ since $r^2-L^2-h\ge3r/8$, $uL/m\le2$ and $L\ge3/2$. This proves strict positivity.

**Shape and power derivative for $j\ge2$.** On $z\ge b$ the estimates of the trace and the lower bounds from $1\le t\le2$ are independent of $h$. In the upper estimate for $-yP_{j,y}$ replace $.785^m$ by $.89^m$ since $h/j^2\le1/4$. We still have $m(.89)^m+m^{1/m}/1.6<.70$ for $m\ge400$. For the positive part of $P_{j,m}$ on $x\le j/2$, use $-w^m\log w\le(.5)^m$ since $w\le.5$. The resulting bound is still $.051j/m^2$. Thus the only possible failing minimum is in $1/(16b)<y<1/b$, has positive second derivative, and decreases strictly in $m$. For adjacent levels $j,j+1$ with $j\ge2$, the error $y(h/j^2)^m$ in the comparison of the two integrals is at most $4^{-m}$. All other estimates in the order argument are unchanged.

**First band.** For $h\le.145$ the original estimates for $j=1$ and the pair $1,2$ still apply, including positivity for $\tau\ge1$. For $.145<h<1$ combine the first band with all later times, so $y=\tau\ge2^{-2m}$. There is failure at $y=1/(2m)$ by (5.5) with $K=1$, $c=2$, since $(2m)^{1/m}-1+2/m<.145$ at 400 and decreases. On $z\le m$ we have positivity by the end estimate. On $z\ge m$ and $y\le1/(16m)$ we have $D_{1,y}<0$ by the same lower integral bound as before.

For $y\ge1/(16m)$ the function $e^y D_1(m,y)$ is strictly convex. On $1+1/m\le x^2+h\le1+2/m$, a set of length at least $1/(3m)$, we have $1\le(x^2+h)^m-1<7$. This part of the integral contributes at least $e^{-7y}/(3m)$ to the second derivative. Write $r_i=i^{2m}-1$ for $i\ge2$. Since $r_i\ge(i-1)2^{2m-1}$, one has $r_i^2\le e^{yr_i/2}$ (check $2\log r/r$ at $2^{2m-1}$). Hence
$$
 e^{7y}\sum_{i\ge2}r_i^2e^{-yr_i}
 \le\sum_{n\ge1}e^{-n 2^{2m-1}/(64m)}<1/(3m).
$$
The divided difference tends to infinity since $x^2+h<1$ on a set of positive length. Thus there is exactly one negative interval on this extended band. If its left end precedes $1/(16m)$, the strictly decreasing piece joins the negative part in the convex region by continuity. This first band always fails, so no comparison with the second is needed.

This proves the asserted order for $m\ge400$. Indeed every newly entering band starts positive. Each fixed band eventually fails by (5.5), and strict order rules out simultaneous contacts. For the bands already present at 400, the argument concerns only their behavior from that power onward.

## 2. The common profile

Consider $j\asymp_h\sqrt{m/\log m}$. Put
$$
 v=2by,\quad a=hm/j^2,\quad L=\log(2b/v)-\gamma,\qquad
 g_j(m)=\log(2b)+1-\gamma-a.
$$
The possible minimum is in $1/8\le v\le2$. Uniformly on this compact interval we have
$$
 \begin{aligned}
 2b D_j(m,v/(2b))
  &= g_j(m)+v-1-\log v-\frac{v^2}{4b}\\
  &\quad+\frac{Q(L,a)}m+O_h\left(\frac{\log^3 m}{m^2}+\frac1{b^2}\right),\\
 Q(L,a)&=\frac{L^2+\pi^2/6}{4}+\frac{aL}{2}-\frac{a^2}{4}. \tag{3}
 \end{aligned}
$$
The minimum of $v-1-\log v$ is zero at one. This explains the extra $1$ in $g_j$. The term $-\gamma$ is the mean of the log of a mean-one exponential.

To verify (3), let $X$ be exponential of rate $y$, $H=h/j^2=a/m$, and $U=X^{1/(2m)}$. Then
$$
 P_j/j=\mathbb E\sqrt{(U^2-H)_+}
 =\mathbb EU-\tfrac H2\mathbb EU^{-1}
 -\tfrac{H^2}8\mathbb EU^{-3}+O(H^3\mathbb EU^{-5}).
$$
Indeed $\sqrt{(1-r)_+}=1-r/2-r^2/8+O(r^3)$ for every $r\ge0$, using Taylor up to $1/2$ and a direct bound beyond. For fixed $q$,
$$
 \mathbb EU^q=y^{-q/(2m)}\Gamma(1+q/(2m))
 =1+\frac{qL}{2m}+\frac{q^2(L^2+\pi^2/6)}{8m^2}
 +O_q(\log^3 m/m^3).
$$
This follows by expanding the log of Euler's product for $\Gamma(1+x)$, whose first two terms are $-\gamma x+\zeta(2)x^2/2$. The phase part $2m(P_j/j-1)$ therefore equals $L-a+Q/m$ up to the displayed error. The sum differs from $j-1+e^{-y}$ by $O(e^{-b})$, using the two geometric bounds of the band proof and $z\ge e^b/(16b)$. Expand $2b(1-e^{-y})=v-v^2/(4b)+O(b^{-2})$.

Let $H_j$ denote the minimum on this compact $v$ interval. The profile $v-1-\log v$ dominates $(v-1)^2/8$. The other displayed $v$-dependent terms in (3) have Lipschitz constant $O_h(1/b+\log m/m)$. Completing the square and comparing with $v=1$ therefore gives
$$
 2bH_j=g_j(m)-\frac{1}{4b}+\frac{Q(\log(2b)-\gamma,a)}m
       +O_h\left(\frac{\log^3 m}{m^2}+\frac1{b^2}\right). \tag{4}
$$
No derivative of the remainder is needed.

## 3. Counting and rounding

Let $n=N_h(m)$. By Theorem 5.4 both $n$ and $n+1$ are in the range of (3). By band order, $H_n<0\le H_{n+1}$, including at a transition. Formula (4) and $g_{n+1}-g_n=O_h(\log m/n)$ imply $g_n=o(1)$. Setting $d=2hm/n^2$ yields
$$
 d=\log m+\log d+\log(2/h)+2-2\gamma+o(1).
$$
As $d\sim\log m$, this proves (1). One must use both neighboring integers here. Setting the minimum of the last failing band equal to zero at all powers would lose the rounding error.

## 4. Locating a transition

At $m=m_j$ one has $N_h(m)=j-1$, so (4) applies with $H_j=0$. The leading equation $g_j(M)=0$ on its large branch is exactly the equation for $A$ above. Both $M$ and $m_j$ are asymptotic to $j^2\log(j)/h$, by (1) or the defining equations. Since $g'_j(m)=1/m-h/j^2$, formula (4) and the mean value theorem first give $\delta=m_j-M=O_h(j/A)$.

Multiply (4) by $M$, at $m=m_j$. Then $Mg_j(m_j)=-B\delta+O(\delta^2/M)$, and $M/(4b)=j/4+O(j|\delta|/M)$. In the $Q$ term replacing $m_j$ by $M$ costs $O_h(A^2|\delta|/M)$, since both arguments are $O_h(A)$ and their derivatives are $O_h(A/M)$. The multiplied remainder is $O_h(A^3/M+j^2/M)=O_h(1/A)$. At $M$ the arguments are $A-1$ and $A$. Thus
$$
 0=-B\delta-j/4+B^2/2+(\pi^2/6-1)/4+O_h(1/A),
$$
which gives (2).

## 5. Optional numerical check for the companion shift

[check_count_constant.py](../python/check_count_constant.py) encloses three transitions using the exact phase and trace bounds, independently of the asymptotic formula. Its interpretation uses the ordering theorem for $h=e/(6\pi)$.

| $j$ | Strict lower bound on $m_j$ | Strict upper bound | Leading $M$ rounded | Formula (2) without remainder |
|---:|---:|---:|---:|---:|
| 1,000 | 86573289.022777 | 86573289.022778 | 86573305.034625 | 86573289.022870 |
| 10,000 | 10379858207.878102 | 10379858207.878103 | 10379858379.853507 | 10379858207.878164 |
| 100,000 | 1208184371330.818116 | 1208184371330.818117 | 1208184372844.838622 | 1208184371330.818160 |

For each row, use the series proof of [the contact check](interval-monotonicity.md#6-separate-enclosures-of-the-next-powers), now through degree 12. The thirteen-term remainder uses $H=h/j^2<.01$. For $m\ge10^6$ the upper error from the phase is at most $2jyH^m$. Since $b>1000$ and $y>10^{-9}$, $z>2000$ and the trace tails are at most $y/(e^{2b}-1)+1/(e^{2000}-1)$. These errors together are below $10^{-80}$ before multiplication by $2b$. Three samples in $v$ spaced $10^{-10}$ apart give the two secant tests of positivity at the lower power. One central sample gives negativity at the upper power. All samples are in the convex range. The leading equation for $A$ is bracketed separately. The test uses 224-bit balls and no asymptotic error bound as input. The closeness in this table is an observation for these three indices only.
