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

## Monograph and rounding follow-up, 29 December 2026

Prepared for Lotfi Hermi by Codex · Companion source 32a146f408a50d54 · [Check of the revised text](codex-section5-source-check.md)

### What the two books cover

I checked the publishers' contents and the opening pages linked below. I did not have the full chapters.

* Kowalenko, Frankel, Glasser and Taucher, [*Generalised Euler–Jacobi Inversion Formula and Asymptotics beyond All Orders*](https://www.cambridge.org/core/books/generalised-eulerjacobi-inversion-formula-and-asymptotics-beyond-all-orders/8F4B933E9B3D9E2184ADCF0CC95779D4/listing) (1995). [Chapter 3, p. 12](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Abook%3A9780511752513/resource/name/firstPage-9780511752513c3_p12-20_CBO.jpg) recalls the hypergeometric and Meijer G representations for rational exponents before turning to asymptotics. [Chapter 6, p. 44](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Abook%3A9780511752513/resource/name/firstPage-9780511752513c6_p44-73_CBO.jpg) treats integer exponents from 2 through 7. It discusses how many exponentially damped oscillatory terms appear as the exponent increases. Our first failing integer power $m=34$ corresponds to exponent $2m=68$. Counting terms in an expansion of the series gives no direct count of sign changes after subtracting it from the shifted integral.
* Paris and Kaminski, *Asymptotics and Mellin–Barnes Integrals* (2001). [Chapter 8, p. 352](https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Abook%3A9780511546662/resource/name/firstPage-9780511546662c8_p352-403_CBO.jpg) starts the sum at zero, so the interval trace is $S_{2m}(\tau)-1$. Paris's later paper (1.1) starts at one. The book treats $a\downarrow0$ and the exponentially small terms for $p>2$. The [contents, §8.1](https://assets.cambridge.org/97805217/90017/frontmatter/9780521790017_frontmatter.pdf#page=8) locate the small-$a$ expansion on p. 368 and the Stokes phenomenon on p. 374.

The precision needed for Corollary 5.6 can be read off directly. Write $p=2m$. From $y=\tau j^p=vj/p$ the relevant range is
$$
a=\tau=\frac{v j^{1-p}}{p},\qquad \frac18\le v\le2,\qquad j\asymp\sqrt{m/\log m}.
$$
The proof multiplies the difference by $p/j$. To recover its constant term by this route one needs an error $o(j/p)$ in the difference, uniformly on this range as $p$ increases. A small-$a$ expansion with an uncontrolled dependence on $p$ would leave this step open. I found no such uniform result in the pages available.

### The unshifted comparison in reliability theory

Pasanisi, Roero, Bousquet and Remy, *On the practical interest of discrete Inverse Pólya and Weibull-1 models in industrial reliability studies*, [equation (5) and Proposition 2, pp. 7–8](https://arxiv.org/pdf/1411.0408#page=8), compare a continuous Weibull lifetime $T$ with a positive integer lifetime $N$. Their [proof, p. 17](https://arxiv.org/pdf/1411.0408#page=17) integrates $\lfloor T\rfloor+1$ to obtain $\mathbb E N$. Take shape $2m$ and scale $\tau^{-1/(2m)}$, so $T$ has the law of $W$ above. The trace is $\mathbb E N-1$. Subtracting one accounts for their indexing.

Their bounds $\mathbb E T\le\mathbb E N\le\mathbb E T+1$ give $0\le\Delta_{m,0}(\tau)\le1$, where the second subscript denotes the shift. In fact the gap is the mean fractional part of a continuous random variable, so both inequalities are strict. For positive shift the exact comparison becomes
$$
\Delta_{m,h}(\tau)=\mathbb E\{W\}
-\mathbb E\!\left[W-\sqrt{(W^2-h)_+}\right].
$$
The reliability estimate controls only the first term. Both terms can be small near a transition, and deciding which is smaller is the central issue. The zero-based mean formula already cited in the companion fits its notation directly. I recommend keeping the reliability reference here as background. Priority for the shifted results remains open.
