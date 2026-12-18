# Publication review of the six Boussinesq manuscripts

17 December 2026. Targeted second reading against the saved ChatGPT review and the entries in notes/history.md headed “outside review” and “the research proposals”. This is a review of selected arguments, without a full referee audit or a priority determination.

## What changed since the earlier review

The earlier review found the genus-one exception to Proposition 10.6 and asked for a nonspeciality argument. The current text addresses both. It also proposed the finite-window method. Part III now goes much further, through Lemma 4.7 and Theorem 4.8. The main remaining question for a referee is whether every implication in that chain holds under the stated ergodicity and regularity hypotheses.

## A short answer to the two-point question in Section 10.F of the earlier review

**Conditional consequence for Part V.** Fix the first observation and a class in which its fibre consists of finitely many distinct real analytic coefficient pairs on the line. There is a discrete exceptional set outside of which a second observation of the diagonal xi-function distinguishes all candidates. In fact every sufficiently close second point different from the first works. The size of this neighborhood may depend on the first data.

**Proof.** For each two distinct candidates A and B form

    h_AB(x) = (q_1,A(x) − q_1,B(x))² + (p_A(x) − p_B(x))².

This real analytic function is not identically zero. Its zeros are isolated. Their union over the finitely many pairs is locally finite. By the two trace identities in Part I, Theorem 4.4, equality of the second xi-functions almost everywhere in energy implies equality of both coefficient values at that point. Thus any collision lies in the union just described. A small punctured interval about the first point misses that union. If there is just one candidate the union is empty.

**Stronger measurement.** For a fixed fibre, even a single real scalar q_1(x) + b p(x) separates the candidates off a locally finite set for all but finitely many choices of b. For each pair at most one b can make the difference identically zero, since two such choices force both coefficients to agree identically. Apply the same isolated-zero argument. This is a statement about a scalar extracted from spectral data, not one spectral energy.

**Scope and next test.** Apply first to the eight candidates in the example following Theorem V.3.4. Verify the real analyticity of the background and transformed coefficients, including nonvanishing of transformation denominators along the real line. Retain the nonvanishing assumptions on the observed eigenfunctions in V.3.4(iv). For the example, bound the smallest pairwise separation at a specified second point by interval arithmetic. The argument gives no uniform stability near the first point and says nothing about arbitrary smooth infinite fibres. This is a proposed corollary for review, kept outside the manuscripts.

## What to send for expert review

Start with the [proof map and fifth-order example](part-iii-guide.md), then read III.4.8 and III.4.9. The upper bound comes from III.4.1(iv). For the lower bound read III.4.4, the splitting in III.4.5(i), III.4.7 and then III.4.8. The conditional monotonicity argument in III.4.6 can go in an appendix. The alternate boundary proof following III.4.8 bypasses both III.4.7 and the derivative formula for w. Ask a reader specifically to check the equality between full and restricted exterior-power exponents and the rank formula at the boundary. A computation at orders five and seven cannot verify these steps.

A second independent reading target is IV.2.6. The difficult input is simultaneous control at a prescribed length. Check the passage from a dense reachable set to exact reachability in IV.2.4 and the annihilator argument in IV.2.5 before relying on the local perturbation argument. Keep the zero-energy exclusion and absence of a uniform coefficient bound prominent in the abstract.

## Manuscript decisions and citation checks

* **Curves, Green's functions and sigma functions.** Theorem 6.3 now derives the projector error by a weighted integral equation. For the real-curve counterexample, put the precise conjecture versions, homology basis, interval enclosures, tail bound and noncancellation at the pole together in a reproducibility appendix. The manuscript distinguishes the preprint and journal numbering near the end. A reader should see the distinction at the first mention. Independently reproduce the certificate before submission.
* **Part I.** The local Borg–Marchenko proof now uses the Hermitian part of the evolution matrix. Eigenvalues of a varying matrix alone would not justify a norm bound. Compare the exact ray, the two Weyl coordinates and the allowed polynomial loss with the higher-order inverse literature. Keep the formal one-coordinate calculation separate from any assertion of nonlinear nonuniqueness.
* **Part II.** The cutoff in II.5.3(ii) depends on the truncation order. Rouché gives existence and uniqueness, and the derivative estimate controls displacement. The earlier review already checked the constant example. The paper now gives its exact radical and handles collisions by divided differences. Equation (1.13) of [Andrey Badanin and Evgeny Korotyaev, 2019](https://arxiv.org/pdf/1903.07411#page=3) contains the disputed term. Compare the published text and any erratum before alleging an error in the journal. The added [2024 reference on divisor asymptotics](https://arxiv.org/pdf/2409.10988#page=1) concerns small coefficients and norming constants. Only its scope was checked here.
* **Part III.** Stationarity suffices for the window sum. The proof now explains domination, the boundary estimate and the order of the almost-everywhere statements. Separate the whole-line multiplicity claim from half-line exit-space results. The older literature gaps recorded in CLAUDE.md remain open.
* **Part IV.** Local persistence now follows from a monotone real component of the null-line coordinates. This avoids treating a complex determinant as a real local coordinate.
* **Part V.** The square-integrability argument in V.3.4 now averages the solution directly before taking the norm. The singularity of order one half is locally integrable. Emphasize the distinction between finite ambiguity in the specified class and infinite ambiguity among general bounded smooth coefficients.

Before circulation, remove research diary material from the reading copies, keep mathematical limitations in the main text, and give each spectral part a short list of precisely stated inputs from its companions. Freeze a consistent set of PDFs and source files together. No external sharing has been done.

## Part III follow-up on spectral weights

Theorem III.4.10 supplies a candidate answer to the multichannel question. The proof first uses the existence of the density and its covariance to obtain the spatial means. The reconstruction itself uses only the real-energy solutions and their flux. It does not solve an inverse problem from a single subspace of jets at one point.

### Referee check of III.4.10

I found no counterexample or need for an extra uniform separation assumption in the limiting argument. This is an internal proof review. It relies on the preceding rank and covariance results. A separate referee should check the chain from III.3.4 through III.4.9.

| Possible objection | Check in the revised proof |
|---|---|
| Using the unknown density to compute itself | III.3.4 and III.4.9 already give a covariant positive matrix and its range. Factoring it proves the existence of spatial means. The reconstruction works in any basis by congruence. |
| The unitary extension might fail to be ergodic | The conditional expectation form of Birkhoff suffices. The transformation and its inverse have the same invariant sets. Conjugation by the initial unitary cancels, and the strictly positive smallest eigenvalue of the unit-interval Gramian gives a strictly positive conditional expectation almost surely. |
| The solution could leave the central subspace at large distances | The revised quotient includes the squared projected norm in its denominator, so it is bounded by two for every realization. A sequence of unit vectors with bounded endpoint jets must approach the intersection of the two nonpositive flags. This is where the estimate with right singular projections before III.2.2 matters. A pointwise estimate for a single fixed vector would be insufficient. |
| The estimate might effectively assume a uniformly bounded projection | Its only integrated cost is the trace of K times a locally bounded amplitude factor. That trace is integrable by the one-sided local estimate and the diagonal Herglotz bound. There is no integral of the projection norm. |
| A constant from variation of parameters could grow exponentially | The proof keeps N fixed while ε tends to zero. The resulting upper limit is bounded independently of N. Only at that point is dominated convergence applied in N. |
| A null set might depend on the direction or basis | There are countably many windows and two signs. The means are established for matrices and transform by congruence. The formulas are measurable without a simultaneous choice of individual eigenvectors. |
| A sign error could select opposite fluxes | With x = −σt/ε and energy E + iσε the mixed identity has the same minus sign for both half-lines. The limit obeys J a′ = −M a. A single diagonal subsequence works on every compact time interval, giving a global square-root growth bound that excludes the negative b modes. |

The new test checks the projected evolution directly, in addition to checking the final density. It uses constant and periodic coefficients with separated multipliers. The exact ill-conditioned projection check is algebraic. Neither example models an ergodic family with arbitrarily small angles along a single orbit. The proof of the almost sure limit is analytical.

### What to emphasize in a submission

The strongest candidate for a contribution in III.4.10 is the passage from a mixed Lyapunov spectrum to a normalized density on the zero-exponent subspace. Averaging transported forms to select Weyl spaces has a clear precedent. [Johnson, Novo and Obaya, Section 3](https://doi.org/10.1017/S0308210500000573) start with a positive definite invariant metric on the entire real Hamiltonian system. Their equation (3.2) is a symmetric spatial mean. Their limiting planes come from the spectrum of the symplectic matrix times this mean. They prove radial convergence in the base-space L¹ norm, which III.4.10 does not assert.

Why can’t we apply that method just on the center? Even if the real-energy transfer preserves the moving space Z, the transfer at E + iε can excite directions outside it. Projecting the perturbed equation gives an extra term. III.4.10 estimates its accumulated contribution over distances of order 1/ε. This is the step to ask a specialist to compare with other results on systems with unequal indices.

For the boundary equality cite [Ge, Jitomirskaya and You, Theorem 7.4(3)](https://arxiv.org/pdf/2609.15812#page=50). Their Theorem 1.3 concerns the related reduction to rotations. The scalar Weyl theory in [Eichinger, Lukić and Simanek, Theorem 1.8](https://arxiv.org/pdf/2108.01629#page=8) gives a precedent for rescaling transfer matrices in two dimensions. None of the statements checked directly supplies the odd-order mixed case. The [literature log](literature.md) identifies the limits of this search.

### Green function profile in III.4.11

The corollary gives a way to observe the individual spectral weights through the spatial distribution of the resolvent at small imaginary part. The key check is equality of the total limiting norms. The flux identity accounts for all the mass, including the possibility of radical terms at the source. Their self-pairing is zero. A local approximation alone would allow an undetected contribution at much larger distances.

For independent review, check the upper-half-plane signs on the two sides of the source, and the use of Cauchy–Schwarz with the exponential tails of the comparison function. In the single-channel case the limiting mass must vanish on one side. The finite-height Green function can still be nonzero there. The proof of III.4.11 alone gives no dynamical limit or rate. III.4.12 supplies a separate argument for physical time.

### Theorem III.4.12 and the case for a separate transport result

The most direct test of the density calculation is a prediction about dynamics. With the manuscript’s convention the asymptotic velocity on the absolutely continuous subspace is −b. For the third-order operator a packet supported on the multiplicity-one region moves to the right in the distributional sense stated after the theorem. This supplies a precise version of the physical motivation in the introduction.

| Point to audit | How the proof handles it |
|---|---|
| The Green function was proved for a point source and the upper half-plane | Outside the support of a compact source, continue each homogeneous solution to zero. The left projection at the lower energy is the complement of the flux adjoint at the upper energy. This gives coefficient iσ g_j / abs(b_j) on the channels with σ h b_j negative. |
| Compact support can be lost under projection onto the absolutely continuous subspace | First obtain the formula for g. The singular remainder has vanishing scaled resolvent norm at almost every energy, but its integrated squared norm remains π times the singular mass. Integrate only after replacing g by its absolutely continuous projection. |
| Interchanging a limit with the energy integral | Use Fatou for a test between zero and one and for its complement. Unitarity gives exactly the same total for the candidate limit and the original expression. |
| Time averaging may hide oscillations | Use all positive rates with a fixed position scale. The graph norm controls the commutator uniformly in that scale. The positive weights in the revised proof concentrate at time one and yield the individual-time conclusion. |
| The position measurements need not preserve the absolutely continuous subspace | Polarization within it gives matrix elements against the candidate limit. Testing the squared modulus gives the entire ambient norm, which rules out loss to its orthogonal complement. |
| Large position tails | Bound the mass outside RT up to time T by an initial tail and a term of order 1/R. Interpolation with the uniform Sobolev bound of order n controls the derivatives through order n−1 in the current. |
| The position operator is unbounded | Keep the bounded-test result, the current result on D(H), and the position result on D(H) intersected with D(Q) separate. All are restricted to the absolutely continuous subspace. Density of this last intersection there is not assumed. |

A reader can audit the dynamical argument independently by taking III.4.10 and the scaled half-line estimates in III.4.11 as inputs. The earlier rank and splitting arguments still require independent review. The tests for a fixed wave packet use free and periodic examples. The quasiperiodic check below varies the packet width. None settles the general ergodic case. For a submission, compare the scope of the dynamical argument with the sources in the [literature log](literature.md) before making any priority claim.

### Adversarial review of III.4.12

I found no contradiction to the stated theorem in this review. I checked the time and half-line signs, the two uses of projection, the removal of the time average and the domain requirements. I also traced the use of the singular subspaces, finite-window inequality, nonreal splitting and the integrated boundary argument in III.4.8–10. This is an internal review and depends on the preceding spectral theory.

Three tempting shortcuts fail.

1. **Convergence of every exponential average alone.** Let F_N(s) = max(1 − N|s−1|, 0). Its integral against any fixed decaying exponential is at most 1/N, yet F_N(1) = 1. The commutator bound rules out these spikes for smooth tests and energy-truncated vectors. The new proof combines the known exponential averages using powers of 2^(−s)(1−2^(−s)), which has its unique maximum at 1. First let T tend to infinity at fixed power, then increase the power. A power depending on T would require a uniform estimate the proof does not give.
2. **Discarding singular spectrum after integrating over energy.** A single atom of mass one produces δ/((E−E₀)²+δ²). This tends to zero almost everywhere while its integral stays π. The norm identity used with Fatou needs the projected source. Compact support is used on the original source before this projection.
3. **Replacing the unbounded position observable by a bounded one without a tail argument.** Unit mass minus 1/N² at zero and 1/N² at N converges weakly to a point mass at zero while the second moment stays one. In III.4.12, the cutoff of the current controls derivatives through order n−1. Interpolation gives an explicit bound of order R^(−1/(2n)) after taking the upper limit in time. This is a bound in the cutoff radius and gives no rate of convergence in time.

The independent third-order check following III.4.12 has a separate proof. The exact coordinate identity produces three solutions, and the bounded correction to position cancels the first derivative of the envelope. A prescribed energy can belong to the exceptional set in III.4.12. The check therefore derives the speed directly at zero and makes no inference from an almost-everywhere claim at that point. The numerical test varies width and duration together. The general theorem still requires independent expert review, especially the link from III.4.8 to the almost sure mean and the projected half-line estimates in III.4.10.
