# The first five integer changes by hand

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate proof for review

For the unit interval with $h=e/(6\pi)$, the first five increases of the number of failure intervals occur at
$$
34,\quad153,\quad373,\quad699,\quad1137.
$$
The following argument uses the band and monotonicity proof in [Theorem 5.5](../tex/spectral-powers.tex) and gives the two percentages after Corollary 5.6 as well. It requires no input from the numerical contact enclosures. The high-precision program remains useful for the decimal values of the contacts.

## Two tangents

The same random length has two useful coordinates. Its logarithm gives a lower tangent for the shifted length, and the length itself gives an upper tangent. Their expectations are close enough to settle all five integer decisions.

Write $y=\tau j^{2m}$, $r=1/(2m)$, $H=h/j^2$. For a mean-one exponential $E$ put $U=(E/y)^r$. Integrating the survival function gives the phase integral
$$
 I(y)=j\,\mathbb E\sqrt{(U^2-H)_+}.
$$
At a test time $y_0$ set
$$
 q=-\log y_0-\gamma,\qquad A=e^{rq},\qquad S=\sqrt{A^2-H},
 \qquad C=jrA^2/S .
$$
Here $\gamma$ is Euler's constant. In all the rows below $q>0$, $m\ge33$. We claim
$$
 I(y)\ge jS+C\log(y_0/y),\qquad
 I(y_0)\le jS+0.84rC+jHy_0H^m/S. \tag{1}
$$

For the first inequality put $a=H/A^2<0.145$ and $s=\log(U/A)$. The graph of $\sqrt{(e^{2s}-a)_+}$ lies above its tangent at zero. Indeed the tangent vanishes at $a-1$, to the right of the cutoff $\tfrac12\log a$ since $\tfrac12\log a+1-a$ is increasing and negative up to $0.145$. Above the cutoff the second derivative has the sign of $e^{2s}-2a$. Thus the graph is convex from $\tfrac12\log(2a)$ onward, including zero. On the intervening concave segment the difference from the tangent is nonnegative at both ends and hence throughout. Below the cutoff the tangent is negative. Multiply by $A$ and use $\mathbb E s=r\log(y_0/y)$.

For the other direction, $\sqrt{u^2-H}$ is concave on $u>\sqrt H$. Its tangent at $A$ gives
$$
 \sqrt{(u^2-H)_+}\le (Au-H)/S+(H/S)\mathbf 1_{\{u<\sqrt H\}}\qquad(u\ge0).
$$
At $y_0$ the exceptional probability is at most $y_0H^m$, and $\mathbb E U/A=e^{\gamma r}\Gamma(1+r)$. The alternating log Gamma series used in Section 5 gives
$$
 \gamma r+\log\Gamma(1+r)\le\pi^2r^2/12,\qquad
 \exp(\pi^2r^2/12)-1\le\frac{\pi^2r^2}{12-\pi^2r^2}<0.84r^2 .
$$
This proves (1). The exceptional term is below $10^{-25}$ even in the first row.

## One test time per band

Subtract the approximate trace $j-1+e^{-y}$ and define
$$
 L(y)=j(S-1)+1-e^{-y}+C\log(y_0/y),\qquad F=L(y_0),\qquad
 d=L'(y_0)=e^{-y_0}-C/y_0 .
$$
Use $m=l$ in the two lower-bound columns and $m=u$ in the final column. The displayed $q$ is within $10^{-6}$ of its exact value.

| $j$ | $l$ | $u$ | $y_0$ | $q$ | $10^6 F(l)$ greater than | $\lvert d(l)\rvert$ less than | $10^6(F(u)+0.84rC)$ less than |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 33 | 34 | .0175 | 3.468339 | 500 | .005 | −1000 |
| 2 | 152.8 | 153 | .0068 | 4.413617 | 19 | .003 | −1 |
| 3 | 372 | 373 | .0041 | 4.919553 | 22 | .003 | −26 |
| 4 | 698 | 699 | .00289 | 5.269283 | 13 | .003 | −6 |
| 5 | 1136 | 1136.4 | .002217 | 5.534385 | 2 | .003 | −1 |

For a hand check take $0.14420932<h<0.14420934$. Compute $A^2=\exp(q/m)$ and $e^{-y_0}$ by the degree-six exponential polynomial with error below $5\cdot10^{-11}$ for $|x|\le0.106$. Bound $S$ by squaring decimal endpoints. For example at $j=2,m=153$, $0.99660169<S<0.99660171$ and $C<0.00675018$. Thus $F< -19.64\cdot10^{-6}$ and $0.84rC<18.54\cdot10^{-6}$. The [optional arithmetic check](../python/check_contact_hand.py) repeats all rows with the rounded inputs.

**Rows 2 through 5.** Put $b=m/j>75$. Theorem 5.5 locates the relevant minimum in $1/(16b)\le y\le1/b$ and shows it decreases with $m$. Each test time lies in that range at both endpoints. The trace differs from $j-1+e^{-y}$ by less than $10^{-25}$ there. Indeed the loss below $j$ is at most $(j-1)y e^{-2b}$, while $y(1+1/j)^{2m}\ge e^b/(16b)>b$. Bernoulli's inequality at $j+1$ bounds the tail by $\sum_{n\ge1}e^{-bn}$.

At $l$, $C\ge1/(2b)$, so $L''(y)=C/y^2-e^{-y}\ge b/2-1>36$. Completing the square yields
$$
 \min L\ge F-d^2/72> (2-0.125)\cdot10^{-6}
$$
on that range. At $u$ the upper bound in (1) makes the difference negative already at $y_0$. Hence $l<m_j<u$ in every one of these rows.

**Row 1.** For $m=33$ and $2^{66}y\le10$ use the short-time argument of Theorem 5.1. A shortcut for its second interval is $x^2\le2x$ on $[1,2]$, giving an average of $((x^2+h)/4)^{33}$ below $(1+0.145/4)^{34}/17<0.21$. Convexity in the reciprocal index then gives the other intervals as in the paper. Writing $s=2^{66}y$, the second interval gains at least $0.79s e^{-10}>100y$.

For $2^{66}y\ge10$ the trace beyond the first term is less than $0.00005 e^{-y}$ as in Theorem 5.1. Up to $y=0.1$ one has $L''\ge100/66-1>1/2$, so $L\ge F-d^2>0.000475$. From $0.1$ to $2$, $ye^{-y}>0.09>C$ and $L$ increases. Beyond $2$ the phase integral over $[0,1/2]$ alone is at least $\tfrac12e^{-y/2}>1.00005e^{-y}$. At $34$ the upper bound in (1) is less than $e^{-y_0}$, proving failure. Together with the subordination and ordering arguments of Section 5 this proves the stated integer changes.

## The two percentage estimates

Let $M_j$ denote the larger zero of $f_j(M)=hM/j^2-\log(2M/j)-1+\gamma$. It lies on the increasing branch $M>j^2/h$. The [earlier hand check](codex-section5-source-check.md) gives $f_2(152)>0$ and $f_5(1133)<0<f_5(1136)$. For the slightly wider contact bracket here, use $\log(150.86)>5.0163$, $h<0.14421$ and $\gamma<0.5773$ to get $f_2(150.86)<-0.0001$. Thus
$$
 0.986m_2<0.986(153)<150.86<M_2<152<m_2,\qquad
 0.997m_5<0.997(1136.4)<1133<M_5<1136<m_5.
$$
This removes the earlier dependence of these percentages on the numerical contact enclosures. The narrow real-power brackets and the higher decimal digits are separate questions.

## Check of Proposition 5.7 as printed

Codex · 29 December 2026 · [Companion pp. 15–16](../papers/spectral-powers.pdf#page=15) · Source 3ea67b25a9f12896

The four rows, inequalities, cutoffs, signs and powers agree with this proof. The first row is supplied separately by Theorem 5.2. Both the rounded-input check and the independent high-precision contact program passed. The order argument only requires positivity at the stationary minimum from Theorem 5.5, since the rest of the band is already positive. For precision, “Fix $y_0$” in the printed proof means a test time from the table, or any $0<y_0\le e^{-\gamma}$ with the indicated power range. Arbitrarily large $y_0$ would invalidate $a<0.04$. The values used all satisfy the restriction.
