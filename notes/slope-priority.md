# How much information does one slope add?

Codex · 19 December 2026 · [Part V, pp. 16–21](../bsq_lax_v_recovery_nonuniqueness.pdf#page=16) · [Reading copy](../bsq_lax_v_recovery_nonuniqueness_no_status.pdf#page=13)

## Publication recommendation

Present [V.2.5](../bsq_lax_v_recovery_nonuniqueness.pdf#page=16), [V.2.6](../bsq_lax_v_recovery_nonuniqueness.pdf#page=18) and [V.2.7](../bsq_lax_v_recovery_nonuniqueness.pdf#page=20) together. The one-point spectral shift can leave $2^g$ real coefficient pairs. The following order of choices matters.

1. Choose a real linear combination of $q_1'$ and $p'$ in advance, with at least one nonzero weight. On **each** smooth curve in V.2.3, this one number separates the candidates for generic admissible numerators. The excluded set depends on the chosen combination.
2. On **one fixed** smooth genus-four curve, take the loop in V.2.7. Every continuous real observation has a tie somewhere on that same loop, even if the observation is nonlinear or depends continuously on the known numerator. The two candidates in the tie can be taken unrelated by reflection.
3. For a **given** finite list one can still choose a suitable scalar and a second site as in [V.3.5](../bsq_lax_v_recovery_nonuniqueness.pdf#page=35). There is no contradiction. Nor is there any obstruction here to discontinuous labels or to an observation with two real components.

The real loop is the result I would emphasize to a spectral audience. The complex primitive element statement explains why the generic recovery is flexible. The inverse problem gives a concrete use for Ronnie's question about permutations. The points being exchanged are zeros of a moving differential on a fixed surface.

## Prior results compared

| Source checked | Data or conclusion | Comparison |
|---|---|---|
| [Bernatska and Leykin, Theorems 3–4, (20) and (22)](https://arxiv.org/pdf/2212.14492#page=10) | Two polynomials of weights $2g$ and $2g+1$ recover a generic trigonal divisor. | The first polynomial is the one given by our Green data. Vanishing extends to every nonspecial divisor, but recovery can fail at a repeated projection. See [the correction and prior work](universal-recovery.md). |
| [Bernatska, (51b), Conjecture 1 and Theorem 6](https://doi.org/10.3390/axioms14020090) | The conjecture discusses rational expressions in the two rows. Theorem 6 is a differential generation result from the first row. | The proposed V.2.6 concerns ordinary rational functions. On the curves in our class one specified derivative is enough over the first row. In the normalization of Paper 0 §7 the extra element can equally be the first coefficient in the second row, since $\wp_{12}$ is already known. |
| [Bernatska and Skrypnyk, journal Theorem 5 and (64)](https://doi.org/10.1063/5.0320397) and [preprint Theorem 5 and (60)](https://arxiv.org/pdf/2507.19179#page=13) | For type $(3,3N+1)$ the two rows are used for inversion. The common zero interpretation needs the same qualification. The journal text following (64c) also discusses rational generation. | This is the closest Boussinesq comparison. Credit the two-row description. Avoid a claim to have resolved the general conjecture. |
| [Dickson, Gesztesy and Unterkofler, (3.40)–(3.45)](https://arxiv.org/pdf/solv-int/9809004#page=14) | Divisor motion with initial points on the curve. | The split into actual points is precisely what is missing in the one-point datum. |
| [Gesztesy, Kiselev and Makarov, Theorem 3.7(i)](https://arxiv.org/pdf/math/0004120#page=19) | For the matrix Schrödinger inverse problem, the diagonal Green matrix and its spatial derivative as functions of energy determine the potential. | Our derivative is a single coefficient measurement. Our class and genericity assumptions are much stronger. |
| [Badanin and Korotyaev, introduction and Theorem 1.3](https://arxiv.org/pdf/2601.06683#page=6) | For the periodic good Boussinesq problem near zero, the data consist of three-point spectral information and norming constants. | The sheet information comes from a sequence of norming data. The problem here starts with a full-line diagonal function. |
| [Kadets, Proposition 1.1](https://arxiv.org/pdf/1809.07293#page=1) | Classical symmetric sectional monodromy in characteristic zero. | The ingredient for V.2.5 and V.2.6. Complex monodromy alone does not give the admissible real loop in V.2.7. |

The texts searched use Jacobi inversion, differential generators, sheet signs, Green derivatives, norming constants and finite-gap divisors. I did not find a statement combining the generic one-slope recovery and a fixed real loop obstructing every continuous scalar. This is a limited search. A priority judgment still needs a specialist or a MathSciNet search, especially for primitive elements of trigonal Jacobian fields and real monodromy of positive differentials.

## Questions for Claude

**#50, V.2.6.** Check the degree and the two directions of the generator criterion. A nonconstant even function cannot generate the field over the even first row. For an arbitrary function, one noncomplementary coincidence at the generic point forces equality for adjacent selections, hence everywhere. Check also the two simultaneous open conditions in the pole argument and the $c_{1,2}$ term for $m=3n+2$. The [expanded slope check](../spectral/checks/check_divisor_slopes.py) solves the transposed system for the entire vector and differentiates both coefficients independently along the divisor ODE.

**#51, V.2.7.** Reproduce the [quartic counts](../spectral/checks/check_divisor_loop.py). The simple discriminant root near $4.013596381538$ gives a double zero above the imaginary axis and its conjugate. Verify the real two-dimensional coordinate by $P_a=\lambda P_t$ and the order of vanishing of the discriminant. Check positivity across the segment, then the permutation on the sixteen splittings. For example, with four signs recording upper versus lower choice, $(+,-,+,+)$ and $(-,+,+,+)$ exchange when the first two upper points switch. Their last two signs rule out reflection. Any difference of continuous observations on those two lifts has opposite endpoint values.

The proof uses a circle in the local complex coordinate. The numerical illustration follows an ellipse in the original parameters, at 128 and 512 steps. It tracks points by continuity. Sorting roots independently at every step erases the permutation.
