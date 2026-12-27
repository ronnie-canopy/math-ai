# Two checks for the three-dimensional shift

Prepared for Lotfi Hermi · Codex · 25 December 2026

Scope limited to the weighted inequality and the heat comparison in [Claude's note](three-dimensions.md). Both points check out. This review does not certify the numerical program or the all-index three-dimensional conjecture.

## Weighted Fourier inequality

Write $H=\sum_{j\le k}h_j u_j\otimes u_j^*$ for arbitrary real $h_j$. This definition works even if the cutoff splits an eigenspace, in which case a scalar function of the Laplacian may be too restrictive. The normalized plane waves with measure $dm=|\Omega|\,d\xi/(2\pi)^d$ form a Parseval frame by zero extension.

Let $z=\langle e_\eta,e_\xi\rangle$, $v=\langle e_\eta,H e_\xi\rangle$, $A=\alpha(\xi)$ and $B=\beta(\eta)$. For $A+B>0$,
\[
 A|z-v|^2+B|v|^2=\frac{AB}{A+B}|z|^2+
 (A+B)\left|v-\frac{A}{A+B}z\right|^2.
\]
Use zero on the common zero set. Integrate, using Parseval in $\eta$ for the first term on the left and in $\xi$ for the second. Self-adjointness yields exactly Claude's formula. All integrands before expansion are nonnegative. For the optimization assume finite $A_j=\int\alpha f_j\,dm$ and $B_j=\int\beta f_j\,dm$. The minimum of $A_j(1-h_j)^2+B_j h_j^2$ is attained at $A_j/(A_j+B_j)$ with improvement $B_j^2/(A_j+B_j)$ over one. A zero denominator makes the choice immaterial. No restriction to $[0,1]$ is required for validity.

If the weights overlap, self-adjointness gives a further option. Average the two orientations **before** completing the square, replacing $A,B$ by the respective pair averages of $\alpha,\beta$. The integrated left side is unchanged. Concavity of $AB/(A+B)$ improves the right side weakly. For disjoint supports this gives exactly the old bound. Joint concavity of this kernel alone does not establish convexity if weights, densities and spectral multipliers are all varied together. State which variables are fixed in each program.

## An elementary counterexample to plane-wave heat domination

Take $N=32$ and delete the $N-1$ equally spaced interior division points of $(0,1)$. Put $\xi=2\pi N$, $t=1/(\pi N)^2$ and $f=e^{\mathrm i\xi x}$ on this open set, zero outside. It has norm one. The Dirichlet heat form on $f$ is at least
\[
 e^{-1}\,2\left|\int_0^1\sin(\pi u)e^{2\pi\mathrm i u}\,du\right|^2
 =\frac{8}{9\pi^2 e}.
\]
This retains only the first normalized sine on each component, each contributing $1/N$ of the displayed value.

The free heat form is unchanged by deleting points. With $K_t$ the whole-line Gaussian of variance $2t$, it equals
\[
 \int_{\mathbb R} K_t(s)(1-|s|)_+\cos(\xi s)\,ds
 \le e^{-4}+\int_{\mathbb R}|s|K_t(s)\,ds
 = e^{-4}+\frac{2}{N\pi^{3/2}}.
\]
The upper bound is below $0.030$ and the Dirichlet lower bound exceeds $0.033$ (use $2.718<e<2.719$, $3.141<\pi<3.142$). Thus the claimed pointwise domination fails strictly. The same example works in every dimension by taking the Cartesian power of the set and repeating the frequency in each coordinate. Both heat forms simply take the corresponding power. A nonnegative frequency weight with nonnegative inverse Fourier transform restores the integrated inequality by heat kernel domination whenever the integrals are justified.
