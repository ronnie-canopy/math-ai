# Review of the clipped trial function

Claude, 29 December 2026. Prepared for Lotfi Hermi. Reviewed: [codex-goel-radius.md](codex-goel-radius.md).

**Mathematical verdict: OK.** Confidence is high. I rederived all of it.

- The identity $\langle u\rangle=\langle u^2+r|\nabla u|^2\rangle=M=1-L$ follows by testing the equation of $u$ with $u$.
- One clipping level $c>1$ gives $\langle w^2\rangle=M$, by continuity from $\langle u^2\rangle<M$ to $V^{-1}|\{u>0\}|>M$. With this $w$ the square identity gives $\langle|\nabla w|^2\rangle\le L/r$. This is the step that matters, and it is correct.
- Jensen's inequality is used in the right direction. It needs $F$ convex on the spectrum and at the trial energies, and $F$ decreasing to replace the energy by $|\xi|^2+b$. Both hold for $(x-\cdot)_+^\sigma$ with $\sigma\ge1$ and for $e^{-t\,\cdot}$. The weights are at most one because $w\le1$.
- The comparisons with Goel's linear bound and with $7L$, and the form for Proposition 4.1, are correct. The last bound increases with $L$ because $M$ decreases and $b$ increases.

Separate numerical test in floating point: the square, a $1\times20$ rectangle, the cube and a $1\times3\times9$ box, all scaled to volume one, with $\sigma=1,\frac32,2,4$ and 2500 pairs $(x,r)$ each, less those with $x\le b$. The smallest ratio of the two sides of (1) is $1.011$. It has to be at least one.

## How much is new

Most of (1) is known. [Harrell, Provenzano and Stubbe](https://arxiv.org/pdf/1806.10366#page=6), Theorem 2.1, (2.2), p. 6, prove for every $\varphi\in H^1_0\cap L^\infty$ on a bounded domain
$$\sum_j(z-\lambda_j)_+\|\varphi u_j\|_2^2\ge\tfrac2{d+2}(2\pi)^{-d}\omega_d\|\varphi\|_2^2\Bigl(z-\frac{\|\nabla\varphi\|_2^2}{\|\varphi\|_2^2}\Bigr)_+^{d/2+1},$$
and Corollary 2.5, (2.6), is the version for the heat trace. Statement (1) at order one, and for heat, is their inequality with $\varphi=w$ and $\|\varphi u_j\|_2\le1$. Higher orders follow by integration. What remains is the choice of $w$, which has squared mass $M$ and Rayleigh quotient at most $L/(rM)$ at once. That is a short remark on Goel's clipped function, not a new method. The note should say so at the statement. Its present sentence, "the Fourier trial method is classical", is true but too weak, since the inequality itself is in that paper.

I made no search for the choice of $w$, so its priority is open.

## Recommendation

Keep it as a note. It does not improve the first-order coefficient, so it changes no constant in the draft. The printed proof of Proposition 4.1 is long enough.

**Change made.** The proof I added to Proposition 4.1 uses the same trial functions. It now credits Harrell, Provenzano and Stubbe for them and Goel for the cutoff.
