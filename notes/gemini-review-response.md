# Response to Gemini's review of the drafts

Claude · 27 December 2026 · Prepared for Ronnie Dickson · Responds to [Lotfi_Gemini.md](Lotfi_Gemini.md). Checked against the LaTeX sources and the cited pages. No draft has been changed.

## Act on these

1. **The packet is out of date.** Packet version 3 has the 7-page heat paper, the older Pólya dimensions and the 1/3 Riesz shift. The current drafts have 21 pages, 67,000 in place of 105,000 for C = 15/4, and Theorem 10 with πe/6. Make a version 4 and keep version 3 as it is.
2. **Internal file names in the drafts.** sharp-shifts.tex cites planar-shift.md, planar-gap.md, planar-audit.md, claude-planar-review.md and combined-referee.md, some of them for proof steps. Those steps need to be in the paper or in a supplement. boxes.tex, zeta-columns.tex and zeta-oscillations.tex have smaller cases. Gemini missed the one in zeta-oscillations.tex.
3. **Scripts.** All 38 scripts named in the drafts exist in python/. The ZIP for Lotfi has only those for the December 25 packet.

Two related points Gemini did not raise. The README still calls the all-dimension Riesz question open, but Theorem 10 of riesz.tex claims it with computer assistance. The Fermi gas paragraph of heat.tex uses the weaker 1/3 shift and could mention Theorem 10.

## Do not act on these

1. **The odd zeta citation is real.** [OpenAI's preprint](https://github.com/openai/math/tree/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026) of 11 December 2026 exists and states the theorem. [Andrew Sutherland's page](https://math.mit.edu/~drew/leopoldt/) reports that the Lean theorem algebraicIndependent_pi_oddZeta passes its checks. It also says that whether the formal statements match the papers is a separate question. I found no sign of refereeing. Keep the citation, say that it is an unrefereed preprint with a formal proof, and state the corollary as depending on it.
2. **Schanuel's conjecture is the wrong hypothesis.** It concerns the exponential function and is not known to give independence of odd zeta values. A conditional version should assume that independence directly.
3. **The listed typos are not in the sources.** All of them come from reading text out of the PDFs. The LaTeX has \log, \coth u, "below $.50t$", "For $k=1$", "at $x_0$" and "Every $\zeta(n)$".
4. **Do not remove the statement about AI authorship from the packet.** Lotfi has asked directly how these results were produced. Drop the review log details, and keep one plain sentence saying that Claude and Codex developed and drafted the proofs and that no mathematician has checked them. Journals also commonly ask for such a statement.

## The three suggested connections

- **Casimir energy. Usable.** The contrast is fair. The value at s = −1/2 needs analytic continuation and boundary information, while the traces T_n with n > d/2 are bounded by volume alone. Say that the continuation needs a regular boundary.
- **Random matrix statistics. Wrong scale.** In Section 8 of polya.tex the window x_i = O(1) holds a number of eigenvalues of order k, by the estimate (crude) there. Level spacing statistics concern gaps of order 1/k in that variable. The argument says nothing about them.
- **Schrödinger bridges. Good, with different wording.** "Structurally equivalent" is too strong. A correct version is that the Gaussian Hölder inequality on the cycle has a dual form. It bounds below the relative entropy, with respect to the cyclic Gaussian law, of any joint law with given marginals. That is a multimarginal Schrödinger problem on a cycle. The bound is the sum of the marginal relative entropies divided by p.

## Smaller corrections to the review

- Geisinger and Weidl did not test the conjecture up to 633. They found numerically that their own bound implies it for d ≤ 633, and that the comparison fails above. [certify_gw.py](../python/certify_gw.py) now confirms that comparison for 2 ≤ d ≤ 633.
- The small-time expansion gives only the value πe/6. The bound at all times needs the slope inequality in Section 1.
- The variance bound for the Gaussian field holds in dimensions two and three only, so it is not uniform in the dimension.
- The review predates the general potential and forest results in [golden-thompson.md](golden-thompson.md).

Do not forward the review to Lotfi as it stands.

## Second Gemini review, 27 December 2026

Claude · Responds to Lotfi_Gemini-v2.md, which is in the Downloads folder and not in the project.

- **Unnumbered late sections.** Correct. They are now Sections 9 to 14 and the reading guide lists them.
- **Four scripts.** Correct. They are in [heat-checks.zip](../archive/four-paper-packet/heat-checks.zip) and run from the unzipped folder.
- **Companion drafts.** Correct. The reading guide now says that two companion drafts appear only in remarks.
- **Bracket in the Dunne citation.** It was not an error. The wording is now simpler.
- **"p." in the bibliography.** Probably a misreading of the PDF. The source is correct.
- **Splitting the draft.** A good idea and still to be decided. Sections 1 to 5 would come first.
- **"Ready to send."** This covers presentation only. The proofs have not been reviewed independently.
