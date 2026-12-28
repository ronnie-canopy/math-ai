# Heat trace review and research leads

Codex · 27 December 2026 · Prepared for Lotfi Hermi

I reviewed the [working paper](../papers/heat-trace-bound.pdf) starting at 73ab7528ee7e2835 and checked the additions at 5fed517be57bf4fb. This is a self-review. I found no blocking error in the arguments checked. The new statements need independent review, especially (M).

## Mathematical checks

1. **Sections 1–2.** The product uses ordered indices. Zero extension works on the form domain, so Jensen needs no operator-domain assertion at the boundary. To check the reverse Jensen calculation, sum over the Dirichlet modes first. Each squared overlap sums to the squared norm of the cutoff times that Dirichlet mode, at most one. The residual gradient term has positive sign. The Gaussian radial log derivative is uniformly small on the shrinking shell because its width and the centering error both tend to zero. The shell gives the trace lower bound at Airy precision. It does not supply the matching upper bound.
2. **Mixed states, pp. 5–6.** The position cutoff is common to every product vector, crucial for Bessel's inequality. Its total squared gradient costs order $1/m$ with the smooth comparison density fixed. The order of limits is first copy count, then smoothing and entropy approximation. The loss in the discrete entropy is controlled at fixed finite rank. A spatial cutoff destroys orthogonality, so the finite Gram matrix must be diagonalized before applying the compact-support argument. No general continuity of entropy in infinite rank is used. A thermal oscillator with occupation $a$ has $e^{2H_x/d}=2\pi e(a+1/2)/\omega$ and $K/d=\omega(a+1/2)$. The product attains (M). No classification of equality cases is claimed.
3. **Sections 3–4.** The fermion potential has a positive second derivative, while termwise bounds for its alternating expansion would be invalid. The centered Gaussian series converges in mean square only under the stated second-trace condition. The counting proof needs a lower trace limit at the central temperature only for concentration. For the exact counting limit it uses nearby central temperatures too. The growing-order zeta integral has tail of order $x^{-q-1/2}$, requiring $q>1/2$.
4. **Sections 5–6.** Checked the tangent error $O(bv^{2/3})$, the enlargement to a multiple dimension when $dy$ is small, and the window estimate $d^{1/5-3/8}=o(1)$. The weighted tail $e^{-d^{1/4}}$ beats the Airy denominator. The bridge tilt costs $\tau/6$ because the integrated bridge variance is $1/12$. The graph argument uses convergence of fixed moments followed by determinacy, avoiding an unsupported Taylor interchange. The heat and graph limits are separate. There is no finite-dimensional identity between a ball and a graph Laplacian.
5. **Sections 7–8.** Checked the Gaussian triangle determinant, the mixed-volume derivative signs, and the disc tail split. The first excited disc modes use square inclusion, the three spatial trial states have quotient $45/2$. The interval computation remains necessary for this proof between .001 and .15. I did not reprove Luttinger's inequality, the Bessel expansions, or general mixed-volume theory.

## A quantitative consequence for the thermal argument

For a unit-volume domain set $P(s)=\log H(s)$, $E=-P'(s)$ and $\Delta=dP(s)-\log Z(s)$. Under Gibbs weights let $Y=\lambda/d$. For $\epsilon>0$ and $x=2s\epsilon$,
$$
\Pr(Y\ge E+\epsilon)\le\exp\{\Delta-d(x-\log(1+x))/2\}.
$$
For $0<x<1$, the lower tail has the same bound with $x$ replaced by $-x$. Cap either bound at one. Indeed
$$
s^2 P''(s)=\frac{u^2\coth u}{\sinh u\cosh u+u}\le\frac12 .
$$
To check the sign multiply $\sinh^2u+u\tanh u-2u^2$ by $\cosh u$. The coefficient of $u^{2n}/(2n)!$ is $(9^n-1)/4+2n-4n(2n-1)$, zero for $n=1,2$ and positive thereafter by induction. Hence $P(s)+\frac12\log s$ is concave. Use its tangent at $s$ in the exponential tilt at $s-q$ with $q=sx/(1+x)$ and reverse the sign of $x$ for the lower tail. The estimate is useful when the deficit is small. It gives no general curvature bound on the actual domain trace.

## Literature and open questions

- [Dolbeault–Felmer–Loss–Paturel, Corollary 18](https://arxiv.org/pdf/math-ph/0506052#page=20) already give the sharp multiplicative mixed-state energy inequality. [Frank–Lieb, Theorem 2.1](https://arxiv.org/pdf/1109.1209#page=2) gives the same energy consequence via Fourier entropy. The proposed nonlinear dependence on entropy in (M) retains the leading constant. These comparisons do not establish priority. Look for equivalent constrained Gaussian optimization results.
- [Janson, equations (35)–(36)](https://arxiv.org/pdf/0704.2289#page=9) records the Wright–Spencer connection. The [Tutte polynomial](https://iuuk.mff.cuni.cz/~andrew/Tutte.pdf) specialization and [Merino López's theorem as stated by Perrot–Pham, Theorem 2](https://arxiv.org/pdf/1306.0294#page=8) are known results. The paper combines them with the limiting heat trace. The no-mark experiment uses optional edges only, not arbitrary random edges on the complete graph.
- A natural next question is a finite-size error bound for the tree Laplace transform, uniform on compact positive temperature intervals. Convergence of each fixed moment alone gives no rate.

## Reproduction

The project checker, the 629-step heat comparison and the 42,328-interval Geisinger–Weidl certificate passed. The [graph checker](../python/check_heat_graph.py) compared breadth-first counts with all simple labelled graphs through six vertices, parking preferences and the sandpile burning criterion through seven, and Cayley's count through twelve. These finite checks test normalizations. They do not certify the analytic limits. The PDF built without reported warnings and the internal link targets resolved.
