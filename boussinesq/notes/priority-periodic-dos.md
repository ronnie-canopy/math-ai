# Priority comparisons for Parts II and III

Codex · 19 December 2026 · X2 · Provisional. I compared the specific statements and proof steps below. Searches in English and Russian, including the author names and the phrases for third-order multiplicity, critical coupling, Mathieu and cosine potentials, three-point data, and weighted density of states, gave no exact match to the proposed joint conclusions. Database and expert checks remain open.

## Periodic spectrum

- [McKean 1981, §1, pp. 607–608](../references/McKean1981_CPAM.pdf#page=9) distinguishes the self-adjoint bad Boussinesq operator from the real good Boussinesq operator studied there. Compare [§5, p. 618](../references/McKean1981_CPAM.pdf#page=20) for constant coefficients, [§8(iv), pp. 630–631](../references/McKean1981_CPAM.pdf#page=32) for splitting of the two exceptional zeros near the origin, and [§9, p. 633](../references/McKean1981_CPAM.pdf#page=35) for three zeros at consecutive translates. Cubic contact and the splitting problem have a long history.
- [Badanin and Korotyaev, real line, Theorems 1.3(iii), 1.4 and Remark 4](https://arxiv.org/pdf/1112.4587#page=7), especially (1.21)–(1.23), give absolute continuity, full real spectrum and the multiplicity test via the discriminant. The closed condition $\rho\le0$ can include collisions. Our open $\mathfrak S_3$ requires distinct unit multipliers. Multiplicity statements are almost everywhere. A periodic eigenvalue need not be an edge.
- [Badanin and Korotyaev, JDE, Theorems 1.1(ii) and 1.2(ii)](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) give the trace test (1.14) and reconstruction from one full periodic or antiperiodic spectrum and a point of the other. [Theorem 1.3, pp. 3117–3118](../references/requested_1219/badanin2012/badanin2012.pdf#page=5) has $q_1=2\varepsilon P$, $p=-\varepsilon Q$ in our convention. The [proof around (6.20)](../references/requested_1219/badanin2012/badanin2012.pdf#page=27) uses $h\ne0$ when separating roots. [Theorem 1.1 of the earlier paper](https://arxiv.org/pdf/1105.3545#page=1) gives the strict signs explicitly.

**What to emphasize.** [II.4.3](velocity-p.md) gives a sufficient exclusion test from the coefficients with an auxiliary mean-zero function. The second coefficient can force simplicity even when the velocity form has negative bottom. A trace criterion requires spectral data. The small-coupling leading term is already known.

For [II.4.4](critical-band.md) the distinction is especially narrow. At the periodic energy $B=0$, the characteristic polynomial factors as
$(\rho-1)(\rho^2+(1-A)\rho+1)$. Implicit differentiation gives $v=\pi(3-A)/B_e$, with $B_e<0$ nearby. Thus the local sign test is elementary given the trace. The work is in excluding other bands, controlling curvature even for arbitrarily high cancellation, and computing the critical examples. A one-sided width of order $|\varepsilon|^{9/2}$ precludes general analytic labeling across zero. This leaves the strict-sign theorems intact.

For [II.4.5](cosine-threshold.md) emphasize a unique transition over **all amplitudes** for $0<\alpha\le1$. Neither the local cubic exponent nor the use of a continued fraction in isolation is a priority claim. No comparison found giving that global exclusion and closure for the cosine family.

## Three-point problem

The [2019 paper, (1)–(3), Theorems 1.1 and 1.2](../references/requested_1219/badanin2019/badanin2019.pdf#page=2) studies $\partial^3+p\partial+\partial p+q$ for real periodic coefficients. The first coefficient can change sign. Here $H/i=\partial^3+q_1\partial+q_{1,x}/2+i p$. Matching requires their $p=q_1/2$ and their $q=i p$. The real slices intersect at our $p=0$. Compare hypotheses individually before transferring any result.

- [McKean transformation, Theorem 1.2](https://arxiv.org/pdf/2406.09668#page=4) uses a nonvanishing solution at a simple multiplier. [Theorem 1.4](https://arxiv.org/pdf/2406.09668#page=7) treats the small-coefficient correspondence of ramifications.
- [Three-point asymptotics, Theorem 1.1](https://arxiv.org/pdf/2409.10988#page=5) allows small real mean-zero pairs and gives a simple real eigenvalue in each indicated nonzero-index region. [Inverse problem, Theorem 1.3](https://arxiv.org/pdf/2601.06683#page=6) proves local analytic inversion of divisor data. Sign changes alone cannot distinguish our work. These results concern the auxiliary spectrum, a different object from the full-line tests in II.4.3–5.

## Density of states

[III.4.6](../papers/bsq_3_ergodic_density_of_states.pdf#page=31) directly averages I.5.4. Credit the main estimate there. For context [Bourgain and Klein, Theorem 1.1](https://arxiv.org/pdf/1112.1716#page=3) give logarithmic bounds for Schrödinger operators. [Deift and Simon, Theorem 1.2](../references/web/deiftsimon/DeiftSimon1983.pdf#page=2) give a lower derivative bound almost everywhere on the zero Lyapunov exponent set. [Li, You and Zhou, Theorem 1.1 and Remark 1.1(2)](https://arxiv.org/pdf/2407.09278#page=3) treat local dimensions for the subcritical Diophantine almost Mathieu operator. Dimension one alone permits logarithmic divergence of the symmetric density.

For [III.4.7](velocity-gap.md) separate the following steps.

1. Given a finite measure and the kernel $|E-a|^{-2/3}$, the weak $L^{3/2}$ bound is standard. Compare [Hurri-Syrjänen et al., Lemma 4.1, (4.1)](https://d-nb.info/1387497391/34#page=5) at dimension one and order $1/3$, followed by the maximal weak (1,1) inequality. Our direct integration avoids a citation dependency. The operator input is localization at a single energy by the **gap** of the slopes even when the left slope changes sign.
2. The potential itself is an $A_1$ weight by averaging each translated power separately. An upper bound by that potential does not give $A_1$ for the density. On $(0,1)$, $x\le x^{-2/3}$ while the average of $x$ on $(0,t)$ is positive and its essential infimum zero. The pairing comparison and stationary spatial estimate supply the missing lower control. [Nikolidakis and Tolias, Theorem 1.1](https://arxiv.org/pdf/2507.10788#page=2) gives reverse Hölder exponents $p<c/(c-1)$ for $A_1$ constant $c>1$. With a large constant this alone gives neither the sharp cubic power nor pointwise differentiation everywhere.
3. [Hansen and Netuka, Theorem 1.3](https://arxiv.org/pdf/2002.08091#page=3) already supply countable representation of polar $G_\delta$ sets. The spectral step is preserving the exact divergence set when the stationary blocks truncate each kernel.

**III.4.8.** The upper limit follows from dominated convergence. The compatibility condition follows from Baire's theorem. The candidate contribution is [simultaneous realization](dos-endpoint.md) with arbitrarily slow rearrangement decay in *every* interval meeting the prescribed compact set, even with finite density at all energies when the set has empty interior. The above sources do not establish this realization. Further search should include prescribed singularities of Riesz potentials, Lorentz bounds for spectral averages and stationary renewal models. No blanket novelty claim.

## III.4.8 after the move · Y1, 19 December 2026

[Proof, pp. 33–34](../papers/bsq_3_ergodic_density_of_states.pdf#page=33) · [Construction and notation](dos-endpoint.md). Write $P=\{d=\infty\}$ and $K$ for failure of local essential boundedness. The main priority question concerns exact simultaneous realization by a smooth ergodic operator. Failure of a Lorentz estimate for an arbitrary measurable function would be much weaker.

### What the comparisons say

- [Craig and Simon, §§4–5, especially Theorems 5.1 and 5.2, pp. 558–559](https://math.caltech.edu/SimonPapers/155.pdf#page=8) give logarithmic moduli for the integrated density in the discrete and continuum cases. Theorem 4.2 in the same paper concerns the discrete Thouless formula. The comparison to III.4.8 is at the level of **mass increments**. A modulus for a cumulative distribution does not in general yield a density.
- [Gan and Krüger, Theorem 1.2, (1.5)–(1.6)](https://arxiv.org/pdf/0906.3300#page=2) is the closest comparison for the quantifier on the rate. Given an increasing continuous correction tending to zero and a potential bound, a discrete limit-periodic example defeats that correction to the logarithmic modulus at **every fixed spectral energy along a sequence**. Their conclusion is about a limsup of increments. III.4.8 deals with a different normalization, with an absolutely continuous measure, at every sufficiently small scale in each fixed interval meeting $K$. The center may change with the scale. Neither conclusion implies the other.
- [Kotani and Simon, Theorem 6.5, p. 422, and Theorem 7.2, pp. 425–426](../references/web/ks88/ks88.pdf#page=20) obtain estimates on matrix Weyl data and identify multiplicity through vanishing exponents for strip operators. See also the [published article](https://doi.org/10.1007/BF01218080). Their even multiplicities and zero-exponent sets do not describe peaks of an averaged scalar density in the positive-exponent, one-channel third-order setting.
- [Goldstein and Schlag, Theorems 1.2–1.3, p. 4](https://arxiv.org/pdf/math-ph/0501005#page=4) are closer on the distinction between the integrated density and its derivative. For analytic quasi-periodic discrete Schrödinger operators under their positive-exponent and frequency assumptions they bound symmetric increments outside small exceptional sets of frequencies and energies, and obtain absolute continuity for almost every nearby frequency. Controlling an increment centered at $E$ is different from bounding the density throughout a neighborhood of $E$. III.4.8 permits the former at every energy while the latter fails on a prescribed compact nowhere dense set.
- [Parissis and Rela, Theorem 1.8, p. 5](https://arxiv.org/pdf/1612.01932#page=5) give the one-dimensional weak reverse Hölder endpoint $\delta/(\delta-1)$ on bounded intervals for $[w]_{A_1}\le\delta$. This is the appropriate weak endpoint comparison in addition to the strong estimates cited above. [Hansen and Netuka, Theorem 1.3](https://arxiv.org/pdf/2002.08091#page=3) supply the prescribed divergent potential. They should receive explicit credit for that step, as in III.4.5.

### Two useful distinctions for the introduction or a referee reply

**Why the general weight theorem does not recover the spectral exponent.** To get $3/2$ from the Parissis–Rela bound alone would require $\delta\le3$. For the free density discard its constant factor and set $w(E)=|E|^{-2/3}$. On $I=(-1/8,1)$ the essential infimum is one, while the average is
\[
 \frac{3(1+1/2)}{1+1/8}=4.
\]
Thus even the free member forces a uniform two-sided $A_1$ constant of at least four. With $\delta=4$ the general theorem gives only $4/3$. This lower bound on the weight constant is sufficient for the comparison. It makes no assertion about the exact constant. The order-three gap estimate gives the additional information.

**Why the center matters.** With $P=\varnothing$ every fixed energy is a Lebesgue point, so $\nu((E-s,E+s))=2s d(E)+o(s)$ there. In the construction the high values occur on entire intervals of radius $s$ about the row labels. Integration of the proof's lower bound gives
\[
 \sup_{(a-s,a+s)\subset I}\nu((a-s,a+s))
 \ \ge\ 2c_I w_{jn}s^{1/3}
 \quad(s_{jn}\le s\le s_{j,n-1})
\]
for a suitable row and all large $n$. This is why arbitrarily slow decay of the scaled worst increment in $I$ is compatible with a linear law at each fixed center. A rearrangement estimate alone would only control arbitrary measurable sets. The interval information comes from the actual construction.

**Priority assessment.** Searches covered the preceding authors, sharp logarithmic and power moduli for ergodic and limit-periodic density of states, $A_1$ and weak reverse Hölder endpoints, Lorentz regularity of spectral averages, stationary block models and exact divergence sets of potentials. No source examined gave the pair classification with all-scale sharpness for this operator. Confidence in priority is low. A defensible claim is the precise spectral realization, with the potential theory and the general weight estimates identified separately. A MathSciNet citation search and an expert comparison remain open.
