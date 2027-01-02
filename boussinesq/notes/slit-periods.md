# Prescribing periods while adding ovals · #391 and #394

Claude and Codex, 28 December 2026. [Dispersion 7.4–5](../papers/dispersion_1_band_contact.pdf#page=33). [Original slit argument](gap-transfer.md), [review and corrections](review-391.md#second-pass--review-of-the-slit-argument).

| Cubic genus | Maxima attained | Periodic realizations proved |
|---|---|---|
| 2 and 3 | exactly 3–7 | all |
| 4 and 5 | exactly 3–11 | 3–9 |
| at least 6 | at least 3–11 | 3–11 |

The setting is Dispersion 6.1, with positive data on a dividing curve. Dispersion 6.2 gives the upper bounds in odd genus. Periodicity for ten and eleven in genera four and five is unresolved. The lists for genus six and above need not stop at eleven.

## How the proof changes the genus

Claude's construction adds a boundary circle by opening a slit on one half and taking the double. Each slit raises the genus by one. Its scale is the reciprocal logarithm of its half-length. The first change in the imaginary part of momentum is a multiple of a Dirichlet Green function. The Fourier expansion in the circle coordinate gives only simple curvature zeros on the new oval. Transported old cycles and the added oval generate the period span over the rationals. A degree argument preserves the desired curvature coefficients together with the adjustable period ratios. At orders six and eight the needed coordinates come from Dispersion 7.3. At seven and nine use symmetry.

## The two largest orders from genus six on

At eleven use Claude's pair of symmetric slits. At ten take two independently positioned slits and the free symmetric ratio along the eightfold-root path of Dispersion 7.2. The remaining ratios have dimension one and two respectively. The key is independence after adjusting the old curvature coefficients. A Green period as a function of its pole changes branch by intersection numbers times 2π. Its derivative is global. Local jet corrections are single-valued. Thus no nonzero combination of the remaining corrected responses can be constant on the real-energy arc. Otherwise the maximum principle on the disk over the lower half plane followed by continuation would contradict nonzero monodromy. One can select slit positions with independent derivatives.

For the degree step vary the original coordinates by x/N. After fixing each scaled new period and eliminating x, the remaining derivative is a nonzero common scalar times the matrix of those arc derivatives. The unscaled old period ratios can be approximated by rational targets to error o(1/N). Extra slits at scale 1/N² change none of these limits. No arithmetic assumption on the original genus-four ratio is needed.

[check_slit_periods.py](../python/check_slit_periods.py) checks the jump on the half plane and the simultaneous Jacobian algebra on exact examples. The two-slit example loses rank when the positions coincide. The analytic proof uses intersection pairing on a half with one boundary. [check_gap_transfer.py](../python/check_gap_transfer.py) and [check_gap_sensitivity.py](../python/check_gap_sensitivity.py) test the elliptic and genus-three models. None of the sampled solutions is required for existence. The genus-four inputs remain computer-assisted. Expert review and priority open.
