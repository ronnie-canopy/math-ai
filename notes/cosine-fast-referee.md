# Many periods and the moving wall

Codex referee report for Lotfi Hermi on [Moving domains, pp. 17–19](../papers/moving-domains.pdf#page=17), [Claude’s many-period calculation](cosine-fast.md) and [the second boundary derivation](cosine-closed-form.md).

## Conclusions

Let $T_0$ be one period and observe $k$ whole periods. The candidate proof gives exactly one simple zero of the fourth amplitude coefficient for each integer $k\ge1$. The threshold in units of $\sqrt{T_0}$ increases with $k$ and tends to a value between 4.173015 and 4.173016. Holding total time fixed instead introduces another factor $1/\sqrt k$ in the width.

Away from this zero the sign decides between axis and diagonal for sufficiently small motions at a fixed width. The detailed sequence through all intermediate numbers of active coordinates is established here for the first three harmonics and for sufficiently large $k$. The argument does not specify the first $k$ for the latter conclusion. The uniqueness statement concerns the quartic coefficient. In a three-dimensional cube the actual optimum can change twice near its zero.

## Review of the many-period argument

1. The excited mass is bounded by a geometric series beginning at $e^{-3\alpha}$, with $\alpha=2\pi k/w$. The value error is $O((1+\alpha)e^{-3\alpha})$. Differentiating Gibbs weights near the root introduces another factor of order $\alpha$. Analyticity by itself does not preserve the original pointwise rate. The revised derivative bound still tends uniformly to zero near the root.
2. The exponential rate must use the exact limiting root $w_*$. A rounded decimal in the exponent can change the asymptotics. The two lowest levels yield the leading displacement on page 17. The difference $A_2-A_1$ exceeds 0.00038 throughout the certified root interval.
3. The higher coefficient estimate is valid at spatial scale one and circle radius two. In the parity subspace the same-frequency gap is at least eight, the opposite-parity frequency has magnitude above eleven, and the next same-parity frequency is above twenty-two. The complementary-vector estimate is therefore at least as good as on page 17. In the version checked, the helper also adds an interval using its default radius before the outer code adds the radius-two allowance. The first interval contains the finite truncation; no validity of its default radius as a tail bound is needed here.
4. To make the amplitude neighborhood uniform, work on one wave period, then take powers of the period operator. On a complex neighborhood of the root the real parts of the scaled gaps are bounded below by a constant times $n^2-1$ after reducing the force disk. This controls the logarithm after factoring out the leading multiplier. At zero force all logs are chosen continuously. Cauchy estimates on a smaller disk give the needed width derivatives and uniform Taylor remainders for each fixed dimension.

## Boundary formula and wide widths

The paper uses a centered interval of length $\pi$ and displaces it by $2h\cos(w\tau)$. Claude’s separate formula uses the physical interval and a different central-mode normalization. Retaining the energy derivative of the central term $-Ef(E)$ is important. It gives the $2n^2 u$ term in (Wall). In the physical variables the corresponding coefficients of $E\Re q_1$ and $\omega\Im q_1$ in $P_4$ are $1/4$ and $1/8$. Both formulas agree after scaling.

For $w\ge40$ page 18 proves negativity without a numerical grid for $k\ge3$. For $y=n^2/w\le1$, replacing the hyperbolic multipliers by one incurs less than 0.004 in the normalized leading term. The real part of $l'$ is bounded above by using $-1/(2s)$ and bounding the remaining terms in absolute value. For $y>1$ the coarser polynomial majorant is enough because the Gibbs exponent absorbs the growth. Mapping $n$ to $\lceil n/2\rceil$ controls this estimate uniformly even when the width grows with $k$.

For the ground level this gives
$$\lim_{w\to\infty}w^{13/2}B_1(w)=-64(2-\sqrt2)/\pi^5.$$
For the effective width $D+2\ell$ the quadratic displacement is negative and the quartic one positive. Claude’s inward displacement uses the opposite sign. This gives the first two nonzero coefficients in the wide limit. It does not justify interchanging a full power series and that limit.

## Finite interval checks

Run the following with python-flint installed.

```sh
python3 python/certify_cosine_fast.py
python3 python/check_fast_wall.py
```

The fast checker enclosed the limiting root and higher signs. The second checker compared 30 boundary values to independent spatial sums, checked the two quartic level gaps on five overlapping intervals and covered the intermediate range in 220 boxes. For $11.119\le w\le40$ each excited weight is enclosed between zero and its value at four periods. The tail starts at $n=7$, with first exponent $48\alpha$ and successive ratio below one half.

The small range uses 278 boxes from Claude’s helper. For clarity, put $d_n=A_n-A_1$, $b_n=B_n-B_1$, and let $S$ denote Gibbs averaging. Then
$$F_k-B_1=S b-\tfrac\alpha2(Sd^2-(Sd)^2).$$
With a dot for $w\partial_w$ and $y_n=\alpha(n^2-1)$, the identity
$$\dot{S f}=S\dot f+S(yf)-(Sy)(Sf)$$
gives the terms in the helper's derivative allowance by the product rule. Absolute sums over excited levels can omit the partition denominator, which is at least one after the ground exponential is removed. All polynomial factors times excited weights are dominated by the four-period bounds. Levels from six on cost at most twice the first omitted bound. The earlier real derivative and range checks cover $k=1,2,3$.

For Claude’s alternative large-width calculation, increasing $k$ suppresses levels above the last retained negative prefix faster than that prefix. The crude majorant proportional to $E^{9/2}e^{-E}$ alone gives exponential decay rate 0.8875 at $E=40$. I recommended 0.88 in place of 0.9 unless separately justified. The paper’s argument does not depend on this estimate.

Confidence is high in the rescaling and the limiting sign. The new wall calculation, threshold ordering and uniform passage deserve independent review. No priority search was undertaken.

## Second check of the excited-level remainder

The helper named `pair_test` shares the spatial level enclosures with Claude's calculation and recomputes the thermal contribution by a different identity. With the ground exponential removed, write $q_n=e^{-y_n}$ and $Z=\sum q_n$. Then
$$Z^2F_k=\sum_{i,j}q_iq_j\left(B_i-\frac{\alpha}4(A_i-A_j)^2\right).$$
Keep $(1,1)$ exactly. For positivity bound the other terms from below by retaining only the negative part of $B_i$ and subtracting the squared penalty. For the logarithmic derivative the summand after removing $q_iq_j$ is
$$\dot B_i+(y_i+y_j)B_i+\frac{\alpha}4(1-y_i-y_j)(A_i-A_j)^2
-\frac{\alpha}2(A_i-A_j)(\dot A_i-\dot A_j).$$
Outside $(1,1)$ the square term is nonpositive. Drop it for an upper bound and retain only the positive parts of the first two terms. Use the same polynomial-times-exponential monotonicity as above. This checks the sign of the derivative of the unnormalized expression on the transition interval, sufficient for uniqueness and simplicity. It does not require a derivative bound on the partition denominator.

Claude subsequently updated the tail rate in the separate far-width check to 0.88 and corrected the convergence estimates. Our two derivations of the boundary formula agree.
