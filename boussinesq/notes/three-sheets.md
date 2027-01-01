# What one Green branch remembers about the three sheets

RD's question · Codex · 2026-12-19 · Draft for independent reading alongside [Paper 0](../tex/bsq_0_green_jacobi_inversion.tex), Corollary 4.2, Theorem 4.4 and §6. The group classification is standard covering theory. The self-adjoint obstruction and finite expansion bound below are candidate corollaries. Priority has not been checked.

## Walking around a branch point

The roots are functions of the moving variable $z$. Start at an ordinary point, number the three roots, follow them around a closed loop avoiding the branch values, and read off the new numbering. A loop around infinity cycles all three. A loop around an ordinary double collision swaps two and leaves one fixed. A cycle and one such swap generate every permutation. These permutations preserve polynomial identities over $\mathbb C(z)$ by analytic continuation. They therefore act on the **splitting field**. Specializing $z$ to a number and asking about arithmetic over $\mathbb Q$ is a separate question.

Write

$$
 P=y^3+S(z)y-T(z),\qquad \Delta=-4S^3-27T^2,
$$

with $T$ monic of degree $m>1$, $3\nmid m$, $\deg S\le\lfloor 2m/3\rfloor$ and smooth affine curve. Use the smooth completion. There is one point at infinity with $z=\zeta^3$, $y\sim\zeta^m$. Indeed, scaling by $\zeta^m$ gives three simple limiting cube roots of unity, cyclically permuted since $3\nmid m$. This also proves irreducibility by transitivity.

**Dichotomy.** The group over $\mathbb C(z)$ is cyclic of order three exactly for $S\equiv0$. Otherwise it is $S_3$ of order six.

At a finite double root $a\ne0$, $P_{yy}=6a\ne0$ and smoothness gives $P_z\ne0$. The map has local degree two and $\Delta'=54T P_z(z,a)\ne0$. At a triple root $S=T=0$, smoothness forces $T'\ne0$, the local degree is three and $\Delta$ vanishes to order two. Since $\deg\Delta=2m$, absence of double collisions would give $m$ distinct common zeros of $S,T$, forcing $S=0$. In that case $y^3=T$ and $y\mapsto\omega y$ with $\omega=e^{2\pi i/3}$ gives all conjugates in the same field. This proves the dichotomy directly. For the general discriminant criterion see [Keith Conrad, *Galois Groups of Cubics and Quartics*](https://mate.dm.uba.ar/~aldoc9/Clases/2014/Algebra3/Notas/Conrad.pdf).

A global automorphism fixing $z$ on the **original curve** must commute with continuation. For $S_3$ its permutation is central, hence trivial. The rotation $\zeta\mapsto\omega\zeta$ used in the expansion at infinity still works locally. Also, for real coefficients the cyclic case has only one real component, since every point of the real projective $z$-line has precisely one real preimage, including infinity. Thus two or more real components already force $S_3$. The certified example in [the Conjecture 3 check](../python/check_conjecture3_certified.py) has

$$
 \Delta=4(8z+238)^3-27(z^4-192z^2-836z+680)^2 .
$$

It has eight distinct real zeros, each giving a transposition. Smoothness matters to the criterion. On the singular model $y^3-3zy-(z+z^2)=0$ one has $z=u^3$, $y=u+u^2$ and cyclic monodromy despite $S\ne0$.

## A restriction from the self-adjoint operator

**Candidate corollary to II.2.6(i).** Under the commuting, formally symmetric hypotheses of [Part II](../tex/bsq_2_floquet_three_point.tex), assume the affine spectral curve is smooth in the real spectral coordinates $(\lambda,\eta)$ and has the coprime degrees above with $m>1$. Then its geometric Galois group is **always** $S_3$. This includes the smooth normalized class of V.2.3. The conclusion concerns a symmetric commuting partner as well as a self-adjoint $H$.

Depress the cubic by a real polynomial translation of $\eta$, which preserves reality on the real axis. If it were cyclic the dichotomy gives

$$
 \eta^3=R(\lambda)
$$

with $R$ real of degree $m$ and all zeros simple. A nonzero real leading factor makes no difference to the dichotomy. Use the eigenvalue $\eta_-(\lambda)$ of the partner on the one-dimensional left Weyl space in the upper half plane. It is holomorphic there, including at collisions. Indeed the analytic nonvanishing local jet spanning that line gives the scalar by taking the ratio in a nonzero coordinate, as in the opening of the [proof of V.2.3(i)](../tex/bsq_5_recovery_nonuniqueness.tex). A cube of a holomorphic function cannot have a simple zero there. Conjugation now puts **all** zeros of $R$ on the real axis.

Off these zeros there is exactly one real root and a conjugate pair. By II.2.6(i) the boundary value of $\eta_-$ from above is one of the **nonreal** roots. The real eigenline has negative flux, whereas the upper half-plane Weyl line has positive flux and its limiting line has nonnegative flux. This argument concerns the partner eigenvalue, not the imaginary part of the diagonal Green function.

Now write $R=c\prod_{j=1}^m(\lambda-a_j)$, $c$ real, and take the upper half-plane logarithm of each factor with argument in $(0,\pi)$. The holomorphic cube root must equal a fixed $\omega^k$ times the product of these cube roots times the real cube root of $c$. At a real point with exactly $j$ zeros to its right the phase relative to a nonzero real number is

$$
 \frac{(2k+j)\pi}{3}.
$$

For $j=0,1,2$ one of those phases is a multiple of $\pi$ for every $k$. All three intervals exist since $m\ge2$. This contradicts the flux condition.

This also gives a test on singular models of the special form $\eta^3=R$. Nonreal zeros must have multiplicity divisible by three. Remove real polynomial cube factors. In order from the right, the cumulative multiplicities of the remaining real zeros, starting with zero, must avoid one residue modulo three. Hence the remaining multiplicities must alternate between one and two. This is only a necessary condition. For example the singular free curve $\eta^3=\lambda^m$ has just one remaining zero and is consistent with the test. The smooth $m=1$ case likewise escapes the argument.

## An inverse consequence at a single fixed x

The field-generation step is already in II.3.1(ii),(v) for the self-adjoint case. The point here is the short proof from the order at infinity, the normalization in Paper 0's complex setting and the explicit **finite** bound.

**Claim.** In the smooth normalized class above, the exact Laurent germ of a single Green sheet $f$ determines the pointed cover, $m,S,T$ and the numerator $F_m y+\alpha_m$ at this $x$. If $m\le M$ is known, coefficients through $\zeta^{-(12M-2)}$ suffice for uniqueness.

Use the convention of Paper 0,

$$
 f=\frac{F_m(z,x)y+\alpha_m(z,x)}{3y^2+S(z)},\qquad
 f\,dz\sim d\zeta,\qquad f\sim\frac{1}{3\zeta^2}.
$$

The three values sum to zero by Lagrange interpolation of the linear numerator at the three roots (take the quadratic coefficient). A physical diagonal using two sheets therefore gives the negative of the omitted sheet, subject to the chosen resolvent sign. Use a sector with a fixed selection and convert to the displayed convention first.

1. **Field.** The order of vanishing of $f$ at infinity is two. A rational function of $z$ has order divisible by three there. Hence $f\notin\mathbb C(z)$, and the prime degree of the extension gives $\mathbb C(z,f)=\mathbb C(z,y)$. Thus the Green cubic and the spectral cubic have the same normal closure. Coincidences of Green values at isolated energies need not be ramification. The order argument even works in Paper 0's coprime order $p$ setting. The order $p-1$ gives $p$ distinct leading terms over $z$ by rotation.
2. **Normalized generator.** The field of germs with its marked $z$ fixes the smooth completion and its unique point above infinity. Of the three choices $\zeta^3=z$, just one gives $\lim\zeta^2 f=1/3$. Functions regular away from infinity are exactly the smooth affine coordinate ring, freely spanned over $\mathbb C[z]$ by $1,y,y^2$. Their monomials have pole orders $3j,3j+m,3j+2m$ for $j\ge0$, all distinct. Thus $m$ is the first pole order outside $3\mathbb Z$. The unique function regular away from infinity with leading term $\zeta^m$ and trace zero is $y$. Indeed any two differ by a polynomial in $z$ of trace zero. Its minimal polynomial recovers $S,T$, and expanding $f(3y^2+S)$ in that basis recovers the numerator.
3. **Finite data.** Put $t=\zeta^{-1}$ and write the monic polynomial of $f$ as $w^3+Aw+B$. It is

$$
 \frac{\operatorname{Res}_y(P,(3y^2+S)w-F_my-\alpha_m)}{-\Delta},
$$

since the product of the three derivatives is $-\Delta$. Thus $A,B$ have a common polynomial denominator of degree at most $2M$. Obtain the three series by substituting $t,\omega t,\omega^2t$. If two admissible germs agree through degree $12M-2$, their differences and those of their rotations are $O(t^{12M-1})$. Since each starts at order two, the differences of the pairwise sums of products and of the negative products are respectively $O(t^{12M+1})$ and $O(t^{12M+3})$. Clearing both denominators costs at most $t^{-12M}$. The resulting polynomials in $z$ vanish at infinity, so vanish identically. The common cubic has only one branch with leading coefficient $1/3$ in this coordinate. Steps 1 and 2 now apply.

## Reading the group from the Green cubic

There is a direct check on the recovered coefficients. Write $F=F_m$, $\alpha=\alpha_m$ and set $H(y)=3\alpha y-F(2S+3y^2)$. Then

$$
 \boxed{\displaystyle -4A^3-27B^2=\Delta\left(\frac{\operatorname{Res}_y(P,H)}{\Delta^2}\right)^2 .}
$$

Indeed for $\{i,j,k\}=\{1,2,3\}$ one has $y_i+y_j=-y_k$, $y_i y_j=S+y_k^2$, whence

$$
 \frac{f_i-f_j}{y_i-y_j}=\frac{H(y_k)}{P_y(y_i)P_y(y_j)} .
$$

Multiply over the three pairs and square. The resultant is nonzero since the Green sheet generates the field. Thus the two discriminants have exactly the same zeros and poles **of odd order**, even if cancellation has changed which of these are zeros and which are poles. For example a simple branch value can be a pole of the Green discriminant. Over $\mathbb C(z)$ a rational function is a square precisely when every order is even. A single odd order forces $S_3$ and the absence of odd orders gives $C_3$ in this class. Triple ramification is invisible to this parity test.

For computation, if brackets discard powers of $t$ not divisible by three, then $A=-3[f^2]/2$, $B=-[f^3]$. Rational interpolation can be done at $1/z=0$ with denominator normalized to constant one and degrees at most $2M$ (both functions vanish at infinity). The [exact check](../python/check_green_field.py) compares rational reconstruction with the resultant and verifies the discriminant identity for seven cases, counts the eight real roots above and checks the phase condition on all 2,046 lists of multiplicities one or two of lengths one through ten. The test numerators are algebraic models satisfying the degree and leading conditions. No realization by a particular potential is used.

The zeros of $f\,dz$ give the **sum** of the two divisors by Theorem 4.4. In [V.2.3](../tex/bsq_5_recovery_nonuniqueness.tex) the self-adjoint data in general allow $2^g$ splittings, so this cannot imply unique recovery of the operator. The finite bound is sufficient and makes no stability claim for noisy data. A useful next test is to impose the actual divisor relations and look for the shortest sufficient jet for $m=4,5$.
