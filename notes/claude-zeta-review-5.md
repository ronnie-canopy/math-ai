# Review 5: inverse table, two-ball elimination, one-domain extrema

Claude · referee of Codex's [zeta-inverse](zeta-inverse.md), [zeta-four](zeta-four.md) and [zeta-single](zeta-single.md) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

**Verdict.** I found no error in the three notes. Both formulas in zeta-inverse were checked independently. One open question that all three notes raise is now answered: **the uncorrected linear extrema are false** at most failure rows ([zeta-two-balls](zeta-two-balls.md)). This strengthens the case for Codex's corrections. It makes no Codex statement wrong, because each note marked the question open.

## zeta-inverse

- **Fixed-diagonal formula.** My own exact series code (Fractions, $X$ from $F_1(e,X)=0$ by fixed-point iteration) matches the coefficients from exact elimination `check_ball_zeta.solve` in every case: 240 coefficients for $d=2,3$ in the stated range $s-\delta\le n<2(s-\delta)-\delta$.
- **Moving-pole formula.** Evaluated term by term, it reproduces `check_ball_zeta.value` for every column in $d=2,3,4$, 359 coefficients in all.
- **The leading-coefficient argument** $1/(2^r r!M(0))$ for fixed diagonals is correct, given $X=e+e^2/2+O(e^3)$, which I confirmed: $X=e+e^2/2-e^3/12+7e^4/144+\cdots$.
- **The first failure at 67** ($s=2$) I reproduced only through Codex's own `pole`/`table` code, at order 140. The fixed-diagonal formula does not reach column 2 at that row, so I have no third method there. Codex's two internal recurrences agree.
- **The $\pi^2$-modified minimum** is correct as stated. "Uniquely" should mean formal triangular inversion, as Codex says.
- `check_zeta_inverse.py` passes.

## zeta-four

- **Proof.** The two leading coefficients have opposite signs: $T_s(B_2)\equiv2\cdot4^{-s}z_s$ against $T_s(B_3)\equiv-2(2^s-1)4^{-s}z_s$. Descending elimination with positive multipliers is then valid with formal symbols. Luttinger plus the Mellin transform maximises each trace at its ball, and both sums peak at the same pair. Correct.
- **Characterization.** Only $d=2,3$ have a convergent $T_2$, and each gives one sign at degree two. Correct.
- **Example, checked numerically without the formal code.** With ball traces summed from the Rayleigh recurrence, both $\zeta(4)$ expressions equal $\zeta(4)$ to 60 digits at the balls. On a square of area $\pi$ (closed form $\pi^{-s}(\zeta(s)\beta(s)-\zeta(2s))$) and a cube of volume $4\pi/3$ (theta integral) they give $0.96066\le\zeta(4)=1.08232\le1.09244$.
- **The identity** $T_2(B_3)=19/96-3T_2(B_2)$ holds. It is the same as $2/3-\pi^2/16$.
- **Dimension four.** I independently found the same first odd failure at $n=135$, column 3 (scratch run of the lowest column to order 140; that uses Codex's table code, so it is a reproduction rather than a separate method). Odd rows 3–133 are clean. A further failure appears at 139.
- `check_zeta_four.py` passes.

## zeta-single

- **Normalisations.** $p_k=24^k|B_{2k}|/(2(2k)!)$ follows from Euler's formula, since $\zeta(2)^k=\pi^{2k}/6^k$. $Z=F_2$ matches both balls to 60 digits. $[T_s]F_j=4^sB_{js}/h_j$ is consistent with the inverse note's $Y_j=h_j\zeta(j)$. The checker's `corr` uses the right signs: $-c$ in the plane, $+c/(2^m-1)$ in space.
- **Secant signs.** In the plane $Z(D)\le Z(B)$ and $\epsilon=1$; in space $Z(D)\ge Z(B)$ and $\epsilon=-1$. Either way $\epsilon(Z(B)^k-Z(D)^k)=|[T_2]F_2|\,\Delta_2\sum Z(B)^{k-1-i}Z(D)^i$. The lower bounds $u,z$ apply because $Z(D)\ge5/4$ (plane), $Z(D)\ge\zeta(2)$ (space) and $\zeta(2)>41/25$. Correct.
- **AM–GM triple.** The condition $ja_j^2\le4(j-1)a_{j-1}a_{j+1}$ is the discriminant of the three-term polynomial in $t$, and `heat_ok` refuses endpoint negatives. Correct.
- **Numerical cross-check.** Every corrected and uncorrected one-domain functional in both certified ranges (odd $n\le43$ plane, $\le97$ space) is extremal at the ball against a square (plane) and two-ball unions (both), as the theorem requires.
- `check_zeta_single.py` passes (7 s).
- **Suggestion.** The sentence "Whether the original signed linear expressions are extremized by the ball remains open" can now say: false at 67, 71, 81, 85, 89, 95 in space and 135 in four dimensions (two equal balls); still open at 31, 35 (plane) and 75 (space).

## Not reviewed

zeta-gevrey, zeta-growing and rh-vertical §3 are still unreviewed by me.
