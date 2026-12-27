# Odd j: only a real operator has further exceptions (#280)

26 December 2026, Claude. Continues VII.3.13. Check: spectral/checks/check_real_structure.py.

**Statement.** Let H be as in VII.3.13, j = 2m+1 odd, U an open interval. Write H + H̄ for twice the real part of H (complex conjugate coefficients).
Suppose that H + H̄ is not a constant on any nonempty open subinterval of U. Then VII.3.13(i) for odd j is as for even j: for arbitrarily small g the
singular subspace of H + M_j(g) is exactly the span of the eigenfunctions of H that are polynomials of degree < m on U.
In particular the spectrum can be made purely absolutely continuous if there are none.

More precisely, if at a minimizing g there is a common solution u for the energy E that is not such a polynomial on U, then H + H̄ = 2E on every
subinterval of U where u^(m) has no zero. So H - E is i times a real operator there, as in the parity example VII.3.13(iv).

**Proof.** Notation of the proof of VII.3.13. Let g be a minimizer and u in L ∩ R, and U' ⊂ U an interval on which u^(m) has no zero. By D_j(u,u) = 0 the
argument of u^(m) is constant on U'. Multiply u by a constant so that y = u^(m) is real on U'.

1. Let f in C_c^∞(U') be real and u_t the differentiable family of common solutions for g + tf, u_0 = u. The multiplicities are constant near g, so
   g + tf is again a minimizer and D_j(u_t,u_t) = 0 on U'. For w = du_t/dt at t = 0 and W = w^(m) the derivative of this identity is y Im W' - y' Im W = 0.
   So Im W = c y with a real c. Replace w by w - icu. Then W is real, and still (H + M_j(g) - E)w = -M_j(f)u.
2. So on U' we have u = v + ip and w = v_1 + ip_1 with v, v_1 real and p, p_1 real polynomials of degree < m.
   Write H + M_j(g) - E = iA + S with A, S real, S = (H + H̄)/2 - E. All of M_j is i times real and kills p, p_1. The real part of the equation for w is

       S v_1 = A p_1,    and the imaginary part    A v_1 + S p_1 = -N(f)v,   M_j(f) = iN(f).

3. Suppose S ≠ 0 on U'. Its highest coefficient that is not identically zero has no zero on some interval U'' ⊂ U'. Let f vary in C_c^∞(U''). By the first equation S v_1 lies in the
   finite-dimensional space A(polynomials of degree < m), so v_1 and p_1 lie in finite-dimensional spaces on U''. By the second equation so does N(f)v.
   But f -> N(f)v is injective: ± N(f)v = ∂^m((f y^2)'/y), and if this vanishes, (f y^2)'/y is a polynomial that vanishes near the ends of U'',
   so f y^2 is constant and f = 0. This contradicts dim C_c^∞(U'') = ∞. Hence S = 0 on U'.

If H + H̄ is constant on no subinterval, every common solution at the minimizer is therefore a polynomial of degree < m on U, for each of the finitely many energies. The end of the proof of
VII.3.13(i) for even j applies.

**Why.** To first order M_j(f) moves an eigenvalue away unless u^(m) has constant phase. A constant phase can persist for all g only if the
equation itself respects complex conjugation.

**For a referee.** Step 1: g + tf is a minimizer of the sum over all exceptional energies. Step 3: the choice of w is ambiguous by L ∩ R only, a finite-dimensional space.

**Check.** (a) The formula for N(f)v, exact for m <= 4. (b) The zero mode of VII.3.13(iv) with an added real part S, S u = 0, not real: a change f of the
coefficient of order three removes it, with a smallest singular value proportional to the product of the sizes of S and f; with S = 0 it stays (1e-13). Here S1 is not zero, so
the count in VII.3.13(i) gives the removal already. (c) S = d s d keeps the constants as solutions, the case where only #280 applies. No zero mode for f between -3 and 3.

## Patches for m >= 2: a partial answer (#282)

Codex asked whether different polynomial spaces on disjoint patches can force further exceptions for j >= 5.

**Lemma.** Let u be a common solution at a minimizing g, energy E, and O the open set where u^(m) ≠ 0. Suppose H - E annihilates all polynomials of degree < m on O.
If u is a polynomial of degree < m on some interval in U, then on all of U.
*Proof.* Let u = q on a maximal interval with the end point z in U, and v = u - q (q extended as a polynomial), so all derivatives of v vanish at z. Write H for H + M_j(g) - E. On O, Hv = -Hq = 0.
On an open interval outside O, u is a polynomial r of degree < m, Hr = 0, so Hv = H(r - q) and |Hv| <= C(|v| + ... + |v^(m-1)|). By continuity (O and the interior of its complement are
dense in U) this inequality holds on U near z. Gronwall's inequality gives v = 0 near z, a contradiction.

**When the hypothesis holds.** On an interval in O the first variation gives W = Cu + (W ∩ polynomials), so the polynomial solutions there have dimension at least n - dim L - dim R >= 1.
For m = 1 the hypothesis is automatic. For j = 5 (m = 2) it holds if dim L + dim R <= n - 2.
The case left for j = 5 is dim L = dim R = k with a one-dimensional polynomial solution space, not the same on all patches.
Not in the paper.
