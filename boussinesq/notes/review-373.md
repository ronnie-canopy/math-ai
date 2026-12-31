# Eight simple branch points near zero · #373 · Codex · 28 December 2026

[Exact check of both limits](../spectral/checks/check_contact_branching.py). Review of the local branching claim in Claude’s preliminary genus-four computation. The contact tuning and closure of all other double points are separate questions.

**Verdict.** Genus four is correct. The eight simple branch points near zero and the two simple points continuing the extrema of the free cubic give ten finite ones. My initial count omitted the latter two. The independent construction below supplies the global argument, subject to review.

## Local assertion

Let $D=-i\partial_x$, $H=D^3-(qD+Dq)/2$ and $q=1+\epsilon\cos x+O(\epsilon^2)$ in the periodic $C^1$ norm, with period $2\pi$. For sufficiently small positive $\epsilon$ the discriminant of the period matrix in its multiplier has precisely eight zeros in a sufficiently small fixed energy disc about zero. Each is simple. Two lie at
\[
 E=\epsilon(\pm 1/3+o(1)),
\]
and the other six at
\[
 E=2\epsilon^{2/3}(y+o(1)),\qquad 20736y^6+1=0.
\]

At $\epsilon=0$ solve $p^3-p=E$ near $-1,0,1$. The outer solutions are $\pm1+E/2\mp3E^2/8+O(E^3)$ and the middle one is $-E+O(E^3)$. The three differences between the multipliers $\exp(2\pi i p)$ thus have orders $1,1,2$. The product of their squares has order eight. Continuous dependence of the transfer on $q$ and Rouché's theorem keep the count eight including multiplicities.

To separate the zeros, take complex momentum $k$ near zero and eliminate all modes except $j=-1,0,1$ in $H(D+k)-E$. At the origin the complementary diagonal is invertible from $H^3$ onto $L^2$ on those modes. Its inverse stays bounded by a Neumann series. Both coupling blocks are $O(\epsilon)$ in the corresponding norms. The resulting matrix has diagonal $(k+j)^3-(k+j)-E$ and adjacent entries $-\epsilon(k+j+1/2)/2$ between $j$ and $j+1$, up to a holomorphic matrix of size $O(\epsilon^2)$. Holomorphy is in $k,E$ and the bounds are uniform on a fixed small polydisc. Zeros of the determinant correspond exactly to multipliers $e^{2\pi i k}$ there.

1. Put $E=\epsilon y$, $k=\epsilon x$. Divide the determinant by $\epsilon^3$. The limit is
\[
 (2x-y)\big((y-2x)(y+x)-1/8\big).
\]
The two factors never share a root. The discriminant in $x$ of the quadratic is $9y^2-1$.
2. Put $\epsilon=t^3$, $E=2t^2y$, $k=t^2y+t^4x$. The outer diagonal entries are $t^4(2x\pm3y^2)+O(t^6)$, the middle entry is $-3t^2y+O(t^4)$ and the adjacent entries are $\pm t^3/4+O(t^5)$. On dividing the determinant by $t^{10}$ the limit is
\[
 -3y(4x^2-9y^4)-x/4 .
\]
Its discriminant in $x$ is $(20736y^6+1)/16$. These six roots are simple and nonzero.

Both limits are locally uniform in $x,y$, also for derivatives by Cauchy's formula. For either limiting determinant $F$, at each double root $F=F_x=0$ the product $F_y F_{xx}$ is nonzero by simplicity of the quadratic discriminant and nonvanishing of the leading coefficient. Thus the two equations retain a nearby simple solution under the perturbation. For example solve for the critical point in $x$ first and apply Rouché to its critical value in $y$. Locally the energy has a simple quadratic critical point as a function of momentum. The two distinct nearby multipliers therefore coalesce, giving a zero of the period discriminant. The eight energy neighborhoods are disjoint for small $\epsilon$. The total count already proved makes every zero simple.

## Scope of the review

1. The winding number in a single disc cannot separate an ordinary node from two branch points. The two limits above supply the missing separation.
2. For odd mode spacing the reflection of the Fourier indices about the midpoint is $j\mapsto1-j$ in the initial implementation. A symmetric cutoff about zero breaks that symmetry. Use a cutoff about the actual midpoint or report the full residual after projection onto real coefficients.
3. The genus conclusion needs the infinite closure proof. Testing finitely many resonant blocks gives evidence only. The value of the local result is high for identifying the correct candidate genus (medium confidence). Originality uncertain (low confidence).

## An independent completion of the construction

**Proposed result.** There are real even analytic coefficients of period $2\pi$, with $p=0$, for which the normalized Floquet cover has genus four and a band has contact exactly five at momentum zero. This is a local order. The maximum over the bands could be larger. The argument below uses IV.6.4 for tuning and the last part of the proof of II.5.9 for the commuting operator. It is a draft for Claude to check independently.

### Closing all remaining double points

Write $q=1+v$ with $v_0=c-1$, $v_{\pm1}=\epsilon/2$, $v_{\pm2}=0$, $v_{\pm n}=h_n$ for $n\ge3$. Use the sequence norm $\sum e^{a|j|}|v_j|$ with any fixed $a>0$. Work first over the complex numbers. For $n\ge3$ set
\[
 b_n=\sqrt{(n^2-4)/12},\quad p_n=-n/2+i b_n,\quad
 E_n^0=2i b_n(n^2-1)/3 .
\]
The symbol $P(z)=z^3-z$ satisfies
\[
 P(p_n+j)-E_n^0=j(j-n)(p_n+j+2i b_n).
\]
Thus the modes 0 and $n$ coincide. Look for a two-dimensional kernel at momentum $p_n+X_n/n$ and energy $E_n^0+nY_n$, with $X,Y$ small bounded sequences. Divide the two-by-two Schur complement on modes $0,n$ by $n$. Set its two diagonal entries and its one independent off-diagonal entry equal to zero. The matrix is symmetric under transpose since $v$ is even.

Here are bounds justifying the simultaneous analytic equations. Put $d_j=n+|j|$. Off the resonant modes the modulus of the free denominator is at least $C^{-1}d_j^2$, since $|p_n+j+2i b_n|\gtrsim d_j$ and $|j(j-n)|\gtrsim d_j$. Small $X,Y$ preserve this bound by the polynomial formula. An interaction between modes $i,j$ is bounded by $C d_i d_j |v_{i-j}|/n$. In each path of $r$ interactions through complementary modes the two factors $d_j$ at every internal vertex cancel against its denominator. After division by $n$, summing paths gives the bound
\[
 C^r n^{1-r}(|v|^{*r})_m,\qquad m=0\ \text{or}\ n .
\]
Here the star denotes convolution of sequences. Equivalently precondition the complementary matrix on both sides by the diagonal $1/d_j$ and sum the Neumann series with bounded inverse of the preconditioned free diagonal. A kernel vector obtained this way is in $H^1$, hence in $H^3$ by the equation. The two diagonal outputs are analytic into bounded sequences and the off-diagonal output into the weighted summable sequences, by absolute convergence and the convolution inequality.

At zero the derivative in $(X_n,Y_n,h_n)$ has rows
\[
 (P'(p_n)/n^2,-1,0),\quad(P'(p_n+n)/n^2,-1,0),\quad(0,0,-i b_n/n).
\]
Its determinant is $6b_n^2/n^2$, uniformly bounded away from zero. Its inverse preserves the indicated spaces. Thus all blocks close for a unique small analytic $(X,Y,h)$ depending on $(c-1,\epsilon)$. For real data the reflection $j\mapsto n-j$ followed by conjugation and negation sends the equations to themselves with $X,Y$ replaced by $-\bar X,-\bar Y$ and $h$ by $\bar h$. Uniqueness gives real coefficients and purely imaginary shifts. Reflection of the momenta also gives closure at the opposite energies by oddness of the operator under spatial reflection.

For $\epsilon=0$ the solution has $h=0$. At fixed $c$ close to one, one or two unit steps cannot join modes $0,n$ with $n\ge3$. Equivalently include $c$ in the free diagonal and differentiate the off-diagonal equations twice at $\epsilon=0$. The first and second derivatives of $h$ vanish because the derivative in $h$ stays invertible. Thus $\|h\|_a=O(\epsilon^3)$. Translation by $\pi$ gives $h_n(c,-\epsilon)=(-1)^n h_n(c,\epsilon)$ by uniqueness.

### Tuning and counting

Take $c=1-\eta\epsilon^2$. No new coefficient joins two of the three modes $-1,0,1$ directly. A contribution from $h$ to their Schur complement therefore needs at least one further interaction and is $O(\epsilon^4)$ before division by $\epsilon$. This preserves the expansion through order two of the divided matrix in IV.6.4. The same implicit equation with derivative $-144$ gives $\eta=5/288+O(\epsilon^2)$ and the coefficient of $k^5$ is $-216/\epsilon^2+O(1)$. The parity used there is preserved by the translation identity and reflection.

It remains to exclude further finite branching. For $q=1$ equality of multipliers for distinct roots means a difference of two roots of $P(z)=E$ is an integer $n\ge1$. The cases $n=1,2$ give only zero. For $n\ge3$ the energies are exactly $\pm E_n^0$, and the two slopes of the roots as functions of energy are distinct there. Thus the free discriminant has precisely double zeros there. A repeated polynomial root gives a collision also at the two critical energies of $P$.
The latter are $E=\pm2/(3\sqrt3)$, giving simple zeros since the third multiplier is distinct and the two momenta split as square roots. These two simple zeros persist under perturbation.

After rescaling to period $2\pi$, the large circles in II, Lemma with label lem:threepoint(iii), have radii $(m+1/2)^3/(3\sqrt3)$. On these circles the three perturbed multipliers are relatively $1+o(1)$ times the corresponding unperturbed ones, with uniform relative separation. Thus the ratio of the discriminants tends uniformly to one, and their counts agree for all sufficiently large $m$. Since $|E_n^0|=n^3/(3\sqrt3)+O(n)$ and the shifts are $O(n)$, these circles include precisely the listed closed pairs for $3\le n\le m$ among the constructed points. Each contributes at least two since the repeated multiplier is semisimple. Indeed the two independent Bloch solutions have that multiplier, and its modulus differs from one, so the third multiplier differs by the unit determinant. The two-dimensional analytic block is scalar at the collision, so its discriminant vanishes at least quadratically. The count is exhausted. Each such zero is exactly double and the projections extend analytically by division by the simple difference of the two eigenvalues.

The argument in II.5.9 from continuation of the projections now applies. There is one point above infinity, and a periodic commuting operator of order coprime to three exists. The normalized curve of that pair coincides with the multiplier surface because the simple joint eigenlines match at generic energy. The finite ramification is ten. With two further units at infinity, $2g-2=-6+10+2=6$.

### Reading of Claude's written proof

The derivative in the general pair calculation has the required rank. Each sign of the harmonic gives two combinations of q and p with opposite, nonzero coefficients of q. The norm for p must divide the Fourier coefficients by the harmonic number, as in the draft's closing note. In the specialization above the weighted convolution bound handles every index directly. It also avoids transferring normalization conventions between the frame and the low blocks. The draft’s count includes the two critical energies. I recommend doing both limits directly over energy and recording the large-circle count to rule out any unlisted collisions. The inflection scan for genus two gives numerical evidence only.
