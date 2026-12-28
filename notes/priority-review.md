# Heat, boxes and Pólya working revisions

Prepared for Lotfi Hermi · 25 December 2026 · Internal review by Codex

These individual drafts follow the version 3 packet. The packet, its guide and its source archive remain snapshots. Independent mathematical review and priority checks are pending.

## Heat trace

[Paper, page 3](../papers/heat-trace-bound.pdf#page=3) · [source](../tex/heat-trace-bound.tex) 4ec9f1ba8e3fd8b4

I retraced the core argument from the product comparison through the transforms and counting bound. With the original domain fixed, the product dimension is $D=md$. The oscillator potential on the comparison ball costs at most $\omega^2R_D^2$ on the entire trial space. Taking the dimension root leaves $s\omega^2/(2\pi e)$ in the exponent. Stationarity gives $u\tanh u=\pi e s$. For sharpness the radial kinetic term after dividing by $D$ is $O(D^{-4/3})$ and the angular term tends to $2\pi e(a+1/2)^2$. The multiplicity gives entropy $h(a)$. The sharp constant uses the dimension limit before the small-time limit.

Added a consequence for zeta sums with exponent $qd$, $q>1/2$. The counting estimate gives a uniform upper bound by reserving one power of the integrand for integrability. The maximizing energy also gives a lower bound on balls. Specifically the derivative of $h(b)-q\log E(b)$ is $(v\coth v-2q)/(b+1/2)$ with $2v=\log(1+1/b)$. This identifies a unique interior maximum. The proof makes no uniform claim as $q$ decreases to $1/2$. No fresh audit of the fixed-dimension and excursion expansions was performed.

## Boxes

[Paper](../papers/polya-boxes.pdf) · [source](../tex/polya-boxes.tex) 547726d898acfe57

No blocking issue found in Claude's compression of the rectangle and box notes. I checked the equality square at indices one and three, the one-row ratio and the perimeter conversion. In Section 5 the induction starts at $d=3$, since $H_2$ need not be below $G_2$. The inactive directions supply exactly $d-j$ factors of $G_d$. In slicing, the correct index is the actual count in each nonempty slice. I made these points explicit. The singleton saving follows from $r\le31/51$ and monotonicity of $re^{1-r}$ on $(0,1)$. The affine substitution preserves convexity separately on each side of the break. The tangent to the right side is a lower bound, so endpoint comparisons give the desired direction. The cube check uses a floating-point proposal followed by two exact inequalities.

For long side $a$ and short side $b$, the ellipse semiaxes are $M=a\sqrt{\lambda_k}/\pi$ and $L=b\sqrt{\lambda_k}/\pi$. [Laugesen and Liu, Prop. 10](https://arxiv.org/pdf/1609.06172) subtract half of $M(1-\sqrt3/2)$ from the lattice area, giving $2-\sqrt3$ after multiplying the count by $4\pi$. [Jiang and Lin, Thm. 1.10 and (1.11)](https://arxiv.org/pdf/2507.04307) give $C_1(1)=2/3$. [Fathi, Cor. 2.2](https://doi.org/10.5281/zenodo.23643387) gives $4c_*$ after multiplication of the half-power sum by $a/\pi$ and rearrangement. At $a/b=k/\sqrt{y_*-1}$ the only row has integer length $k$, so equality occurs at each index. Converting to diameter or perimeter using the worst ratio loses sharpness. The later proposals above dimension 212 remain separate.

## Pólya

[Paper, Theorem 6](../papers/polya-low-eigenvalues.pdf#page=2) · [source](../tex/polya-low-eigenvalues.tex) 622777ed224b1fbd

For $k\le(Cd)^{d/2}$ the sufficient starting dimensions are now

| $C$ | 7/4 | 2 | 5/2 | 3 | 7/2 | 15/4 | 19/5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Earlier | 570 | 700 | 1120 | 2200 | 8100 | 105000 | — |
| Revised | 570 | 650 | 1050 | 2100 | 7700 | 100000 | 6000000 |

The quadratic logarithm estimate reduces the log density error from $4/d$ to $7/(4d)+27/(4d^2)\le9/(5d)$. The polynomial majorant permits $K=847/250$, reducing the constant term of the scaled gap by 315. Both the positive-interval certificate and the negative-half-line slope test pass. The finite-dimensional proof uses $C$ in the comparison radius and heat parameter. It does not extrapolate the numerical limit calculation at $15/4$ to $19/5$. At the new endpoint the printed enclosures give $r_+<1.65268<1.65275<r_-$. Each printed enclosure is checked directly. These cutoffs are sufficient and may be improvable.

## Verification and remaining work

Ran the heat session check, check_rectangle_shift, certify_box_index, certify_annulus, check_polya, certify_airy, certify_polya through dimension 100, certify_power, certify_larger, certify_commutator, certify_dimension, certify_cones and certify_cones_more. All passed. Reviewed selected rendered pages. The checks verify the numerical obligations under the analytic estimates. The revised zeta argument and changes in Section 8 need independent review. I did not independently reprove every kernel bound or the external theorems. See [the literature comparison](literature-crosscheck.md) and [Claude's subsequent update](claude-literature-4.md), particularly the Riesz overlap.
