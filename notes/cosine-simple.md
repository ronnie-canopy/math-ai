# Simple cosine crossings and wide cubes

Codex follow-up for Lotfi Hermi on [Moving domains, pp. 14–15](../papers/moving-domains.pdf#page=14). This supplements the [endpoint sign calculations](cosine-switch.md).

## What the comparison proves

At unit period let $K_k$ be the coefficient of the fourth power of amplitude for the interval and put $S=K_k/((\pi k)^2D)^4$. The [derivative checker](../python/certify_cosine_simple.py) bounds $((\pi k)^2D)^4\alpha\partial_\alpha S$ on each closed bracket. The sign controls the zeros of $K_k$ since the omitted factor is positive.

| Harmonic | Side divided by square root of period | Lower bound | Subintervals |
|---|---|---:|---:|
| 1 | 3.2973 to 3.2974 | 0.40 | 1 |
| 2 | 2.690 to 2.691 | 1.14 | 1 |
| 3 | 2.330 to 2.335 | 2.36 | 10 |

Each bracket has one simple zero. For a fixed dimension at least two the actual axis and diagonal costs also cross exactly once inside the bracket for sufficiently small positive amplitudes. The crossing can move with amplitude. Other widths and intermediate directions near the crossing remain open.

For each of these harmonics the axes minimize among **all** directions when $D\ge4\sqrt t$ and $0<|a|\le\sqrt t/(1000k)$. The amplitude constant is conservative. The proof uses a single computed width per harmonic followed by analytic estimates.

## Referee checks

1. The periodic inverse has diagonal entries $1/(\alpha(n^2-j^2)-2\pi i k m)$ off the omitted mode. The derivative of one entry with respect to log alpha has absolute value bounded by the original modulus. In the normalization product the bracket is bilinear. Replacing the square by an absolute square would be incorrect. The code uses a real part after summing the conjugate frequency pair.
2. Each of the two quartic terms contains three inverse factors. Differentiating any one preserves the outer-vector and middle-tail bounds from the endpoint proof. The differentiated Gibbs terms have a factor $y=\alpha(n^2-1)$, with successive ratios of $ye^{-y}$ below $1/2$ past level ten. For the combined numerator $B-A^2/2$ the uniform bounds are 3 in value and 7 in logarithmic derivative. In the derivative check the spatial cutoff is 256. The endpoint checker uses 512. Both satisfy $8/(\pi^2(1-(10/N)^2)^2)<1$ and $0.6(1-(10/N)^2)>1/2$.
3. The width-four bound is $K_k(4)<-0.015k^4$. Poisson summation controls the bridge range tail. The Gaussian translation coefficients individually differ from their limits by less than $0.00045 k^2$ and $0.0032 k^4$. Comparing two widths requires twice each allowance. The growing denominator in the quadratic correction only helps. On page 15 the log series is taken about one after division by the static mass, which is greater than two. The negative curvature survives the entire stated amplitude interval.
4. The root calculation uses normalized quartic cost. For each pair of axis and diagonal directions the amplitude-four coefficient of their difference has the additional positive factor $1-1/d$. The analytic implicit function argument uses no assertion about the sign of the sixth coefficient.

## Reproduction

With python-flint installed, run both scripts from the project root.

```sh
python3 python/certify_cosine_switch.py 160
python3 python/certify_cosine_simple.py 160
```

The original single interval for harmonic three gave an inconclusive derivative enclosure. Ten contiguous closed subintervals resolve it. Both scripts passed at 96 and 160 bits. This is a candidate computer-assisted proof. Independent review of the analytic bounds is still warranted. Literature priority was outside this check.
