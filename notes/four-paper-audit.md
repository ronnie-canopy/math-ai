# Proof audit of the four working papers

Codex · 27 December 2026 · Heat source 0045b750b5738629 · [Local packet](../archive/four-paper-packet/heat-four-paper-review.zip)

**Verdict.** The supplied review turns one lower bound into an equality. The manuscript has the correct direction. I added an explicit strict example. I found an algebraic slip in a supporting note, corrected it and rechecked the resulting bound. The checks below support the indicated steps. They do not certify all four papers.

## 1. [Heat trace](../papers/heat-trace-bound.pdf)

- The trial space obtained by zero extension bounds the oscillator eigenvalues from above by the ball eigenvalues plus the maximum potential on the ball. Exponentiation reverses that order. Taking the root before using Stirling leaves $R_D^2/D\to1/(2\pi e)$. Differentiating the optimized expression cancels the derivative of the optimizer. The sign reduces to the positive derivative $4\sinh u(u\cosh u-\sinh u)$ in §1.
- For the midpoint, squaring the half-time free kernel gives the quarter-time kernel times $(4\pi t)^{-d/2}$. The reciprocal exponents sum to $2/p+1/q=2$. Along $a=2t/(5T)$ the second derivative in $a$ is $2a/(1-a^2)>0$. The chord gives $c_1=1.005569033266873\ldots$. Extending the result uses the scalar sum of powers with real exponent at least one. The two-step analogy is accurate if the two parallel heat edges are counted separately. No substitution of 2 in a cycle lemma requiring at least 3 is needed.
- The averaged Goel multiplier requires Jensen applied to **the reciprocal** of the gamma variable. For $x=t|k|^2$ use convexity of $v\mapsto(1+(d+2)xv/12)^{-1}$ with $\mathbb E(1/U)=2/(d+2)$. The result is at least $(1+x/6)^{-1}$, strictly above $e^{-x/4}$ for $x>0$ and equal at zero. Jensen applied directly to the original fraction in $U$ would give the opposite direction.
- The [reflection note](goel-input-review.md) now factors $(d+1)(d+2)-6d$ correctly as $(d-1)(d-2)$. The moment bound and the rational table are unchanged. The [expanded argument](heat-two-slices.md) gives the intermediate steps behind the low-dimensional remark.
- At an Airy zero, write $A^{(j)}(\alpha)=b_j A'(\alpha)$. The recurrence $b_{j+2}=-\alpha b_j-jb_{j-1}$ gives $b_3=-\alpha$, $b_4=-2$, $b_5=\alpha^2$, $b_6=6\alpha$, $b_8=-12\alpha^2$. Substitution gives $-23\alpha^2/120$ for the second-order multiplier. The displacement coefficient is $47/180$ and the log correction is $1/45$. On the logarithmic window the contour height $b=(1+x)^{-1}$ gives $hx/b=o(1)$ and the Gaussian tail beyond $h^{-1/10}$ beats every fixed power. This checks the local expansion. A separate review of the full asymptotic summation is still warranted.

## 2. [Gaussian forests](../papers/gaussian-graphs-and-forests.pdf)

- In (V) the positive-diagonal assumption matters. A zero diagonal cannot normalize a Gaussian site. Such a row is zero by positivity and may be removed. A positive diagonal with $v_i=0$ instead gives $t_i=\theta_i$, $a_i=1/2$, $q_i=R_i=1$. Its smoothed factor has integral one. The covariance split follows from $(I-A)^2\ge0$, independently of entrywise signs.
- The determinant generating function follows by expanding principal minors. Differentiating the occupation of each energy gives $t p_j(1-p_j)$, so summation gives $t\operatorname{Var}|\mathcal S|$. For the transfer matrix, odd products are off diagonal and even products give both alternating choices. A constant precision gives the stated squared hyperbolic sine ratio.
- The width crossover is $3.20819591765562\ldots$. The test at $16/5$ gives $0.9123369988624\ldots$. The displayed $0.91234$ is a valid rounded upper bound. The test does not determine the optimal coefficient. I rephrased the introduction on page 22.
- The entropy identity in (Q) has the correct signs. The Hilbert–Schmidt estimate gives $D(A\Vert M)\ge\|A-M\|_1^2/4$ and hence $J_Q\ge\|A-B\|_1^2/16$. This local check does not establish all the infinite-dimensional approximation or stability arguments.

## 3. [Moving domains](../papers/moving-domains.pdf)

**(Cut) is a lower bound.** The exact sum averages $f_\nu(E_j-E_i)$ over every crossing edge, conditionally weighted by $c_{ij}/m$. Replacing each crossing gap by the adjacent gap decreases this average. On $(0,D)$, integrating the product of normalized sine modes with $x$ gives $X_{14}=-32D/(225\pi^2)$. The first cut has positive weight at finite temperature and this edge has gap $15\pi^2/D^2$ instead of $3\pi^2/D^2$. The increase is strict for $\nu>0$. The added example is on page 2.

For (Layer), dividing by $\epsilon$ after $\theta=\epsilon^2u$ gives the limiting wall $-u^2/4$ since $M\epsilon^3=1$. Brownian scaling at $u=2v$ gives the stated factor 2. The dyadic exponent becomes $(\xi+v^2)^2/v$, minimized at order $\xi^{3/2}$. For the five-pole example the cubic correction cancels the $s^{-2}$ coefficient. The quadratic factor stays positive for $\eta<4/(\sum r_i)^2$. The example is for abstract measures. The sign script checks the finite ripple range only. The high-mode analytic bound, contour limit and full transport argument have not been rederived in this audit.

## 4. [Low dimensions](../papers/ball-heat-low-dimensions.pdf)

The planar bridge covariance determinant is $1/27$. The Gaussian determinant has absolute first moment 1 and second moment 2 before scaling, giving the two triangle moments in the paper. At $t=1/20$ the three-mode lower bound is $0.35280334$ and the interval value is $0.31607684$. The combined small-time error divided by $t$ is increasing and reaches $0.486844$ or less at $0.001$. The interval script completed 629 steps. The strict interpolation margin uses $\log(126/125)<0.008$ and a total second derivative bound strictly below 40. The long-time argument compares the weighted rates with $17.25$ and retains the positive $1/(2t)$ prefactor derivative. The mixed-volume approximation argument has not been independently formalized.

## Files and execution

All six scripts in the checking archive matched their working copies byte for byte and ran successfully. The shared heat checker passed. Both edited papers rebuilt in three passes without reported warnings or overfull lines. The four PDF lengths are 19, 26, 21 and 3 pages. Both reported logarithms and the variable in “(b smooth)” were already present in the source and extracted PDF text. The local reading note explains why the Riesz and zeta drafts are omitted. No external communication or publication was made.

This was an internal mathematical audit. I did not verify priority, all outside references or every regularity assumption. The four papers remain private candidates for review.
