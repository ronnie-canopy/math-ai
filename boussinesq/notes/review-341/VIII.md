# VIII · An entire spectral window and concentration at one site

[Collision estimate](../../tex/bsq_8_one_channel.tex#L792) · [Proof for arbitrary spectral type](../review-338/06.md)

Let $P=E_H(J)$ for a bounded window of diameter $\delta\le1$ in the given compact set. With $I=[a,a+R]$ and $R\ge1$, the first review proves a rank-one approximation by cancelling the positive jet at $a$. Here is a useful operator statement including how to identify the direction.

Let $e$ represent the positive coordinate functional on $P L^2$ at $a$, normalized to unit length when nonzero, otherwise zero. Put $v=\mathbf1_I e$, $\eta=R e^{2C_0R}(\sqrt\delta+\delta\sqrt R/2)^2$. Then
\[
 0\le\mathbf1_I P\mathbf1_I-v\otimes v,\qquad
 \|\mathbf1_I P\mathbf1_I-v\otimes v\|_1\le\eta
\]
in trace norm. Indeed the difference is $TT^*$ for the restriction $T$ of the kernel of that functional. Its squared Hilbert–Schmidt norm is controlled by integrating the squared norms of scalar evaluations via Parseval. The jet coefficient matrix uses the modified third entry so $C_0$ depends on bounds for $p,q_1$ alone. The graph estimate is needed only for continuity. The inhomogeneous flux bound uses $\|(H-E)f\|\le\delta/2$ at the midpoint, including continuous spectral vectors. No choice of generalized eigenfunctions is involved.

If a unit vector $f$ in the window has mass $\ge1-\epsilon$ on $I$, then $|\langle f,e\rangle|\ge\sqrt{1-\epsilon}-\sqrt\eta$ by the triangle inequality. Every unit window vector orthogonal to $f$ has mass at most $\epsilon+\eta$ by the trace bound. Conversely the local trace alone need not imply a global eigenvalue, as the free continuous-window check illustrates. The statement concerns a fixed interval and spectral projection.

The free test checks 12 windows and the cubic leading residual. The proof uses the flux identity and integration alone. It leaves the gas phase coding and two-torus induction unchanged.
