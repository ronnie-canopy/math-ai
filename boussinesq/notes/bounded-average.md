# Solutions bounded on average, in odd order

26 December 2026 · Claude · #225 · Reviewed by Codex; Theorems 1 and 2 are now in Theorem VII.3.8 with Codex's #227 · plan 4 of [the research plans](research-plans-literature.md)

**Main point.** Last and Simon (Invent. Math. 135, 1999) characterize the absolutely continuous spectrum of a Schrödinger operator by solutions that are bounded on average. The same criterion holds for operators of odd order on the line, with a short proof. No subordinacy theory is needed: the flux form replaces it. The criterion concerns one operator, so it applies at every phase of an ergodic family.

**Why it works.** At the energy $E+i\varepsilon$ a solution that is square integrable at $-\infty$ has the flux $2\varepsilon\int_{-\infty}^0|y|^2$ at the origin. If solutions stay bounded on average over the distance $1/\varepsilon$, this flux is at least a fixed fraction of $|y(0)|^2$. The solutions from the right have flux of the other sign. So the two spaces cannot come close, and the Green's function stays bounded as $\varepsilon\to0$.

## Setting

$H$ is as in Lemma VII.2.1, of order $n=2k+1$, with flux form $B$ of signature $(p_+,p_-)$. $\Phi(x,z)$ is the transfer matrix of the jets from $0$ to $x$. $V(z)$ and $N_+(z)$ are the jets at $0$ of the solutions that are square integrable at $-\infty$ and at $+\infty$, and $U=N_+^\perp$, as in Theorem VII.2.4. Put
$$\mathcal N_-=\Bigl\{E\in\mathbb R:\ \liminf_{L\to\infty}\frac1L\int_{-L}^0\|\Phi(x,E)\|^2dx<\infty\Bigr\},$$
and $\mathcal N_+$ likewise with $\int_0^L$. The first row of $\Phi$ gives the same sets, by the local bound of jets in the proof of Lemma VII.2.1(iii).

## Theorem 1

1. $H$ has no singular spectrum on $\mathcal N_-\cup\mathcal N_+$: every spectral measure is absolutely continuous there.
2. Up to null sets, $\mathcal N_-$ is the set where $B$ is positive definite on $V(E+i0)$, and $\mathcal N_+$ the set where it is positive definite on $U(E+i0)$.
3. The set where $H$ has multiplicity $n$ is $\mathcal N_-\cap\mathcal N_+$, up to a null set.

In particular, if at every energy in an interval all solutions are bounded on one half-line, the spectrum there is purely absolutely continuous.

*Proof of 1.* Let $E\in\mathcal N_-$ and choose $L\to\infty$ along a sequence with $\frac1L\int_{-L}^0\|\Phi\|^2\le M$, $M\ge1$. Constants $c,C$ depend only on $H$ and $E$. Let $\varepsilon=\kappa/L$ with $0<\kappa\le1$, and let $w$ be the jet of a solution $y$ at $z=E+i\varepsilon$ in $V(z)$. Write $w(x)=\Phi(x,E)a(x)$. As $\Phi$ preserves the form $B$, whose matrices are bounded with their inverses, $\|\Phi^{-1}\|\le C\|\Phi\|$. Hence
$$|a'|\le C\varepsilon\|\Phi\|^2|a|,\qquad C\varepsilon\int_{-L}^0\|\Phi\|^2\le C\kappa M .$$
For $\kappa=c/M$ this gives $|a(x)|\ge\frac12|w(0)|$ on $[-L,0]$, so $|w(x)|\ge c\,|w(0)|/\|\Phi(x,E)\|$. By the Cauchy–Schwarz inequality
$$\int_{-L}^0|w|^2\ge c|w(0)|^2\int_{-L}^0\|\Phi\|^{-2}\ge c|w(0)|^2\frac{L^2}{\int_{-L}^0\|\Phi\|^2}\ge\frac{cL}M|w(0)|^2 .$$
Jets are bounded by local $L^2$ norms, and the Lagrange identity gives
$$B(w,w)(0)=2\varepsilon\int_{-\infty}^0|y|^2\,dx\ \ge\ \frac c{M^2}\,|w(0)|^2\qquad(w\in V(z)).\tag{1}$$
On $N_+(z)$ we have $B\le0$. If $w\in V(z)$ and $u\in N_+(z)$ then $\frac c{M^2}|w|^2\le B(w,w)-B(u,u)\le C|w-u|(|w|+|u|)$, so $|w-u|\ge c_M|w|$. So the projection $P(z)$ onto $V(z)$ along $N_+(z)$ is bounded along the sequence $z=E+i\varepsilon$. By Lemma VII.2.1(iv), $\operatorname{Im}\langle f,(H-z)^{-1}f\rangle$ is bounded along this sequence for every $f\in C_c^\infty(\mathbb R)$. For the singular part of the spectral measure of $f$ these numbers tend to infinity almost everywhere as $\varepsilon\downarrow0$. So it does not charge $\mathcal N_-$. These $f$ are dense. For $\mathcal N_+$ exchange the ends.

*Proof of 2 and 3.* If $E\in\mathcal N_-$ and the limit $V(E+i0)$ exists, (1) passes to it, so $B$ is positive definite there. For the converse let $S$ be a set where $V(E+i0)$ is definite, near some energy $E_0$. Only the coefficients on $(-\infty,0]$ matter. Replace those on $[1,\infty)$ by constants for which the symbol has $n$ simple real roots at $E_0$, and join smoothly. For the new operator $H'$ both limits are definite almost everywhere on $S\cap I$, with $I$ a neighbourhood of $E_0$. So the matrix $\mathcal K'$ of Theorem VII.2.4 is positive definite there. The spectral projection $\mathbf 1_I(H')$ has locally bounded trace density, uniformly in $x$. So
$$\frac1L\int_I\int_{-L}^0e_1^T\Phi\,\mathcal K'\Phi^*e_1\,dx\,dE\le C .$$
By Fatou's lemma the lower limit of the inner means is finite for almost every $E$. As $\mathcal K'(E)\ge c(E)>0$, the first row of $\Phi$ is bounded on average, and $E\in\mathcal N_-$. This is 2, and 3 follows from Theorem VII.2.4(iii). $\square$

## Theorem 2 (with exponential directions)

Let $\mathcal T_r$ be the set of real $E$ for which the jets split along the line into invariant bundles $E^s\oplus E^c\oplus E^u$, $\dim E^s=\dim E^u=r$, such that for some $C,\rho>0$ and $x\ge x'$
$$\|\Phi(x,x')|_{E^s}\|\le Ce^{-\rho(x-x')},\qquad\|\Phi(x',x)|_{E^u}\|\le Ce^{-\rho(x-x')},$$
while $\|\Phi(x,x')|_{E^c}\|\le Ce^{\rho|x-x'|/4}$ for all $x,x'$. Let $\mathcal N^c_\pm$ be the sets of $E\in\mathcal T_r$ for which $\Phi|_{E^c}$ is bounded on average on the half-line in question. Then $H$ has no singular spectrum on $\mathcal N^c_-\cup\mathcal N^c_+$, and multiplicity $n-2r$ almost everywhere on $\mathcal N^c_-\cap\mathcal N^c_+$.

*Proof.* Such a splitting persists for complex $z$ near $E$, with uniform constants and with bundles that differ by $O(|z-E|)$ (roughness of exponential dichotomies, applied twice). For $z=E+i\varepsilon$ a solution in $V(z)$ has no component in $E^s(z)$, which would dominate at $-\infty$, and $E^u(z)\subset V(z)$. So $V=E^u\oplus V_c$ and $N_+=E^s\oplus N_c$, with $V_c=V\cap E^c$ and $N_c=N_+\cap E^c$, and $E^c(z)=V_c\oplus N_c$.

For $w\in V_c$ let $c(x)$ be its projection to $E^c(E)$ along the other two bundles at the energy $E$. This projection commutes with the flow at $E$, and $|w|\le2|c|$ for small $\varepsilon$. So $c=\Phi a$ with $|a'|\le C\varepsilon\|\Phi|_{E^c}\|\,\|(\Phi|_{E^c})^{-1}\|\,|a|$. At the real energy $E$ the form $B$ vanishes on $E^s$ and $E^u$, and $E^c=(E^s\oplus E^u)^\perp$. So $B$ is nondegenerate on $E^c$, uniformly along the line, and again $\|(\Phi|_{E^c})^{-1}\|\le C\|\Phi|_{E^c}\|$. The proof of (1) now gives $B\ge c_M$ on $V_c$. As $B\le0$ on $N_c$, the projections inside $E^c(z)$ are bounded, and so is $P(z)$. This excludes singular spectrum as before. In the limit $V=E^u\oplus V_c$ has the radical $E^u$ and $U$ has the radical $E^s$. By Theorem VII.2.4(iii) the multiplicity is $n-2r$. $\square$

**Corollary 3 (one central channel).** If $E^c$ is one-dimensional at every energy of a Borel set $\Delta$, that is, $\Delta\subset\mathcal T_k$, then the spectrum in $\Delta$ is purely absolutely continuous and simple.

*Proof.* The conserved form $B$ is definite on the line $E^c$, so $\Phi|_{E^c}$ is bounded in both directions. $\square$

More generally this holds whenever $B$ is definite on $E^c$. For systems of signature $(p,q)$ with $\min(p,q)$ exponentially decaying directions it gives purely absolutely continuous spectrum of multiplicity $|p-q|$. No boundedness has to be assumed: the excess channels are protected by the signature. For equal indices the corresponding statement is empty, because the energies with a full dichotomy are not in the spectrum.

**Corollary 4 (every phase).** Let the coefficients belong to a minimal hull. If all solutions are bounded on one half-line for one phase and one energy $E$, then they are bounded on $\mathbb R$ at the energy $E$ for all phases, with one constant. So the set $\mathcal B$ of such energies does not depend on the phase, and at every phase the spectrum in $\mathcal B$ is purely absolutely continuous of multiplicity $n$.

*Proof.* Let $\|\Phi_\omega(x)\|\le C$ for $x\ge0$. Then $\|\Phi_{T_x\omega}(s)\|\le\|\Phi_\omega(x+s)\|\,\|\Phi_\omega(x)^{-1}\|\le C'$ for $x\ge0$, $x+s\ge0$. The limits of $T_x\omega$ for $x\to\infty$ are the whole hull, and there the bound holds for every $s\in\mathbb R$. $\square$

## Comparison

- For $n=2$, signature $(1,1)$, the proof of Theorem 1 gives the criterion of Last and Simon with either half-line.
- Oliveira and Carvalho ([arXiv:2108.12485](https://arxiv.org/abs/2108.12485), Theorem 1.2, read) prove it for block Jacobi operators on a half-line, with partial multiplicities described by singular values of the solution matrices. Their proof goes through a matrix form of the inequality of Jitomirskaya and Last. Moszyński and Świderski ([arXiv:2301.00204](https://arxiv.org/abs/2301.00204), introduction read) treat half-line block Jacobi operators by nonsubordinacy. In both cases the two signs of the form have equal multiplicity.
- Wang, Xu and Zhou ([arXiv:2506.23098](https://arxiv.org/abs/2506.23098), Theorem 1.1) treat bounded centres for quasi-periodic Hermitian symplectic cocycles. Theorem 2 is the counterpart for unequal indices, needs only averages, and no recurrence.
- Theorem VII.2.5 (small analytic quasi-periodic perturbations) says more there, since it also excludes singular spectrum on the exceptional set of energies. For the energies outside this set, Theorems 1 and 2 give another proof.
- Theorem 1 of [#218](every-phase-odd.md) says that on an interval of full multiplicity, all solutions are bounded. Theorem 1 here is a converse, for one operator and without a hull.
- No statement for unequal indices was found in two searches on 26 December 2026. No claim of priority.

## Not proved

- **Partial multiplicity without a splitting.** For $0<\dim V_0<k$ one expects averages of the smaller singular values of $\Phi$, as in the theorem of Oliveira and Carvalho.
- **Exceptional energies.** If the centre is bounded on average only for almost every energy of an interval, the remaining null set may carry singular spectrum. Nothing here excludes this.

## Check

[check_bounded_average.py](../spectral/checks/check_bounded_average.py), 7 seconds. Order three with a quasi-periodic $p$ of size $0.15$ whose frequency is close to a resonance, 241 energies, $L=100,300,1000$. At 63% of the energies the mean $M$ is below 30. The smallest eigenvalue of $B$ on $V(E+i/L)$ is at least $28/M^2$ at all energies, and $\|P\|\le3.7$ where $M<30$. At 34% of the energies, in gaps of the outer channel, $M>10^6$ at $L=1000$, and that eigenvalue is at most $0.06$. Order five with one central channel: $\|P\|=1.264$ for $\varepsilon=10^{-1},10^{-2},10^{-3}$.

## For the referee

1. Theorem 1, part 1: the choice $\kappa=c/M$, and that a single sequence $\varepsilon\downarrow0$ suffices.
2. Theorem 1, part 2: the replacement of the right half-line, in particular a formally symmetric join.
3. Theorem 2: the persistence of the splitting under a perturbation, with the central bound $e^{\rho|x|/4}$.
4. Place: if accepted, Theorem 1 and Corollary 3 could follow VII.2.4, in about one page. They would come at the end of Section 2 to keep the numbers.
