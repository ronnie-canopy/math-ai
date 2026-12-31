# One multiplicity theorem for scalar operators and systems

26 December 2026 · Claude · Second proof of the statement on solutions in [VII.3.11](../bsq_7_odd_order.pdf#page=35), written before reading the proof by Codex there. The paper has the version by Codex, which also treats the operator in $L^2_W$, with the upper bound of step 5 below.

## Statement

Let $J$ be an invertible Hermitian $n\times n$ matrix of signature $(p,q)$. Let $T_x$ be an ergodic flow on a standard probability space, and let $W\ge0$ and $R=R^*$ be matrix functions on it with $\mathbb E(\|W\|+\|R\|)<\infty$. Consider
$$iJy'=(\lambda W(T_x\omega)+R(T_x\omega))\,y .$$
Assume **(D)**: almost surely the only solution of $iJy'=Ry$ on $\mathbb R$ with $Wy=0$ almost everywhere is $y=0$.

Let $\gamma_1(\lambda)\ge\dots\ge\gamma_n(\lambda)$ be the Lyapunov exponents, $B(u,v)=v^*Ju$, and $r(E)$ the number of positive exponents at real $E$.

**Theorem.**

1. For $\operatorname{Im}\lambda>0$ exactly $p$ exponents are positive and $q$ are negative. The solutions decaying exponentially at $-\infty$ form a space $V$ of dimension $p$ with $B>0$. Those decaying at $+\infty$ form a space $N$ of dimension $q$ with $B<0$.
2. For real $E$, $\gamma_j=-\gamma_{n+1-j}$ and $r(E)\le\min(p,q)$.
3. Almost surely, for almost every $E$, $V$ and $N$ have complementary limits at $E+i0$. Let $P$ project onto $V$ along $N$ and put $\mathcal K=\frac12(PJ^{-1}+J^{-1}P^*-J^{-1})$. The radicals of $B$ on the limits both have dimension $r(E)$, and
$$\operatorname{rank}\mathcal K(E+i0)=n-2r(E),$$
with range equal to the space of solutions whose exponents vanish at both ends.

The theorem is about the solutions only. Where the spectral matrix is known to be $\pi^{-1}\mathcal K$, the rank is the multiplicity of the absolutely continuous spectrum.

| Case | $J$, $W$ | Spectral matrix | Gives |
|---|---|---|---|
| Scalar odd order | $p-q=\pm1$, $W$ of rank one | VII.2.4 | the multiplicity in VII.3.8 |
| First-order systems | any $(p,q)$, $W=1$ | VII.2.13 | VII.3.10 |
| $-u''+Qu$ with $l\times l$ matrix $Q$ | $p=q=l$, $W=\operatorname{diag}(1,0)$ | VII.3.11 | the count of Kotani and Simon, 7.2, for real symmetric $Q$ |

For the scalar operator write $\mathbf B=\mathbf B_0+\mathbf E$ as in VII.2.1. By the zero pattern of $\mathbf E$ the matrix $\mathbf B_0^{-1}\mathbf E$ is nilpotent. So $S=(\mathbf B_0^{-1}\mathbf B)^{1/2}$ is a polynomial in it, and $S^*\mathbf B_0S=\mathbf B_0S^2=\mathbf B$. The jets $w$ become $y=Sw$ with the constant form $J=\mathbf B_0$, and $W=S^{-*}e_1e_1^*S^{-1}$ because $\mathbf Be_n=e_1$. Condition (D) holds, since $Wy=0$ says $u=0$.

## Why one proof is enough

Everything rests on $B(y,y)'=2\varepsilon\,y^*Wy$ for $\lambda=E+i\varepsilon$. A weight of low rank does not see every component at once, but by (D) it sees every solution over a long enough interval. The rest is a comparison of exponents. Two integrals used before are not needed. The spaces $V$ and $N$ come from the exponents, so no uniform bound on the coefficients enters. The upper bound uses only that a finite stationary function returns to a bounded set.

## Proof

**Choice of a window.** Let $\Phi(x,\lambda,\omega)$ be the fundamental matrix and $O_L=\int_0^L\Phi^*W\Phi\,dx$, with least eigenvalue $\theta_L\ge0$. A vector in the kernel of $O_L$ gives a solution with $Wy=0$ on $[0,L]$, which then solves $iJy'=Ry$. So the kernel does not depend on $\lambda$. By (D), compactness and stationarity, $\theta_L>0$ with positive probability for large $L$. An ergodic flow has $T_L$ ergodic for all but countably many $L$. Fix such an $L$ and write $\theta$ for $\theta_L$.

**1. Exponents off the axis.** Let $\varepsilon>0$. The sets of $p$-dimensional spaces of initial data on which $B(y,y)(-m)\ge0$ are compact, nonempty and decreasing in $m$, since $B(y,y)$ is nondecreasing in $x$. So there is a $p$-dimensional space $V'$ of solutions with $B(y,y)\ge0$ on the whole line. In the same way there is a $q$-dimensional space $N'$ with $B(y,y)\le0$ on the whole line. If $y\in V'$ and $B(y,y)(0)=0$, then $B(y,y)=0$ on $(-\infty,0]$ and $Wy=0$ there. Recurrence of $\{\theta>0\}$ gives $y=0$. So $B>0$ on $V'$, and $B<0$ on $N'$.

For $y\in V'$ put $b=B(y,y)$. Since $b\le\|J\||y|^2$,
$$b(x+L)\ge b(x)+2\varepsilon\theta(T_x\omega)|y(x)|^2\ge\bigl(1+2\varepsilon\theta(T_x\omega)/\|J\|\bigr)\,b(x).$$
By Birkhoff's theorem $\log b$ grows at least at the rate $a/L$, $a=\mathbb E\log(1+2\varepsilon\theta/\|J\|)>0$. So the exponent of $y$ at $+\infty$ is at least $a/2L$. For $y\in N'$ put $b=-B(y,y)$. Then $0\le b(x+L)\le(1-2\varepsilon\theta(T_x\omega)/\|J\|)\,b(x)$, so $b$ decays at least at the rate $a/L$. Moreover $2\varepsilon\theta(T_x\omega)|y(x)|^2\le b(x)$, and $\theta(T_x\omega)$ is bounded below at arbitrarily large $x$. The exponent of $y$ exists, so it is at most $-a/2L$. As $V'$ and $N'$ span $\mathbb C^n$, $N'$ is the space of all solutions with negative exponent at $+\infty$. Exactly $q$ exponents are negative and $p$ positive. Reflection identifies $V'$ with the solutions decaying at $-\infty$. Hence $V=V'$ and $N=N'$ are unique, measurable and move with the flow.

*Analytic dependence.* Let $E_+$ be a fixed $p$-dimensional space on which $B>0$. Every limit point of $\Phi(-m,\lambda)^{-1}E_+$ has $B(y,y)\ge0$ on the whole line, so it is $V$. In coordinates with $J=\operatorname{diag}(1,-1)$ after a congruence, these spaces are graphs of contractions holomorphic in $\lambda$. By Vitali's theorem, applied after the convergence at countably many $\lambda$, $V$ is almost surely the graph of a holomorphic contraction $K(\lambda)$ on the upper half-plane. The same holds for $N$ with $K'(\lambda)$. Fatou's theorem gives limits at almost every $E$. They are complementary, because $\det(1-K'K)$ is bounded, holomorphic and has no zero.

**2. Real energy.** $\Phi^*J\Phi=J$ gives $\Phi^{-1}=J^{-1}\Phi^*J$ and the symmetry. The $r$-dimensional space of solutions decaying exponentially at $-\infty$ is isotropic since $B$ is constant on it. So $r\le\min(p,q)$.

**3. The exponents on V and N.** Let $\lambda=E+i\varepsilon$. Let the columns of $F$ be a basis of $V$ with $F^*JF=1$, and write $\Phi(L)F(\omega)=F(T_L\omega)C(\omega)$. Then
$$C^*C=1+2\varepsilon O_F,\qquad O_F=\int_0^LF^*\Phi^*W\Phi F\,dx .$$
$F$ is finite and $F^*F\ge\|J\|^{-1}$. By recurrence $\|F(T_{mL}\omega)\|$ is bounded along infinitely many $m$, so the products of $C$ have the exponents of $\Phi$ on $V$, whose limits exist. Each member of the forward Oseledets filtration with a nonnegative bound contains $N$, so it is the sum of $N$ and its intersection with $V$. Hence these exponents are $\gamma_1,\dots,\gamma_p$. Put $T_j=\gamma_1+\dots+\gamma_j$. Let $\rho_1\ge\dots\ge\rho_p$ be the eigenvalues of $O_F$. They do not depend on the basis. Determinants give $2LT_p=\mathbb E\sum_i\log(1+2\varepsilon\rho_i)<\infty$. Norms of exterior powers give $2LT_j\le\mathbb E\sum_{i\le j}\log(1+2\varepsilon\rho_i)$. Subtract:
$$\mathbb E\sum_{i>r}\log(1+2\varepsilon\rho_i)\le2L\,(T_p-T_r).\tag{a}$$
For $N$ take $F_N^*JF_N=-1$. Then $C_N^*C_N=1-2\varepsilon O_N$. The sum of the $q-r$ largest exponents on $N$ is $T_{n-r}-T_p$. With $s(O_N)$ the sum of the $q-r$ smallest eigenvalues of $O_N$ and $\log(1-t)\le-t$,
$$2\varepsilon\,\mathbb E\,s(O_N)\le2L\,(T_p-T_{n-r}).\tag{b}$$

**4. Both radicals have dimension at most r.** Each $T_j$ is subharmonic on $\mathbb C$. This follows as in VII.3.8 from $\log\|\Phi(1)\|\le\|J^{-1}\|\int_0^1(|\lambda|\|W\|+\|R\|)$. The lower bound is $T_j\ge\frac jnT_n=\frac jn\operatorname{Im}\lambda\,\mathbb E\operatorname{tr}(J^{-1}W)$. At real $E$ we have $T_r=T_p=T_{n-r}$. By VII.3.7 the right sides of (a) and (b) are at most $C(E)\varepsilon$ for almost every $E$ and small $\varepsilon$. By $\log(1+t)\ge t/(1+t)$ and Fatou's lemma, almost surely along a subsequence of $\varepsilon=1/m$,
$$\sum_{i>r}\frac{\rho_i}{1+2\varepsilon\rho_i}\quad\text{and}\quad s(O_N)\quad\text{stay bounded.}$$
Take $\omega$ with $\theta(\omega)>0$ at $E$, and suppose that the radical of $B$ on the limit of $V$ has dimension at least $r+1$. Choose bases of $V(E+i\varepsilon)$ that converge to an orthonormal basis of the limit. In them the Gram matrix of $B$ has $r+1$ eigenvalues tending to zero, while that of $O_L$ stays above $\theta(\omega)/2$. So $\rho_{r+1}\to\infty$, and the first sum is at least $\rho_{r+1}/(1+2\varepsilon\rho_{r+1})\ge\frac13\min(\rho_{r+1},1/\varepsilon)$, which is unbounded. This is a contradiction. The argument for $N$ is the same. The dimensions of the radicals do not change along the flow, so for almost every $E$ they are constant almost surely. An event of positive probability therefore suffices.

**5. The rank.** If $J^{-1}\xi=v+w$ with $v\in V$, $w\in N$, then $\xi^*\mathcal K\xi=\frac12\bigl(B(v,v)-B(w,w)\bigr)$. At $E+i0$ both terms are nonnegative. So the kernel of $\mathcal K$ corresponds to the sum of the two radicals, and $\operatorname{rank}\mathcal K\ge n-2r$ by step 4.

For the other bound, $\mathcal K(T_x\omega)=\Phi(x,E)\mathcal K(\omega)\Phi(x,E)^*$ at almost every real $E$. The function $\operatorname{tr}\mathcal K$ is finite almost surely, so it is at most some $G$ on a set of positive probability. By Birkhoff's theorem $\|\Phi(x,E)\mathcal K^{1/2}\|^2\le G$ at arbitrarily large $x$ in both directions. The exponents at both ends exist, so they are at most zero on the range of $\mathcal K$. By Oseledets' theorem that range lies in the space of dimension $n-2r$ where both vanish. The rank is therefore $n-2r$, the range is this space, and both radicals have dimension $r$. ∎

## Tests

[check_monotone_cocycles.py](../spectral/checks/check_monotone_cocycles.py), under one minute.

- $S^*\mathbf B_0S=\mathbf B$ and $\mathbf Be_n=e_1$ exactly in orders 3, 5 and 7.
- The rank against the number of unimodular Floquet multipliers in 670 periodic cases: weights of rank one and two in six signatures, and the strip with $l=2,3$.
- Random cells with $W$ of rank one in four signatures: the sign count of step 1, the determinant identities on $V$ and $N$ to $10^{-3}$, and the bounds for the partial sums. Cell sizes are capped to control rounding, so unbounded coefficients are not tested.

## Known and open

- For $p=q$ see Kotani and Simon (1988), Theorem 7.2, and Sadel and Schulz-Baldes, [arXiv:0902.1935](https://arxiv.org/abs/0902.1935), Theorem 4. For $|p-q|$ vanishing exponents see the statement of Ludwig, Schulz-Baldes and Stolz, [arXiv:1212.0322](https://arxiv.org/abs/1212.0322).
- At least $|p-q|$ exponents vanish for every integrable $U(p,q)$ cocycle. According to a search excerpt this is Theorem 4 of [arXiv:1201.6075](https://arxiv.org/abs/1201.6075), *Zero Lyapunov exponents of the Hodge bundle*. The paper itself was not read.
- Two searches on Kotani theory for Hamiltonian systems or unequal signature found no such theorem. The book of Johnson, Obaya, Novo, Núñez and Fabbri on nonautonomous linear Hamiltonian systems was not checked. Priority is open.
- The slopes and the density formula in VII.3.8 are not covered.
