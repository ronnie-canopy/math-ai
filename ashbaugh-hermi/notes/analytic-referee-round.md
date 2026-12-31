# Which proofs can be read without a computer?

Codex · 28 December 2026 · Private review for Lotfi Hermi

[Reading guide](../papers/reading-guide.pdf) · [Nine drafts in one PDF](../papers/reading-packet.pdf) · [Sources and checks](../share/papers-and-checks.zip)

I reviewed the nine main papers for ways to reduce the role of numerical verification. The revisions are candidate arguments. I concentrated on the steps below and have not independently checked every line of the papers or the external theorems they invoke. The review makes no claim of priority.

## Where to start

The rectangle theorem now has a complete short proof on paper. For an example of a numerical theorem with a useful fully analytic subrange, read Proposition 7.2 of the low eigenvalues paper. For the graph connection, read Corollary 12.2 of the forest paper. Integrating the variance of the number of trees over the logarithm of the root weight gives exactly the number of vertices minus one.

## Changes and remaining dependencies

1. **[Heat trace](../tex/heat-trace-bound.tex), Section 3.** The separate low-dimensional estimate for \(2\le d\le14\) follows from monotonicity of \(R_d^2/(d+8)\), a bound at \(d=14\) and concavity of a logarithm. The earlier program gives individual rates. The dimension-uniform sharp theorem already had an analytic proof. The historical comparison at dimensions 633 and 634 still uses intervals and is separate from that theorem.

2. **[Rectangles and boxes](../tex/polya-boxes.tex), Lemma 2.1.** A quadratic upper bound on each square root followed by AM–GM reduces the seven small strips to seven rational rows. Each row gives a bound throughout the strip. The tangent program is now a cross-check. The higher-dimensional induction still uses 15,998 rational intervals in dimensions 3 through 212. The failure from 213 has a hand proof. The annulus example also has a numerical certificate.

3. **[Berezin volume shift](../tex/berezin-volume-shift.tex), Section 4.** The Airy trace factor 1.3 follows from a variational upper bound for the first zero, Sturm comparison, and a phase estimate for the next zeros. A midpoint integral bounds the rest by .012. This removes the Airy series test at .9. Other endpoint bounds in Section 4 remain computer assisted. Section 3 gives the smaller uniform constant \(1/2\) by hand.

4. **[Eigenvalue means](../tex/eigenvalue-mean-shifts.tex), Corollary 2.2.** Retaining the power \((1-A/z)^{p+1}\) gives a monotone ratio instead of the linear sufficient condition. An eight-degree Bessel series and four rational comparisons in each dimension suffice. The starts below are sufficient and may admit further improvements.

   | Dimension | Previous tail | New hand proof |
   |---|---:|---:|
   | 2 | 12 | 11 |
   | 3 | 48 | 40 |
   | 4 | 214 | 155 |
   | 5 | 1,032 | 630 |

   The heat-trace overlap is deliberately retained. The finite heat ranges, the cone calculation and the sign change between dimensions 35 and 36 still require checking. The full best-shift problem in dimensions 6 through 35 remains open here.

5. **[Low eigenvalues](../tex/polya-low-eigenvalues.tex), Proposition 7.2.** For \(k\le(Cd)^{d/2}\) the hand proof reaches \(C=1\) from dimension 200 and \(C=5/4\) from 500. Monotonicity of the normalized trace allows a single smaller time in each row. The proof needs no monotonicity of its upper bound in time. The first Airy zero is bounded from below by a trial function and its spectral variance, the next four by a phase estimate. The two rounded upper bounds are .236415 and .240115, versus a common lower bound .243. The full starts 9 and 125, the low-dimensional table and the explicit commutator thresholds, including \(C=2\) from dimension 250, still use computer certificates. The stronger asymptotic result with outside inputs gives no explicit starting dimension.

6. **[Moving domains](../tex/moving-domains.tex), Proposition 9.2.** The local ordering of the preferred directions holds for a separable cost with four continuous derivatives. It needs only the crossing and three derivative signs at one width. Factoring \(c_D(h)/h\) as an integral of the first derivative leaves two continuous derivatives for the secant equation. This justifies the uniform transition errors even when adjacent shares approach one another. For the actual cube, the global uniqueness and signs in Proposition 9.1 still rely on computation.

7. **[Position memory](../tex/position-memory.tex), Section 5.** Keeping part of the decaying spectral terms and using the collar estimate proves the ripple sign by hand for \(k\ge15\), previously \(k\ge24\). Each combined spectral term is monotone, with the direction determined by its rate. On the remaining 12 mode pairs the new certificate needs 27 time intervals including the infinite tail. The smallest lower endpoint is above 2.1107 against the required 1.9. The general geometric realization of the spectral counterexample remains open.

8. **[Gaussian graphs and forests](../tex/gaussian-graphs-and-forests.tex), Corollary 12.2.** Under \(X\mapsto e^sX\) each diagonal root probability increases from \(x_i/\sum_jx_j\) to 1. Its derivative is the local stability weight. Integrating gives a stability inequality independent of edge conductances. When the same Gaussian coordinate has variance \(e^u\) at every vertex, the integrated deficit is exactly \((m-1)u^2/4\). This follows from one translated logistic integral per positive eigenvalue. The upper bound for the best common-input coefficient uses this single test family. General inputs can have infinite integral.

9. **[Low-dimensional balls](../tex/ball-heat-low-dimensions.tex), Section 3.** A tighter radial square in the disc and a translated bounding box in space extend the short-time proof from \(1/1000\) to \(1/250\). The middle comparison on \([1/250,3/20]\) still uses 94 time nodes and 215 disc and 274 ball zeros. The interpolation cost in log time is below .0022. The interval to disc comparison is analytic throughout.

## Next checks

* For the disc and ball the next obstacle is the error of order \(t^{3/2}\). The three-dimensional estimate discards the positive \(s^2 V(C,C,C)\) in the inclusion expansion. Keeping it before extinction and tracking the sign after extinction may extend the range. The extension has not been proved.
* For the boxes, isolate the transition \(k=d+1\) near dimension 212 before trying to replace every tangent check. The margin there is only about \(1.6\cdot10^{-6}\).
* For the cube, an analytic sign proof for the quartic coefficient alone would leave the sixth and eighth coefficients to check at the crossing. The local proposition states exactly where those signs enter.

## Set-aside papers and parallel work

I screened the [four zeta drafts](../zeta/README.md) separately and left their sources unchanged. In the integer-values draft the two initial rational checks are the targets for a hand proof before the induction. In the sign-changes draft the branch continuation and the complex zero count need distinct certificates. In the Weyl-pole draft finite coefficient checks should stay separate from the proposed convergence radius. In the Legendre draft the fixed-order proof and the numerical constants for growing differences have different dependencies. This was a preliminary assessment only.

The [fair cut argument](heavy-arrivals.md) uses Claude’s arrival lemma for linear hypergraphs with arbitrary weights. The [orbit argument](spanning-cuts.md) treats projective hyperplanes and spanning quadrics. Neither result is needed by the nine papers.

## Verification scope

All nine papers and the guide were rebuilt. I checked the changed pages, compared the new rational bounds and reran the heat check, rectangle cross-check, middle-time and ripple certificates, and the spanning arithmetic checks. I also checked the two new Pólya rows and tested the forest integral directly for several positive and negative log variances. These tests detect transcription and arithmetic errors. Independent review of the arguments and a full rerun of the remaining certificates are still outstanding.
