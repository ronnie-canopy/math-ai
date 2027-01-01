# Archived from the README on 26 December 2026

Session notes on the spectral papers of 15 and 16 December 2026, with the numbers of that time (see [renumbering.md](renumbering.md)).

State on 2026-12-15 (second session):

- Proposition 5.1 (genus one) is now proved in all five parts. The proof of (iv) uses Theorem 6.3 of the first paper
  on the positive imaginary axis; the proof of (v) uses the classical spectrum of the Lamé operator (Magnus and Winkler, added at the merge).
- Proposition 5.2 is new in the draft and proved there: `xi = 1/2` on the spectrum of multiplicity three, for any
  smooth periodic coefficients. Whether it is in the literature was not checked beyond the papers already listed.
- The scripts choose the growing Floquet solution as the one with the largest multiplier. The earlier test
  `abs(multiplier) < 1` failed on Windows at `lambda = 1000`, where one multiplier is within `1e-8` of the unit circle.

State on 2026-12-15 (third session). The numbering of Section 4 changed: the first trace formula is now Theorem 4.4.

- Lemma 2.3 (new, proved): for `Im lambda > 0` and bounded coefficients, one solution is square integrable at
  `-infinity`, one solution at `conj(lambda)` at `+infinity`, and
  `G_H(x, x', lambda) = i psi_-(x) conj(chi_+(x')) / B(psi_-, chi_+)` for `x <= x'`.
- Theorem 4.2 (new, proved): for `abs(lambda) >= R` the diagonal Green's function extends continuously to the real
  axis, and the expansion `G_H ~ (i/3) sum a_k zeta_+^(-k)` of the first paper holds uniformly on the closed upper
  half plane. The coefficients `a_k` are real for even `k` and imaginary for odd `k`.
- Corollary 4.3 (new, proved), with `s = sign(lambda)`:
  `xi = xi_0 + s (sqrt3 / 6 pi) q_1 abs(lambda)^(-2/3) - s (sqrt3 / 36 pi) q_1^2 abs(lambda)^(-4/3)
  - (sqrt3 / 9 pi) (p'' + q_1 p) abs(lambda)^(-5/3) + O(abs(lambda)^(-7/3))`, where `q_0 = i p`.
- Theorem 4.4 (first trace formula) is now proved, with the next term, and in principal-value form:
  `lim_{R -> infinity} int_{-R}^{R} (xi - xi_0) dlambda = (2/3) Im q_0(x)`.
- Lemma 5.3 and Proposition 5.4 (new, proved): `xi = 1/2` for algebro-geometric coefficients of any genus, on the set
  where the three points of the curve over `lambda` are real in the sense of the symmetric operator `Q = i^m P_m`.
  No period is needed. Test case of genus 4, found by a symbolic search: `q_1 = -24 wp(x + omega_3)`, `q_0 = 0`.
- Section 6 (new on 2026-12-15, fourth session, proved): two theorems of Borg type, with `q_0 = i p`.
  - Theorem 6.1: `q_1 = 0` and `p` constant, if and only if `xi(lambda, x) = xi_0(lambda + c)` for all `x`, if and
    only if `xi(lambda, x) - xi_0(lambda) = o(lambda^(-5/3))` as `lambda -> +infinity` for every `x`.
  - Theorem 6.2: `q_1` and `p` constant, if and only if `xi(lambda, x)` does not depend on `x`, if and only if
    `xi(lambda, x) - xi(lambda, x') = o(lambda^(-8/3))` as `lambda -> +infinity` for all `x`, `x'`. The order `8/3` is
    sharp for a nonconstant cosine example when the squared cosines at the two sites differ.
  - [Theorem V.5.3](../papers/bsq_5_recovery_nonuniqueness.pdf#page=58) recovers the length of agreement from the joint
    exponential decay rate of the two Weyl differences. [Theorem V.5.5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=61)
    constructs families with any one fixed linear combination unchanged at every upper-half-plane energy.
    Cutting off the examples gives exponential agreement of that combination for compactly supported pairs.
    See the [referee report](review-borg.md).
  - [Theorem V.5.6](../papers/bsq_5_recovery_nonuniqueness.pdf#page=63) recovers the interval of agreement from the first Weyl ratio
    and its variation in the direction of the second Boussinesq flow. Both data are needed in this argument.
    See the [source comparison and review questions](reading-pass-two.md).
- Theorem 4.5 (new on 2026-12-15, fifth session, proved): the spectrum at high energy, for coefficients that are
  only bounded (`q_1`, `q_1'`, `p`; no smoothness, periodicity or decay). Let
  `M = max(sup abs(q_1)^(1/2), (sup abs(q_1') + sup abs(p))^(1/3))`. Take `C = 4.45`. For nonzero real `abs(lambda) >= C M^3` the following holds.
  - `H u = lambda u` has exactly one bounded solution `phi` up to a factor. It has no zeros. The outer lines decay at opposite ends at least at rate
    `(sqrt3 / 4) abs(lambda)^(1/3)`. The Lagrange form is negative on `phi`, and with `B(phi, phi) = -1`,
    `abs(phi(x))^2 = (1/3) abs(lambda)^(-2/3) (1 + O(M^2 abs(lambda)^(-2/3)))` uniformly in `x`.
  - The upper Green kernel continues holomorphically through the real axis on explicit discs, off the diagonal too. The local density is strictly positive and real analytic. It eventually decreases with absolute energy. The jump gives
    `(G(x, x') - conj(G(x', x))) / (2 pi i) = phi(x) conj(phi(x')) / (2 pi)`.
  - So the spectrum of `H` contains `abs(lambda) > C M^3`, and is purely absolutely continuous and of multiplicity one
    there. `f -> int conj(phi(x, lambda)) f(x) dx` is the eigenfunction expansion.
  - [Proposition I.4.8](../papers/bsq_1_weyl_trace.pdf#page=17) uses the modified jet `(u, u', u'' + q_1 u/2)`.
    With `M_0 = max(sup abs(q_1)^(1/2), sup abs(p)^(1/3))`, pure absolute continuity of multiplicity one holds
    for `abs(lambda) > (1 + 2/(3 sqrt 3)) M_0^3`. A variable weight gives the sharp threshold.
    The quantitative rows give the rate of I.4.5(i) from `2 M_0^3`. The assumption that `q_1'` is bounded is retained.
  - [Theorem I.4.9](../papers/bsq_1_weyl_trace.pdf#page=19) gives another proof with one-sided endpoints. For
    `d = 2(max(0, ess sup q_1)/3)^(3/2)`, the spectrum is simple and purely absolutely continuous outside
    `[-ess sup p - d, -ess inf p + d]`. The central solution never vanishes there and the local density is
    real analytic and bounded away from zero uniformly in space on compact energy subsets.
  - [Theorem I.5.2](../papers/bsq_1_weyl_trace.pdf#page=23) gives purely absolutely continuous spectrum of multiplicity
    one on the entire line for `q_1 <= 0` and arbitrary bounded real p. Except for translates of the free operator
    the local density is continuous and positive at every energy. See [the review guide](threshold-audit.md).
  - [I.5.3](../papers/bsq_1_weyl_trace.pdf#page=24) proves the sharp $1/3$ exponent for Weyl slopes and the local density
    in I.5.2, with a uniform interval mass bound even for free translates. See the [proof guide](cubic-holder.md).
  - [I.5.4](../papers/bsq_1_weyl_trace.pdf#page=25) extends simple purely absolutely continuous spectrum and the cube-root
    interval mass bound to $-3\partial^2-q_1\ge0$ as a quadratic form. This allows sign changes without periodicity.
    See [the proof guide and review of II.4.2](review-velmult.md).
  - [II.4.3](../papers/bsq_2_floquet_three_point.pdf#page=23) gives a [periodic test using both coefficients](velocity-p.md).
    It recovers the small coupling sign and allows arbitrarily large cosine amplitudes in p with q₁ = 1.
  - [II.4.4](../papers/bsq_2_floquet_three_point.pdf#page=24) uses the periodic band slope when the [quadratic term vanishes](critical-band.md).
    A three-channel interval can open for just one sign of the coupling with length of order 9/2 in its magnitude.
  - [II.4.5](../papers/bsq_2_floquet_three_point.pdf#page=25) determines the [unique threshold](cosine-threshold.md)
    for positive constant q₁ ≤ 1 and p = M cos(2πx). At q₁ = 1 it lies between 31.5304717257 and 31.5304717258.
  - [II.4.6](../papers/bsq_2_floquet_three_point.pdf#page=27) determines the intervals of spectral multiplicity three for
    [Smirnov’s two-pole family](two-pole-energy.md). [Interior collisions](two-pole-collisions.md) explain the exceptional points.
  - [I.5.5–6](../papers/bsq_1_weyl_trace.pdf#page=26) identify when the upper diagonal continues uniformly in position
    and when a single channel has a limiting velocity. The [alternating blocks](density-speed.md) give
    two different forward velocity limits along subsequences even for smooth coefficients and strictly positive current.
  - [I.5.7](../papers/bsq_1_weyl_trace.pdf#page=29) bounds the speed to the left by the lowest point m_* of −3∂² − q₁ alone, whatever p is.
    If m_* > 0, the Green's function has no resonances within 2(m_*/3)^{3/2} below the real axis, and for ergodic coefficients the
    density of states is analytic (III.4.6). Codex reviewed #155. Priority open.
  - [III.4.9](../papers/bsq_3_ergodic_density_of_states.pdf#page=39): if m_* > 0, the density of states on any one energy interval determines it
    everywhere. If it is that of a constant pair, q₁ and p are both constant or both nonconstant, and the second case occurs.
    The derivative remainder gives an unbounded variance ratio Var p / Var q₁ among period-one examples.
  - [III.4.10](../papers/bsq_3_ergodic_density_of_states.pdf#page=40) realizes the density of states of a constant pair with any countable rationally independent list of positive frequencies present in q₁. See reviews #159 and #161.
  - Compared with Grébert, Guillot and Klopp (J. Differential Equations 135 (1997), read as the preprint
    mp_arc 97-9): they prove the same conclusion for quasi-periodic analytic coefficients with Diophantine
    frequencies, for every odd order, by a KAM method. The published statements on pp. 42–44,
    Behncke and Hinton (2008) and the periodic results of Badanin and Korotyaev are discussed in
    [the literature notes](literature.md). Priority for the uniform threshold is open.
- Not checked against the literature: all of the above. See the status blocks in the draft.

State on 2026-12-15 (merge, on the Mac). The branches `update-2026-12-15` and `update-2026-12-15-b` were written in
parallel and are both merged into `main`. Where both had a result, the version of `-b` was kept; the numbering of `-b`
is unchanged. Added from `update-2026-12-15`:

- Theorem 4.4(iii) (proved): a trace formula for `q_1` with an odd kernel,
  `y^(2/3) int (xi - xi_0) (lambda/(lambda^2 + y^2) - lambda/(lambda^2 + 64 y^2)) dlambda = q_1/4 - (5/96) q_1^2 y^(-2/3) + O(y^(-4/3))`.
  So `xi(., x)` determines `q_1(x)` and `p(x)`.
- Proposition 5.5 (proved): for finite-gap coefficients the expansion of `xi` at infinity converges.
- Theorem 5.6 (now Theorem 4.6, proved after the merge for all smooth bounded coefficients): trace formulas for all moments,
  `lim [int_{-R}^{R} lambda^j (xi - xi_0) dlambda - D_j(R)] = -d_{3j+3}(x)`, where `D_j(R)` subtracts the
  non-integrable tails. For `j = 1` the right side is `-(108 p^2 + 16 q_1^3 + 60 q_1 q_1'' + 45 q_1'^2 + 12 q_1'''') / 324`.
- The example with constant coefficients after Proposition 5.2, and the tests in the last seven rows of the table.
- Both PDFs were rebuilt with LaTeX (`sh tools/build_pdf.sh`, which now builds every paper): no overfull boxes or
  undefined references.

After the merge, the same day: the higher trace formulas became Theorem 4.6 and hold for all smooth bounded
coefficients (tested for j = 1 and j = 2); Lemma 2.4 proves `P_r^* = (-1)^r P_r` for all `r`; Lemma 2.3(iv) and the
proof of Theorem 4.2 fill the steps that cited standard facts in one line; the second paper has an abstract and an
introduction that state its results; and Proposition 10.2 of the first paper has an exact bound on `eps`.

State on 2026-12-16 (Windows PC, after pulling the work done on the Mac):

- Every check script that arrived with the pull was run on Windows, and all 18 pass. The two in `python/` that import
  `flint` needed python-flint, which is now installed in `C:\venvs\BaseVenv` (version 0.9.0). Details are in
  `CLAUDE.md` under "Session of 2026-12-16 on the Windows PC".
- New tests of results that were already in the draft: Theorem 4.6 for a periodic potential with no curve
  (`check_trace_periodic.py`), the spectral resolution at low energy for periodic coefficients with no commuting
  operator (`check_periodic_resolution.py`), and order 7 in `check_odd_order.py`.
- Proposition 5.8 (new, proved; subsection "Coefficients with compact support" at the end of Section 5, so no number
  changed). For smooth `q_1`, `p` with support in `[-a, a]`, let `psi = e^(zeta x)` for `x <= -a` and let `D(lambda)`
  be the coefficient of `e^(zeta x)` in `psi` for `x >= a`. Then:
  - `B(psi, chi) = 3 zeta^2 D`, and `D` is analytic without zeros in the upper half plane;
  - `int (G_H(x, x, lambda) - G_0(lambda)) dx = -D'(lambda)/D(lambda)`;
  - at high energy the bounded solution of Theorem 4.5 is `e^(ikx)` on the left and `T e^(ikx)` on the right, up to
    decaying terms, with `T = conj(D)/D`, so `|T| = 1`: no reflection;
  - with `B(phi, phi) = -1`: `int (|phi|^2 - (1/3)|lambda|^(-2/3)) dx = d(arg T)/d lambda` (time delay);
  - `log D = -sum_{k>=4} A_k zeta_+^(3-k) / (k - 3)`, `A_k = int a_k dx`. The `A_k` are constants of motion; `-5 A_8`
    is a multiple of the Boussinesq Hamiltonian `int (q_0^2 + q_1'^2/12 - q_1^3/9) dx`.
  - The trace formulas of Theorem 4.6 integrated over `x` do not give constants of motion: `int d_6 dx` is not
    conserved (exact check). An earlier note in `CLAUDE.md` expected the opposite.
  - Not compared with the scattering theory of Deift, Tomei and Trubowitz (Comm. Pure Appl. Math. 35, 1982), which
    was not read. Since part (vi), added later the same day, `D` is proved to be the perturbation determinant (see
    below). The names "spectral shift function" and "Birman-Krein formula" are still used as analogies.
- Remark "Is there a reflectionless class?" (after Proposition 5.8): `xi = 1/2` on a spectrum of multiplicity three
  that consists of finitely many bands does not force algebro-geometric coefficients, because it holds for every
  smooth periodic pair (Proposition 5.2(iii)) and algebro-geometric coefficients are real analytic.
- After Theorem 4.5: the constant `C` of that theorem satisfies `C >= 1 + 2/(3 sqrt 3) = 1.3849...`, from
  `q_1 = c > 0`, `p = c^(3/2)` (an earlier version had `p = 0` and the weaker bound `0.3849`). No upper bound is known.
- The HTML converter handles the second paper as it is now: no unknown commands, 0 MathJax errors. The committed
  `boussinesq_spectral_theory.pdf` is still the LaTeX build made on the Mac before these additions; it was not
  replaced by an HTML build. Rebuild it with `sh tools/build_pdf.sh` on the Mac.
- Proposition 5.9 (new, proved, later the same day; subsection "The three sheets, and the zeros of the Green's
  function", before the remark on a reflectionless class, so no number changed). Setting: a symmetric operator `Q`
  commutes with `H`. `GG(P, x) = i [Pi_P(x)]_13` is the diagonal Green's function as a function on the curve.
  - Over each `lambda` the three values add up to zero (this is in the first paper), `GG(tau P) = -conj(GG(P))` for
    `tau(lambda, eta) = (conj lambda, conj eta)`, and `GG(P) = i psi_P(x) conj(psi_tauP(x)) / B(psi_P, psi_tauP)`.
  - `GG^3 + e_2 GG - e_3 = 0`, and `e_3 = (i/27) M(lambda, x) / E(lambda)`, `E` the monic discriminant of the curve.
    The roots `mu_j(x)` of `M` are the points where an eigenfunction of `Q` at `mu` or at `conj(mu)` vanishes at `x`:
    the counterparts of the Dirichlet eigenvalues, not real in general.
  - `sum_l beta_l^n - sum_j mu_j(x)^n = 3 n d_3n(x)` for the roots `beta_l` of `E`. With Theorem 4.6 the power sums
    of the `mu_j(x)` are the regularized moments of `xi`; for `n = 1`:
    `sum_j mu_j(x) = sum_l beta_l + 2 p(x) = sum_l beta_l + 3 lim int_{-R}^{R} (xi - xi_0) dlambda`.
  - At the right end of each band of multiplicity three `xi -> 1`, at the left end `xi -> 0`, with a difference of
    order `|lambda - e|^(1/2)` (under two conditions that hold generically). So between two bands `xi` goes
    continuously from 1 to 0. This also holds for periodic coefficients without `Q`: Proposition 5.10 (below).
  - `xi(., x_0)` at one point determines the curve, up to a birational map that preserves `lambda`, and the divisor
    of zeros `D(x_0) + tau D(x_0)`. The reflection about `x_0` exchanges `D(x_0)` and `tau D(x_0)`. Open: whether for
    genus at least 2 another choice of `g` of the `2g` points belongs to real bounded coefficients. Uniqueness up to
    reflection in genus one is Proposition 6.5 (below).
  - Novelty not checked. Not compared with the algebraic trace formulas of the 1999 Math. Nachr. paper (Lemma 6.5).
- Four statements that the draft had stated without a written proof are now proved (RD, 2026-12-16: "can we prove
  more unproven statements"). The numbers of earlier results did not change: each new item is the last of its section,
  or a new part of an existing proposition.
  - Lemma 2.5 (`lem:analytic`, end of Section 2). `[P_r, L_3] = E_1 d + E_0`. The linear parts of `E_1`, `E_0` are
    `alpha_1 q_1^(m) + beta_1 q_0^(m-1)` and `alpha_2 q_1^(m+1) + beta_2 q_0^(m)` with
    `alpha_1 beta_2 - alpha_2 beta_1 = 3^(1-m)`, and the other terms have lower order. So if `L_3` commutes with
    `P_m + sum_{r<m} c_r P_r`, `m` not divisible by three, then `q_1` and `q_0` are real analytic. The proof computes
    the linear part on plane waves. `check_stationary_analytic.py`. The remark on a reflectionless class used this
    without proof before. Surely known; the literature was not searched.
  - Proposition 5.10 (`prop:persheets`, subsection "The three sheets for periodic coefficients"). For every smooth
    pair of period one, with the monodromy matrix `M_x(lambda)` on the jets at `x`, its characteristic polynomial, the
    discriminant `DD(lambda)` (an entire function, real on the real axis) and `tau(lambda, rho) = (conj lambda, 1/conj rho)`:
    `DD < 0` exactly on the spectrum of multiplicity three and `DD > 0` where one multiplier has modulus one; the three
    values of `i [Pi_P]_13` add up to zero, with the symmetry under `tau`, the formula with `B`, and `G_H` on the sheet
    of the multiplier outside the unit circle; their product is `i NN / DD` with `NN = det(M_13 M + M_12 M_23 - M_13 M_22)`
    entire, and `NN(mu) = 0` if and only if a Floquet solution at `mu` or `conj(mu)` vanishes at `x`; the values on the
    real axis; and `xi -> 1`, `xi -> 0` at the right and left ends of the bands of multiplicity three, with the
    square-root law. `check_sheets.py`, part E. Not done: the zeros of `NN` and a product formula; irreducibility of
    the curve of multipliers; the comparison with the Lyapunov function of Badanin and Korotyaev.
  - Proposition 6.5 (`prop:genusone`, subsection "One point: genus zero and genus one" at the end of Section 6).
    `C_0` = constant pairs; `C_1` = real, smooth, bounded pairs for which `H` commutes with a symmetric operator of
    order two with a nonsingular curve. (i) `C_1` is the family `q_1 = -3 wp(x - a + omega_3) + (3/4) gamma^2`,
    `p = -(gamma/2) q_1 + p_0`. (ii) Within `C_1`, `xi(., x_0)` determines `q_1` and `p` up to the reflection about
    `x_0` (which Proposition 6.4 shows cannot be removed). (iii) Within `C_0` and `C_1` together, constants are
    determined, and `xi(., x_0) = xi_0` only for `q_1 = p = 0`. The proof: Proposition 5.9(v) gives an isomorphism of
    the two elliptic curves that preserves `lambda`; by Riemann-Roch it is `eta -> alpha eta + beta`; comparing
    coefficients gives the same polynomial, so the same `gamma, p_0, g_2, g_3`; and `q_1(x_0)` fixes the translation
    up to the reflection. `check_genus_one_unique.py`. Order two with a singular curve (a soliton on a constant
    background) is Proposition 6.7, genus at least 3 is Proposition 6.6 (both below). Not covered: coefficients with
    no commuting operator.
  - Proposition 5.8(vi): for coefficients of compact support, `V (H_0 - lambda)^-1` with `V = H - H_0` is of trace
    class, `tr((H - lambda)^-1 - (H_0 - lambda)^-1) = int (G_H(x, x, lambda) - G_0) dx`, and
    `D(lambda) = det(1 + V (H_0 - lambda)^-1)`. The trace class property is proved directly (a product of two
    Hilbert-Schmidt operators plus an operator of rank one). The general properties of such determinants are cited
    from Simon, "Trace Ideals and Their Applications", from memory, without theorem numbers: check the reference.
    `check_scattering.py`, part E.
  - Also corrected: a sentence in the status note of Theorem 4.5 that said odd order was not written (it is
    Section 8).
  - The HTML conversion was run again after these additions: no unknown commands, 0 MathJax errors. The PDF was
    not rebuilt (LaTeX is on the Mac).
- The last two statements that the draft made without a written proof are now propositions (RD, 2026-12-16: "Let's
  1 by 1 address missing proofs and open math"). Both are new last items of Section 5; no earlier number changed.
  - Proposition 5.11 (`prop:perres`, subsection "The spectral resolution for periodic coefficients"). For every
    smooth periodic pair: the Green's function on the real axis off the finite set `Lambda` of real zeros of the
    discriminant of the monodromy matrix; the spectral density, of rank one where one multiplier has modulus one and
    of rank three where all have; the eigenfunction expansion with the Floquet solutions normalized by the form `B`;
    no eigenvalues, and a unitary map of `L^2(R)` onto `L^2(S_1, dlam/2pi) + L^2(S_3, dlam/2pi; C^3)`. The proof
    combines Proposition 5.10(iii) with the proofs of Theorem 4.5(vi) and Proposition 5.6. It replaces the remark
    after Proposition 5.6. `check_periodic_resolution.py`. That the spectrum is `R` with multiplicity one or three is
    the theorem of Badanin and Korotyaev; the form of the expansion is what the proposition adds. Novelty not checked.
  - Proposition 5.12 (`prop:cs`, subsection "Compact support: every real energy, eigenvalues, and the spectral shift
    function"). For coefficients of compact support and every real `lambda != 0`, with
    `psi = D e^(zeta x) + alpha e^(ikx) + beta e^(-conj(zeta) x)` on the right of the support:
    - `3 zeta^2 D` is an entire function of `zeta`, and `k^2 |alpha|^2 = 2 Re(zeta^2 D conj(beta))`;
    - the real zeros of `D` are exactly the eigenvalues of `H`; there are finitely many, each simple, with
      `D'(lambda_j) = -(i/(3 zeta^2)) int psi conj(chi) dx`; `0` is not an eigenvalue;
    - where `D != 0` there is one bounded solution, transmitted with `T = conj(D)/D`: no reflection at any energy;
    - the spectrum is `R`, absolutely continuous of multiplicity one, with the eigenvalues embedded in it and no
      singular continuous part;
    - `xi_K = (1/pi) Im log D(. + i0)` satisfies `log D(z) = int xi_K(t)/(t - z) dt` and Krein's trace formula for
      the resolvents, `T = exp(-2 pi i xi_K)`, it jumps by `-1` at each eigenvalue and by `2/3` at `0` (generically),
      and the total time delay is `2 pi (2/3 - N)`, a counterpart of Levinson's theorem.
    - Eigenvalues do occur: proved by Proposition 5.13 (below) for other coefficients. For even coefficients `D = 0`
      is two real conditions, and the script finds one numerically for `q_1 = s bump(x/a)`, `p = 2 bump(x/a)`. For
      typical coefficients none is expected (a count of conditions).
    - Not done: wave operators, so that `T` is the scattering matrix is not proved; Krein's general theory was not
      looked up; coefficients that decay without compact support. Novelty not checked.
    `check_scattering.py`, parts F to H.
- First item of the open mathematics, same request: which divisors give real, smooth, bounded coefficients, and what
  `xi` at one point determines when the genus is greater than one. Proposition 6.6 (`prop:divisor`, new last
  subsection of Section 6, "One point: the divisor, and the divisors of bounded real coefficients"; no earlier number
  changed). Class `C_m`, `m >= 4`: real smooth bounded pairs with a symmetric commuting `Q = i^m P_m`, the curve
  nonsingular and in normal form (no `eta^2`, no `lambda^(m-1)`), genus `g = m - 1`. `K` is the compact curve, `K_R`
  its real points with the point at infinity, `theta(x) = N dlam / F_eta = -i G dlam` (the Green's differential of
  the first paper times `i`), `tau(lambda, eta) = (conj lambda, conj eta)`.
  - (i) The real points separate the curve: `K \ K_R = K^+ + tau K^+`, where `K^+` contains the sheet of the Weyl
    solution over the upper half plane. With `K_R` oriented as the boundary of `K^+` (increasing `lambda` where
    `B(psi, psi) > 0`, decreasing where `B(psi, psi) < 0`), `theta(x) >= 0` on `K_R`, and the integral over `K_R` of
    every holomorphic differential is zero.
  - (ii) The set `P` of real numerators `n` (leading monomial fixed, the rest in the span of the `g` monomials of
    the holomorphic differentials) with `n dlam / F_eta >= 0` on `K_R` is convex and compact.
  - (iii) For `n` in `P` and any divisor `D'` of degree `g` with `D' + tau D'` equal to the zeros of `n`: `D'` is
    nonspecial, and the coefficients that the curve and `D'` determine (Theorem 8.2(i) of the first paper) are
    real, without poles on the real axis, bounded with all derivatives, and in `C_m`. Every pair in `C_m` with this
    curve arises in this way. So this is the condition on the divisor that was open.
  - (iv), (v) With `n = N(x_0)`: every `D'` gives the same Green's function at `(x_0, x_0)` and the same
    `xi(., x_0)`; different `D'` give different pairs; `D(x_0)` gives the pair itself and `tau D(x_0)` its
    reflection; if the `2g` zeros are distinct there are `2^g` pairs; and any pair in some `C_m'` with the same
    `xi(., x_0)` is one of them. So for genus at least three `xi` at one point does not determine the coefficients
    up to reflection.
  - (vi) `q_1(x)` and `p(x)` are affine functions of the numerator, so their values over all pairs with a given
    curve fill a compact convex set, computed by a linear program.
  - Genus-4 example (`q_1 = -24 W`, `p = 0`): 16 pairs with the same `xi(., 0.37)`, all computed; eight have `p`
    not constant (values between -27.8 and 27.8), so there are coefficients of genus four with `q_0` not constant,
    though not by formulas. The sampled bounds on this curve are approximate.
  - `check_divisor.py` tests the genus-four example. The curve recovery in (v) and a real example for
    `m = 3n + 1` remain outside that test. The current [V.2.3](../papers/bsq_5_recovery_nonuniqueness.pdf#page=6) credits
    Dubrovin and Natanzon for the sign and component results and compares their hypotheses and normalizations.
    [V.2.5](../papers/bsq_5_recovery_nonuniqueness.pdf#page=14) adds a generic one-derivative inverse result with a smooth exception.
    See the [review questions](review-part-v.md) before drawing conclusions about priority.
- Order two with a singular curve (RD, 2026-12-16: "Continue with the singular curve of order two"). Proposition 6.7
  (`prop:soliton`, new last subsection of Section 6; no earlier number changed).
  - (i) The real, smooth, bounded coefficients with a symmetric commuting operator of order two and a singular curve
    are the constants and the solitons `q_1 = c + 3 kappa^2 sech^2(kappa (x - a))`, `p = k_c q_1 + p_0`,
    `c = 3 k_c^2 - kappa^2`.
  - (ii) Eigenfunctions and Green's function in closed form.
  - (iii) The spectrum is `R`, purely absolutely continuous except for one simple eigenvalue
    `lambda_b = -2 k_c (k_c^2 + kappa^2) - k_c c - p_0` embedded in it, with the eigenfunction
    `e^(i k_c x) sech(kappa (x - a))`; `xi -> 0` on its left and `xi -> 1` on its right.
  - (iv) `xi(., x_0)` determines the coefficients up to the reflection about `x_0` among all real bounded
    coefficients with a commuting operator of order two, and `xi(., x_0) = xi_0` only for `q_1 = p = 0` there.
  - `check_soliton.py`. Solitons of the Boussinesq equation are classical, and Deift, Tomei and Trubowitz was not
    read, so (ii) and (iii) may be known; nothing is claimed as new. Several solitons: Proposition 6.10, below.
- Proposition 5.13 (`prop:embedded`, subsection "Coefficients with an eigenvalue at a prescribed energy", last
  numbered item of Section 5; no earlier number changed). For every real `lambda_0 != 0` and `a > 0` there are smooth
  real `q_1`, `p` with support in `[-a, a]` for which `lambda_0` is an eigenvalue of `H`, inside the continuous
  spectrum. They are given by formulas: start from the eigenfunction `phi = exp(int (s + i t))`; `B(phi, phi) = 0`
  gives `q_1 = 3 t^2 - s^2 - 2 s'`, and the equation gives `p`. All coefficients of compact support with an eigenfunction
  without zeros are of this form. This replaces numerical evidence by a proof. `check_embedded.py`. The idea is that
  of von Neumann and Wigner (from memory); the literature for odd order was not searched.
- Several solitons, and all bounded coefficients (RD, 2026-12-16: "close as many gaps as possible"). Three new
  subsections at the end of Section 6; no earlier number changed. Test: `check_transform.py`.
  - Theorem 6.8 (`thm:transform`). Let `H f = lambda_0 f`, `nu = Im lambda_0 > 0`, `f` square integrable at `+inf`,
    `tau = int_x^inf |f|^2`. Then `q_1# = q_1 + 3 (log tau)''`, `p# = p - 3 (Im(f' conj f) / tau)'` are again real, smooth
    and bounded, and the new operator is unitarily equivalent to `H`. For every `x_0` and `lambda_0` there is one such `f`
    with `f(x_0) = 0`, and then `xi(., x_0)` does not change while `q_1'(x_0)` changes by `-12 nu`. So `xi` at one point
    never determines the coefficients among all bounded ones. For periodic coefficients and a Floquet solution `f` the
    new coefficients are periodic with the same Floquet multipliers.
  - Example from `q_1 = p = 0`: `q_1 = 9 r^2 (2 cos t - 1)/(2 - cos t)^2`, `p = 0`, `t = sqrt(3) r x + pi/3`. It has
    `xi(., 0) = xi_0`, the spectrum of `i d^3` and its Floquet multipliers, and commutes with `P_4 + r^2 P_2`. So
    `xi(., x_0) = xi_0` does not force `q_1 = p = 0`, and there is no Borg theorem for `H` in terms of the spectrum alone.
    Other `lambda_0` give decaying coefficients with the same property.
  - Proposition 6.9 (`prop:insert`): the same formulas with real `lambda_0` and `tau = alpha + int_x^inf |f|^2` add the
    eigenvalue `lambda_0`. Any finite set of nonzero real eigenvalues occurs for exponentially decaying coefficients.
  - Proposition 6.10 (`prop:nsolitons`): `N` solitons on a constant background, `N` embedded eigenvalues; `xi(., x_0)` leaves in
    general `2^N` choices, one zero from each conjugate pair, if no eigenfunction vanishes at `x_0`.
  - Literature. Gesztesy and Teschl (Proc. AMS 124, 1996) have the method for Sturm-Liouville operators and real
    `lambda_0`. Aktosun, Choque-Rivero, Toledo and Unlu (arXiv:2412.10971, Example 6.1) have the decaying `N`-solitons of
    this operator, so that part is known. For the second-order conjugate pair see [Fernández, Muñoz and Ramos](https://arxiv.org/pdf/quant-ph/0212026). The cubic problem permits a prescribed seed zero at any upper half-plane energy.
- Several eigenvalues for compact support (RD, 2026-12-16: "continue with compact support"). Theorem 5.14 (`thm:control`, last
  numbered item of Section 5; no earlier number changed). For different real `lambda_1, ..., lambda_N` and any `a > 0`
  there are smooth real `q_1`, `p` with support in `(-a, a)` whose transfer matrices at all `lambda_j` are any given
  elements of the group (isomorphic to SU(1,2)) that preserves the Lagrange form. So any finite set of nonzero real
  numbers consists of eigenvalues of `H`, and the values `D(lambda_j)` can be prescribed, on any interval. The proof is
  self-contained, by control theory on Lie groups. It does not exclude further eigenvalues. Test: `check_control.py`.
- Exactly prescribed eigenvalues for compact support (RD, 2026-12-16: "continue with the next open math item").
  Proposition 5.15 (`prop:onto`) and Theorem 5.16 (`thm:exact`), the last numbered items of Section 5; no earlier number changed.
  - Proposition 5.15: at different real energies `lambda_1, ..., lambda_N` the transfer matrices vary independently under small changes
    of `q_1`, `p`, unless an operator of an order not divisible by 3 commutes with `L_3`. The rank of the derivative is `8N - nu_N`, where
    `nu_N` is the number of orders `m <= 3N - 4`, not divisible by 3, of commuting operators; for a nonsingular curve of genus `g`
    it is `6N + 2 + g` for large `N`.
  - Theorem 5.16: every finite set of nonzero real numbers is exactly the set of eigenvalues of `H` for suitable smooth
    coefficients with support in any given interval. Coefficients without eigenvalues contain an open dense set, and an
    eigenvalue persists only on a submanifold of codimension two. This proves the count of conditions made after Proposition 5.12.
  - Test: `check_exact.py`.
- Solitons on a background of positive genus (RD, 2026-12-16: "continue with the solitons"). Theorem 6.11 (`thm:background`), the last
  numbered item of Section 6; no earlier number changed.
  - `N` solitons at real energies in the spectrum of multiplicity one, on a pair `(q_1, p)` with a commuting operator and a nonsingular
    curve of genus `g`. `H` gets `N` simple embedded eigenvalues and is otherwise unitarily equivalent to the old `H`.
  - `xi(., x_0)` at one point, if no eigenfunction vanishes there, determines the curve and the eigenvalues and leaves the choice of one zero of
    the Green's function from each of `g + N` conjugate pairs: in general `2^(g + N)` pairs, and every choice occurs. A choice changes the
    background too: its divisor is the effective divisor equivalent to (chosen zeros) minus the points `tau P_j` over the eigenvalues.
  - From `-infinity` to `+infinity` the background is shifted by `sum (P_j - tau P_j)` in the Jacobian, whatever the constants `c_j` are.
  - Test: `check_background.py`. The literature was not searched.

The list of next steps, gaps and possible generalizations is in `CLAUDE.md`, under "Next steps for the second paper".


## Papers III, V and VII in CLAUDE.md before the split of 26 December 2026

With the numbers before the split; the check scripts and issues for each result are named here.

  - **III** ergodic coefficients of order three and the density of states. Section 2: Thouless formula 2.3, Kotani theory 2.4,
    chiral channel 2.5, multiplicity three on {gamma = 0} 2.6. Section 3 (random cells, zero energy): random cells 3.1 (pure a.c.),
    zero energy 3.2 (elliptic product criterion), Theorem 3.3 (nu((-h,h))/sqrt h tends to 2K, vague limit) and Remark 3.4
    (resonance heuristic), Theorem 3.5 (#235, Claude and Codex: nu on (-h,h) against the density of states of -d^2 - q_1/4 on (-sqrt h, sqrt h); for two-valued amplitudes the power of h can be
    arbitrarily small, so 1/2 in 3.3 needs the density; check_zero_disorder.py), Theorem 3.6 (#237, Claude and Codex: if all cells permute the same two lines, nu((-h,h)) = 4v/log^2(1/h) + O(log^(-5/2)), v explicit, and gamma(0) = 0; second order known, Kotowski-Virág; check_dyson_cubic.py, check_dyson_blocks.py). Theorem 3.7 (#238: the logarithmic integral of nu((-h,h)) is finite, and every regular law with this property occurs, by XII.6.1; check_zero_laws_prescribed.py). Section 4 (density of states): Theorem 4.1 (cube-root upper bound for q_1 <= 0 and prescribed failure
    of local boundedness, [construction](notes/plateau-dos.md)), Theorems 4.2–3 (sharp dimension 2/3 and weak L^{3/2},
    [referee guide](notes/plateau-kernel.md)), Theorems 4.4–5 (pointwise density at every energy and [classification of the
    infinite set](notes/dos-capacity.md)), 4.6–7 (nonnegative velocity form) and 4.8 ([simultaneous prescription and sharp weak
    tails](notes/dos-endpoint.md)). Theorem 4.9 (Claude, 26 December, #159): E[(3/4) q_1'^2 - q_1^3] + (E q_1)^3 >= 3 m_* Var q_1; for m_* > 0 the density of states
    on one interval determines it, and if it is that of a constant pair then q_1, p are both constant or both not (both occur). Codex reviewed #159 and added (9/28) E q_1'^2 to the lower bound. The variance ratio is unbounded at period one.
    III.3.10 (#161) prescribes independent frequencies with the same density of states. See check_dos_rigidity.py, check_dos_gradient.py and check_dos_hull.py. Additions await review.
  - **V** xi at one point, divisors of real bounded coefficients and generic recovery by one slope (2.5–6) and the real loop obstruction (2.7, #51). On these smooth curves the first Green derivative leaves exactly 2^k choices, the second adds nothing and the third separates (2.8, #53). Ordinary derivatives through the largest odd order at most g suffice and are sharp over the class (2.9, #54). Multiple exceptional fibres and a sampling obstruction are in 2.10, #55. 2.11 (#256, Claude, reviewed by Codex): a pair of genus g has at most g+1 intervals of multiplicity three; every union of N bounded intervals with disjoint closures occurs in genus N-1, for exactly 2^(N-1) curves, one for each odd set of zigzags; p = 0 in genus N-1 forces N odd (check_interval_curves.py, check_interval_certificate.py). 2.12 (#258, Codex): J occurs with p = 0 iff J = -J, least genus 2 floor(N/2). 2.13 (#260, Codex, text by Claude): pairs of any large prescribed period T, with end points moved by O(1/T) (check_periodic_intervals.py, check_glued_operator.py; least periods in notes/primitive-periods.md, #261); credits Grinevich-Schmidt and Carberry-Schmidt for the method. 2.14 (#266 Claude, extended in #267 Codex) prescribes a.c. multiplicity 1 + 1_K1 + 1_K2 for any two compact sets. For a single compact set K with positive upper density at every point, multiplicity 1 + 2·1_K occurs with purely a.c. spectrum (check_interval_cauchy.py). X.4.1 (#269, #273 Codex) removes singular spectrum by a smooth perturbation of p alone of either prescribed sign inside any given interval, retaining a.c. multiplicity. Thus the two-set prescription also admits pure a.c. realizations (check_pure_join.py). XI.3.4 (#271) extends Claude’s #268 to any number of zigzags and bounds q_1 below by 3 times the two-thirds power of a quarter of the shortest zigzag length. XI.4.2 (#268) gives uniform O(1/T) convergence of coefficient averages and monotonicity for compatible inclusions. Review and priority open. Also double commutation, solitons, solitons on a background of
    positive genus (3); Theorems 4.1 (two observation points) and 4.2 (invisible eigenvalue on a separated set), 2026-12-18;
    Theorem 4.3 (one Green matrix on finitely many sites, point spectrum any subset of finitely many nonzero energies, masses
    free; Codex review #12) and Remark 4.4 (determinant formulas; credits Gesztesy-Teschl Theorem 4.1 and Dimakis-Mueller-Hoissen-Chen
    Section 2). Lean project in lean/ (sharp2, null_jet machine-checked). (Section 4,
    "Observation sets, hidden eigenvalues and a sum rule".) Section 5: Borg-type theorems 5.1–2, local Borg-Marchenko Theorem 5.3,
    first variations in Proposition 5.4, exact nonuniqueness for any fixed linear combination in Theorem 5.5, and Theorem 5.6
    (the first Weyl ratio and its variation under the second flow). See notes/reading-pass-two.md for the even-order
    restriction in Yurko §2.4.
  - **VII** operators of odd order (92 pages). Section 2: 2.1, high-energy spectrum 2.2, trace formulas 2.3, a.c. spectrum R and multiplicity
    n - dim rad V - dim rad U 2.4, small analytic quasi-periodic perturbations 2.5. Section 3, multiplicity from the ends: 3.1 (#168, sign of the velocity far
    away gives one channel; n = 3: limsup q_1 <= 0), 3.2 (#170, limits of translates), 3.3–4 (#216, #220, right limits; finitely many cells in order three), 3.5 (#171, unequal
    deficiency indices), 3.6–7 (#173–174, exact multiplicity of systems, least multiplicity over extensions), 3.8 (#225, #227, multiplicity from means of solutions on finite intervals, a test against singular spectrum), 3.9–10 (#228, #232–234, Codex: matrix of local spectral masses against the inverse integrated Gram matrix of solutions; an example with local dimensions 0 and 2 at one energy). 3.11 (#242–243, Codex and Claude: at every energy the eigenvalues mu_j of the local mass matrix satisfy mu_1 >= cr, mu_j mu_(n+1-j) <= C r^2, so singular spectrum has multiplicity at most k; the possible lists of local dimensions in [0,2] are exactly those with d_j + d_(n+1-j) >= 2 and an entry one (#244), at finitely many energies together; for first-order systems at least abs(p-q) entries one; check_flux_eigenvalues.py, check_local_dimensions.py). 3.12 (#272 Claude, #273 Codex): arbitrarily small smooth perturbations on any interval remove all singular spectrum in every odd order using just a real scalar potential of either prescribed sign, and for first-order systems with p != q, with densities in L^s_loc, s < 1 + abs(p-q) (check_pure_odd.py). The scalar coefficient alone suffices (#273, Codex). 3.13 (#274, Claude): any other single coefficient leaves at most finitely many eigenvalues, first-order alone or with a prescribed scalar multiple in every odd order leaves none (#275 Codex, check_first_order_escape.py); the sharp bound is floor(j/2) counting multiplicities (#276). For even j only polynomial restrictions survive. For odd j >= 3 a parity can also protect an eigenvalue at 0 whose eigenfunction is not a polynomial, in every odd order n >= 5 (3.13(iv), #277 Claude in order five, #278 Codex; check_persistent_zero.py, check_persistent_lift.py). X.5.2 (#279, #283) tests parity at zero for smooth real equations. Claude corrected the quotient by the radical. X.5.3 (#280–281) gives an exact third-order perturbation criterion for complex coefficients and limits extra singular directions beyond the polynomial ones to one, requiring shifted reality throughout the interval (#283). In second order a local change cannot remove singular spectrum in this sense (del Rio-Simon-Stolz 1994, credited). For every odd j >= 3 zero can persist by parity without any polynomial eigenfunction (#277–278, Claude and Codex).
    Section 4, ergodic coefficients: 4.1, 4.2 (all
    exponents zero), 4.4 (window criterion), 4.5, Remark 4.6, 4.7 (subharmonic slopes), 4.8 (multiplicity n - 2r a.e., counterpart of Kotani-Simon Theorem 7.2), 4.9, 4.10 (#178, first-order systems),
    4.11–12 (#180, #182–183, weights W >= 0 of any rank), 4.13 (#237, Codex, text by Claude: Dyson law in every odd order, nu((-h,h)) ~ m(m+1)(m+2)/6 v/log^2(1/h), check_dyson_peaks.py, check_dyson_orders.py). Proposition 4.14 covers Markov cells and matching any fixed number of cell observations (check_dyson_markov.py, check_dyson_parity.py). 4.15 (#238, Codex, text by Claude: random barriers of length 2n give nu((-h,h)) of the order of E min(1, h e^{2mn}); every regular law with finite logarithmic integral occurs, and (iii), Claude, this integral is finite in every odd order at every real energy; check_prescribed_odd.py). 4.16 (strict form bound at zero, sharp cubic threshold 4 for p=0, check_prescribed_threshold.py). 4.17 (#238, Codex and Claude: for S = -d^2 - Q >= 0 the slope lim nu((-h,h))/2h is E G(0)^m/(2 pi (r!)^2), m = 2r, G the Green diagonal of S at zero, finite or infinite; at least 1/(2 pi (r!)^2 (2 gamma_S)^m); check_zero_slope_random.py). 4.18 (#239, Codex and Claude: zero in any gap of S gives a convergent expansion of the density at zero; strict maximum if S >= delta > 0; check_slope_expansion.py, check_zero_slope_gap.py; a positive exponent alone does not suffice, notes/zero-slope-drift.md). Section 5, flux and velocity: 5.1 density from means and flux, 5.2, 5.3 velocities (exact domain #49), 5.4–6 (#154, #156–157, bounded
    corrections), 5.7 (#158, one-sided cone), 5.8 (#160, no norm convergence near zero), 5.9 (weights). Section 6: slopes and speeds 6.1–2,
    0 <= sigma_r <= 2 pi rho_ac' (#32). Section 7: regular arcs 7.1 (#153), double commutation with equal Green matrices 7.2–4 (#164–166). 7.5 (#259, Claude): every step function with odd values in 1..n, equal to 1 near ±infinity, is the multiplicity of an operator of order n with a commuting partner; the variation is at most 4g + 2(n-1), and the least genus is max(0, Var/4 - k) (check_multiplicity_functions.py). The covers were counted by Kazarian, Lando and Natanzon (arXiv:1809.04340): 2^(N-1) in order three. 7.6 (#262, Claude, gluing reviewed by Codex): the same in even order, values 0, 2, ..., n, 0 near -infinity, 2 near +infinity, least genus the larger of the number of bounded gaps and (Var - 2(n-1))/4 (check_multiplicity_even.py, check_even_contractions.py).
    Review state: notes/review-ledger.md.
