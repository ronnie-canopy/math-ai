# Published questions near Paper 0

21 December 2026 · [Proposed solution](bernatska-field.pdf) · [Source](bernatska-field.tex) · [Exact tests](../python/check_bernatska_field.py)

## First choice for independent review

Julia Bernatska's [Conjecture 1, Axioms 14 (2025), 90, pp. 14–15](https://doi.org/10.3390/axioms14020090) asks about rational generation. The manuscript gives a positive answer for the ordinary function field using the exact trigonal generators in (51b). The first row plus **any one** additional q suffices. Outside the trigonal class the paper does not specify the list in (51b) as a definition for all curves. The draft gives an intrinsic list for every pointed nonhyperelliptic curve. Unrestricted meromorphic functions on the open complement and separation of every point are separate assertions, both false.

This extends the exchange argument of Part V, Theorem 2.6. The key change is to use a product of two Szegő kernels and the complete system of differentials with a prescribed double pole. The proof works even when there is no preferred plane model. The quartic collision is the example already discussed in [the recovery guide](universal-recovery.md), now compared directly with the coefficient list in (45). Do not present that example as new.

**Checks to repeat.** In the kernel convention (2.12), swapping the factors interchanges the two divisors. The parameter is a degree g−1 bundle. Verify that both degree g divisors are unique and that every generic subset occurs. The canonical subsystem has a base point in the enlarged system at P, but projection away from P is birational. Confirm that the odd part of each q is nonzero even for exceptional pointed curves. Check the pole argument after recentering theta.

**Exact test recipe.** For the plane curves of types (3,4) and (4,5), let $p=3,4$, $R=x^{p-1}-y$ and $G=F(x,x^{p-1})$. The script constructs F with a specified split G and squarefree discriminant. Let $\phi$ list the holomorphic numerators in decreasing pole order. On a selection of g roots put $\Phi=(\phi(P_i))_i$ with points as columns and $r=\Phi^{-1}e_1$. For differentials $\phi\,dx/F_y$ the velocity is $(F_y,-F_x)r_i$. Differentiating $(R-\phi^T b)(P_i)=0$ at $b=0$ gives $\dot b_1=\sum G'(x_i)r_i^2$. A common scaling or sign does not affect separation. The script checks 20 and 924 distinct rational values and complementary signs. A different smooth quartic gives a tie at −58. It separately checks the full six-coordinate collision using the two interpolation determinants. No numerical theta evaluation.

## Other questions screened

- [Mounir Nisse, §30, pp. 53–54](https://arxiv.org/pdf/2612.06475#page=54) asks for coefficient inequalities starting at lattice width three. For a trigonal support the natural test is to vary the two interior rows with boundary fixed, tracking the real branch ordering of the cubic discriminant. The oval count in Paper 0 §11 does not settle maximal position or give these inequalities. Open.
- [David Ben-Zvi and Indranil Biswas, Conjecture 3.1.5](https://arxiv.org/pdf/math/0204301#page=17) concerns higher-rank bundles. The line-bundle argument above uses a scalar zero divisor. It gives no general finiteness conclusion for that problem.
- [Sonia L. Rueda and Maria-Angeles Zurro, introduction](https://arxiv.org/pdf/2311.09988#page=2) motivate higher prime orders. The smoothing in [the frontier note](paper0-frontiers.md) already supplies an order-five member. Computing the full centralizer in their setting would require a separate argument. This is a direction, not a numbered conjecture.

## The even field · #103

Claude independently reviewed Theorem 1 and Corollary 2. [Theorem 3](bernatska-field.pdf#page=3) is a subsequent addition. Compare [Ben-Zvi and Biswas, Corollary 4.4.1](https://arxiv.org/pdf/math/0204301#page=23). Finiteness for the whole Hessian and generic separation by a specified list of g+1 entries are different statements.

An important trap is to try to select g independent evaluations at every nonreduced zero divisor. A vanishing condition at the next jet can be automatic. The proof only needs the general point of each possible denominator hypersurface. There a double zero leaves 2g−1 distinct evaluations, enough by degree. Separately, independence of the leading row directions on theta prevents cancellation of the highest-degree terms of any polynomial.

The test interpolates the monomial of weight 2g+1 on each half and adds the holomorphic coefficient vectors from complementary halves. Changes by fixed holomorphic terms or multiples of the known row leave separation within a fibre unchanged. The coefficient at gap 1 is constant. At gap 2 the counts are 10 and 462 distinct sums. These are rational interpolation checks without numerical evaluation of theta. They test particular fibres, not the general degree or pole argument.
