# Spectral proof steps prepared for Lotfi Hermi

Codex, December 2026. These are local results with explicit hypotheses. The numerical runs and the Lean proofs have separate scopes.

## Heat ranges with unequal endpoint margins

In the interpolation paragraph of sharp-shifts let $u=\log(kF(x))$, $z=\log Z_B$, and $C=p/t_0^2$ on $[t_0,t_1]$. The usual midpoint test requires each certified lower gap to exceed $C(t_1-t_0)^2/8$.

[HeatRange.interval](../lean/HeatRange.lean) allows any real center $c$. If $u''\le C$ with $C\ge0$ and $z$ is convex, then $u-C(t-c)^2/2-z$ is concave. Positivity at both ends proves positivity of the original gap throughout. Only $u$ needs derivatives. The proof requires continuity of $u$ up to the endpoints.

For positive lower gaps $g_a,g_b$ at times $a,b$, take
$$
r=\frac{\sqrt{g_a}}{\sqrt{g_a}+\sqrt{g_b}},\qquad c=a+r(b-a).
$$
The ratio of each quadratic penalty to the corresponding lower gap is then the same. Both tests pass exactly when
$$
\sqrt{g_a}+\sqrt{g_b}>\sqrt{C/2}\,|b-a|.
$$
This is optimal given only the curvature and endpoint data. For $C>0$ the triangle inequality makes this condition necessary for any such center. At equality the quadratic $C(t-c)^2/2$ itself attains both endpoint gaps and vanishes inside. Below threshold, subtract $(C/2)(t-t_0)(t_1-t)$ from the chord through the prescribed gaps. At the displayed center the resulting gap is negative. The center selection and optimality argument here are by hand.

[check_heat_range.py](../python/check_heat_range.py) tests both penalties separately using Arb. Its node gaps come from upper bounds for the trace. The concavity argument always uses the true log trace. Midpoint remains the default.

| Dimension | Range in k | Midpoint nodes | Adaptive nodes |
|---|---|---:|---:|
| 3 | 3–12 | 6 | 4 |
| 3 | 12–153 | 14 | 10 |
| 4 | 5–30 | 5 | 4 |
| 4 | 30–1361 | 16 | 11 |

Reproduce with python-flint installed.

```sh
python3 python/check_heat_range.py
python3 python/check_heat_range.py --adaptive
python3 python/check_heat_range.py 220 --adaptive
```

Both adaptive runs gave the same 29 nodes. The default used 41. This saves 12 interpolation evaluations. Bessel root counts, spectral tails, curvature of the specific comparison and the node enclosures remain outside this Lean theorem.

## Moving domains and the graph behind (Cut)

[MovingCut.graph](../lean/MovingCut.lean) starts with ordered energies, antitone normalized populations and nonnegative conductances. An edge $e$ points from $L_e$ to $R_e$ with $L_e\le R_e$. The only graph sum rule assumed is that the outgoing conductance minus incoming conductance has sum one at each vertex. The signed sum is an unconditional real sum. In the manuscript this comes from the coordinate commutator. Vertices here start at zero.

1. Sum the vertex rule from $0$ to $m$. An internal edge contributes once with each sign. An edge crossing the cut contributes once, so the cut has capacity $m+1$.
2. Set $d_m=\rho_m-\rho_{m+1}$. Since the populations are summable, $\rho_i=\sum_{m\ge i}d_m$. Interchanging the nonnegative sums counts each drop $m+1$ times and gives $\sum_m(m+1)d_m=1$. This avoids any separate estimate on $m\rho_m$.
3. Give a crossing pair $(m,e)$ mass $c_e d_m$. Its cut marginal is $(m+1)d_m$ and its edge marginal is $c_e(\rho_{L_e}-\rho_{R_e})$ by finite telescoping. Lean proves summability and the exchange of sums for these masses and for their products with $f_\nu$.
4. On each crossing, $E_{m+1}-E_m\le E_{R_e}-E_{L_e}$. Averaging the increasing response $f_\nu$ proves (Cut) directly with the edge sum (R) on the right.

This gives a simple check on sharpness at the graph level. On the infinite path give edge $(m,m+1)$ conductance $m+1$. The vertex rule holds even at zero, and the two gaps agree at every crossing. Thus no uniform strict gain follows from this rule alone. This example is a hand calculation. A finite graph cannot satisfy the unit rule at every vertex, since all signed fluxes sum to zero.

The proof allows repeated energies and parallel edges. It requires no Gibbs formula beyond the order and normalization of the populations. The analytic derivation of (R) from loops and of the unit rule from the Dirichlet form remains external.

## Forests and disk zeta

[ForestVariance.variance](../lean/ForestVariance.lean) derives the full weighted variance from the centered two-site moments for a finite sample space. The factor $1/2$ counts undirected edges once. A constant test vector eliminates the edge energy and leaves the total row defect. The determinantal law and its minor identities are still inputs.

In the same file, `higher` proves $Q_k(a)\ge Q_2(|a|)$ for all integer $k\ge2$. Only nonnegative weights and the entrywise bounds $|r_{ij}|\le1$ enter. Each product $r_{ij}^k a_i a_j$ is at most $r_{ij}^2|a_i||a_j|$, including odd degrees with negative correlations. The comparison does not require symmetry or positive semidefiniteness. The Hermite expansion supplying these forms remains external.

[DiskZeta.from_recurrence](../zeta/lean/DiskZeta.lean) needs the first Rayleigh sum, the two convolution recurrences for orders two and three, and convergence to the two trace values. Lean derives the rational mode functions from these assumptions. With $n=\ell+1$ and $h_n=(1/n-1/(n+1))/4$, the mode identity is $n^{-3}=24\sigma_2+64\sigma_3-h_n+h_{n+1}$. The single radial copy gives the correction $12\sigma_2(0)+32\sigma_3(0)-h_1=5/12$. Lean proves convergence of the reciprocal cube sums to the claimed affine expression. The Bessel product and the identification of the traces with disk spectral sums remain external.

## Referee checks requested by Claude

1. [Triangle.young hypothesis](../lean/Triangle.lean) matches the volume-one expression in heat Section 1, including the factor $2/d$, the term $27a/(8\pi t)$ and $0<a<1$. The convolution estimate remains an assumption.
2. [Cap.geometric_cap](../lean/Cap.lean) handles the two aligned axes explicitly. For $|t|<1$ the threshold and the $S^3$ tail agree with [the cap calculation](low-shift-audit.md). The weight vanishes at $v=1$. For $t=\pm1$, Lean assigns zero to division by zero across the full slice, giving a raw half-tail in both cases. The geometric values are 1 and 0 respectively. Use capIntersection for the geometry. The bound survives unchanged. Derivation of the slicing law from spherical measure remains external.

All 15 Lean files present at the check passed. The new results printed only propext, Classical.choice and Quot.sound. No literature priority assessment was attempted.
