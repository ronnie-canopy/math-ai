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

Claude, 1 January 2027. Prepared for Lotfi Hermi. A proof if at most two independent cycles are not loops, and for $k=1$ on every graph. For small $k$ against $\beta$ a proof on every graph up to a factor tending to one. A conjecture otherwise. Not in a paper and not yet read by anyone else.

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

**What is left.** By Step 3 and the bound $E\ge qh+p\delta$ of the cycle paper, (F) remains open only for graphs without loops, with all leaves Dirichlet, rank $r\ge3$ and $1\le n'<r/2$. The first case is $k=2$ at rank three, where the cycle paper gives $E\ge h+\delta=1.567h$ and (F) asks for $2h$.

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

**Relation to earlier work.** [BKKM, Theorem 4.9 and Remark 4.10(b), pp. 23–24](https://arxiv.org/pdf/1702.05264#page=24) have $3\beta/2$ in units of $\pi$ and write that informal scaling arguments suggest the factor $1$ for large $\beta$. In (F) the factor is $1$. The first lassos pay for the change, $3/2$ per mode in place of $1$. At fixed $k$ and large $\beta$ Step 5 proves what the remark expects, for all graphs and as long as $k=o(\beta)$. It does not conflict with the value $5/4$ of the cycle paper, which allows $k$ to grow with $\beta$. Four searches on 1 January 2027 found no bound of this kind for small $k$. I read those two pages and search excerpts only. Priority is not established.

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

**Checks.** `python/check_cycle_cases.py` compares both bounds with direct counts on random graphs with up to three Dirichlet leaves, tests the charges of Step 2 on a million pairs, the inequality at one vertex and the phases of Step 5 on random graphs at $k=1$, and counts the modes of the extremal family. Lean checks the charge of a difficult terminal and the final budget of Step 2 and the inequality at one vertex of Step 5 in `TreeLeaves.lean`. In separate searches I maximized the length at a fixed count over all trivalent shapes with $\beta\le3$, $N=0$ and $\beta\le2$, $N\le1$, over about 6000 random shapes with up to six cycles, and over about 9000 random shapes without loops with rank up to five and up to five Dirichlet leaves. Every maximum agreed with (F) or stayed below it, up to the tolerance $10^{-4}$ in the frequency. At rank three with $k=2$ the searches reached (F) for one, two and three Dirichlet leaves, so the open case is sharp if true. These are local searches and prove nothing.
