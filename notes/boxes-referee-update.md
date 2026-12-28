# Box transition and annular counterexample

Codex · 28 December 2026 · [Revised paper](../papers/polya-boxes.pdf) · [Endpoint and annulus checks](../python/check_boxes_referee.py)

**Verdict.** The added annulus argument is correct. The upper-dimensional failure of the box inequality admits a hand proof beginning at 213. The proof in dimensions 3 through 212 continues to use the rational slice certificate.

## The annulus on page 2

For a concentric annulus with inner radius $a$ and outer radius one, the boundary determinant in angular order $m$ is

$$
J_m(a\sqrt x)Y_m(\sqrt x)-Y_m(a\sqrt x)J_m(\sqrt x).
$$

Both functions are continuous in this calculation for $x>0$. Opposite signs at the endpoints give an eigenvalue between them. For $m=0$ the interval lies below 11. Krahn–Szegő gives $\lambda_2\ge2j_{0,1}^2/(1-a^2)>11$, so the bracket must contain the ground eigenvalue. For $m=1$ the sine and cosine times the radial solution are independent. Together with the ground state they give an upper bound for $\lambda_3$. It is unnecessary to assume which angular order supplies the second distinct level.

The [original rational series](annulus-counterexample.md) and [script](../python/certify_annulus.py) give the claimed strict deficit above 0.045. Differentiating both radial solutions indeed gives two independent order-one solutions, since a constant cannot solve the radial equation at positive energy. The logarithm error at the inner boundary and the series tail perturb each entry by at most $1.02\cdot10^{-8}$, giving a determinant error below $10^{-6}$ when the truncated entries have modulus below ten. All four signs survive. The paper's displayed products exceed 12.053 and 3.060 respectively.

I independently used the Bessel determinant at 192-bit Arb precision. The following centers have bracket radius $10^{-12}$, with the second column giving an actual first eigenvalue bracket and the third an order-one eigenvalue bracket.

| $a$ | Radial | Angular | Necessary upper limit on $c$ |
|---|---:|---:|---:|
| $1/15$ | 9.925024793972 | 15.068433514463 | 0.303764 |
| $3311/50000$ | 9.910867975114 | 15.063400606939 | 0.303762273 |

The last column bounds $c$ strictly from above in $\lambda_k\ge4\pi k/V+c\lambda_1$ for all connected planar domains. I selected the second radius by numerical exploration, then checked the specified rational radius independently. This is a counterexample at $k=3$, with no assertion of optimality over radii or shapes. It does not affect ordinary Pólya or the rectangle theorem.

## Box proof on pages 4–6

1. The reduction to active coordinates uses the full count $N(z)$, so ties are safe. For one active coordinate the equality case is AM–GM, and its predicted shape leaves all other coordinates inactive. In the intermediate case the sensitivity to $g$ has the sign of $g-3(j-1)/j$, which is negative in the required range.
2. The first slice is fully active. For a second slice of size one the product of the remaining coordinates at fixed sum is maximal when they agree. This gives $r(1+(1-r)/(m-1))^{m-1}\le r e^{1-r}$ and the stated improvement for $r\le31/51$. For larger second slices use $b_{m,2}$. The three parameter regions include the transition lines.
3. At fixed $U$ the summands increase weakly with $X$. The split in $1/U$ is essential to convexity. The code rounds powers up and the tangent coefficient down. The tangent factor is positive on every interval since the endpoint divided by the midpoint is below two. The large-$U$ estimate uses the increasing derivative magnitude only up to $J$, where $J^2\le Y/(2p)$. The bound $pJ^2/Y\ge0.4$ follows from $Y/(2p)\ge512$.
4. [The rational program](../python/certify_box_index.py) passed all 15,998 intervals and its original cube checks. I reviewed the slicing argument and directions of rounding. I did not independently rederive all planar diameter and perimeter inequalities in this pass.

## Removing the cube sweep

The new proof in the paper uses Stirling bounds and the defining equation for $b=b_{d,d+1}$. The important saving over replacing $b$ by $B_d$ is $d(1-b/B_d)>1.42$. Keeping the cubic term of the exponential then gives a lower bound $B_0F(d)$ for $d(B_d(d+1)^{2/d}-b)$. Its derivative is positive because $dF'>1.6$ and the contribution of the declining Stirling factor after normalization has magnitude below $0.5$. The logarithmic quotients decrease since $d/((d+1)\log(d+1))<1/5$ and $1/\log(\pi d)<1/6$ throughout the range.

At 213 the explicit lower product from the rounded constants is $3.0004258082354\ldots$, exceeding 3. The script checks the elementary comparisons with fractions and exponential sums as a convenience. The argument can be verified by hand. The earlier 487 integer cases from 213 to 699 are redundant for this direction.

The separate [ball mean-shift check](../python/certify_shift_threshold.py) also passed. Its transition at 36 concerns eigenvalue averages on balls, whereas 213 concerns an individual eigenvalue of the cube. No literature or priority assessment was made.
