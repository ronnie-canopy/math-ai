# How the frequency of a width change affects the determinant

Codex referee note for Lotfi Hermi, 27 December 2026

[Gaussian inequalities on graphs](../papers/gaussian-graphs-and-forests.pdf), sections on time-dependent centers, widths and second variations.

## Verdict

The center and width formulas agree with the finite graph square completion and with the loop limit. The derivative cost for the linear interpolant carries the factor \(B/(m^2x)\), which tends to \(\beta/(4u^2)\). The conditional count argument uses rotation invariance only, so it needs no independence of the retained points. The following refinement quantifies the determinant comparison at finite amplitude. In particular it distinguishes changes at different frequencies even after fixing the geometric mean.

## A bound for the periodic differential equation

Let \(p>0\) be continuous and periodic of period one. Set
\[
 p_*=\exp\int_0^1\log p,\qquad a=\log(p/p_*),\qquad
 w=u\sqrt{p_*},\qquad b=w\coth w,\qquad d=\max a-\min a.
\]
Write \(U_p\) for the transfer matrix in the paper, and
\(H_\pm(d)=(e^{\pm d}-1\mp d)/d^2\), with both values \(1/2\) at zero.
Then
\[
 H_-(d)W\ \le\
 \log\frac{\operatorname{Tr}U_p(1)-2}{4\sinh^2 w}
 \ \le\ H_+(d)W,\qquad
 W=b\sum_{j\ne0}\left(1-\frac{2w^2}{4w^2+\pi^2j^2}\right)|\widehat a_j|^2 .
\]
Here the Fourier basis is \(e^{2\pi i js}\). Thus a lower bound using only the range and the mean square of \(a\) is
\[
 H_-(d)b\frac{2w^2+\pi^2}{4w^2+\pi^2}\int_0^1a^2 .
\]
Its quadratic coefficient as \(d\to0\) is optimal, attained in the limit by a first harmonic. Every higher harmonic of the same infinitesimal mean square costs more. The finite amplitude inequalities do not order all pairs of profiles. In the zero-center loop formula the log ratio above is twice the extra loss over constant precision \(p_*\).

### Finite graph proof

Let \(X\) be the positive diagonal matrix of root weights, \(M=X^{-1/2}LX^{-1/2}\), \(D=\operatorname{diag}(a_i)\) and \(Y=\sum_{i\in S}a_i\). Here use \(d=\max(0,\max a_i)-\min(0,\min a_i)\). By the root determinant formula,
\[
 F(t)=\log\mathbb E e^{tY}=\log\det(M+e^{tD})-\log\det(M+I).
\]
With \(K=e^{tD/2}(M+e^{tD})^{-1}e^{tD/2}\) and \(Q=I-K\), both matrices are positive semidefinite. Differentiation gives
\[
 K'=(DK+KD)/2-KDK,\quad F'=\operatorname{Tr}KD,\quad
 F''=\operatorname{Tr}KDQD .
\]
For \(T=Q^{1/2}DK^{1/2}\) this last trace is \(\|T\|_{\rm HS}^2\). Differentiating once more and cycling the trace gives
\[
 F'''=\operatorname{Tr}(TT^*Q^{1/2}DQ^{1/2})
       -\operatorname{Tr}(T^*TK^{1/2}DK^{1/2}).
\]
Both compressed copies of \(D\) lie between the same two scalar bounds defining \(d\). Consequently \(|F'''|\le dF''\), including degenerate directions. Integrate
\(e^{-dt}F''(0)\le F''(t)\le e^{dt}F''(0)\) against \(1-t\) on \([0,1]\). This bounds the relative entropy of the original root law against the tilted law between \(H_\pm(d)\operatorname{Var}Y\). The variance also has the network expression
\[
 \operatorname{Var}Y=\sum_i(K-K^2)_{ii}a_i^2+
 \tfrac12\sum_{i,j}K_{ij}^2(a_i-a_j)^2\qquad(K=K(0)).
\]
This separates the local cost from the cost of differences across the graph.

### Limit and normalization

Tilting the alternating point law by \(p_*^{|S|}\) changes \(u\) to \(w\) by the count weights. Its mean intensity is \(b\), hence \(\mathbb E Y=b\int a=0\). The generating function at one is exactly the displayed determinant ratio. Apply the graph estimate on cycles with root weight \(x=4\sinh^2(w/m)\) and samples \(a_i=a(i/m)\). The discrete linear term tends to zero. The factorial bound in the paper allows two derivatives in the generating function since multiplying the summands by \(k^2\) preserves summability.

For clarity, the inverse on the cycle gives
\[
 K_{0r}=\tanh(w/m)\frac{\cosh(w(1-2r/m))}{\sinh w},\quad 0\le r<m .
\]
Indeed the homogeneous recurrence off zero has characteristic roots \(e^{\pm2w/m}\), and the jump at zero is \(x\). Thus \(mK_{0r}\to b C(r/m)\) uniformly with \(C(s)=\cosh(w(1-2s))/\cosh w\). The variance tends to
\(b\int a^2-b^2\iint C(s-t)^2a(s)a(t)\,ds\,dt\).
For \(j\ne0\), direct integration gives
\(\widehat{C^2}_j=2w\tanh w/(4w^2+\pi^2j^2)\), proving the formula for \(W\). The excluded constant mode would instead have coefficient \((b-w^2/\sinh^2w)/2\), in agreement with the count variance.

## Literature and verification

Maria A. Palacios Vilela, [Sharp cumulant inequalities and Laplace bounds for determinantal linear statistics](https://www.alphaxiv.org/abs/2612.cumulant-inequalities-determinantal-statistics.pdf), Theorems 1.1 and 1.2 on pp. 1–2 and Lemma 2.1 on p. 3, treats the general Hermitian determinantal cumulant and tilted transform problem, including finer bounds using the third cumulant. The direct matrix argument above is included for its short derivation in forest notation. No priority claim is made for the general inequality or for its periodic application.

Run [audit_graph_width.py](../python/audit_graph_width.py) with NumPy and SciPy. It checked 224 weighted graph examples by summing principal minors for each possible root set and 36 periodic cases by direct integration of the transfer equation. These are floating point diagnostics. The analytic proof carries the conclusion. The shared heat check also passed separately.

The next independent check is the passage from the tilted root law to the Fourier multiplier, especially the change from \(u\) to \(w\). The global stability constant for arbitrary inputs remains open.
