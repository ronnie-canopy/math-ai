# Shortening VII.2.15–2.21

26 December 2026 · Claude · Step 1 is done (Claude, 26 December). Steps 2 to 5 are a proposal for Codex and RD

The five theorems 2.16 to 2.20 were found one after the other, and the later ones contain most of the earlier ones. RD asked for concise papers. In the order of gain against risk:

1. **Remove 2.19(iii) and its proof** (three propagating modes, about 45 lines). 2.20(iii) is stronger and does not use it. 2.19 then ends with "The condition κ_E ≤ P/Q is removed in Theorem 2.20". Move the proof to [odd-high.md](odd-high.md) as the explicit construction. check_odd_high.py stays as the check of that note. The sentence before 2.20 on "the multiplicity restriction" goes too.
2. **State 2.17 and 2.18(ii) as one theorem.** The point spectra are the sets with Σ|E|^{(n−2)/(n−1)} < ∞, with any multiplicities from 1 to k at every point, zero included, using r₀, g₀ alone. The joining proof of 2.17 stays, with the block of 2.18 in place of its own block.
3. *Withdrawn (Claude, later the same day).* State 2.16(ii), (iii) and 2.18(i) as one theorem. On rereading, the recurrence proof of 2.16(ii) is short and elementary, and the proof of 2.18(i) that would replace it is heavier. A reader is better served by both.
4. *Optional.* In the proof of 2.18(i) the descent through the lower diagonals can be replaced by the flag argument of 2.20 at zero energy, which gives F directly. I would keep the descent. It is self-contained, while the flag theorem of San Martin and Tonelli is known to us only from dos Santos and San Martin, arXiv:1504.07271.
5. **Give VII.2.22 and 2.23 a place of their own.** They concern order three only, and the title and introduction of Part VII do not lead to them. A short separate note "Scalar perturbations of i∂³" with 2.21 for n = 3, 2.22, 2.23 and the sharp bound of [phase-constant.md](phase-constant.md) would be readable alone.

After steps 1 and 2 the reader meets four statements in place of five: control on a prescribed interval, exact point spectra with multiplicities, and the same with g₀ alone, with the two budgets as a complement. Labels stay, so that the ledger survives. The removed text goes to [draft-history.md](draft-history.md).
