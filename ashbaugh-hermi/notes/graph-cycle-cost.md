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
