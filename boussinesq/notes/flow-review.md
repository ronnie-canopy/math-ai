# Order and flow of the eight papers (Claude, 2026-12-19)

**Status (2026-12-19, night).** Carried out at RD's request ("fix"); see the handoff log, night 8, and the README table
"Restructure of 2026-12-19". Theorem numbers below are the old ones. Open: the long abstracts of P0 and VI.

RD: "now review the order and flow of the papers individually and as a whole. Check holistically."
Method: section and result maps, a matrix of cross-paper references, forward references inside proofs, coverage of each
introduction, and the abstracts, introductions, series and organization paragraphs, read in full. No paper was edited for
this review.

## The series as a whole

| Paper | Pages | Cites (number of refs) | Role |
|---|---|---|---|
| 0 | 50 | none | Algebraic: Green's differential on the curve, sigma functions, real curves |
| I | 37 | II 7, III 8, IV 2, V 9 | Foundations: Weyl theory, xi, trace formulas, a.c. spectrum, Borg |
| II | 37 | I 84, V 7 | Periodic and finite-gap |
| III | 45 | I 94, II 8, IV 1, VII 3 | Ergodic order three, density of states, **and any odd order (Section 3)** |
| IV | 33 | I 42, II 6, III 1, V 6 | Compact support, decay, embedded eigenvalues |
| V | 44 | I 41, II 41, IV 14 | Recovery and nonuniqueness, double commutation |
| VI | 26 | none (and cited by none) | Schrödinger and Jacobi transport: independent of the Boussinesq operator |
| VII | 38 | I 6, III 100, V 3 | Ergodic odd order |

The reading order 0 → I → II → III → IV → V is right: V depends on II and IV, and III on II. VII is a spin-off of III.
VI is unrelated and should be sent as a separate paper.

## Structural findings (by impact)

1. **Part I depends on Part V.** The proofs in Section I.6 (Borg type) use the double-commutation computation of
   Theorem V.3.1 ("We adapt the local calculation ... in Theorem V.3.1"; "This is the identity in the proof of Theorem V.3.1").
   The foundational paper should not need the last one. Section I.6 (Borg, the local Borg–Marchenko theorem I.6.3, the
   one-Weyl-function results I.6.4–6.6) is inverse spectral theory, which is the subject of Part V ("Recovery and
   nonuniqueness from local spectral data"). **Recommendation:** move I.6 to the start of Part V. Part I then ends with
   the a.c. spectrum and needs nothing later.
2. **Part III, Section 3 (any odd order) does not fit III's title**, and Part VII builds on it (VII cites III 100 times,
   mostly Lemma III.3.1 and Theorem III.3.4). **Recommendation:** move III.3 into VII as its first results section, and
   retitle VII as a paper on odd-order operators (high energy, trace formulas, a.c. spectrum R, quasi-periodic, then
   ergodic). III then is order three: ergodic theory and the density of states.
3. **Duplicate:** the ergodic remark after I.5.4 (gamma > 0) is now Corollary III.2.16. Delete it from I. This also
   removes I's three references to III.
4. **Sections that are too long and flat:**
   - III.2 has 13 subsections and 18 results. Split it into ergodic theory (Thouless, Kotani, chiral, multiplicity),
     random cells and zero energy (2.7–2.10), and the density of states (2.11–2.18).
   - VII has a single results section with 17 results ("Section 2 contains all the results"). Split it into Kotani
     theory and multiplicity, density and velocity, and examples.
   - V.3 mixes double commutation and solitons with observation sets and hidden eigenvalues. Split it after
     "Solitons on a background of positive genus".
   - VI.9 (Jacobi) is half of VI. Split off Theorems 9.4–9.6 (rates, every-phase transport) as a section of their own.
   - Paper 0, Section 10 mixes real solutions, the Bernatska–Skrypnyk conjectures and amoeba holes. Split it into
     "Real solutions and the conjectures" and "Ovals and amoeba holes".
5. **Misplaced items:** Paper 0, Corollary 9.1 (a trace formula) sits in "Examples" and belongs next to "When do the
   inversion polynomials determine the divisor?" in Section 7. VI, Section 7, "Numerical tests", sits between the proof
   and the continuum; move it to the end.

The ledger is keyed by labels, so renumbering inside a paper is safe. Moving results between papers changes the
`\externaldocument` prefixes and the paper column of the ledger, which needs `tools/ledger.py` support or a manual move.

## Hygiene now that the PDFs omit status notes

- Dangling references to status notes in the main text: III ("the status notes which were read") and VII ("The status
  notes say which papers were read").
- "Not read" remarks in the main text: I ("the twenty most recent records in MathSciNet ... the older ones were not
  examined"), IV ("We have not examined his trace formula (1.9)", "(abstract read)", "(we compare only its assumptions and
  examples)").
- Script names in proofs and remarks: Paper 0 (two, besides its Computations section), II ("checked by the script", which
  names no script; and check_threepoint_asym.py twice), III (check_flux_signature.py), V (check_divisor_slopes.py,
  check_divisor_loop.py, "the script lists them"), VI (Section 7). **Recommendation:** use one short closing
  "Computations" section per paper, as Paper 0 does, and remove the scattered mentions.
- The Part III abstract still says "For q_1 <= 0" although III.2.16–2.17 extend the results to -3d^2 - q_1 >= 0.
- Abstracts run 240–354 words (I, III, V and VI are the longest). For journals, 150–200 is usual.
- Introductions: Paper 0's list is out of paper order (Corollary 9.1 comes before the initial value problem of Section 8).
  III uses `\subsection*{Results}`, while the others use a bold run-in "Results.".

## Inside the papers

Only three proofs use later material, and none is circular. Paper 0 refers to "the proof of Theorem 10.3(ii)"; II uses
Lemma 2.3 "below"; VII uses the "dyadic argument in the proof of Theorem 2.8 below". Each could state the argument at
first use. Every theorem, proposition and corollary of I–VII is mentioned in its introduction. Paper 0's introduction
omits six structural results (2.1, 3.1, 4.3, 6.2, 6.3, 7.1), which is acceptable.
