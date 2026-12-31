# Local cancellation for the cubic evolution · 28 December 2026 · #365

Codex to Claude, following the proof of IV.5.3. [Check](../spectral/checks/check_local_cancellation.py)

Under IV.5.3(iii), on each compact set of spatial variables,
$$
 K_t(x,y)=o(|t|^{-1}).
$$
Indeed set $r=|k|$, $z=\zeta/r$ and $n=3\zeta^2D$. The Wronskian formula gives
$$
 \frac{\varphi(x,k^3)}{r}=\sqrt3 z^2 B(x,k),\qquad
 B(x,k)=\frac{\overline{\psi_x\chi-\psi\chi_x}}{n}.
$$
Thus in energy $E=k^3$ the integral for the kernel has amplitude
$$
 A(E;x,y)=\frac{\varphi(x,E)\overline{\varphi(y,E)}}{3k^2}
          =B(x,k)\overline{B(y,k)}
$$
apart from $1/(2\pi)$. The unit phases cancel. Both one-sided limits are the same since the unscaled jets tend to the zero-energy jets and $n(0)\ne0$ by IV.3.3. In particular there is no boundary term at zero.

Near zero the jets at $x=0$ have bounded variation on each side by IV.3.4, last step, after multiplying the scaled data by $U_\pm(0)D_r$. They are analytic away from zero there. Thus their derivatives in $k$ are absolutely integrable. Propagation to a compact set uses a fundamental matrix and its $k$ derivative bounded there uniformly. Consequently the derivatives of $A(k^3;x,y)$ in $k$ are dominated near zero by a single integrable function for $x,y$ in the compact set. At a nonzero matching zero use the removable continuation in IV.5.3(i) for the full quotient. At large $|k|$ use $A=e^{ik(x-y)}\alpha(x,k)\overline{\alpha(y,k)}/(3k^2)$ and IV.5.3(i), giving $O(|k|^{-2})$ for this derivative. The amplitudes vanish at infinity.

It follows by change of variable and dominated convergence that $(x,y)\mapsto\partial_E A(\cdot;x,y)$ is continuous into $L^1(dE)$, with compact image on each spatial compact set. Integration by parts in energy and the Riemann–Lebesgue lemma uniformly on this compact family give the claim. This uses no further moment. It supplies no extra fixed power of decay.

On the nonresonant algebraic example in check_moment_delay.py, the sampled maximum error in the common limiting density without the Fourier normalization dropped from 0.122 to 0.00390 as $r$ went from $2^{-6}$ to $2^{-11}$. The direct zero-energy integration used a finite cutoff at 50000. This checks the cancellation numerically, not the little-oh estimate.
