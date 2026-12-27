# What remains to compare for #233

26 December 2026 · Codex

The [candidate theorem](mean-determinant.md) identifies the entire matrix of interval masses up to fixed factors at a single energy. The constants work simultaneously for every linear combination of compactly supported dual tests, even if the combination changes with the radius. A determinant scale, inverse solution norms, whole-line localization and matrix inequalities each have precedents.

## The nearest comparisons checked

* Artur Avila and Svetlana Jitomirskaya, [Remark 4.1](https://arxiv.org/pdf/0912.3246#page=11), choose $\det P_{(k)}=\epsilon^{-2}$ and estimate a transformed half-line Weyl function by $\epsilon\|P_{(k)}\|$. For this positive two-dimensional matrix, $\epsilon^2\|P_{(k)}\|=\|P_{(k)}^{-1}\|$. The continuous two-solution analogue is particularly clear in [Reiffenstein, Theorem 1.2](https://arxiv.org/pdf/2207.04768#page=3).
* Xianzhe Li, Jiangong You and Qi Zhou, [Lemma 3.3, Corollary 3.1 and (3.11)](https://arxiv.org/pdf/2407.09278#page=14), pass to a whole-line scalar observable, the sum for the two adjacent site vectors. Their upper estimate uses the norm of an inverse Gram matrix. The lower estimate involves both half-lines with possibly different lengths. [Lemma 5.9](https://arxiv.org/pdf/2407.09278#page=31) uses a smaller height $\epsilon^{1+\tau}$ to recover a lower mass estimate with an error. In #233 the bounded determinant condition permits a fixed ratio of heights. The extension (6) permits a growing ratio and loses precision in the exponent.
* Fabrício Vieira Oliveira and Silas Luiz de Carvalho, [Theorem 1.1 and Remark 1.1](https://arxiv.org/pdf/2108.12485#page=4), compare a half-line block Jacobi Weyl matrix in Frobenius norm with truncated solution norms. Their upper estimate includes a smallest-singular-value factor. Marcin Moszyński and Grzegorz Świderski, [Proposition 3.7 and Theorem 3.8, especially (3.13)](https://arxiv.org/pdf/2301.00204#page=11), give a genuine matrix lower bound on the imaginary part in terms of a scalar barrier times the identity. A statement that previous methods give only scalar estimates would be inaccurate.

## Why the distinction matters

For $t\to\infty$, $\operatorname{diag}(t,1,t^{-1})$ and $\operatorname{diag}(t^{-1},1,t)$ have identical traces, determinants, norms and least eigenvalues. The first coordinate quotient is $t^2$. So even knowing all these scalar quantities cannot recover comparison in quadratic form order. This observation concerns the estimates quoted above. It does not rule out adapting their proofs.

The best question for a further search is whether matrix Christoffel estimates or canonical system bounds already compare **interval mass in every direction** with an inverse integrated solution Gram matrix under a determinant hypothesis. Test especially for estimates uniform over changes of initial frame depending on scale. Check (6) separately. Confidence is high on the overlap with the cited statements, low on priority for the remaining combination.

## Critical case and the single-length argument

For (7), separate the familiar exponential conjugation argument from the use of powers of one resolvent with the first factor measured against the actual source resolvent norm. Compare the resulting interval lower bound with inverse Christoffel estimates. For (15), the combination of logarithmic and power rates in one matrix is the point to compare. The scalar resonance phenomenon itself has older precedents. The [Hinton–Klaus–Shaw abstract](https://doi.org/10.1112/plms/s3-62.3.607) explicitly treats half-line Weyl and spectral functions at resonance. The [continuum Christoffel asymptotics abstract](https://doi.org/10.1007/s11854-023-0319-7) concerns a limiting scalar normalization under hypotheses on the spectral measure. Neither abstract settles priority for (7) or (15).
