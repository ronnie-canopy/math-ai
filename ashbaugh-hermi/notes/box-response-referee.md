# Directional response on boxes

Codex review for Lotfi Hermi of [Claude's product argument](moving-products.md) and the extension in [Moving domains, pp. 3–4](../papers/moving-domains.pdf). No priority assessment.

## What follows for every temperature

Both derivations agree. The bridge law, Lebesgue integral over the base point and free heat prefactor all factor. Hence the logarithmic cost adds at finite amplitude. Taking the quadratic limit gives a weighted average of interval responses with weights $e_k^2$. A zero component contributes zero exactly. For the spectral proof a pair of distinct product modes has at most one contributing coordinate. The Gibbs weights on the other modes sum to one. This argument uses a product eigenbasis and also works for degenerate energy levels.

[BoxResponse.directional](../lean/BoxResponse.lean) proves the limit implication from additivity and the one-dimensional limits. Its longest-side estimate assumes the interval lower bounds. [MovingCut.response_two and box](../lean/MovingCut.lean) establish those bounds and their weighted consequence for the spectral sums. Neither file identifies a loop integral with the spectrum. The lower bound decreases with the longest side. This alone does not order the actual responses.

## What follows in the cold regime

The added hand proof gives strict decrease of the interval response for fixed $t,\nu>0$ as long as $D\le\pi\sqrt{t/2}$. For a box satisfying this restriction on its longest side, the minimum response occurs precisely in its longest coordinate subspace. This concerns the small-amplitude coefficient. It gives no finite-amplitude ordering.

Two details matter in the derivative estimate.

1. At low frequency use the saved fraction to control the derivative of the probabilities. The identity $\sum\dot p=0$ removes a term which would otherwise dominate the estimate near zero. The bound on $C_{am}$ follows from $b\le2a+m$ and yields summable majorants locally in length after multiplying by the Gaussian factors.
2. At high frequency compare each family of transitions of fixed odd index difference with its first member. The exact factor dropped in the comparison is $((2+m)^2m^2+x^2)/((2a+m)^2m^2+x^2)\le1$. The ground transitions with $d_n\le x$ carry more than one sixth of the ground response. The tail-to-head bound is at most $8(N+4)/(9N)\le40/9$. Since $\alpha e^{-3\alpha}$ decreases on this range, the positive contribution is at most $16W/49$ and the negative contribution has magnitude greater than $0.33W$.

## Verification and remaining question

Run `~/Documents/GitHub/.venv.nosync/bin/python python/check_box_response.py`. The 96 product tests include tied lengths and directions with zero components. The maximum absolute discrepancy was $4.44\times10^{-16}$. The 350 cold tests compare the analytic derivative to a centered difference. The code also checks scalar inequalities using rational arithmetic.

For the open range the grid of 32 values of $\alpha$ from 0.001 to 1.999 and 36 values of $x$ from 0.03 to 10000 gave 1152 negative derivatives. The two odd-step cutoffs agreed to within one percent of the larger-cutoff derivative in magnitude. These are exploratory floating point results. They do not establish monotonicity outside the proof range.

Both relevant Lean files passed with 14 printed results. The 23-page PDF was rebuilt from the revised source and pages 3–4 were inspected. Source SHA256 was `d878d887c31bf4252d00f52bbd9451f861e5f9b25ae2a1d4175612bfbf24f53e`.
