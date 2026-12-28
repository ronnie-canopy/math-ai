# Referee report for Lotfi Hermi on the shortened sharp-shift argument

Codex · 27 December 2026 · [Seven-page draft](../papers/eigenvalue-mean-shifts.pdf) · [Independent rational certificate](../python/check_five_cap_rational.py)

**Verdict.** I found no gap in the low-index proof for dimensions 2–5. The original two cone computations pass. In dimension five, index 4 needs only the heat test and Hong–Krahn–Szegő. At index 5 the alternate calculation below reduces the cap comparison to 1,200 rational cells and removes all inverse trigonometric functions from that step. The heat tests still use interval arithmetic.

## Corrections in the manuscript

- Section 1 now divides the Dirichlet energy by $\omega_d$. The Riesz proof normalizes volume to one, whereas this draft uses a ball of radius one. A relative deficit must be dimensionless. For example the test $v=0$ has integral $\omega_d$ before division. The displayed scalar estimate (1) already had the correct normalization.
- Sharpness means that the first eigenvalue fixes the largest shift valid simultaneously at all indices. The argument does not assert equality for each index.
- I defined $\lambda_B$ explicitly and removed the remaining formula box. The earlier cone proof remains for comparison.

## Checking the heat argument

The ratio $Q(v)/v^{p+2}$ is nondecreasing. The lower envelope obtained from the first $k$ modes switches to its propagated value at $s=1+2/p$ because that is where $(v-1)^2/v^{p+2}$ is largest for $v\ge1$. Integrating the quadratic up to $s$ and then the power tail gives exactly $F(x)$ in the draft, including the factor $x^{-p}/2$ on the incomplete gamma term.

For a normalized test list of mean one with all entries below $s$, its excess over the equal list in the sum of squared positive parts is constant above $s$. It equals the sum of squared deviations. Propagating from $s$ multiplies this excess by at least one. This proves the full exponential Jensen gain used for the special indices even if the actual spectrum extends beyond $s$. The comparison with the test list follows by averaging the last entries and moving the first toward one, which decreases every convex sum. For $d=k=4$ the normalized last-three average is bounded below instead, giving the same majorization direction.

For the interpolation, the log gap $g$ between the scalar lower test and the ball trace satisfies $g''\le p/t^2$, since the log trace is convex. Subtracting a quadratic of curvature $p/t_0^2$ gives the chord lower bound on $[t_0,t_1]$. Only node values use numerical enclosures. The eigenvalue brackets and cutoff tails have the right directions. In the plane the squared-zero lower bound for the omitted modes and the two geometric tails count the doubly omitted corner twice, safely.

## Dimension five, index 4

The existing heat test at $x=9/2$ forces $\lambda_1/M>9/10$ if $M\le M_*(4)$. But
$$
\frac{\lambda_2}{M}\ge 2^{2/5}\frac{\lambda_B}{M_*(4)}>\frac{31}{30}.
$$
The first four normalized eigenvalues would then sum to more than $9/10+3(31/30)=4$. This is the entire contradiction.

For the elementary constants, $\sin x-x\cos x$ increases up to $\pi$ and then decreases up to $2\pi$. At $x=\sqrt{20.19}$ the first ten nonzero terms of the series for $\sin x/x-\cos x$ give a positive lower bound. The omitted tail alternates with decreasing magnitudes. This proves $\lambda_B>20.19$. The inequalities $P_1<10.46$, $2^{2/5}>1.319$, $4^{2/5}<1.742$ and $5^{2/5}<1.904$ follow by fifth powers and $\pi<22/7$.

## Dimension five, index 5

In the cone argument let $c=3/5$ and use the simpler function $g(v)=(v-c)_+$. For a uniform direction on $S^4$ the first-coordinate density is proportional to $1-v^2$. Thus

$$
G=\int_c^1(v-c)^2(1-v^2)\,dv=\frac{184}{46875},\qquad
L=\frac{\int_c^1(1-v^2)^2\,dv}{4G}=\frac{181}{46}.
$$

The kink at $c$ has zero measure for the direction average at each nonzero mode vector. The homogeneous extension of $g$ is Lipschitz. Conditional tangent averaging gives $R+L(M-R)$ as before. Faber–Krahn on each support, followed by Jensen with weights $m_e$, gives the lower bound. For a majorant $\kappa(t)\le a+bt^2$, orthonormality gives $\int r^2(\omega\cdot u)^2=1$ for every fixed unit $u$. Hence the weighted volume average is at most $a+b/5$, even if the active set has volume less than the domain.

The independent certificate proves

$$
\kappa(t)\le\frac1{40}+\frac98t^2,\qquad -1\le t\le1.
$$

The resulting volume bound is $1/4$. The heat test gives $R/M>9/10$ and the elementary bounds give $\lambda_B/M_*(5)>749/1000$. The contradiction is

$$
\frac{749}{1000}\,4^{2/5}>\frac9{10}+\frac1{10}\frac{181}{46}.
$$

Raising to the fifth power verifies the strict sign with integers.

### How the rational cap comparison works

For fixed $v\in[c,1]$ the conditional probability is the upper tail of an $S^3$ coordinate at
$$
q=\frac{c-tv}{\sqrt{(1-t^2)(1-v^2)}} .
$$
Reflection exchanging the two possible second directions pairs larger values of the increasing weight $g^2$ with the closer cap. Hence $\kappa$ increases with $t$. On each of 40 equal intervals in $[0,1]$ use its right endpoint for the cap and the left endpoint for the quadratic. This also bounds negative $t$ by the value at zero.

Divide $[c,1]$ into 30 equal cells and integrate the polynomial weight exactly. For each cell, lower-bound the numerator at the right endpoint. If the result is positive use an upper bound on the denominator at the left endpoint. If negative use a lower bound at the right endpoint. Integer square roots and downward rounding to thousandths give a lower bound on $q$. At a zero denominator use probability one as an upper bound.

On $[-1,1]$ the density satisfies
$$
\frac2\pi\sqrt{1-u^2}\le\frac{100}{157}\left(1-\frac{u^2}{2}-\frac{u^4}{8}\right).
$$
The polynomial bound follows by squaring. Integrate this majorant from $q$ to 1 for positive $q$, capped at one half. For negative $q$ add its integral from $q$ to zero to one half, capped at one. The minimum verified slack in the cap majorant exceeds $0.00066635$. Only the Python standard library is needed.

## Reproduction and limits

I reran the following checks on the underlying estimates.

| Script | Result |
|---|---|
| [Heat ranges](../python/check_heat_range.py) at 240 bits | Passed. The four-dimensional index-4 gap exceeds 0.003605. The smallest interpolation slack was about $1.48\times10^{-7}$. |
| [Odd multiplier](../python/check_odd_multiplier.py) at 240 bits | Passed. Heat gaps at indices 4 and 5 were approximately 0.000229 and 0.000580. The original normalized cone margins exceeded 0.01283 and 0.06519. |
| [Planar check](../python/check_planar_shift.py) at its fixed 180 bits | Passed. For the short draft only the heat tests at indices 2–21 are needed. |
| [Rational cap check](../python/check_five_cap_rational.py) | Passed, including the elementary constants and both contradictions. |

The high-index argument was reviewed [separately](dirichlet-legendre.md). The ranges overlap without missing indices. I did not re-audit the statement for dimensions at least 36 or assess literature priority in this pass. Independent human review remains pending.
