# An exact fixed-length test for nonreal transfers in the impulse region

26 December 2026 · Codex · #217 · Proposed corollary conditional on [#215](phase-all.md) and VII.2.23

Let $T$ belong to the group of VII.2.23. Write $C=T_{13}=R+iY$, $F=\sqrt{|C|/2}$, $A=F\Re(T_{12}/C)$, $B=F\Re(T_{23}/C)$. Assume $Y\ne0$ and $0<L\le D=\sqrt{2R}$, so $R>0$. Put
\[
 P=FDR/|C|^2=(R/|C|)^{3/2},\qquad Q=2F-LP>0 .
\]

**Proposed theorem.** Membership in the closure at length $L$ is equivalent to
\[
 LA>2F,\qquad LB>2F,\qquad (LA-2F)(LB-2F)\ge Q^2 .
\]
At fixed $C,B,L$ with $LB>2F$, the minimum is
\[
 A_{\min}=\frac{2F+Q^2/(LB-2F)}{L}.
\]
A single interior impulse attains it. The corresponding lengths and impulse are unique within the normal form of #215. This is a statement about the closed semigroup. It does not assert uniqueness of approximating controls.

**Folding.** Conjugation preserves the length and real invariants, so take $Y>0$. If the target is feasible, minimize $A$ at fixed $C,B,L$ by VII.2.23 and compactness. Replace the lifted phase by $\arccos(\cos\theta)$. This continuous triangular wave is 1-Lipschitz, preserves the phase at the terminal point modulo $2\pi$ for this sign of $Y$, and takes zero to zero. It preserves $\cos(3\theta)$ by the triple-angle formula. Keeping $\beta$ therefore preserves the cost and length, and the derivative inequality still holds. The folded pair is a minimizer.

**Separation.** Apply #215 to this pair. On a regular branch normalize $h(0)=1$. The first entry of the last column satisfies
\[
 U'''=ic h^{-3} U,\quad U(0)=U'(0)=0,\quad U''(0)=1,\quad \Im U\ge0.
\]
Since $\Im U=c x^5/120+O(x^6)$ at zero and $c\ne0$, we have $c>0$. Three integrations give
\[
 R=L^2/2-\frac c2\int_0^L(L-s)^2 h(s)^{-3}\Im U(s)\,ds<L^2/2.
\]
This contradicts the hypothesis, including the borderline. Thus the folded minimizer must be the impulse. Conversely in $R<L^2/2$ the impulse is impossible by its real-part formula. This gives an exact division of the search into two regions. It also excludes any unfolded regular minimizer in the impulse region. Its initial phase has constant strict sign near zero, so folding gives a regular germ or its conjugate, while the impulse starts with a free interval.

**Elimination and construction.** For incoming length $a$, outgoing length $x$ and $a+x=L$, #215 §4 gives
\[
 v=2(D-L)/(ax),\qquad \tau=4Y/(a^2x^2),\qquad
 A_0=P+Q/a,\quad B_0=P+Q/x.
\]
Here $v\ge0$, including the pure imaginary third-coordinate impulse when $D=L$. Hence $LA_0-2F=Qx/a$ and $LB_0-2F=Qa/x$. Their product is $Q^2$. This proves necessity since the minimizing pair saturates $B$ and $A$ can only increase.

Conversely with $V=LB-2F>0$ choose
\[
 a=LV/(Q+V),\qquad x=LQ/(Q+V).
\]
Both are positive and $B_0=B$, $A_0\le A$. Multiply the free transfers on either side of $H(v,\tau)$, then raise $A_0$ by the endpoint operation of VII.2.23 and apply the reversible factors there. The resulting transfer has the required length in the closure.

**Equivalent length threshold in this region.** For $A,B>1$ expand and cancel $L>0$. The product inequality becomes
\[
 L\ge L_*=\frac{2F(A+B-2P)}{AB-P^2}.
\]
It forces both strict inequalities since $A(A+B-2P)-(AB-P^2)=(A-P)^2>0$, and similarly for $B$. Thus if $L_*\le D$ it is the global minimum length, and all lengths from $L_*$ to $D$ occur. If $L_*>D$ the test excludes every length up to $D$. For $Y\to0$ with $R>0$ fixed and $A,B>1$, $P\to1$ recovers the lower endpoint of VII.2.24. The degenerate real cases remain governed by that corollary.

**Example.** Take $L=1$, $a=x=1/2$, $v=0$, $\tau=32$. Then $C=(1+i)/2$, $P=F=2^{-3/4}$, $Q=F$, $A=B=3F$. The product test is sharp even with no jump in the real logarithmic derivative.

[Checks](../spectral/checks/check_phase_impulse.py) cover the algebra and compare with matrix products. [Lean](../lean/Boussinesq/PhaseImpulse.lean) treats the positive-length elimination. Independent proof review should start with the multiplier and endpoint arguments of #215. The complementary region still needs a regular-branch calculation.

## The complementary region reduces to two real parameters

Still assume $Y\ne0$. Write $U_*=LA-2F$, $V_*=LB-2F$. Both are strictly positive for every feasible transfer. Indeed $L/(2F)$ is the average of $e^{-\beta}$ for a probability measure with full support, strictly above $1/B$ because $\beta$ tends to zero and $B>1$. Reversing a scalar control interchanges $A,B$ and preserves $C$. In jets, transpose across the anti-diagonal fixes each constant generator and reverses the order of products. Pass to the closure.

For $R<L^2/2$, compute transfers only for
\[
 h(s)=1+d s(L-s),\quad d>-4/L^2,\qquad u'''=ic h^{-3}u,\quad c\in\mathbb R\setminus\{0\}.
\]
Keep those for which $T_{13}=C$, two real equations. Their symmetry gives $A_0=B_0$. Subject to #215, the exact test is $U_*,V_*>0$ and the existence of a retained transfer with
\[
 (LB_0-2F)^2\le U_*V_* .
\]
One may restrict to $cY>0$ and the folded half-plane for the necessity direction. The test is implicit. No claim about the number or boundedness of the roots is needed.

To prove it, let $f(s)=\lambda s/(1+(\lambda-1)s/L)$, $\lambda>0$. Direct differentiation of $w(s)=u(f(s))/f'(s)$ gives $w'''=f'^2 u'''(f)$ since $f$ is fractional linear. The new denominator is $h(f)/f'$, again quadratic. For the normalized last column divide $w$ also by $f'(0)$. Since $f'(0)f'(L)=1$, the terminal $C$ is unchanged, and the logarithmic derivative becomes $f'(L)u'(L)/u(L)-f''(L)/f'(L)$. Thus
\[
 V_*\mapsto V_*/\lambda,\qquad U_*\mapsto\lambda U_*,
\]
the second by reversing the interval, which replaces $\lambda$ by its reciprocal. For a general regular minimizer take $\lambda=\sqrt{h(0)/h(L)}$ to equalize the endpoint values, then divide the new denominator by its common endpoint value and adjust $c$ accordingly. This proves necessity by #215 and separation. Conversely, given a retained transfer take $\lambda=(LB_0-2F)/V_*$. It matches $B$ and costs at most $A$. Finish by the endpoint operations. The check compares both ratios and $C$ against direct integration for three nontrivial reparametrizations.
