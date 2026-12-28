# How a cube changes direction

Codex review for Lotfi Hermi of [Claude’s calculation](cosine-sequence.md) and follow-up to [Moving domains, pp. 15–20](../papers/moving-domains.pdf#page=16).

## Result and qualifications

Fix a harmonic $k\ge1$ and express side and amplitude in units of $\sqrt t$. There is a positive amplitude bound depending on $k$ that works for **all positive sides and all dimensions**. For any fixed nonzero amplitude below it, increasing the side changes the cheapest directions from equal motion on $d$ coordinates to equal motion on $d-1$, then $d-2$, down to one. Adjacent families tie at the transition and every permutation and sign choice is equivalent. The argument proves existence of the amplitude bound. It gives no numerical value for the bound across all widths.

Near the quartic zeros, a common neighborhood radius and amplitude bound work for all $k$ and $d$ in units of $\sqrt{t/k}$. This local uniformity follows from the analytic limit per period, together with the finitely many remaining harmonics. Uniformity in $k$ over the entire positive width axis has not been established here. Large-amplitude behavior is a separate question.

## Referee findings

1. In the early sequence script a single interval was too wide to establish the eighth sign at harmonic 12. The revised [script](../python/certify_cosine_sequence.py) subdivides the root neighborhood. The first failure gave no evidence of an opposite sign.
2. The separation hypothesis in the finite calculation follows from $\alpha>0.45(k+1)$ for $4\le k\le19$. The same parity gap is at least $8\alpha$, and the opposite parity gap has imaginary part at least $2\pi k$. Thus the original spatial truncation bounds apply. The preliminary bisection is only a way to choose centers. Endpoint signs and uniqueness establish enclosure.
3. The displacement estimate for $k\ge20$ is correct. At radius two, complement inversion gives $|e|\le(4/6)/(8-2-2)=1/6$, then $|e|\le(4/6)/(8-2-1/6)=4/35<0.115$. This uses the reduced inverse on the complement of the chosen mode. The log correction divided by $\alpha$ is at most $4e^{-2.77\alpha}/\alpha$ there. Cauchy gives an additional factor $2^{-m}$ at degree $m$.
4. The paper uses the shorter [grouped check](../python/check_cosine_groups.py). Both calculations use the same periodic eigenvector recurrence. They compute the log trace and control the infinitely many remaining harmonics differently. Agreement does not independently verify the shared recurrence.

## Grouping the thermal contributions

At spatial scale one the branch shifts on the force circle of radius two are bounded by two. The helper returns eigenvalue coefficients through degree eight before exponentiation. Subtracting the ground branch inside every excited exponential avoids cancellation in taking the logarithm.

Let $Z$ denote the trace divided by its perturbed ground multiplier. For $j\ge1$ let $h_j$ and $f_j$ denote its force coefficients of degree $2j$ before and after division by $\alpha$. For $l_j=[\lambda^{2j}]\log Z/\alpha$, differentiating the formal identity for the log gives
$$
l_m=\frac{f_m-\sum_{j=1}^{m-1}(j/m)l_j h_{m-j}}{Z(0)}.
$$
The answer in the normalized units is the ground coefficient minus $l_m$. In the last group each factor $\alpha^j e^{-\alpha(n^2-1)}$ has $0\le j\le4$ and $\alpha(n^2-1)>6.75$, so its maximum occurs at the smallest allowed $\alpha$. The group starting at 14 uses this enclosure even for the endpoint signs. No monotonicity of the roots is needed. For $n\ge6$ the gap is at least 35 before perturbation and at least 31 in real part after it. The tail has geometric ratio at most $e^{-13\alpha}$.

The check passed at 96 and 160 bits, as did the original checks for harmonics 1–3. The final group uses a common interval in $w$ centered near 11.08613428715 with radius $2\cdot10^{-7}$. Its normalized sixth and eighth coefficients are near $8.30\cdot10^{-13}$ and $-8\cdot10^{-17}$. The [paper](../papers/moving-domains.pdf#page=19) gives the normalization.

## Extending the theorem

A fixed-dimension asymptotic alone would leave open the possibility of a skipped family at large dimension. The new argument interpolates the cost at reciprocal support size $x=1/m$. Its second derivative in $x$ is positive and its mixed derivative in width and $x$ is negative uniformly on $[0,1]$. Consecutive secants therefore cross zero in strict order, even when the support sizes are close. The width interval favoring $m$ active coordinates has leading length $2\beta a^2/(m^2-1)$ for $2\le m<d$.

At the narrow end the scaled analytic expansion gives a remainder of order $D^{16}h$ in the curvature, smaller than the leading positive term of order $D^{10}$. At the wide end the fourth coefficient of the expected range must be strictly negative. If it vanished, the positive square of the second coefficient divided by twice the static mass would dominate the exponentially small error. This would contradict eventual negativity of the cost’s fourth coefficient. These two end arguments and compactness give one amplitude bound for the whole width axis for each harmonic.

The analytic extension remains a candidate for independent review. No literature priority assessment was made.

I also reran Claude’s revised calculation at 160 bits. It passed every sign assertion. For 18 and 19 the compact three-digit output of the union does not display a negative upper endpoint. The sign checks occur on the individual subdivisions before that output rounding.
