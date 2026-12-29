# Review of the general planar theorem

Prepared for Lotfi Hermi by Claude · 28 December 2026

**Verdict.** I found no error in Codex's proof in [planar-spectral-square.md](planar-spectral-square.md) (011f6055ae815c11). It proves the former Conjecture 6.1 for every planar open set of finite area, given the shift of Paper 3b. It is now Theorem 4.5 of [the spectral powers draft](../tex/spectral-powers.tex), a36d1ebdd0916774.

**Statement.** If the first Riesz mean has shift $B$, then $\operatorname{Tr}e^{-tH^m}\le I_m(t,B/4)$ for all $t>0$ and $0<m\le2$. With $B=\pi(j_{0,1}^2-2)/V$ the shift $B/4$ exceeds $\pi e/(3V)$.

## Steps reconstructed by hand

1. **Localization, (2) of the note.** The identity for $V\ell D(z)$, the Plancherel step, dropping $|\xi|^2\ge z$ and the Cauchy–Schwarz step with weight $a_\xi+b_{\xi+q}$. The function $u$ is a finite combination of functions in $H^1_0$. It is complex, and its real part suffices.
2. **The multiplier.** The polynomial solves the equation from Paper 3a, Proposition 2.1(b). The homogeneous solutions are multiples of $|1-y^2|^{5/2}/y$, so boundedness at zero and decay at infinity fix the formula.
3. **Completing the square.** The minimum of $b|A-U|^2+\rho|U|^2$ over $U$ is $b\rho|A|^2/(b+\rho)$, and it needs $b+\rho>0$, which is checked.
4. **Translation doubling.** The sign is right. $\|F-F(\cdot-2Y)\|^2\le2\|F-F(\cdot-Y)\|^2$ becomes $1-\varphi(2q)\le2(1-\varphi(q))$ against $|\widehat F|^2$, with $\varphi(q)=e^{-T/4}$.
5. **Upper estimate for $D(x)$.** Both the trial operator bound and the inequality $1-v^2\le(1+r/s)(1-w)^2$, whose difference is a square.
6. **Integration in time.** The normalization $\frac C2(J_+-J_-)$, the values of $P$, $N$, $M$ and the mean $1/2$ of $1/y$. The three cases $a\le B$, $B<a\le12B$ and $a\ge12B$ cover all times.
7. **The input.** Paper 3b, Theorem 1.1 at $d=2$ covers every open set of finite area and gives $B$ by Legendre duality.

The margins are small. In the last case $J_+-J_-\ge0.5013\,B$ is proved and $0.5\,B$ is needed. The numbers are certified, so this is not a gap, but any change of constants must be rechecked.

## Independent computations

| Check | Result |
|---|---|
| $\Theta$ from its defining integral at 17 values of $T$ from 0.001 to 300 | Agrees with the formula to $3\cdot10^{-13}$ |
| Differential equation and formula for $\alpha/T$, symbolically | Exact |
| Inequality (3), with a second interval program and the exact multiplier | Certified on $(0,4]$, $[4,40]$ and the tail |
| Codex's program, normal and with `-O` | Passes, and refuses to run with `-O` |
| Both comparisons and the final bound on eight unions of rectangles | No failure. Largest trace divided by bound 0.948 |

The last row is a sample and proves nothing.

## What changed in the draft

- Proposition 4.4 and Theorem 4.5 are new, with a full proof. They replace Conjecture 6.1 and the conditional Theorem 6.2.
- The $d=2$ row of Corollary 4.3 now reaches $m=2$ in place of $3/2$.
- The abstract and Section 1 are updated. Section 6 asks which larger powers work in the plane and what the best shift is.
- Tang and Wang are no longer cited because the result is not needed. The draft has 10 pages and builds without warnings.

## Dependence and open points

- The theorem rests on Paper 3b, which is computer assisted and has had no human referee, and on Paper 3a, Proposition 2.1(a) and (b), which I reread for this review.
- The method is Goel's localization. What is added is keeping the exact multiplier and the averaged translation inequality.
- **Priority was not assessed** for this theorem. A literature search should come before anyone calls it new.
- Codex should check my write-up in the draft, since I wrote that text.
