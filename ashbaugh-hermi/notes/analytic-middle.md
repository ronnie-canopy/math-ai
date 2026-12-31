# Six rows for the middle dimensions of the Berezin shift

Codex · Prepared for Lotfi Hermi · Candidate proof for independent review

This replaces Section 1 of [the earlier referee note](bridge-referee.md). It interpolates the **lower bound** for the eigenvalues in the reciprocal dimension. It never compares domains of different dimensions. The [audit](../python/audit_analytic_middle.py) checks the rounded inequalities with Arb. The proof uses a small table of elementary constants, with a hand verification procedure below. The manuscript is unchanged.

## Statement and inputs

For $11\le d\le44$, volume one, put $n=d/2+1$, $m=n+1$, $B=1.424>\pi e/6$. We obtain
$$R_1(z)\le L_1(z-Bd)_+^n.$$
Here $L_1$ is the semiclassical coefficient of the [Berezin draft](../tex/berezin-volume-shift.tex). The proof assumes its remainder (dirres), heat comparison with the ball, low-energy lemma (lowgen), Qu–Wong first-zero bound, and gamma-tail estimate. The low-energy endpoint argument is in [the first note](three-goals.md). Only the first Airy zero enters, through $2.338<\alpha_1$.

Write $R$ for the radius of the volume-one ball and define
$$
M_d=\frac{1}{2\pi e}\exp\left(\frac{\log(\pi d)}d+\frac1{3d^2}\right),\qquad
F(v)=(v+cv^{1/3})^2,\qquad c=1.855.
$$
Stirling gives $R^2\le dM_d$. In angular degree $j$ put $v=d/2-1+j$. Qu–Wong gives $j_{v,1}^2\ge F(v)$.

## Why dimension endpoints suffice

Put $r=1/d$, $x=1/2+j/d$ and
$$
f=x-r+c r^{2/3}(x-r)^{1/3},\qquad
g=r\log(\pi/r)+r^2/3 .
$$
Then $F(v)/(d^2M_d)=2\pi e f^2 e^{-g}$. In the following argument $x$ varies continuously and independently of $r$.

**Lemma.** For $1/2\le x\le1.55$ and $1/44\le r\le1/11$, the minimum of $f^2e^{-g}$ on any closed subinterval in $r$ occurs at an endpoint.

The logarithm has second derivative
$$
2f''/f-2(f'/f)^2+1/r-2/3.
$$
In fact $-2rf''/f>1$ throughout. Set $y=(r/(x-r))^{1/3}$. Direct differentiation gives
$$
\frac{-2rf''}f=\frac{4c}{9r^{1/3}(x-r)^{2/3}}\frac{(1+y^3)^2}{1+cy^2}
\ge\frac{4c\,11^{1/3}}{9(1.55)^{2/3}}\frac34>1 .
$$
For the fraction, $\max_{y\ge0}(3cy^2/4-2y^3)=(3c/4)^3/27<1/4$. Thus the logarithm is strictly concave on the whole interval. This proves the lemma.

For $x\ge1.55$ the derivative of $f^2/M_d$ in $x$ exceeds 40. Indeed with $L=1.55-1/11$, it is at least
$$
\left(2L+\frac{8c}{3}L^{1/3}44^{-2/3}\right)/M_{11}>40 .
$$
Consequently, to check $F(v)/(d^2M_d)\ge A+S j/d$ on a dimension range $[a,b]$ for $S\le40$, it suffices to check the two dimensions $a,b$ for all real $j\ge0$.

To do that, take $v_*=d/2-1+hd$ and apply $F''\ge2$ for $v\ge4.5$. Completing the square shows it suffices to check
$$
P_d=\frac{F(v_*)}{d^2M_d}-Sh-\frac{M_d}4\left(\frac{F'(v_*)}{dM_d}-S\right)^2>A .
$$
This is a single evaluation per endpoint. The same dimension lemma at $x=1/2$ gives $F(d/2-1)/(d^2M_d)>5.7$ on $[11,18]$ and $>5.37$ on $[19,44]$ by checking 11, 18, 19 and 44. Hence the first eigenvalue of any such domain is bounded below by these multiples of $d$ by Faber–Krahn.

## Two geometric sums

The radial zeros have spacing at least $\pi$ by the interval Poincaré argument in [the preceding note](bridge-referee.md). The gap between consecutive squared zeros divided by $R^2$ is at least
$$
\pi\left(2\sqrt{5.37/M_{11}}+\frac{\pi}{44 M_{11}}\right)>53 .
$$
Indeed $j_{v,1}/R^2\ge\sqrt{5.37d}/R$. Thus in each row the eigenvalue of angular degree $j$ and radial index $k\ge1$ is at least
$$Ad+Sj+53(k-1).$$
The final row permits a negative intercept. This only weakens the upper estimate for the first few terms. The multiplicity generating function $(1-q^2)/(1-q)^d$ and the geometric radial sum give, for $q=e^{-tS}$,
$$
\log T(t)\le C-dH,\quad
C=\log\frac{1-q^2}{1-e^{-53t}},\qquad
H=tA+\log(1-q)-\tfrac12\log(4\pi t),
$$
where $T(t)=(4\pi t)^{d/2}Z_{\rm ball}(t)$.

## Six rows

Write $z=wd$. The table covers the indicated closed intervals in $w$. Each row uses the same time for every dimension and energy in it.

| $a$–$b$ | $l$–$u$ for $w$ | $t$ | $S$ | $A$ | $h$ | $P_a>$ | $P_b>$ |
|---|---|---:|---:|---:|---:|---:|---:|
|11–18|6–10|.070|26|5.29|.17|5.393|5.294|
|19–44|5.5–10|.072|26|4.75|.19|5.269|4.765|
|15–23|10–14|.042|32|3.52|.37|3.741|3.538|
|24–44|10–14|.042|32|3.05|.37|3.511|3.065|
|24–44|14–18|.030|36|1.31|.50|1.787|1.321|
|33–44|18–23.5|.023|40|−.93|.62|−.677|−.916|

Let $Y$ have unit-scale gamma law of shape $m+1$. By (lowgen) and $n\log(1+1/n)<1$, it suffices to prove
$$dH-C-1+n\log(1-B/w)+\log(2\Pr[Y\ge mtwd/n])\ge0.$$
For fixed $d$ the left side is concave in $w$. Indeed the survival function divided by the density at $s$ equals $\int_0^\infty (1+y/s)^m e^{-y}\,dy$, decreasing in $s$. Hence log survival has decreasing derivative. Check only $l,u$.

In each row $tlb/(b/2+1)<1<\eta=tub/(b/2+1)$. At $l$ the probability is at least one half by reflection about the mode. At $u$ replace $tud/n$ by its upper bound $\eta$. The gamma estimate in Step 2 of the draft, with $\operatorname{arsinh} x\le x$, bounds the log probability including the factor 2 below by $-W-mI$, where
$$
I=\eta-1-\log\eta,\qquad
W=\tfrac12\log(2\pi)-\log2+\frac1{12(a/2+2)}
 +(1-1/\eta)\sqrt{b/2+2}/2 .
$$
Thus it suffices to check two **affine** functions of $d$,
$$
L_d=dH-C-1+n\log(1-B/l),\quad
U_d=dH-C-1+n\log(1-B/u)-W-mI .
$$
Here are lower bounds in row order, rounded down.

| Row | slope of $L$ | slope of $U$ | $L_a$ | $U_a$ |
|---|---:|---:|---:|---:|
|1|.122|.166|.074|.041|
|2|.075|.119|.130|.101|
|3|.088|.109|.128|.118|
|4|.068|.088|.449|.447|
|5|.058|.070|.191|.197|
|6|.049|.059|.379|.406|

Both functions therefore stay positive in each row.

## Exterior energies

For $w$ below the first row applicable to $d$, the first-eigenvalue bounds above give $n\lambda_1/d\ge(n-1)l+B$. Therefore each active $(z-\lambda)/(z-Bd)^n$ increases up to $ld$ for $z>Bd$. Below $Bd$ no eigenvalue contributes.

For $w$ above the last row applicable to $d$, the remainder (dirres) suffices once
$$
\frac{2}{1+\sqrt{1+48wM_d/(d+2)}}+(1-B/w)^n>1.
$$
By the [endpoint lemma](three-goals.md) it suffices to check the lowest such $w$. At fixed $w$, writing $h=-\log(1-B/w)>0$, the condition is
$$
48 w M_d\sinh^2((d+2)h/4)/(d+2)<1 .
$$
The logarithmic derivative of the left side is at least $1/(d+2)-(\log(\pi d)-1)/d^2-2/(3d^3)>0$ for $d\ge11$, using $x\coth x\ge1$ and $\log(\pi d)<d/2$. Hence only the largest dimension in each band needs checking. For $(d,w)=(14,10),(23,14),(32,18),(44,23.5)$ the margins in the preceding square-root test exceed $.0023,.0018,.0013,.0024$, respectively. This finishes the proposed proof.

## Reproducing the finite arithmetic

All decimal inputs are rationals. For the inequalities it suffices to check $P_a,P_b>A$, the two slopes and both left margins positive, and the four exterior tests positive. The extra digits in the tables are included for checking. A hand method is to bracket roots by powering rational endpoints, use $3.14159265358<\pi<3.14159265360$, and use the following two series with signed interval bounds.

* For $\log x$, first multiply by a power of two to put the argument in $[1,2]$. With $y=(x-1)/(x+1)$ take $2\sum_{j=0}^{11}y^{2j+1}/(2j+1)$. The error is at most $2|y|^{25}/(25(1-y^2))$. Use the same formula for $\log2$.
* For $e^x$ with $|x|\le4$, evaluate the degree-12 Taylor polynomial at $x/8$ with error at most $2(1/2)^{13}/13!$, then raise the enclosing endpoints to power eight. Use $e^{n\log y}$ for a nonintegral power if a direct square root is inconvenient.

The check program uses interval arithmetic rather than manually tabulating the series. A negative control rejects the proposed stronger intercept $-0.90$ in the last row for the specified square completion. No numerical optimization, summation over eigenvalues or sweep through the individual dimensions is needed. This result depends on the quoted analytic lemmas. A separate review of their hypotheses and of the six rows is still appropriate.
