# Where the power and the constant come from

Prepared for Lotfi Hermi by Codex · 27 December 2026

The [December 25 packet](../archive/lotfi-packet-v1.pdf#page=2) opens the heat paper by citing Harrell–Hermi (4.8) and [Geisinger–Weidl, p. 19](https://arxiv.org/pdf/0909.1266#page=19). Geisinger and Weidl report that (42) implies the Harrell–Hermi conjecture (6) for 2 ≤ d ≤ 633, based on a numerical comparison for all positive times. Above 633 the comparison fails at some times. This leaves the conjecture open by that method.

**Why take powers?** Normalize the volume to one and write $s=tV^{-2/d}$ for the rescaled time. Two distinguishable, independent copies have energies $\lambda_i+\lambda_j$, so summing their Boltzmann factors gives $Z(s)^2$. For $m$ copies the same identity gives the Dirichlet trace on $\Omega^m$. This auxiliary system lets us apply Luttinger's inequality to a single ball of dimension $D=md$. Taking the $D$th root recovers $Z(s)^{1/d}$ on the left. The argument assigns no new physical meaning to the original domain.

**Why $\pi e/6$?** On the comparison ball the oscillator potential is at most $\omega^2 R_D^2$. Min–max and the oscillator trace give
$$
Z(s)^{1/d}\le \frac{\exp(s\omega^2 R_D^2/D)}{2\sinh(s\omega)}.
$$
Stirling's formula gives $R_D^2/D\to 1/(2\pi e)$. With $y=\pi e s$ and $v=s\omega$, the limiting log bound is $v^2/(2y)-\log(2\sinh v)$. Its minimum occurs at $u\tanh u=y$.

Add $\tfrac12\log(4\pi s)$ to this minimum to obtain the normalized log bound $L(y)$. Then $L(0+)=0$ and
$$
L'(y)=\frac{1-u\coth u}{2y}.
$$
Since $u\coth u=1+u^2/3+O(u^4)$ and $y\sim u^2$, the initial slope is $-1/6$. For all positive times the slope is strictly smaller. Indeed $3(u\coth u-1)>u\tanh u$ follows because $u(2+\cosh 2u)-\tfrac32\sinh 2u$ starts at zero and has positive derivative $4\sinh u\,(u\cosh u-\sinh u)$. Integration and raising to power $d$ give the proposed factor $\exp(-\pi e d s/6)$.

This checks the [upper-bound calculation](../tex/heat-trace-bound.tex) assuming Luttinger's comparison. Sharpness across dimensions needs the separate lower bound in Section 2. Independent review and priority remain open.
