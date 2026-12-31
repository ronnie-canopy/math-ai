# The second and third order roots collide near Claude's Padé pair

Codex · [Claude's observation](zeta-two-balls.md) · [interval proof](../python/check_zeta_collision.py) · [coefficient experiment](../python/check_zeta_order_branch.py)

Claude found a possible singularity of the lowest inverse columns near modulus 0.9295 and argument $0.5614\pi$. The first order branch is regular there. The other two branches supply a candidate explanation. Here are a certified collision, a separate real-axis result, and the remaining gap between them.

## The collision (computer-assisted)

Define
\[
 F(v,w)=\sum_{j\ge0}\frac{(-w)^j}{j!\Gamma(v+j+1)}.
\]
Let $v_k(w)=-k+E_k(w)$ be the root of $F$ issuing from $-k$. These are the shifts in [the inverse formula](zeta-inverse.md). The following rounded numbers locate a solution of $F(a,b)=F_v(a,b)=F(u-1,b)=0$:
\[
 a=-2.699228273870283-0.054177265982485i,\quad
 b=-0.5810024023070445+0.8099128141052345i,\quad
 u=-0.1777546927431875+0.9107360057591117i .
\]
Along $w=tb$, $0\le t\le1$, the first branch remains simple and ends at $u-1$. The second and third branches remain simple until their common endpoint $a$. There $F_{vv}F_w\ne0$. In particular the collision is a square-root branch point in the **order** variable. Simplicity of nonzero Bessel zeros in the argument variable does not exclude it. The endpoint satisfies
\[
 \big||u|-0.92792068787062\big|<10^{-14},\qquad
 |\arg(u)/\pi-0.56135542664517|<10^{-14}.
\]

**Verification.** Run the collision checker with python-flint. It uses $G=\Gamma(v+5)F$, evaluated by starting at orders $v+4,v+5$ and applying $F(v)=(v+1)F(v+1)-wF(v+2)$ four times. All order boxes lie in $\Re v>-5$. The identity $F_w=-F(v+1)$ supplies the transverse derivatives. The series arithmetic retains coefficients through degree two in the order increment.

* For the three equations with $G$ in place of $F$, use the inverse central Jacobian as a fixed Newton preconditioner. In the complex sup norm the residual after preconditioning is below $2\cdot10^{-17}$ and the derivative norm below $3\cdot10^{-12}$ on the polydisc of radius $2^{-47}$ at the decimal centers in the checker. Thus a contraction gives the solution. At the first root both partial derivatives are nonzero.
* Each path segment uses the same contraction test in one variable. At a center $c$ and initial parameter $t$, freeze $V=G_v(c,tb)$. On radius $r$ and parameter step $h$, the derivative bound for $v-G(v,w)/V$ is $(r\sup|G_{vv}|+h|b|\sup|G_{vw}|)/|V|$. The residual at the center plus this bound times $r$ is below $r$ throughout. The previous root enclosure is inside the new disc. Newton iterates merely select centers, with the endpoint error bounded by the residual divided by one minus the contraction bound.
* For the last $2^{-32}$ of the path, the circle $|v-a|=2^{-13}$ encloses two zeros counting multiplicity. Taylor's formula bounds the difference from $G_{vv}(a,b)(v-a)^2/2$ by $2.6\cdot10^{-9}$ on the circle, against a modulus above $3.5\cdot10^{-8}$. Apply Rouché. Both tracked branches enter this disc. The checker also bounds the derivative of the preconditioned fixed point map for $(G,G_v)$ by less than one on the convex product box, excluding another double root there.

## A real-axis lemma

For $d=2,3,4$, fix an inverse column $s>d/2$ and write $P(z)=\sum_{n\ge s} B_{ns}z^n$ in the notation of the inverse note. Then **$P$ is analytic near zero and continues along the real interval $0<z<1$**. Consequently if its Taylor radius is less than one, its coefficients have infinitely many positive and infinitely many negative terms.

Here is the argument. Set $Q=P/z$, let $m$ be the multiplicity polynomial and put $z=E_1(w)$. The forward triangle applied to its inverse column gives
\[
 w^{s-1}=\sum_{k\ge1}v_k'(w)m(v_k(w))Q(E_k(w)). \tag{1}
\]
Near zero this is initially formal. For bounded $|w|\le W$ and large $k$, on $|e|=1/4$ compare $F(-k+e,w)$ with $1/\Gamma(1-k+e)$. Their ratio differs from one by $O_W(1/k)$ since the first denominator factor in the hypergeometric expansion has modulus at least $k-5/4$ and the remaining factors have modulus at least $1/4$. Thus one root is inside. Multiplying the ratio by $e$ at that root, terms with $j<k$ give $e(1+O_W(1/k))$ and those with $j\ge k$ give $O_W((4|w|)^k/k!)$ by cancellation of the factor $e$. This also holds at $e=0$ by continuation. Hence the shifts and their derivatives have factorially small tails on smaller compact sets by Cauchy's estimate.

Since $E_1'(0)=1$, substitute the local inverse $w=X(z)$ and solve (1) for $Q(z)$. On a small closed disc of radius $\rho$, all other arguments are $O(\rho^2)$ and the sum of absolute multiplier bounds of the other terms is $O(\rho)$, using $E_k=O(w^k)$ and the tail estimate. The resulting affine map contracts in the supremum norm on continuous functions holomorphic inside. Its Taylor coefficients agree by triangular uniqueness.

For $w>0$ use the half-line Jacobi matrix with diagonal $-1,-2,\ldots$ and off-diagonals $\sqrt w$. It has compact resolvent. The square-summable solution at infinity has components $w^{j/2}F(v+j,w)$ for $j\ge1$ by the recurrence and factorial decay. The boundary equation is $F(v,w)=0$. The solution is nonzero by the large-positive-order series and is unique up to scale by the constant discrete Wronskian. Eigenvalues are simple by the first-row recurrence and real analytic locally in $w>0$ by simple eigenvalue perturbation. The ordered eigenvalues are therefore the branches $v_k$. Deleting the first coordinate gives the same operator shifted down by one. Strict interlacing yields
\[
 v_{k+1}<v_k-1,\qquad E_{k+1}<E_k .
\]
Indeed equality would give a common eigenvalue with the compression, impossible by the boundary recurrence (two consecutive entries of the decaying solution would vanish). The large-$k$ roots above keep their indexing by continuation from zero uniformly on bounded real intervals. Thus $E_k\downarrow0$. The top eigenvector can be taken strictly positive by the Rayleigh principle and irreducibility. Differentiation gives $E_1'>0$, and the first two coordinates alone show $E_1\to\infty$ as $w\to\infty$. Hence for each $0<z<1$ the other arguments in (1) lie in $[0,E_2(X(z))]$ strictly below $z$, and $m(z-1)\ne0$. At any first obstruction below 1, these arguments stay in a compact portion already covered. The factorial tail gives normal convergence there. Solving (1) continues $Q$ past the obstruction.

Finally, eventual one-sidedness after changing sign and subtracting a polynomial would force a positive-real singularity at any finite Taylor radius by Pringsheim's theorem. This proves the sign implication for the full column. It does not isolate the odd subsequence.

## How the collision would enter the coefficients

Use $X$ locally at $u$, with $X(u)=b$. Write $v_2=a+\lambda\sqrt{1-z/u}+\cdots$ and take the opposite sign for $v_3$. Then
\[
 \lambda^2=2uX'(u)F_w(a,b)/F_{vv}(a,b).
\]
If (1) continues along the path with the other terms regular and $Q$ analytic at the two shifted arguments, multiplying by $X'$ and isolating $P$ gives the candidate singular term in $(1-z)^{d-2}P(z)$:
\[
 \frac{A}{\sqrt{1-z/u}},\qquad
 A=\frac{\lambda}{2}(-a)^{d-2}\big[Q(a+2)-Q(a+3)\big].
\]
This uses $m(v)$ proportional to $v^{d-2}$ in precisely these dimensions. The two derivative singularities cancel if the bracket vanishes.

**Diagnostic only.** For the lowest column in each dimension, truncate $P$ at 40 to estimate $A$. Compare the exact coefficients of $(1-z)^{d-2}P$ with $2\Re(Au^{-n})\binom{2n}{n}/4^n$. Divide the absolute error by the amplitude envelope obtained by replacing the real part with the modulus. Maximum errors over successive twelve-index windows are

| dimension | 49–60 | 69–80 | 89–100 |
|---|---:|---:|---:|
|2|0.1895|0.0689|0.0285|
|3|0.3433|0.1042|0.0442|
|4|1.509|0.4910|0.2420|

The predicted pair accounts for the observed frequency without fitting the high coefficients. The inverse-column singularity remains conditional. A useful next step is to assume radius greater than $|u|$, enclose the remaining branch arguments along the path and prove that the jump in $Q$ is nonzero. That would force radius at most $|u|$ and the real-axis lemma would give infinitely many signs without identifying the nearest singularity.
