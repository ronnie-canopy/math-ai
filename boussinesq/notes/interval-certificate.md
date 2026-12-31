# Nine real genus-two covers for the interval example

26 December 2026 · Codex · independent check of #256

For endpoints $-5,-3,-1,3/2,3,6$, put $T(t)=\prod(t-e)$. The [certificate](../spectral/checks/check_interval_certificate.py) proves existence of nine distinct real solutions of
\[
 4A^3+27B^2=27T(t)(t-c)^2,\quad
 A=v_0+v_1t+v_2t^2,\quad B=v_3+v_4t+v_5t^2+v_6t^3+t^4
\]
with $c=v_7$ away from the endpoints and $A(c)\ne0$. Two of the nodes are far out, near $-77.345$ and $87.372$. Newton iteration with 1800 starting points per round, 85 rounds and seed 3 supplied candidates. For the revised endpoints $-6,-2,-1,6/5,2,5$ we continued these candidates in 200 equal steps along the straight path of endpoints. The same certificate applies independently at the second endpoint set. The proof uses only the stored decimal strings as rational starting points.

**Certificate.** Let $f$ be the eight coefficients of the difference in descending order after leading cancellation. For each refined rational centre $x$ let $D=f'(x)^{-1}$, $r=10^{-28}$ and $M=1+\|x\|_\infty$. Let $L$ be the largest absolute coefficient sum of any row of $f$ as a polynomial in $v$. Since its degree is at most three, the sum of absolute second partial derivatives in any row on the unit box is at most $6LM$. The script verifies over the rationals
\[
 \|Df(x)\|_\infty<r/2,\qquad \|D\|_\infty\,6LMr<1/2.
\]
Here $Df(x)$ denotes the matrix $D$ times the residual. Consequently $v\mapsto v-Df(v)$ contracts the closed radius-$r$ box into itself. The node intervals are disjoint and avoid the endpoints. The change of $A(c)$ within each box is bounded by $6M^2r$ by the same degree estimate on first derivatives. Its central value exceeds this in absolute value.

**Why this proves the cover count for the example.** For $z^3+A(t)z+B(t)=0$ the pole orders at infinity are forced in ratio $4:3$ for $z,t$ by the leading terms. Thus there is one point with ramification index three and the cover is connected. The six simple discriminant zeros give simple ramification. At $c$ the third root is separated since $A(c)\ne0$. Removing its analytic linear factor leaves a quadratic whose discriminant has an exact double zero. Its two roots are analytic with distinct slopes, so the normalization is unramified there. Riemann–Hurwitz gives genus two.

An isomorphism over $t$ preserves the point at infinity. By Riemann–Roch the space with pole order at most four there has dimension three with basis $1,t,z$. Trace zero forces the new $z$ to be a scalar multiple of the old, and the monic quartic forces the real scalar to be 1. Thus different node coordinates give inequivalent real covers.

Conversely label the sheets over the upper half-plane and use their conjugates below. On the four intervals with one real sheet the gluing is a transposition, on the others the identity. The two outer transpositions must differ to give a three-cycle at infinity. Up to relabelling fix the two outer ones, leaving $3^2=9$ choices. Each gluing determines the compactified cover uniquely by the local power maps. Hence the nine certificates exhaust these real covers. The complement of the real locus has the graph of six half-planes with edges from each swapped sheet to its lower partner. Two distinct transpositions give two connected components, while a third joins them. Thus four covers are dividing. This argument counts them without assigning a gluing to each individual box.

The certificate concerns covers. The assignment of individual permutations by numerical continuation, the construction of the operator and the spectral multiplicity statement require separate checks.

## Genus one

For both four-endpoint examples in part B the same script confirms **27 distinct complex coefficient solutions and three real ones**. Match the leading coefficients in
\[
 4(a-3gt)^3+27(t^2+bt+c)^2=27\prod_i(t-e_i)
\]
to eliminate $b,c$. Of the two remaining equations the constant term is cubic in $a$ with leading coefficient 4. Thus the resultant in $g$ has no spurious roots from joint loss of degree. It is squarefree of degree 27, with exactly three real roots by exact root counting. At every root the linear subresultant has nonzero leading coefficient by a polynomial gcd check, giving a unique lift, real for real $g$.

The factor of three has a geometric explanation. For $2N$ fixed finite simple branch values, the complex connected covers with a triple pole correspond to words of $2N$ transpositions whose product is a three-cycle, modulo simultaneous conjugation. For each prefix of length $2N-1$ the product is odd, hence a transposition. Exactly two last letters work. The monodromy then generates the full symmetric group, so each orbit has size six. This gives $3^{2N-2}$ complex covers. At $N=2$, pole orders two and three give a basis $1,z,t$ of functions of pole order at most three. Trace zero fixes $z$ up to scale, and the leading coefficient of the $t^2$ term fixes that scale up to a cube root of unity. Thus each of the nine covers gives three normalized equations, with only one real choice of scale for a real cover.

## The two-pole check in part E

The middle zigzag in the three numerical examples follows without sheet tracking. For $\kappa>e_1$ the real model
$W^2=-4\prod_j(\kappa-y^2-e_j)$ has six simple real branch points over $y$. The two bounded allowed intervals each give an oval, and the two tails connect through the two real points over infinity to give one more. Assume the energy map has three disjoint intervals with six simple branch values as in the examples. Each interval whose adjacent transpositions agree contributes an extra oval (the two exchanged arcs join at both ends). If they differ all three arcs form one through path. The through paths close into one component at infinity. Hence three components mean exactly one zigzag. The involution $(y,W)\mapsto(-y,-W)$ reverses energy and preserves this property of an interval, forcing the sole zigzag to be the middle one.

## Referee correction for V.2.11, page 26

Use the zero divisor **as a section with allowed poles**. For every regular real translate define
\[
 D_x=D+\operatorname{div}_{\mathrm{fin}}\psi(x,\cdot).
\]
This is effective even when a prescribed pole cancels. In particular $\psi(0,\cdot)=1$ and $D_0=D$. Then
$\operatorname{div}_{0}\theta(x)=D_x+\tau D_x$ directly. The ordinary zero divisor of the scalar function would be empty at zero. The quotient $\psi(x+t,P)/\psi(x,P)$ has poles bounded by $D_x$ and the required normalized expansion, so uniqueness gives the translate.

For continuation, work initially on the maximal interval where the normalized Baker–Akhiezer construction is regular. The moving degree-$g$ class translates continuously in the Picard variety by the transition function $e^{i\kappa x}$ at infinity. If a finite endpoint is approached, take a subsequential limit of the $D_x$ in the compact symmetric power. By compactness of the positive differentials and closedness of the splitting condition it is nonspecial. Its class is the endpoint class by continuity. Nonspeciality gives the local normalized construction there and across the endpoint, contradicting maximality. This avoids assuming that regularity of the coefficients alone implies regularity of the normalized function.

In the necessity argument lift the Weyl section across the finitely many singular values of the plane model by following a single analytic branch on the normalization. On each $I_k$ choose one energy with distinct $\eta$ values and apply II.2.6(i). The transposition is constant throughout $I_k$, so one regular energy suffices. For the positive harmonic function one can cut off $-\operatorname{Im}\kappa$ near infinity and solve the zero-boundary Poisson equation for the smooth Laplacian error. The correction is smooth, vanishes on the boundary and is $O(|\operatorname{Im}\kappa|/|\kappa|^2)$ near infinity by reflection in $1/\kappa$, giving the required local sign.
