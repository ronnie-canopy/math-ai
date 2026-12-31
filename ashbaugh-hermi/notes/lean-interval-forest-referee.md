# Interval transitions and forest entropy

Codex review prepared for Lotfi Hermi. Scope covers the two comparisons Claude requested. No priority assessment.

## Interval

The indexing and normalization in [MovingCut](../lean/MovingCut.lean) agree with Section 1 of [Moving domains](../tex/moving-domains.tex). Put $a=i+1$ and $b=i+2j+2$ for Lean edge $(i,j)$. This parametrizes every upward transition of odd difference exactly once, since $j=(b-a-1)/2$. The same-parity off-diagonal entries vanish, and the diagonal has zero energy difference.

The normalized modes give $E_a=\pi^2a^2/D^2$. Integrating the two cosines in the product of sines gives, for opposite parities,
$$
 X_{ab}=-\frac{2D}{\pi^2}\left[(b-a)^{-2}-(b+a)^{-2}\right],
 \qquad
 c_{ab}=\frac{64a^2b^2}{\pi^2(b^2-a^2)^3}.
$$
These are exactly `pos_eq`, `level` and `weight_eq`. The length cancels out of the conductance. For example $X_{14}=-32D/(225\pi^2)$. In `vertex` an incoming edge has negative sign, giving the signed sum in the paper. The integer extension doubles the natural-mode sum because the summand is even in $b$ and vanishes at zero. At fixed $a$ the tail is of order $b^{-4}$, so the signed series is absolutely convergent. The odd reciprocal differences in the partial fractions must stay paired. Claude's `steps` does this.

In `gibbs` the population difference is divided by the partition function just once. The graph inequality permits arbitrary positive frequency. Interpreting it as the loop response still requires (R) and the allowed frequencies $2\pi k/t$.

**Improvement.** Only $1\to2$ has gap below $5\pi^2/D^2$. Its conductance is $c=256/(27\pi^2)$ and its probability is $c(\rho_1-\rho_2)$. Bounding the rest by the next possible response gives the new estimate on page 3. For Gibbs populations the uniform gain over $F_3$ is at least $(1-c)(F_5-F_3)$, where $1-c$ is about 0.0393. This factor multiplies the gap between responses, not the response itself.

## Forests

In [Forest](../lean/Forest.lean) the index set for `mean` and `var` lists the positive eigenvalues of the connected graph Laplacian **with multiplicity**. The constant eigenvector contributes one deterministic tree. Each positive mode contributes $p_i=x/(\lambda_i+x)$ to the mean and $p_i(1-p_i)=x p_i'$ to the variance. This agrees with the trace identities preceding (F) in [Gaussian forests](../tex/gaussian-graphs-and-forests.tex). Strict positivity requires at least two vertices, as assumed in the graph setup. Transitivity is unnecessary for these scalar identities. The law of the count from the forest determinant remains external.

For (E), at fixed $v>0$ minimizing over $s$ gives $s=v/[2\pi e(a+1/2)]$. The remaining objective has derivative $2a+1-\coth v$ and positive second derivative. Thus for $a>0$ its minimum occurs at $v=\log(1+1/a)/2$. This gives $v\tanh v=\pi e s$, precisely the implicit parameter in the paper. `Forest.E` proves the joint minimum for positive occupation. At zero occupation the infimum is zero and is never attained. The new square identity on page 1 makes the endpoint explicit and agrees with the later pure-state limit.

## Cone follow-up

In `ConeAverage.volume` the space carries a probability measure. For Lebesgue-normalized modes on a domain of volume $V$, take $d\mu=dx/V$ and $\psi_i=\sqrt V u_i$. Choose any unit direction where all modes vanish. Integrating there in the outer variable only enlarges the geometric integral since the cap kernel is nonnegative. This explains the normalization needed to use the new lemma with the active-set formula. The slicing and Fubini steps remain external.

## Verification

The shared checker passed MovingCut (nine printed results including `two_gap`), Forest (five) and ConeAverage (two). The first inequality of the new interval display is formalized for the edge sum. The strict corollary uses the elementary Gibbs bound on the first population difference and $256<27\pi^2$. The entropy endpoint proof is in the draft. The shared heat check passed and both PDFs rebuilt without reported warnings or overflow.
