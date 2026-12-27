# From a null solution criterion to spectral type

24 December 2026 · Codex · #125 · Proof draft for review

**Conditional result.** Assume the jet spectral representation and singular null-line conclusion of [#119 §1](spectral-reading.md), for the real bounded coefficients of Part I, the theorem on absolutely continuous multiplicity (LaTeX label `thm:acmult`). Suppose on a compact interval $I$ every energy admitting a nonzero polynomially bounded solution of zero flux is an eigenvalue. Then the singular spectrum on $I$ is pure point in the sense of spectral measures, and the absolutely continuous multiplicity is one almost everywhere there.

In particular [#124 §1](analytic-phase.md) would give these conclusions for **every phase** of the separated construction in #123. Almost every phase would have purely absolutely continuous spectrum on $I$. This needs neither the extra exclusion scheme in #124 §§2–3 nor any uniform estimate on eigenfunction centers across energies.

## Transporting the measure

Write $T_x$ for ordinary jet evaluation and $P$ for the spectral resolution. Put $A_x=T_xP(I)$, $M_x(S)=A_xP(S)A_x^*$ for $S\subset I$. Their traces on $I$ are bounded uniformly in $x$ since the graph norm controls the $H^3$ norm and jet evaluation on that space is uniformly bounded. Write $M_0=D\tau$, $\tau=\operatorname{tr}M_0$. For the fundamental matrix $\Phi(x,E)$ based at zero,
\[
 M_x(S)=\int_S\Phi(x,E)D(E)\Phi(x,E)^*\,d\tau(E).
\]
Indeed $T_xP(S)A_0^*=\int_S\Phi(x,E)\,dM_0(E)$. To verify this last identity, replace $P(S)$ by $H^kP(S)$ and insert $E^k$ on the right for every $k\ge0$. The two sequences of matrices solve the same companion integral equation with energy replaced by the forward shift, with identical initial data. Uniqueness follows in the weighted sequence norm of #119 on every finite spatial interval. Hence on the dense step functions of that representation, $A_x$ acts by integration against $\Phi(x,E)dM_0(E)$. Taking its adjoint gives the displayed formula.

Summing the trace at integer $x=j$ with weights $(1+|j|)^{-2}$ gives
\[
 \sum_{j\in\mathbb Z}(1+|j|)^{-2}
     \|\Phi(j,E)D(E)^{1/2}\|_{\rm HS}^2<\infty
 \quad\text{for }\tau\text{-almost every }E.
\]
Thus all vectors in the range of $D(E)$ give polynomially bounded solutions at once. Uniform transfer bounds on unit intervals give the same continuous-space assertion. Bounded changes to modified jets and the fixed exterior basis at a given energy preserve it.

## Singular and absolutely continuous parts

At $\tau_s$-almost every energy, #119 gives a nonzero flux-null vector in that range. By hypothesis these energies are eigenvalues. The point spectrum is countable by separability, so the singular continuous measure vanishes.

At any energy with two independent polynomially bounded solutions there is also a nonzero polynomially bounded null solution. Work in modified jets with constant flux matrix $J$ of signature $(1,2)$, and denote the two solutions by $a,b$. If their plane contains no null vector it must be negative definite. The vector
\[
              c=J^{-1}\overline{a\times b}
\]
is a third solution spanning its positive orthogonal complement. Indeed the transfer $P$ has determinant one by the traceless companion system and $P^*JP=J$, so the bilinear cross product transforms by $P^{-T}$ and the displayed vector transforms by $P$. Its growth is still polynomial. A constant linear combination of $a$ and $c$ is nonzero and null by conserved flux. This proves the assertion in both cases.

Consequently rank at least two at a transport-typical energy forces point spectrum, a Lebesgue-null exception. The multiplicity formula in #119 and the nonvanishing absolutely continuous channel of Part I finish the proof. No claim is made outside $I$.

[Finite check](../spectral/checks/check_flux_transport.py) tests the flux and exterior-product identities for a free transfer and a numerical cubic transfer. The spectral integral and the earlier drafts require independent proof review.
