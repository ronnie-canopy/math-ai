# Cover email to Fritz Gesztesy and Gerald Teschl

Draft, revised 2026-12-18. Not sent.

**Subject:** Boussinesq follow-up to our 1999 papers: drafts on the spectral theory of H = iL₃

Dear Fritz and Gerald,

I hope you are both well.

After many years away from research, I went back to the Boussinesq hierarchy: Fritz, the two 1999 papers with you and Karl Unterkofler (Math. Nachr. 198 and Rev. Math. Phys. 11). I wanted to see how far the program could be pushed with today's AI models. It grew into eight drafts, 289 pages with status notes. Paper 0 continues the 1999 papers on the algebro-geometric side. Parts I–V and VII study the spectral theory of the self-adjoint operator H = iL₃, L₃ = ∂³ + ½(q₁∂ + ∂q₁) + ip with q₁ and p real, along the lines of the Schrödinger theory: the ξ-function of Gesztesy and Simon, Kotani theory, Borg–Marchenko and double commutation. A separate note treats asymptotic velocity for ergodic Schrödinger operators and Jacobi matrices.

I should say plainly how this was done. The mathematics was produced with AI models (Anthropic's Claude and OpenAI's ChatGPT/Codex). They searched the literature, found and wrote the proofs, and wrote computer checks for the formulas. They also reviewed selected proofs line by line. I directed the work and take responsibility for it, but I am not a working mathematician now, and no human expert has reviewed any of it. The scripts check many formulas by exact arithmetic, interval bounds or numerical examples. Two results rest on certified computations: the counterexample in Paper 0 and an embedded eigenvalue in Part IV. A few algebraic identities of double commutation are also verified in Lean. Each paper says this in its acknowledgments.

That is why your judgement would mean so much: which results are right, which are already known, and which are worth writing up properly. Before anything goes to arXiv, I would very much like your view. A short overview of all eight drafts is attached. If you only have time for one or two, these seem the natural places to start:

1. **For Fritz: Paper 0, Burchnall–Chaundy curves, Green's functions, and sigma functions for the Boussinesq hierarchy** (45 pp.). Each sheet selected by decay contributes to the diagonal Green's function of L₃ through the differential (F_m y + α_m) dz/F_y, the (1,3) entry of adj(y − J) divided by F_y. On a smooth curve its divisor of zeros is the sum of the Dirichlet divisors of L₃ and its adjoint, and its only pole is a double pole at infinity. Cherednik (1978) has the differential with this divisor; what we add is that it is the Green's function. The Green's function and a companion function satisfy a nonlinear system expressing that a spectral projector has rank one. The system proves the high-energy expansion conjectured in Karl's Habilitationsschrift. Further sections cover sigma-function solutions of the whole hierarchy and the complex-valued initial value problem, following your work with Holden, Michor and Gerald for Toda and Ablowitz–Ladik. Bernatska and Skrypnyk conjectured that a certain solution is bounded for every real curve. Paper 0 proves this for a suitable basis on curves with the maximal number of ovals. On their first example the computer-assisted argument finds poles for every symplectic basis with purely imaginary a-periods. Zixuan He disproved the same conjecture independently.
2. **For Gerald: Part V, the ξ-function at one point, double commutation and solitons** (38 pp.). Double commutation with a non-real parameter gives, for every pair of coefficients, infinitely many others with the same ξ at x₀ and a unitarily equivalent operator. The same transformation inserts embedded eigenvalues and puts N solitons on a background of finite genus. An embedded eigenvalue can be invisible in the diagonal Green's function on a set of sites exactly when the set is uniformly separated. Several eigenvalues can be hidden at once from the full Green matrix on finitely many sites. The constructions extend your work with Fritz on double commutation for Jacobi operators, and the isospectral flip of Gesztesy, Simon and Gerald; the drafts credit both.
3. **The separate note, asymptotic velocity on the absolutely continuous subspace of ergodic Schrödinger operators** (19 pp.). For bounded ergodic discrete Schrödinger operators, for almost every ω, the time-averaged velocity converges strongly on the absolutely continuous subspace. Its fibre eigenvalues are ±1/(πk′(E)), where k is the integrated density of states. The same holds for −d²/dx² + V on states of finite kinetic energy, and for ergodic Jacobi matrices, where the Kotani facts come from Gerald's book. I have not been able to settle whether this is known to experts. Kachkovskiy (2016) has the formula for L²-reducible quasi-periodic families.

There is no hurry at all. Any reactions, corrections or pointers to the literature would mean a great deal.

Warm regards,

Ronnie

---

## Notes for Ronnie (delete before sending)

- **Earlier version.** Lotfi Hermi forwarded an earlier draft to Fritz (you learned this on 2026-12-17). Consider adding a line: "Lotfi may have passed on an early version; these drafts replace it." None of the drafts sent on 2026-12-15 or 2026-12-16 had the ergodic results, the certified embedded eigenvalue or Theorems V.3.5–V.3.7.
- **Who goes first.** You said you would talk to friends in academia before any letters. This draft is ready whenever you decide. The letters to Bernatska–Skrypnyk (their Conjecture 3) and to Korotyaev (embedded eigenvalues) are still to be written before anything is public.
- **Attachments.** The PDFs with status notes say, result by result, what was checked and what was not. That fits the honesty paragraph above. `sh tools/build_pdf.sh --no-status <name>` builds clean copies instead.
- **File names, current:** boussinesq_0_curves_green_sigma.pdf, boussinesq_spectral_i.pdf … boussinesq_spectral_v.pdf, boussinesq_spectral_vi_ergodic_velocity.pdf, plus the overview boussinesq_suite_executive_summary.md (convert it to PDF before sending).
- **Coauthorship.** You are considering asking Karl Unterkofler to be a coauthor of Paper 0. If you mean to, the email to Fritz might mention it.
