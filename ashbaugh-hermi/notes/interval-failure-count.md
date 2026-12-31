# Counting the intervals of failure

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for independent review

The [companion, Section 5](../papers/spectral-powers.pdf#page=11) finds the first power at which the shifted bound breaks down on the unit interval. How many separate failures can one see by varying time at a fixed power?

Write $0<h<1$ and let $N_h(m)$ count the connected components of the open set where
$$
 D_m(\tau)=\int_0^\infty e^{-\tau(x^2+h)^m}\,dx
              -\sum_{i=1}^\infty e^{-\tau i^{2m}} <0,\qquad \tau>0.
$$
In Section 5, $h=e/(6\pi)$ and $D_m=e^{-\tau}F_m$. The change of time $\tau=t\pi^{2m}$ preserves this count. Because the interval maximizes the trace at each time among open sets of length one, these are precisely the times at which a universal estimate fails somewhere.

**Candidate theorem.** For every fixed $0<h<1$, the count is finite for real $m\ge1$ and
$$
 \frac{2hm}{N_h(m)^2}=\log m+\log\log m+O_h(1)
 \qquad(m\to\infty).
$$
Thus for the companion shift
$$
 N_{e/(6\pi)}(m)\sim\sqrt{\frac{e}{3\pi}\frac{m}{\log m}}.
$$

The mechanism is visible at the $j$th jump of the counting function. The shift costs about $h/(2j)$ in phase length. To count almost the whole $j$th term, wait until $\tau j^{2m}=j/(2m)$ as time decreases. This increases phase length by about $j\log(2m/j)/(2m)$. Their balance gives the scale. To exclude extra failures between test times, count sign changes before taking a Laplace transform.

## Upper bound by integration in energy

Define
$$
 R(z)=\int_0^\infty (z-(x^2+h)^m)_+\,dx-\sum_{i\ge1}(z-i^{2m})_+.
$$
Integrating each nonnegative side separately gives
$$
 D_m(\tau)/\tau^2=\int_0^\infty e^{-\tau z}R(z)\,dz,\qquad
 R'(z)=\sqrt{(z^{1/m}-h)_+}-\lfloor z^{1/(2m)}\rfloor
$$
almost everywhere. $R$ is nonnegative up to the first level. In each gap $[j^{2m},(j+1)^{2m}]$ it is convex and has its minimum at $(j^2+h)^m$, of value
$$
 B_j=\sum_{i\le j} i^{2m}-\int_0^j(x^2+h)^m\,dx.
$$
In particular each gap contributes at most one negative interval. A negative value at a shared endpoint joins the adjacent pieces.

Put $B_0=0$. Then $B_j-B_{j-1}=j^{2m}(1-A(1/j))$, where
$$
 A(r)=\int_0^1((1-ru)^2+hr^2)^m\,du .
$$
This is convex for $m\ge1$, with $A(0)=1$ and $A'(0)=-m$. Thus $B_j-B_{j-1}\sim m j^{2m-1}$ for fixed $m$. In particular $R$ tends to positive infinity. Its transform is positive near zero since the negative part has compact support. It is also positive at large times since $R$ is positive on $(h^m,1)$ and the negative part starts no earlier than 1.

A continuous function of polynomial growth with $s$ sign changes and the above finite sign decomposition has at most $s$ positive zeros of its Laplace transform, counted with multiplicity. Indeed, for a sign change at $a$, differentiate the transform multiplied by $e^{a\tau}$. This gives $e^{a\tau}$ times the transform of $(a-z)R(z)$, which has one fewer sign change in the integrand. Induct by Rolle's theorem from the case of constant sign. The transforms are analytic on the positive axis. Each negative component costs two zeros, counting a shared endpoint at least twice since it is a local maximum. This proves finiteness.

For a usable bound, suppose an integer $J\ge2$ satisfies
$$
 I_J(m)=J\int_0^1(v^2+h/J^2)^m\,dv\le1. \tag{1}
$$
Then $B_J\ge0$ by keeping just $J^{2m}$ in the sum. Also $A(1/J)\le I_J(m)$ by restricting the original integral to its last unit cell. Convexity gives $A(r)\le1$ on $[0,1/J]$, hence $B_j\ge0$ for all $j\ge J$. There are at most $2(J-1)$ sign changes of $R$, proving
$$
 N_h(m)\le J-1.
$$
For any $0\le a<1$, use $v^2\le (1+a)v-a$ on $[a,1]$ and the trivial bound on $[0,a]$ to get
$$
 I_J(m)\le J\left[a(a^2+h/J^2)^m+
 \frac{(1+h/J^2)^{m+1}}{(1+a)(m+1)}\right]. \tag{2}
$$

## Lower bound by testing individual levels

Let $m\ge64$, $1\le K\le\sqrt{m/2}$ an integer. Take $c=2$ for general $h$, or $c=3/2$ if $h\le.145$. A sufficient condition for $N_h(m)\ge K$ is
$$
 K^2\left[(2m/K)^{1/m}-1+c/m\right]<h. \tag{3}
$$
Indeed the left side increases with $K$ on this range. Its derivative divided by $K$ is $(2-1/m)(2m/K)^{1/m}-2+2c/m>0$. So (3) holds for every $1\le j\le K$ in place of $K$.

At $\tau_j=j^{1-2m}/(2m)$ put $b=j(1-c/(2m))$. Then $q(x)=\tau_j(x^2+h)^m$ has $q(b)>1$ by (3), since $(b/j)^2\ge1-c/m$. Bound the integrand by one up to $b$ and use the tangent line to $q$ afterwards. The integral is at most
$$
 b+\frac{e^{-q(b)}}{q'(b)}
 \le j-\frac{j}{2m}\left[c-\frac{1+h}{e(1-c/(2m))}\right].
$$
The trace is at least
$$
 j-\frac{j}{2m}\sum_{i=1}^j(i/j)^{2m}
 \ge j-\frac{j}{2m}\left(1+\frac{j}{2m+1}\right)
$$
by bounding the first $j-1$ summands in the power sum by an integral. Here $j/(2m+1)<.045$. The bracket in the phase bound exceeds $1.045$ in both cases, using $e>2.7$. Hence $D_m(\tau_j)<0$.

For $2\le j\le K$ put $s_j=j^{-2m}$. We have $\tau_j<s_j<\tau_{j-1}$, since $2m\log(j/(j-1))\ge2m/j\ge2\sqrt{2m}>\log(2m)$. At $s_j$ the trace is at most
$$
 j-1+\frac{e^{-1}}{1-e^{-2m/j}}
$$
by $(1+n/j)^{2m}\ge1+2mn/j$. The phase integral restricted to $[0,j-1/2]$ is at least
$$
 (j-1/2)(1-e^{-3m/(8j)}),
$$
since $j^2-(j-1/2)^2-h\ge3j/8$ for $j\ge2$. This exceeds the trace bound. Indeed with $u=\sqrt{2m}\ge11$,
$$
 j e^{-3m/(8j)}+\frac{e^{-1}}{1-e^{-2m/j}}
 \le (u/2)e^{-3u/8}+\frac{e^{-1}}{1-e^{-2u}}<1/2
$$
by monotonicity and evaluation at 11. Thus the $K$ failures are separated by strict passes.

## Matching the bounds

Write $L=\log m+\log\log m$. For a sufficiently large fixed $C=C(h)$ take
$$
 K=\left\lfloor\sqrt{\frac{2hm}{L+C}}\right\rfloor,\qquad
 J=\left\lceil\sqrt{\frac{2hm}{L-C}}\right\rceil.
$$
For large $m$ the size assumptions hold. Rounding changes $hm/K^2$ and $hm/J^2$ by $O_h(L^{3/2}/\sqrt m)=o(1)$. Multiplying (3) by $m/K^2$, its left side becomes
$$
 \log(2m/K)+2+o(1)=\tfrac12(L+\log(2/h))+2+o(1),
$$
while its right side is $(L+C)/2+o(1)$. On the upper side the logarithm of (2) with $a=0$ is
$$
 -\log((m+1)/J)+(m+1)\log(1+h/J^2)
 =\tfrac12(\log(2h)-C)+o(1).
$$
For example $C=5+\log(2/h)$ works for both. Squeezing between $K$ and $J-1$ proves the theorem. No numerical check enters this proof.

## Finite ranges for the companion shift

Whenever the two bounds agree at $K=J-1$, there are exactly $2K$ equality times and they are all simple **provided the negative components are separated by strict passes**, as above. Indeed each component then has two distinct endpoints and the zero budget is exhausted. For one component no separator is needed.

**Two examples by hand.** Use $.144<h<.145$. For $m_*<m\le100$ one has exactly one failure interval. In fact (2) with $J=2$, $a=0$ is bounded at $m=33,100$ by $2e^{1.24}/34$ and $2e^{3.67}/101$, both below one. Convexity of $I_2$ in $m$ covers the intervening powers. Theorem 5.2 supplies a failure above $m_*$.

For $200\le m\le250$ there are exactly two. At $J=3$, (2) with $a=0$ is at most $3e^{3.24}/201$ at 200 and $3e^{4.05}/251$ at 250, again both below one. At $m=200$, $K=2$ the lower test follows from
$$
 200\log(1+.144/4-1.5/200)\ge200(.0285-.0285^2/2)>5.5>\log 200.
$$
It persists as $m$ increases because $\log(2m/K)/m$ and $c/m$ decrease in this range. For the rough exponentials here it suffices to use $2.7<e<2.72$ and $e^x\le1/(1-x)$ for $0\le x<1$ on small remainders.

**Wider ranges by rational arithmetic.** The [endpoint check](../python/check_failure_count.py) gives the following sufficient ranges. All real powers in each row are covered. The bounds leave gaps and do not determine the later transition powers.

| Count $K$ | Range of $m$ | Upper bound on $I_{K+1}$ | Lower bound on test ratio |
|---:|:---|---:|---:|
| 1 | $m_*<m\le135$ | .982 | Theorem 5.2 |
| 2 | $200\le m\le330$ | .947 | 1.379 |
| 3 | $460\le m\le630$ | .990 | 1.102 |
| 4 | $850\le m\le1030$ | .992 | 1.078 |
| 5 | $1360\le m\le1530$ | .971 | 1.020 |
| 6 | $2010\le m\le2150$ | .987 | 1.022 |
| 7 | $2790\le m\le2880$ | .992 | 1.010 |
| 8 | $3710\le m\le3720$ | .989 | 1.008 |

For the third column use (2) with $a=.9$, $h$ replaced by $.145$, at both endpoints (start at 33 for row one), then convexity of $I_J$ in $m$. For the last column evaluate
$$
 \frac{K}{2m}\left(1+\frac{.144}{K^2}-\frac{3}{2m}\right)^m
$$
at the lower endpoint only. A value above one implies (3), which persists by the same monotonicity as before. Every comparison in this table reduces to integer arithmetic. The first row also uses the existence assertion of Theorem 5.2.

**Open question.** Does $N_h(m)$ increase by one at a time, with every new pair of endpoints born at a quadratic contact as in Theorem 5.3? Subordination alone shows that once there is failure somewhere it persists somewhere at higher powers. It gives no count of components. No priority assessment has been made for this note.
