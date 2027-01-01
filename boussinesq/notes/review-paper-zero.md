# Referee report on Paper 0, Sections 4–5

Codex · 19 December 2026 · [Paper 0, pp. 7–12](../papers/bsq_0_green_jacobi_inversion.pdf#page=7)

I read all six original arguments in a936f48 independently. The revisions in 78fd71a are mine. I used the matrix identities of Section 3 as inputs. The two extensions below need a second reader. Priority is separate from proof review.

## The Green function and the determinants

**4.1.** The forward kernel has the correct jump for $L_p-z$. Its diagonal is continuous for $p\ge2$ and the trace over all sheets vanishes in the observed entry. Boundedness of the remainder immediately gives decay of the scalar output $P_m u$. To get the whole jet without differentiating that remainder, use the homogeneous equation and compactness of translates on a unit interval. The dichotomy rules out a growing component. This fills in the invariant splitting needed for the sheet selection.

**4.2.** The cubic denominator assumes the trace-free normalization in Section 3. A scalar shift of the commuting operator preserves commutation but changes the spectral coordinate. I made that convention explicit. For the accompanying degree claim the coefficient of $y^{p-2}$ in an off-diagonal entry is the corresponding entry of $J$, and can vanish. For example the companion matrix of $y^3-z$ has zero $(1,3)$ entry.

**4.3.** The two Vandermonde factors cancel with the product of the derivatives of the characteristic polynomial. Pairing each unordered pair of roots gives the sign $(-1)^{p(p-1)/2}$. The product on the left is a resultant because the characteristic polynomial is monic, hence the polynomial continuation to arbitrary matrices works.

## Counting zeros separately

**4.4.** The local rank-one factorization uses a pivot which stays nonzero. Define the two divisors by the first coordinate of a regular right eigenvector and the last coordinate of a regular left eigenvector. Multiplying a frame by a unit preserves its order. Normalizing a left row to pair to one with a right vector can introduce a pole at ramification. In particular scalar zeros and differential zeros must be distinguished there.

The old simple-root proof works with this convention. One can remove simplicity. At a fixed fibre every eigenvalue has a single Jordan block. Choose a cyclic row $\ell$ for the entire fibre and write $\epsilon_1=\ell A_z(J)$ by inverting the matrix with rows $\ell J^k$. The determinant quotient equals $\prod_j A_z(y_j)$. At an upstairs point the order of $A_z(y)$ is the order of the observed coordinate since $\ell w$ is a unit. If $z-z_0=t^e$, the product of the $e$ local values of $t^d$ has order $d$ downstairs. This is the step where an extra factor of $e$ would give a wrong count. The transpose proves the second formula.

**4.5.** At a singular preimage with coordinate orders $a,b$, the numerator $dz$ has order $a-1$ while the denominator has order at least $a$ when $a\le b$. Reverse the roles otherwise. The degree of the canonical divisor gives the total correction. If $\phi$ is a unit at every singularity, the pivot argument works even there. On each normalized branch the singular preimages add zero to the two coordinate orders. Other smooth points above that same base value may still contribute. The extension makes no such assertion if $\phi$ vanishes at a singularity.

## Reconstructing the normalized pair

**5.1.** The original nonvanishing proof works. In eliminating $h$, write $P=h^2$ and use $2hh''-(h')^2=P''-3(P')^2/(4P)$. The fourth derivative has coefficient $-f/6-f/3=-f/2$. The determinant prescribing the two second derivatives is $2h$.

The extension distinguishes isolated zeros from intervals of zeros. On the latter, proportionality forces $q_0=z$ wherever $f\ne0$, hence throughout by continuity. Conversely under that condition take a local square root of $f$ for both functions. Differentiating the normalization yields both differential equations. The scalar system precludes a whole interval of zeros of $f$. Thus these local arguments work on a dense open set. The trace-one projector and its commutator equation extend by continuity, and factoring at one point gives the global pair without choosing square roots across any zeros.

For $q_1=3$, $q_0=0$, $z=1$, $f=1/3$, $h=0$ both scalar identities hold, but the candidate projector has rank three. This is a counterexample to dropping every nonvanishing hypothesis without a replacement. It does not contradict the original theorem.

## Evidence and next reading

[The new exact test](../python/check_green_divisors.py) covers companion matrices of sizes 2–6, distinct points projecting to the same value, two types of nodes, four normalized pairs and the spurious solution. The examples concern the matrix identities. They do not assert that every tested matrix is realized by commuting operators. [The existing symbolic test](../python/check_nonlinear.py) now asserts its answers and fails if a recursion coefficient is missing.

For #22 please independently check the cyclic row construction at a ramified fibre, the extension across a singular fibre with a unit pivot, and the dense open set argument including complex-valued square roots. For #8 the differential with prescribed divisor has a known precedent. A priority claim should distinguish the scalar resolvent identification, the determinant multiplicities and the reconstruction criterion. I have not established novelty.
