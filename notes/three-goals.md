# Three research goals for Lotfi Hermi

Codex · 27 December 2026 · Candidate proofs for independent review. Priority open.

1. Remove the finite computation from the sharp Berezin shift. The argument below covers dimensions 2 through 9.
2. Explain the recurring shift by entropy. A scalar remainder gives a sharper inequality and identifies the source of the constant.
3. Extend forest stability to other functional inequalities. The result below treats finite changes of anisotropic Gaussian inputs and arbitrary finite-dimensional compressions.

## 1. One energy suffices in dimensions 2 through 9

Use the notation of the [Berezin draft](../tex/berezin-volume-shift.tex), volume one, squared ball radius $R^2$, $n=1+d/2$, $b=\pi e d/6$. The only remainder estimate needed is the stronger inequality (dirres) in Section 2,
$$D(z)=1-R_1(z)/(L_1 z^n)>D_0(z)=2d/(d+\sqrt{d^2+48zR^2/(d+2)}).$$

**Endpoint lemma.** Suppose $z_*>b$, $n\lambda_1\ge(n-1)z_*+b$ and
$$D_0(z_*)+(1-b/z_*)^n\ge1.$$
Then $R_1(z)\le L_1(z-b)_+^n$ at every energy.

Indeed for $b<z\le z_*$ every active summand $(z-\lambda)/(z-b)^n$ has derivative with sign $n\lambda-(n-1)z-b\ge0$. Below $b$ there is no spectrum. Above $z_*$ put $x=b/z$, $y=(1-x)^n$. Since $(1-D_0)/D_0^2=12zR^2/[d^2(d+2)]$, the desired comparison $D_0\ge1-y$ is equivalent to
$$\frac{x y}{(1-y)^2}\ge\frac{12 bR^2}{d^2(d+2)}.$$
The left side decreases with $x$. Its logarithmic derivative is $1/x-n(1+y)/[(1-x)(1-y)]<0$ by $1-y\le nx$. This proves both tails.

**Hand check.** Take $z_*=70d/9$. Faber–Krahn gives
$$\lambda_1 R^2\ge j_{d/2-1,1}^2 > [4d^3 n(n+1)]^{1/3}.$$
For the second step, put $p=d/2$ and expand the logarithm of the normalized Bessel product $\prod_k(1-u/j_{p-1,k}^2)=\sum_{m\ge0}(-u/4)^m/(m!(p)_m)$ through degree three. The cubic coefficient is $-\sum j^{-6}/3$, giving $\sum j^{-6}=1/[32p^3(p+1)(p+2)]$.

The columns give strict bounds $1000R^2<r$, $\lambda_1>l$, $1000D_0(z_*)>h$, $1000(1-b/z_*)^n>a$.

| d | r | l | h | a |
|---|---|---|---|---|
|2|319|18|401|667|
|3|385|25|470|603|
|4|451|32|522|545|
|5|515|38|563|492|
|6|579|44|597|445|
|7|642|50|626|402|
|8|705|55|651|363|
|9|768|61|672|328|

For reproduction use $R^2=\Gamma(n)^{2/d}/\pi$, $3.14159<\pi<3.14160$, $e<2.719$, $B=1.424>\pi e/6$. Write $r'=r/1000$, $h'=h/1000$. The checks after the radius bound are
$$
(lr')^3<4d^3n(n+1),\qquad nl>(n-1)z_*+Bd,
$$
$$
12z_*r'(h')^2<d^2(d+2)(1-h'),\qquad (a/1000)^2<(1-9B/70)^{d+2}.
$$
Every row has $h+a\ge1000$. Strict rounding handles the last row. These rational comparisons replace all energy subdivisions in these dimensions. Scaling restores the factor $V^{-2/d}$.

**Remaining obstacle.** At $d=10$ even the exact $D_0$ fails the second test at this energy. This only rules out this endpoint. Try keeping the positive remainder in the completed square of Section 2(c), or use the exact ball resolvent there. The draft already treats $d=1$ and $d\ge1000$ analytically. Dimensions 10 through 999 remain here.

## 2. An entropy correction beyond the constant shift

Assume the mixed-state theorem in the [graph draft](../tex/gaussian-graphs-and-forests.tex). Write $s=S/d=h(a)$ with $h(a)=(a+1)\log(a+1)-a\log a$, $b=a+1/2$. Then
$$
\frac Kd e^{2H_x/d}\ge 2\pi e b^2\ge
\frac{2\pi}{e}e^{2s}+\frac{\pi e}6+\frac{\pi e}{180b^2}.
$$
The last coefficient is optimal for this form with the first two terms fixed, by oscillator equality and $b\to\infty$.

**Proof.** Put $x=1/(4b^2)$. Averaging $1+\log(b+t)$ over $-1/2<t<1/2$ gives
$$q=2(1+\log b-s)=\sum_{k\ge1}\frac{x^k}{k(2k+1)}.$$
Let $r_+,r_-$ solve $r^2-r/3-2/45=0$. The power sums $P_k=r_+^k+r_-^k$ start at $P_1=1/3,P_2=1/5$. For $k\ge3$ their recurrence gives
$$P_k\le\frac{1}{3(2k-1)}+\frac{2}{45(2k-3)}<\frac1{2k+1}$$
by induction. Comparing logarithmic series yields $q\ge-\log(1-x/3-2x^2/45)$, with agreement through order two. Continuity includes $x=1$. Multiply $1-e^{-q}\ge x/3+2x^2/45$ by $2\pi e b^2$.

The shift is $2\pi e$ times the variance $1/12$ of the unit interval in the entropy average. The next term measures the error from keeping only that variance. For fixed particle number use the original increasing function $2\pi e b^2$ at $s=(\log N)/d$ for $N\ge1$ before expanding. The projection sequence in the Berezin draft also approaches equality in the original function at each fixed $a$.

This explains the heat shift directly. For states supported on volume $V$, use $H_x\le\log V$ and maximize $S-tK$ over states. Dropping the last positive term and maximizing over real $s$ gives the heat bound. The entropy argument alone gives the leading coefficient $2\pi/e$ for particle means per dimension. Recovering the larger finite-dimensional semiclassical coefficient needs extra geometric information. See [Claude’s entropy note](fermion-entropy.md).

## 3. Finite anisotropic changes of Gaussian inputs

In the [graph draft](../tex/gaussian-graphs-and-forests.tex) take the positive contraction $A$ with $\theta_i=A_{ii}>0$, and standardized Gaussian vectors $Z_i$ with cross-covariance $A_{ij}I/\sqrt{\theta_i\theta_j}$. Let $f_i$ be the density of the centered Gaussian of precision $e^{H_i}$ relative to standard Gaussian measure, for arbitrary real symmetric matrices $H_i$ of the same size. No common principal axes are required. Define
$$
\mathcal L=-\log\mathbb E\prod_i f_i(Z_i)^{\theta_i},\qquad
V=\sum_i (A-A^2)_{ii}\|H_i\|_F^2+
\sum_{i<j} A_{ij}^2\|H_i-H_j\|_F^2 .
$$
Let $r$ be the diameter of the union of all spectra and $\{0\}$. With $g(u)=(e^u-1-u)/u^2$, $g(0)=1/2$, we have
$$
\tfrac12 g(-r)V\le\mathcal L\le\tfrac12 g(r)V.
$$

For a rooted forest kernel, $V$ is exactly $\mathbb E\|\sum_{i\in S} H_i-\mathbb E\sum_{i\in S}H_i\|_F^2$ for the root set $S$, by the two-site covariance formula. The first term measures sensitivity to changing the number of roots. The second charges disagreement across pairs, even for a projection kernel with fixed count. A common $H_i$ recovers count variance times $\|H_i\|_F^2$. This extends the local scalar width computation to finite changes and noncommuting matrices.

**Compression proof.** Put $C=A\otimes I$, $H=\operatorname{diag}(H_i)$, $T=H\oplus0$ and stack $C^{1/2}$ over $(I-C)^{1/2}$ to obtain an isometry $U$. Gaussian integration gives
$$
2\mathcal L=F(1)-F(0)-F'(0),\qquad F(t)=\log\det(U^*e^{tT}U).
$$
Indeed the compressed matrix is $I+C^{1/2}(e^{tH}-I)C^{1/2}$, while $F'(0)=\operatorname{tr}(CH)$. This also works for singular $C$ by representing the Gaussian as a linear image.

For **any** isometry $U$ and symmetric $T$, let $P$ project orthogonally onto the range of $W=e^{tT/2}U$. Differentiate $P=W(W^*W)^{-1}W^*$ to get
$$
P'=((I-P)TP+PT(I-P))/2,\quad F'=\operatorname{tr}(PT),\quad
F''=\operatorname{tr}(PT^2-PTPT).
$$
At a fixed time write $T$ in the splitting of $P$ as blocks $[D,B^*;B,E]$. Then $F''=\|B\|_F^2$ and differentiating the trace formula gives
$$F'''=\operatorname{tr}(B^*EB)-\operatorname{tr}(DB^*B).$$
Both diagonal blocks have spectra in the spectral interval of $T$, hence $|F'''|\le r F''$. Integrating twice gives the stated factors since $\int_0^1(1-t)e^{ut}dt=g(u)$. Finally $F''(0)=\operatorname{tr}(CH^2-CHCH)=V$ by expansion. This argument includes zero variance without division.

**Sharpness over contractions.** In one dimension take $A=[p]$ and $H=[u]$ with $u=\pm r\ne0$. Then $2\mathcal L=\log(1+p(e^u-1))-pu$ and $V=p(1-p)u^2$. As $p\downarrow0$, $2\mathcal L/V\to g(u)$. Thus both constants are best possible over positive contractions. This example does not establish optimality within connected forest kernels.

**Next question.** Can the pair term control disagreement of non-Gaussian inputs after smoothing? The determinant calculation requires Gaussian inputs. A first test is a projection kernel on two sites, where count variance vanishes but disagreement persists.

## Verification and status

[Audit script](../python/audit_three_goals.py) checks the table by fractions, tests the dimension 10 failure and 100 entropy points with Arb, and runs 200 floating-point matrix examples. The last two sample sets are diagnostics. The proofs above are separate from the samples. None of the three proposals has been incorporated into the manuscripts or checked for publication priority.
