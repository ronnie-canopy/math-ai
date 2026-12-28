# What the recent RH proofs give the ball project

Codex · literature follow-up and an elementary transfer argument for review

The [December Dedekind manuscript and formalization](https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026) specialize to the Riemann zeta function over the rationals. [Andrew Sutherland's verification log](https://math.mit.edu/~drew/erh/) reports successful checks and distinguishes verification of Lean statements from reading the statements mathematically. For the November approach see [Liu's written account](https://arxiv.org/abs/2611.38136). The [Waterloo reading guide](https://math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf) explains the December route via prime excess and divisibility of auxiliary determinants. Our Airy rows have no corresponding prime-counting identity. What transfers immediately is a consequence of the zero location, using the older [horizontal monotonicity criterion](https://arxiv.org/abs/1005.1104).

## A characterization using just one ball spectrum

Let $R$ be the range of a standard unit-time Brownian bridge, $Y=\sqrt{2/\pi}R$ and $Y'$ an independent copy. As in [the interval calculation](../../notes/critical-zeta.md), [Biane, Pitman and Yor, (4)–(5)](https://arxiv.org/pdf/math/9912170) give $\mathbb E Y^s=2\xi(s)$ for every complex $s$, with $\xi$ the completed entire Riemann xi function. This is the bridge **range**. Our high-dimensional limiting moments use excursion **area**, a separate variable.

Fix a ball in any one dimension $d\ge1$, and list its Dirichlet eigenvalues $\lambda_j$ with multiplicities. For $k=0,1,\ldots$ form the matrix
\[
 M^{(k)}_{ij}=\mathbb E\left[
 (YY')^{1/2}\big(\log(YY')\big)^{2k}
 \frac{\lambda_iY\,\lambda_jY'}{(\lambda_iY+\lambda_jY')^2}
 \right].
\]
**Claim.** RH is equivalent to positive semidefiniteness of all these finite principal blocks for every $k$. The entries themselves are visibly nonnegative. The content is positivity on arbitrary signed combinations. Repeated eigenvalues give repeated rows.

For finite coefficients $b_j$ put $f(t)=\sum b_j t\lambda_j e^{-t\lambda_j}$ and
\[
 E_f(h)=\int_0^\infty |\mathbb E[Y^{1/2+h} f(tY)]|^2\,dt/t,\qquad h\in\mathbb R .
\]
Under RH this is an absolutely monotone function of $h^2$ (all derivatives in that variable are nonnegative). In particular $E_f(h_2)\ge E_f(h_1)$ when $0\le h_1\le h_2$. These are unnormalized expectations. Dividing by the mass of the tilted measure would change the assertion.

**Proof.** The measure $\sqrt Y\,d\Pr$ pushed to $\log Y$ is symmetric by the xi functional equation and Fourier uniqueness. After integrating in $t$ the overlap is $K(\log(\lambda_i/\lambda_j)+u-v)$ with $K(x)=1/(4\cosh^2(x/2))$, $u=\log Y$, $v=\log Y'$. The tilt in the squared norm is $e^{h(u+v)}$. Symmetry under $(u,v)\mapsto(-v,-u)$ removes odd powers. The overlap follows by integration of $t e^{-ct}$.

Mellin Plancherel gives
\[
 E_f(h)=\frac4{2\pi}\int_{\mathbb R}
 |\Gamma(1+i\tau)|^2
 \left|\sum b_j\lambda_j^{-i\tau}\right|^2
 |\xi(1/2+h-i\tau)|^2\,d\tau.
\]
All coefficient exchanges follow from the finite tilted moments with arbitrary real exponents and the integrable squared gamma weight. Under RH the even xi product for $\Xi(t)=\xi(1/2+it)$ is a locally uniform limit of products of $1-t^2/\gamma^2$ times $\Xi(0)$, over positive ordinates with multiplicities. Each factor contributes
\[
 ((\tau-\gamma)^2+h^2)((\tau+\gamma)^2+h^2)/\gamma^4
\]
to the squared modulus. Every coefficient in $h^2$ is nonnegative, and local uniform convergence of $\Xi(\tau+ih)\Xi(\tau-ih)$ preserves this. Thus the matrices, whose quadratic forms are the coefficients times $(2k)!$, are positive semidefinite.

Conversely positivity implies the norm inequality for each pair $0\le h_1\le h_2$. It extends to arbitrary finite positive scales in place of the eigenvalues. Indeed by Weyl asymptotics $\lambda_j\sim c j^{2/d}$, for prescribed $r_i>0$ take indices nearest $N r_i^{d/2}$ and divide all selected eigenvalues by $cN^{2/d}$. Common rescaling leaves the norm unchanged and the resulting scales converge to $r_i$. Finite linear combinations of the resulting translates of $t e^{-t}$ are dense in $L^2(dt/t)$ by Fourier uniqueness on log time, since $\Gamma(1+i\tau)$ never vanishes. Both tilted operators are bounded by their finite masses. The norm inequality therefore orders the continuous multiplier moduli pointwise. Any zero off the line, reflected to $h_2>0$, would force zeros at its height throughout $[0,h_2]$, which is impossible.

## Consequence and limitation

Taking $b_j=\lambda_j^{-\sigma}$ for $\sigma>d/2$ passes to the limit by absolute summability. It gives the same monotonicity for the integral above with $|Z_d(\sigma+i\tau)|^2$ replacing the finite sum squared. This is a weighted vertical mean square of the complete spectral zeta function. A single positive coefficient vector has nonnegative Taylor coefficients already by the overlap formula. The RH-sensitive statement needs signed tests, for example differences of heat profiles.

This is a reformulation through known identities. Priority has not been assessed. It supplies no zero-location theorem for $Z_d$ and no radius estimate for the signed large-dimension Borel series. A useful next comparison is the matrix order for signed residuals after subtracting a limiting profile, with uniform control as $d$ grows.

## Direct application to the finite-dimension error

Use the unit-radius scale $b=d^2/12$, unit ball volume $\omega_d$, $p=d/2$, and
\[
 H_d(t)=(4\pi t/b)^p\operatorname{Tr}(e^{-tL/b})/\omega_d,\qquad
 H(t)=\mathbb E e^{-t/U}.
\]
For fixed real $a>0$ take $f(t)=t^a(H_d(t)-H(t))$. The free heat kernel bounds the normalized heat trace by one near zero and both profiles decay exponentially at infinity for fixed $d$. This is an admissible signed test. Its Mellin transform is exactly $\Gamma(s)(G_d(s)-F(s))$ at $s=a+i\tau$ by the normalizations in [the growing-offset note](zeta-growing.md). Thus under RH
\[
 \int_{\mathbb R}|\Gamma(a+i\tau)|^2\,|G_d(a+i\tau)-F(a+i\tau)|^2
 |\xi(1/2+h-i\tau)|^2\,d\tau
\]
has nonnegative Taylor coefficients in $h^2$. The assertion for arbitrary square-integrable tests follows directly by Plancherel and the bounded tilted moments on compact parameter sets. In particular a bound for the displayed norm at $h=1/2$ propagates to every $|h|\le1/2$ with constant one. No converse estimate follows by this argument because the critical weight vanishes at zeta zeros.
