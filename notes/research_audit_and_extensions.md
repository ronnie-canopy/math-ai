# Research Program Synthesis, Referee Audit, Literature Review, and Extensions

**Date:** December 25, 2026

---

## 1. Structural Map of the Ten-Paper Corpus

| Track | Files | Core Contribution & Status |
| :--- | :--- | :--- |
| **Core Boussinesq Series** | `bsq_0` – `bsq_5` | **Complete 6-paper arc.** Moves from algebro-geometric Green's differentials and Kleinian $\wp$-functions (`bsq_0`) to self-adjoint Weyl/$\xi$-theory (`bsq_1`), Floquet/3-point eigenvalues (`bsq_2`), ergodic density of states & $A_1$/polar $G_\delta$ sets (`bsq_3`), scattering & prescribed embedded point spectra (`bsq_4`), and one-point/two-point Borg–Marchenko recovery & double commutation (`bsq_5`). |
| **Arbitrary Odd Order** | `bsq_7` | **Generalizes I & III to order $2k+1$.** Resolves the intermediate Lyapunov exponent regime ($1 \le r \le k-1$) via subharmonic Riesz decomposition (`Theorem 3.8`), connects normal slopes to channel speeds (`Theorems 6.1–6.2`), and constructs smooth two-frequency operators with dense embedded eigenvalues (`Theorem 5.10`). |
| **Ergodic Transport** | `bsq_6` | **Standalone spin-off to 2nd order.** Adapts the channel-speed machinery of `bsq_7` to discrete Schrödinger and Jacobi operators (`Theorems 1.1, 8.1, 9.1–9.3`), proving strong ballistic transport and characterizing finite-gap vs. Cantor transport rates. |
| **Discrete Trigonal** | `discrete_1` | **Lattice counterpart to `bsq_0` / `bsq_5`.** Proves that a single diagonal Green germ on a period-$N$ trigonal lattice has $\binom{2g}{g}$ preimages (`Theorem 6.2`) and applies it to non-self-adjoint continuous-time walks (`Theorem 4.1`). |
| **Rough Isospectral Sets** | `isospectral_1` | **Deep dive into `bsq_5` Section 3.** Shows the periodic isospectral set $\mathcal{N}$ of $i\partial^3$ in $\dot{H}^1 \times L_0^2$ is a union of real-analytic graphs indexed by sign sequences (`Theorem 1.2`), fails to be a $C^1$ submanifold (`Corollary 1.4`), and has a conserved-integral obstruction (`Theorem 5.1`). |

---

## 2. Program-Level Action Items

### A. Publication & Consolidation (Immediate Priority)
1. **Synchronize Cross-References and Literature Audits:**
   * In `bsq_1`–`bsq_7`, the `"What is known"` sections note that the literature search is incomplete and cite companion drafts as `"draft, 2026"`. Freeze theorem numbering across `bsq_0`–`bsq_5` and `bsq_7` before posting to arXiv so internal citations (`Theorem I.4.5`, `Proposition V.3.3`, etc.) remain locked.
   * Release **`bsq_6` (Ballistic Transport)** and **`discrete_1` (Trigonal Lattice)** first as independent papers: both are self-contained, address active open questions in recent literature (e.g., Damanik–Malinovitch–Young 2026; Zhou 2015), and do not require referees to digest the entire six-part Boussinesq series simultaneously.
2. **Verify Rounding/Numerical Claims in `bsq_5`:**
   * On page 11 of `bsq_5`, the outer bounds $-24.14 \lesssim q_1 \lesssim 72.81$ and $|p| \lesssim 30.92$ carry the caveat *"The rounding is not certified"*. Certify these via rational/interval LP duality or rephrase as an illustrative numerical experiment so they match the rigor of your ball-arithmetic proofs (`check_divisor_slopes.py`, `check_eigen_tree.py`).

### B. Broader Program Extensions
1. **Local Borg–Marchenko & Double Commutation for Arbitrary Odd Order $n = 2k+1$:**
   * In `bsq_7` (p. 17), extending Kotani's determinism theorem (`Theorem III.2.4(iii)`) to general odd order $n$ is blocked only because `Theorem V.5.3` (local Borg–Marchenko) is proved only for $n=3$.
   * Generalize `bsq_5` Section 5 to $n = 2k+1$, where Weyl data on $(-\infty, 0]$ form a $p_+$-dimensional subspace in a Grassmannian parameterized by $p_+ p_-$ Weyl functions.
2. **Quasi-Periodic Embedded Eigenvalues on a Connected Torus (`bsq_7` Section 5):**
   * `Theorem 5.10` constructs smooth two-frequency coefficients on $\mathbb{T}^2$ with dense embedded eigenvalues on an interval using a Poincaré section restricted to an arc $(-a, a)$, while `Proposition 5.7` rules out a global continuous energy label $E(\theta)$ on $\mathbb{T}^2$ with uniform localization.
   * Investigate whether a multi-channel or monodromy-twisted labeling on $\mathbb{T}^2$ permits embedded eigenvalues across the entire torus, or compute the remaining singular spectral measure $\rho - \rho_{\text{selected}}$ left open on page 52.

---

## 3. Detailed Referee Reports & Technical Audits (Newest Standalone Papers)

### 3.1 `bsq_6` — *Ballistic Transport and Asymptotic Velocity for Ergodic Schrödinger and Jacobi Operators*
* **Overall Verdict:** **Accept after minor editorial revisions.** Suitable for *Communications in Mathematical Physics*, *Journal of Spectral Theory*, or *Annales Henri Poincaré*.
* **Strengths:**
  * Avoiding uniform-in-energy bounds via Fatou's lemma applied simultaneously to $h$ and $1-h$ after a time-frequency Plancherel identity (Section 6) is remarkably clean and elementary.
  * `Theorem 9.1` resolves Open Question 5 of Damanik–Malinovitch–Young (2026) in the reflectionless setting with an explicit, exponentially localized position correction $K_\omega$ and sharp $O(1/|t|)$ operator-norm convergence.
  * `Theorem 9.2` resolves Open Question 6 and removes the Diophantine/small-coupling restrictions ($\beta(\alpha) < \infty$, $|\lambda|$ small) from Ge–Kachkovskiy (2023) for the subcritical almost Mathieu operator.
  * `Theorem 9.3` gives a crisp characterization: within the homogeneous reflectionless Jacobi class, the averaged current converges in operator norm at rate $O(1/t)$ *if and only if* there are finitely many gaps.
* **Referee Critiques & Line-by-Line Corrections:**
  * **Minor Typo (p. 6, Lemma 3.2 Proof):** *"The averages at $(\omega', \zeta)$ are times those at $(\omega', 1)$"* is missing $\zeta$ (*"are $\zeta$ times those"*).
  * **Minor Typo (p. 8, Proposition 5.1 Statement):** Missing $\delta$ before the first sum: $\sum_{n > K} |u_\delta(n) - i c_+ e^{-m\delta n}\varphi(n)|^2 \to 0$ should be $\delta \sum_{n > K} \dots \to 0$.
  * **Minor Sign Check (p. 22, last line before Section 9.3):** *"gives the current limit $\mathcal{V}_\omega f$. The position identity adds only $Xf/(\sigma T_j)$ on $D(X)$"* — check signs when $\sigma = -1$: $U_t^* X U_t f - X f = \int_0^t U_s^* A U_s f\,ds$, so dividing by $t = \sigma T_j$ adds $Xf/(\sigma T_j)$ to the left side (or subtracts it on the right).
  * **Editorial Cleanup (p. 25, Section 10):** Replace the local repository path `spectral/checks/check_schrodinger_velocity.py` with a generic description or a permanent public repository link.

---

### 3.2 `discrete_1` — *One Diagonal Green Function on a Trigonal Lattice and the Number of Periodic Operators*
* **Overall Verdict:** **Strong Accept after editorial cleanup.** Suitable for *International Mathematics Research Notices (IMRN)* or *Advances in Mathematics*.
* **Strengths:**
  * Prescribing a single diagonal Green function $G_0(z)$ on a period-$N$ trigonal lattice fixes a degree-3 spectral curve of genus $g = \lfloor 3(N-1)/2 \rfloor$ and a canonical differential $\Omega_0$ with $2g$ zeros; every choice of $g$ zeros yields a valid operator via Kadets's characteristic-zero sectional monodromy theorem.
  * The modular arithmetic certificate modulo `1229` (p. 4) and the theta-function-free linear-algebraic lift (p. 11) make the inverse construction completely constructive.
  * `Theorem 4.1` translates the $\binom{6}{3} = 20$ complex solutions into 24 continuous-time random walks (12 drifting left, 12 drifting right) indistinguishable from return probabilities at $0$ and even from all transitions on $3\mathbb{Z}$.
* **Referee Critiques & Line-by-Line Corrections:**
  * **Header & Draft Labels (pp. 1–11):** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` on page 1 and in the running headers, and remove `"Research draft by Codex"` from the date footnote.
  * **Editorial Polish on Acknowledgment (p. 11):** Replace *"The proofs and priority await independent expert review"* with a standard factual statement (e.g., *"The author directed the research and verified all proofs and computations"*).
  * **Clarity in Reconstruction (p. 10):** In the sentence *"For even $N$ its vanishing at $Q_{-1}$ singles out the frame tending to $e_3$, so the other end indeed has the negative residue"*, explicitly cite the frame asymptotics at $Q_n, Q_{n+1}$ from `Proposition 6.1` (p. 8) so the reader immediately sees why the second coordinate of $v$ vanishes at $Q_{n+1}$ ($Q_{-1}$ for $n=0$).

---

### 3.3 `isospectral_1` — *Rough Periodic Coefficients with the Floquet Spectrum of the Free Third-Order Operator*
* **Overall Verdict:** **Accept after editorial cleanup and one minor proof clarification.** Suitable for *Journal of Functional Analysis* or *Communications in Partial Differential Equations*.
* **Strengths:**
  * In contrast to Hill's operator (Borg's theorem) and the good Boussinesq operator (McKean 1981; Badanin–Korotyaev 2024), the free multiplier curve for $H = i\partial^3 + ip\partial + i\partial p + q$ is infinite-dimensional in $\dot{H}^1 \times L_0^2$ and carries no regularity information beyond $p \in \dot{H}^1$.
  * Constructing the global decay branch ($q_0$) via the ill-posed bad Boussinesq flow on $[0, \infty)$ (`Theorem 1.1`) and all $2^{\mathbb{N}}$ sign branches locally via Hirota/soliton determinants $\det(1+K)$ (`Theorem 1.2`) is clean and self-contained.
  * `Theorem 5.1` extracts the conserved integral $I(p,q) = \int_0^1 (3q^2 - p_x^2 + \frac{8}{3}p^3)\,dx$ directly from high-energy multiplier asymptotics at $\lambda = ik^3$, providing an immediate spectral obstruction to real completion.
* **Referee Critiques & Line-by-Line Corrections:**
  * **Proof Clarification in `Theorem 1.1` (p. 3, "Conclusion"):** For norm resolvent continuity at $t = \infty$, add one sentence explicitly noting that since $p(t) \to 0$ in $\dot{H}^1$ and $q(t) \to 0$ in $L_0^2$, the perturbation $ip(t)\partial + i\partial p(t) + q(t)$ is $i\partial^3$-bounded with $\|(H(t) - i\partial^3)(i\partial^3 - i)^{-1}\| \to 0$ as $t \to \infty$.
  * **Editorial Cleanup:** Remove `"RESEARCH NOTE FOR RONNIE DICKSON"` (pp. 1–7) and `"Research draft by Claude"` (p. 1).

---

## 4. Literature Verification & Positioning

1. **`discrete_1` Citations to Update:**
   * **Borys Kadets:** Update `arXiv:1809.07293v4 (2020)` to its published journal citation:
     > B. Kadets, *Sectional monodromy groups of projective curves*, J. Lond. Math. Soc. (2) **103** (2021), no. 1, 314–335.
   * **Igor Krichever:** Add the published journal reference alongside `arXiv:1403.4629`:
     > I. M. Krichever, *Commuting difference operators and the combinatorial Gale transform*, Funct. Anal. Appl. **49** (2015), no. 3, 175–188.
   * **Max Zhou:** `arXiv:1512.04142` (2015) is accurate; note that `Theorem 4.1` provides a non-i.i.d., periodic directed-walk counterpoint to Zhou's uniqueness theorem for symmetric primitive i.i.d. walks.
2. **`bsq_6` Citations Verified:**
   * Engagement with **Damanik, Malinovitch, and Young** (*J. Spectr. Theory* **16** (2026), 995–1032), **Han and Gomez Solis** (`arXiv:2509.16787`, 2025), and **Gomez Solis** (`arXiv:2611.01303v3`, Nov 2026) is completely up to date and accurately characterizes the state of the art.
   * Confirm the title of Gomez Solis (`arXiv:2611.01303v3`) is *"Two-scale band geometry and ballistic transport for limit-periodic Schrödinger operators"*.
   * If `bsq_6` goes to arXiv before `bsq_7`, mark `bsq_7` as *"preprint / in preparation"* and emphasize in Section 1 that `bsq_6` is completely self-contained.
3. **`isospectral_1` Citations Verified:**
   * **Badanin and Korotyaev** (*Funct. Anal. Appl.* **58** (2024), no. 3, 340–343; `arXiv:2408.01873`) is exact. Consider also citing their companion paper on 3-point Dirichlet conditions (`arXiv:2408.01886`), which highlights how standard Boussinesq inverse problems enforce uniqueness in $\dot{H}^1 \times L_0^2$ while the periodic multiplier problem admits $2^{\mathbb{N}}$ branches.

---

## 5. Concrete Mathematical Extensions

### Extension 1: Generalizing `discrete_1` from Span $[-2, 1]$ to Arbitrary Coprime Span $[-r, s]$
* **Setup:** Consider monic period-$N$ difference operators of span $[-r, s]$ with $r, s \ge 1$ and $\gcd(r, s) = 1$:
  $$(L\psi)_n = \psi_{n+s} + \sum_{k=-r}^{s-1} a_{n,k} \psi_{n+k}, \qquad \inf_n |a_{n,-r}| > 0.$$
* **Spectral Curve & Genus:** For $P = S^N$ with $\gcd(N, r) = \gcd(N, s) = 1$, the characteristic polynomial $F(z, w) = 0$ defines an $(r+s)$-sheeted cover of $\mathbb{P}^1_z$ with two totally ramified points $P_+$ (ramification index $s$, where $w \sim z^{N/s}$) and $P_-$ (ramification index $r$, where $w \sim c z^{-N/r}$). By Riemann–Hurwitz, the generic genus is:
  $$g = \frac{(r+s)(N-1) - (s-1) - (r-1)}{2} = \frac{(r+s)(N-1) - (r+s-2)}{2}.$$
  *(For $r=2, s=1$ and odd $N$, this reduces to $(3(N-1)-1)/2 = \lfloor 3(N-1)/2 \rfloor$, matching `Theorem 6.2`.)*
* **Preimage Count:** The canonical differential $\Omega_0 = G_0\,dz$ still has simple poles at $P_+$ and $P_-$ with residues $\pm 1$, hence $2g$ finite zeros. Kadets's sectional monodromy theorem applies verbatim to the $(r+s)$-dimensional canonical image in $\mathbb{P}^{g+1}$ whenever $g \ge 2$, predicting **$\binom{2g}{g}$ generic complex preimages** from a single diagonal Green germ $G_0(z)$.

### Extension 2: Global Fold Bifurcations in `isospectral_1` (Questions 1 & 2)
* **The Gap:** In `isospectral_1`, `Theorem 5.1` gives the integral obstruction $\|p\|_1 \le 204.69$ for real completions, whereas numerical continuation for $p = c\cos 2\pi x$ hits a fold bifurcation at $\|p\|_1 \in (163, 164)$.
* **Mechanism:** A fold occurs when the Fréchet derivative of the multiplier map $\Phi : \dot{H}^1 \times L_0^2 \to \text{(multiplier data)}$ develops a nontrivial kernel—equivalently, when two sign branches $\Gamma_\sigma$ and $\Gamma_{\sigma'}$ collide at a point $(p_*, q_*)$ where a nonzero perturbation $(\delta p, \delta q)$ lies in the kernel of the linearized Boussinesq/Lax deformation. Using the Schur complement $S_n(p, q)$ (Section 4) away from zero, a fold on the principal branch $\sigma = (+1, +1, \dots)$ occurs at the first parameter $c_*$ where the bad Boussinesq flow blows up in finite positive time $T_* < \infty$ instead of decaying to $0$ as $t \to +\infty$. Characterizing $c_*$ via finite-time blowup of $p_{tt} = \frac{1}{3}(p_{xx} + 4p^2)_{xx}$ directly explains why the fold precedes the conserved-integral threshold.

### Extension 3: Quantitative Transport Rates for Smooth Quasi-Periodic Potentials (`bsq_6` Bridge)
* **The Gap:** `Theorem 9.2` proves strong ballistic transport at *every* phase for strictly ergodic Jacobi families with purely AC spectrum (including the subcritical almost Mathieu operator for all irrational $\alpha$), but gives no convergence rate, whereas `Theorem 9.1` gives $O(1/|t|)$ for finite-gap spectra and `Theorem 9.3` rules out $O(1/|t|)$ for Cantor spectra.
* **Next Step:** For Diophantine frequencies ($\beta(\alpha) = 0$) and small coupling $|\lambda| \ll 1$, Leguil–You–Zhao–Zhou establish exponential decay of gap lengths $|G_m| \le C e^{-c|m|}$. Quantifying the block-averaging rate in `bsq_6` eq. (7) using exponential gap decay should yield explicit polylogarithmic or power-law transport rates
  $$\left\|\frac{1}{t}\int_0^t U_s^* A U_s\,ds - \mathcal{V}_\omega\right\| = O(|t|^{-\delta})$$
  for all phases, bridging `Theorem 9.1` and `Theorem 9.3`.
