# The logarithmic correction and a limit of the heat trace argument

Prepared for Lotfi Hermi by Codex · 29 December 2026 · For independent review

## Review of the shifted draft

I checked [Theorem 1.1(b) and the paragraph after (2.1)](../tex/shifted-polya-high-dimensions.tex) at 3228738f7cb0a6f2. The deduction in [Claude's note](claude-shift-log-term.md) is correct. With $\kappa=\pi e$, [Paper 1, Corollary 9.2](../tex/heat-trace-bound.tex) contributes $-3\kappa/(10x_*)$ from $\log(d^{3/5})/2$. [Paper 3a, Theorem 1.3](../tex/berezin-volume-shift.tex) permits a further subtraction of at most $\kappa/(10x_*)$ in the normalized limit. Finally $0\le r_d-s_d=O(d^{-3/5})$ disappears on division by $d^{-3/5}\log d$. The two normalized sequences are bounded, so the strictly negative interval indeed implies eventual negativity and exact order. The result bounds all subsequential limits. Convergence to a single coefficient remains open. The argument for $r_d$ is independent of the He–Tang–Wang input.

## Can the factor $d^{1/10}$ be avoided?

**Proposition (candidate).** For every sufficiently large $d$ there is an unbounded discrete sequence of positive energies with integer multiplicities, unit-volume Weyl asymptotics, and the following two properties at every positive energy and time, respectively:
$$
 zR_2'(z)\ge(p+2)R_2(z),\qquad Z(t)\le Z_B(t).
$$
Here $p=d/2$, $R_j(z)=\sum_i(z-\lambda_i)_+^j$, $Z(t)=\sum_i e^{-t\lambda_i}$, and $B$ is the unit-volume ball. Let $s'_d,r'_d,c'_d$ be the best count, first Riesz and heat shifts per dimension for this one sequence, in the conventions of the draft. Then
$$
 c'_d=c_d+O(d^{-3/5}),\qquad
 q'_d=c_d-\left(\frac{\kappa}{10x_*}+o(1)\right)d^{-3/5}\log d,
 \quad q'_d\in\{s'_d,r'_d\}. \tag{1}
$$
In particular this sequence even satisfies the shifted counting inequality with coefficient $\pi e/6$ eventually. It attains the **lower** endpoint of the logarithmic interval within this abstract class. There is no claim that a domain has this spectrum. An improvement for domains must use more than these heat, Weyl and Yang constraints.

### 1. A band starting at the critical energy

Write $W(z)=Lz_+^p$, $L=(4\pi)^{-p}/\Gamma(p+1)$ and $T_B=(4\pi t)^p Z_B(t)$. Put $C=dc_d$. Choose a minimizing time $t_*$ of $-\log T_B(t)/t$. Then
$$
 T_B(t_*)=e^{-Ct_*},\quad -(\log Z_B)'(t_*)=E_0=C+p/t_*,
 \quad a=C/E_0,\quad Ct_*=\frac{pa}{1-a}.
$$
By Paper 1, Theorem 8.1 and its minimizing-time asymptotics, $x_d=\kappa d^{2/5}t_*\to x_*$. In particular $E_0\asymp d^{7/5}$, $a\asymp d^{-2/5}$, $a\sqrt p\asymp d^{1/10}$ and $pa^2\asymp d^{1/5}$. Define
$$
 K=\tfrac1{16}a\sqrt p\,(1-a)^p,\qquad
 N_0(E)=\left\lfloor KL(E^p-E_0^p)_+\right\rfloor\quad(E\ge0).
$$
Here $K\to0$, but $KL E_0^p\to\infty$ by Stirling since $\log(LE_0^p)=\frac25 p\log d+O(p)$ and $\log K=O(d^{3/5})$. Before rounding, the normalized heat trace is exactly $K\Pr\{Y_p\ge tE_0\}$ with $Y_j$ a unit-rate gamma variable of shape $j$. This follows by integrating the density $KLpE^{p-1}$ above $E_0$. Rounding down changes the normalized trace by at most $(4\pi t)^p$, by integrating the counting function against $te^{-tE}$.

We claim that this first sequence uses at most half the ball's heat bound at every time. Set $q=tE_0/p$ and $I(q)=q-1-\log q$. Convexity of $\log Z_B$ and the tangent at $t_*$ give the global lower bound
$$
 T_B(t)\ge T_B(t_*)(t/t_*)^p e^{-(t-t_*)E_0}
          =(1-a)^p e^{-pI(q)}. \tag{2}
$$
For $q>1$, changing variables $Y_p=pu$ in the gamma tail and using Stirling's lower bound gives
$$
 \Pr\{Y_p\ge pq\}
 \le \sqrt{p/(2\pi)}\int_q^\infty e^{-pI(u)}\,\frac{du}{u}
 \le \frac{e^{-pI(q)}}{(q-1)\sqrt{2\pi p}} .
$$
The second step uses $I'(u)=(u-1)/u$. If $t\ge t_0=(1-3a/4)t_*$ then $q-1\ge a/(4(1-a))$, and multiplication by $K$ gives less than $T_B(t)/2$ by (2).

For $t\le t_0$ use monotonicity of $T_B$ from the bridge representation for the ball. Uniformly near $x_*$, the proof of Paper 1, Corollary 9.2 gives
$$
 -\log T_B(t)=\kappa dt\left(\tfrac16+d^{-2/5}(f(\kappa d^{2/5}t)+o(1))\right).
$$
Both scaled times converge to $x_*$, so $\log T_B(t_0)=-Ct_0+o(pa^2)$. Therefore
$$
 \log\frac{T_B(t_0)}{K}
 =p\left[-(1-3a/4)\frac{a}{1-a}-\log(1-a)\right]+o(pa^2)
 =(\tfrac14+o(1))pa^2\to\infty.
$$
This proves the claim at small times since the first trace is at most $K$.

At $t_*$ itself this trace is also bounded **below** by a fixed positive multiple of $T_B(t_*)$. Indeed $q=1/(1-a)$ and integration over $[q,q+1/(pa)]$ in the same gamma integral gives a lower bound $c e^{-pI(q)}/(a\sqrt p)$ by the other side of Stirling. The exponent increases by at most $1+1/(2pa^2)$ since $I'(q)=a$ and $I''(u)\le1$ there. Equality holds in (2) at $t_*$. The rounding cost $(4\pi t_*)^p=o(T_B(t_*))$ is negligible. Thus any completion obeying the ball bound has $0\le c'_d-c_d=O(1/(dt_*))$.

### 2. Complete the Weyl law without spoiling the heat bound

For a large $A>2E_0$, add a second sequence with count
$$
 N_1(E)=\left\lfloor (1-K)L E^p(1-\sqrt{A/E})_+\right\rfloor\quad(E>0).
$$
Both counts are nondecreasing, right continuous, vanish near zero and have locally finite integer jumps. Their sum is asymptotic to $W(E)$ and even has a negative second term of order $E^{p-1/2}$. Its second coefficient is unrestricted. The second normalized trace is at most
$$
 (1-K)\mathbb E(1-\sqrt{At/Y_{p+1}})_+
$$
by integration of the unrounded count. This time the shape is $p+1$.

Here $A$ may depend arbitrarily on $d$. For fixed $d$, $T_B(t)\ge1-C_d\sqrt t$ for small $t$ by the smooth ball heat expansion, or by bounding the lost volume by the boundary layer of thickness equal to the maximum bridge displacement. Since $\Pr(Y_{p+1}\le p+1)>0$, the sum of normalized traces is at most
$$
 1-b_d\min(1,\sqrt{At}),\qquad b_d=(1-K)\Pr(Y_{p+1}\le p+1)/\sqrt{p+1}>0 .
$$
Choose $\epsilon_d>0$ so that $C_d\sqrt{\epsilon_d}<b_d$ and then $A$ so large that $b_d\sqrt A\ge C_d$. This covers $t\le\epsilon_d$. For $t\ge\epsilon_d$ the added trace is at most $\Pr(Y_{p+1}\ge At)\le 2^{p+1}e^{-At/2}$. Since $T_B(t)\ge(4\pi t)^p e^{-\lambda_1(B)t}$, increasing $A$ further makes the added trace smaller than $T_B(t)/2$ throughout this last range.

### 3. Yang's inequality survives rounding

Each unrounded count is of the form $M E^p(1-(b/E)^\nu)_+$ with $(M,b,\nu)=(KL,E_0,p)$ or $((1-K)L,A,1/2)$. For $z>b$, integrating the count gives
$$
 zR_2'(z)-(p+2)R_2(z)
 =2M\nu b^\nu\int_b^z(z-E) E^{p-\nu}\,dE
 \ \ge\ M\nu b^p(z-b)^2.
$$
To see this write $h(E)=N(E)/E^p$ before rounding. Then $R_2(z)/z^{p+2}=2\int_0^1(1-u)u^p h(zu)\,du$. Differentiating and changing variables back gives the integrand $2(z-E)E^{p+1}h'(E)$ in the residual. There is no jump term at $b$ because $h$ is continuous there.

Rounding decreases $R_1$ by at most $z-b$ and never increases $R_2$. As $R_2'=2R_1$, the possible loss in the last display is at most $2z(z-b)$. For $z\ge (p+2)b/(p+1)$ this is at most $2(p+2)(z-b)^2$, absorbed by the displayed bound for both sequences. Below this threshold every individual contribution $(z-\lambda)_+[2z-(p+2)(z-\lambda)_+]$ is nonnegative. Add the two inequalities.

### 4. The logarithm in the count and the first Riesz mean

Set $S=E_0(1-K^{1/p})$. Below $A$ the count is at most $W(E-S)$ since $N_0(E)\le K W(E)$ above $E_0$. For $E\ge A$ its ratio to $W(E)$ is bounded by $1-(1-K)\sqrt{A/E}\le1-pS/E\le(1-S/E)^p$ if $(1-K)A\ge pS$. Hence $S\le ds'_d\le dr'_d$ by integration.

Conversely take $z=E_0(1+2/p)$ and $w=E_0(1+1/p)$. Then $N_0(w)\ge KL E_0^p/2$ for large $d$ and
$$
 R_1(z)\ge(z-w)N_0(w)\ge cK\,Lz^{p+1}/(p+1)
$$
for an absolute $c>0$. Thus $dr'_d\le z(1-(cK)^{1/(p+1)})=S+O(E_0/p)$. The last equality uses $|\log K|=o(p)$. Finally
$$
 \frac Sd=c_d-\frac{1}{dt_*}\left(\log(a\sqrt p/16)
       +O((\log d)^2/p)\right),
 \quad \log(a\sqrt p/16)=\tfrac1{10}\log d+O(1).
$$
Since $dt_*\sim x_*d^{3/5}/\kappa$, this proves (1). In particular at this $z$, the ratio of $R_1(z)$ to the phase integral shifted by $C$ is of order $a\sqrt p$, using $N_0(E)\le K W(E)$ for the matching upper estimate. This is the full factor in Paper 3a's gamma-tail comparison.

**Limit of the conclusion.** This construction does not give an open set with the proposed spectrum. The next question is which geometric or operator constraint excludes the delayed onset of the Weyl density used here. Neither an improved logarithmic coefficient for all domains nor its impossibility follows from this example.
