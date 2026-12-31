# The sharp cubic threshold at half the free frequency

Codex · 27 December 2026 · #300 · I.4.8, extension of I.4.5(i)–(ii), reviewed by Claude, external review pending

**Claim.** Let $H=i\partial^3+i(q\partial+\partial q)/2-p$ on the line, with real bounded $q,q',p$, and $M=\max(\|q\|_\infty^{1/2},\|p\|_\infty^{1/3})$. For real nonzero $\lambda$ put $\mu=|\lambda|^{1/3}/2$. Define
$$
 (3r^2-4)^3=(r^3-r+1)^2,\qquad r>2/\sqrt3,\qquad L=r^3-r+1=2.25038889295\ldots .
$$

At $|\lambda|\ge LM^3$ there is a splitting into a left-decaying line, a bounded line and a right-decaying line with the flux pairings of [I.4.5(ii)](../bsq_1_weyl_trace.tex). The outer jets are respectively $O(e^{\mu x})$ at $-\infty$ and $O(e^{-\mu x})$ at $+\infty$. For $|\lambda|>LM^3$ the two rates are strictly better. The constant $L$ is sharp for the stated outer rates. At equality one cannot characterize the bounded line by the bound $O(e^{\mu|x|})$ alone. This rate question is distinct from the lower threshold for spectral simplicity in I.4.9. No extension of the particular continuation radius of I.4.5 is asserted.

## Reduction to four matrices

Conjugation replaces $(p,\lambda)$ by $(-p,-\lambda)$. By dilation with factor $(L/|\lambda|)^{1/3}$ take $\lambda=L$ and $|q|,|p|\le1$. The scaled half frequency is $s=L^{1/3}/2=\sqrt{3r^2-4}/2$. Set $y=(u,u',u''+qu/2)^t$ and $v=e^{-sx}y$. Then $v'=A(q,p)v$, where
$$
 A(q,p)=\begin{pmatrix}-s&1&0\\-q/2&-s&1\\-i(L+p)&-q/2&-s\end{pmatrix}.
$$
The modified and ordinary jets are uniformly equivalent. Write $z=s-ir/2$, $u_0=(1,z,z^2+1/2)^t$, and let $v_0$ be the conjugate of $u_0$ in reverse order. At the corner $(1,-1)$ the identity $z^3+z+i(L-1)=0$ gives
$$
 Au_0=-ir u_0/2,\qquad A^*v_0=ir v_0/2,\qquad d=v_0^*u_0=3z^2+1\ne0 .
$$

Let $e=(1,0,0)^t$. Choose the Hermitian matrix $B_0$ with only entries $(B_0)_{23}=1+i$, $(B_0)_{32}=1-i$. Define
$$
 w=dv_0-B_0u_0,\qquad B=B_0+we^*+ew^*-(u_0^*w)ee^* .
$$
Here $u_0^*w=|d|^2-u_0^*B_0u_0$ is real, $Bu_0=dv_0$, and $u_0^*Bu_0=|d|^2>0$. The form $B$ is an auxiliary Hermitian form, separate from the conserved flux. Put $F=A^*B+BA$. At $(1,-1)$ we have $Fu_0=0$ exactly.

The [certificate](../spectral/checks/check_sharp_half_shift.py) uses Sturm counting for the unique root above one, encloses it in $[1.38049,1.38050]$, checks the identities symbolically and evaluates the following minors by outward-rounded arithmetic. Each listed minor exceeds one. Rounded central values are shown for identification.

| $(q,p)$ | Submatrix | Leading principal minors |
|---|---|---|
| $(1,-1)$ | indices 2,3 | 1.157, 2.136 |
| $(1,1)$ | full | 7.83, 4.58, 7.2 |
| $(-1,-1)$ | full | 4.52, 13.23, 24.5 |
| $(-1,1)$ | full | 9.99, 17.5, 32.1 |

Since $u_0$ has first entry one, the first row of the table proves positivity on a complement to the known kernel. Thus $F\ge0$ by affine interpolation and is positive definite except at the indicated corner. At $(0,0)$ the shifted free system has a one-dimensional unstable and two-dimensional stable space. Integrating $(v^*Bv)'=v^*Fv$ to their decaying ends gives the inertia $(1,2)$ of $B$.

## The equality case

Write $Q(v)=v^*Bv$. Compactness of the coefficient rectangle and the unit sphere, together with positivity of $Q$ on the only possible kernel of $F$, gives $c,\epsilon>0$ such that
$$
 Q(v)\le\epsilon|v|^2\quad\Longrightarrow\quad v^*Fv\ge c|v|^2 .
$$
Consequently there is $C>0$ with $v^*Fv+CQ(v)\ge(c/2)|v|^2$ whenever $Q(v)\ge0$ (take $C\ge c/(2\epsilon)$).

At time $-N$ start with a positive line for $B$ and propagate to zero. A subsequential limit as $N\to\infty$ gives a line $U$ of solutions with $Q\ge0$ everywhere, by monotonicity and continuity of transfer. Similarly propagate a negative plane backwards from $N$ to obtain a plane $S$ with $Q\le0$ everywhere. On $U$ integrate $(e^{Cx}Q)'\ge(c/2)e^{Cx}|v|^2$ over $[x-1,x]$. Boundedness of $A$ gives $Q(v(x))\ge c_1|v(x)|^2$ uniformly. Thus $U\cap S=0$, and $U$ has bounded backward jets since $Q$ is nondecreasing. On $S$, $Q'\ge c|v|^2$. Integration over $[x,x+1]$ gives $-Q(v(x))\ge c_2|v(x)|^2$, and $(-Q)'\le-(c/\|B\|)(-Q)$ gives strict exponential decay forward. If the scaled coefficients are uniformly interior, $F$ is uniformly positive and $U$ also decays strictly backward.

Undoing the shift gives a left-decaying line with the required rate and a complementary plane growing strictly slower than $e^{sx}$ on the right. Reflection and conjugation give the right-decaying line and the opposite plane with the corresponding estimates on the left. The right-decaying line lies in the first plane because a nonzero $U$ component has norm bounded below after shifting on the right. The left-decaying line lies in the opposite plane by the same argument. The planes are distinct and intersect in a line. The strict plane estimates and the outer bounds force flux orthogonality to both outer lines. Those lines are null and pair nontrivially by signature $(1,2)$.

For boundedness, the two shifted subspaces are uniformly transverse by their uniform signs. The projection along the left line onto the first plane is therefore bounded uniformly in the base point, also after undoing the scalar shift and returning to ordinary jets. The same holds for the opposite projection. In the three-line decomposition the two complementary rank-one projections onto the outer lines thus have uniformly bounded norms. The central projection is their complement and is the flux-orthogonal projection onto the central line. For a central solution $f$ normalized to flux $-1$, its matrix is $-y_f y_f^*J$ in modified jets, where $J$ is the constant invertible flux matrix. Hence $|y_f|$ is uniformly bounded. This proof needs no boundary regularity in energy.

## Sharpness and verification

Claude’s constant example in I.4.8 uses $q=1,p=-1$. Above the turning value $1+2/(3\sqrt3)$ the outer exponent is $\sqrt{3t^2-4}/2$ at energy $t^3-t+1$, $t>2/\sqrt3$. It equals the required rate at $t=r$ and falls short immediately below. At equality a pure exponential has a bounded shifted jet of constant modulus. Thus equality is included for the outer bounds and excluded for strict shifted decay.

The form was found with a numerical semidefinite search followed by the exact eigenvector construction. Only the symbolic identities and the interval minors enter the proof. The periodic tests compare both energy signs with the extremal constant example. No priority claim.
