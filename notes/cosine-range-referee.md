# Fourth-order signs over all widths

Codex review for Lotfi Hermi of [Claude’s range argument](cosine-switch-review.md) and its extension in [Moving domains](../papers/moving-domains.pdf#page=16).

## Verdict

I found no error in the real estimates. The complex derivative estimate in the original note needs a bound on the Gibbs factors in addition to the resolvents. Details for its particular disk are below. The global result uses the [real derivative check](cosine-simple.md), which independently settles the three root brackets.

At unit period take $w=2kD^2/\pi$ and $\alpha=2\pi k/w$ for harmonic $k$. The rescaled matrix at temporal index $\ell k$ only depends on $w$. The Gibbs factors and the variance multiplier use the full $\alpha$. This distinction matters for the higher harmonics.

## Error calculation

In the notation of Claude’s note, the exceptional middle pair contributes
$2\Re[(A/2+iwc)^2/(-2iw)]=-Ac$ on the real axis. The singularity at zero cancels. All other reduced entries are bounded by $1/3$.

For the mixed term, set $y=R'VPg$. Then $\|y\|\le1/9$ and $\|Ty\|\le t_0/3$. Thus $\|\partial_x y\|\le\pi\sqrt{t_0/27}$, by Cauchy–Schwarz. Multiplying by $V$ gives $\|TVy\|\le t_2$. Since $\delta$ is supported above $N$, each cross term $[\delta,Vy]$ is bounded by $\epsilon t_2/N^2$. The pure tail costs $\epsilon^2/3$. The missing middle modes cost $t_1^2/(\kappa N^6)$ from two projected tails and one diagonal inverse. For the normalization, the two spatial projections are disjoint under the bilinear pairing. This explains the squared error in $[g,g]$.

The discarded Gibbs mass changes an expectation of $B$ by at most twice the mass times $1/10$. For the variance use the conditional variance decomposition. Both conditional variances are at most $1/9$ and the difference of the conditional means is at most $2/3$. This gives at most $5p/9$ for the variance error, within the allowed $8p/9$.

## Coverage and replication

Run the `three` option of [the range checker](../python/certify_cosine_range.py) with python-flint. It passed at 128 bits.

- For $0<w\le1.05$ the 12 ground-level boxes serve all three harmonics. The bound for excited weights times the affine variance allowance decreases with $\alpha$ there, so harmonic one is worst.
- The remaining real intervals took 37, 59 and 86 boxes. The checker compares the ends of the omitted gaps to the original width brackets and covers at least $D=4$. Each Taylor enclosure uses coefficients through degree six at the midpoint and encloses the seventh derivative divided by $7!$ on the whole interval. The series are applied to finite sums before adding the truncation error.
- On each gap the differentiated real estimate gives one simple root. From width four onward the range tail argument on page 15 gives strict negativity. Thus the fourth coefficient has one zero over all positive widths for each of these three harmonics. This does not assert the same number of changes of the optimal direction for a fixed finite amplitude.

## Optional complex derivative test

For Claude’s original harmonic-one root test only, let $x\in[6.92147,6.92184]$ and $|w-x|\le0.1$. Continue the paired rational expressions holomorphically, using both signs of the frequency. Conjugation itself is only used at real arguments. The change in $\alpha=2\pi/w$ is less than $0.014$, and $\Re\alpha>0.89$. Each full or truncated partition sum has modulus above $0.92$ by summing the absolute excited weights. The first five absolute weights grow by a factor below $e^{24(0.014)}<1.4$. The discarded absolute tail from level six is below twice the real geometric bound, by $e^{35(0.014)}<1.64$ and the successive ratio $e^{-13(0.89)}$.

Each reduced inverse grows relative to its simple majorant by at most $15/14$. Hence the bounds for $A,B$ become $0.36,0.13$, and their individual spatial errors grow by less than two (count the inverse factors in each term, including both factors of $c$). The absolute normalized weight sum is below $1.18$. Dropping the Gibbs tail changes any average of a quantity bounded by $b$ by at most $5b$ times the real geometric tail, by subtracting the two quotients. For the square of the average of $A$ the extra multiplier is below $2(1.18)(0.36)<1$. The same bound applies to the change of that square under spatial truncation. These estimates fit inside the factor 100 in the script at this bracket. Cauchy on radius 0.1 then supplies the factor ten. The optional root test passed. No uniform factor for arbitrary disks or cutoffs is assumed.

The mathematical estimates and the code are candidates for independent review. I made no priority assessment.
