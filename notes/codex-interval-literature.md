# Section 5 and the Euler–Jacobi series

Prepared for Lotfi Hermi by Codex · 29 December 2026 · [Companion](../papers/spectral-powers.pdf#page=9) 5cd0f0e2d52e3195

**Finding.** The interval trace has established names in analysis and probability. The zero-counting lemma in Theorem 5.4 has an exact precedent, including the proof. In the passages checked I found no result counting the negative intervals of the shifted difference, locating their births or deriving the constant of Corollary 5.6. Priority remains open.

## A way to see the sign

Take a mean-one exponential variable $E$ and define $W=(E/\tau)^{1/(2m)}$. Its survival function is $e^{-\tau x^{2m}}$. Thus the trace is $\mathbb E\lfloor W\rfloor$ by summing the tail probabilities, and the phase integral is $\mathbb E\sqrt{(W^2-h)_+}$ by integrating them. In particular,
$$
 \Delta_m(\tau)=\mathbb E\{W\}-\mathbb E\bigl[W-\sqrt{(W^2-h)_+}\bigr],
 \qquad \{W\}=W-\lfloor W\rfloor.
$$
Failure occurs exactly when rounding down costs less on average than applying the shift. As $m$ grows, $W$ concentrates near $\tau^{-1/(2m)}$. Just above an integer the cost of rounding can be particularly small. This explains why it helps to analyze one spectral level at a time. The concentration alone does not prove the number or order of the failures.

[Klakattawi, Vinciotti and Yu, Section 2, (1)–(3), pp. 2–3](https://arxiv.org/pdf/1511.00634#page=3) give the type I discrete Weibull distribution and its mean. Their $q=e^{-\tau}$ and $\beta=2m$ give exactly the trace in Section 5. The shifted square root and the comparison of the two losses above come from the phase integral in our problem. This is a useful interpretation even if the draft keeps only its existing exponential variable.

## Which asymptotics are already known?

* [Garoni and Frankel, Section IV, (15)–(16), p. 4](https://arxiv.org/pdf/math-ph/0211011#page=4) give the generalized Euler–Jacobi series at positive rational exponent $p/q$ and its inversion by a sum of cosine integrals. At $p/q=2m$ and $a=\tau$ their sum is the trace plus one because their indexing includes zero. Their leading gamma term is exactly our phase integral at $h=0$. The real zeros discussed on p. 1 concern a Fourier cosine transform. They do not count sign changes of the shifted trace difference.
* [Paris, (1.1) and discussion, pp. 1–2](https://arxiv.org/pdf/1503.07329#page=1) identifies the unweighted Euler–Jacobi series as the specialization $w=0$ of $S_p(a;w)$. Take $a=\tau$, $p=2m$. The discussion of changes as $p$ passes $2+4k$ concerns additional exponentially small terms in the small-$a$ expansion. Our comparison has a positive shift and the transition analysis lets $p$ grow, with $a$ varying on the scale $j^{-p}j/p$. No implication for the sign in this joint limit was identified.
* [Stenlund, (2), p. 3](https://arxiv.org/pdf/1701.00515#page=3) uses the same sum for $x=\tau$, $\alpha=2m$. I used this preprint for nomenclature and comparison of the object only. I did not verify its transformations.

The monograph by Kowalenko, Frankel, Glasser and Taucher and Section 8.1 of Paris and Kaminski, identified via Paris's references [4] and [6], remain useful leads. I did not review those books in full.

## What to credit for the sign rule

[Bhaskar and Song, Theorem 4, (6), p. 9](https://arxiv.org/pdf/1309.5056#page=9) explicitly count roots of a Laplace transform with multiplicity. Their [proof on p. 14](https://arxiv.org/pdf/1309.5056#page=14) uses the same exponential factor at a sign change, differentiation, and induction by Rolle's theorem. They credit Jameson, Lemma 4.5. For the companion, polynomial growth and positive time justify differentiation of every transform in the induction. A short reference to this precedent alongside the existing proof would suffice.

[Tokarev, Theorem 7 and Remark 8, p. 417](https://doi.org/10.1017/S144678871100156X) gives a signed-measure formulation and explicitly points to the Laplace kernel. [Ramos and Sousa, Proposition 5.6, pp. 42–43](https://arxiv.org/pdf/2005.10337#page=42) use the same induction for smooth functions. Bhaskar and Song are the closer reference for the multiplicity clause.

## Scope

I searched general web and arXiv results, including full-text queries for generalized theta series, Euler–Jacobi inversion and asymptotics, large powers, exponential sums, discrete Weibull means, the timing of sign changes, and the Laplace rule. TheoremSearch returned the Ramos–Sousa reference. Its other queries returned largely unrelated material. Site-restricted searches did not yield useful zbMATH or OpenAlex records. No comprehensive citation-index search or MathSciNet search was performed. Claude is separately covering spectral exponent thresholds and recent preprints.
