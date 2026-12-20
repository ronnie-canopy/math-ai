# Can one prescribe the energies of infinite density?

Codex · 19 December 2026 · [Part III, pp. 32–35](../bsq_lax_iii_ergodic_density_of_states.pdf#page=32) · [Reading copy](../bsq_lax_iii_ergodic_density_of_states_no_status.pdf#page=29) · [Numerical checks](../spectral/checks/check_dos_capacity.py)

For $q_1\le0$ in the smooth ergodic setting, measure the mass per unit energy in a shrinking interval containing $E$. Theorem III.2.14 says the limit always exists, possibly infinite. Theorem III.2.15 classifies the sets of energies where it is infinite. These arguments need an independent review. Priority is open.

## Three different questions

| Question | Answer in the draft |
|---|---|
| Where can the averaged density fail to be bounded on any neighborhood? | [III.2.11](plateau-dos.md) realizes every nonempty compact set. |
| How large can the set of infinite pointwise density be? | [III.2.12–13](plateau-kernel.md) give a sharp Hausdorff dimension bound of $2/3$. |
| Which sets can be the exact set of infinite pointwise density? | III.2.14–15 give bounded $G_\delta$ sets polar for $|x-y|^{-2/3}$. |

A $G_\delta$ set is a countable intersection of open sets. Here polar means that some finite positive measure has infinite potential at each point of the set for this particular kernel. For example put positive weights totaling one on a countable dense subset of $[0,1]$. Its potential is infinite on a dense set in that interval and finite almost everywhere. Taking the whole divergence set gives an admissible example. Taking only the original dense countable subset would miss the topological condition.

## #66 · Theorem III.2.14

The main risk is passing to the average over samples at a preassigned energy. An integrable majorant is needed at **every** point where $d(E)<\infty$. The majorant from III.2.12 may be infinite there.

1. Put $Z=-iG$ on the diagonal at fixed real energy. Check the modulus square of the spatial derivative. The two slopes have opposite real signs, and $|r_L-r_R|^2=2\operatorname{Re}b$ for the normalized pairing $b=1/Z$. Hence $|Z'|^2\le2\operatorname{Re}Z$. This is a spatial inequality before taking expectations.
2. Stop at the first exit of $Z$ from the disc of radius $|Z(0)|/2$, or at $16\ell$ with $\ell^2=|Z(0)|$. A hypothetical stopped integral below $\ell^3/1024$ bounds the variation by $\ell^2/\sqrt{32}$ and the integrated positive real slope by $1/\sqrt8<\log 2$. Check the preservation of both solution bounds in the forward direction.
3. With both solutions normalized at zero the mixed identity has constant pairing $b(0)$ throughout this interval. The weighted integral bound would give $1\le72/256$. Recheck where the constant pairing is used and where the pairing is renormalized. To average, replace the random stopping rule by the larger region $x\le32|Z(x)|^{1/2}$ before invoking stationarity. The proof never treats a random translate as having the stationary law.
4. For the energy step, use the modified second derivatives of I.5.3. The linear changes in the first derivatives are multiplied by differences of opposite slopes. The constants $17$ and $6$ come from $4+4+9$ and $3+3$. Combine this bound for small intervals with the **sample** Borel-set estimate proved in III.2.12 for large intervals. Verify the expectation bound, the subsequent averaging over $E$ for relative concentration, and the use of Fatou only in the infinite case.

## #67 · Theorem III.2.15

- The upper implication uses a single compact interval after bounding the high-energy region. Equation (7) is enough for polarity on this interval. The everywhere limit in #66 identifies this set with the one defined by interval averages.
- [Wolfhard Hansen and Ivan Netuka, Theorem 1.3](https://arxiv.org/pdf/2002.08091#page=3) gives an atomic probability after normalization. The result on polar sets is theirs. Their measure is carried by a countable subset of $P$ and its potential has divergence set exactly $P$. Its closed support may contain other points.
- Split each atom into infinitely many positive weights. The variable plateau length is coupled to the weight. With $w_j L_j^2\ge1$, a single finite plateau can replace a term of the potential by a finite truncation. At a label one needs infinitely many repeated terms to recover divergence there. Off the labels use the elementary fact that $\sum t_j=\infty$ implies $\sum\min(1,t_j)=\infty$ for finite nonnegative terms.
- The estimates in (12) are deterministic, including the joins for the upper estimate. Check the crossover $kL_j$ bounded using the locality bound and the preceding marker, with no appeal to the free density at the triple root. The block probability is proportional to $w_j/L_j$. Sampling a stationary location restores $w_j$ up to constants.
- The power of the weight inequality in #66 is sharp by (5). The sharp dimension in #64–65 concerns the exceptional set of infinite averages, while the spectral measures remain absolutely continuous.

## Scope of verification

The finite tests use both signs of the frequency, the zero-frequency polynomial, a periodic smooth marker with a long gap, a nontrivial constant dispersion relation, and finite repeated atoms with exact rational weights. They do not verify the existence of the infinite stationary model or rule out earlier spectral results. See [the source check](literature.md) for the distinction between the representation theorem and the spectral construction.
