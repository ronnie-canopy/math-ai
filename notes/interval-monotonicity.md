# The failure intervals appear one at a time

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for independent review

This addresses the question after [Theorem 5.4](../papers/spectral-powers.pdf#page=13). Let $h=e/(6\pi)$ and use $\Delta_m$ and $N_h(m)$ from that theorem.

**Proposed theorem.** There are strictly increasing powers $m_1=m_*<m_2<\cdots$ tending to infinity such that
$$
 N_h(m)=\#\{j:m_j<m\}\qquad (m>0).
$$
At every $m_j$ a single quadratic contact creates a new interval. Its length in time grows as a positive constant times $\sqrt{m-m_j}$ just above the transition. In particular the count is nondecreasing. This concerns the companion shift. The estimates below do not settle the question for all $0<h<1$.

The idea is to give each spectral level its own interval of times. Between levels the trace is too flat to cause a second minimum. At the one possible minimum, increasing the power decreases the difference. Comparing adjacent levels then orders the contacts.

## 1. Which times need attention?

Theorems 5.2–5.4 settle the count through $m=100$ and the first contact. Henceforth let $m\ge100$ and put
$$
 J=\left\lfloor\min(m/20,\sqrt m)\right\rfloor .
$$
For $r=J+1$, the test from (5.3)–(5.4) gives
$$
 I_r\le \frac{r}{m+1}\exp((m+1)h/r^2)<.12 .
$$
Indeed $r\le .06m$, $r>\min(m/20,\sqrt m)$ and $(m+1)/r^2\le4.04$. The same estimate holds at $r=j$ when a new level enters the range $j\le J$ at $m=\max(20j,j^2)\ge100$.

Whenever $I_r<.12$, $\Delta_m>0$ for $0<\tau\le r^{-2m}$. Write $y=\tau r^{2m}\le1$. The integral through $r$ is at least $r-yI_r$, whereas the first $r$ summands total at most $r-1+e^{-y}\le r-(1-e^{-1})y$. On each subsequent unit cell Jensen applies by the convexity argument for $A$ in Theorem 5.4. For $\tau\ge1$ the integral on $[0,.8]$ alone is at least $.8e^{-.01\tau}$, while the trace is at most $e^{-\tau}/(1-e^{-3\tau})$. Thus only the following disjoint bands remain, with their endpoints included for convenience:
$$
 (j+1)^{-2m}\le\tau\le j^{-2m},\qquad 1\le j\le J .
$$
Use $b=m/j\ge20$, so $j\le b$, and $y=\tau j^{2m}$, $z=\tau(j+1)^{2m}$. Put
$$
 w=(x^2+h)/j^2,\quad t=yw^m,\quad t_i=y(i/j)^{2m},\qquad
 D_j(m,y)=P_j-T_j=\int_0^\infty e^{-t}\,dx-\sum_{i\ge1}e^{-t_i}.
$$
This is $\Delta_m(yj^{-2m})$. In particular $0<y\le1$, $z\ge1$. All differentiations below are justified locally by exponential decay.

## 2. The ends of a band are positive

At $y=1$ the trace is at most $j-1+e^{-1}/(1-e^{-2b})<j-.63$ by Bernoulli's inequality. On $[0,j-1/2]$ one has $w\le1-.6/j$. Thus the integral is at least $j-1/2-j e^{-.6b}>j-.51$.

At the other end, if $1\le z\le b$, set $r=j+1$. The trace is at most $r-1+e^{-1}/(1-e^{-2m/r})<r-.63$. For $x\le r-1/2$ we have $(x^2+h)/r^2\le1-.8/r$. Thus the phase integral is at least
$$
 r-1/2-rb e^{-.8m/r}>r-.53 .
$$
For $j\ge2$ use $m/r\ge 2b/3$ and $(b+1)b e^{-b/2}<.02$ at $b\ge20$. For $j=1$ use $b\ge100$.

## 3. One possible minimum

Work on $z\ge b$. For $n\ge1$, Bernoulli's inequality gives $t_{j+n}\ge z(1+(n-1)2m/(j+1))\ge bn$. Consequently
$$
 \sum_{i>j}t_i^2 e^{-t_i}\le b^2\frac{e^{-b}(1+e^{-b})}{(1-e^{-b})^3}<.001/b^2. \tag{1}
$$
The last comparison follows at 20 and improves thereafter. Also $\sum_{i\le j}(i/j)^{2m}\le1+1/(2b)$ by the integral test.

For both derivatives of the phase, change variables from $x$ to $t$. On $1\le t\le2$ we have $w\ge1$ and
$$
 dx=\frac{j}{2m}\frac{w}{\sqrt{w-h/j^2}}\frac{dt}{t}
 \ge \frac1{2b}\frac{dt}{t}.
$$
It follows that
$$
 -yP_{j,y}\ge\frac{e^{-1}-e^{-2}}{2b}>.11/b,\qquad
 y^2P_{j,yy}\ge\frac{2e^{-1}-3e^{-2}}{2b}>.16/b.
$$
Hence for $y\le1/(16b)$ we have $yD_{j,y}\le-.11/b+1.025y+.001/b^2<0$. For $y\le1/b$ we have $y^2D_{j,yy}\ge .16/b-1.025y^2-.001/b^2>0$.

For $1/b\le y\le1$, split at $x=.8j$. Below the split $w\le.785$. Above it use $dx=j^2w\,dt/(2mxt)$ and $w=(t/y)^{1/m}$ to get
$$
 -yP_{j,y}\le j(.785)^m+\frac{y^{-1/m}}{1.6b}\Gamma(1+1/m)<.70/b.
$$
Here $y^{-1/m}\le m^{1/m}\le100^{1/100}$, and the gamma factor is at most one by Jensen applied to a mean-one exponential. The $j$th spectral term alone contributes $ye^{-y}\ge b^{-1}e^{-1/b}>.95/b$ to $yD_{j,y}$. Thus $D_{j,y}>0$ on this last range.

Since $z/y=(1+1/j)^{2m}\ge e^b$, the entire interval $[1/(16b),1/b]$ lies in $z>b$. There is a unique stationary point $y_j(m)$ in this interval. It is a strict minimum with $D_{j,yy}>0$. On the rest of $z\ge b$ the derivative has the required strict signs. The region $z\le b$ was positive already. Hence each band contributes at most one failure interval, precisely when
$$
 H_j(m):=D_j(m,y_j(m))<0 .
$$
A zero value gives a unique contact and a negative value gives two simple endpoints. No two bands can share an endpoint of failure.

## 4. The minimum drops with the power

Keep $y$ fixed in $[1/(16b),1/b]$ when differentiating. The phase derivative is $-\int te^{-t}\log w\,dx$. Where $w<1$ the positive contribution is at most
$$
 jy\left[(.4)^m+\int_0^1 w^m(-\log w)\,dw\right]
 =jy\left[(.4)^m+(m+1)^{-2}\right]<.051j/m^2 .
$$
Indeed for $x\le j/2$ use $w\le.395$ and monotonicity of $-w^m\log w$ there. For $x\ge j/2$ use $dx/dw\le j$. On $1\le t\le2$, $\log w\ge(\log b)/m$. That interval alone contributes at most $-.11(\log b)j/m^2$.

The terms $i<j$ in $-T_j$ have nonpositive power derivative. For $i>j$ their derivatives sum to
$$
 \frac1m\sum_{i>j}t_i e^{-t_i}\log(t_i/y)\le
 \frac2m\sum_{i>j} t_i^2 e^{-t_i}<.002/(mb^2),
$$
using $\log(16b)\le b\le t_i$. Thus $D_{j,m}<0$ there. The implicit function theorem and stationarity give $H_j'=D_{j,m}<0$. In particular a contact is transverse in power. Taylor expansion as in Theorem 5.3 gives the two roots in $y$ with square-root coefficient $\sqrt{-2D_{j,m}/D_{j,yy}}$. In $\tau$ multiply by $j^{-2m_j}$.

## 5. The bands switch in order

Take $r=j+1\le J$, $b=m/r$, and $y=y_r(m)$. Compare both bands at this same normalized time. It lies in the $j$th band since $y\ge1/(16b)$ and $(1+1/j)^{2m}\ge e^b$. For an exponential $X$ of rate $y$, the layer representation gives
$$
 P_i(m,y)=\mathbb E\sqrt{(i^2 X^{1/m}-h)_+}.
$$
Where $j^2 X^{1/m}\ge h$, increasing $i$ from $j$ to $r$ gains at least $X^{1/(2m)}$, by the derivative of the square root expression. Elsewhere the gain is nonnegative and the missing expectation is at most $y(h/j^2)^m$. By Jensen applied to the exponential function and $\mathbb E\log(yX)\ge-1$ (integrate the negative part on $(0,1)$),
$$
 P_r-P_j\ge1+\frac{\log(1/y)-1}{2m}-y(h/j^2)^m>1+.9/m.
$$
On the other hand $T_r\le r-1+e^{-y}+.001/b^2$ by (1), and $T_j\ge j-1+e^{-y}-y/(e^{2m/j}-1)$ by $(1-n/j)^{2m}\le e^{-2mn/j}$ for $1\le n<j$. Since $b^2\ge m$,
$$
 T_r-T_j\le1+.001/b^2+y/(e^{2b}-1)<1+.01/m .
$$
Thus $D_j(m,y)<D_r(m,y)$. A vanishing or negative $H_r$ forces $H_j<0$.

At $m=100$ exactly one band fails by Theorem 5.4 and hence it is the first. No other band has contact then. Indeed (5.3) holds strictly at $J=2$ there, so the two simple endpoints already exhaust the zero count of Theorem 5.4. Later bands enter with strict positivity by Section 1. Each fixed band eventually fails by (5.5) with $K=j$, whose witness has $y=1/(2b)$. The strict decrease in Section 4 and ordering just proved give one transition per band, in strict order. Only finitely many bands occur at a bounded power. This proves the proposed theorem by hand.

## 6. Separate enclosures of the next powers

The [ball arithmetic check](../python/check_interval_contacts.py) gives the following strict bounds conditional on the proof above. Here $y=\tau j^{2m}$ and the last column gives the chosen sample center, not a claim of equality.

| $j$ | Lower bound on $m_j$ | Upper bound on $m_j$ | Sample $y$ |
|---:|---:|---:|---:|
| 2 | 152.9886433549 | 152.9886433550 | .0067967935355 |
| 3 | 372.5005376968 | 372.5005376969 | .0041027536423 |
| 4 | 698.7194535067 | 698.7194535069 | .0028944943891 |

Hence the next three integer powers at which the count increases are 153, 373 and 699. The proof of monotonicity uses none of these enclosures.

Here are the error estimates. At the tested points $m/j\ge75$, $.002<y<.008$ and $1/(16b)<y<1/b$. Approximating $T_j$ by $j-1+e^{-y}$ costs less than $10^{-50}$. The lost part on the first $j-1$ terms is at most $y/(e^{2b}-1)$. On the rest, $z\ge .002e^b>200$, so the sum beyond $j$ is at most $1/(e^{200}-1)$.

For $P_j/j$ use the series (5.1) with $y$ as time, $H=h/j^2$ as shift and $n=16$. The proof extends to $m\ge150$ here. For $X$ exponential of rate $y$, take the binomial expansion in $H X^{-1/m}$ with prefactor $X^{1/(2m)}$. The lower polynomial subtracts the unused coefficient mass times the seventeenth power and stays nonpositive above one. The upper truncation may become negative when $X<H^m$. Its missing negative part is bounded by $yH^{m+1/2}/(1-15.5/m)<2yH^m$ by integrating the sixteen terms separately. This gives the two bounds used in the script.

At the lower power, three samples at the center and at distance $10^{-9}$ on each side lie in the convex region of Section 3. The two outer values exceed the central one. The minimum is therefore between them. Extending each secant across the opposite half shows that twice the center minus the larger outer value is a lower bound. It is positive in every row. At the upper power the central value alone is negative. The calculation uses 160-bit balls and tests both secants separately.
