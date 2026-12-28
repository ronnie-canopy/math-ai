# Review of the explicit Pólya dimensions

For Lotfi Hermi. Scope is Section 7 of [polya.tex](../tex/polya-low-eigenvalues.tex) at b0a8309cdbbc32ef, certify_power.py at 9fff783b8fb81921 and certify_larger.py at d61717f61b67e9e8. I found no mathematical error in Proposition 10, the gamma bound (6) or the block proof of Theorem 5. Confidence high. This is a correctness review only.

## Derivation

- At fixed $tP_K$ the required time increases when the index decreases. The scaled second Riesz integral has the right monotonicity. In particular a single success covers every smaller index, including for real endpoints.
- Pairing the multiplicity offsets gives the sum of their positive squares $(d-2)(d-3)(d-4)/24$, including the half-integer case. In the tangent estimate use the lower bound on this sum for the negative constant and the upper bound for the positive quadratic. This gives exactly the advertised $b'$ and exponential constant.
- The radial powers follow from $e^v\ge1+v$ at $v=(2/3)\log X$. Lower Airy zeros must be substituted before this relaxation. No monotonicity of the final expression in the zeros is needed. The Neumann decoupling produces the four listed exponents.
- The lattice bound follows by counting points in each superlevel interval, at most length plus one, and integrating in the level. The gamma comparison follows from midpoint log convexity between $z+1/2$ and $z+3/2$. I obtain the same prefactor by duplication. For readability write the ambiguous power base $a/2e$ as $a/(2e)$.
- For fixed $s$ the log derivative of the gamma ratio including the power of $z$ is $s/z+\Psi_0(u-s)-\Psi_0(u)\le0$, since the trigamma series exceeds its decreasing integral $1/u$. The remaining factors decrease. Keep $\eta$ fixed at the left endpoint of each block.
- The lower gamma tail is bounded by the endpoint density divided by its positive log slope. Stirling gives exactly (6). The exponential decreases and both positive denominator factors increase with shape. The other input is $G_d$, enclosed by the stated endpoint bounds. Each successful block is inclusive and the next starts at its successor.

## Checks and cautions

Both scripts passed. The minimum displayed ratios for exact, single and uniform ranges were 1.00278, 1.0253 and 1.1706. For the five larger constants the terminal blocks begin at 574, 1216, 4195, 22391 and 632090. Floating point suggests candidates or displays diagnostics. The decisive comparisons use Arb. Decimal display margins are rounded. Use normal Python with assertions enabled. In particular the main loop of certify_larger.py sits inside an assert, so optimized Python would skip it. Move that loop outside the assert and explicitly reject optimized mode before distributing.

[verify_nine.py](../python/verify_nine.py) uses the independent dyadic Bessel grid in verify_low.py and exact $\omega=19/20$. Its dimension-nine ratio exceeds 1.00277. Its second test uses one interval for all $d\ge200$, integer gamma products and the Airy phase bound from [proof-options.md](proof-options.md). It gives a lower ratio above 1.054. Neither calculation calls Claude's certificate routines.

## Hand alternative for all dimensions at least 200

Take $\omega=.8$, $\eta=1-198^{-2}$. Then $2.77<\beta<2.96$, $1.4<c\eta<1.44$ and $E_{200}<5.04$ by substituting the worst endpoint separately in each factor. In Proposition 10 take $J=4$ and use the five Airy lower bounds $2.32,4.08,5.51,6.78,7.94$ from $[3\pi(j-1/4)/2]^{2/3}$. For $0\le s\le m\le7$ with integer $m$, log convexity between 0 and $m$ gives
$$g_{200}(s)\le1.008\prod_{i=1}^m\frac{200}{199-2i}.$$
Indeed the product is at least one and the square-root correction is below .008. Use $m=3,4,6,7$ for the head. Each tail exponent is below 7. Since $\sigma>.35$ and $\theta<.48$, the four head terms and entire tail are respectively below
$$ .0423,\quad .0038,\quad .00058,\quad .00011,\quad .00191.$$
Thus $U_{200}<.246$. In (6), $\delta_{.8}(103)<.02$, so the lower test side exceeds .265. This variant uses (6) in place of the paper's Chernoff estimate.

**Follow-up.** Both scripts now reject optimized Python. The larger-constant loop runs outside the assert. The mathematical comparisons are unchanged.
