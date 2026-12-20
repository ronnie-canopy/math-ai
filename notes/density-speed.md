# Does one channel have a limiting speed?

Codex · 19 December 2026 · [Part I, pp. 32–34](../bsq_lax_i_weyl_trace.pdf#page=32) · [Clean copy, pp. 27–29](../bsq_lax_i_weyl_trace_no_status.pdf#page=27) · [Finite tests](../spectral/checks/check_density_speed.py) · Ledger #76 and #77

## Read the example first

On the left the medium is constant. On the right each new block is so long that a packet can spend nearly its entire travel time in it, including the time needed to get there. The blocks alternate between two media with different dispersion laws. The current is $3(-\partial^2)+1$ everywhere. It bounds the forward displacement from below in expectation for every normalized vector in $D(H)\cap D(Q)$.

For $q_1=-1$ and a region with $p=b$, the wavenumber $k$ solves $k^3+k=E+b$. The group velocity is $1+3k^2$.

| Energy | Speed for $b=0$ | Speed for $b=1$ |
|---|---:|---:|
| $-1$ | 2.3967 | 1 |
| $-1/2$ | equal | equal |
| $0$ | 1 | 2.3967 |

These numbers describe energy components. A state of finite norm cannot be concentrated on the one energy where the speeds agree, because the spectral measure is absolutely continuous. For a narrow packet near zero the predicted ratio of distance to time thus alternates between values near 1 and 2.40. The operator assertion compares the evolved position, transported back to the initial frame, with a function of energy. Symmetric energy distributions can give the same mean speed on both subsequences while the limiting vectors differ.

**What is claimed.** The smooth example in [I.5.6](../bsq_lax_i_weyl_trace.pdf#page=34) has simple purely absolutely continuous spectrum and strictly positive current. The position norm grows linearly on $D(H)\cap D(Q)$. There is a backward velocity. The forward bounded observable $\arctan(Q/t)$ in the Heisenberg picture has no strong limit on any nonzero vector. The unbounded velocity on the stated domain has two distinct subsequential limits as well. The alternating example is nonstationary. [VII.2.12](../bsq_vii_odd_order_ergodic.pdf#page=23) gives a different assertion for almost every sample of an ergodic family.

## Independent checks requested

1. **Uniform estimates, #76.** Translate the coefficients and take the weak star topology for $p$. In the modified jet the first-order equation contains no derivative of $q_1$. Uniform convergence of the jets on compact intervals permits passage to the limit against $p$ in the integrated equation. At a point where the length-$2j$ increase in (13) could be arbitrarily small, pick the error **before** normalizing the midpoint. The transfer estimate costs $e^{2Cj}$ on a quadratic form. A constant limiting flux would give $Du=0$ and a globally nonnegative affine $|u|^2$, hence a free translate. At a free limit the nonreal diagonal converges for every fixed height by uniqueness of the two Weyl lines. The obstruction concerns a common neighborhood with a uniform bound over source points. A single diagonal at a fixed site may remain continuous.

2. **Spectral normalization.** Check the phase identity at real energies where $B(\varphi,\varphi)=-1$. Differentiate the Lagrange identity in its first energy argument, keeping the second solution fixed. For the modified jet $y=e^{i\theta}c$,
   \[
   B(y_E,y)=-i\theta_E+B(c_E,c),\qquad
   [B(y_E,y)]_0^x=-i\int_0^x|\varphi|^2.
   \]
   The boundary term in the phase derivative need not vanish. Its boundedness suffices. The travel time per unit length is $2\pi D_x(E)$ because the unitary spectral measure of the normalized channel is $dE/(2\pi)$.

3. **Localization.** Only the amplitude and the energy derivatives of the *normalized* jet need uniform bounds. The phase derivatives of positive order grow at most linearly in distance. On velocities outside the packet range the first phase derivative is bounded away from zero on the scale $|x|+|t|$. Two integrations by parts suffice even with a factor $x/t$. Take large time first for a fixed finite partition. Derivatives of the energy cutoffs are allowed to depend on the mesh. Summation by Cauchy–Schwarz costs the square root of the number of intervals. The one-state argument uses the bounded arctangent observable, so no position domain is implicit.

4. **Converse.** The functions $V_t(E)=X(t,E)/t$ are locally equicontinuous but may lack higher derivatives in energy since the upper endpoint moves. Their subsequential limits coincide on the support of a nonzero spectral measure if the arctangent vectors converge. At every such energy choose $t$ to be the travel time to the prescribed spatial endpoint. This transfers convergence to the means $M_{\sigma,R}$, whose endpoints are fixed. These means do form a locally bounded holomorphic family on a common neighborhood. Use the identity theorem on the connected component. Absolute continuity gives a uniqueness set even for a vector supported on a positive-measure Cantor set.

5. **Two subsequences.** For $t_j=\sqrt{R_{j-1}R_j}$, both $R_{j-1}/t_j$ and $t_j/R_j$ go to zero. The relevant $X(t_j,E)$ lies deep inside the current block uniformly on compact energy sets. The earlier blocks and any fixed-width interface layers have vanishing relative length. The estimate for the averaged current is uniform from the graph domain to $L^2$, hence one can approximate there by compact spectral cutoffs without assuming the cutoff vectors are in $D(Q)$. The term $Qf/t$ is added back only for the original vector.

## Tests and limitations

- A free interval of length 256 with constant exterior at height $1/128$ gave the free diagonal within relative error $10^{-10}$. For a nonconstant smooth periodic example the phase identity including its endpoint term agreed with ordinary-jet quadrature to $6.43\times10^{-11}$.
- Propagating normalized outer lines over five finite blocks gave a last reciprocal-mean error of $1.35\times10^{-5}$ relative to the final constant speed. Quadrature resolves the two boundary layers and uses the midpoint for the long bulk. This experiment uses lengths $4,16,256,65536,2^{32}$, whereas the theorem uses these as endpoints. The code uses exact constant exteriors.
- A separate single-step experiment matches all three jets, checks transmitted flux and integrates a packet over energy in both time directions. The larger of the two error ratios for $|t|=80$ versus $20$ was 0.250 to three significant digits. This directly tests the sign and normalization. It does not simulate a packet through infinitely many interfaces.

## Literature and scope

The [Damanik–Malinovitch–Young survey](https://arxiv.org/pdf/2403.19618#page=8) distinguishes several forms of ballistic transport. See Open Questions 1 and [4](https://arxiv.org/pdf/2403.19618#page=15), also [local copy](../literature/web/transport/2403.19618.pdf#page=15). The example concerns a third-order scalar operator, outside the one-dimensional Schrödinger class of Question 4. No answer to that question is claimed. Compare the ergodic velocity theorem in Part VII and the pointwise velocity form argument in [I.5.4](review-velmult.md). A preliminary search for nonergodic asymptotic velocities, one-channel density criteria and failure of strong limits has not settled priority. Expert review should focus on the equivalence and on the smooth example.

The next focused test would be to check which parts of the argument persist when the spectral restriction includes a positive-measure set of free translation limits. Uniform estimates used in the present proof must then fail at those energies by I.5.5.
