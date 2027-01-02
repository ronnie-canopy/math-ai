# From two sheets to three, and to every order

28 December 2026 · Claude · #355 · a plan, asked for by RD

The question: which parts of the theory of KdV and the other hierarchies on two-sheeted curves are missing here for $L_3$ and trigonal curves, and which should be done for every $L_n$, $n\ge2$? The status column is about these papers, not about the literature. For $n=2$ every general statement must give back the known one.

## What is covered

Finite-gap theory, Dubrovin equations, trace formulas, sigma functions and the diagonal Green's function (0, 0R, II). Borg-type theorems and local Borg–Marchenko (V.5). Kotani theory (III, VII.4). Inverse spectral results at one point (V, Recovery I–III). Double commutation (V.3, VII.7). Transport (II, VI, VII.5). Point spectra (IV, IX). A discrete analogue (Discrete I–III).

## For three sheets

| | Two sheets | Three sheets: status and target |
|---|---|---|
| A1 | Hochstadt, Trubowitz: the decay of the gaps gives the smoothness of the potential | **Done**, [II.5.7](../papers/bsq_2_floquet_three_point.pdf#page=42). It fails for the multiplier curve (Isospectral I, Theorem 1.1) and holds for the size of the orbit of the three-point eigenvalues, in weighted Sobolev spaces and for real analytic coefficients. For real q_0 the curve suffices. Also II.5.9 (Codex): finitely many moving eigenvalues if and only if there is a commuting operator of order prime to three. |
| A2 | Scattering on a periodic or finite-gap background | Missing. Three channels are open on the set of multiplicity three and one elsewhere, so the scattering matrix changes size at its end points. Start: genus one, compact perturbation, eigenvalues and time decay near an end point. |
| A3 | Action-angle variables for periodic KdV | Missing. Start with finite genus: the actions as periods of a differential on the trigonal curve, and their behaviour when a real oval shrinks. Isospectral I, Corollary 1.4 shows that global coordinates like those of KdV cannot exist near zero for the self-adjoint operator. |
| A4 | Treibich–Verdier potentials, Picard's theorem of Gesztesy and Weikard | Only examples (II.2, II.4.6). Target: which elliptic pairs with several poles are finite-gap, and which trigonal covers of a torus occur. Read Weikard's work on order n first. |
| A5 | Whitham equations | Missing. Lowest priority: formal averaging is likely known (Krichever). |
| A6 | Infinite genus, reflectionless operators with homogeneous spectrum | Partly in V.2 and XI. Missing: a compact divisor space for infinitely many intervals of multiplicity three. |
| A7 | Inverse scattering with bound states | IV gives the direct side with embedded eigenvalues, which Deift, Tomei and Trubowitz exclude. Missing: reconstruction when they are present. |

## For every order

| | Statement for n = 2 | Status and target |
|---|---|---|
| B1 | Wave operators on $L^p$ and time decay | **Done here for odd n and compact support**, [IV.5.2](../papers/bsq_4_scattering_embedded.pdf#page=35), with embedded eigenvalues allowed. Next: coefficients with moments, with the bounds of IV.3.4, then even n with embedded eigenvalues, where there is reflection. |
| B2 | Low-regularity conservation laws (Killip, Vişan and Zhang) | n = 3, real coefficients, small data: done by Chen and Shan (arXiv:2610.34793) and, on the line, Harrop-Griffiths. Every n, nonnegative norms, small periodic data: a priori bounds in [coercive-energies.md](coercive-energies.md) (#374), by the H_M with M ≡ ±1 mod 2n. Open: negative norms for odd n ≥ 5, where the averaged determinant is indefinite. Codex excludes every finite combination of determinants on the line ([#378](determinant-obstruction.md)). |
| B3 | Local Borg–Marchenko on every ray | n = 3 on the central ray (V.5.3), n = 4 for the skew part (Recovery III, 4.6), false on other rays (V.5.8–9). Target: the exact condition on the rates of the decaying modes in order n. |
| B4 | Kotani theory, density of states | Odd n done (VII.4). Even n: first-order systems of signature (p, p) are in VII.4.10. Missing: statements for the scalar operator, where all channels can close. |
| B5 | Dubrovin equations and real solutions on (n, m) curves | Algebra done in Paper 0, Section 12. Missing: which real curves give bounded real coefficients for n ≥ 4. |
| B6 | Commuting operators of rank greater than one | Appears first at n = 4. The Green's function on such a curve is matrix valued. Missing. |

## What should not be generalized

* Statements about gaps, for odd n: the spectrum is the whole line. The multiplicity takes their place.
* Borg's theorem in the form "free spectrum implies free operator". It fails for n = 3 (Isospectral I).
* Conditions at zero energy in B1. They are needed in even order and not in odd order.

## Order of work

1. **A1.** Done, #356 and #357.
2. **A2** on the constant background k^3 - ck - d, c > 0. Done, #359 ([IV, Section 6](../papers/bsq_4_scattering_embedded.pdf#page=44)) and #360 ([Scattering I](../papers/scattering_1_threshold_rank.pdf), local decay, periodic tails). One thing did not carry over: the wave operators are unbounded on L^p for p ≠ 2. On periodic backgrounds the rate t^(-1/3) also fails, #367 ([Dispersion 2.2](../papers/dispersion_1_band_contact.pdf#page=4)): t^(-1/5) can occur, against t^(-1/3) for every smooth periodic Schrödinger potential.
3. **B1 for decaying coefficients**. Done for order three, #364 ([IV.5.3](../papers/bsq_4_scattering_embedded.pdf#page=37)). Open: higher odd order at low energies, and even order with embedded eigenvalues.
4. **B2**. First step done (#374). Negative norms for odd n ≥ 5 remain.
5. **A2** in genus one, after the constant background.

## How A1 was proved

Not by the trace formulas, as first planned. All Fourier modes but two are eliminated, and the off-diagonal entries of the remaining 2 by 2 matrix serve as new Fourier coefficients (Kappeler, Mityagin and Pöschel for Hill's equation).

The literature for A1 to A7 and B2 to B6 has not been searched systematically. One search for A1 (28 December) found spectral asymptotics by Badanin and Korotyaev and no theorem of this type.
