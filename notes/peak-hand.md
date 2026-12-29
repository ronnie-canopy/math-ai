# Fixed heat times for Paper 3b

Prepared for Lotfi Hermi by Codex · 29 December 2026 · Candidate for independent review

This replaces the adaptive computation in Proposition 3.4 of [Paper 3b](../tex/eigenvalue-mean-shifts.tex) (8f8f9665ef331a7d) by an endpoint lemma and 16 explicit comparisons. The same elementary estimates give all nine small-index heat tests in dimensions three through six. The hand calculation is substantial. The [optional checker](../python/peak_hand.py) repeats it with rational arithmetic alone. The six-dimensional cap computations remain separate.

## Why the endpoints suffice

Fix the **time** $t$, allowing $x=tM_*(k)$ to vary. Then
$$
 Z_B(t)< kF(tM_*(k))
$$
at the two ends of a real interval of positive indices implies the same strict comparison throughout. For integer $k$ the comparison gives Theorem 1.1 by (3.2).

Indeed, put $M=M_*(k)=A+Ck^{1/p}$, $C=pP_1/(p+1)$, $A=A_d>0$ and $s=1+2/p$. The piecewise lower bound of Lemma 3.1 gives
$$
 F(x)=\frac{x^3}{2}\int_1^\infty e^{-xv} v^{p+2}g(v)\,dv,\qquad
 g(v)=\frac{(v-1)^2}{v^{p+2}}\ (1<v<s),\quad g(v)=g(s)\ (v\ge s).
$$
The logarithmic derivative of $x^p F(x)$ with respect to $x$ on logarithmic scale is
$$
 \frac{d\log(x^p F(x))}{d\log x}
 =-\mathbb E_x\left[\frac{vg'(v)}{g(v)}\right]
$$
under the probability density proportional to the integrand. This follows by integrating the derivative of $e^{-xv}v^{p+3}g(v)$, whose boundary values vanish. The function inside the expectation decreases from $2v/(v-1)-(p+2)$ to zero and then stays zero. It is integrable at one. Increasing $x$ reweights the density by a decreasing exponential, so its expectation increases. To see this, the covariance of two decreasing functions is nonnegative by averaging the product of their differences on two independent samples.

Thus $\log(x^p F(x))$ is concave in $\log x$. Now
$$
 kF(tM)=(Ct)^{-p}(1-A/M)^p (tM)^p F(tM).
$$
The middle factor also has concave logarithm in $\log M$, since its logarithmic derivative is $pA/(M-A)$. This proves the claim.

## The sixteen comparisons

In each row $Z_B(t)<B<\min_{k=a,b} kF(tM_*(k))$. Adjacent integer ranges need no shared endpoint.

| $d$ | $a$ | $b$ | $1000t$ | $B$ |
|---:|---:|---:|---:|---:|
|3|4|7|131|.58|
|3|8|16|73|2.06|
|3|17|40|37|7.52|
|4|5|10|133|.313|
|4|11|27|81|1.39|
|4|28|65|48|5.7|
|4|66|155|28|21|
|5|6|9|145|.10805|
|5|10|31|98|.512|
|5|32|112|56|3.735|
|5|113|630|27|35.15|
|6|9|14|129|.07962|
|6|15|45|96|.327|
|6|46|135|64|1.95|
|6|136|610|38|14.9|
|6|611|2700|21|124|

### Lower bounds without special functions

Put $z=sx$ and $R_a=e^z z^{1-a}\Gamma(a,z)$. Two integrations by parts in (3.1), then one further recurrence, give
$$
 F(x)=e^{-x}+\frac{p}{p+2}e^{-z}
 \left(1+\frac{2(p+1)}{z}R_p\right),\qquad
 R_{a+1}=1+\frac a z R_a.
$$
Use $R_1=1$ and $R_{1/2}\ge\sqrt{z/(z+1)}$ by Jensen applied to $(1+E/z)^{-1/2}$ for a mean-one exponential $E$. All coefficients are positive. Also $F$ decreases, since after the change $w=xv$, $F(x)$ is $1/2$ times the integral against $e^{-w}$ of $(w-x)_+^2$ up to $w=sx$ and of $(s-1)^2 w^{p+2}/(s^{p+2}x^p)$ thereafter. The pieces agree at the switch. Thus for endpoint tests round $M_*(k)=\lambda_B+C(k^{1/p}-1)$ up to $N$ before forming $x=tN$.

### Upper bounds with one common time

For $t\le.045$ use $U_d(t)$ of Lemma 3.3 and its moment expansion. Otherwise always use (3.5) with $n=8$ and $t_0=.045$. At this common time upper bounds for $U_d$ in increasing dimension are $5.23211,6.61726,7.58004,8.00442$. Use the following integers divided by $10^5$ as **lower** bounds for the first nine distinct eigenvalues, with an error below $10^{-5}$.

| $d$ | First three | Next three | Last three |
|---|---|---|---|
|3|986960, 2019072, 3321746|3947841, 4883119, 5967951|6695431, 8271923, 8753122|
|4|1468197, 2637461, 4070646|4921845, 5758294, 7084999|7693892, 9527757, 9872627|
|5|2019072, 3321746, 4883119|5967951, 6695431, 8271923|8753122, 10851635, 11051970|
|6|2637461, 4070646, 5758294|7084999, 7693892, 9527757|9872627, 12242779, 12290760|

The angular indices are $0,1,2,0,3,1,4,2,5$. Use the multiplicities in Section 6. First decrease $\ell_9$ to its lower bound, which increases the upper estimate since the tail is nonnegative. With $q=\exp(-(t-t_0)\ell_9)$ fixed, each $e^{-t\ell}-q e^{-t_0\ell}$ decreases below $\ell_9$. Thus rounding the other eight down is valid despite the subtraction.

To verify the table let $h=2\ell+d-2$ for angular index $\ell$. At either endpoint $z$ sum $a_0=1$, $a_j=-za_{j-1}/[2j(2j+h)]$. Partial sums through 24 and 25 bracket the normalized Bessel function at $\sqrt z$. For first occurrences the lower endpoint has positive sign and the upper negative, reversed for second occurrences. A third root cannot occur in a first bracket since $\sqrt{(h^2-1)/4}+2\pi$ exceeds its upper square root. The second root of order $d/2-1$ plus $\pi$ exceeds the ninth square root, as does the first root of order $d/2+2$ plus $\pi$. Thus no third radial root and no second one with angular index at least three is missing. Here roots of each radial index increase with order by the radial variational principle. Only 22 different brackets occur, since rows two dimensions apart share seven.

### Small indices

Keep the printed $x$ and use $t=x/N$, with $N$ rounded up as above. Use the printed lists, rounding $2^{1/p}\lambda_B/N$ down for the second-eigenvalue tests. For a list $l,y,\ldots,y$ of mean one replace $ke^{-x}$ by $e^{-xl}+(k-1)e^{-xy}$ in $kF$. In dimension six add
$$
 \frac{x^2}2\frac{k(1-l)^2}{k-1}e^{-z}(R_{p+3}-1)
$$
from Lemma 3.1, since $y<s$. With the same eight levels and common time, the gaps exceed .013, .0034, .0004 at $(3,3),(4,4),(5,4)$, .0007 at $(5,5)$ and .0000013 for all five dimension-six rows. No parameter search is needed.

### Arithmetic conventions

Use $3.14159265<\pi<3.14159266$, enclose radicals between successive multiples of $10^{-8}$ by powering, and use $\Gamma(1/2)=\sqrt\pi$ and the recurrence for all complete gamma factors. For $0\le q\le32$, bound $e^{-q}$ using Taylor sums through degrees 9 and 10 for $e^{-q/32}$ raised to power 32. Round outwards at twelve decimal places after each of the five squarings. The negative contribution at $t_0$ uses the lower exponential estimate. All comparisons are strict. The checker uses fractions for these operations and rejects disabled assertions.
