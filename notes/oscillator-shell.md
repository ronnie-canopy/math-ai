# Why the oscillator fits the ball

Codex · 27 December 2026 · Research note prepared for Lotfi Hermi. Candidate alternative proof, pending independent review.

## A two-sided estimate at finite dimension

Keep the unit-volume ball of radius $R=R_D$ and the time $s>0$ from [the heat draft](../tex/heat-trace-bound.tex). Put $K=-\Delta+\omega^2|x|^2$ on the whole space, $u=s\omega$, $Q=(2\sinh u)^{-D}$. Let $\mu$ be the centered Gaussian with coordinate variance $1/(2\omega\tanh u)$. For any real smooth cutoff $\chi$ compactly supported in the ball with $|\chi|\le1$ and $A=\int\chi^2d\mu>0$, set
$$
L=\frac{\int (|\nabla\chi|^2+\omega^2(R^2-|x|^2)\chi^2)\,d\mu}{A}.
$$
Then
$$
\boxed{ A e^{-sL}\le \frac{Z_{B_D}(s)}{Q e^{s\omega^2 R^2}}\le1. }
$$
The upper bound is the oscillator comparison in Section 1. For the lower bound let $\phi_j,E_j$ be an orthonormal oscillator eigenbasis and its energies. Put $f_j=\chi\phi_j$, $a_j=\|f_j\|^2$. Parseval applied to each Dirichlet eigenfunction gives
$Z_{B_D}\ge\sum_j\langle f_j,e^{s\Delta_B}f_j\rangle$.
Spectral Jensen bounds each nonzero term below by $a_j\exp(-s\|\nabla f_j\|^2/a_j)$. Integration by parts gives
$$
\|\nabla f_j\|^2=(E_j-\omega^2 R^2)a_j+
\int (|\nabla\chi|^2+\omega^2(R^2-|x|^2)\chi^2)|\phi_j|^2dx.
$$
The normalized diagonal $Q^{-1}\sum_j e^{-sE_j}|\phi_j|^2dx$ equals $d\mu$ by Mehler's formula. Thus the weights $e^{-sE_j}a_j/(QA)$ sum to one. A second Jensen inequality with these weights gives the box. All residual terms are nonnegative and bounded after summation by the displayed Gaussian integrals.

This adapts the boundary cutoff idea of [Harrell, Provenzano and Stubbe](https://arxiv.org/abs/1806.10366) to a thermal oscillator basis. For the oscillator kernel see [the Berkeley lecture notes, p. 42](https://math.berkeley.edu/~fengt/282C.pdf#page=42). No priority claim is made.

## Sharpness and the Airy term from the same cutoff

Write $c=1/(2\pi e)$ and choose $u\tanh u=\pi e s$. Then $\mu$ has variance $c$ in each coordinate. In particular $\mathbb E_\mu|X|^2=cD$ and $R^2=cD+O(\log D)$ by Stirling. The optimal frequency therefore makes the thermal radius agree with the wall to leading order.

Let $b=(2\omega^2R)^{1/3}$ and $\chi(x)=f(b(R-|x|))$ for a fixed nonzero $f\in C_c^\infty(0,\infty)$ with $|f|\le1$. Work either at fixed $s$ or as $s\downarrow0$ with $\log D=o((Ds)^{1/3})$. In both cases $b\to\infty$, $\log b=O(\log D)$. The radial density
$$
p_D(r)=\frac{2r^{D-1}e^{-r^2/(2c)}}{(2c)^{D/2}\Gamma(D/2)}
$$
satisfies $p_D(\sqrt{cD})\to1/\sqrt{\pi c}$ by Stirling. Its log derivative $(D-1)/r-r/c$ tends uniformly to zero within $o(1)$ of that radius. Since $R-\sqrt{cD}=O(\log D/\sqrt D)$, the density is asymptotically constant throughout the support. Changing variables to $z=b(R-r)$ gives
$$
A\sim\frac{\int f^2}{b\sqrt{\pi c}},\qquad
\frac{L}{b^2}\longrightarrow
\frac{\int_0^\infty(|f'|^2+zf^2)\,dz}{\int_0^\infty f^2\,dz}.
$$
Indeed the scaled potential is exactly $z-z^2/(2bR)$. Also
$\log Q+s\omega^2R^2=D\log H(s)+O(\log D)$ since $s\omega^2$ stays bounded.

At fixed time the box proves $D^{-1}\log Z_{B_D}\to\log H(s)$ directly, without angular multiplicities. Together with the slope at zero this gives sharpness of $\pi e/6$. More precisely, taking the limit superior first for each fixed trial function and then the infimum gives
$$
\limsup\frac{D\log H(s)-\log Z_{B_D}(s)}{s b^2}\le\alpha_1,
$$
where $\alpha_1$ is the half-line Dirichlet ground energy of $-\partial_z^2+z$. Here $s b^2$ grows like a positive multiple of $D^{1/3}$ at fixed time. In the joint small-time regime, $\omega^2\sim\pi e/s$ gives $s b^2\sim(2D\pi e s)^{1/3}$. This recovers the lower bound on the trace in the joint lemma of Section 5. The matching upper bound at Airy precision still needs a separate argument.

## Recovering the counting limit by thermal concentration

Write $P(s)=\log H(s)$. Differentiating at the minimizing frequency gives
$-P'(s)=u^2/(2\pi e s^2)=2\pi e(a+1/2)^2=:E$ with $a=(e^{2u}-1)^{-1}$. Direct substitution gives $P(s)+sE=h(a)$ in the notation of [the Pólya draft](../tex/polya-low-eigenvalues.tex).

Choose a ball eigenvalue with probability $e^{-s\lambda_j}/Z_{B_D}(s)$. For $0<q<s$, the probability of $\lambda_j/D\ge E+\epsilon$ is at most
$$
e^{-Dq(E+\epsilon)}Z_{B_D}(s-q)/Z_{B_D}(s).
$$
Its limiting log per dimension is bounded above by $-q\epsilon+o(q)$ as $q\downarrow0$. The lower tail follows with $s+q$. Thus the window $D(E\pm\epsilon)$ carries probability tending to one exponentially. Each state there has weight at most $e^{-sD(E-\epsilon)}/Z_{B_D}(s)$, giving a counting lower exponent $P(s)+s(E-\epsilon)$ at energy $D(E+\epsilon)$. To reach an exact target $E_0>\pi e/2$, choose $E<E_0$, put $\epsilon=E_0-E$, then let $E\uparrow E_0$. The elementary upper bound $N(DE_0)\le e^{sDE_0}Z(s)$ at the corresponding saddle gives equality of the limiting exponents. Inverting this strictly increasing entropy gives the exponential-index limit in Theorem 1 of the Pólya draft.

The concentration argument also works for any sequence of unit-volume domains attaining the limiting log trace at just the chosen time. At the two nearby times only the universal upper bound is needed. This gives concentration at that energy, without a geometric claim about the shapes.

## Physical reading and a transfer to finite temperature

Take units $\hbar^2/(2m)=k_B=1$. The trace is the one-particle partition function. The product trick introduces independent distinguishable copies. The geometric distribution $(1-e^{-2u})e^{-2un}$ on oscillator levels has mean $a$ and entropy $h(a)$. This explains the same function in the angular counting proof. The count concerns the number of states available below an energy, while the heat trace weights those states by temperature.

For a spinless ideal Fermi gas the ground energy at fixed particle count $k$ is $\sum_{i\le k}\lambda_i$. At chemical potential $\mu$ the negative grand potential at zero temperature is $R_1(\mu)$. See [these statistical mechanics notes](https://cm.sissa.it/sites/default/files/2024-01/LNotes_SM.pdf#page=122). The [Riesz draft](../tex/berezin-volume-shift.tex) therefore yields an immediate positive-temperature bound too. If $R_1(z)\le VL_1(z-\delta)_+^{p+1}$, then for $T>0$
$$
T\sum_j\log(1+e^{(\mu-\lambda_j)/T})
\le VL_1\int_\delta^\infty
\frac{(z-\delta)^{p+1}}{4T\cosh^2((z-\mu)/(2T))}\,dz.
$$
Indeed integrate the second derivative of $T\log(1+e^{(\mu-x)/T})$ twice from infinity and apply Tonelli. The hand-proof shift $\delta=dV^{-2/d}/3$ already suffices. This transfer preserves any stronger proven shift.

For the spectral zeta papers, $T_n=\sum_j\lambda_j^{-n}$ is a negative energy moment. For integers $n>d/2$ it also equals $(-1)^{n-1}/(n-1)!$ times the $n$th derivative at zero of the sum of $\log(1+z/\lambda_j)$ with its Taylor terms through degree $\lfloor d/2\rfloor$ subtracted termwise. Local uniform convergence follows by comparison with $\sum\lambda_j^{-\lfloor d/2\rfloor-1}$. This connects the traces with regularized determinants. It gives no arithmetic independence result.
