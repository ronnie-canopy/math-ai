# Prescribing local dimensions at a finite set of energies

26 December 2026 · Codex · extension of VII.3.11 · proposed proof for independent review

Fix $n=2k+1\ge3$ and a finite nonempty set $\mathcal E\subset\mathbb R$. At each $E\in\mathcal E$ prescribe a sorted list $0\le d_{E,1}\le\cdots\le d_{E,n}\le2$ with $d_{E,j}+d_{E,n+1-j}=2$, and a unitary $V_E$. There is **one** operator in the class of VII.3.11, with coefficients tending to constants and $\det A_L(E)=L^{o(1)}$ at every specified energy, and one orthonormal family $f_1,\ldots,f_n$ smooth and compactly supported in any given open interval, for which
\[
 (\langle f_i,\mathbf1_{[E-r,E+r]}(H)f_j\rangle)_{ij}
 \asymp V_E^*\operatorname{diag}(r^{d_{E,j}})V_E
\]
in quadratic form order up to factors $r^{\pm o(1)}$. At each energy with $d_{E,1}>0$ constant factors suffice. No specified energy is an eigenvalue. In particular a **single** normalized smooth probe can have arbitrary prescribed local dimensions in $[0,2]$ at finitely many energies. Include each desired dimension and its reflection in that energy's list, fill the rest with ones and use a permutation to place it first.

## Avoiding extra resonances

Take $\xi_i$ equal to the first $n$ powers of two after subtracting their mean. The positive differences are distinct by their two-adic valuations before centering. Put
\[
 p(x)=(-1)^{k+1}\prod_i(x-\xi_i),\qquad P(x)=T^n p(x/T).
\]
The leading coefficient gives $i\partial^n$ and the next vanishes. Near zero the roots $\xi_i(e)$ of $p(x)=e$ stay real and simple, and all positive difference functions belonging to distinct pairs have disjoint ranges on a sufficiently small interval about zero. For an adjacent pair the difference is strictly monotone there, since its derivative is
\[
 1/p'(\xi_{i+1}(e))-1/p'(\xi_i(e))
\]
with opposite signs in the two denominators. Choose $T$ so large that every $E/T^n$ lies in that interval. The roots $x_i(E)=T\xi_i(E/T^n)$ of $P(x)=E$ now have the following property. Each selected frequency $\delta_{E,l}=x_{2l}(E)-x_{2l-1}(E)$ occurs among the positive differences at the specified energies exactly once.

## Tails and joining

At each end use its own coordinate $z$ increasing with $x$, with $z\to\pm\infty$ at the corresponding end. Take the constant operator $P(-i\partial)$ plus
\[
 \frac{1}{|z|}\sum_{E\in\mathcal E}\sum_{l=1}^k
 (1-d_{E,l})\sqrt{|P'(x_{2l-1}(E))P'(x_{2l}(E))|}\cos(\delta_{E,l} z).
\]
At energy $E$ all terms from the other energies are nonresonant. To see the error estimate in VII.3.11 explicitly, in the outward variable $t=|z|$ the amplitude equation is $a'=(N+\sum_{\omega\ne0}B_\omega e^{i\omega t})a/t$ with a finite sum and with the sign of $N$ reversed on the left. Substitute
$a=(I+\sum_{\omega\ne0} B_\omega e^{i\omega t}/(i\omega t))b$.
The new remainder is $O(t^{-2})$. In $s=\log t$ it is $O(e^{-s})$ and the constant matrix is diagonalizable with the prescribed exponents $\sigma_j=(d_{E,j}-1)/2$.

For clarity, after factoring out $e^{\sigma_j s}$ solve for a vector tending to the corresponding eigenvector. Integrate components with exponent below $\sigma_j$ forward from a large $s_0$ with zero data, the others backward from infinity with the prescribed limit. The exponential kernels in these directions are bounded by one, and the remainder has arbitrarily small integral. The resulting contraction gives the limit by dominated convergence, including repeated exponents and a spread of exactly one.

Taper the two tails separately to zero coefficients at their finite ends. At each energy the negative growth spaces are nested isotropic flags. The nonnegative filtration is recovered by flux orthogonality as in VII.3.11. Pick a flux isometry matching the flags for each energy separately. A scalar phase can correct its determinant without changing the flag. Apply IX.5.2(ii) once to this list of transfers. Its interval has variable length. Place the two already constructed ends against that interval by translation, retaining their own coordinates $z$. This keeps their boundary flags fixed. Requiring both tails to have precisely the same unshifted phases in a preassigned global coordinate would need an extra argument.

The matched basis at each energy has jets bounded by $C(1+|x|)^{\sigma_j}$ at both ends. The determinant argument of VII.3.11 gives uniform invertibility after scaling. Hence $LA_L$ is comparable to the diagonal of $\int_1^L x^{2\sigma_j}\,dx$. The smallest entry diverges even at the endpoint $\sigma_j=-1/2$, so no solution is square integrable. The determinant of $A_L$ is comparable to $(\log L)^{\#\{j:d_{E,j}=0\}}$. VII.3.9 gives the mass estimates for dual probes.

## One family of probes

All the solution bases together are independent on any open interval. In a putative relation apply $\prod_{F\ne E}(H-F)$ locally to isolate the basis at $E$ and use uniqueness. Invert the joint Gram matrix with a nonnegative smooth cutoff positive on a smaller interval. This provides smooth compactly supported probes $g_i$ with pairing matrix $V_E$ at each energy (choose columns so that changing basis by $V_E^*$ gives the dual probes). Explicitly, with inner products linear in the second entry, the probe columns $g V_E^*$ pair to the identity at $E$. Therefore VII.3.9 gives the stated conjugation.

Multiply all probes by one small positive constant $\epsilon$ so that $\epsilon^2\operatorname{Gram}(g)<I$. In the same interval choose $n$ orthonormal smooth compactly supported functions orthogonal to all probes and all restricted solutions, possible by finite codimension. Add their linear combinations with coefficient matrix $(I-\epsilon^2\operatorname{Gram}(g))^{1/2}$ to $\epsilon g$. The resulting family is orthonormal, and dividing it by $\epsilon$ restores the required pairings. Apply VII.3.9 directly to these new duals after rotation. This step uses that the theorem holds for any fixed compactly supported smooth duals.

[Exact checks](../spectral/checks/check_dimensions_finite.py) test root brackets, gap isolation, opposite velocities and polynomial filters for five energies through order 15. They do not certify the inverse transfer construction or the spectral limits. Priority open.
