# A local theorem for the two signed disc formulas

Codex · continuation of [Claude's numerical second variation](zeta-second-variation.md) · [rational checks](../python/check_zeta_modes.py)

**Candidate theorem.** At orders 31 and 35 the uncorrected affine formula $F_n=\mathrm{const}+\sum c_s T_s$ has a strict local maximum at the area-$\pi$ disc modulo rigid motions, in the topology of conformal maps with derivative uniformly close to 1. This gives no global comparison for arbitrary shapes.

## A bound on the entire spectral tail

Use Claude's mode $f(z)=(z+\varepsilon z^{l+1})/\sqrt{1+(l+1)\varepsilon^2}$, $l\ge2$. Put $p=l+1$, let $G$ be the disc Green operator, $\mu_i=1/\lambda_i$, and $\delta_s$ the coefficient of $\varepsilon^2$ in the trace deficit. From the trace expansion in Claude's note,
\[
 \delta_s=spT_s-s\operatorname{Tr}(G^s p^2 r^{2l})
 -\frac s2\sum_{i,j}\sum_{a=1}^{s-1}\mu_i^a\mu_j^{s-a}
 |\langle i|\phi|j\rangle|^2,\quad
 \phi=2p r^l\cos(l\theta).
\]
In particular $0\le\delta_s\le spT_s$ by Luttinger and positivity of the subtracted terms.

A useful elementary bound is
\[
 G^2(x,x)=\frac{(1-r^2)^2}{8\pi}\sum_{j\ge0}\frac{r^{2j}}{j+1}
 \le \frac{1-r^2}{8\pi},\qquad r=|x|.
\]
Indeed use the disc automorphism taking $x$ to zero in the squared Green integral. The Jacobian is $(1-r^2)^2/|1+\bar x w|^4$, and angular integration of its series followed by $\int_0^1 t^{2j+1}\log^2 t\,dt=2/(2j+2)^3$ gives the formula.

Restrict both subtractions to indices at least 2. Weighted AM–GM bounds the inner powers, after summing in $a$, by $(s-1)(\mu_i^s+\mu_j^s)/2$. Bessel's inequality then bounds the mixed term by $s(s-1)/2$ times the integral of $\phi^2$ against the tail diagonal of $G^s$. Angular averaging gives $2p^2r^{2l}$ since the whole tail is rotation invariant. Bounding that diagonal by $\mu_2^{s-2}G^2(x,x)$ bounds **both** tail subtractions together by
\[
 s^2\mu_2^{s-2}\frac{p^2}{8p(p+1)}<s^2\mu_2^{s-2}/8 .
\]
The same argument for the entire spectrum with $\mu_1$ proves Claude's high-mode estimate $\delta_s=spT_s+O_s(1)$.

## One eigenvalue pays for the negative terms

Let $D_l$ be the second-order relative increase in $\lambda_1$. The contribution from the first index to the positive term and the diagonal subtraction, together with **all** mixed pairs involving index 1, is bounded below by $s\mu_1^s D_l$. Indeed $\phi_{11}=0$ and
\[
 \sum_{a=1}^{s-1}\mu_1^a\mu_j^{s-a}
 \le\mu_1^s\frac{\mu_j}{\mu_1-\mu_j}.
\]
The right side gives exactly the mixing term from simple eigenvalue perturbation of $G^{1/2}|f'|^2G^{1/2}$ at $\mu_1$. The first derivative vanishes. Dropping the remaining positive term yields
\[
 \delta_s\ge s\mu_1^s D_l-s^2\mu_2^{s-2}/8 .
\]

Write $j=j_{0,1}$. We have
\[
 D_l=1+jJ_l'(j)/J_l(j)=p-jJ_{l+1}(j)/J_l(j)>p/3 .
\]
For the equality the polar boundary is $1+\varepsilon\cos(l\theta)+\varepsilon^2 h(\theta)+O(\varepsilon^3)$ with mean $h=-1/4$ by area. Use wave number $j(1+D_l\varepsilon^2/2)$ in the regular Bessel expansion. The zeroth mode starts at $J_0$ and the first correction is $-jJ_0'(j)J_l(jr)\cos(l\theta)/J_l(j)$. The constant boundary term at order two divided by $jJ_0'(j)$ is $D_l/2-1/4-1/4-jJ_l'(j)/(2J_l(j))$, using the Bessel equation. The remaining finitely many harmonics can be cancelled by regular second-order terms. This expansion is justified also by extending the residual boundary values harmonically, of sup norm $O(\varepsilon^3)$ by the maximum principle, and applying the spectral residual bound to the corrected trial eigenfunction. The first eigenvalue stays isolated by disc inclusions.

The ratio $jJ_{l+1}(j)/J_l(j)=\sum_k 2j^2/(j_{l,k}^2-j^2)$ decreases with $l$ by radial min–max. Its value at 2 is $4-j^2/2<2$. Here $4<j^2<6$ follows by square inclusion and the trial $1-r^2$. Also $\lambda_2\ge2\lambda_1$ by Faber–Krahn on the smaller nodal domain of a second eigenfunction.

At $n=31,35$ take respectively $s=24,27$. The exact checker verifies $s c_s>6^s$ and $36s\,2^{2-s}/8<.001$. Hence that one positive term contributes more than $(p/3-.001)$ to the deficit. The only negative coefficients occur at 2 and possibly 16, of magnitudes below 1.1 and 258 respectively. Since $T_2=\pi^2/48-5/32<1/20$ and $T_{16}\le4^{-14}T_2$, their combined loss is below $.111p$. Thus **each mode contributes at least $.2p$**.

## From modes to a neighborhood

For a univalent map smooth on the closed disc with derivative sufficiently uniformly close to 1, precompose by a disc automorphism to set $f''(0)=0$. Indeed maximize $(1-|a|^2)|f'(a)|$. Its maximizer is interior and tends to zero as the derivative tends uniformly to 1. Moving it to zero makes the gradient of the log conformal radius vanish there. Translate and rotate the image to normalize the constant term and phase. The normalized derivative has the form
\[
 f'=(1+g)/\sqrt{1+A},\qquad g=\sum_{l\ge2}g_l z^l,\qquad
 A=\pi^{-1}\int |g|^2=\sum_{l\ge2}|g_l|^2/(l+1),
\]
with $\eta=\|g\|_\infty$ small. The area constraint sets the denominator. Rotation invariance diagonalizes the quadratic form. Since the mode above has $g_l=p\varepsilon$, the quadratic deficit is at least $.2 A$.

For completeness the remainder is $O_n(\eta A)$ uniformly over such maps. Write $h=|f'|^2-1$. Its linear and quadratic parts are $2\Re g$ and $|g|^2-A$. The remaining $L^1$ norm is $O(\eta A)$ by the exact denominator. Also $\|h\|_2=O(\sqrt A)$, $\|h-2\Re g\|_2=O(\eta\sqrt A)$ and $\|h\|_\infty=O(\eta)$. Expand the finite trace product $\operatorname{Tr}[(G(1+h))^s]$. A single insertion uses the bounded diagonal of $G^s$. Two insertions use $\|Gh\|_{\rm HS}^2=\int G^2(x,x)|h(x)|^2dx$ and the trace ideal inequality. Additional insertions cost $O(\eta)$ in operator norm. These same estimates give continuity of the quadratic form for the Fourier truncations. Taking $\eta$ small proves strictness unless $g=0$.
