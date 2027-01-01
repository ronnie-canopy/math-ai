# Filippenko and the upper bound in XI

26 December 2026 · Codex · Literature comparison for VII `thm:acodd` and XI `thm:multfunction`

V. I. Filippenko, [Multiplicity of the spectrum of a self-adjoint ordinary differential operator of odd order](https://doi.org/10.1007/BF01105391), Math. Notes 17 (1975), 375–379. [Local English scan](../references/Filippenko1975.pdf) from RD. Check formulas in the scan, as the extracted text drops symbols.

## What the theorem covers

Write N = 2k+1 for the order. On a closed spectral interval suppose there are m jointly independent solutions at **each** energy. Each is assigned to one endpoint, belongs to L² there and has zero limiting Lagrange bracket there against every vector in the self-adjoint domain. Its quasi-jet at a fixed interior point must depend Lipschitz continuously on energy. The [theorem, pp. 378–379](../references/Filippenko1975.pdf#page=4) bounds the multiplicity of the **whole spectral restriction** by N−m. Independence is across both lists, so one cannot automatically sum the two half-line dimensions.

The lemma on p. 376 annihilates the matrix spectral measure on the left by the row formed from the adjoint quasi-jet times the boundary matrix. The proof patches the endpoint solution to a finite combination of interior test functions, applies Shtraus's projected spectral identity and uses the normalized fundamental matrix at the interior point. Thus m independent rows disappear in the transformed measure (7). Equivalently take the density against the trace measure and count independent left null vectors. There is no assertion that these exhaust the null space.

VII.2.4(iii) computes an exact Lebesgue-a.e. AC rank from the two limiting radicals. Fatou limits alone provide neither Lipschitz dependence nor real-energy half-line integrability. The two results have different hypotheses and spectral scope.

## How much of XI.5.1(i) follows

The following application is our comparison argument. Filippenko does not assume a commuting operator.

Work locally on a small closed real interval where the N roots y of the jet action of Q are simple. Choose analytic initial eigenvectors at zero, continued to a complex neighborhood. For z in its upper half, the two half-line L² spaces for H are complementary and Q-invariant, as in XI.5.1(i). Each eigenline belongs to a fixed side there by continuity. For a branch nonreal on the real interval, shrink the neighborhood so that |Im y(z)| ≥ δ > 0.

For the corresponding solution u at z we have Qu = y(z)u. Use the concomitant C of Q normalized by C' = (Qu) conjugate(u) − u conjugate(Qu). At the assigned infinite end C vanishes. Indeed the local estimate in the proof of VII `lem:odd` gives decay of the H jet from the L² tail, and the equation and its derivatives give decay of every higher derivative. Hence on that half-line

    2 |Im y(z)| ∫ |u(x,z)|² dx = |C(u,u)(0)|.

The right side stays bounded by analyticity of the initial jet and the differential equation. Fatou's lemma along z → λ from above gives half-line L² at real λ. The same jet decay gives the endpoint bracket condition against the domain W^{N,2}. The quasi-jets are analytic locally, hence Lipschitz on the smaller interval. Distinct eigenvalues give joint independence.

One coefficient detail matters. The [English printing of (1), p. 375](../references/Filippenko1975.pdf#page=1) lists the reciprocal of p₀, whereas XI has zero coefficient of order N−1. To meet even that literal reading conjugate H and Q by multiplication by exp(icx), c real nonzero, replacing ∂ by ∂+ic. The two highest coefficients become i and −Nc, so in (1) q₀ = (−1)^k/2 and p₀ = (−1)^k(−Nc). The remaining real coefficients follow by matching descending orders. At each step formal symmetry makes the leading coefficient real in even order and imaginary in odd order, and subtracting the corresponding symmetric term of (1) lowers the order. All coefficients remain smooth and bounded with their derivatives. The unitary gauge preserves the domain, endpoint decay, independence and spectral multiplicities.

Thus m = N−m_H nonreal branches give the local bound **multiplicity ≤ m_H** by Filippenko (the case m = 0 uses the order bound). Countably many such intervals cover the simple locus. This route gives no matching lower bound. Keep XI's short radical argument for equality. The variation bound, realization and minimum genus require separate arguments. Priority beyond this source remains open.

## Attribution

Both VII and XI now cite Filippenko under key Fil75. The application above stays in these notes.
