# Research Program Synthesis, Referee Audit, Literature Review, and Extensions (v3)

**Date:** December 25, 2026

---

## 1. Structural Map of the Thirteen-Paper Corpus

| Track | Files | Core Contribution & Status |
| :--- | :--- | :--- |
| **Core Boussinesq Series** | `bsq_0` – `bsq_5` | **Complete 6-paper arc.** Moves from algebro-geometric Green's differentials and Kleinian $\wp$-functions (`bsq_0`) to self-adjoint Weyl/$\xi$-theory (`bsq_1`), Floquet/3-point eigenvalues (`bsq_2`), ergodic density of states & $A_1$/polar $G_\delta$ sets (`bsq_3`), scattering & prescribed embedded point spectra (`bsq_4`), and one-point/two-point Borg–Marchenko recovery & double commutation (`bsq_5`). |
| **Arbitrary Odd Order** | `bsq_7` | **Generalizes I & III to order $2k+1$.** Resolves the intermediate Lyapunov exponent regime ($1 \le r \le k-1$) via subharmonic Riesz decomposition (`Theorem 3.8`), connects normal slopes to channel speeds (`Theorems 6.1–6.2`), and constructs smooth two-frequency operators with dense embedded eigenvalues (`Theorem 5.10`). |
| **Ergodic Transport** | `bsq_6` | **Standalone spin-off to 2nd order.** Adapts the channel-speed machinery of `bsq_7` to discrete Schrödinger and Jacobi operators (`Theorems 1.1, 8.1, 9.1–9.3`), proving strong ballistic transport and characterizing finite-gap vs. Cantor transport rates. |
| **Discrete Trigonal** | `discrete_1` | **Lattice counterpart to `bsq_0` / `bsq_5`.** Proves that a single diagonal Green germ on a period-$N$ trigonal lattice has $\binom{2g}{g}$ preimages (`Theorem 6.2`) and applies it to non-self-adjoint continuous-time walks (`Theorem 4.1`). |
| **Rough Isospectral Sets** | `isospectral_1` (v2) | **Deep dive into `bsq_5` Section 3.** Shows the periodic isospectral set $\mathcal{N}$ of $i\partial^3$ in $\dot{H}^1 \times L_0^2$ is a union of real-analytic graphs indexed by sign sequences (`Theorem 1.2`), fails to be a $C^1$ submanifold (`Corollary 1.4`), has a conserved-integral obstruction (`Theorem 5.1`), and constructs global $m$-tori connecting $\Gamma_+$ to $\Gamma_-$ with time-reversible slice $q = 0$ (`Theorem 5.2`). |
| **Spectral Curve Recovery** | `recovery_1` | **Single-point recovery of $(p, m)$-curves.** Analyzes the physical $q = \lfloor p/2 \rfloor$-sheet Green's sum: recovers normalized $P(z, y)$ uniquely for odd $p$ and up to $y \mapsto -y$ for even $p$ (`Theorem 2.1`), gives explicit Laurent truncation bounds (`Proposition 3.1`), and proves sharp $t^{16}$ recovery for symmetric 5-edge curves (`Theorem 4.1`). |
| **Finite-Gap Recovery & Cutoffs** | `recovery_2` | **General centered 5-edge and arbitrary-genus recovery.** Proves $t^{28}$ is the sharp single-point cutoff for general centered 5-edge quintics (`Theorem 1.1`), establishes via Borsuk–Ulam that $g$ and $g-1$ additional derivative observations suffice for arbitrary genus $g$ (`Theorems 3.1–3.2`), and proves sharp Hölder-$1/2$ stability (`Corollary 3.3`). |

---

## 2. Program-Level Action Items

### A. Publication & Consolidation (Immediate Priority)
1. **Synchronize Cross-References and Literature Audits:**
   * In `bsq_1`–`bsq_7`, freeze theorem numbering across `bsq_0`–`bsq_5` and `bsq_7` before posting to arXiv so internal citations (`Theorem I.4.5`, `Proposition V.3.3`, etc.) remain locked, and replace `"What is known"` incomplete-search notes.
   * Release **`bsq_6` (Ballistic Transport)**, **`discrete_1` (Trigonal Lattice)**, and a **merged `recovery_1 + recovery_2` paper** first as independent submissions: they are completely self-contained and address active open problems in recent literature.
2. **Verify Rounding/Numerical Claims in `bsq_5`:**
   * On page 11 of `bsq_5`, certify the outer bounds $-24.14 \lesssim q_1 \lesssim 72.81$ and $|p| \lesssim 30.92$ via rational/interval LP duality or rephrase as an illustrative numerical experiment so they match your ball-arithmetic proofs (`check_divisor_slopes.py`, `check_eigen_tree.py`).

---

## 3. Detailed Referee Reports & Technical Audits

### 3.1 `bsq_6` — *Ballistic Transport and Asymptotic Velocity for Ergodic Schrödinger and Jacobi Operators*
* **Overall Verdict:** **Accept after minor editorial revisions.** Suitable for *Communications in Mathematical Physics*, *Journal of Spectral Theory*, or *Annales Henri Poincaré*.
* **Strengths:** Clean Fatou + time-frequency Plancherel mechanism (Section 6); resolves Open Questions 5 and 6 of Damanik–Malinovitch–Young (2026) (`Theorems 9.1–9.2`), removes Diophantine/small-coupling conditions from Ge–Kachkovskiy (2023), and proves $O(1/t)$ operator-norm convergence iff finitely many gaps (`Theorem 9.3`).
* **Line-by-Line Corrections:**
  * **p. 6, Lemma 3.2 Proof:** *"The averages at $(\omega', \zeta)$ are times those at $(\omega', 1)$"* $\to$ *"are $\zeta$ times those"*.
  * **p. 8, Proposition 5.1 Statement:** Missing $\delta$ before the first sum: $\delta \sum_{n > K} |u_\delta(n) - i c_+ e^{-m\delta n}\varphi(n)|^2 \to 0$.
  * **p. 22, before Section 9.3:** Verify sign of $Xf/(\sigma T_j)$ when $\sigma = -1$.
  * **p. 25, Section 10:** Replace local path `spectral/checks/check_schrodinger_velocity.py` with a generic description or public repository link.

### 3.2 `discrete_1` — *One Diagonal Green Function on a Trigonal Lattice and the Number of Periodic Operators*
* **Overall Verdict:** **Strong Accept after editorial cleanup.** Suitable for *International Mathematics Research Notices (IMRN)* or *Advances in Mathematics*.
* **Strengths:** $\binom{2g}{g}$ preimage count via canonical differential $\Omega_0$ and Kadets's characteristic-zero sectional monodromy (`Theorem 6.2`), modular certificate mod `1229` (p. 4), theta-free linear-algebraic reconstruction (p. 11), and application to continuous-time random walks (`Theorem 4.1`).
* **Line-by-Line Corrections:**
  * **pp. 1–11:** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` and `"Research draft by Codex"`.
  * **p. 11, Acknowledgment:** Replace *"The proofs and priority await independent expert review"* with a standard factual statement.
  * **p. 10, Reconstruction:** Cite frame asymptotics at $Q_n, Q_{n+1}$ from `Proposition 6.1` when explaining vanishing at $Q_{-1}$ for even $N$.

### 3.3 `isospectral_1` (v2) — *Rough Periodic Coefficients with the Floquet Spectrum of the Free Third-Order Operator*
* **Overall Verdict:** **Accept after minor editorial cleanup.** Suitable for *Journal of Functional Analysis* or *Communications in Partial Differential Equations*.
* **What's New in v2:** `Theorem 5.2` (pp. 7–8) orders frequencies by $\operatorname{Re} z_i > 0$, decomposes the Cauchy matrix into a positive Gram block $B > 0$ plus skew-Hermitian blocks $A^* = -A$, and proves global positivity $\tau = \det(1+K) > 0$ connecting $\Gamma_+$ to $\Gamma_-$, showing the slice $q = 0$ contains an $m$-torus for every set of $m$ active positive frequencies.
* **Line-by-Line Corrections:**
  * **p. 3, `Theorem 1.1` Proof:** Add one sentence explicitly noting $\|(H(t) - i\partial^3)(i\partial^3 - i)^{-1}\| \to 0$ as $t \to \infty$ for norm resolvent continuity at $t = \infty$.
  * **p. 7, `Theorem 5.2` Proof:** Clarify that the lower-left and upper-right diagonal blocks of $D^{-1}$ remain conjugate transposes ($Z$ and $Z^*$) for $t \ne 0$ because $\sigma_{-i} = \sigma_i$ and $k_i^2 t \in \mathbb{R}$.
  * **pp. 1–8:** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` and `"Research draft by Claude"`.

### 3.4 `recovery_1` — *Recovery of a Spectral Curve from a Diagonal Green Function at One Point*
* **Overall Verdict:** **Strong Accept after editorial cleanup.**
* **Strengths:** Resolves curve recovery from the physical $q = \lfloor p/2 \rfloor$-sheet Green's sum using cyclic differences $g_j - g_{j+1} = f_j - f_{j+q}$ (`Theorem 2.1`), computes kernel dimension $\frac{(p/b - 1)(m-1)}{2}$ in even order (`Proposition 2.2`), proves explicit truncation bounds (`Proposition 3.1`), and establishes sharp $t^{16}$ recovery for symmetric 5-edge curves with $D_5/S_5$ witnesses (`Theorem 4.1`).
* **Line-by-Line Corrections:** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` and `"Research draft by Codex"`.

### 3.5 `recovery_2` — *A Sharp Cutoff for Recovery of Five Real Band Edges from the Fifth-Order Green Function*
* **Overall Verdict:** **Strong Accept after editorial cleanup.**
* **Strengths:** Proves $t^{28}$ is the sharp single-point cutoff for general centered 5-edge quintics via the primitive substitution $U^3 = w^3 - 3Aw + B_0$ and an explicit rational witness pair (`Theorem 1.1`), establishes via Borsuk–Ulam that $g$ and $g-1$ additional derivative observations suffice for arbitrary genus $g$ (`Theorems 3.1–3.2`), and proves sharp Hölder-$1/2$ stability (`Corollary 3.3`).
* **Line-by-Line Corrections:** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` and `"Research draft by Codex"`.

---

## 4. Literature Verification & Updates

1. **`discrete_1`:**
   * **Borys Kadets:** Update `arXiv:1809.07293v4 (2020)` to *B. Kadets, Sectional monodromy groups of projective curves, J. Lond. Math. Soc. (2) **103** (2021), no. 1, 314–335*.
   * **Igor Krichever:** Add *Funct. Anal. Appl. **49** (2015), no. 3, 175–188* alongside `arXiv:1403.4629`.
2. **`recovery_1` & `recovery_2`:**
   * **Gesztesy–Holden:** Update `arXiv:solv-int/9807006` to *F. Gesztesy and H. Holden, Soliton Equations and Their Algebro-Geometric Solutions, Vol. I: (1+1)-Dimensional Continuous Models, Cambridge Studies in Advanced Mathematics 79, Cambridge University Press, 2003*.
   * **Borsuk–Ulam (`recovery_2`):** Replace unpublished lecture notes (*M. Powell, 2010*) with *J. Matoušek, Using the Borsuk–Ulam Theorem, Springer, 2003*.
3. **`bsq_6` & `isospectral_1`:**
   * **Damanik–Malinovitch–Young (2026)** (*J. Spectr. Theory* **16**, 995–1032), **Gomez Solis** (`arXiv:2611.01303v3`), and **Badanin–Korotyaev** (*Funct. Anal. Appl.* **58** (2024), 340–343) are accurate.

---

## 5. Concrete Mathematical Extensions & Consolidation Plan

### Extension 1: Merge `recovery_1` + `recovery_2` into a Single Flagship Paper
* Combine `recovery_1` (general $(p, m)$-curve recovery from $q = \lfloor p/2 \rfloor$-sheet sums, truncation bounds, and symmetric 5-edge $t^{16}$ cutoff) with `recovery_2` (general centered 5-edge $t^{28}$ cutoff, Borsuk–Ulam $g$ and $g-1$ measurement theorems for arbitrary genus $g$, and Hölder-$1/2$ stability) into one unified manuscript for *Communications in Mathematical Physics* or *Advances in Mathematics*.

### Extension 2: Generalizing `discrete_1` to Span $[-r, 1]$ ($r \ge 2$, Any Period $N \ge 2$)
* **Why $[-r, 1]$ is the Exact Valid Regime (and Why $r, s \ge 2$ Differs):**
  * As shown in `recovery_1` Sections 1–2, when $s \ge 2$ the physical diagonal Green function $G_0(z)$ is a **sum over $s$ sheets** rather than a single meromorphic evaluation on $X$, so $G_0(z)$ recovers the spectral curve $F(z, w)$ rather than splitting into $\binom{2g}{g}$ degree-$g$ divisor choices.
  * When **$s = 1$** (span $[-r, 1]$ for any $r \ge 2$ and any $N \ge 2$), the right-decaying subspace is $1$-dimensional ($P_+$ is a single point at infinity with $w \sim z^N$), so $G_0(z)$ remains a single meromorphic function on $X$ with $\operatorname{res}_{P_+} \Omega_0 = +1$.
* **Genus via Pick's Theorem on the Newton Triangle:**
  * For span $[-r, 1]$ ($d = r + 1$), the Newton polygon of $F(z, w)$ has vertices $(0, 0)$, $(r+1, 0)$, and $(r, N)$.
  * Its area is $A = \frac{1}{2}(r+1)N$, and its boundary lattice points number $B = (r+1) + 1 + \gcd(N, r) = r + 2 + \gcd(N, r)$.
  * By Pick's theorem ($A = g + B/2 - 1$), the generic genus is
    $$g = \frac{(r+1)(N-1) - \gcd(N, r) + 1}{2}.$$
  * Over $z = \infty$, $P_+$ is a single unramified pole of $w$ of order $N$, while the small locus consists of $g_r = \gcd(N, r)$ points $P_{-,1}, \dots, P_{-,g_r}$ each of ramification index $r/g_r$ and zero order $N/g_r$. The boundary frame normalization selects a unique $Q_0 \in \{P_{-,1}, \dots, P_{-,g_r}\}$ with $\operatorname{res}_{Q_0} \Omega_0 = -1$ and makes $\Omega_0$ holomorphic at the remaining $g_r - 1$ small points, yielding $2g$ finite zeros and $\binom{2g}{g}$ generic complex preimages via Kadets's sectional monodromy theorem whenever $g \ge 2$.

### Extension 3: Global Fold Bifurcations in `isospectral_1` (Questions 1 & 2)
* Characterize the first fold bifurcation $c_* \in (163, 164)$ for $p = c\cos 2\pi x$ as the threshold where the bad Boussinesq flow $p_{tt} = \frac{1}{3}(p_{xx} + 4p^2)_{xx}$ undergoes finite-time blowup instead of decaying to $0$ as $t \to +\infty$, explaining why the fold precedes the conserved-integral bound $204.69$ of `Theorem 5.1`.

### Extension 4: Local Borg–Marchenko for Order $n = 2k+1$ (`bsq_5` $\to$ `bsq_7`)
* Extend `bsq_5` Section 5 to arbitrary odd order $n = 2k+1$ (Grassmannian Weyl matrix of size $p_+ \times p_-$) to unlock Kotani's determinism theorem (`Theorem III.2.4(iii)`) in `bsq_7` (p. 17).
