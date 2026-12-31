# How the papers read · 27 December 2026

**Editorial verdict from Codex. Partial revision.** Paper I now gives the reader a reason to care about the signature of the Lagrange form. IV has an excellent explanation of the control problem, ten pages into the paper. V and VII still open with directions for navigating the series. The next edit should bring the best mathematical explanations forward and cut the material they replace. Leave the authorship, responsibility and independent review disclosures intact.

I screened the extracted text of all 21 current reading PDFs and checked selected passages against the sources, including Claude's revised I. The detailed comparisons below concern the 14 Boussinesq papers. Page numbers count from the first PDF page. This was an editorial review. It gives no new verdict on proofs or priority.

## 1. What a reader sees

The Boussinesq PDFs passed a search for exposed status paragraphs, unfinished literature searches, internal paths such as `spectral/checks` and unresolved double question marks. Acknowledgments still disclose how the work was done. Keep those separate from the mathematical exposition. The six-paper Gemini report places the Borg discussion in I. It now belongs in V. Copying the report's suggested priority paragraphs by theorem number would introduce errors. For each comparison, give the earlier theorem's hypotheses and the precise change here, after checking the source.

Twelve of the fourteen introductions have a bold “Results.” heading followed by an enumeration, sometimes after notation. I and VI are the exceptions. A list is useful when readers need to choose among independent theorems. The problem in V is that the abstract, the list and the opening of the relevant section repeatedly tell the reader what was proved, while the explanation of how the data lose information comes late.

**I, pp. 1–2.** Keep the new opening. The calculation on a plane wave explains the change from second to third order. Two small edits would make it more precise. For the free equation say “The group velocity \(3k^2\) is positive except at \(k=0\).” Replace “one wave to the right is left over” and the literal reflection story with “The conserved form has two negative directions and only one positive direction. Pairing opposite fluxes therefore leaves one negative direction unpaired. The boundary rank formula below makes this count precise.” This avoids assuming the existence of scattering states for arbitrary bounded coefficients.

**VI, p. 1.** The abstract has about 380 whitespace-separated TeX words, including formulas. The main theorem is easy to find, but the abstract goes on to give a proof sketch, applications, an operator identity and two rate obstructions. Keep the speed and the quantifiers prominent. One possible shorter abstract follows.

> For an ergodic discrete Schrödinger operator with bounded potential, how fast do states in the absolutely continuous subspace travel? For almost every realization the time-averaged velocity converges strongly on this subspace to a self-adjoint operator with trivial kernel. At almost every energy where the Lyapunov exponent vanishes, the two velocities are \(\pm 1/(\pi k'(E))\), where \(k\) is the integrated density of states. Thus the density of states determines the speed in each of the two propagation directions identified by Breuer, Ryckman and Simon. The proof uses spatial averages of Weyl solutions at individual energies and requires no estimate uniform in energy. For continuous strictly ergodic lattice families the convergence holds on the absolutely continuous subspace at every phase, even in the presence of singular spectrum. We also treat Jacobi matrices and continuum Schrödinger operators.

Retain the continuum domain condition, examples and rate theorems in the introduction. If the rate dichotomy is the intended headline, give it a separate sentence with the precise norm and hypotheses.

## 2. Which papers can be read independently?

I counted uses of reference commands with an imported label prefix in the TeX after excluding status blocks and full-line comments. Repeated citations count repeatedly. The numbers measure interruptions, not independent proof obligations.

| Paper | Imported references | What to do |
|---|---:|---|
| VI | 0 | Keep as an independent submission candidate. |
| 0, 0R | 5, 10 | All imported labels stay within the pair. Distinguish pointers to applications in 0R from prerequisites for 0. |
| IV | 41 | 33 point to I. Define the jets and flux at first use. State the precise high-energy input used in the proof about the determinant, including the boundary identity for the Green function. |
| XI | 29 | The opening about prescribing channels and gluing sheets works. Retain it. Give the needed spectral facts together before the compact-set argument. |
| V, VII | 103, 75 | Move notation and references beside the steps that use them. |

In XI the paragraph beginning “At \(x=0\) use the jets” and the ensuing limit argument invoke I and II for the nonzero pairing, the identification of the two lines, isotropy and the multiplicity test. A reader needs to know which conclusions survive passage to the limit. Give the finite-stage inputs first, then prove the limiting assertions. In IV the proof using I's high-energy theorem depends on boundary continuity and normalization. A local statement with an accessible citation is appropriate for a substantial theorem. Supply a proof for a short borrowed identity. Freezing the reference numbers alone cannot make either argument self-contained.

## 3. Computations a reader can check

The seven distinct check scripts named in the visible Boussinesq text are in the local verification archive. The copies of those scripts agree with the working tree. The archive distinguishes interval certificates from illustrative numerical integration. Publication of the supplement remains open. This inventory does not establish that every computational dependency has been identified or rerun.

**V, p. 37.** The phrases “in the order computed by” and “The last one is the reflection” give the order of a program's output mathematical significance. Replace the example's numerical conclusion with the following.

> Modulo the period \(2\omega_1\simeq2.364\), the eight background translations are approximately
> \[
> -1.172,\quad -0.520,\quad -0.410,\quad 0.040,\quad
> 0.150,\quad 0.522,\quad 0.632,\quad 1.082.
> \]
> The original pair has translation \(0.150\), and the reflected pair has translation \(0.522\). Reflecting the background alone would give \(2x_0-0.150=0.590\). The difference comes from the phase shift across the two solitons.

Keep the input data before this passage. On p. 56 identify the numerical example separately from the interval inequalities and root counts used in proofs. Keep an unambiguous route to the exact certificates in 0R p. 23, II p. 42, V p. 56 and VII p. 65. A stable versioned supplement with an index by result would let the prose describe the mathematics and leave filenames in the index.

## 4. Where the explanations belong

**V, pp. 1–2.** Move the recovery question ahead of the notation inherited from I, II and IV. One possible opening follows.

> How much of a third-order operator can be recovered by observing its diagonal Green function at one point? Reflection about the observation point already gives two indistinguishable candidates. On a nonsingular spectral curve the ambiguity can be much larger. The Green differential records the zeros of two conjugate divisors together. To recover the coefficients one has to decide which zeros belong to each divisor. For generic admissible data of genus \(g\ge3\), each of \(g\) conjugate pairs gives a binary choice, and all \(2^g\) choices occur.

Follow with the slope test and its exceptional cases. Save the general smooth counterexample for the transition out of finite genus. Keep p. 40's “A second observation has two quite different roles.” It explains why finite analytic lists and smooth coefficients lead to different answers.

**VII, p. 1.** Replace the paragraph explaining Roman numerals with the reason for the lower bound.

> At order \(2k+1\) the conserved flux has \(k\) directions of one sign and \(k+1\) of the other. A subspace on which all flux pairings vanish can therefore have dimension at most \(k\). Each of the two limiting Weyl spaces loses at most \(k\) dimensions to its radical. The multiplicity formula subtracts these two losses from \(2k+1\), leaving at least one absolutely continuous channel at almost every energy. This count requires no probability law for the coefficients.

Introduce the Weyl spaces and specify the coefficient assumptions immediately thereafter. Keep the argument on p. 53 explaining which averages encounter resonances and why one looks in both directions. It gives a reason for the technical hypotheses before introducing them.

**IV, p. 10.** The paragraph beginning “At a nonzero real energy” already does what Gemini asked. Bring its first three sentences forward, before the matrices. Decay forces zero flux, an eigenvalue means matching two null lines, and one pair of coefficient functions has to do this at several energies. With that goal in view the appearance of \(SU(1,2)\) needs little further motivation.

**Order of work.** Start with V and VII. Read the first two pages without opening another paper. A reader should be able to say what information is lost in V and what prevents all channels from disappearing in VII. Then shorten VI and audit the specific proof dependencies in IV and XI before describing them as independent. Preserve the different strengths of I, IV and XI instead of giving all papers the same new introduction.

## Revision after the audit · 27 December 2026

The findings above describe the earlier copies. IV now opens with the two decaying solutions and the problem of matching them. V opens with reflection and divisor splitting. Its numerical example is now on p. 35 and the computational distinctions on p. 55. VI has a shorter abstract. VII explains the isotropic dimension bound before the ergodic formula. The Roman numeral references in the proofs remain. The independent readability of IV and XI and the public release of the supplement are separate tasks.

## Remaining papers and proof dependencies · 27 December 2026

The second pass covered the remaining ten Boussinesq papers and the seven shorter or independent papers.

- 0 keeps the second-order comparison. The cubic numerator now connects the spectral question to inversion. 0R opens with the difference between an orbit and its closure. The separate counting and boundedness conjectures retain their numbering.
- I qualifies the group velocity at zero. II and III have shorter abstracts and now begin with multiplicity and the zero Lyapunov exponent, respectively. VIII asks why speed may account for only part of the density of states.
- IX through XII keep their mathematical openings. The discussion now follows the cost of eigenvalues, perturbations of a single coefficient, passage to compact sets and the role of finite products of cells, respectively.
- The three discrete papers, the first recovery paper, the isospectral note and the unequal-channel paper already introduce a measurement, model or explicit result directly. Kept their openings. The second recovery note now explains what the exponents 16 and 28 measure before introducing the centered polynomial.

IV pp. 3–4 state the range and consequences of I's high-energy result and derive the incoming flux normalization. XI p. 2 gives the two jet conventions, the reason the lines pair nontrivially off the real axis and the boundary multiplicity test used on p. 9. The boundary theorem itself still comes from I. The sheet identification still comes from II. These local explanations reduce the number of places where readers have to consult another paper. Neither IV nor XI is wholly independent of the series.
