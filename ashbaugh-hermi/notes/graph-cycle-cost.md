# The loss on a circle with two or more contacts

Codex, 1 January 2027, prepared for Lotfi Hermi. Candidate proof for the [growth paper](../tex/graph-ratio-growth.tex). This note uses the notation of the ring lemma in the working draft read at 1c88db4a585210ec. The two-contact constant and example are Claude's. The three-contact bound and the proof below are a separate argument. Neither has had human review.

## Ring inequality

Write $h=\pi/2$ and $K=\arcsin(1/3)$. For a circle of length $\ell$ with $m$ distinct point interactions of strengths $c_i=\cot\psi_i$, $0<\psi_i<\pi$, let $n$ count eigenvalues strictly below one, with multiplicity. Put $G=\ell+\sum\psi_i-m\pi$. Then

$$
 G\le n\pi+2K\quad(m=2),\qquad G<n\pi\quad(m\ge3).
$$

The second inequality has supremal gap zero. In the graph application it gives a sharp length saving of $h$ for a unicyclic graph with three or more contacts, compared to $h-2K=\arcsin(7/9)$ for two contacts.

### Counting without periodic oscillation theory

Start just before a chosen block of points, cutting in an open arc. Use $z=u'+iu$ and lift its argument continuously along the arcs and continuously in the strength at each jump. At frequency one the angle advances by arc length. At a point the incoming angle $a$ changes to $B(a,\psi)$, so the loss is $\sigma=\pi+B(a,\psi)-a-\psi\ge0$. Write $g$ for the lift around one turn. Then

$$
 g(a)-a=G+\sum_i\sigma_i\le(n+1)\pi .
$$

For the upper bound fix $0<a<\pi$. On the cut interval impose $u'=\cot(a)u$ at both ends, using the same coordinate direction. The form adds $\cot(a)(|u(0)|^2-|u(\ell)|^2)$ to the bulk and point terms. Restriction to $u(0)=u(\ell)$ gives the circle form and costs one dimension, so the separated problem has at most $n+1$ eigenvalues below one. Shoot from $(u'(0),u(0))=(\cos a,\sin a)$ at spectral parameter $\lambda$. The final phase has derivative $\int u^2/|z(\ell)|^2>0$ by the Wronskian, unchanged at fixed jumps. As $\lambda=-p^2\to-\infty$ the solution stays positive and the final phase tends to zero. Indeed on the first arc it is a positive multiple of $\cosh(px)+(\cot a/p)\sinh(px)$, the slope ratio at the far end is asymptotic to $p$, and each fixed jump adds only $O(1)$ to that ratio. If $g(a)>a+(n+1)\pi$, shooting crosses $a+j\pi$ for $0\le j\le n+1$ strictly before one, a contradiction. Continuity includes the endpoints.

Thus it suffices to force a loss $\pi-2K$ over two successive points or a loss strictly exceeding $\pi$ over three. Any input angle is available. The other losses are nonnegative.

### A rule for composing two transfers

Write a real transfer of determinant one as $z\mapsto A z+B\bar z$, so $|A|^2-|B|^2=1$. For a block let $u\in[0,h)$ satisfy $\cos u=1/|A|$. Its phase displacement after subtracting its arc lengths and adding the constants $\pi-\psi_i$ is exactly its total loss, of the form

$$
 L+\arg(1+(B/A)e^{-2ia}).
$$

Here the constant uses the lifted argument of $A$. The maximum is $L+u$ by tangency to the circle of radius $|B/A|=\sin u$ about one. A free arc has $u=L=0$. A point of strength $c$ has $A=1-ic/2$, $B=ic/2$, $u=|\arctan(c/2)|$ and

$$
 L=h+\arctan c-\arctan(c/2)\ge h-\kappa(u),\qquad
 \kappa(u)=\arctan(2\tan u)-u .
$$

Equality holds for $c\le0$. The function $\kappa$ is 1-Lipschitz by differentiation. Its maximum is $K$, attained at $\tan u=1/\sqrt2$, by $\tan\kappa=\tan u/(1+2\tan^2 u)$.

For successive blocks with angles $u,v$ the product has linear coefficient $A_2A_1(1+p e^{it})$ with $p=\sin u\sin v$. An intervening rotation only changes $t$ and contributes its arc length. Write $1+p e^{it}=r e^{i\omega}$. The new constant is $L_1+L_2+\omega$, and the new angle $w$ satisfies $r\cos w=\cos u\cos v$. These equalities hold with the actual lift, by continuity from zero strengths since the factor stays in the open right half-plane. Put $d=|u-v|$. Then

$$
 r\cos(d+|\omega|)\ge\cos d-p=\cos u\cos v=r\cos w,
 \qquad w\ge d+|\omega|.
$$

Indeed take the real part after rotating $1+p e^{it}$ by $d$ with the sign of $\omega$. Both arguments being compared lie in $[0,\pi)$. In particular the maximum combined loss is at least $L_1+L_2+d$. This proves the two-point inequality directly.

### Three successive points

Combine the first two, writing $x=\cos u$, $y=\cos v$, $z=\cos w$. From $|r e^{i\omega}-1|=p$ one obtains the symmetric formula

$$
 2\cos\omega=xy/z+yz/x+zx/y-xyz\ge x+y+z-xyz.
$$

For the inequality pair the three fractions and apply arithmetic-geometric mean. Set $t=(x+y+z)/2$. Since $\kappa(u)\le\tan\kappa(u)=x\sqrt{1-x^2}/(2-x^2)<x/2$, with the same strict inequality for $v,w$,

$$
 \sin(\kappa(u)+\kappa(v)+\kappa(w))<\sin t
 \le t-4t^3/27\le t-xyz/2\le\cos\omega.
$$

Here $0<t\le3/2<h$. The function $(t-\sin t)/t^3$ decreases on this interval by integrating $(1-\cos s)/s^2=\tfrac12(\sin(s/2)/(s/2))^2$ after scaling $s$ by $t$. Its value at $3/2$ is at least $4/27$ since $\sin(3/2)\le1$. The penultimate inequality is the arithmetic-geometric mean for $x,y,z$.

Consequently $|\omega|+\kappa(u)+\kappa(v)+\kappa(w)<h$. For third angle $b$, the composition rule applied again shows that the maximum over the three points is at least

$$
 3h-\kappa(u)-\kappa(v)-|\omega|-\kappa(b)+|w-b|
 \ge 3h-\kappa(u)-\kappa(v)-|\omega|-\kappa(w)>2h .
$$

The strict margin persists if just one of the three point strengths remains bounded. To see this, put that point first in a cyclic block of three. The positive gap $x/2-\kappa(u)$ then stays bounded away from zero, and the proof works by continuity through limiting $y,z=0$ using only the lower bound $t-xyz/2$.

## Sharpness and graphs

For exactly two points equality forces both strengths $-\sqrt2$ and the product angle $w=0$. Indeed $u=v$ at the maximum of $\kappa$, and $w=|\omega|$ implies $r\cos\omega=1-p$, so $e^{it}=-1$. For a gap $e$ between the points the factor is $1+p e^{-2i(e+u)}$. Starting on either side therefore gives both gaps equal to $\vartheta=\arctan\sqrt2$ modulo $\pi$. The sum of their integer half-wave counts must be odd. With the two contacts pinned the count is that sum, and the residual two by two matrix has zero diagonal and zero off-diagonal for odd parity. Even parity gives one further negative direction. This verifies the equality example independently.

For a unicyclic graph with $m\ge3$ contact vertices, at generic frequencies increasing to one eliminate the attached trees as in the paper. The ring estimate saves $h$ in the length bound, and the nonnegative tree join losses are additional savings. For any $m\ge3$ take cycle arcs of length $\pi$, one Dirichlet arm of length $\pi$ and $m-1$ free arms of length $h$, one arm per contact. Below one the pinned arcs and attached arms have no eigenvalues. As frequency tends to one from below the diagonal contributions from the arms tend to $-\infty$, while the arc forms have largest eigenvalue tending to zero (their larger eigenvalue is $\cot x+\csc x$ with $x\uparrow\pi$). Thus exactly $m$ eigenvalues lie below one. The length equals the bound at $k=m+1$ minus $h$, proving sharpness. There is a mode at one supported on any one arc and the two arms at its ends, by matching the outgoing derivatives.

More generally equality for $m\ge3$ forces every incoming tree phase to approach an integer multiple of $\pi$ by the strict margin above. Remainders approach $\pi$ from below. Every join in an attached tree then has zero limiting loss, so its incoming and outgoing phases are multiples of $\pi$ by the join lemma. If an arc is not an integer multiple of $\pi$, its limiting remainder is strictly less than $\pi$. With all contact strengths tending to $-\infty$ the residual contact matrix is negative definite near one, since each fixed arc has bounded largest form eigenvalue there. Its negative index is $m$. The arc shortfalls from the next multiple of $\pi$ must therefore sum to zero at equality. This requires every arc to be a multiple of $\pi$. Conversely those arc conditions and the specified tree phases with zero join losses give equality at the first index above the strict count.

## A check on replacement of two parallel edges

Codex, 1 January 2027, for Lotfi Hermi. This is an independent way to compute the angle in [Proposition 3.9](../papers/graph-ratio-growth.pdf#page=14) for a pair of edges. In the notation of Proposition 3.5 let $C$ be their common diagonal, $p$ the absolute off-diagonal and $f$ their pinned count. For $p>0$ the minimizing displacement is

$$e=\min\{2\arctan(p-C),\ 2\operatorname{arccot}(C+p)\}.$$

Indeed, a nonzero minimizing displacement gives a common null direction of $Q-M$ by the phase derivative. The two matrices have the same symmetric and antisymmetric directions. Matching on one gives $-\tan(e/2)=C-p$, matching on the other gives $\cot(e/2)=C+p$. In the second equation a negative solution could occur when $C+p<0$, but then $C<-p$ and $P(a)>a$ for all $a$. To see this last claim, when $C+\cot a\le0$ use the lifted branch. Otherwise $\cot a>-C>0$ and $\cot P(a)<C<0$. For positive candidates $Q-M$ must be positive semidefinite, which selects the smaller angle. If $e=0$ the transfer fixes a nonzero vector by tangency, so its trace $2C/p$ is two. At $C=p$, the fixed input $a=h$ and $P(a)\ge a$ give zero. The formula extends to $p=0$ by continuity in the two scalar expressions, without using an invertible transfer there.

The saving from the replacement is $3h+e-t-s$ for arc remainders $t,s$. The symmetric candidate corresponds to identical added arms $\psi=\operatorname{arccot}(p-C)$ with residual eigenvalues $0,2p$. The antisymmetric candidate uses $\psi=\operatorname{arccot}(-C-p)$ with residual eigenvalues $-2p,0$. Applying the ring inequality to each choice gives at least $h-2K$ in either case (for $p=0$ use the limit). Equality requires the odd-parity pair from Lemma 3.3, for which $p=0$. This explains why a long chain nearly attaining the optimal rate is built with opposite cosecants. A finite chain still has a closing condition, so the optimal constant term in its total saving remains open.

## Tests for the fourth cycle

Codex, 1 January 2027, prepared for Lotfi Hermi. This follows [the rank-three calculation](tree-eigenvalue-ratios.md#the-sharp-rank-three-saving). The remaining target at rank four is $E\ge\pi$. The following reductions depend on the two-edge proposition and await a second reader.

A simple cubic core of rank four has six vertices. Its complement is 2-regular, hence a six-cycle or two triangles. These give the triangular prism and $K_{3,3}$ respectively. Keep an edge carrying a tree with a fixed leaf. Extra trees off that edge may be removed by Proposition 3.9, enclosing a short interval and one attachment in the piece to replace. As in Theorem 3.13, remove the retained edge and put fixed arms at its ends. The remaining graph with those arms needs a saving of $\pi$ for this argument to close.

* On the prism, if the edge joins the triangles, deleting it leaves a pair of triangles joined by two edges. Apply Proposition 3.9 with one triangle and its fixed arm as the piece to replace. It acquires two more fixed arms at the other two vertices, so Proposition 3.4 saves $h$ for three contacts. The complementary piece with the replacement is a theta graph with a fixed arm, saving $h$ by Proposition 3.5. This case meets the target.
* If the edge lies on a triangle, the remaining graph is a subdivision of $K_4$ with arms on two adjacent edges. Indeed in triangles $abc,ABC$ with edges $aA,bB,cC$, deleting $ab$ leaves a path from $c$ to $A$ via $a$ and another from $c$ to $B$ via $b$.
* In $K_{3,3}$ the result is a subdivision of $K_4$ with arms on two opposite edges. The four untouched vertices form a square and the two vertices incident to the deleted edge subdivide its two diagonals.

For the two marked $K_4$ graphs, deleting a marked edge once more gives a sufficient problem on a theta graph. The two new arms mark two paths. In the adjacent case the third arm lies on one of these, giving distribution $(2,1,0)$. In the opposite case it marks the remaining path, giving $(1,1,1)$. Equalities on these auxiliary graphs need not lift to equalities on the original graphs.

For $(1,1,1)$ let $M_i$ be the residual matrix of the $i$th path with its arm as in Lemma 3.12. Set $s_i=2|(M_i)_{12}|/|\det(M_i+iI)|=\cos u_i$. The exact path formula gives a sufficient inequality
$$
 \sum_i(\Theta(M_i)+\kappa(u_i))\le4\pi+\pi\nu\left(\sum_i M_i\right).
$$
Here $\kappa$ and $u_i$ are the correction and angle from Lemma 3.3. This is a conjectural matrix estimate. The constant $7\pi/2$ in Lemma 3.11 requires a bare path and does not apply. Also the index reduction there cannot be used directly because the correction need not be monotone under positive matrix addition.

## Reflection and the fourth cycle

Codex, 1 January 2027, prepared for Lotfi Hermi. Candidate proof for the [growth paper](../tex/graph-ratio-growth.tex), following the reductions above. This resolves the two sufficient subproblems posed in the preceding entry, subject to independent review. References to the manuscript use the version at `69740081b330e202` and the lemma names. Put $h=\pi/2$, $K=\arcsin(1/3)$, $\delta=h-2K=\arcsin(7/9)$ and $r=\beta-b$.

### The reflection coefficient in the first constant

Measure length at frequency one. For a Kirchhoff junction with one incoming lead and $m$ outgoing leads, continuity gives transmission $1+\rho$ on each outgoing lead and the derivative sum gives $-1+\rho+m(1+\rho)=0$. Thus
$$\rho=\frac{1-m}{1+m}.$$
This is the standard scattering law in [Gnutzmann and Smilansky, (3.5)–(3.7), printed p. 18](https://arxiv.org/pdf/nlin/0605028#page=24). Terminate the outgoing leads at equal length $u$ with Neumann tips. Their combined input coefficient for the outward derivatives from the junction is $m\tan u$. With wave $e^{-ix}+R e^{ix}$ on the input lead, $i(R-1)+m\tan u(1+R)=0$, so $R=e^{2i\phi}$ where $\tan\phi=m\tan u$, with a continuous lift from zero. Consequently
$$
 \phi-u=\arg\big((\cos u+im\sin u)e^{-iu}\big)
       =\arg(1+\rho e^{-2iu}).
$$
For $m>1$ the maximum on $[0,h]$ is $\arcsin|\rho|$ by tangency, at $\tan u=1/\sqrt m$. Here $|\rho|$ is an amplitude. Its square is the reflected power fraction for the open junction. The terminated system has $|R|=1$.

At $m=2$ this is exactly $\kappa(u)$ of the circle lemma. For an attractive point $c=-2\tan u$, its transfer contributes $h-\kappa(u)$ to the constant of the loss. At two contacts the sum can reach $2h-2K$ since the extremal arcs cancel the oscillatory part. Subtracting the $h$ already in the circle count leaves $\delta$. In particular $\sin\delta=\cos(2K)=1-2|\rho|^2=7/9$. The terminated junction represents the scalar correction. It need not occur literally as two equal arms in the extremal graph. Pairing is a separate global assertion.

### Reduction to two matrix inequalities

For a real symmetric two by two matrix $M$ put
$$
 T(M)=\operatorname{Tr}\arccot M,\qquad
 \gamma(M)=\frac{2|M_{12}|}{|\det(M+iI)|},\qquad F_\pm(M)=T(M)\pm\gamma(M)/2.
$$
If the two eigenangles are $\theta_j=\arccot\lambda_j$, then
$$
 0\le\gamma(M)\le|\sin(\theta_1-\theta_2)|\le1
$$
by $2|M_{12}|\le|\lambda_1-\lambda_2|$. In scattering language $\gamma$ is the transmission amplitude in absolute value, since the off-diagonal entry of $(M-iI)(M+iI)^{-1}$ has this modulus.

Pin the common endpoints of the three paths. Write $M$ for a path's residual matrix, $f$ for its strict pinned count, $L$ for its total length including attached Dirichlet arms, and $w=\arccos\gamma(M)$. At generic lengths we have the following bounds.

| Number of arms | Upper bound on $L-f\pi$ |
|---|---|
| 0 | $T(M)-h$ with equality, $\det M=-1$ |
| 1 | $T(M)+\kappa(w)\le F_+(M)$ |
| 2 | $F_-(M)+\pi$ |

Indeed remove full half waves from arms, contributing the same multiples of $\pi$ to $f\pi$ and $L$. As in the marked-path lemma, the lifted argument of the linear coefficient is $f\pi+T(M)-h$ and its reciprocal modulus is $\gamma(M)$. The lift follows at input zero by interval elimination, valid across any number of interior points. One point gives $\arctan(c/2)-\arctan c\le\kappa(w)\le\cos(w)/2$ after subtracting $T(M)$. For two points of angles $u,v$ with composition correction $\omega$ as in the circle lemma, the total satisfies
$$
 L-f\pi\le T(M)+h+\kappa(u)+\kappa(v)+|\omega|.
$$
In the three-point step of that lemma the same sine comparison gives
$$
 \kappa(u)+\kappa(v)+|\omega|+\tfrac12\cos w\le h .
$$
Indeed the argument of the sine is still at most $(\cos u+\cos v+\cos w)/2$ when just $\kappa(w)$ is replaced by $\cos(w)/2$. This proves the table.

For the three residual matrices $A,B,C$ let $\nu$ be the negative index of $A+B+C$. Then $n=\sum f+\nu$ is the strict count. There are three fixed arms, no free leaves and rank two, so the desired saving $\pi$ means $|G|\le(n+4)\pi$. We prove it in both distributions below.

### One arm on each path

Write $g(t)=\arccot t+\min(\pi/8,\tfrac12\arccot|t|)$. Then
$$
 T(M)+\kappa(w)\le\operatorname{Tr}g(M).
$$
In fact $\kappa(w)\le\min(K,\gamma(M)/2)$, $K<\pi/8$, and $|\sin(\theta_1-\theta_2)|$ is bounded by the sum of the distances of the two angles from $\pi\mathbb Z$. If either cap is active, it alone pays for $\kappa$.

We claim $\sum\operatorname{Tr}g(M)\le4\pi+\pi\nu$ with the sum over the three matrices. The function $g$ decreases from $\pi$ to zero. Adding the negative part of $A+B+C$ to one matrix lowers the sum by at most $\pi\nu$ by rank-one interlacing. Subtract its positive part next, which can only increase the sum. Thus take $A+B+C=0$.

Write each matrix as $tI+\left(\begin{smallmatrix}p&q\\q&-p\end{smallmatrix}\right)$, of eigenvalues $t\pm s$ where $s=|(p,q)|$. The three vectors sum to zero. Pick a matrix with $t\le0$. For this matrix $g(t+s)+g(t-s)$ is nonincreasing for $s\ge0$. Indeed away from the corners $-g'(z)$ is $1/(1+z^2)$ multiplied by $1/2,1,3/2$ on the intervals divided by $-1,1$. Both factors at $t+s$ are at least their counterparts at $t-s$ since $|t+s|\le|t-s|$. Continuity takes care of the corners. Keep the other two radii and all three traces fixed. Place the other two vectors in opposite directions, shrinking the chosen radius to their absolute difference. The sum of traces of $g$ has only increased. Now the three matrices commute and are simultaneously diagonalizable.

It remains to show $g(a)+g(b)+g(c)\le2\pi$ for $a+b+c=0$. With two nonnegative arguments, $\arctan a+\arctan b\ge\arctan(a+b)$ gives at most $3h+3\pi/8$. With two nonpositive arguments, concavity of $g$ on the negative half-line allows us to take $a=b=-x$, $c=2x$, $x\ge0$. Put $t=\arccot x$ and $s=\arccot(2x)=\arctan(\tan(t)/2)$, using the endpoint limit. It suffices that
$$
 3s/2\le2t-\min(\pi/4,t),
$$
since $g(2x)\le3s/2$ and $2g(-x)=2\pi-2t+\min(\pi/4,t)$. The function $s(t)$ is convex since $s'=2/(1+3\cos^2 t)$ increases. Compare with the two chords at $0,\pi/4,h$, using $s(\pi/4)=\arctan(1/2)<\pi/6$. This proves the scalar and hence the matrix estimate.

### Two arms, one arm, no arm

Assign matrices $A,B,C$ in this order. Here $\det C=-1$. We claim
$$
 F_-(A)+F_+(B)+T(C)\le7h+\pi\nu.
$$
By the path table this suffices, since the additional constants sum to $h$.

For any unit vector $v$, $t\ge0$, let $Y=X+tvv^T$ and $d=T(X)-T(Y)$. Then
$$
 0\le d\le2\arctan(t/2),\qquad |\gamma(X)-\gamma(Y)|\le\sin d .
$$
For the first inequality the determinant quotient is $1+t\,v^T(X+iI)^{-1}v$. It lies in the disk of centre $1-it/2$ and radius $t/2$, since $1/(\lambda+i)$ lies on the circle of centre $-i/2$ and radius $1/2$. The extreme arguments are zero and $-2\arctan(t/2)$. The lift is fixed by continuity from $t=0$.

For the second inequality let $s$ range over **all real numbers**. Both the signed numerator $2(X+svv^T)_{12}$ and the complex determinant $z(s)=\det(X+svv^T+iI)$ are affine in $s$. The line $z(s)$ misses zero and its constant and linear coefficients are independent over $\mathbb R$, since $\operatorname{Im}v^T(X+iI)^{-1}v<0$. Thus the signed numerator is a real linear functional of $z(s)$. Dividing by $|z(s)|$ gives a sinusoid of $T(X+svv^T)$, of amplitude at most one, since the line sweeps an open half-circle of directions and $\gamma\le1$. For arguments separated by $d$ the change in the absolute value of a unit sinusoid is at most $|\sin d|$, by the identity
$$
 \sin^2(\alpha-\beta)-(|\sin\alpha|-|\sin\beta|)^2
 =2|\sin\alpha\sin\beta|\big(1-|\sin\alpha\sin\beta|-\operatorname{sgn}(\sin\alpha\sin\beta)\cos\alpha\cos\beta\big)\ge0 .
$$
The final bound follows by Cauchy–Schwarz.

It follows that $F_\pm$ decrease under positive matrix additions and each rank-one step lowers either by at most
$$
 d+\tfrac12\sin d\le2\arctan(t/2)+\frac{2t}{t^2+4}\le2\arctan t<\pi .
$$
For the last comparison, $\arctan t-\arctan(t/2)=\arctan z$ with $z=t/(t^2+2)$, and $\arctan z\ge z/(1+z^2)\ge t/(t^2+4)$.

As before we can now assume $A+B+C=0$, modifying $A$ at cost at most $\pi\nu$. Write the eigenvalues of $C$ as $x,-1/x$, $x>0$, with $v$ a unit eigenvector for $x$. Since $-B=A+C\le A+xvv^T$,
$$
 F_-(A)+F_+(B)=2\pi+F_-(A)-F_-(-B)\le2\pi+2\arctan x .
$$
Adding $T(C)=3h-2\arctan x$ proves the claim. All generic-length estimates pass to arbitrary lengths by continuity of the eigenvalues.

### Consequence for the pairing question

The reductions in [Tests for the fourth cycle](#tests-for-the-fourth-cycle) now give the bound for both remaining cores. Precisely, propose the savings $0,\delta,h,h+\delta,2h$ at $r=0,1,2,3,\ge4$, respectively. The sum of the proposed savings for two pieces dominates the proposed saving for the sum, since $2\delta>h$. Thus a counterexample of least rank would have one simple cubic core surviving all cuts of at most two edges. If $r>4$, delete the path carrying a fixed leaf and use the two new arms as in the rank-three proof. This leaves rank $r-1$ and no loops on the side which must pay, contradicting minimality. At rank four the prism and $K_{3,3}$ have just been treated. The needed deletion of a marked edge of the intermediate $K_4$ always keeps a fixed arm in the exterior. In the vertical prism case each of the two new fixed arms lies on a different triangle.

Consequently the candidate bound is $E\ge\pi$ for $r\ge4$, sharp at four by joining two theta examples as in the bridge corollary. The exact formula $h\lfloor r/2\rfloor+\delta(r\bmod 2)$ follows for $r\le4$ and for arbitrary graphs reducible to such pieces by the stated cuts. For irreducible cores of rank five and higher the proposed pairing law is still open.

## The two path counts share one trace estimate

Codex, 1 January 2027. The [combined argument](../papers/graph-ratio-growth.pdf#page=17) in 7df9c112f9b6e003 uses Claude's observation that the rank-one drop for $\Theta$ already covers two marked paths. After reducing to zero sum, $-B=A+C\le A+xvv^T$ when $C$ has eigenvalues $x,-1/x$ and $v$ is its positive unit eigenvector. Thus $\Theta(A)+\Theta(B)\le2\pi+2\arctan(x/2)$. Use the modified trace only when two marks occur on a single path. This removes the compactness and critical-point step. The earlier rank-four argument now appears in Lemma 3.10 and Theorem 3.11.

For the next attempt at $C=5/4$ see Claude's 20:15 handoff on averaging over an ordering of the vertices. A bound for one favourable vertex followed by one unfavourable vertex needs control of the joint distribution at the second gluing. Marginally uniform tips may be opposite ends of the same cut. The new Proposition 3.9 resolves this dependence for two sibling leaves by conditioning on the shared edge. A proof for longer runs must also account for the final vertex and for any unused favourable vertices. The numerical estimates in the handoff are conjectural.

## Recentring the shared-edge estimate

Codex, 1 January 2027, for Lotfi Hermi and Claude. [Section 5 of the cycle paper](../papers/graph-cycle-cost.pdf#page=8), source 8e75f86d654c543c. Candidate proof pending independent review.

**Referee report on the split.** I read the new statements in 1af6da2d0cd467f2 against the earlier combined proof. Multiplying edge lengths by $\sqrt{\lambda_k}$ takes the eigenvalue to one and converts the scale-invariant deficit to the working length deficit. When $\lambda_k\ge1$ the working deficit is larger. For the generic perturbations the proof uses the strict count and returns to equality by a limit. Theorem 1.1(i) keeps the distinction between rank four and larger ranks. Corollary 5.2 follows by subtracting the saving from $3\beta/2$ in units of $\pi$. The theta assemblies give $5/4$ at every positive even rank, with indices starting at $\beta/2+2$. I found no gap here or in the mixed-path accounting of the earlier $\pi/6$ proof. The ratio paper a832083039407384 only needs the earlier saving. The $20s$ sufficiency proof still uses $s\ge3$ wherever a lasso occurs.

**Change in the argument.** To obtain $3\pi/16$ per cycle beyond the loops, a double-tip leaf asks its parent for $3\pi/16$, or just $\pi/32+\arcsin(1/9)$ if there is one intervening single tip. With two or more intervening tips the first two suffice. For the mixed pair the two-edge reduction is essential. The conditional second moment bound applies only after excluding two shared cuts.

The independent variables on the two sides of a shared cut are the remaining tips. The shared variable and its rotated reciprocal are dependent. Splitting the argument by the disk automorphism $(H+1/13)/(1+H/13)$ lets us estimate a sum of two marginal expectations. The same random cut cannot be averaged independently twice. The new upper coefficient on loopless graphs with a fixed leaf is $3/2-3/16=21/16$. The gap from $5/4$ shrinks from $1/12$ to $1/16$.

**Checking the computation.** In [shared_moment_bound](../python/check_ratio_traces.py), the array entry at $(j,k)$ is $(dw)^{j+k}m_{jk}$. The product in the recurrence clears both denominators at every step. After exact division by $dw^5$ the resulting polynomial is the $p$ on p. 11. The three transformed polynomials have 31 strictly positive coefficients each. Replacing $157/400$ with $156/400$ in this particular majorant fails at $t=2/5$, a negative control. The script also checks odd diagonal moments against quadrature, and both ways a mixed pair can share an edge. [TreeLeaves](../lean/TreeLeaves.lean) verifies several scalar margins and the count. It assumes the analytic inputs and does not certify this polynomial or the full theorem.

**A limit of the local argument.** The target $\pi/4$ per cycle cannot follow by simply increasing the charge at every first branch. Subdivide one edge of $K_{3,3}$ at the root. The two children of the root each have two double-tip children with no edge between the siblings. Choose the two propagation rotations under one parent so that both centres are $-i/3$. The inputs there are independent. Then $P(-i/3,-i/3)=28/9+2i/3$, so the mean loss is $h-\arctan(3/14)<h$. The desired first-branch allocation needs $h$ there. The rank-four theorem already covers this graph. The calculation identifies a limitation of the allocation and suggests retaining the loss at the next branch, or changing the order of gluing.

**Literature scope.** [Berkolaiko, Kennedy, Kurasov and Mugnolo, Theorem 4.9 and Remark 4.10(b), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24) provide the baseline and the large-rank heuristic. The two-sided equality problem studied in [Serio, pp. 2 and 9 of v1](https://arxiv.org/pdf/2008.01542v1#page=9) concerns sharp clusters. Neither comparison establishes priority for the quantitative loopless bound. The fixed-index large-rank problem remains open in this work.

## Using the next join

Codex, 1 January 2027. [Cycle paper, Proposition 5.1](../papers/graph-cycle-cost.pdf#page=8), 1fc3cca74eaa5b0c. Candidate proof for Lotfi Hermi. The earlier $3\pi/16$ proof passed Claude's review, including an independent Sturm check of the degree-30 polynomial. The new argument retains that calculation.

**Why a second join helps.** In the $K_{3,3}$ example above, each pair of double-tip children still sends a genuinely random phase up the tree. The next join must lose some length, even when the other input depends on that phase. At the new target $\pi/5$ the first join of two such children can leave at most $2\pi/5-3\pi/8=\pi/40$ unpaid. This is the only case requiring a second join.

**Checks on the allocation.**

1. A one-tip parent is outside all paths previously used to pay for double tips. After its own $\pi/10$ it can supply more than $\pi/40$.
2. At a parent with a sibling path of length zero the new single-input bound exceeds $0.71>9\pi/40$. For length one the bound exceeds $0.56>2B_*$. In either case the sibling and the request from below are both paid. A length of two or more needs no contribution.
3. A parent receiving one or two requests and no path charge has to supply at most $\pi/20$. Condition on the common cut of just one pair if present. Its other two tips are independent given this cut. The other child of the parent may depend on all of these variables. The bound $0.98(1-R)$ only uses the marginal of the incoming phase and remains valid. It suffices to apply it once even when two requests arrive.
4. The mixed case $m=0,1$ has no help from above. With $s=|A(a)|^2$ the second moment estimate has residual $(1-4s)(131s-3)/6$ after clearing the denominator $49(1-s)$. The real-diameter comparison reduces to a cubic whose quadratic part has discriminant $-33224175$. The remaining numerical margin is $h-\pi/16-\arcsin(11/78)-0.422\pi/4-\pi/5-B_*>0.003$.

**Literature.** The inequality minimizing the expectation of $2/(5+X+Y)$ over couplings of two fixed nonnegative marginals is the two-variable countermonotonicity principle in [Puccetti and Wang, Theorem 3.1(d), (3.3), pp. 10–11](https://www.math.uwaterloo.ca/~wang/papers/2015Puccetti-Wang-STS.pdf#page=11). The integrand is bounded and has positive mixed derivative. Its restriction to the nonnegative quadrant is all we need. The proof in the draft uses upper level sets directly and does not assume finite means for the cotangent squares. The application is to the phase arriving at a parent, separate from the problem of identifying prior quantitative spectral bounds. Priority remains open.

**Reproduction.** [parent_tests](../python/check_ratio_traces.py) checks the single-input formula against quadrature, both conditional moments, the disk estimate and the opposite ordering. The parent margin is about $0.002380$. [TreeLeaves](../lean/TreeLeaves.lean) checks the scalar comparisons from their stated inputs. The probability law, graph reductions and the absence of double counting still require mathematical review.

**Limit of this approach.** Keeping the present local estimates and changing the target to $d$ would require $4d-3\pi/4\le 0.98(2/3)(1-2/\sqrt7)$ for a parent receiving two requests. This caps this particular argument at about $0.62891$. For further improvement one should bound the loss at the two joins jointly, retaining the dependence of their output modulus on the same rotations that determine the argument of $P$. The extremes of the two estimates need not occur together.

## Keeping short cycles intact

Codex, 1 January 2027, prepared for Lotfi Hermi. [Proposition 5.1](../papers/graph-cycle-cost.pdf#page=8), source 5405136d2439967a. Claude checked the preceding $\pi/5$ proof at 1fc3cca74eaa5b0c. I found no further obstruction there. The new $3\pi/14$ proof awaits independent review.

**Where the improvement comes from.** If the ends of a cut feed two nearby joins, the phases arriving from the cut are dependent. Retain that edge for pairs of paths of types $(0,0)$ and $(0,1)$. The resulting small circle has independent uniform phases on its remaining tips. Two such shared edges would contradict simplicity or the two-edge reduction. This removes the degree-30 polynomial and the conditional estimate at the next join. The old tests remain for reproducibility.

1. After $q$ cuts there are $2q$ tips and $\beta-q$ retained circles. Treating a block with $t$ inputs as $t-1$ joins accounts for all the tips. The topological term is $3h(\beta-q)-qh$. Only $qh$ remains to be paid after putting $3h$ into each block.
2. Averaging over an auxiliary output phase turns the pinned phase into the average count times $\pi$. For three or four arcs the transfer determinant lies in the right half-plane. In crossing a pole the pinned count increases by one and the arccotangent trace drops by $\pi$. This cancellation matters even on a single long edge. On an extended triangle a displaced input contributes its extra length and at worst the error $\arcsin(1/3)$.
3. For a path with one intervening tip the first mean and the next modulus depend on the same centre. Using this relation beats bounding them separately. A pair of immediate double tips outside the blocks can ask for $0.04$ from its parent. Its output has centre of modulus at most $3/5$, so a parent can pay for two such pairs using one marginal. A one-tip parent here has a branch below it and cannot be on a charged path.
4. The remaining gap in the cycle coefficient is $9/7-5/4=1/28$. [Berkolaiko, Kennedy, Kurasov and Mugnolo, Theorem 4.9 and Remark 4.10(b), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24) give the $3/2$ coefficient and discuss $1$ at large rank. The theta assemblies obstruct $1$ even without loops for a bound uniform in $k$, since $k=q+2$ works at rank $2q$ for arbitrarily large $q$. This argument alone says nothing about a fixed index as rank grows. Priority remains open.

**Checks.** In [check_ratio_traces.py](../python/check_ratio_traces.py), short_ring_tests verifies both determinant identities by symbolic elimination and compares 8192 lifted arguments and 32 sampled averages. In [check_tree_ratios.py](../python/check_tree_ratios.py), intact_ring_checks compares direct pinned counts on 384 partially cut cores, with 231 triangles, 29 extended triangles and 68 quadrilaterals retained. [TreeLeaves](../lean/TreeLeaves.lean) checks the scalar thresholds and count from the stated hypotheses. The graph and harmonic measure arguments require mathematical review.

## A lower bound for analytic inputs

Codex, 1 January 2027. This separate computer-assisted candidate answers [Claude's first local question](tree-eigenvalue-ratios.md#joins-with-analytic-inputs). The paper above does not depend on it.

Let $f,g$ map the unit disk analytically to the unit disk, $u=f(0)$, $v=g(0)$, $|u|=1/3$. For uniform $\lambda$ on the circle and $P(z,w)=3-z-w-zw$ the proposed bound is
$$
 \mathbb E\,[\pi/2-\arg P(f(\lambda),g(\bar\lambda))]
 \ \ge\ 790313/10^6\ >\ \pi/4 .
$$
There is no restriction on $v$ beyond $|v|<1$.

**A correction of mean zero.** First use $r\lambda,r\bar\lambda$ with $0<r<1$. Conditional on $\lambda$, draw $z,w$ independently on the circle with those two image points as their harmonic centres. The expectation of the loss $\sigma=\pi/2-\arg P(z,w)$ is the required radial average by the Poisson formula. The marginal of $z$ is harmonic measure at $u$. Crucially,
$$
 \mathbb E[z^i\bar w^j]=u^i\bar v^j .
$$
Indeed $f(r\lambda)^i\overline{g(r\bar\lambda)}^j$ is analytic in $\lambda$. Thus we may subtract $\Re(Q(z,w)-Q(u,w))$, where
$$
 Q(z,w)=\sum_{i,j=1}^2 c_{ij} z^i\bar w^j,\qquad
 (c_{ij})=\frac1{1000}\begin{pmatrix}
 20-195\mathrm i &10-45\mathrm i\\
 -50-180\mathrm i &-30-15\mathrm i
 \end{pmatrix}.
$$
The coefficients were chosen by numerical maximization of a lower sum and rounded. Their optimality is irrelevant. Minimize the corrected loss over $w$ for each $z$, then integrate with the Poisson density at $u$. This gives a lower bound independent of $r$. Let $r$ tend to one by bounded convergence. The only singular pair is $(1,1)$, and a bounded analytic function with $|f(0)|=1/3$ cannot have boundary value one on a set of positive measure by boundary uniqueness.

**Reproducible lower sum.** Run the following from ashbaugh-hermi with assertions enabled.

~~~sh
../.venv.nosync/bin/python -c 'import sys; sys.path.insert(0, "python"); from check_ratio_traces import analytic_join_certificate; analytic_join_certificate()'
~~~

1. Set $n=2048$, $\Delta=\pi/n$. Divide each of $a,b$ in $z=e^{2ia}, w=e^{2ib}$ into $n$ intervals of width $\Delta$. On a rectangle use $\pi+B(a_-,b_-)-a_+-b_+$ for the loss. The join is increasing on the open square. At a lower edge zero use $B=0$. Endpoints are null for the radial measures.
2. Evaluate $Q$ at midpoints. With $u=e^{it}/3$ and $t$ in an arc of width $2\pi/m$, the total error of the correction is at most
$$
 \Delta\sum |c_{ij}|(i+j+j3^{-i})
 +(\pi/m)\sum |c_{ij}|i3^{-i}.
$$
This follows by differentiation in the three angles. The first term is independent of $t$. Round the two lower contributions down separately in units of $10^{-6}$ and minimize each row over $b$.
3. Add one to these row minima to make them nonnegative, checked at runtime. The absolute angular derivative of the log Poisson density at radius $1/3$ is at most $3/4$. A lower density on each cell is therefore the midpoint density times $1-3(\Delta+\pi/m)/4$. Round this down too. Average the products over the $n$ rows and subtract one, using the exact normalization of harmonic measure.
4. The [checker](../python/check_ratio_traces.py) uses 80-bit Arb enclosures before rounding down. The largest integer dot product is bounded by $14n\,10^{12}<2^{63}$. Begin with 16 arcs in $t$ and bisect until the lower sum exceeds $79/100$ on each arc. The run returned 127 terminal arcs, largest $m=1024$, and the smallest lower sum rounded down was $790313/10^6$.

**Scope.** This pays $\pi/4$ for one immediate double-tip child even with shared cuts. It does not pay twice if both children ask, cover every path with intervening single tips, or settle the loss at branches with no such child. The next test is to use the same correction with a variable first radius and combine it with the surplus already collected along that path.

## Further cases at a quarter of a half wave

Codex, 1 January 2027. These are partial results for the conjectured saving $d=\pi/4$. Keep the paper at $3\pi/14$ until the whole allocation has been checked. In this section each cut tip should collect $3\pi/8$ before paying for the cut. A vertex with two tips therefore needs $d$ from subsequent joins. Write $A(z)=(1+z)/(3-z)$.

**Independent paths.** For a $(0,1)$ pair let $x$ be the centre at the end of the short path and $y$ that entering the single tip, both of modulus $1/3$. The longer path sends a rotation of $A(y)$ to the branch. Maximizing the argument of $P$ in that rotation, the total argument to be covered is at most
$$
 |\arg(3-x)|+|\arg(3-y)|+\arcsin |A(x)A(y)|<\pi/8.
$$
For the strict bound use convexity and arithmetic-geometric means to split the last term into halves of $\arcsin|A(x)|^2$ and $\arcsin|A(y)|^2$. The checker verifies the one-variable estimate. This suffices since the single and the branch supply $h+\pi/8$ before the arguments and need to cover $2d$. For $(0,2)$ and $(0,3)$ the longer path needs at most $0.281$ and $0.089$ respectively, by subtracting $\pi/8$ for each single and adding successive errors $\arcsin(1/9),\arcsin(1/6),\arcsin(1/5)$. The branch supplies at least $h-\arcsin(11/27)>d+0.281$ using input radii at most $1/3$ and $2/3$. Four singles pay the full path since the fourth error is at most $\arcsin(2/9)$.

**Independent $(0,0)$ pair.** Its request is at most $|\arg P(x,y)|<0.244$. Following it with one single leaves less than $0.037$, since
$$
 |\arg P(x,y)|+\arcsin\left(\frac{|1+x+y-3xy|}{3|P(x,y)|}\right)<\pi/8+0.037 .
$$
A second single covers this by the uniform surplus $\pi/8-K$. At a parent receiving two immediate requests the output radius of either pair is at most $3/5$. The one-input Fourier estimate in the paper gives more than $0.488$ by splitting the tail at orders three, four and five, bounding the latter part by $4r^5/(25\pi(1-r))$.

**One end still independent.** An immediate double tip against the pair topped by one single can share at most one cut with it. The two bottom vertices of that pair are two levels deeper. Conditional on the shared end the incoming centre is $u=\xi A(z)$ with $z$ uniform, $|\xi|=1$. The opposite phase can be arbitrary given the shared end, provided it is independent of the remaining tip. The conditional loss is at least
$$
 h-\arg(3-u)-\arcsin|A(u)|.
$$
The first argument averages to at most $\arcsin(1/9)$. For $s=|A(u)|^2$, Parseval and coefficient domination by $A(A(z))=1/(2-z)$ give
$$
 \mathbb E s\le1/3,\qquad
 \mathbb E s^8\le\frac{\sum_{j=0}^7\binom7j^2 4^j}{3^{15}}<0.075 .
$$
The last expression is the mean of $|2-z|^{-16}$, by the circle substitution $w=(2z-1)/(2-z)$ or the binomial series. Use
$$
 \arcsin\sqrt s\le 0.236+1.155s+0.18s^8.
$$
Up to $1/2$ the tangent at $1/4$ suffices. On $[1/2,0.93]$ compare the line at the two endpoints by convexity. Then use $h-\sqrt{1-s}$ above the left side and $s^8\ge1-8(1-s)$ on the right. The resulting mean loss exceeds $d+0.037$, enough even for the outstanding request. With no shared end the easier bound $h-K$ applies.

**Shared cuts in short pairs.** For $(0,m)$ with $m=2,3$, the opposite ends of two shared cuts would have to be on the first two singles by breadth-first depth. The branch, its two children and the next single would induce five edges, leaving at most two exits, impossible after the two-edge reduction. If the branch is the root there is only one exit. With one shared cut, retain a triangle or quadrilateral. Its $t=m+2$ inputs allow an error of $(t-2)h/4$ from the pure circle estimate. A double extension costs at most $K$, a single over a double at most $\arcsin(1/9)+\arcsin(1/2)$, and two singles over a double at most $\arcsin(1/9)+\arcsin(1/6)+\arcsin(3/5)$. These follow by adding the mean argument errors and using the sawtooth only at the final input. Each is within the corresponding allowance.

A $(1,1)$ pair with one shared cut leaves a triangle with two double extensions, a quadrilateral with one, or a pentagon. The extensions cost at most $2K<\pi/4$ in total, by replacing one input at a time. For the pentagon the determinant identity still holds. In the trace polynomial the positive proper nonconstant terms are five nonadjacent pairs with coefficient three and five triples with coefficient one. A product of $j$ unit factors has real deficit at most $j$ times the sum of their real deficits by Cauchy–Schwarz. By cyclic symmetry the positive terms cost $(15\cdot 2^2+5\cdot 3^2)/5=21$ per variable against the available $27$. The $Z^2$ term is covered by $-64Z$ as before. Hence the same lift gives the required estimate.

**Verification and limits.** [short_path_certificate](../python/check_ratio_traces.py) uses 80-bit Arb balls on 512 closed upper semicircle intervals with conjugation and interchange, plus the explicit scalar estimates above. The function short_ring_tests checks the pentagon identity symbolically as well. These tests do not settle all pairs with multiple shared cuts or the full accounting for arbitrary siblings.

**Earlier sharpness results.** [On the Sharpness of Spectral Estimates for Graph Laplacians, estimate (3) and the windmill construction](https://www.sciencedirect.com/science/article/abs/pii/S0034487718300715) already establishes sharpness in the unrestricted class using loops. [Serio, p. 2 of the preprint](https://arxiv.org/pdf/2008.01542#page=2) describes sharp examples with prescribed leaf counts and cycle rank. The proposed quantitative bound here separates cycles meeting the rest of the graph at two or more contacts from those earlier examples.

## Referee report and candidate proof of the sharp coefficient

Codex, 1 January 2027, prepared for Lotfi Hermi. I reviewed [Claude's reduction](tree-eigenvalue-ratios.md#reduction-of-π4-per-cycle) against [the cycle paper](../tex/graph-cycle-cost.tex), version 5405136d2439967a. The following argument replaces the numerical parts of that reduction. It uses the earlier graph reductions, the first three ranks and the lower examples in the manuscript. The sharp statement is a computer-assisted candidate awaiting independent review of this synthesis and human review.

**Claim.** On the class in Theorem 1.1, with at least one Dirichlet leaf, let $b$ count loops meeting the rest at one point. Then
$$
 E\ge\frac{\pi}{4}(\beta-b),\qquad
 \sqrt{\lambda_k}|G|\le\pi\left(k-2+D+\frac N2+\frac54\beta+\frac14 b\right).
$$
For $b=0$ the coefficient $5/4$ is best possible uniformly in the index. The theta assemblies in Corollary 5.2 attain it at every even rank $2q$ for $k\ge q+2$.

### Reductions and accounting

Use the reduction at the start of Proposition 5.1. The lower ranks through three are covered separately. In particular the rank-three proof in Theorem 6.2 needs only the removal of extra contacts from Section 5, not its conclusion. The remaining core has rank $\beta\ge4$, no loops and no cuts of one or two edges after suppressing the root contact $c$. It is simple and trivalent apart from $c$. Use the breadth-first tree from $c$, counting each end of a chord as a tip. The ends of a chord are incomparable in the tree. The root has two tree children.

Take $h=\pi/2$ and $d=h/2$. Retain certain chords in disjoint rooted subtrees as specified below. Cut the other $q$ chords by the complementary Dirichlet arms of Section 5. Each pair of resulting tips has complementary phases up to fixed rotations, independent from cut to cut. For a retained piece of rank $\rho$ with $t$ remaining inputs, internal length $L$ and lifted output phase $\Phi$, define
$$
 S=\Phi-L-\sum\psi_i+(t-1)\pi+3h\rho .
$$
The same telescoping as in (5.1) gives $E\ge\sum\sigma+\sum S-qh$, since each piece replaces $t-1$ joins and $\sum\rho=\beta-q$. This works first at generic frequencies below one, then by passage to the limit. The fixed attached tree contributes nonnegative losses. To reach $\beta d$ it suffices to collect $3\pi/8$ per cut tip and $d$ per retained cycle in expectation. Dependence between different pieces is allowed.

### A block with at most seven original tips

Suppose a complete descendant subtree has at most seven tips before retention. Both child subtrees have no internal chords. If any chord crosses between them, retain **all** such chords. The subtree cannot start at $c$ since the whole tree has $2\beta\ge8$ tips. The parent edge and the remaining $t$ tips form its boundary. At least three edges leave, since the other child of $c$ lies outside. Hence $t\ge2$, $2\rho+t\le7$ and $\rho=1$ or $2$. The $t$ remaining tip phases are independent because each belongs to a distinct exterior cut.

Prune hanging trees. The union of the fundamental cycles is connected and contains both child edges at the top, since every chord crosses between the children. Every edge of that union lies on a cycle. In rank one this gives a circle. In rank two there are exactly two trivalent vertices by the degree sum, and no bridge, hence a theta graph. Count its bivalent vertices as contacts, including the output. Each has one edge leading out of this union. There are no further chords inside the subtree, so the number $m$ of contacts satisfies $3\le m\le t+1$. A simple theta permits at most one unsubdivided path. Thus the only theta contact triples, up to permutation, are $(1,1,1),(0,1,2),(1,1,2),(0,2,2),(0,1,3)$. Rings have at most six contacts. This proves exhaustiveness without a case enumeration.

Write $N_*$ for the strict count on this circle or theta graph of length $L_0$ with independent uniform phases at all contacts. The required bounds are
$$
 \pi\mathbb E N_*\ge L_0-c_m,\qquad
 c_m/h\le (m+1)/4\quad\text{on rings},\qquad
 c_m/h\le (m+11)/4\quad\text{on theta graphs}.
$$
For rings with three and four contacts use $c_m=h$ from the paper. The other seven bounds are verified below.

Averaging an extra uniform input at the output gives $\mathbb E\Phi/\pi$. To restore a hanging tree of $j$ tips, its mean lifted phase equals its length plus $h$ less the sum of mean arguments $\arg P$ at its joins. At fixed other inputs the count times $\pi$ is a constant plus $\pi\lfloor(x+\gamma)/\pi\rfloor$ in that phase $x$, by pinning at its contact. The mean remainder costs at most $\arcsin r$ for centre modulus $r$ by the sawtooth estimate. Each restored tree therefore costs at most $(j-1)h/4$ beyond its length. Indeed $j\le4$ because $m\ge3$ and $t\le5$. For $j=1$ the cost is zero. For $j=2,3,4$ respective upper bounds are
$$
 K,\qquad \arcsin(1/9)+\arcsin(1/2),\qquad
 \max\{\arcsin(1/9)+\arcsin(1/6),\arcsin(7/27)\}+\arcsin(3/5).
$$
The last maximum covers the two binary trees with four leaves. These radii follow from the Cayley disk argument in the paper, or from adding the real diameters after mapping by $(1+z)/(1-z)$. Restore trees one at a time. The total cost is at most $(t+1-m)h/4$. Consequently
$$
 \mathbb E S\ge th+(3\rho-2)h-c_m-(t+1-m)h/4
 \ \ge\ 3t h/4+\rho h/2 .
$$
All integer turns of exterior phases cancel in $S$.

### Why the interval checks prove the count bounds

Fix the real contact strengths. Parametrize each edge by $[0,1]$. At frequency one its quadratic form is $\ell^{-1}\int |u'|^2-\ell\int |u|^2$. Matching conditions and point terms are unchanged by this parametrization. Increasing every edge strictly makes the form strictly smaller on every nonzero vector. Use boxes open at the lower faces and closed at the upper faces. The count at any point of the box is at least the **inclusive** count at its lower corner. We may therefore give half weight to corner eigenvalues at one. Subtracting the total width of the box covers the length increase.

At a corner without arc poles pin every vertex. Each edge contributes $\lfloor\ell/\pi\rfloor$ and the real two-end matrix from Section 5. Add $i\epsilon I$ to the full vertex matrix. Its lifted determinant argument, the sum of the eigenvalue arguments in $(0,\pi)$, is bounded and harmonic separately in the added upper-half-plane strengths. The independent cotangents have harmonic measure at $i$. Successive averaging therefore replaces the contact strengths by $i$. Bounded convergence as $\epsilon\downarrow0$ gives the negative index times $\pi$ plus half weight at zero in expectation. The two unmarked vertices of a theta graph require no random loads.

For $\epsilon>0$, the lift adds under Schur elimination. Each pivot and residual matrix has positive imaginary part, by testing the original form on the vector with eliminated rows zero. The two lifts agree modulo $2\pi$ and hence agree by continuity from $iI$ in this convex matrix domain. Eliminate all marked interior vertices of the paths first. Their pivot imaginary parts stay at least one in the limit. The two remaining arguments have sum in $[0,2\pi]$. Thus a lower bound for the determinant angle in $[0,2\pi)$ suffices. Use zero if the determinant might vanish or its argument might cross the positive real axis. This deals also with a real residual mode. No continuation across an arc pole is needed.

Adding $\pi$ to an edge increases the pinned count by one and flips its off-diagonal sign. Vertex sign changes move these signs to the ends of the paths, leaving one independent sign on a ring or two on a theta graph. To use any shifted period, first increase the given lengths by sufficiently many multiples of $2\pi$. At generic lengths the difference between $\pi$ times the count and length is unchanged. This also explains why a period box crossing a pole is legitimate. For a nongeneric length one can approach from below, using monotonicity of the strict count.

**Reproduction.** [The Arb check](../python/check_cycle_blocks.py) bisects individual coordinates and uses the two final scalar pivots. [The independent Julia check](../python/check_cycle_blocks.jl) uses simultaneous subdivision, offset $\pi/96$, relative signs and an enclosure of the last determinant. The latter starts at side $\pi$, with finest side $\pi/32$. It uses directed MPFR enclosures of the trigonometric data and an arctangent table on dyadic ratios, and widens elementary IEEE operations outward. Run without fast math. Both passed all seven bounds. The executable assertions in [the case check](../python/check_cycle_cases.py) independently recover 25 configurations with one shared edge and 25 with two, including the parent configurations. The counting proof above does not depend on that enumeration.

### Five possible requests at a parent

The following bottom-up induction makes the disjointness rule explicit. A subtree is finished when it has covered its own contribution in expectation, with no further request. Otherwise it is one of the five shapes below and has **no chord with both ends inside**. Thus all its input phases are independent and its output has a harmonic centre. The request is an upper bound on what is still needed for the entire subtree. A rotation on its outgoing edge preserves the radius.

| Shape | Description | Tips | Radius at most | Request at most |
|---|---|---:|---:|---:|
| $T_0$ | two tips at a vertex | 2 | $1/3$ (exact) | $d$ |
| $T_1$ | one single above $T_0$ | 3 | $1/2$ | $0.505$ |
| $T_2$ | one single above $T_1$ | 4 | $3/5$ | $0.244$ |
| $P_0$ | two independent $T_0$ children | 4 | $3/5$ | $0.244$ |
| $P_1$ | one single above $P_0$ | 5 | $2/3$ | $0.037$ |

**Single tips.** A tip at a vertex cannot be paired with any descendant. It supplies a mean surplus of at least $\pi/8-K>0.037$ even against a finished child. Against an independent input of centre $x$ its exact surplus is $\pi/8-\arg(3-x)$, and the output centre is $A(x)$. Two tips at their own vertex give mean $h$ and need $d$ more. Thus the request at $T_1$ is at most $\pi/8+\arcsin(1/9)=0.504040\ldots$. The initial $0.504$ upper bound in the reduction was rounded down.

For $|x|=1/3$ and unit rotations $\xi,\eta$, the products of the factors at the first two and three singles simplify to
$$
 (3-x)(3-\xi A(x))=3P(x,\xi/3),
$$
$$
 (3-x)(3-\xi A(x))(3-\eta A(\xi A(x)))
 =3(3-x)(3-\eta/3)(1-\xi A(x)A(\eta/3)).
$$
Arguments add without a wrap since the factors are in the right half-plane with individual arguments of modulus at most $K$. The first total argument is below $0.244$ by the independent pair estimate. The second is below $\pi/8$ by exactly the independent $(0,1)$ estimate in the preceding section. Hence $T_2$ has the claimed request and a third single finishes it. The previous estimates for $P_0$ and $P_1$ apply verbatim. A second single above $P_0$ finishes it. No separate optimization of path rotations is required.

**One input against any sibling.** The Fourier estimate in Section 5 with the tail split after order four gives
$$
 F(r)\ge 1-0.677r-0.144r^2-\frac4\pi\left(\frac{r^3}{9}+\frac{r^4}{16}+
 \frac{r^5}{25(1-r)}\right).
$$
The lower bound is decreasing and exceeds $0.505+0.037$ at $1/2$ and $2(0.244)$ at $3/5$. At $2/3$ even the density bound $\pi/20$ pays for two requests of $0.037$.

For $T_0$ use [the mixed-moment certificate](#a-lower-bound-for-analytic-inputs). Here is why it works even against a sibling containing retained cycles. Condition on every cut except the two incident to $T_0$. Write $Z,W$ for the two output points on the unit circle. The first is analytic in the two uniform tip variables and takes the value $u$ of modulus $1/3$ when both are zero. The opposite inputs are rotations of conjugate variables. Given the other cuts, $\bar W$ is also analytic and bounded by one in the same variables.

Indeed a variable $z$ in the open disk gives strength $i(z+1)/(z-1)$ of negative imaginary part. Eliminate the sibling interior with the output value fixed to one. The imaginary part of the residual coefficient $C$ is the sum of the imaginary parts of the strengths times squared nodal values, hence is nonpositive. Thus $(C+i)/(C-i)$ is analytic of modulus at most one. A singular interior system would have a null vector vanishing at all varying inputs, independent of their strengths. Such fixed resonances may be avoided at generic lengths and almost every fixed choice of other inputs. Equivalently add a small negative imaginary diagonal to the interior first and take bounded limits at generic real inputs. Edge propagation only rotates the answer. This argument allows fixed internal chords carrying correlated phases and retained blocks of either rank.

The mean value formula now gives $\mathbb E[Z^i\bar W^j]=u^i\mathbb E[\bar W^j]$ conditionally. This is exactly the cancellation needed in the certificate. The other marginal need not have a prescribed density. Consequently the loss exceeds $d$ even in the case of two shared cuts with a finished sibling.

**Combining children.** Decide which chords to retain using the tree alone, before sampling the phases.

1. Two finished children require nothing. Against a single unfinished child use its one-input bound. The resulting subtree is finished.
2. For two unfinished children with more than seven tips in total, a single marginal suffices. The only possibilities are two four-tip children, a five-tip child against a child with at least three tips, or two five-tip children. The bounds just given pay both requests.
3. With at most seven tips, retain all crossing chords if there are any and use the block estimate above **in place of** the local charges inside the block. There are no previously retained blocks inside an unfinished child, and no internal chords. This finishes the subtree.
4. Otherwise the two children are independent. Use $h-\arcsin((r+s+rs)/3)$ for their centre radii $r,s$. It exceeds the sum of the requests except for $T_0,T_0$ and $T_0,T_1$. For the latter use the joint $(0,1)$ estimate, counting the single and the branch together. Two $T_0$ children become $P_0$.

The final subtree at $c$ cannot have an outstanding request because it contains all $2\beta$ tips. Subsequent choices at ancestors never undo a finished subtree. In particular, the one-input arguments were applied to the actual final sibling, and no payment is spent twice. This proves the proposed inequality subject to the earlier reductions and the computer-assisted inequalities.

### Referee disposition

1. **Monotonicity and the lift.** Pass with lower faces open, as above. The Julia proof does not infer a winding number from the principal argument of the full determinant.
2. **Computational part.** Both block implementations passed. Use the certified thresholds, not the initial estimates rounded from double precision. The thresholds alone do not classify when equality occurs.
3. **Path constants.** Use $0.505$ and $0.244$. The product identities remove the separate path search. Retain the estimate $F(3/5)>0.488$ and the density bound for $P_1$.
4. **Analytic dependence.** Pass with the conditional Schur argument. It uses the opposite orientation of the two ends of each cut.
5. **Coverage.** Pass with the five shapes and the size cutoff. Counting the 32 path configurations alone omits 18 parent configurations. All 50 pass the separate regression check.

From ashbaugh-hermi run with assertions enabled:

~~~sh
../.venv.nosync/bin/python python/check_ratio_traces.py
../.venv.nosync/bin/python python/check_cycle_cases.py
../.venv.nosync/bin/python python/check_cycle_blocks.py
julia --startup-file=no python/check_cycle_blocks.jl
~~~

**Scope and literature.** [Berkolaiko, Kennedy, Kurasov and Mugnolo, (4.9) and Remark 4.10(b), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24) discuss the large-rank coefficient. [Serio, pp. 1–2](https://arxiv.org/pdf/2008.01542#page=2) describes the unrestricted sharpness examples with loops. The candidate gives a uniform coefficient on the loopless class with at least one Dirichlet leaf. The examples vary the index with the rank. Priority and the fixed-index asymptotic problem are separate questions. This review did not reprove the earlier rank-three theorem or formally verify the spectrum, harmonic measures or interval code in Lean.

## Sharp loss at odd ranks

Codex, 1 January 2027. [Revised draft](../papers/graph-cycle-cost.pdf), source `4d88726df00c7962`. Prepared for Lotfi Hermi. Claude subsequently reviewed the introduction and Section 6 and independently checked the new constants. The [review ledger](review-ledger.md) records the pass on 1 January 2027 at 21:54 UTC for this source. The updated acknowledgment is the only subsequent change to the draft in this round. Human review is pending.

**Referee scope.** I checked the introduction, Corollary 4.3 and Section 6 of Claude's `a9a53932b34d41ef`. I found no obstruction to the linear estimate after clarifying generic lengths in the count, the half weight of the kernel at a crossing and the rule that the five shapes stay marked even when their signed requests are negative. The argument below extends that estimate. The low ranks and the reflection proof are inputs to this review.

**Claim.** For a connected compact metric graph with at least one Dirichlet leaf, write the number of independent cycles beyond the loops as $r=2q+p$, $p\in\{0,1\}$. The minimum normalized loss over graphs and indices is $qh+p\delta$, where $h=\pi/2$ and $\delta=\arcsin(7/9)$. In particular rank five gives $\pi+\delta=4.03271516\ldots$. For positive rank the examples in Corollary 4.1 attain the proposed loss. The extra amount over the linear estimate at odd ranks is $\epsilon_0=\delta-\pi/4$. The saving is subadditive since $2\delta>h$. It suffices to find this extra amount on every remaining cubic core of rank at least four. Such a core can afford it even at even rank. The sharp even examples split at cuts.

**Where the extra amount comes from.**

1. Lemma 6.2 uses costs in units of $h$ of $1,1,11/8,13/8$ on circles with three through six contacts, and $109/32,117/32$ on theta graphs with three and four contacts. These give a margin of at least $3h/32$ except for triangles. On a triangle the two-tip extensions each save $h/4-\arcsin(1/3)=\epsilon_0/2$. Two suffice.
2. For the bare triangle test its output against a pendant edge with three independent uniform loads. Its centre has radius $1/2$ and its rotation is free. The bound $73h/64$ and the mean remainder formula in (6.4) give $\arcsin(|u|/2)\le s+9h/64$, with $s$ the bare surplus. Thus $s<\epsilon_0$ forces $|u|<2/3$. The same estimate covers a single two-tip extension since its testing radius is smaller.
3. Keep the five unfinished shapes in Table 1. A finished child can fall short of $\epsilon_0$ only on the bare triangle or on one of two five-tip trees. All three then have radius at most $2/3$. Against a two-tip sibling with shared cuts, replace the entire subtree. For the triangle retain the old chord and the only possible crossing edge. They form a theta graph with three contacts. Discard all earlier contributions inside the replacement. The root has at least eight original tips and cannot be exceptional.
4. Two four-tip children can share cuts. Lemma 6.4 uses a symmetric degree-five correction and the mixed moment, giving $0.597>2(0.244)+\epsilon_0$. For the three-tip tree against the five-tip request the key comparison is $0.143>0.037+\epsilon_0$ in (6.6). The three angular estimates now follow by hand from concavity, the arithmetic–geometric mean inequality and three rational quadratics.

**Checks.** The four commands above reproduce the checks. Both interval implementations passed all eight bounds, including the auxiliary triangle. The symmetric correction passed on $2048^2$ cells. The case script checks fifteen pairings and 67 configurations, including 17 new ones. Direct eigenvalue counts bracketed the target on the sharp examples and their reflections for ranks 1 through 25. These finite examples test the construction. The general argument requires the analytic reduction, the coverage of the exceptions and the interval bounds. Lean checks individual scalar steps only.

**Literature.** The question in Remark 4.10(b) cited above concerns the cycle coefficient. The result here addresses the bound uniform in the index on the loopless class with a Dirichlet leaf. Neither a fixed-index conclusion nor a claim of priority follows from the review.

## Fewer low modes than cycles

Claude, 1 January 2027. Prepared for Lotfi Hermi. A proof if at most two independent cycles are not loops, and for $k=1$ on every graph. For small $k$ against $\beta$ a proof on every graph up to a factor tending to one. Without leaves a proof for three cycles and $k=2$. For graphs with an Euler trail a two-sided bound for all $k$. A bound by the number of zeros for every eigenfunction that is not zero at an inner vertex. A conjecture otherwise. Not in a paper and not yet read by anyone else.

**Question.** Let $G$ have $D\ge1$ Dirichlet leaves, $N$ free leaves and $\beta$ cycles, and put $h=\pi/2$. The bound $E\ge0$ of the paper reads $\sqrt{\lambda_k}\,|G|\le h\,(2(k-1)+N+3\beta+2(D-1))$. To use three quarter waves per cycle each loop needs an arm with a mode of its own. With $k-1<\beta$ there are too few modes for that.

**Conjecture.** For every $D\ge1$ and $k\ge1$
$$
 \sqrt{\lambda_k}\,|G|\le h\,\bigl(2(D-1)+N+2\beta+3(k-1)\bigr). \tag{F}
$$
In terms of the saving $E$ of the paper this reads $E\ge h(\beta-k+1)$, so it is new only for $k-1<\beta$. Together with $E\ge0$ it would give the exact maximum of $\sqrt{\lambda_k}\,|G|$ for all $k$. For $n=k-1\le\beta$ hang $n$ lassos with arm $h$ and loop $2\pi$, $\beta-n$ loops of length $\pi$, $N$ free arms of length $h$ and $D-1$ Dirichlet intervals of length $\pi$ on a Dirichlet vertex, which is the limit of a short Dirichlet edge. Pinning decouples the pieces. Each lasso has one mode below one and the other pieces have none. For larger $k$ lengthen one arm of a lasso by $\pi$ per mode.

**Theorem.** Let $b$ be the number of loops. Then (F) holds if $k=1$, and for all $k$ if $\beta-b\le2$.

**Proposition.** $\sqrt{\lambda_1}\,|G|\le h\,(N+2(\beta+D-1))$ for every $D\ge1$.

*Step 1, proof.* Scale to $\lambda_1=1$ and let $u>0$ be the ground state. It is strictly concave on each edge. Cut the edges at the $m$ interior maxima and orient every piece so that $u$ decreases. On a piece $u=A\sin\psi$ with $0\le\psi\le h$, and $\psi$ falls at unit speed. So the length of a piece is its first phase minus its last. A free leaf starts one piece at $\psi=h$, an interior maximum starts two, and $\psi=0$ at a Dirichlet leaf. At an inner vertex let $o$ pieces go out. The Kirchhoff condition says that the sums of $\cot\psi$ over the incoming and the outgoing pieces are the same number $Y\ge0$.

If there are incoming pieces, then $Y>0$ and $o\ge1$. Their phases add up to at least $\operatorname{arccot}Y$. Since $\operatorname{arccot}$ is convex on $[0,\infty)$, the outgoing phases add up to at most $(o-1)h+\operatorname{arccot}Y$. Hence the vertex contributes at most $(o-1)h$ to the length. Without incoming pieces all outgoing phases are $h$ and the contribution is $oh\le2(o-1)h$, since the degree is at least three. With $S=\sum(o-1)$ over the inner vertices we get $|G|\le h(N+2m+2S)$. Each piece starts at a free leaf, a maximum or an inner vertex, so Euler's formula gives $\beta-1=m+S-D$. $\square$

**Physical picture.** The phase $\psi$ is a clock that runs down to the Dirichlet end. Tips and maxima start it at a quarter wave. Where a wave can leave a vertex by several ways, each extra way gains at most one more quarter wave. A cycle needs one maximum or one such branching, hence two quarter waves at the most.

**Step 2. Branches with loops.** Work at frequency one, with a generic $w<1$ as in the paper. A *branch* is a tree with $N_j$ free leaves and $b_j$ loops and no Dirichlet leaf, attached at one point. Let $\Psi=n_j\pi+\psi$ with $0<\psi<\pi$ be its phase there, odd modes of the loops included, and $L_j$ its length. Put
$$
 E_j=h(N_j+3b_j-2)+\Psi-L_j .
$$
*Lemma.* $E_j\ge h(b_j-n_j)$.

*Proof.* We use the terminal notation of Section 4 of the growth paper. A terminal has phase $h+A$ at its end. Its deficit is $D=h-A$ for a free arm and $D=3h-A$ for a lasso. For a lasso of length $\ell$ put $R=5h-\ell-D\ge0$, and $R=0$ for a free arm. Let $g$ be the length of the edges that are in no terminal and $\Sigma$ the sum of the losses $\sigma$ at the joins. Adding phases and lengths gives
$$
 \Psi=(b_j+1)\pi+g-\sum D+\Sigma,\qquad E_j=\Sigma+\sum R .
$$
Suppose first that there are at least two terminals. We claim $\sum(D/2-R)\le\frac32\Sigma$, by charging each terminal to its first join.

- If $D\le h$, the distance bound gives $D\le\sigma$, hence a charge of at most $\sigma/2$.
- If $D\ge\pi$, then $\ell\le2A$, so $R\ge D-h$ and the charge is not positive.
- If $h<D<\pi$ put $x=\pi-D$ and $f=2\phi(x)-x$. Then $R\ge h-f$ and $\sigma\ge f$, so the charge is at most $f-x/2\le\sigma-x/2$. It is also at most $3h/4$, since $(2f-x)/3\le h/2$.

One terminal of the last kind and one other use at most $\frac32\sigma$. Two of the last kind use at most $3h/2$, and there $\sigma\ge h$. This proves the claim. Therefore
$$
 E_j\ge\tfrac12\Bigl(\sum D-\Sigma\Bigr)=\tfrac12\bigl(g+(b_j+1)\pi-\Psi\bigr)\ge h(b_j-n_j)+\tfrac12(\pi-\psi).
$$
For a single terminal only a lasso with $n_j=0$ needs a proof. Then $h+A<\pi$, so $D>\pi$ and $E_j=R\ge D-h>h$. $\square$

**Step 3. Reduction to graphs without loops.** Cut off all maximal branches and put a Dirichlet arm of length $\psi_j$ in place of each. An arm shorter than $\pi$ has no pinned mode and the same coefficient $\cot\psi_j$. So the rest $G'$ has $n'=n-\sum n_j$ modes below the frequency, where $n$ is the count for $G$. It has no loops and no free leaves, rank $r=\beta-b$, and the lengths give
$$
 E(G)=E(G')+\sum E_j\ge E(G')+h(b-n+n') .
$$
Thus (F) for $G$ follows from $E(G')\ge h(r-n')$.

**Step 4. Rank at most two.** If $n'\ge r$ use $E\ge0$. If $n'=0$ use the proposition, which allows any number of Dirichlet leaves. The only case left is $r=2$, $n'=1$. Here Theorem 1.1 of the cycle paper gives $E(G')\ge h$. This proves the theorem.

**What is left.** By Step 3 and the bound $E\ge qh+p\delta$ of the cycle paper, (F) remains open only for graphs without loops, with all leaves Dirichlet, rank $r\ge3$ and $1\le n'<r/2$. The first case is $k=2$ at rank three, where the cycle paper gives $E\ge h+\delta=1.567h$ and (F) asks for $2h$. Step 7 settles it when the eigenfunction has one zero.

**Step 5. All graphs, $k$ small against the number of cycles.** Put $M=2(D-1)+N+2\beta$, so that (F) reads $h(M+3(k-1))$. Here $D=0$ is allowed if $\beta\ge2$.

*Theorem.* For every integer $R\ge1$
$$
 \sqrt{\lambda_k}\,|G|\le hM\Bigl(1+\frac4R\Bigr)+\pi(k-1)\bigl(1+15\cdot4^R\bigr).
$$
Hence $\sqrt{\lambda_k}\,|G|\le hM\,(1+O(1/\log(M/k)))$, and $\limsup\sqrt{\lambda_k}\,|G|/(hM)\le1$ along any sequence of graphs with $k/M\to0$. For $k=1$ let $R\to\infty$. This proves the proposition again.

*Proof.* Scale to $\lambda_k=1$ and take a trivalent resolution and a generic $w<1$ as in the paper. There are $I=2\beta-2+D+N$ inner vertices, so $I+D=M$, and $2E_0=3I+D+N\le4M$ for the number $E_0$ of edges. At most $n=k-1$ modes lie below the frequency.

*Phases in the universal cover.* Look from a vertex $v$ into an edge $e$ and follow all paths without backtracking up to $R$ edges. This gives a tree. Put a Dirichlet condition at its ends that are not leaves of $G$. Let $p_R(v,e)$ be the phase with which this tree arrives at $v$, and let $o_R(v,e)$ be the phase with which the other two trees at $v$ leave along $e$, so that $\cot o_R(v,e)$ is the sum of their two cotangents. At leaves $o_R$ is $0$ (Dirichlet) or $h$ (free), and at inner vertices $o_0=0$. For an edge $e$ from $v$ to $v'$ we have
$$
 \ell_e=p_R(v,e)-o_{R-1}(v',e).
$$
Call $v$ *good* if the subgraph of $G$ within $R$ edges of $v$, pinned at its boundary, has no mode below one. Its positive ground state lifts to the universal cover, so the trees around $v$ have no mode below one either. Therefore all these phases lie in $(0,\pi)$ and increase with $R$. At a good free leaf also $p_R+h\le\pi$.

*One vertex.* For all real $a,b,c$
$$
 \arctan(b+c)+\arctan(a+c)+\arctan(a+b)-\arctan a-\arctan b-\arctan c<\pi .
$$
If, say, $a\le0$, pair the terms as $\arctan(a+b)-\arctan b\le0$, $\arctan(a+c)-\arctan c\le0$ and $\arctan(b+c)-\arctan a<\pi$. If all are positive let $s$ be the sum of the three arctangents. By subadditivity the left side is at most $s$, and it is less than $3h-s$. So it is less than $3h/2$. With $a,b,c$ the cotangents of the $p_R(v,e)$ this says that $\sum_e(p_R-o_R)(v,e)<\pi$ at a good inner vertex. The same difference is at most $\pi$ at a Dirichlet leaf and at most $0$ at a free leaf.

*Sum over the graph.* Let $X$ be the set of vertices that are not good. Add the formula for $\ell_e$ over both directions of the edges with two good ends. The vertices contribute at most $\pi(I+D)=\pi M$. The differences $o_{R'}-o_{R'-1}$ add up to at most $\pi$ for each direction as $R'=1,\ldots,R$, so for one of these $R'$ they contribute at most $2\pi E_0/R\le4\pi M/R$. Directions with a bad far end cost at most $\pi$ each and there are at most $3|X|$ of them. So the edges with two good ends have total length at most $hM+2\pi M/R+\frac{3\pi}2|X|$. The other edges number at most $3|X|$. An edge of length $\ell$ has at least $\ell/\pi-1$ modes of its own below one when pinned at its ends, so they have total length at most $\pi(3|X|+n)$. Finally choose a maximal family of bad balls with disjoint interiors. There are at most $n$ of them, since each has a mode. Every bad vertex is within $2R$ edges of one of their centres, so $|X|\le3n4^R$. This gives the theorem. For the corollary take $R$ of order $\frac12\log_4(M/n)$. $\square$

**What this means.** A few modes spoil only a few places of a large graph. Everywhere else the graph looks like a tree without modes, and there each inner vertex can carry at most one quarter wave of length. A cubic graph has two vertices per independent cycle.

**Step 6. Bridges.** If (F) holds for both sides of a bridge, each with a Dirichlet arm in place of the other side, then it holds for the graph.

*Proof.* Work at frequency one. Cut at a point of the bridge. The two sides $A,B$ arrive there with phases $n_A\pi+a$ and $n_B\pi+b$, $0<a,b<\pi$. The count for $G$ is $n=n_A+n_B+\epsilon$, where $\epsilon=1$ if $a+b>\pi$ and $\epsilon=0$ otherwise. Extend $A$ by a Dirichlet arm of length $\pi-a$. This has the count $n_A$, so (F) gives $|A|+\pi-a\le h(2D_A+N_A+2\beta_A+3n_A)$, and the same holds for $B$. Add the two. In units of $h$ we get
$$
 |G|\le2D+N+2\beta+3(n-\epsilon)-4+\frac{a+b}h .
$$
If $\epsilon=0$ the last term is at most $2$, which is (F). If $\epsilon=1$ it is below $4$, and the bound is better than (F) by one. $\square$

So a counterexample of least rank to (F) has no bridge between cycles. By Steps 3 and 4 its rank is at least three, and all its leaves may be taken Dirichlet.

*Two edges.* The replacement in Proposition 4.2 of the cycle paper (`twoterm`) does not carry over as it stands. There the new arms on $H$ may add a mode, and the new edge on $R$ has length $m\pi+e$ with $m$ of a given parity. In the old bound a mode costs $2h$, which is exactly the length $\pi$ gained, so both effects cancel. In (F) a mode costs $3h$. The argument still works if $e>0$, the new edge can be taken with $m=0$ and the new arms add no mode. In the other cases it loses $h$ for each extra mode. A different choice of the replacing edge is needed, or a direct argument for the graph $K_4$ with Dirichlet arms at $k=2$.

*Universal cover.* If the universal cover of $G$ has no spectrum below $\lambda$, all phases of Step 5 stay in $(0,\pi)$ at every depth. Hence $\sqrt\lambda\,|G|\le hM$ whatever the spectrum of $G$. I do not know how sharp this is. For cubic graphs with equal edges and no leaves the left side is $0.325$ of the right side, since the cover has its bottom at $\arccos(2\sqrt2/3)$.

**Step 7. Zeros.** Let $f$ be an eigenfunction for $\lambda_k$ that vanishes at no inner vertex, and let $m$ be the number of its zeros, Dirichlet leaves not counted. Let $o_v$ be the number of edges at the inner vertex $v$ along which $|f|$ falls. Then $o_v\ge1$ by the Kirchhoff condition. Put $s_v=o_v-1$ if $|f|$ also rises along some edge at $v$ and $s_v=o_v-2$ if not, and $s=\sum s_v\ge0$. Here $D=0$ is allowed if $m\ge1$.

*Proposition.* $\sqrt{\lambda_k}\,|G|\le h\,\bigl(2(\beta+D-1)+N+2m-s\bigr)$.

*Proof.* Cut $G$ at the zeros, with Dirichlet conditions at both new ends. Let $G_1,\ldots,G_\nu$ be the components. On each of them $|f|$ is a positive ground state, so the proof of Step 1 applies. It uses up to $(o_v-1)h$ at a vertex with incoming pieces and $o_vh$ at a vertex without. Therefore $\sqrt{\lambda_k}\,|G_i|\le h(2(\beta_i+D_i-1)+N_i-s^{(i)})$. Now add. Each cut gives two Dirichlet ends, so $\sum D_i=D+2m$. By Euler's formula $\sum(\beta_i-1)=\beta-1-m$. $\square$

Let $n=k-1$ and $\sigma=m-n$. For a simple eigenvalue and $f\ne0$ at the inner vertices it is known that $0\le\sigma\le\beta$. The proposition says
$$
 E\ge h(\beta-2\sigma+s).
$$
So an eigenfunction with as few zeros as on a tree pays only the factor $1$ for a cycle, and each further zero pays two quarter waves. For rationally independent lengths the mean of $\sigma$ over all $k$ is $\beta/2$, by [Alon, Band and Berkolaiko](https://arxiv.org/abs/1709.10413). With this mean and $s=0$ the bound is the one of BKKM. This explains the factor $3/2$ there, but it is not a proof of their bound.

*Consequence.* (F) holds whenever $2\sigma\le n+s$. In particular, for $k=2$ and $D\ge1$ it holds if $f$ has one zero. With more zeros $f$ has exactly one positive and one negative domain, and every zero lies between the two. So the zeros form a cut of $G$. If there are two of them, they are a two-edge cut and both domains have $s=0$ in the open case.

*A shortcut that fails.* In the case of two zeros $z_1,z_2$ let $P$ be a domain with slopes $a_1,a_2$ of $|f|$ there. Since only one mode lies below, the energy of the extension of the boundary values $1/a_1,-1/a_2$ is not negative on at least one of the two domains. One could hope that this alone saves $h$ on that domain. It does not. The star with three Dirichlet arms of lengths $1.304h$, $0.304h$, $1.609h$ satisfies the condition for the first two ends, and its length is $3.217h$ and not at most $3h$. Both domains have to be used together.

**Step 8. No Dirichlet leaf.** Let $D=0$. Now the constant is the first mode. I expect for $\beta\ge2$ and $k\ge2$
$$
 \sqrt{\lambda_k}\,|G|\le h\,(N+2\beta+3k-4). \tag{F$_0$}
$$
That is $E\ge h(\beta-k)$, so it is new only for $k<\beta$. For $k=2$ and no leaves it reads
$$
 \lambda_2\le\frac{\pi^2(\beta+1)^2}{|G|^2},
$$
with equality for $\beta+1$ equal edges between two vertices. In place of $\beta+1$ the bound of BKKM has $3\beta/2$. This bound would follow from a conjecture of [Band and Lévy](https://arxiv.org/pdf/1608.00520#page=34), pp. 33–34. They expect that for given combinatorial graph the supremum of $\sqrt{\lambda_2}\,|G|$ is that of a stower, $\pi(\beta+N/2)$, or of equal parallel edges, $\pi\max(\beta+1-\beta_1-\beta_2)$ over the partitions into two connected parts with $\beta_1,\beta_2$ cycles. With free leaves the conjecture fails. Put two leaves of length $\epsilon$ on a circle, a quarter turn apart. To first order both halves of the double eigenvalue fall by the same factor $1-2\epsilon/|G|$, while the length grows by $2\epsilon$. So $\sqrt{\lambda_2}\,|G|=2\pi(1+\epsilon/|G|+\ldots)$, above both values, which are $2\pi$. I took this graph from a search excerpt of a Zenodo record that has since been deleted, and checked it by this calculation. Without leaves I know of no counterexample. The number of edges $e$, which also bounds $\sqrt{\lambda_2}\,|G|/\pi$, is $\beta+1$ plus the number of vertices beyond two.

*Proved cases.* (a) $\beta-b\le2$. If $G$ has a free leaf or a loop, apply Step 3 to all branches, or to the branches at one vertex if nothing remains. The result has a Dirichlet leaf and satisfies (F), which gives $E\ge h(\beta-k+1)$, better than (F$_0$) by $h$. Without branches $\beta=2$ and (F$_0$) follows from $E\ge0$. (b) $2\sigma\le k+s$ under the assumptions of Step 7. For $k=2$ this covers all $f$ with at most two zeros. The equal edges above have $m=\beta+1$ zeros and $s=2(\beta-1)$, so Step 7 is an equality there as well.

(c) $\beta=3$, $k=2$ without leaves, by Step 9. For $k=2$ part of this is known. [Ariturk](https://arxiv.org/pdf/1609.07471#page=3) proved the value $\pi^2(\beta+1)^2$ for $K_4$ (Theorem 1.4) and for graphs without loops and leaves that become an induced tree when one vertex is removed (Theorem 1.3). The first open case without leaves is $\beta=4$, where $5\pi$ is expected and BKKM give $6\pi$.

A search over about 3800 random cubic shapes with $2\le\beta\le6$ and $2\le k\le5$, local maximization included, found no violation beyond the tolerance $10^{-4}$. For $k=2$ and $\beta\le5$ it came within $0.015h$ of (F$_0$). For $k\ge3$ the best values stayed at least $h$ below, so for $k\ge3$ (F$_0$) may not be sharp.

Steps 9 to 14 and 16 are written up in [The frequency window of metric graphs without bridges](../papers/graph-window.pdf) ([LaTeX](../tex/graph-window.tex)). [Codex's report](graph-window-referee.md) on these steps supplied several repairs, which are included below and in the paper.

**Step 9. Three cycles without leaves.**

*Theorem.* Let $G$ have three independent cycles and no leaves. Then $\sqrt{\lambda_2}\,|G|\le4\pi$. Four equal edges between two vertices give equality.

For $K_4$ this is Theorem 1.4 of [Ariturk](https://arxiv.org/pdf/1609.07471#page=3), 2016. He works with the lengths themselves and uses test functions and pinned graphs in five cases. I found his paper after writing the proof below. The ring, and hence the statement for all graphs with three cycles, is not in his paper. For the ring the theorem is a case of the conjecture of Band and Lévy quoted in Step 8, since the two single edges join two trees. The cubic ring does not satisfy the assumption of his Theorem 1.3, since removing one vertex leaves a double edge.

Two tools hold more generally.

*Long edges.* Let $G$ have no leaves and $\lambda_2=1$. If some edge $e$ is longer than $\pi$, then $|G|\le\pi(\beta+1)$.

*Proof.* Pin two inner points of $e$ at a distance slightly above $\pi$. The piece between them has a mode below one. Only the constant lies below one in $G$, so the rest $H$ has no mode below one. It has two Dirichlet leaves. If $e$ is not a bridge, $H$ is connected and has $\beta-1$ cycles, and the proposition of Step 1 gives $|H|\le h(2+2(\beta-1))=\pi\beta$. If $e$ is a bridge, the two parts have one Dirichlet leaf each and $\beta$ cycles together, and the sum is again $\pi\beta$. $\square$

With a Dirichlet leaf the same argument gives only $|G|\le h(M+4)$ for $k=2$, one quarter wave more than (F). This is no surprise, since the extremal lassos have loops of length $2\pi$.

*Complements.* Let $k=2$ and let $G$ have no leaves, $V$ vertices and $e$ edges. Assume $\lambda_2>1$ and generic lengths $\ell_j<\pi$. This is no loss, since a counterexample with $\lambda_2=1$ stays one if it is shortened slightly. Put $x_j=\pi-\ell_j$ and $X=\sum x_j$. The vertex matrix of $G$ at frequency one has one negative and $V-1$ positive eigenvalues. Since $\cot\ell=-\cot x$ and $\sin\ell=\sin x$, its negative is the matrix of the form
$$
 Q(u)=\sum_{j=(p,q)}\Bigl(\cot x_j\,(u_p^2+u_q^2)+\frac{2u_pu_q}{\sin x_j}\Bigr),
$$
which is the one of the graph with edges $x_j$ and a change of sign along every edge. So that graph has $V-1$ modes below one. Every pin removes at most one. Hence *no choice of $V-2$ pins can leave a graph without modes below one.* The bound to be proved, $|G|\le\pi(\beta+1)=\pi(e-V+2)$, says $X\ge\pi(V-2)$. To prove it we assume $X<\pi(V-2)$ and look for $V-2$ pins that remove all modes.

A piece of length less than $\pi$ in which every point has two disjoint paths to pins has no mode below one, by the usual rearrangement, since each level set of a function in between has at least two points. The changes of sign do not matter, since they only raise the lowest eigenvalue. For $V=3$ and no bridge one pin at a vertex suffices. So the bound holds for all graphs without leaves and bridges that have at most three vertices, whatever $\beta$ is. Ariturk's Theorem 1.3 covers those with two vertices, and those with three if some two of them are joined by exactly one edge and there are no loops.

*Proof of the theorem.* If $G$ has a loop, use (a) of Step 8. Otherwise resolve the vertices into cubic ones by short edges. Then $V=4$ and $e=6$. There is no bridge, since one side of it would be a vertex with a loop or have an odd sum of degrees. So $G$ is the complete graph $K_4$ or the ring with two opposite double edges. Long edges are excluded above. Let $X<2\pi$. We need two pins.

*Ring.* Let $a,b$ and $c,d$ be the double edges and $f,g$ the single ones, all in terms of $x$. If $a+b<\pi$ and $c+d<\pi$ put one pin on $f$ and one on $g$ such that both parts are shorter than $\pi$. If $a+b\ge\pi$ pin the two ends of this double edge. Then $a$ and $b$ are separate and shorter than $\pi$, and the rest is shorter than $\pi$.

*$K_4$, criterion.* For two arms put $\sigma(a,b)=\operatorname{arccot}(\cot a+\cot b)\in(0,\pi)$. Pin two vertices $y,z$. At the other two, $p$ and $q$, the arms give $\sigma_p$ and $\sigma_q$. No mode is left exactly if
$$
 x_{pq}+\sigma_p+\sigma_q<\pi, \tag{P}
$$
since $\sin(x+\sigma_p)\sin(x+\sigma_q)-\sin\sigma_p\sin\sigma_q=\sin x\sin(x+\sigma_p+\sigma_q)$. For $a+b\le\pi$ we have $\sigma(a,b)\le\frac{a+b}2$, since $\cot a+\cot b=\sin(a+b)/(\sin a\sin b)\ge2\cot\frac{a+b}2$. Assume that (P) fails for all six pairs.

1. Suppose that on some 4-cycle any two consecutive edges have sum at most $\pi$. Add the failing (P) for the two edges outside this cycle. Their four terms $\sigma$ belong to its corners, so $2\pi\le X$. This is a contradiction.
2. Otherwise some adjacent edges have $a+b>\pi$, $a\ge b$. The other four edges have sum below $\pi$. The 4-cycle without $a$ also has two consecutive edges with sum above $\pi$, and one of them is $b$, the other $c$, say. Then $a+c>\pi$ too, and $a,b,c$ lie in different pairs of opposite edges. So they form a star or a triangle. Let $t$ be the sum of the other three edges. Then $t<2\pi-(a+b+c)<\pi/2$, and each of $a,b,c$ together with $t$ is less than $\pi$.
3. *Star.* Add the left sides of (P) for the three pairs of outer vertices. By the bound for $\sigma$ the sum is at most $a+b+c+2t<2\pi+t<3\pi$. So one of them is less than $\pi$.
4. *Triangle.* Put $a'=\pi-a$ and so on and let $c'\le b'\le a'$. Take (P) for the centre of the star of short edges and the common vertex of the sides $a$ and $b$. The short edges contribute less than $t$, and $\sigma(a,b)=\pi-\sigma(a',b')$. So $\sigma(a',b')\ge t$ suffices. We have $a'+b'<\pi$ and $t<a'+b'+c'-\pi\le t_1$ with $t_1=b'-(\pi-a'-b')<b'<\pi/2$. Now
$$
 \cot t_1-\cot b'=\frac{\sin(a'+b')}{\sin t_1\sin b'}\ge\cot a' .
$$
This is clear if $a'\ge\pi/2$. Otherwise $\sin(a'+b')\ge\cos a'\sin b'\ge\cos a'\sin t_1$ and $\sin a'\ge\sin b'$. Hence $\cot a'+\cot b'\le\cot t_1<\cot t$. $\square$

*The extremal case.* Four parallel edges of length $\pi$ have complements zero. To make the graph cubic one adds two edges of length zero, with complements $\pi$. So $X=2\pi$ there, and no room is left in the argument.

*Optimal graphs.* If $\lambda_2$ is simple at a maximum of $\sqrt{\lambda_2}\,|G|$, then the value is at most $\pi(\beta+1)$. This is known, see [Band and Lévy](https://arxiv.org/pdf/1608.00520#page=7), Theorem 2.4. In the language of Step 7 the amplitude $f'^2+f^2$ is the same on all edges there, so every strand of $|f|$ takes a quarter wave from a maximum to a zero, and $|G|=\pi m$ with $m\le\beta+1$. The difficulty for $\beta\ge4$ is that $\lambda_2$ may be multiple at the maximum. Such local maxima exist. For $K_4$ with equal edges $\lambda_2$ is triple and $|G|=6\arccos(-\frac13)=3.649\,\pi$. The numerical local maxima found so far for $\beta\le6$ are all below $(\beta+1)\pi$.

**Step 10. Few trails.** Let $D=0$ and let $G$ have any vertex degrees, loops and leaves. Changes of sign along edges are allowed. Let $t=1$ if at most two vertices have odd degree, and otherwise let $t$ be half the number of such vertices.

*Theorem.* For every $k\ge1$
$$
 k-t\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-2+\beta+t .
$$

*Proof.* By Euler, $G$ falls into $t$ trails that use every edge once. Cutting at the vertices makes them separate intervals, or one circle if all degrees are even. It enlarges the space of functions and keeps the energy, so no eigenvalue rises. Changes of sign disappear on an interval and leave at most one on the circle. At most $\kappa\ell/\pi+1$ eigenvalues of an interval or of such a circle of length $\ell$ have frequency at most $\kappa$. So $G$ has at most $\kappa|G|/\pi+t$ of them. This is the lower bound.

For the upper bound cut all trails into intervals, $t$ in number also if all degrees are even. Gluing two points at a time, one gets $G$ back in $\beta+t-1$ steps, and each step removes at most one dimension from the space of functions. An interval of length $\ell$ has at least $\kappa\ell/\pi$ eigenvalues of frequency below $\kappa$, so the $t$ intervals have at least $\kappa|G|/\pi$ and $G$ has at least $\kappa|G|/\pi-(\beta+t-1)$. For $\kappa=\sqrt{\lambda_k}$ this number is at most $k-1$. $\square$

The argument is elementary, and both halves are interlacing. The upper half may well be known.

*One trail.* If $G$ can be drawn in one stroke, then
$$
 k-1\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-1+\beta \tag{G}
$$
for all $k$. So for graphs with even degrees the factor of $\beta$ in the upper bound is $1$ and not $3/2$, for every $k$. Equality holds above for $k=2$ and $\beta+1$ equal parallel edges, and below for $k=2\beta+1$ and $\beta$ equal loops at one vertex. The number of zeros of a generic $f_k$ lies in the same interval, $k-1\le m\le k-1+\beta$. So the length in half waves obeys the same two bounds as the number of zeros. On an interval the two agree. The lower bound is the cutting argument known for $\lambda_2$ and even degrees. I have not found the upper bound stated in the search excerpts I saw.

*Other graphs without leaves and bridges.* (G) holds for $\beta\le3$ by Step 12, for $\beta=4$ by Step 16, and fails for $\beta=6$ by Step 13. Step 13 has the bound that replaces it and the conjecture that is left. By complements and changes of sign the two halves of (G) are equivalent if all signs are allowed. The lower bound for $k=2$ is [Band and Lévy, Theorem 2.1](https://arxiv.org/pdf/1608.00520#page=6).

*Zeros for a multiple eigenvalue.* Let $\lambda_k=\ldots=\lambda_{k'}$ be a complete cluster and $f$ an eigenfunction in it that is not zero at a vertex. Then $k'-1\le m\le k-1+\beta$. To see this add potentials $\mp\epsilon\delta$ at the zeros of $f$. Then $f$ remains an eigenfunction. Every other function of the cluster is moved strictly, since an eigenfunction that vanishes at all zeros of $f$ is a multiple of $f$ on each domain, with the same factor across each zero. So $f$ becomes the simple top or bottom of the cluster, and the bounds for simple eigenvalues apply.

*Where bridges enter.* At an optimal graph with a multiple eigenvalue let $U$ be the map to $\mathbb R^d$ given by an orthonormal choice in the eigenspace, as in the last paragraph of Step 9. The antisymmetric matrix $J=U\wedge U'$ is constant on each edge, and its outgoing values at a vertex add up to zero. So $J$ is a flow and vanishes on bridges. There $U$ moves on a line through the origin. I have found no use for it.

**Step 11. Zeros against length.** Let $G$ have $N$ free and no Dirichlet leaves, any vertex degrees, loops and signs on the edges. Let $f$ be an eigenfunction with $\sqrt\lambda=1$ that vanishes at no vertex, and let $m$ be the number of its zeros.

*Theorem.*
$$
 \Bigl|\frac{|G|}\pi-m\Bigr|\ \le\ \beta-1+\frac N2 . \tag{Z}
$$

*Proof.* At each end of an edge let $g$ be the outgoing value of $f'/f$. Since $f=A\sin(x+\varphi)$ on an edge of length $\ell$ with $m_e$ zeros,
$$
 \ell=\pi m_e+\arctan g+\arctan g' .
$$
So $|G|-\pi m$ is the sum of $S_v=\sum\arctan g$ over the vertices, where the values $g$ at $v$ add up to zero. At a vertex of degree one or two $S_v=0$. Let $v$ have degree $d\ge3$ and not all $g=0$. If at least two of the values are not positive, then the at most $d-2$ positive ones already give $S_v<(d-2)\pi/2$. If only $g_d$ is not positive, then $|g_d|$ is the sum of the others, so $g_1\le|g_d|$, these two arctangents together are at most zero, and the same bound follows. By symmetry $|S_v|<(d-2)\pi/2$. The sum of $(d-2)/2$ over the vertices of degree at least three is $\beta-1+N/2$. $\square$

So every zero counts for a half wave, up to $\beta-1$. For a single circle this is an equality. The upper half for $N=0$ was the bound of Step 7.

*Without bridges and leaves* each nodal domain has length at least $\pi$. For $u=|f|$ on a domain $\Omega$ almost every level set $\{u=t\}$ separates $\{u>t\}$ from the rest of $G$ and so has at least two points. The decreasing rearrangement $u^*$ on $[0,|\Omega|]$ has $4\int u^{*\prime2}\le\int u'^2=\int u^2$ and $u^*(|\Omega|)=0$, hence $|\Omega|\ge\pi$. This is the usual argument for doubly connected graphs, and Plümer's thesis has the corresponding bound for optimal partitions. If all edges are shorter than $\pi$, let $c_+$ and $c_-$ be the numbers of components of the graph on all vertices with only the edges without a zero of $f$, and with only those that have one. Then
$$
 c_+\ \le\ \frac{|G|}\pi\ \le\ E-c_- .
$$
The first inequality is what was just shown. The second is the first for the complements $x=\pi-\ell$ with a change of sign along every edge. The values of $f$ at the vertices still give an eigenfunction there, and an edge has a zero now exactly if it had none before.

For simple $\lambda_k$ and $m=k-1+\sigma$ with the nodal surplus $0\le\sigma\le\beta$ one obtains the lower half of (G) if $f$ has at least $k-1$ nodal domains or $\sigma\ge\beta-1$, and the upper half if $\sigma\le1$.

*Bands of a crystal.* Replace the signs by phases $e^{i\alpha_e}$ of modulus one. The values $\lambda_k(\alpha)$ over all phases form the $k$th band of the largest periodic graph with $G$ as its cell, the one with period lattice $\mathbb Z^\beta$. The proof of Step 10 does not change, since phases disappear on an interval and a circle of length $\ell$ with any phase still has at most $\kappa\ell/\pi+1$ eigenvalues of frequency at most $\kappa$. So if the cell can be drawn in one stroke, then the $k$th band in frequency lies in
$$
 \Bigl[\frac{(k-1)\pi}{|G|},\ \frac{(k-1+\beta)\pi}{|G|}\Bigr].
$$
For $\beta=1$ this is the free electron on a line, where the bands fill these intervals exactly. In $\beta$ dimensions at most $\beta$ of these windows overlap at a generic energy, so at most $\beta$ bands do. An example is the rectangular lattice, whose cell consists of $\beta$ loops at one vertex. Step 12 gives the same window for every cell with at most three cycles and no bridges. For larger cells Step 13 has a slightly wider one.

**Step 12. Three cycles, all $k$.** *Theorem.* Let $G$ have no leaves, no bridges and $\beta\le3$, with any phases on the edges. Then
$$
 k-1\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-1+\beta\qquad\text{for all }k\ge1 .
$$
So the $k$th band of every crystal with such a cell lies in the window above.

*Reductions.* Let $N$ be the number of modes of frequency at most one. The lower half says $|G|\ge\pi(N-1)$. Longer edges do not lower $N$, so generic lengths suffice. An edge longer than $\pi$ can be shortened by $\pi$ with a change of sign, and both sides drop by the same amount. So let all edges be shorter than $\pi$. Then $N$ is the number of negative eigenvalues of the vertex matrix. By complements the upper half follows from the lower half. If at most two vertices have odd degree use Step 10. Otherwise $\sum(d_v-2)=2\beta-2\le4$ gives $\beta=3$ and four vertices of degree three. There are no loops, since a loop at a vertex of degree three hangs on a bridge. So $G$ is $K_4$ or the ring with two opposite double edges, and $N\le4$.

*$N\le3$.* $N=1$ is clear. If $|G|<\pi$, one pin at a vertex leaves no mode, so $N\le1$. If $|G|<2\pi$, two pins leave no mode by the proof of Step 9, so $N\le2$. That proof holds for all phases, since phases only raise the lowest eigenvalue, and in the criterion (P) only the modulus of the off-diagonal entry appears.

*$N=4$.* The vertex matrix is negative definite, and $|G|\ge3\pi$ is claimed. Write $c=-\cot\ell$ for the edges, so that $\ell=\frac\pi2+\arctan c$. The claim is
$$
 \sum_{\text{six edges}}\arctan c\ \ge\ 0 . \tag{A}
$$
Let $D_v$ be the sum of $c$ over the edges at $v$. The principal minors of order one and two give $D_v>0$ and
$$
 D_vD_w>1+c_{vw}^2\quad\text{for a single edge},\qquad D_vD_w>\bigl(\sqrt{1+a^2}-\sqrt{1+a'^2}\bigr)^2\quad\text{for a double edge } a,a',
$$
whatever the phases are. This is all that is needed. I use that $\arctan$ is subadditive on $[0,\infty)$, and say that positive edges *cover* a negative one if their sum is at least its modulus.

*$K_4$.* No vertex has three negative edges, since $D_v>0$. If only 12 is negative, 13 and 14 cover it. If 12 and 34 are negative, each is covered by two disjoint pairs among the other four edges, so twice the sum of those four arctangents is at least twice the two needed. If 12 and 13 are negative, 14 covers their sum and 23 with 24 covers 12. If 12, 23 and 13 are negative, 14 covers 12, 24 covers 23 and 34 covers 13. Let 12, 23 and 34 be negative. Then $D_3<c_{13}$, so $D_1D_3>c_{13}^2$ gives $D_1>c_{13}$, that is, 14 covers 12. Moreover 13 covers 23 and 34, and 24 covers 12 and 23. So 14 covers 12, 13 covers 34 and 24 covers 23. Finally 12, 23, 34 and 41 cannot all be negative, since then $D_1,D_3<c_{13}$ and $D_1D_3<c_{13}^2$.

*Ring.* Let $a,a'$ join 1 and 2, let $b,b'$ join 3 and 4, and let $c=c_{23}$ and $d=c_{41}$. Put $S=a+a'$ and $T=b+b'$. The four sums are $S+c$, $S+d$, $T+c$ and $T+d$.

1. Let $S<0$. Then $c,d>|S|$. Since $(S+c)(T+c)>c^2$, we have $T>0$, so $\arctan b+\arctan b'>0$. If $a$ and $a'$ are both negative, $c$ covers one and $d$ the other. If $a\ge0>a'$, then $a$ and $c$ cover $a'$. The case $T<0$ is the same.
2. Let $S,T\ge0$. Then both double edges contribute at least zero. If $c+d\ge0$ we are done.
3. Let $S,T\ge0$ and $\tau=-(c+d)/2>0$. The geometric mean of $S+c$ and $S+d$ is at most $S-\tau$, so $\tau\le S-|\sqrt{1+a^2}-\sqrt{1+a'^2}|$. I claim $\arctan a+\arctan a'\ge\arctan\tau$. This is clear if $a,a'\ge0$. Otherwise let $a=\tan\alpha$ and $a'=-\tan\gamma$ with $0<\gamma\le\alpha<\frac\pi2$. Since $\sqrt{1+\tan^2\gamma}-\tan\gamma=\tan(\frac\pi4-\frac\gamma2)$,
$$
 \tau\le\tan x-\tan y=\tan(x-y)(1+\tan x\tan y)\le2\tan(x-y)\le\tan(\alpha-\gamma),\qquad x=\tfrac\pi4-\tfrac\gamma2,\ y=\tfrac\pi4-\tfrac\alpha2 .
$$
The same holds for $b,b'$. So the double edges contribute at least $2\arctan\tau$. If $c,d\le0$, then $\arctan|c|+\arctan|d|\le2\arctan\tau$ by concavity. If $c<0<d$, then $\arctan|c|-\arctan d\le\arctan(|c|-d)\le2\arctan\tau$. This proves (A). $\square$

The sum in (A) can be as small as one likes, so the lemma is sharp. For $K_4$ there is a second proof for all $k$. Pin one vertex. What remains is a ring with three Dirichlet arms, and by Proposition 3.2 of the cycle paper, with the reflection in its Section 7, it has at most $|G|/\pi$ modes of frequency at most one.

*Covers.* Let the phases be unitary $s\times s$ matrices, and count the modes divided by $s$. Then the proof of Step 10 still works. An interval carries no phase, and each gluing removes at most $s$ dimensions. So for a cell with an Euler trail the number of modes per cell up to frequency $\kappa$ lies between $\kappa|G|/\pi-\beta$ and $\kappa|G|/\pi+1$ for every finite cover, abelian or not. This setting is taken from [Berkolaiko, Borgnia and Faust](https://arxiv.org/pdf/2612.49153), 30 December 2026. For matrices on the vertices of a finite graph with generic data they show, in Theorem C, that a local extremum of a band over the phases, at a simple eigenvalue and under a condition on the zeros, bounds the counts for all unitary matrices. If that carries over to metric graphs, Step 12 would give the same window for all covers of these cells. I have read the introduction and the statements, not the proofs.

**Step 13. Two-edge cuts break the window.** *Pinning.* Glue $s$ copies of a graph $G$ at the same point $z$. Functions that vanish at $z$ show that the result has at least $s$ times the number of modes of $G$ pinned at $z$. So if (G) held for all graphs without bridges, then such a graph pinned at any point could have at most $|G|/\pi$ modes of frequency at most one. This is false.

*The ring.* Let two vertices be joined by edges of lengths $p$ and $p+\pi$, and give each a Dirichlet arm of length $\tau$, where
$$
 \cot p=-\tfrac1{\sqrt2},\qquad \cot\tau=\sqrt2 .
$$
On the two edges the off-diagonal terms cancel, and the diagonal terms are $\cot\tau+2\cot p=0$. So both vertex values are free at frequency one. With the mode that vanishes at both vertices on the longer edge there are three modes of frequency at most one. The length is $2(p+\tau)+\pi=3\pi-\arccos\frac79$. This is the ring of the cycle paper with saving $\arcsin\frac79$.

*Counterexample.* Close a chain of $r$ such rings, the arms joined in pairs. The graph has no bridges, $\beta=r+1$ and length $r(3\pi-\arccos\frac79)$. Functions that vanish at the midpoints of the joining edges give $3r$ modes of frequency at most one. The lower half of (G) would require $3r-1\le3r-r\arccos(\frac79)/\pi$, that is, $r\arccos\frac79\le\pi$. Since $\arccos\frac79=0.2163\,\pi$, this fails for $r\ge5$. So (G) is false for $\beta=6$ and every larger $\beta$. Direct counts at $r=5$ give 15 modes on a length of $13.918\,\pi$. Random searches up to $\beta=6$ had missed this. For $\beta=4$ and $5$ no violation is known.

*What holds in general.* Let $G$ have no leaves and no bridges. Then
$$
 k-1-\frac{\beta-1}4\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-1+\beta+\frac{\beta-1}4 .
$$

*Proof.* Resolve the vertices into cubic ones by short edges without creating a bridge, which is always possible by splitting off suitable pairs of edges. Then there are no loops. Cut an inner point of an edge. This leaves a connected graph $H$ with two Dirichlet leaves, $\beta-1$ cycles and no loops, and its eigenvalues interlace with those of $G$. Theorem 1.1 of the cycle paper gives a saving of at least $\frac\pi4(\beta-1)$ for $H$. So at frequency one, $|G|\le\pi(n+1+\frac54(\beta-1))$ for $n$ modes of $H$ below one, and $G$ has at least $n$. Corollary 7.1 there gives $|G|\ge\pi(n'-\frac{\beta-1}4)$ for $n'$ modes of $H$ up to one, and $G$ has at most $n'+1$. Signs on edges are removed by adding $\pi$ to lengths. $\square$

Let $C$ be the least factor of $\beta$ with $\sqrt{\lambda_k}|G|/\pi\le k-1+C\beta$ for these graphs. The chains, with complements, and this bound give
$$
 1.2163\ldots=\frac32-\frac1\pi\arcsin\frac79\ \le\ C\ \le\ \frac54 .
$$
Here the absence of bridges hardly helps. The reason is again the reflection at a contact. A ring with two contacts stores two modes on less than two half waves, and a cut of two edges is enough to isolate it.

*Conjecture.* If every cut of $G$ has at least three edges, then $G$ pinned at a vertex has at most $|G|/\pi$ modes of frequency at most one.

This would give (G) for these graphs, since a pin removes at most one mode, and it is stable under gluing at vertices.

*Proved cases, for all $k$.* Let $p$ be the pinned vertex. Then the claim holds if each component of $G$ cut open at $p$ is one of the following.

1. A tree. An eigenfunction that vanishes at no vertex has as many domains as its index, and by Step 11 each has length at least $\pi$.
2. A graph with one cycle that has at least three contacts. Here $E\ge\frac\pi2$ by Proposition 3.2 of the cycle paper.
3. Three paths between two vertices with three Dirichlet arms, at distinct interior points on at least two of the paths. Here $E\ge\pi$ by Lemma 5.1 there.

Indeed for a piece with $\beta_H$ cycles and only Dirichlet leaves, Corollary 7.1 of the cycle paper says $|H|\ge\pi(n-\frac{\beta_H}2)+E$ for $n$ modes up to one. This is $\pi n$ if $E=\frac\pi2\beta_H$. Changes of sign are removed by adding $\pi$ to lengths.

Case 2 contains $K_4$ and all wheels, with $p$ at the hub. In case 3 are $K_{3,3}$ and the triangular prism with any $p$. In $K_{3,3}$ each path has one arm. In the prism one path has two arms, one has one and one has none. So the conjecture is true for all cubic graphs without one- and two-edge cuts up to $\beta=4$, and (G) holds for them at every $k$. For $\beta=4$ this leaves the cubic graphs with two-edge cuts, a chain of three double edges, $K_4$ with a double edge inserted in one edge, and three parallel edges with a double edge inserted in two of them. By Proposition 4.2 of the cycle paper the savings add when two pieces are joined at two vertices, so larger examples can be built from these. Step 14 settles the first and the third. The first open case of the conjecture has $\beta=5$, where one needs $E\ge\frac{3\pi}2$ at rank three.

About 3300 local searches over cubic graphs of this kind, a little over half of them with a pinned vertex, did not exceed the bound. Up to five cycles they came within $0.003$ of it. From seven cycles on they stayed far below, so they say little there, and a random search had also missed the chains above. Two arms on different edges of such a graph gained $0.216$ in all, whatever the rank. This suggests $C=\frac32-\frac1\pi\arcsin\frac79$.

*Steps that do not work.* (a) Remove one edge of a cubic graph and give its length to the two strands through its ends, in the best of the three pairings. For an arbitrary symmetric form in place of the rest of the graph the number of modes can drop, with examples down to edge length about $0.2$. (b) Replace a triangle by a star of the same total length. For a given triangle form $D$ on its three vertices one looks for a star whose form lies below $D$, apart from one direction if the coefficient of its centre is negative. That would allow an induction down to $K_4$ and to three parallel edges. The search always found such a star except for triangles with sign $-1$ and length slightly above $\pi$. At length $\pi$ exactly one star fits for each triangle. It is a path with its middle at a vertex, and the excess length costs more than it gains. So surroundings that nearly balance such a triangle have to be treated in another way. A search over graphs with up to four such triangles found no violation. (c) For graphs with bridges one may guess that the extra cost is a half wave for each pair of free leaves and end blocks. This is false for one circle with two arms, again by $0.216\,\pi$. (d) Put $r_e=\sin\ell_e/(f_vf_w)$, with the sign of the edge. By the identity in Step 11, $|G|-\pi m=\sum_er_ew_e$ with $w_e>0$, and $\sigma$ is the number of negative directions of $\sum r_ex_e^2$ on the flows $x$. This form on cycles is the one of [arXiv 2507.22200](https://arxiv.org/pdf/2507.22200). A comparison edge by edge with a positive matrix of flows decided the sign of the sum in only 65 of 1561 random cases.

**Step 14. Chains of double edges.** Let $G$ be a closed chain of $r\ge2$ double edges, neighbours joined by single edges of any length, with any phases. So $\beta=r+1$, and $r=3$ is the chain of three double edges left open for $\beta=4$. Put $\gamma=\arccos\frac79$.

*Theorem.* For every $k\ge1$
$$
 k-1-\varepsilon_r\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-1+\beta+\varepsilon_r,\qquad \varepsilon_r=\max\Bigl(0,\ \frac{r\gamma}\pi-1\Bigr).
$$
So (G) holds for these graphs if $r\le4$. For $r\ge5$ the constant is sharp, by the chains of Step 13 with $k=3r$.

The idea is that a ring turns a wave by more than its length only if it also reflects, and that a wave cannot meet every ring in the best direction. Started in the worst direction for the strongest ring, it loses there twice what that ring could have gained.

*One ring.* Work at frequency one and let all edges of the rings be shorter than $\pi$, as in Step 12. A piece with two contacts has a transfer matrix $R(a)H(\rho)R(b)$ up to a phase, with rotations $R$ and $H(\rho)=\mathrm{diag}(e^{\rho/2},e^{-\rho/2})$. Let $\varphi=a+b$, lifted to the real line by following the piece up from frequency zero. For an edge $\varphi$ is the length and $\rho=0$. Define $u\in[0,\frac\pi2]$ by $\cosh\frac\rho2=1/\cos u$. Then $\cos u$ is the modulus of the transmission coefficient. I claim for a ring with edges $p,q$
$$
 \varphi-(p+q)\ \le\ -\Bigl(1-\frac{2\gamma}\pi\Bigr)u . \tag{R}
$$
Put $\sigma=\frac{p+q}2$, $c=\cot p+\cot q$ and $s=\bigl|\frac1{\sin p}+\frac{e^{i\alpha}}{\sin q}\bigr|$. Let $x_1\le x_2$ in $(0,\pi)$ have cotangents $c+s$ and $c-s$. Then $\varphi=x_1+x_2-\frac\pi2$ and $u=|\frac\pi2-(x_2-x_1)|$.

1. Let $x_2-x_1\ge\frac\pi2$. Then $\varphi-2\sigma+u=2(x_2-\frac\pi2-\sigma)$. Here $x_2$ is largest at the sign $+$, where $\tan(x_2-\frac\pi2)=\tan\frac p2+\tan\frac q2\le\tan\sigma$ if $\sigma<\frac\pi2$, and the claim is clear otherwise. So the left side is at most zero.
2. Let $x_2-x_1\le\frac\pi2$. Then $\varphi-2\sigma+u=2(x_1-\sigma)$, and (R) says $\frac2\gamma(x_1-\sigma)+\frac2\pi(x_2-x_1)\le1$. At the sign $-$ one has $\cot x_1=\cos\sigma/Y$ with $Y=\frac12(\sin\sigma+|\sin\frac{p-q}2|)\le\sin\sigma$ if $\cos\sigma<0$, and $x_1\le\sigma$ if $\cos\sigma\ge0$. Since $x_1$ falls with $s$, only $\cos\sigma<0$ matters. There $c<0$, or else $x_1<\frac\pi2<\sigma$. For $c<0$ the left side falls with $s$, because $(c-s)^2\ge(c+s)^2$ and $\gamma<\frac\pi2$. So take the sign $-$ and put $\sigma=\pi-v$, $m=|\sin\frac{p-q}2|/\sin v\in[0,1)$ and $y_\pm=\arctan\bigl(\frac{1\pm m}2\tan v\bigr)$. The left side is $\frac2\gamma(v-y_+)+\frac2\pi(y_+-y_-)$. It is convex in $m$, since $y_\pm$ are concave and $\frac2\gamma>\frac2\pi$. At $m=1$ it is $\frac{2v}\pi<1$. At $m=0$ it is $\frac2\gamma(v-\arctan\frac{\tan v}2)\le1$, with equality at $\tan v=\sqrt2$. $\square$

*The chain.* Cut the chain at a join. A wave that enters a piece with argument $x$ leaves it with argument $F_i(x)$, lifted to the real line, where $F_i$ is increasing and $F_i(x+\pi)=F_i(x)+\pi$. Its displacement $F_i(x)-x$ takes exactly the values in $[\varphi_i-u_i,\varphi_i+u_i]$. Let $F$ be the composition and $N$ the number of modes of frequency at most one. Elimination of the contacts one after the other counts the modes of the cut chain, with the terms $\cot x$ and $-\cot x$ at its ends, as the least integer above $(F(x)-x)/\pi$. Closing the chain is a restriction, so $F(x)-x\ge\pi(N-1)$ for every $x$. Now cut before the piece with the largest $u_i$ and choose $x$ with its least displacement. The others give at most $\varphi_i+u_i$. Hence
$$
 \pi(N-1)-\sum_i\varphi_i\ \le\ \sum_iu_i-2\max_iu_i\ \le\ \Bigl(1-\frac2r\Bigr)\sum_iu_i . \tag{P$_r$}
$$
This argument is Codex's. It replaces a longer one with polygons in the hyperbolic plane. Together with (R) it gives $\pi(N-1)-|G|\le\sum(\frac{2\gamma}\pi-\frac2r)u_i$. For $r\le4$ the bracket is negative, since $\gamma<\frac\pi4$. For $r\ge5$ it is positive, and $u_i\le\frac\pi2$ gives $r\gamma-\pi$. This is the lower half of the theorem. The upper half follows by complements. $\square$

*Five cycles.* Let two rings and one piece $H$ with $\varphi_H\le|H|$ form a chain, and let $x,y,z$ be the reflection angles, $z$ that of $H$. By (R) and (P$_r$) the excess $\pi(N-1)-|G|$ is at most $\frac{2\gamma}\pi(x+y)+z-2\max(x,y,z)\le(\frac{4\gamma}\pi-1)\max(x,y,z)\le0$. Two pieces $H$, $H'$ of this kind also work, since then $\sum u_i\le2\max u_i$. With Step 16 this covers two copies of $K_4$ without an edge, joined by two single edges. It does not cover all graphs with five cycles.

*Remarks.* The proof uses only (R). So every closed chain of pieces with two contacts that satisfy (R), with $p+q$ replaced by the length of the piece, obeys the same bound. Equality in (R) needs full reflection, $u=\frac\pi2$, at equal edges up to a half wave. The ring then stores its modes and passes nothing on.

*A parallel edge.* Let $H$ arise from a piece $Q$ with two contacts by an edge of length $c<\pi$ between them, with either sign. Then $\varphi_H\le\varphi_Q+c$.

*Proof.* Let $M$ be the symmetric matrix of $Q$ at its contacts, with diagonal $\cot\ell$ for an edge. By the definition of the lift $\varphi_Q+\frac\pi2=\arg\det(M+i)$. The edge adds $-\tau P+\tau^{-1}(1-P)$ with $\tau=\tan\frac c2$ and the projection $P$ on $(1,\pm1)/\sqrt2=e$. The second part is positive and only lowers the argument. The first raises it by $\arg(1-\tau z)$ with $z=\langle e,(M+i)^{-1}e\rangle$. This $z$ is an average of points $1/(x+i)$ with real $x$, so $|z+\frac i2|\le\frac12$. Hence $1-\tau z$ lies in the disc of radius $\frac\tau2$ about $1+\frac{i\tau}2$, which touches the real axis at $1$, and its argument is at most $2\arctan\frac\tau2\le c$. $\square$

*Four cycles.* Of the two other cubic graphs with two-edge cuts, take three parallel edges with a double edge inserted in two of them. It is a closed chain of one ring and one piece $H$, and $H$ is a ring, with single edges on both sides, beside a parallel edge. By (R) and the last statement $\varphi_H\le|H|$. For $r=2$ (P$_r$) says $A\le0$. So (G) holds for this graph, with any signs and any phase around the chain. The last one is $K_4$ with a double edge inserted in one edge. There $H$ is $K_4$ without an edge, and again $\varphi_H\le|H|$ would be enough. This held in about 110,000 random cases in 40-digit arithmetic, but it is not proved. Step 12, applied to $K_4$, gives only $\varphi_H-|H|\le u_H$, and $(1-\frac{2\gamma}\pi)u_H$ would do. Lemma 5.1 of the cycle paper settles the larger $u_H$. With a Dirichlet arm at each contact $H$ has two arms on two of three paths, so the saving is at least $\pi-\gamma$, and $n$ modes up to one need the length $\pi n-\gamma$. Let the arms meet the direction that $H$ turns furthest, by $\varphi_H+u_H$. This gives $\varphi_H-|H|\le\gamma-u_H$, which is enough for $u_H\ge\gamma/(2-\frac{2\gamma}\pi)=0.434$. What is left is weak reflection, $u_H<0.434$. An edge between two inner points of $H$ can raise the argument by up to $\pi$, so the proof above does not apply. Step 16 proves $\varphi_H\le|H|$ in another way.

**Step 15. Zeros averaged over an extremal eigenspace.** The constant $\gamma=\arccos\frac79$ also comes out of the count of zeros, one vertex at a time. This is a second way towards the best window for graphs without leaves, without phases and without a computer. It is not complete.

*The shortest graph.* Let $G$ be cubic without leaves, with fixed shape and $N$ the number of modes of frequency at most one. An edge length can be changed by $\pi$ with a change of sign, which changes $N$ by one. This also holds at length zero. So $|G|-\pi(N-1)$ is a function on a torus, lower semicontinuous, and has a minimum. At the minimum no change of the lengths with smaller total keeps all modes at one from rising. The derivative of an eigenvalue at frequency one with respect to an edge length is $-(f'^2+f^2)$ on that edge, for normalized $f$. By separation there is a map $U$ from $G$ to some $\mathbb R^d$, whose components are eigenfunctions at frequency one, with
$$
 |U'|^2+|U|^2=1\quad\text{on every edge.}
$$
For lengths without signs this is [Cao, Theorem 1.1](https://arxiv.org/pdf/2508.16331). At a vertex the three outgoing derivatives have equal length and sum zero. So they vanish or make angles of $120^\circ$.

*The average.* Assume that $U$ vanishes at no vertex. Let $a$ be a random Gaussian vector and $f=\langle a,U\rangle$. By the remark on multiple eigenvalues in Step 10 $f$ has $m\ge N-1$ zeros, and by Step 11
$$
 |G|=\pi m+\sum_v\sum_{k=1}^3\arctan\frac{\langle a,U_k'(v)\rangle}{\langle a,U(v)\rangle}.
$$
Put $T=|U'|/|U|$ at $v$ and let $x_k$ be the cosine of the angle between $U_k'$ and $U$. The quotient is $T(x_k+\sqrt{1-x_k^2}\,t)$ with a Cauchy variable $t$. Since $\mathbb E\arctan(x+yt)=\arctan\frac x{1+|y|}$, the average gives
$$
 |G|\ \ge\ \pi(N-1)+\sum_vs_v,\qquad
 s_v=\sum_{k=1}^3\arctan\frac{Tx_k}{1+T\sqrt{1-x_k^2}} .
$$
Here $x_k=\rho\cos(\theta+\frac{2\pi k}3)$ with $\rho\le1$. The smallest value for given $T$ is at $x=(-1,\frac12,\frac12)$,
$$
 s(T)=2\arctan\frac T{2+\sqrt3\,T}-\arctan T .
$$
Codex proved this minimum. The function $x\mapsto\arctan\frac{Tx}{1+T\sqrt{1-x^2}}$ is odd and strictly convex on $[0,1]$. With one positive cosine the sum is not negative. With one negative cosine $-a$ Jensen's inequality puts both others at $\frac a2$, and the value falls with $a\le1$, see [the report](graph-window-referee.md). The function $s$ decreases, from $0$ to $-\frac\pi6$.

*The rings are exact.* For the closed chains of Step 13 one finds $T=\sqrt2$ and $x=(-1,\frac12,\frac12)$ at every vertex, and $s(\sqrt2)=-\frac\gamma2$. With $2r$ vertices this is the whole deficit $r\gamma$. In the chains every eigenfunction of 4000 random ones had exactly $3r$ zeros, and $|G|=3r\pi-r\gamma$.

*Consequence.* A cubic graph has $2(\beta-1)$ vertices. If $|U|^2\ge\frac13$ at all vertices of the shortest graph, that is $T\le\sqrt2$, then
$$
 \frac{\sqrt{\lambda_k}\,|G|}\pi\ \ge\ k-1-\frac\gamma\pi(\beta-1)
$$
for this shape. With $U\ne0$ at the vertices as the only condition, the same argument gives only $\frac13$ in place of $\frac\gamma\pi=0.2163$, which is weaker than the $\frac14$ of Step 13. If the restriction could be removed, the constant of Step 13 would be $C=\frac32-\frac1\pi\arcsin\frac79$ exactly.

*What is missing.* A vertex with $|U|^2<\frac13$ is nearly a zero of every eigenfunction. There $m$ should exceed $N-1$. In the extreme case, a bipartite graph with all edges of length $\pi$, $U$ vanishes at all vertices, and $|G|=\pi(N-1)$ although $\sum s_v$ tends to $-\frac\pi3(\beta-1)$. So the extra zeros make up for the whole loss there. Near such a vertex the large part of the form $\sum r_ex_e^2$ of Step 13 (d) has one sign, and the sign changes with that of $f(v)$. This may give the extra zeros. A second relation is free. The function $|U|^2-\frac12$ is an eigenfunction at frequency two, since $(|U|^2)''=2-4|U|^2$ and its outgoing derivatives add up to zero, see Cao, Proposition 4.1.

**Step 16. The last graph with four cycles.** Let $H$ be $K_4$ without the edge $pq$, with contacts $p,q$ and the two other vertices $r,s$. Its edges have any lengths and any signs.

*Lemma.* $\varphi_H\le|H|$.

*Consequence.* (G) holds for every graph without leaves and bridges that has at most four cycles, for every $k$ and any signs on the edges. Indeed $K_4$ with a double edge inserted in one edge is a closed chain of $H$ and one ring, and (P$_2$) says $A\le0$. Step 13 settles the two cubic shapes without two-edge cuts and Step 14 two others. There are exactly five bridgeless cubic shapes without loops on six vertices. Vertices of higher degree are limits of cubic ones, and $\beta\le3$ is Step 12.

A wave that crosses $H$ meets two rings in series, connected by the edge $rs$. The lemma says that this piece never turns a wave by more than its length. It is proved by hand when $H$ is close to a single point, and by interval arithmetic elsewhere.

*Set-up.* A change of an edge by $\pi$ together with its sign changes $\varphi_H$ and $|H|$ by $\pi$. So $D=\varphi_H-|H|$ is a function on a torus, and after changes of sign at the vertices only the signs of the two triangles matter. The point $O$ where both triangles have sign $+$ and all lengths are zero is one point of this torus. There $H$ is a single point and $D=0$. Near $O$ write the lengths as $\delta_e$. They may have either sign, since $\delta_e<0$ with sign $+$ stands for the length $\pi-|\delta_e|$ with sign $-$.

*Away from $O$.* $\varphi_H$ does not decrease when an edge grows. So on a box of lengths with lowest corner $\ell^-$ and highest corner $\ell^+$ one has $D\le\varphi_H(\ell^+)-|\ell^-|$. Bisection with this bound in ball arithmetic shows $D<0$ on the torus outside $\max|\delta_e|\le\pi/2^{12}$. It takes 2,080,206 boxes and a few seconds, in `last_piece` of the check script.

*Near $O$.* Put $\rho_e=2\tan\frac{\delta_e}2$ and $m=\max|\rho_e|$. I show $D\le-0.04\,m$ for $0<m\le10^{-3}$, which covers the box left out. The form of an edge from $v$ to $w$ is
$$
 \frac{(f_v-f_w)^2}{\rho}-\frac\rho4(f_v+f_w)^2,\qquad \frac{(f_v-f_w)^2}\rho=\mathop{\rm stat}_x\bigl(2x(f_v-f_w)-\rho x^2\bigr).
$$
With the currents $x_e$ as additional variables there are no poles at $\rho=0$. Let $\mathcal A$ be the symmetric matrix of
$$
 i(f_p^2+f_q^2)-\sum_e\frac{\rho_e}4(f_v+f_w)^2+2\sum_ex_e(f_v-f_w)-\sum_e\rho_ex_e^2 .
$$
Its imaginary part is nonnegative. Let $\operatorname{Arg}$ of a matrix be the sum of the arguments of its eigenvalues in $[0,\pi]$. Each current adds $\pi$ for $\rho_e>0$ and $0$ for $\rho_e<0$, and the second case is made up by the shift of the length. So $\varphi_H-|H|=\operatorname{Arg}\mathcal A-\frac{11}2\pi-\sum\delta_e$.

Let $a,b,c,d,e$ be the values of $\rho$ on $pr,ps,rq,sq,rs$. Put $f_p=c_0+h$, $f_q=c_0-h$, $f_r=c_0+v_r$, $f_s=c_0+v_s$. Let $z_v$ be the current that leaves $v$, $\zeta=z_p-z_q$, and
$$
 x_{pr}=\tfrac{z_p}2+\xi,\quad x_{ps}=\tfrac{z_p}2-\xi,\quad x_{rq}=-\tfrac{z_q}2+\eta,\quad x_{sq}=-\tfrac{z_q}2-\eta,\quad x_{rs}=\tfrac{z_r-z_s}2+\xi-\eta .
$$
At $\rho=0$ the form is $2i(c_0^2+h^2)+2(h\zeta+z_rv_r+z_sv_s)$. It is regular in the seven variables other than the circulations $\xi,\eta$, and its inverse $N_0^{-1}$ has norm $1+\sqrt2$. The part of the form in $\rho$ changes it by at most $8m$, and couples it to $(\xi,\eta)$ with norm at most $\sqrt2\,m$. On $(\xi,\eta)$ alone it is $-C$ with
$$
 C=\begin{pmatrix}a+b+e&-e\\-e&c+d+e\end{pmatrix}.
$$
Let $S$ be the sum of all $\rho_e$, $R_0=\frac14(a+b+c+d)$ and $l=\frac12(a-b,\,c-d)$. Two expansions are needed.

1. The seven variables contribute $\frac{7\pi}2+\frac S2+\frac{R_0}2$ with an error below $0.0172\,m$. The terms of second order cancel. In them $N_0^{-1}$ enters once by its real part, which joins potentials to currents, and once by its imaginary part, which is diagonal, while the perturbation joins neither. With $q=8(1+\sqrt2)m$ the rest is at most $\frac{7q^3}{3(1-q)}$.
2. Elimination leaves $-C+\frac i2ll^T+E$ on $(\xi,\eta)$ with $\|E\|\le96m^3\le0.1\,m^2$, and a nonnegative imaginary part. Write this as $-(G-iK)$ with real $G$ and $K\ge0$, and let $\alpha=\operatorname{Arg}(G+iK)\in[0,2\pi]$. The two variables contribute $2\pi-\alpha$.

Since $|\sum\delta_e-S|\le\frac5{12}m^3$, this gives
$$
 -D\ \ge\ \tfrac12(S-R_0)+\alpha-0.0173\,m .
$$
*The random current.* A unit current from $p$ to $q$ has $x_{pr}=\frac12+\xi$, $x_{ps}=\frac12-\xi$, $x_{rq}=\frac12+\eta$, $x_{sq}=\frac12-\eta$ and $x_{rs}=\xi-\eta$. Take $(\xi,\eta)$ equal to $\pm(1,1)$ with probability $\frac14$ each, $\pm(1,-1)$ with probability $\frac18$ each and $0$ otherwise. Then $\mathbb Ex_e^2=1$ on every edge. This is why the resistance between $p$ and $q$ is at most the whole length, also for negative $\rho_e$, as long as $C$ is positive. In formulas
$$
 S-R_0=\operatorname{tr}(C\Sigma),\qquad \Sigma=\begin{pmatrix}\frac34&\frac14\\\frac14&\frac34\end{pmatrix},\qquad \tfrac12\le\Sigma\le1 .
$$
*Three cases.* Let $\kappa=0.1\,m^2$, so $\|G-C\|\le\kappa$ and $K\ge\frac12ll^T-\kappa$.

- $G$ is not nonnegative. Then $\alpha\ge\frac\pi2$. For $\det G\le0$ the real part $\det G-\det K$ of $\det(G+iK)$ is not positive. For negative $G$ both eigenvalues have negative real part. Since $|S-R_0|\le6m$, $-D\ge\frac\pi2-4m>0$.
- $G\ge0$ and $\operatorname{tr}C\ge\frac m4$. Then $C+\kappa\ge0$, so $\operatorname{tr}(C\Sigma)\ge\frac12\operatorname{tr}C-\frac\kappa2$ and $-D\ge\frac m{16}-\frac\kappa4-0.0173\,m>0.04\,m$.
- $G\ge0$ and $\operatorname{tr}C<\frac m4$. Then $|e|\le0.126\,m$, and $|a+b|$ and $|c+d|$ are at most $0.377\,m$. So one of $a,b,c,d$ has modulus $m$, and $|l|\ge0.81\,m$. In the direction $n$ of $l$ one has $\langle n,Kn\rangle\ge0.228\,m^2$, while $\|G\|\le0.251\,m$. For $G\ge0$ the number $\alpha$ increases with $K$ and decreases with $G$, and $K\ge kk^T$ with $k=Kn/\langle n,Kn\rangle^{1/2}$. So $\alpha\ge\arctan\frac{0.228m^2}{0.251m}\ge0.9\,m$, and $-D\ge0.9\,m-\frac\kappa4-0.0173\,m$. $\square$

In the third case all circulations are nearly free, because lengths of opposite sign cancel, and the currents excited from outside through $l$ take over. That is why the margin stays proportional to $m$.

*What is open.* The first open value is $\beta=5$. In local searches $H$ also satisfied (R) with $|H|$ in place of $p+q$, with equality where $H$ degenerates to the ring of Step 14. If this is true, then up to four pieces, each a ring or a copy of $H$, can be closed to a chain that satisfies (G). The corner argument applies to $\varphi+cu$ for $0\le c\le1$ as well, since $\varphi$ and $\varphi+u$ both grow with the lengths. What is missing is the estimate near $O$ and, for the constant in (R), near the ring. A local search that stays away from $O$ finds equality in (R) for $H$ only as follows. The triangle at one contact shrinks to a point, with each of its edges of length near $0$ or near $\pi$, and the other two edges are the ring with $\cos p=-\frac1{\sqrt3}$. If $m$ is the largest distance of the three edges from $0$ or $\pi$, the two sides of (R) differ there by at least about $0.7\,m$ in the search, for $m$ from $0.2$ down to $0.01$. So the loss is linear and not small, and a proof by hand near this ring, as near $O$, followed by the corner bisection looks possible.

**Relation to earlier work.** [BKKM, Theorem 4.9 and Remark 4.10(b), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24) have $3\beta/2$ in units of $\pi$ and write that informal scaling arguments suggest the factor $1$ for large $\beta$. In (F) the factor is $1$. The first lassos pay for the change, $3/2$ per mode in place of $1$. At fixed $k$ and large $\beta$ Step 5 proves what the remark expects, for all graphs and as long as $k=o(\beta)$. It does not conflict with the value $5/4$ of the cycle paper, which allows $k$ to grow with $\beta$. Ariturk, Lemma 1.5 and Theorem 1.2, has the coefficient $2\beta$ in units of $\pi$ and expects an improvement. He proves the factor one for $k=2$ in the cases quoted in Steps 8 and 9. I found no other bound of this kind for small $k$ in six searches on 1 January 2027. I read Ariturk's introduction and Sections 3 and 4 in part, the first pages of Serio, the two pages of BKKM and otherwise search excerpts. Priority is not established.

*What is known about (G).* Without leaves the two bounds of [BKKM, Theorems 4.7 and 4.9, pp. 22–24](https://arxiv.org/pdf/1702.05264#page=22) read
$$
 k-\frac\beta2\ \le\ \frac{\sqrt{\lambda_k}\,|G|}\pi\ \le\ k-2+\frac{3\beta}2 ,
$$
the lower one for $k\ge\beta$, with bridges allowed and the circle excluded. At $\beta=2$ this is (G). So (G) is new at most from $\beta=3$ on, where it is better by $\frac12$ on each side, and by $\frac\beta2-1$ for general $\beta$ where it holds. It also holds for the circle, with a change of sign or without. The general bound of Step 13 equals theirs at $\beta=3$ and is better by $\frac{\beta-3}4$ on each side beyond. In their Remark 4.10(b) the factor $1$ for large $\beta$ is an informal expectation and concerns all graphs. The chains of Step 13 show that it cannot hold uniformly in $k$, even without bridges.

**Use for the ratio paper.** Consider a large number of pieces on one common vertex at the end of the Dirichlet arm, with $\sin^2$ of the ground phase equal to $w$ there. To first order an extra length counts with weight $1$ in the arm and $w$ in a piece. Pieces with $\beta$ cycles and $n$ modes in total leave $2(k-1-n)$ for the arm, and by (F) their length is at most $N+2\beta+3n$ for $n\le\beta$. The sum $-2n+3wn$ increases with $n$ for $w>2/3$. So lassos alone are best for $w>2/3$ whatever the shape of the other blocks, and $w=2/3$ is the crossover $T/a\to C_*=1+\sqrt2\arctan\sqrt2$ of Proposition 3.5 in the growth paper. This is a heuristic for the limit. It leaves out pieces attached along the arm.

**Small indices are different.** With $N=0$, $\beta=2$ hang a theta graph on the Dirichlet arm, by two short equal edges to the ends of its two parallel edges. Against the best member of the family of Proposition 3.5, with $j=0,1,2$:

| $k$ | $T/a$ | theta graph, local search | best of the family | quotient |
|---|---|---|---|---|
| 3 | 1.0 | 60.685 | 53.941 | 1.125 |
| 4 | 1.2 | 102.761 | 91.879 | 1.118 |
| 6 | 1.6 | 210.053 | 201.189 | 1.044 |
| 8 | 2.0 | 348.437 | 343.315 | 1.015 |
| 9 | 2.2 | 429.384 | 431.093 | 0.996 |

At $k=3$ the lengths in quarter waves at $\lambda_3$ are $3.545$ for the arm, $0.668$ twice and $2$ twice. The theta graph uses the free end of the arm once, so the gain does not grow with the number of cycles. Thus the family is not optimal for every $k$, and a statement about all graphs at small $k$ has to include cycles with several contacts.

**Checks.** `python/check_cycle_cases.py` compares both bounds with direct counts on random graphs with up to three Dirichlet leaves, tests the charges of Step 2 on a million pairs, the bound by zeros of Step 7 on 2834 eigenfunctions, the criterion (P) on random complements and the bound $4\pi$ of Step 9 by direct counts, the two-sided bound of Step 10 on 4000 random graphs and the conjecture (G) on 300 cubic graphs, the bounds of Step 11 on eigenfunctions of cubic graphs, Step 12 on a million graphs with phases, counts the modes of the chains of Step 13 and of pinned wheels, $K_{3,3}$ and prisms, tests (R), the parallel edge and the theorem of Step 14 for up to seven rings and (P$_r$) on 12,500 chains of mixed pieces, lists the five cubic graphs on six vertices without loops and bridges, the vertex mean of Step 15 on a grid and the zeros on the chains, proves $D<0$ away from $O$ in Step 16 in ball arithmetic and tests the estimate near $O$, the inequality at one vertex and the phases of Step 5 on random graphs at $k=1$, and counts the modes of the extremal family. Lean checks the charge of a difficult terminal and the final budget of Step 2 the inequality at one vertex of Step 5, for Step 9 the identity behind (P) and the inequality in item 4, for Step 11 the balance at a vertex of degree three, and for Step 12 the whole inequality (A) from the minors, for $K_4$ and the ring, and for Step 14 the largest gain of one ring and the final budgets for a chain and for five cycles, and for Step 16 that the least energy of a unit current is at most the sum of the resistances, in `TreeLeaves.lean`. In separate searches I maximized the length at a fixed count over all trivalent shapes with $\beta\le3$, $N=0$ and $\beta\le2$, $N\le1$, over about 6000 random shapes with up to six cycles, and over about 9000 random shapes without loops with rank up to five and up to five Dirichlet leaves. Every maximum agreed with (F) or stayed below it, up to the tolerance $10^{-4}$ in the frequency. At rank three with $k=2$ the searches reached (F) for one, two and three Dirichlet leaves, so the open case is sharp if true. These are local searches and prove nothing.
