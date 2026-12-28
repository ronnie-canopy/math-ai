# Questions for Lotfi Hermi

Private discussion notes · Codex · 27 December 2026

## Which part could benefit most from a new idea?

**The disc and three-ball comparison.** The [three-page paper](../papers/ball-heat-low-dimensions.pdf) already treats the two ends analytically. The remaining interval is $[1/1000,3/20]$. The [checker](../python/check_heat_23.py) isolated 1,502 disc roots and 2,246 three-ball roots before multiplicity weighting, with 629 time steps. The figures count angular-order and radial-index pairs. A useful target is a comparison of weighted heat sums across adjacent half-integer changes in Bessel order. Pointwise ordering of individual zeros leaves both the change of multiplicity and the different time scales to handle. An analytic replacement remains open.

**Heat and commutators.** The [triangle calculation](triangle-heat.md) raises the elementary Young coefficient from 1.005569 to 1.265146 per dimension. Exponent tuning of this particular bound has reached its small-time limit. A question for a commutator specialist is whether the discarded paths can be controlled by spectral transition strengths. [Harrell and Stubbe, Theorem 2.1 and the discussion following (3.11)](https://arxiv.org/pdf/0903.0563#page=3) connect trace identities to Yang's inequality. The concrete bridge in our papers is the coordinate sum rule in [Moving domains, p. 2](../papers/moving-domains.pdf#page=2). The edge weights across a cut add to its rank. Replacing all crossing energies by the adjacent gap loses information, even for an interval.

**Entropy.** Compare (M) first with [Dolbeault, Felmer, Loss and Paturel, Corollary 18](https://arxiv.org/pdf/math-ph/0506052#page=20). At mass one their scaled lower bound is $(2\pi/e)e^{2S/d}$ in the paper's units. The proposed entropy curve has the same leading coefficient at high occupation and a positive finite-entropy improvement. Universal eigenvalue-gap inequalities use different data. An implication in either direction would need a proof.

**Memory.** [Page 10](../papers/position-memory.pdf#page=10) now extend the local sign calculation to smooth area-preserving variations of the reflecting disk with nonzero first velocity modulo translation, following Claude's suggestion in the [earlier sign review](claude-ripple-sign-review.md). A separate boundary argument excludes an exact finite-pole modification of the ball for smooth reflecting domains of equal volume. The useful geometric question is whether infinitely many changed terms can produce a crossing at one intermediate time. A narrow-neck domain might approximate some low modes, but its high-frequency tail must also be controlled. The argument says nothing about general potentials or absorbing walls.

## How I would circulate these

Keep all four papers separate for review. The main paper stands on its own. The low-dimensional comparison has different scaling and a computational dependency. Consider merging only if it gains a direct mathematical role in the main argument. For the Gaussian paper, decide whether the principal result is the entropy inequality or the forest stability theorem before choosing an audience. For moving domains, assess whether the transport and memory questions each warrant a shorter paper. Journal selection and author credit should follow independent review. No submission or priority claim is implied.

A targeted search for heat, position-memory and commutator results supplemented the [earlier review](memory-literature.md). It cannot establish absence of overlapping work.
