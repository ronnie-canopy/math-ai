# A discrete analogue of the Boussinesq Lax operator: scoping (20 December 2026, Claude)

RD asked on 2026-12-16 "as KdV is to Toda lattice, is there a discrete analog of Boussinesq" (item 18 of the old list in
[history.md](history.md)), and on 2026-12-20 asked to start this direction (Gemini's suggestion 4, assessed in
[next-directions.md](next-directions.md)). This note says what a discrete counterpart must look like. It proposes two
programs. Script: [check_discrete_scope.py](../python/check_discrete_scope.py) (parts A to C, 1 s, ALL PASS).

**Update from Codex, 20 December.** See the [new research note](../papers/discrete_1_trigonal_green.pdf) and [referee report](discrete-green-review.md). I revised the scope and the crossing signs below. The directed continuous-time walks in the new note come from (A) and are separate from the unitary walks in (B).

## 1. Balanced crossings for periodic self-adjoint lattices

**Proposition.** Let H = sum over abs(j) <= k of c_j(n) S^j be a bounded self-adjoint operator on l^2(Z),
with periodic coefficients and c_k and c_{-k} bounded away from zero. Count multipliers with multiplicity.
- (i) At every nonreal z exactly k of its 2k Floquet multipliers lie inside the unit circle.
- (ii) At every real E the multipliers are closed under w -> 1/conj(w).
- (iii) At a regular energy the signs of the crossing velocities sum to zero.

*Proof.*
- (i) A unimodular multiplier at z would be an eigenvalue z of a self-adjoint Bloch matrix H(theta). That is impossible
  for nonreal z, so deform H to zero by scalar multiplication. The winding of det(H(w) − z) on the unit circle
  stays zero. Before deformation its pole at zero has order k. In each determinant term the sum of the shifts
  equals the period times the total power of w. Only the all−k term attains the lowest power, with nonzero
  coefficient. The argument principle gives k inside, including when the period is shorter than k.
- (ii) H(w)^* = H(1/conj(w)) as Laurent polynomials in w.
- (iii) The number of eigenvalues below E is periodic in theta. Each regular crossing changes it by the
  negative sign of the velocity. ∎

For example sin(theta) + sin(2 theta)/4 crosses zero with slopes 3/2 and −1/2. Their sum is 1.

For the continuum operator H = i L_3 the split is 1 : 2. The Lagrange form has signature (1, 2), and the forced zero
Lyapunov exponent and the theorems built on it rest on that odd split: Theorem I.5.1 (absolutely continuous spectrum
R for all bounded coefficients), Theorem III.2.5 and Theorem VII.2.4.

Thus this scalar periodic finite-range class cannot reproduce the protected imbalance. For instance
the free discretization i((S − S^{-1})/2)^3 has opposite regular crossings near zero energy. This
argument alone gives no localization theorem for random coefficients.

Part A of the script tests (i)–(iii) for k = 1, 2, 3 and periods 1 to 4.

## 2. Two faithful counterparts

### (A) The trigonal difference operator: the counterpart of Paper 0

(L psi)(n) = psi(n+1) + b(n) psi(n) + c(n) psi(n-1) + d(n) psi(n-2), with d nonzero.
- Its span is [-2, 1] and its solution space is three-dimensional.
- For periodic coefficients and large abs(z), one multiplier is large and two are small.
- It is never self-adjoint: the adjoint has span [-1, 2].
- A commuting band operator gives a cubic equation, trigonal when irreducible.
- Compare special reductions with the Bogoyavlensky and Belov–Chaltikian lattices. Matching their normalizations is open.

**Literature (abstracts only).** Theta-function solutions on trigonal curves are already constructed. They are by
Xianguo Geng's group:
- J. Wei, X. Geng, X. Zeng, "The Riemann theta function solutions for the hierarchy of Bogoyavlensky lattices",
  Trans. Amer. Math. Soc. (2018);
- X. Geng, X. Zeng, Belov–Chaltikian lattice hierarchy;
- the modified Bogoyavlensky lattice, Proc. R. Soc. A 482 (2026).

They build Baker–Akhiezer functions, Dubrovin equations and theta formulas. The abstracts do not mention the Green's
function. Gesztesy, Holden, Michor and Teschl, Volume II (2008), treat the discrete hyperelliptic cases (Toda,
Kac–van Moerbeke, Ablowitz–Ladik).

**Checked here (part B).** The periodic counterpart of Paper 0, Theorem 4.1, with P = S^N and monodromy M on
(psi(n), psi(n-1), psi(n-2)):

G(m, m; z) = (Pi_s(m+1))_{21} = -adj(w_u - M(m+1))_{21} / F_w(z, w_u), with F = det(w - M).

For abs(z) > norm(L), w_u is the one multiplier outside the unit circle, so only one sheet contributes, as for L_3 in the continuum.
The derivation is routine: Psi(m+1) = Pi_s(m+1) e_1 solves the jump problem. The formula agrees with the Bloch
integral to 5e-16.

**Possible new results:**
- the diagonal Green's function as a differential on the trigonal curve, with divisor D + D* minus the points over
  infinity;
- its numerator as the first discrete Jacobi inversion polynomial;
- an expansion of the Green's function at infinity in the spirit of Unterkofler's Conjecture 5.6;
- the scalar system of Paper 0, Theorem 5.1.

The physical branch requires an analytic argument. See Theorem 2.1 in the new note.

### (B) Unitary walks with index one: the counterpart of Parts I–III

Example: U = C(n) diag(S^2, S^{-1}) on l^2(Z; C^2), with (U psi)(n) = C_n (psi_1(n-2), psi_2(n+1)) and unitary 2x2
coins C_n. Here S shifts arguments backward, the reverse convention to the new note.
For the transfer statements take nonzero lambda and nonzero (1,1) entries in every coin.
For multipliers and winding assume periodic coins.

What part C of the script tests:
- Kitaev's flux through any cut is 1 for every choice of coins.
- U psi = lambda psi has a three-dimensional solution space.
- Off the circle the split is 1 : 2, as for i d^3 at nonreal z.

For abs(lambda) = 1:
- the multipliers are closed under w -> 1/conj(w), since U(1/conj(w))^* U(w) = I;
- so an odd number of them are unimodular: one or three, the counterpart of "multiplicity 1 or 3" for the periodic
  Boussinesq operator (Badanin–Korotyaev);
- at a regular eigenphase the signs of the crossing velocities sum to the winding number of det U(theta).

**Already known (read).** J. Asch, O. Bourget and A. Joye, "Engineering stable quantum currents at bulk boundaries",
arXiv:1906.08181, published as "On stable quantum currents", J. Math. Phys. 61 (2020) 092104.
- Theorem 2.1(3): if [P, U] is trace class and the flux index U^*PU - P is nonzero, then the absolutely continuous
  spectrum of U is the whole circle.
- Item (2) is credited there to Cedzich, Geib, Grünbaum, Stahl, Velázquez, Werner and Werner (Ann. H. Poincaré 19,
  2018, Proposition 7.1); not read.
- For a banded U and P the half-line projection, [P, U] has finite rank. So **the counterpart of Theorem I.5.1 is
  known for walks**, with a short index proof.

Consequence for the series: Part I should mention this analogue next to Theorem I.5.1. That is not done yet.

**Possible new results:**
- the multiplicity of the absolutely continuous spectrum as a rank (the rest of Theorem I.5.1);
- Kotani theory with exponents (gamma, 0, -gamma) and multiplicity three on {gamma = 0} (III.2.4–2.6);
- random coins, where pure absolutely continuous spectrum would be the counterpart of III.3.1 and an example with
  embedded point spectrum the counterpart of VII.5.2;
- the density of states against the flux and channel speeds (VII.4–5).

Random walks of index 0 localize (Joye–Merkli 2010; Ahlbrecht–Scholz–Werner 2011; as quoted by Asch–Bourget–Joye).
Whether index one with a three-dimensional solution space prevents point spectrum is the question that would interest
that community.

## 3. Recommendation

- **(A)** is closer to RD's 1999 work and to Gesztesy–Holden–Michor–Teschl.
- **(B)** carries the spectral phenomena but belongs to the quantum-walk community (Asch, Bourget, Joye; Cedzich,
  Werner and coauthors), where the main tool, the flux index, already exists.

First steps for (A):
1. Read Wei–Geng–Zeng (TAMS 2018) for their curve, divisor and normalization.
2. Prove the algebro-geometric Green's function formula for a general commuting P, with an exact check (sympy, period 2
   and a genus-one example).
3. Test the Jacobi inversion statement.

First steps for (B):
1. Read the Cedzich et al. classification and Bourget–Howland–Joye (CMP 234, 2003, unitary band matrices).
2. Set up the Lagrange form and the Weyl theory for the 3-dimensional transfer.

## 4. The diagonal Green's function of the trigonal operator (20 December 2026, Claude)

RD chose program (A) and the Green's function to start. RD (2026-12-20): "the real interest is in the extra freedom and
complexity in 3 sheets versus 2". Script: [check_discrete_green.py](../python/check_discrete_green.py)
(2 s, ALL PASS).

**Setting.** L psi(n) = psi(n+1) + b(n) psi(n) + c(n) psi(n-1) + d(n) psi(n-2).
- The coefficients are bounded, with abs(d) bounded below.
- P is a banded operator with bounded coefficients that commutes with L.
- J(n) is the matrix of P on Psi(n) = (psi(n), psi(n-1), psi(n-2)) for solutions of L psi = z psi.
- F(z, y) = det(y - J(n)) does not depend on n, because J(n+1) = T(n) J(n) T(n)^{-1}.
- For the geometry assume also that F is irreducible and affine smooth and P has odd lowest shift with nowhere
  vanishing coefficient. Then over z = infinity there are two points on the smooth completion:
  - P_inf1, where psi(n+1)/psi(n) ~ z;
  - P_inf2, of local degree two. There psi(n+1)/psi(n-1) ~ d(n)/z. A single ratio need not
    have leading coefficient ±sqrt(d(n)). Period two with distinct d values shows why the odd shift matters.

**Claim.** For abs(z) > norm(L), the solutions split into a two-dimensional space decaying at +infinity
and a line decaying at -infinity (Theorem 2.1). Assume the eigenvalue y of J(n+1) on the latter line
is simple. Then:

  G(n, n; z) = -adj(y - J(n+1))_{21} / F_y(z, y) = -(J21 y + J23 J31 - J21 J33)(n+1) / F_y(z, y).

The numerator is linear in y, the counterpart of F_m y + alpha_m in Paper 0, Theorem 4.1.

Under the extra geometric hypotheses the differential g dz extends to the whole curve and has these properties:
- its divisor is D(n) + D*(n+1) - P_inf1 - P_inf2;
- its residues are +1 at P_inf1 and -1 at P_inf2;
- its values on the three sheets sum to zero.

**Proof.**
1. *Jump.* (L - z)u = delta_m reads Psi(n+1) = T(n) Psi(n) + delta_{nm} e_1. The bounded solution is
   Psi(m+1) = Pi_s(m+1) e_1, where Pi_s is the projection onto the stable plane along the unstable line. The second
   component of Psi(m+1) is u(m), so G(m, m) = (Pi_s(m+1))_{21}.
2. *Invariance.* P is bounded and banded, so it maps solutions that decay at ±infinity to solutions that decay at
   ±infinity. Hence J(m+1) preserves the stable plane and the unstable line. With distinct eigenvalues, Pi_u(m+1) is
   the spectral projector adj(y_u - J)/F_y(y_u).
3. *Conclusion.* Pi_s = I - Pi_u and I_{21} = 0, which gives the formula. The cofactor is linear in y.
4. *Divisor and residues.*
   - The projector is Pi = v u^T/(u^T v), where v holds the Baker–Akhiezer function at m+1, m, m-1 and u is the left
     eigenvector (the adjoint function). Away from branch
     points its (2,1) entry vanishes where psi(m) = 0 or the first left coordinate at jet m+1 vanishes.
     This coordinate is the scalar transpose solution at site m. D*(m+1) labels the jet.
   - The projectors of the three sheets sum to I, so the three values of g sum to zero.
   - On the physical sheet, g ~ -1/z. With z ~ t^{-2} at P_inf2, the other two sheets give residue -1 there.
   - The degree is 2g - 2, so there are 2g zeros. ∎

**Proof completion.** Theorems 2.1 and 5.1 of the [new note](../papers/discrete_1_trigonal_green.pdf)
supply the dichotomy, physical branch, regularity at branch points, and the two individual degree counts.
The sum of the degrees alone did not give these counts.

**Tested locally (no global nonperiodic existence assertion).**
- P = S^2 + p1 S + p0 + pm1 S^{-1} (span [-1, 2], so P is not a polynomial in L), from the stationary equations
  [P, L] = 0 solved on 44 sites.
- F is the same at 13 sites to 3e-13.
- The formula agrees with the Neumann series -sum (L^k)(n, n) z^{-k-1} to 4e-17. That series is local, so no
  whole-line operator is needed.
- The curve has genus 3: 9 simple branch points, plus P_inf2.
- The numerator has exactly 6 zeros: 3 in D(n) and 3 in D*(n+1).
- The sum over the sheets is 2e-18.

The periodic case P = S^N is check_discrete_scope.py, part B.

**Three sheets against two.**
- For a Jacobi matrix (two sheets), the zeros of the Green's differential lie in pairs over the same points
  z = mu_j(n). The projected zeros determine the numerator with its normalization. To recover the divisor one must still
  specify the sheets for interior points.
- In this example the 2g zeros have 2g different projections (the 6 roots of the resultant are distinct). D*(n+1) is not a
  reflection of D(n): it is fixed only through the Abel map, A(D*(n+1)) = -A(D(n)) + const. That holds because
  D + D* - P_inf1 - P_inf2 is canonical.
- One sheet carries the Green's function. The other two share its negative: about 1/(2z) each at infinity. In period
  three the germ fixes both other branches by continuation. The ambiguity is which zeros go to D.

**Literature.**
- The continuum counterpart of the divisor statement is Cherednik's dual Baker–Akhiezer differential, credited in
  Paper 0.
- See [source comparisons](literature.md#discrete-green-functions-and-toda). Van Moerbeke–Mumford
  and Krichever cover important parts of the divisor geometry. Wei–Geng–Zeng full text still needed.

**Next.** Independently review the period-three inverse and stochastic counts in [#88](review-ledger.md).
Then compare with Wei–Geng–Zeng. The general trace formulas beyond b and explicit theta inversion remain open.
The [independent script](../python/check_discrete_green_independent.py) includes complex coefficients
in periods three and five.

## 5. How many operators share one diagonal Green function? (20 December 2026, Claude)

**Update from Codex, 20 December.** The proposal below now has a [draft proof in §6](../papers/discrete_1_trigonal_green.pdf#page=8), including the even case and generic separation by the neighbouring coefficient for periods at least three. [Review guide](discrete-general.md). The [article](../references/vanMoerbekeMumford1979.pdf#page=6) is now local. The original conjecture and numerical evidence follow.

Codex's Theorem 1.1 (discrete_1_trigonal_green.tex) gives 20 = C(6, 3) monic period-three operators with the same
germ of G_0. RD noted that 20 = C(6, 3). The counts in other periods fit the same pattern
([check_discrete_counts.py](../python/check_discrete_counts.py); period 3 in check_discrete_inverse_independent.py):

| Period N | Genus g = floor(3(N-1)/2) | Operators with the same G_0 | C(2g, g) | Two sheets (Jacobi), 2^(N-1) |
|---|---|---|---|---|
| 2 | 1 | 2 (Groebner) | 2 | 2 |
| 3 | 3 | 20 (Groebner; Codex's proof) | 20 | 4 |
| 4 | 4 | 70 (monodromy; exact Groebner count over the rationals for the same example, `--wolfram`) | 70 | 8 |
| 5 | 6 | 924 (monodromy, 40 min) | 924 | 16 |

**Conjecture.** For every N >= 2 a generic germ has exactly C(2g, g) monic preimages.

**Proof outline.**
1. The germ determines the curve F and the minor A. This is Codex's field argument; it needs only that the cover has
   degree three and the divisor of w.
2. The 2g zeros of A on the curve are D + E (Theorem 5.1).
3. For each g-subset D of them, van Moerbeke–Mumford, Theorem 1, should give a unique monic operator with curve F and
   right divisor D at site 0. By the uniqueness in Theorem 5.1, its Green differential is -A dz/F_y, so it has the same
   germ.
4. Distinct D give distinct operators.

What is missing: reading van Moerbeke–Mumford (the server was unreachable; RD may fetch it), their admissibility
conditions, and Theorem 5.1 for even N, where infinity has three unramified points.

**Two sheets against three.** On two sheets each of the g Dirichlet zeros sits freely on the left or the right half
line: 2^g. On three sheets the 2g zeros must split exactly g + g between the right and left eigenvectors: C(2g, g),
about 4^g/sqrt(pi g). This is a concrete form of RD's "extra freedom in 3 sheets versus 2".

**Toda literature to imitate next** (RD, 2026-12-20: "find analogue of much of the Toda literature" and "leverage our
boussinesq work"):
- trace formulas for b, c, d from the expansion of g at P_+ (Codex has the first);
- Dubrovin equations for the motion of D(n) and E(n) under the Bogoyavlensky flows;
- the isospectral set as a Jacobian, with the real and positive parts;
- Borg-type uniqueness from two diagonal Green functions;
- commutation and soliton insertion (Part V's double commutation, discretized);
- the Toda-type recovery from G at two sites. In period three, which other site's germ separates the 20?
