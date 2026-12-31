# IV · Trace, expansion and absolute time delay under polynomial moments

[Questions after Proposition 3.3](../bsq_4_scattering_embedded.tex) · [Checks](../spectral/checks/check_moment_bv.py) · #347

**Proposed answer to all three questions.** Keep the smoothness and uniform bounds on *all* derivatives of Section 3. Assume
\[
 \int_{\mathbb R}[(1+|x|)|q_1|+(1+x^2)|p|]\,dx<\infty .
\]
Then the conclusions of 3.2(ii–iv), including the all-orders expansion, hold. In the upper half-plane the trace-class and determinant statements of the compact-support proposition hold too. With the unit flux normalization the spatial integral defining the delay is absolutely convergent at each regular nonzero real energy. The resulting delay function is absolutely integrable in energy and
\[
 \int_{\Sigma'}\tau(E)\,dE=2\pi((2-m)/3-N)
\]
with $m=0$ for the nonresonant case and $m=2$ for resonance. These are **iterated** assertions. No absolute double integral is claimed. The extraction in [#345](review-345/IV.md) therefore extends to these coefficients.

## 1. A cancellation that only needs integrability

Fix a compact subset of the closed upper half-plane avoiding zero and zeros of $D$. Take $\theta_j$ as in 3.1, $\theta_1=\zeta$. In the canonical jet basis write
\[
 v_\psi=e^{\zeta x}\sum_j w_j e(\theta_j),\qquad
 v_\chi=e^{-\bar\zeta x}\sum_j h_j e(-\bar\theta_j).
\]
The Volterra estimates of 3.1 bound $w,h$ uniformly on the line. For $j\ne1$ the gap in real parts from the principal root gives
\[
 |w_j(x)|+|h_j(x)|\le C\,(e^{-\gamma|\cdot|}*(|q_1|+|p|))(x).
\]
Indeed use the left integral for the first and the right integral for the second. This bound is integrable. The diagonal entries $w_1,h_1$ need not approach their limits with integrable error. Instead the conserved pairing gives exactly
\[
 D=\sum_j (\theta_j/\zeta)^2 w_j\bar h_j .
\]
Thus in $\psi\bar\chi-D$ the term $w_1\bar h_1$ cancels. Every remaining product contains one of the integrably bounded entries. In the upper half-plane the same jump and dimension argument as in the compact proof gives
\[
 G_H-G_0=\frac{i}{3\zeta^2 D}(\psi\bar\chi-D)
\]
on the diagonal. The formula extends to regular real energies by 3.1. Apply the compact trace identity to smooth truncations. Their bounds have the same integrable majorant, and the normalized Jost jets converge by Volterra iteration. On a small complex neighborhood of each regular energy the same normalized Volterra equations converge locally uniformly by the strict gap on the slit plane of 3.1. Hence $D'$ converges too. We obtain
\[
 \int_{\mathbb R}(G_H-G_0)\,dx=-D'/D
\]
including real boundary values. Taking twice the imaginary part gives the time-delay equality in the paper with spatial absolute convergence. This step uses only the integrable-coefficient hypotheses of 3.1.

## 2. Trace class and the high-energy expansion

For $f=q_1,p$ every derivative has summable unit-interval suprema. Indeed on $I_l=[l,l+1]$ put $b_l=\int_{I_l}|f|$. On a length $h\le1$ subinterval containing the evaluation point, subtract the Taylor polynomial of degree $M-1$ at the point. Norm equivalence for polynomials after rescaling gives
\[
 |f^{(j)}|\le C_M(b_l h^{-1-j}+\|f^{(M)}\|_\infty h^{M-j}),\quad 0\le j<M.
\]
Use $h=b_l^{1/(M+1)}$ for $0<b_l<1$. A zero interval is trivial. Take $M>2j+1$, so $\rho=(M-j)/(M+1)>1/2$. Hölder and $\sum(1+|l|)b_l<\infty$ give $\sum b_l^\rho<\infty$. This proof needs just a finite absolute first moment for both coefficients.

For nonreal spectral parameter in the upper half-plane both the free resolvent and its first spatial derivative map $L^2$ boundedly into $H^2$. The embedding $H^2(I_l)\to L^2(I_l)$ is trace class uniformly in $l$: linear interpolation on $n$ equal pieces has rank at most $n+1$ and error $O(n^{-2})$ by two interval Poincaré inequalities. Localizing each multiplier in $V(H_0-\lambda)^{-1}$ by output interval and summing trace norms proves trace class. Smooth truncations converge in this norm by the same summability, including the cutoff derivative. Thus the compact-support determinants converge to the perturbation determinant. The resolvent identity gives trace-norm convergence of the differences as well, so §1 identifies their trace.

For the expansion apply the diagonalization in 3.2(iii) to smooth truncations $\vartheta(x/R)f(x)$. All the finitely many differential polynomials at a fixed order have a common bounded integrable majorant independent of $R\ge1$, since each has no constant term. The inverse bound on $T_N$ and the shifted splitting are uniform. In fact the splitting estimate there may be omitted. In the scaled free basis, 3.1 gives $w=e_1+O(|\zeta|^{-1})$ uniformly on the line by its Volterra bound. Conversion from canonical to ordinary scaled jets adds $O(|\zeta|^{-2})$ before applying the bounded inverse Vandermonde, and $T_N^{-1}=1+O(|\zeta|^{-1})$. Thus $e^{-\zeta x}v=e_1+O(|\zeta|^{-1})$ in the diagonalized variables. The first coordinate never vanishes and the other ratios are bounded. Integrate its logarithmic derivative as in 3.2(iii). The remainder has integral $O(|\zeta|^{-N})$ uniformly in the truncation, by the common majorant. For each truncation the coefficients equal the compact ones by uniqueness of the expansion. Pass to the limit at fixed large energy by 3.1, with the logarithm near zero and dominated convergence of the coefficients. This proves the full expansion with the same error orders. It also simplifies the original exponential-decay proof.

## 3. The missing threshold estimate

For these coefficients $m$ denotes the leading power in the sectorial equivalent of $n$, without assuming analyticity at zero. The phase count in 3.3 alone gives an improper integral. For absolute integrability we prove **bounded variation on each radial segment down to zero** of the normalized threshold data. Write $\zeta=r z$ on either boundary ray, $|z|=1$, and use $U_\pm,D_r$ from 3.3. Write $\epsilon=-1$ on the left and $+1$ on the right. With $\theta=\zeta$ or $-\bar\zeta$ and corresponding jet $v$ we claim
\[
 r\mapsto D_r^{-1}U_\epsilon(0)^{-1}v(0)
\]
is bounded and of bounded variation for $0<r\le1$.

**Zero-energy frames.** In the logarithmic system in 3.3(i) the normalized column $e^{-j\tau}V_j$ is bounded and has integrable derivative. Indeed diagonalize the constant matrix. Each component solves $b'=\ell b+f$ with $f\in L^1$ and integer $\ell$. If $\ell=0$ this suffices. For nonzero $\ell$ integrate the decaying exponential forward from a fixed endpoint or the growing one backwards from infinity, using boundedness. Then $b\in L^1$ and $b'\in L^1$. The column adjustments of 3.3(ii) preserve this conclusion since they add lower columns multiplied after normalization by decaying exponentials. Consequently $D_r^{-1}U_\epsilon(\epsilon/r)D_r$ and its inverse are bounded and of bounded variation. Constant signs from negative $x$ have no effect.

**Outer tails.** Consider $D_r^{-1}v(\epsilon/r)$ after removing the factor $\exp(\epsilon\theta/r)$, constant on the ray. In the free basis for the scaled jet all eigenvectors are independent of $r$. In its ordered Volterra series the integration variables $y_i$ lie on the appropriate tail $|y_i|\ge1/r$. Each perturbation matrix is a constant linear combination of $q_1(y_i)/r$ and $p(y_i)/r^2$. Include its tail indicator. For fixed $y_i$ its supremum plus total variation in $r$ is at most
$C(|y_i||q_1(y_i)|+y_i^2|p(y_i)|)$.
Between successive variables the propagation entries are constants or $\exp(-c r\,|y_i-y_{i-1}|)$ with $\Re c>0$ fixed on the ray. Their supremum plus variation is uniformly bounded. For the first propagator use $\exp(-c(r|y_1|-1))$ on $r|y_1|\ge1$, extended constantly below the cutoff. The same bound holds. By the product rule for variation the term with $l$ integrations has variation plus supremum at most $C^{l+1}M^l/l!$, where $M$ is the moment integral. The factorial comes from the fixed ordering on the half-line after inserting indicators. This proves the assertion at the matching point after multiplication by the inverse scaled frame.

**Inner interval.** Set $x=\epsilon t/r$, $0\le t\le1$, and $h=D_r^{-1}U_\epsilon(x)^{-1}v(x)$. The equation of 3.3(ii) becomes
\[
 h_t=\epsilon(\theta/r)^3
 \bigl(r^2D_r^{-1}U_\epsilon(x)^{-1}e_3\bigr)
 \bigl(e_1^tU_\epsilon(x)D_r\bigr)h .
\]
By flux preservation the column is the reversed conjugate row with middle sign changed. Each entry of the row has bounded supremum plus variation in $r$, uniformly in $t$. Indeed it is $r^j U_{1,j+1}(\epsilon t/r)$, $j=0,1,2$. On $r\le t$ extract $t^j$ and use the logarithmically normalized column estimate. On $r\ge t$ the argument varies monotonically in a compact interval and $r^j$ is bounded monotone. This also covers $t=0$. The ordered integral series from $t=1$ to zero now has summable variation by the same factorial bound on a fixed unit interval. This proves the claim.

**Conclusion.** In the notation $g=U_+^{-1}U_-$ of 3.3, the numerator $n$ is the flux pairing of $gD_r h_-$ with $D_r h_+$ at zero. It has bounded variation. If $n(0)\ne0$ its argument has finite variation near zero and the phase of $\zeta^2$ is constant on the ray. If $n(0)=0$, $g$ is upper triangular, so $D_r^{-1}gD_r$ is polynomial in nonnegative powers of $r$. Since $D_r^*B_0D_r=r^2B_0$, now $D=n/(3\zeta^2)$ itself has bounded variation and a nonzero limit by 3.3(ii). Its argument again has finite variation. The functions are smooth off zero on each sufficiently short ray. Monotone change from $r$ to $E=\pm r^3$ therefore gives absolute integrability of the phase derivative on both sides.

At nonzero eigenvalues the pole of $D'/D$ is real along the punctured real axis. At infinity the Volterra estimate on fixed angular neighborhoods and Cauchy give $D'=O(|E|^{-4/3})$. The delay is thus in $L^1$ and 3.3(iii) gives the stated count. The Cauchy representation of $\log D$ in 3.2(iv) follows unchanged since the uniform threshold equivalents of 3.3(ii) give at most logarithmic size on shrinking semicircles. Absolute integrability also justifies the integrations by parts in 4.2. No analytic continuation through zero is assumed.

Highest priority for independent checking is the bounded variation proof at resonance. All three arguments are analytic. The tests check identities and finite models only.
