# A circular hole defeats the proposed planar shift

Prepared for Lotfi Hermi · 25 December 2026 · Counterexample to the question in [Between Faber–Krahn and Pólya](shifted-polya.md)

Let $A=\{x\in\mathbb R^2:1/15<|x|<1\}$ and $j=j_{0,1}$. Then
$$
\frac{12\pi}{|A|}+\left(1-\frac4{j^2}\right)\lambda_1(A)-\lambda_3(A)>0.045 .
$$
Thus even a smooth connected planar domain defeats the proposed shift. Any coefficient $c$ valid in $\lambda_k\ge4\pi k/|\Omega|+c\lambda_1$ for all planar domains must satisfy **$c<0.303766$**. Ordinary Pólya is unaffected.

The geometry suggests why this happens. At the center of a disk the first mode is largest while both members of the next pair vanish. Removing a small concentric disk raises the ground state much more than the pair. The right side pays for that increase.

## Short proof

Write $a=1/15$. The radial calculation below gives one eigenvalue in $(9.92501,9.92504)$ and an angular order-one pair at a common eigenvalue in $(15.06842,15.06845)$. The radial eigenvalue must be first, since Krahn–Szegő gives $\lambda_2(A)\ge2j^2/(1-a^2)>11$. The two angular eigenfunctions therefore give $\lambda_3(A)<15.06845$ without any further ordering argument.

Using $j^2>5.78318$ gives
$$
\frac{12}{1-a^2}+\left(1-\frac4{5.78318}\right)9.92501-15.06845
=\frac{2296821407}{50602825000}>0.045.
$$
Also $(15.06845-12/(1-a^2))/9.92501<0.303766$.

## Checking the four signs with rational arithmetic

For the parameter $x$ put $b_i=(-xr^2/4)^i/(i!)^2$, $H_i=\sum_{l=1}^i1/l$, and
$$U(r)=\sum_{i\ge0}b_i,\qquad W(r)=\sum_{i\ge0}b_i(\log r-H_i).$$
Substitution gives $u''+u'/r+xu=0$ for both, and their Wronskian is $1/r$ by the behavior at zero. Their derivatives solve the angular order-one equation by differentiation. The derivatives remain independent for $x>0$ since no nonzero constant solves the radial equation.

Write $D=r\partial_r$. For $m=0,1$ form the determinant with columns $D^mU,D^mW$ and rows $a,1$. Its vanishing is the Dirichlet condition, since multiplication of each derivative row by the corresponding radius preserves zero boundary data.

| Order | Lower endpoint | Upper endpoint | Approximate truncated determinants, in millionths |
|---|---:|---:|---:|
| 0 | 9.92501 | 9.92504 | +2.172, −2.232 |
| 1 | 15.06842 | 15.06845 | +2.814, −3.433 |

Keep $i=0,\ldots,12$ and use $2.7080502011$ for $\log15$. Its error is less than $10^{-10}$ by expanding $4\log2+\log(15/16)$ with the first fourteen odd powers in the arctanh series at $1/3,-1/31$. At $a$ the error multiplier is at most two for either column involving the logarithm, since $xr^2/4<1/50$ there. At one the logarithm is exact. A common absolute tail bound for all four entries is
$$2\cdot 26\cdot17\cdot 4^{13}/(13!)^2<10^{-8},$$
using $H_i\le i$ and successive majorant ratios below $1/2$. Every truncated entry has magnitude below ten. Thus the determinant errors are below $10^{-6}$. All four signs persist. Continuity gives the claimed roots.

Finally the degree-nine partial sum of $\sum(-u)^i/(i!)^2$ is positive at $u=5.78318/4$. It is decreasing from zero to that argument, since its derivative is at most $-1+u/2$ by pairing the remaining terms. The alternating tail is nonnegative, giving the asserted bound on $j$.

Run python3 python/certify_annulus.py for the [rational checks](../python/certify_annulus.py). The program uses only the Python standard library. The decimals printed for the determinants are for orientation.

## Further consequences

Every disjoint union of $l$ copies fails at index $3l$, with the identical deficit. This also gives connected counterexamples at those indices. Arrange the copies a positive distance apart and join consecutive outer boundaries by strips of width tending to zero along fixed line segments. The volumes converge and domain monotonicity preserves the upper bound on $\lambda_{3l}$. For $\lambda_1$, take normalized first eigenfunctions extended by zero in a fixed enclosing box. Their energies are bounded, so a subsequence converges weakly in $H^1_0$ and strongly in $L^2$. The limit vanishes almost everywhere outside the closed annuli because the added segments have measure zero. The annuli have smooth boundary, so its restriction belongs to the Dirichlet form domain on their union. Lower semicontinuity gives the matching lower bound. The strict violation consequently persists for sufficiently thin strips.

Whether the original coefficient survives on simply connected planar domains is a separate question.
