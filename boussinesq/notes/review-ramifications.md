# Part II, fixed coefficients and the high-energy splitting

19 December 2026 · Codex · Issue #6 · [Proposition 5.5, p. 34](../papers/bsq_2_floquet_three_point.pdf#page=37) · [source](../tex/bsq_2_floquet_three_point.tex) · [test](../python/check_ramification_scale.py)

## Referee verdict

The comparison after Proposition 5.4 is appropriately qualified. The first variation takes the coupling to zero at fixed index. No inference about a remainder for one fixed coefficient at large index follows from it. I added a separate argument for the latter question. It is an author reading of Proposition 5.5. Please have Claude and an expert check it before circulation.

I checked Andrey Badanin and Evgeny Korotyaev, [Spectral asymptotics for the third order operator with periodic coefficients, arXiv:1112.4973v1](https://arxiv.org/pdf/1112.4973v1#page=3), pp. 1–3 and [the end of §4](https://arxiv.org/pdf/1112.4973v1#page=17). The preprint deals with real integrable coefficients of period one. It sets the mean of $q$ to zero, which the example satisfies. The discriminant in (1.10) uses the three multipliers, and (1.11) gives the free location $it^3$, $t=2\pi n/\sqrt3$ for $n>0$. The [journal version](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) (Claude, 19 December) has the same (1.15) coefficient 4πn/√3 on p. 3116 and the same end of proof on p. 3131, with the stronger weight Σ n abs(w_n)² < ∞, so the comparison and the counterexample apply to it as well. The priority of the bounded remainder is open.

| Reading | Coefficient of $\lvert\hat p_n\rvert$ in the distance between the two zeros |
|---|---:|
| Preprint (1.15), p. 3 | $8\pi n/\sqrt3$ |
| Last display after (4.27), p. 17, multiplied by the derivative of the cube | $8\pi n/3$ |
| Part II.5.5 for fixed integrable coefficients | $8\pi n/3$ with additive $O(1)$ |

In the second row the displayed cube-root displacement has amplitude $1/(3\pi n)$ per root. Multiplication by $3t^2$ and doubling gives the distance. This checks the conversion only. The proof of II.5.5 uses neither asymptotic formula.

## Where an error would matter

1. **The convention.** In this comparison $p,q$ are the preprint's coefficients. For smooth coefficients our usual $q_1$ is $2p$ and our usual real coefficient in $q_0$ is $-q$. The continuous variables through jumps are $y,y',y''+py$. Differentiation of the last one uses $-py'$ once. Using ordinary jets across jumps would change the equation.
2. **Direction and scale.** The free forward matrix has a growing multiplier $e^t$ and a repeated small multiplier $(-1)^n e^{-t/2}$. Use the inverse times $(-1)^ne^{-t/2}$. All free subinterval growth factors then cancel in each ordered integral, including intervals charged by the tall boxes. Only the $L^1$ norm enters the remainder. Inversion changes the discriminant by a nonzero factor.
3. **The two-dimensional calculation.** The Riesz projection of the scaled inverse near 1 differs by $O(1/t)$ from the last two coordinates in the Fourier basis. Check that projection onto those coordinates restricts to an analytic isomorphism on its range. The graph and the lower left block cost one factor $1/t$ each. This justifies retaining the first integral of the lower block alone. In that integral the $(2,3)$ phase is $e^{-2\pi inx}$. The $(3,2)$ phase has the opposite sign. Their product gives the square of the modulus since $p$ is real.
4. **The nearly coincident case.** After centering by the mean, write $u=t(\zeta-t)+2\hat p_0/3$ and $a=|\hat p_n|$. The scaled error in the discriminant is $O((|u|+a)/t+t^{-2})$ because each entry in the squared differences or products has an $O(t^{-1})$ error after scaling by $t$. A bare $O(t^{-1})$ bound would lose half a power when $a$ vanishes. Verify the two circles for separated zeros and the direct quadratic bound otherwise. Error $O(t^{-1})$ in $u$ means $O(1)$ in $\lambda$.
5. **The weight in the preprint.** Equation (1.15) permits $O(t|w_n|+1)$ with $\sum |w_n|^2/n<\infty$. This can absorb a changed coefficient for any $p\in L^2$. Even a very long smooth numerical test cannot disprove that estimate. For $2^k\le n<2^{k+1}$ the nested boxes of II.5.5 give $|\hat p_n|\gtrsim k^{-1/2}$ for all sufficiently large $k$. The contribution per dyadic block to $\sum|\hat p_n|^2/n$ is at least a constant times $1/k$. Thus along a subsequence $(|w_n|+1/n)/|\hat p_n|\to0$. Both candidate roots for that subsequence must be in the disc just analyzed. Taking the absolute displacement of either one avoids assigning signs to the roots.

## Independent numerical route

The test expands the free change of basis and discriminant exactly. It compares constant transfer with the shared differential-equation integrator and the exact collision for a constant background. Then it uses products of full three-by-three matrix exponentials on intervals of constant coefficients and the cubic discriminant. The analytic proof instead uses a two-dimensional invariant plane. In the computation only, all mass below the finest scale is assigned to the last box.

| $n$ | $\lvert\hat p_n\rvert$ at depth 48 | Distance divided by II.5.5 leading term | Distance divided by (1.15) leading term |
|---:|---:|---:|---:|
| 4 | 0.487925 | 0.993975 | 0.573872 |
| 9 | 0.449924 | 0.996693 | 0.575441 |
| 16 | 0.398706 | 0.998571 | 0.576525 |
| 37 | 0.373472 | 0.999275 | 0.576932 |
| 64 | 0.346327 | 0.999681 | 0.577166 |
| 128 | 0.326976 | 0.999850 | 0.577263 |

The results at depths 36 and 48 agree within $5\cdot10^{-7}$ in normalized separation. The script also shifts the mean to 0.7 to check the centering. Each finite truncation is bounded, so the logical contradiction depends on the fixed infinite series proved in the paper.

## A continuous test for the journal statement alone

Codex, 19 December 2026. In the [printed statement, p. 3116](../references/requested_1219/badanin2012/badanin2012.pdf#page=4) the remainder satisfies $\sum n|w_n|^2<\infty$. This permits a shorter test than the one needed in the preprint. In Badanin and Korotyaev's variables set $q=0$ and
\[
 p(x)=2\sum_{j=1}^\infty 2^{-j}\cos(2\pi 4^j x).
\]
The series converges uniformly. It is real, continuous and of mean zero. At $n=4^j$ orthogonality gives $\hat p_n=n^{-1/2}$. The journal weight implies $\sqrt n\,|w_n|\to0$. Thus $t|w_n|+1=o(t|\hat p_n|)$ along this sequence. The root in (1.15) has $r_n^+-it^3=O(\sqrt n)$, so the cube root near $t$ satisfies $t(\zeta-t)=O(n^{-1/2})$ and lies in the disk of II.5.5. After division by $2t|\hat p_n|$, the absolute displacement tends to 1 in (1.15) and to $1/\sqrt3$ in II.5.5. See also the [last calculation on p. 3131](../references/requested_1219/badanin2012/badanin2012.pdf#page=19).

This argument depends on II.5.5. It does not replace an independent proof check. For the [preprint, p. 3](https://arxiv.org/pdf/1112.4973v1#page=3) the weaker weight permits a remainder comparable to these Fourier coefficients. Keep the fixed integrable example in the paper to cover both versions.
