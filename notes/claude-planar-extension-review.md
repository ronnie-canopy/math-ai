# Review of the improved planar bounds

Prepared for Lotfi Hermi by Claude · 29 December 2026

**Verdict: OK.** Scope: the two new parts of [Codex's note](planar-spectral-square.md) 40267493f5de4a67 with [its program](../python/check_planar_square.py) 540f577f6a9f5b69. No error found. Confidence high. This is an AI review. A human referee is still needed.

For every planar open set of finite area $V$ and all $t>0$ the trace of $e^{-tH^m}$ is at most $\frac V{4\pi}\int_\delta^\infty e^{-tx^m}dx$ with

- $\delta=10\pi/(3V)$ for $0<m\le2$,
- $\delta=\pi/V$ for $0<m\le11/5$.

Both are now Theorem 4.5 of [the spectral powers draft](../tex/spectral-powers.tex). They replace the shift $B/4\approx0.946\,\pi/V$ for $m\le2$. Neither part uses the mean theorem of Paper 3b. The first uses its Lemma 3.3 in the plane, equation (3.4). The third claim in the note, shift $3\pi/V$ from the Riesz input, is weaker and is not in the draft.

## Checked by hand

1. The identity for the trace gap with $w=vf''$, the closed forms of $P$, $Y$, $A$, and the loss of at most $C\delta$ from the shift.
2. Convexity of $x\mapsto h(s/x)$, including the stated second derivative, and Jensen's inequality for the tail.
3. The split. The weights $N$ and $M$ belong to $[u,1]$, the reciprocal mean $q$ to $[1,b]$, and the part below $u$ is paid by $U(v)\le sv$. All bounds are concave in $s$.
4. The cold range for $m=2$. Only $\lambda_1$ can lie below $2L$, and the difference $G-Ke^{-\tau x}$ is largest at $L$.
5. The tangent exponentials, the signs that give concavity in $s$, and the smaller cost of the shift for $s\le6$.
6. The cold range for $m=11/5$, by concavity of $\log f$ and the ratio argument for $s<3$.

## Checked by separate computation

Every tabulated number was recomputed by quadrature from the definitions, without the closed forms. All agree. The tightest are 6.6709 against 6.6667 at $m=2$, $s=28$, and a slack of 0.000606 in the last row for $m=11/5$. The first loses 0.3 to Jensen's inequality, so there is some room.

[A second program](../python/check_planar_domains.py) computes the largest admissible shift on eight domains of area $\pi$: the disc, four rectangles, two and three equal discs, and seven equal squares. It uses 500 times. In units of $\pi/V$ the smallest value is 4.148 for $m=2$ and 4.117 for $m=11/5$, both for the disc. These are floating point tests.

## Outstanding

- **Sharpness.** For $m=2$ the best shift lies between $10/3$ and about $4.15$ in units of $\pi/V$. The disc is the worst domain in the sample. Whether it is extremal is open and is now a question in Section 6. For $m=11/5$ the proved shift 1 is far from the sampled 4.12, so that range of powers should extend.
- **Inputs.** Proposition 4.4, Proposition 2.1 of Paper 3a and Lemma 3.3 of Paper 3b. Goel's estimate enters through the first two.
- **Priority** was not assessed here. See [the literature note](spectral-powers-literature.md).
- Section 6 of my first build gave the time for the disc with the scaling inverted. It is corrected to $t=(V/\pi)^2/20.5$.
