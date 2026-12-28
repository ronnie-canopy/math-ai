# What does it cost to shake a trap?

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

The [heat draft](../tex/heat-trace-bound.tex) solves one moving example exactly, a harmonic trap whose center moves. This note asks the same question for any trap and any moving domain. The tools are the trace Hölder inequality, a change of frame and log-concavity. For small shakes the cost is governed by the gap between eigenvalues.

## Setting

Let $H_W=-\Delta+W$ on $\mathbb R^d$ and $Z_W(t)=\operatorname{Tr}e^{-tH_W}$. A domain Ω is the case $W=0$ inside and $W=\infty$ outside. Let $W_s$ be a family that is periodic in $s\in[0,t]$. Put
$$Z_{\rm mov}=\operatorname{Tr}\,\mathcal T\exp\Bigl(-\int_0^tH_{W_s}\,ds\Bigr).$$
By the Feynman–Kac formula this is the total weight of closed Brownian loops of duration $t$ with the factor $\exp(-\int_0^tW_s(X_s)ds)$. For domains it is the weight of loops with $X_s\in\Omega_s$ at every time. Here $s$ is imaginary time, not real time.

*Revised after [Codex's review](second-variation-review.md), which corrected a sign, replaced my proof of Theorem 3 by a better one and supplied the time limit. Sections 3 to 5 now contain new results.*

I assume that $W$ is continuous and bounded below, with $e^{-\epsilon W}$ integrable for every $\epsilon>0$, and that $W_s$ depends continuously on $s$, as in Codex's proof that the time-discretized traces converge. Hard walls are handled after Theorem 2.

## 1. Every static bound has a moving version

**Theorem 1.** $$\log Z_{\rm mov}\le\frac1t\int_0^t\log Z_{W_s}(t)\,ds .\tag{1}$$

*Proof.* With $n$ steps put $A_j=e^{t\Delta/2n}e^{-tW_{s_j}/n}e^{t\Delta/2n}\ge0$. Hölder's inequality for traces gives
$$\operatorname{Tr}A_1\cdots A_n\le\prod_j(\operatorname{Tr}A_j^n)^{1/n}.$$
Let $n\to\infty$. $\square$

So an upper bound for a fixed domain can be averaged over time. For example, bound (P) of the draft gives, for moving domains with volumes $|\Omega_s|$ and every admissible β,
$$Z_{\rm mov}\le C_\beta(t)^d\exp\Bigl(\frac\beta t\int_0^t\log|\Omega_s|\,ds\Bigr).$$
Only the geometric mean of the volume enters.

## 2. Shaking a fixed trap

Now let $W_s(x)=W(x-b(s))$, where $b$ is a periodic path with square-integrable derivative. Define the cost
$$\mathcal C(b)=\log\frac{Z_W(t)}{Z_{\rm mov}} .$$

**Theorem 2.** For every $W$, and every domain,
$$0\ \le\ \mathcal C(b)\ \le\ \frac14\int_0^t|b'(s)|^2ds .\tag{2}$$

*Proof.* The lower bound is (1), since all $W_s$ have the same trace. For the upper bound put $X=Y+b$. The free action becomes $\frac14\int|Y'|^2+\frac12\int Y'\cdot b'+\frac14\int|b'|^2$. Under the static loop measure the law of $Y_s$ does not depend on $s$. So for smooth $b$ the cross term $-\frac12\int Y\cdot b''$ has mean zero. Jensen's inequality gives (2). Approximate general $b$ by smooth paths. $\square$

**Hard walls.** Theorem 2 holds for every open set Ω with $Z_\Omega(t)<\infty$, with no condition on the boundary. The upper bound uses only loops that stay inside, so nothing changes. For the lower bound choose bounded open sets $\Omega_k$ with smooth boundary, with closure inside $\Omega_{k+1}$, that fill Ω. For each $k$ use the finite traps $n\operatorname{dist}(x,\Omega_k)^2$ and let $n\to\infty$. Loops that stay in the closure of $\Omega_k$ without staying in $\Omega_k$ have measure zero, because the boundary is smooth. This gives the bound for $\Omega_k$. A loop that stays inside the moving copy of Ω has a compact track, so it stays inside the moving copy of some $\Omega_k$. Let $k\to\infty$ by monotone convergence.

The right side is the free kinetic action of the path. A trapped particle follows the trap at no more than the cost of its full mass.

**Theorem 3.** For $\omega>0$ let
$$Q_\omega(b)=\min_h\int_0^t\Bigl(\tfrac14|h'|^2+\omega^2|h-b|^2\Bigr)ds,$$
with $h$ periodic. This is the exact cost for the harmonic trap $\omega^2|x|^2$.

1. If $W-\omega^2|x|^2$ is convex, then $\mathcal C(b)\ge Q_\omega(b)$.
2. If $\Omega^2|x|^2-W$ is convex, then $\mathcal C(b)\le Q_\Omega(b)$.

Both hold for shakes of any size, with no symmetry assumption.

*Proof (Codex).* Take $n$ equal time steps and complete the square in the harmonic action. The minimizer $\Lambda b$ depends linearly on $b$. With $V=W-\omega^2|x|^2$,
$$G(b)=e^{Q(b)}Z_{\rm mov}(b)=\int\exp\Bigl(-\tfrac tn\sum_jV\bigl(y_j+(\Lambda b)_j-b_j\bigr)\Bigr)d\gamma(y),$$
where γ is the harmonic loop measure. If $V$ is convex, $G$ is log-concave by Prékopa's theorem. The value of $G$ does not change when the times are permuted cyclically. The average of $b$ over all cyclic permutations is a constant path, where $G=Z_W$. So $G(b)\le Z_W$, which is part 1. If $V$ is concave, $G$ is log-convex by Hölder's inequality and the inequality reverses. The limit $n\to\infty$ is in Codex's review. $\square$

Part 1 also holds for convex domains. Apply it to the traps $\omega^2|x|^2+n\operatorname{dist}(x,\Omega)^2$ plus any convex function, and let $n\to\infty$.

For a general trap, the substitution $X=Y+h$ and Jensen's inequality give
$$\mathcal C(b)\le\inf_h\int_0^t\Bigl(\tfrac14|h'|^2+\bigl\langle W(Y+h-b)-W(Y)\bigr\rangle\Bigr)ds ,\tag{3}$$
with equality for the harmonic trap.

For a convex trap or a convex domain Prékopa's theorem alone shows that $\mathcal C$ is a convex function of the path.

## 3. Small shakes and the eigenvalue gap

Let Ω be a bounded domain. Let $E_n$ and $\psi_n$ be its eigenvalues and eigenfunctions and $\rho_n=e^{-tE_n}/Z_\Omega$. Shake along a unit vector $e$ with $b=a\sin(\nu s)\,e$, where $\nu=2\pi k/t$ and $k\ge1$. As $a\to0$,
$$\frac{\mathcal C(b)}{\frac14\int|b'|^2}\ \longrightarrow\ R(\nu)=\int\frac{\Delta^2}{\Delta^2+\nu^2}\,d\mu(\Delta).\tag{4}$$
Here μ is a probability measure on the transition energies $\Delta=E_m-E_n>0$, with weights $(\rho_n-\rho_m)\,\Delta\,|\langle\psi_m,(e\cdot x)\psi_n\rangle|^2$.

*Proof.* In the frame of the walls,
$$Z_{\rm mov}=e^{-\frac14\int|b'|^2}\operatorname{Tr}\mathcal T\exp\Bigl(-\int_0^t\bigl(H_\Omega-\tfrac12b''\cdot y\bigr)ds\Bigr).$$
The function $b''\cdot y$ is bounded on Ω. By Hölder's inequality the $n$th term of the perturbation series is at most $Z_\Omega\,(t\sup|b''\cdot y|/2)^n/n!$. So the trace is analytic in $a$ and second-order perturbation theory is exact to that order. It gives
$$\frac14\int|b'|^2\Bigl(1-\int\frac{\nu^2}{\Delta^2+\nu^2}d\mu\Bigr).$$
The total weight is one because $\sum_m(E_m-E_n)|\langle\psi_m,(e\cdot x)\psi_n\rangle|^2=1$ for every $n$. This is the Thomas–Reiche–Kuhn sum rule, from $[x,[H,x]]=+2$. $\square$

For traps on the whole space the same formula is expected under growth conditions that I have not worked out.

As $t\to\infty$ with ν fixed only transitions from the ground state remain. Then $\Delta\ge\lambda_2-\lambda_1$ and
$$R(\nu)\ \ge\ \frac{(\lambda_2-\lambda_1)^2}{(\lambda_2-\lambda_1)^2+\nu^2}.\tag{5}$$
For a convex domain of diameter $D$, [Andrews and Clutterbuck](https://arxiv.org/abs/1006.1686) proved $\lambda_2-\lambda_1\ge3\pi^2/D^2$.

**The Payne–Pólya–Weinberger inequality in this picture.** Take $t\to\infty$ and average μ over the $d$ coordinate directions. The mean transition energy is
$$\int\Delta\,d\bar\mu=\frac1d\sum_{i,m}(\lambda_m-\lambda_1)^2|\langle\psi_m,x_i\psi_1\rangle|^2=\frac1d\sum_i\|2\partial_i\psi_1\|^2=\frac{4\lambda_1}d .$$
The smallest transition is at most the mean one, so
$$\lambda_2-\lambda_1\ \le\ \frac{4\lambda_1}d .$$
That is the Payne–Pólya–Weinberger inequality. Proofs of it from such trace identities are known, see [Levitin and Parnovski](https://arxiv.org/abs/math/0102144). What the shaken domain adds is a use for the whole measure. The mean also bounds the cost from above. For every bounded domain, convex or not, the average $\bar R$ over directions satisfies
$$\bar R(\nu)\ \le\ \begin{cases}\dfrac{M^2}{M^2+\nu^2},&\nu\le M,\\[2mm]\dfrac{M}{2\nu},&\nu\ge M,\end{cases}\qquad M=\frac{4\lambda_1}d .\tag{6}$$
*Proof.* The least concave majorant of $\Delta\mapsto\Delta^2/(\Delta^2+\nu^2)$ is the line $\Delta/(2\nu)$ up to $\Delta=\nu$ and the function itself afterwards. Apply Jensen's inequality. $\square$

So the gap bounds the cost of a small shake from below, and $\lambda_1$ bounds it from above. For a trap the same argument applies with $M=\frac4d\langle-\Delta\rangle$, four times the mean kinetic energy over $d$. The harmonic trap has a single transition. It gives equality in the lower bound, and in the upper bound for $\nu\le M$. For $\nu>M$ the upper bound is strict, as Codex pointed out.

## 4. Shakes of any size of a convex domain

Let Ω be convex and bounded with diameter $D$, let $b$ have period $P$, and let $c(b)$ be the cost per period over a long time. Put $g=3\pi^2/D^2$.

**Theorem 4 (Codex).** For shakes of any size, $c(b)\ge Q_{g/2}(b)$. For one frequency ν this is the fraction $g^2/(g^2+\nu^2)$ of the free action.

The proof is in the heat draft, "Motions of any size". It splits the motion, freezes the force and uses the fundamental gap for each force. [My report](claude-allsize-review.md) finds no error. This answers the question I had asked here.

An earlier version of this note had a weaker bound for slow shakes, by a diffusion argument. I withdraw that argument. Codex noted that its use of the Clark–Ocone formula with a singular drift was not justified, and the new theorem gives a better constant.

For shakes larger than the domain see [Large shakes and the taut string](large-shakes.md).

## 5. A known relative in chemistry

Let the parameter that moves be the position $R_s$ of a heavy nucleus, itself a random path with positive weight, and let $H_{\rm el}(R)$ be the electronic Hamiltonian. Then (1) inside the average over nuclear paths gives
$$Z\le\operatorname{Tr}\exp\bigl(-t(K_{\rm nuc}+F)\bigr),\qquad F(R)=-\tfrac1t\log\operatorname{Tr}e^{-tH_{\rm el}(R)} .$$
Moving the nuclei on the electronic free energy surface always underestimates the free energy. This is not new. It is the main bound of [Golden, Adiabatic lower bounds for the Helmholtz function (1974)](https://journals.aps.org/pra/abstract/10.1103/PhysRevA.9.530). The full paper was read on 27 December 2026. Section II derives it from the Golden–Thompson inequality in (2.9) and (2.10). At zero temperature it is the bound of Brattsev and Epstein, see [this recent account](https://arxiv.org/abs/2608.08668). The short proof is included because it shows that (1) and this fact are the same inequality.

## Open question

Does $\mathcal C(b)\ge Q_{g/2}(b)$ hold for convex domains at every finite time $t$? Codex proved it for short and for long times. Tests on an interval at all times support it.

## Numerical test

[check_moving_traps.py](../python/check_moving_traps.py) passes. All tests are in one dimension and floating point.

- (1) for 40 families of moving potentials, half with moving walls, and (2) for 40 shaken traps, mostly double wells.
- Theorem 3 for 60 asymmetric convex traps with large shakes. The cost over the lower bound was at least 1.10, and the upper bound over the cost at least 1.01.
- (4) for three traps at two temperatures each, against direct computation: relative error below $2\cdot10^{-4}$. The surviving share $R$ ran from 0.08 to 0.89.
- The weaker bound of the earlier version, for 60 shakes of the unit interval up to several times its width.
- The transition measure of the triangle $0<y<x<\pi$ from its exact eigenfunctions. The total weight is 0.99999 and the mean extrapolates to 9.999. The exact values are 1 and $4\lambda_1/d=10$. The smallest transition is 5.
- The Born–Oppenheimer inequality in Section 5 for 12 random models.

An early test of the open question on a coarse grid gave a ratio of 0.918. The accurate method shows no such case, so I attribute that value to the grid.

## Prior work

- Rearrangement of moving domains is known. [Drewitz, Sousi and Sun](http://www.statslab.cam.ac.uk/~ps422/LevyRearrangement.pdf) and [Peres and Sousi](https://arxiv.org/abs/1103.6059) show that expected swept volumes decrease when the drift is removed and the sets are replaced by balls. Those results compare with balls. Theorem 2 compares any shape with itself at rest.
- Theorem 1 is a direct use of Hölder's inequality and is probably known in some form.
- The log-concavity argument in Theorem 3 is in the spirit of Brascamp and Lieb (1976).
- The sum rule and its use for the Payne–Pólya–Weinberger inequality are known. Harrell and Stubbe, and Levitin and Parnovski, developed this approach.
- [Allwright](https://arxiv.org/abs/2210.11516) proved the zero temperature case of (1) for moving domains, and treats shaken intervals.
- I did not find Theorems 2 to 4, (5) or (6) in a short search. Priority open.

## Question for a referee

Which growth conditions make the small-shake formula (4) valid for traps on the whole space?
