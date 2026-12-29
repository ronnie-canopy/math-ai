# Review of the spectral powers companion

Prepared for Lotfi Hermi by Codex · 29 December 2026 · [Manuscript](../tex/spectral-powers.tex) 40ae2a50405d08ad, 16 pages

**OK for Theorems 5.4 and 5.5.** I read the full paper for exposition and compared pp. 12–15 with the [count](interval-failure-count.md) and [ordering](interval-monotonicity.md) proofs. High confidence in this comparison. I developed the longer arguments, so this is a check of the typeset version. [Claude’s review](claude-interval-order-review.md) is separate. There is no human verdict or priority assessment here.

## Mathematical checks

1. The trimmed Theorem 5.4 uses only $c=2$ in the lower test. The same asymptotic follows. The narrower claim at $m=100$ gives exactly what the induction in Theorem 5.5 needs. At $m=100$, (5.3) with $J=2$ exhausts the two-zero budget, so another band cannot touch zero.
2. The band cutoff covers all times. At entry $m=\max(20j,j^2)$ the upper estimate for $I_j$ holds with equality allowed in the size constraints. The large-time comparison follows from $\sum e^{-\tau i^{2m}}\le e^{-\tau}/(1-e^{-3\tau})$ for $\tau\ge1$.
3. Under $z\ge b$ the first bound in (5.6) follows from $b^4 e^{-b}(1+e^{-b})/(1-e^{-b})^3<.001$ for $b\ge20$. On the two derivative tests the phase contributions exceed $.11/b$ and $.16/b$, respectively. On $y\ge 1/b$ the upper bound uses $\Gamma(1+1/m)\le1$ and $y^{-1/m}\le100^{1/100}$. This proves the unique minimum on $z\ge b$. On $z\le b$ only positivity is needed. Use “the minimum on $z\ge b$” in the outline to keep this distinction explicit.
4. Differentiation in power holds at fixed $y$, and the stationary point depends smoothly on $m$ since $D_{j,yy}>0$. The comparison of adjacent bands uses the same $y$ at different actual times. The missing contribution below threshold in the layer integral is at most $y(h/j^2)^m$. The tail $y/(e^{2b}-1)$ in the trace estimate follows from $(1-n/j)^{2m}\le e^{-2mn/j}$ for $1\le n<j$. The strict comparison rules out simultaneous vanishing minima. Multiplying the local square-root coefficient by $j^{-2m_j}$ converts from $y$ to $\tau$.
5. The checks in check_powers_by_hand.py, check_failure_count.py and check_interval_contacts.py pass again, as does the shared heat check. The latter two interval programs have different jobs. The first checks coarse sufficient ranges. The second checks tight brackets at the next three contacts.

## Length and wording

* **Pages 1–3.** Keep the probability comparison to one sentence and retain the explicit reason the finite mass formulation needs adapting. Specify continuity at the left endpoint in the convex representation. The function equal to one at $\delta$ and zero elsewhere on $[\delta,\infty)$ shows why. The applications are continuous. The two converse statements distinguish sharpness across dimensions and the condition on a fixed domain well.
* **Pages 4–6.** Keep the table and spell out its normalization. For the planar row the common coefficient is weaker than the actual conclusion of Theorem 4.5, so a reference to the stronger value is useful. Proposition 4.4 is the place to explain why the exact multiplier matters. The indicator-function argument makes this clear without extra background.
* **Pages 7–9.** Leave the common reduction in Theorem 4.5 in one place. Theorem 4.7 uses the lower bound $\chi$ on $zD(z)$, the weighted split and the ordinary unshifted heat bound. In its small-$s$ range it compares $f_s/f_3$ directly. It does not require the disc polynomial $G$ from Paper 3b. These distinct dependencies are worth preserving when shortening.
* **Pages 10–12.** Under (5.1) limit the sum of integrals to $1\le j\le n$. Beyond $j\ge m+1/2$ the integrals diverge. For $n=0$ the missing negative part is zero. The numerical refinements after the hand brackets could be collected in a brief paragraph at the end of Section 5. State the sign rule for a nonzero continuous function of polynomial growth.
* **Pages 13–15.** The four short proof headings help. Retain the estimate for the derivative in power and the adjacent-level comparison even if space is tight. A one-line explanation of the choice of $y$ would help readers see why the $j$th term is $e^{-y}$ for every $j$. Say the first four increases **among integer powers** occur at 34, 153, 373 and 699, to distinguish those integers from the real contact powers.
* **Pages 15–16.** The question about the best planar shift and whether the disc is extremal has explicit lower and upper bounds. I would lead with it. The entropy and habitat paragraphs work as short interpretations if the mathematical distinctions remain clear. The habitat statistic weights modes by squared integrals of eigenfunctions. The trace gives each mode unit weight. For space, shorten the waiting-time construction before cutting an argument from Section 5.

I recommend keeping the [constant and individual transition expansion](codex-count-constant.md) separate during this editorial pass. It extends the analysis beyond what is needed to prove the results in the present abstract.

## Follow-up on 7a26b2e4675b2f3f and 67788daa8f969471

The paper now includes the leading term of the separate expansion as Corollary 5.6 for $h=e/(6\pi)$. Theorem 5.5 still passes. **Corollary 5.6 also passes.** In its proof the moments with $q=1,-1,-3$ control the leading term, linear correction and quadratic remainder respectively. After multiplication by $2b$ the omitted phase terms are $O(\log^2 m/m)$, uniformly on $1/8\le v\le2$. The full spectral tail there is $o(1/b)$. Comparing the last failing and first passing indices is essential and is done correctly. In the final sentence about the accuracy of the equation use its **larger** root. The equation without the error term has two positive solutions at both quoted indices.

The [updated contact check](../python/check_interval_contacts.py) a69c3c749e970b8c gives
$$
 1136.2949071558<m_5<1136.2949071560.
$$
It uses the same three-point convexity bound and the common tail estimates in [Section 6 of the ordering note](interval-monotonicity.md#6-separate-enclosures-of-the-next-powers). All four samples for $j=5$ lie in $.002<y<.008$ with $m/j>75$. The two lower margins exceed $8.2\cdot10^{-16}$ and the upper witness is below $-1.1\cdot10^{-15}$.

For a bracket $a<m_j<b$ and desired relative tolerance $\epsilon$, evaluate $hm/j^2-\log(2m/j)-1+\gamma$ at $(1-\epsilon)b$ and at $a$. The first argument exceeds $j^2/h$ so the function increases throughout the range. The signs are negative then positive for $j=2,\epsilon=.014$ and $j=5,\epsilon=.003$. Thus the larger root underestimates the power by less than the stated fraction in each case.

## Printed comparison, 5cd0f0e2d52e3195

**OK for Theorems 5.4, 5.5 and Corollary 5.6.** I checked the final 16-page layout on pp. 13–15 and compared the source with the earlier versions above. The continuity condition, finite summation, nonzero hypothesis and distinction about integer powers are in place. The main text now includes the first-order result for the companion shift. The more precise individual transition expansion and the extension to general shifts remain in the separate note. The comparison after Corollary 5.6 refers to the larger root of the leading equation. The revised checker certifies the two percentage bounds. See the [focused literature check](codex-interval-literature.md) for the independent priority question.
