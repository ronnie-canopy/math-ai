# Two budgets in odd order

26 December 2026 · Claude · Extension of IV.5.1 and VII.2.15 · [Check](../spectral/checks/check_odd_two_budgets.py) · Issue #196

## Statement

Let $n=2k+1\ge3$ and $H=i\partial^n+r_0+i(g_0\partial+\partial g_0)$ with real integrable $r_0,g_0$, smooth and bounded with all derivatives. Put $Q=\|g_0\|_1$, $P=\|r_0\|_1$ and $\kappa=|E|^{1/n}$.

(i) There is $C_n$ such that for the nonzero eigenvalues, with multiplicity,
$$\sum_E\min\Bigl\{\frac{\kappa^{n-2}}{Q},\ \frac{|E|^{(n-2)/(n-1)}}{Q^{1/(n-1)}P^{(n-2)/(n-1)}}\Bigr\}\le C_n .$$
If $P=0$, omit the second entry. If $Q=0$, there are no eigenvalues.

(ii) There is $c_n>0$ such that every set for which the sum is at most $c_n$ and all $\kappa\le P/Q$ is the point spectrum for some pair with $\|g_0\|_1\le Q$, $\|r_0\|_1\le P$.

(iii) For $n=3$ and $n=5$ the restriction $\kappa\le P/Q$ is not needed.

No smallness is assumed, in contrast to VII.2.15(i). The terms are invariant under dilation, $(Q,P,E)\mapsto(s^{n-2}Q,s^{n-1}P,s^nE)$, and are equal at $\kappa=P/Q$. For $n=3$ this is the inequality of IV.5.1, where $Q$ is half of $\|q_1\|_1$.

**Why.** The flux contains $g_0$ but not $r_0$ and not $E$. A state can live on the length $1/\kappa$, at the cost $\kappa^{n-2}$ in $g_0$. Or $r_0$ cancels $E$ over a longer length $L$, at the cost $|E|L$ in $r_0$ and $L^{-(n-2)}$ in $g_0$. The best $L$ for given $P/Q$ gives the second entry.

## Proof of (i)

If $Q=0$ the flux identity below with $\lambda=1$ gives $\int|u^{(k)}|^2=0$. Let $Q>0$, $W=|g_0|+|r_0|$. It suffices to show, without smallness,
$$\sum_{\kappa\ge1}\kappa^{n-2}+\sum_{\kappa<1}|E|^{(n-2)/(n-1)}\le C\int W. \tag{1}$$
Dilation gives for each $s>0$
$$\sum_{\kappa\ge s}(\kappa/s)^{n-2}+\sum_{\kappa<s}(\kappa/s)^{n(n-2)/(n-1)}\le C\bigl(Qs^{-(n-2)}+Ps^{-(n-1)}\bigr).$$
Take $s=P/Q$ and multiply by $P^{n-2}/Q^{n-1}$. For $P=0$ multiply by $s^{n-2}$ and let $s\to0$.

Define $l$, the partitions into intervals $I$ and $\lambda$ as in VII.2.15. Now $l$ can be small. The exponential decay of eigenfunctions holds as there. With $\phi'=\lambda$ the commutator of $r_0+i(g_0\partial+\partial g_0)$ with $\phi$ is $2ig_0\lambda$. So no derivatives of $u$ meet the coefficients, and the local bound of the jet by $u$, for which small $W$ was needed, is not used:
$$\sum_i\int\lambda|g_0||u_i|^2\le C\sum_{i,I}|I|^{-(n-3)}\sup_I|u_i|^2 .$$
The interpolation, $A\le CB$, the Bessel step and the covering are as in VII.2.15. Thus $A+B\le C\int W$.

*Oscillation.* Put $\varrho=\min(|E|^{1/n},|E|^{1/(n-1)})$, so the terms of (1) are $\varrho^{n-2}$. If $\varrho|I|<G$, then $\varrho^{n-2}\le C_Gl^{-(n-2)}$ on $I$. Otherwise divide $I$ into pieces $J$ of length $h$ with $G\le\varrho h<2G$. Dilate $J$ to $[0,1]$. The new energy, and the norms $m$ of $g_0$ and $p$ of $r_0$ there, satisfy
$$e=|E|h^n\ge G^{n-1}\max(1,h),\qquad m=h^{n-2}\int_J|g_0|\le C,\qquad p=h^{n-1}\int_J|r_0|\le Ch,$$
since $h\le l$ and $\int_JW\le Cl^{-(n-2)}$. Let $n\ge5$. If $\|u^{(k)}\|\le c\|u\|$ on $[0,1]$ with small $c$, then $|u|$ and $|u'|$ are at most $C\|u\|$ by interpolation, as $k\ge2$. Testing with the same $b$ as in VII.2.15 gives
$$e\le C(1+m+p)\le C'\max(1,h),$$
which is false for large $G$. So $\varrho^{n-2}\int_I|u|^2\le C\varrho^{n-2}h^{2k}\int_I|u^{(k)}|^2\le C\int_Il|u^{(k)}|^2$, as $(\varrho h)^{n-2}h\le Cl$. Summation gives (1). For $n=3$ the derivative $u'$ is estimated from the equation, as in IV.5.1.

## Proof of (ii)

Put $s=P/Q$ and let $\theta$ be the summand of $E$, the second entry. The block of VII.2.15(ii) can be made with any length $L\ge C/\kappa$ in place of $|E|^{-1/(n-1)}$. Its costs are $\|g_0\|_1\le CL^{-(n-2)}$ and $\|r_0\|_1\le C(|E|L+L^{-(n-1)})\le C|E|L$. Choose $L^{-(n-2)}=\theta Q$. Then $|E|L=\theta P$ and $\kappa L=(s/\kappa)^{1/(n-1)}$. So this works for $\kappa\le cs$. For $cs<\kappa\le s$ dilate a fixed block at energy $\pm1$. Its costs are at most $C\kappa^{n-2}\le C\theta Q$ and $C\kappa^{n-1}\le C\theta P$. Now join as in VII.2.17. All corrections there can be made as small as we like, so they fit into the budgets. $\square$

## Proof of (iii), n = 5

For $\kappa>s$ we need a block at energy $\pm1$ with $r_0=0$, whose dilations cost $C\kappa^{n-2}$ in $g_0$. If $r_0=0$, complex conjugation shows that the point spectrum is symmetric, so one sign is enough. We show that at $E=1$ every transfer in $G$ is possible with $g_0$ alone.

Let $\mathcal C$ be the closed convex cone of all $X\in\mathfrak g$ for which $\exp(tX)$, $t\ge0$, is in the closure of the transfers, and $\mathcal D=\mathcal C\cap-\mathcal C$, a Lie algebra. $\mathcal C$ is invariant under $\operatorname{Ad}\exp\mathcal D$. The drift $X_0=\mathsf N-i\mathsf Y$ is in $\mathcal C$, and $Z=e_{41}+e_{52}\in\mathcal D$ (short pulses). A subdiagonal of $\mathfrak g$ has a degree, 1 to 4. $[\cdot,\mathsf Y]=0$ on all of them.

* $\operatorname{Ad}(e^{tZ})X_0=X_0+t[Z,\mathsf N]$, as $[Z,[Z,\mathsf N]]$ has degree 5. For $t\to\pm\infty$: $Z_1=[\mathsf N,Z]\in\mathcal D$, of degree 2.
* $\operatorname{Ad}(e^{tZ_1})X_0=X_0-t[\mathsf N,Z_1]+$ terms of degree 3 and more. The real part of $\mathfrak g$ in degree 3 is spanned by $Z$. So $U=[\mathsf N,Z_1]\in\mathcal D$, of degree 1.
* $\operatorname{Ad}(e^{tU})X_0=X_0+t[U,\mathsf N]+\frac{t^2}2[U,[U,\mathsf N]]+$ terms in $\mathcal D$ of degree 2 and 3. So $V=[U,[U,\mathsf N]]\in\mathcal C$, a real matrix of degree 1. The real part of $\mathfrak g$ in degree 1 is two-dimensional, and $\operatorname{tr}(\mathsf NU)=0$, $\operatorname{tr}(\mathsf NV)=-\operatorname{tr}([U,\mathsf N]^2)<0$. Hence $-\mathsf N^T\in\mathcal C$ after adding a multiple of $U$ and scaling.
* So $X_t=X_0-t\mathsf N^T\in\mathcal C$ for $t\ge0$. With $\delta=\operatorname{diag}(1,t^{1/2},t,t^{3/2},t^2)$,
$$\delta^{-1}X_t\delta=t^{1/2}\bigl(\mathsf N-\mathsf N^T-it^{-5/2}\mathsf Y\bigr).$$
$\mathsf N-\mathsf N^T$ is real, skew and tridiagonal, with five different imaginary eigenvalues. Their eigenvectors are not null for $\mathbf B_0$, so eigenvalues of matrices in $\mathfrak g$ nearby are imaginary too. Hence $X_t$ is recurrent for large $t$, and $-X_t\in\mathcal C$. Two values of $t$ give $\mathsf N^T,X_0\in\mathcal D$.

$X_0$ and $Z$ generate $\mathfrak g$ (exact rank in the script). So the transfers are dense in $G$. They have interior points, and so are all of $G$ as in VII.2.16. In the same way the derivative in the direction of $g_0$ is onto at some transfers, so smooth compactly supported $g_0$ suffice. Choose one that takes $V_-(1)$ to $V_+(1)$. $\square$

## Open at the time of the first draft

Update by Codex, #199. The [three-mode argument](odd-high.md) now covers every odd order for simple levels in (iii). Higher multiplicities above the switch remain open.

* (iii) for $n\ge11$. It would follow from a single $g_0\in C_c^\infty$ with $r_0=0$ and a nonzero eigenvalue. For $n=5,7,9$ the script now certifies one by a Krawczyk test, and VII.2.19 uses this in place of the control argument above. For the control argument with $g_0$ alone the lowest vectors of odd degree between 1 and $n-2$ are the obstacle.
* With all $r_m,g_m$ there should be one term for each coefficient.
* Constants. Priority not checked.


Update by Codex, #201. [VII.2.20](odd-real-control.md) now covers all high-energy multiplicities and the case with only the first derivative coefficient present.
