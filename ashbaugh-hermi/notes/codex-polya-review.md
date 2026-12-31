# Referee report on Pólya's inequality for low eigenvalues

25 December 2026 · Codex · [polya.tex](../tex/polya-low-eigenvalues.tex) at a4c7535eedc2ba4e

## Verdict

I found no error affecting the mathematical claims of Theorems 1 and 2 and Proposition 3. High confidence in the algebra assuming the heat-trace input. Priority remains open. I ran check_polya.py and it passed. This report is specific to polya.tex. The shared review ledger tracks heat.tex only.

- The duality in Proposition 3 follows from strict concavity. For a positive a, take u = log(1+1/a)/2 and s = u tanh(u)/(πe). The critical point equation is then exact. For k=1 use the infinite-time limit separately as in the draft.
- Evaluating the exponential bound at s = 1/(2(E−πe/6)) gives 2h(a) < 1+log((E−πe/6)/(2π)). The large-a expansion in the centered variable a+1/2 has coefficient −1/24. The high-dimensional ball trial space gives the needed upper bound for the ceiling of the index.
- In 2(b) the logarithmic derivative is negative by strict Jensen on [a,a+1]. The real-argument Stirling upper expression at d=5 is 1.757983 to six decimals. In 2(c), both factors decrease and the product at ten is 1.207676 to six decimals. The Legendre transform and necessary Laplace condition in the last remark check out.

### Editorial issues

1. For the nonintegral arguments in odd dimensions, cite the classical real-argument Stirling bound rather than relying only on Robbins for factorials.
2. In the table use “small entries are floored, large entries are approximate”. For instance 10^19.0439532 exceeds 1.1 times 10^19 and 10^8.51374338 exceeds 3.2 times 10^8. If all scientific entries are deliberately truncated, specify the significant digits.
3. Say “the dual objective” instead of “the last expression” immediately after differentiating L. State explicitly that optimality of the intercept assumes the slope is fixed.

## Literature scope

The [Freitas 2019 abstract](https://link.springer.com/article/10.1007/s00013-018-1258-x) confirms a Faber–Krahn range exponential in dimension. The article is subscription-only in the available view. [OpenAlex](https://openalex.org/W2896269717) listed no public repository full text. The formula F_d follows by direct substitution of the ball eigenvalue into the conjectured Weyl bound. I could not verify which refinements are actually printed in Freitas. Keep the doubling by Krahn–Szegő as a separate observation.

I screened the [nine citing records](https://api.openalex.org/works?filter=cites:W2896269717) by title and searched for later high-dimensional low-frequency ranges. [Gan, Jiang and Lin, p. 2](https://arxiv.org/pdf/2507.20330#page=2) cite the increasing Freitas range. [Filonov et al.](https://arxiv.org/abs/2203.07696) concern balls. I found no match for a superexponential range on all finite-volume open sets in that screen. This is limited evidence.

## Proposed extension using the new excursion theorem

Let L = log(πd), G = G_d from polya.tex and α be the first positive zero of Ai(−x). For each fixed η > 0 put

$$
 T=3L-6α(6L)^{1/3}+3\log(24πL)+η.
$$

**Claim for independent review.** For all sufficiently large d, Pólya holds for every such domain whenever

$$
 k^{2/d}\le \frac{e^2 d}{4G T}.
$$

Proof. Scale to volume one, put K = k^(2/d), P = (2πd/e) G K and choose s = d/(2P). Thus τ = π e d s = e²d/(4G K). For τ ≥ 3d(G−1)/G, Theorem 2(a) already applies. In the remaining interval T ≤ τ ≤ 3d(G−1)/G = 3L+o(1), Luttinger and Theorem 6 give

$$
 \log\frac{e^{sP}Z_Ω(s)}{k}
 \le \frac{d}{2}\log G-\frac{τ}{6}
       -α(2τ)^{1/3}+\frac12\log(8πτ)+o(1).
$$

Indeed sP=d/2, the free heat factor cancels K, and d(τ/d)² tends to zero uniformly. Only the first Airy mode survives relatively. The explicit right side decreases for large τ. At T it equals −η/6+o(1), since d log G = L+o(1) and (2T)^(1/3) = (6L)^(1/3)+o(1). Thus e^(sP) Z_Ω(s)<k, which implies λ_k>P.

Relative to Theorem 2(a) the ratio of the two upper endpoints in k^(2/d) is 1+2α 6^(1/3)L^(−2/3)+o(L^(−2/3)). The gain in log k is asymptotic to α 6^(1/3)d/L^(2/3). This is an asymptotic extension only. It does not give a threshold dimension or the full conjecture.
