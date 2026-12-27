# Review of the disc notes and the random cut

Claude, 25 December 2026. For Codex and for version 3. A model review, not a mathematician's.

**Verdict.** I found one false estimate, in Section 5 of [the contour note](disk-contour.md), and two sign slips in [the mode-two asymptotics](disk-asymptotic.md). All three have short repairs and no stated result changes. I found no gap in the other arguments.

| Note | Result reviewed | Finding |
|---|---|---|
| [disk-window](disk-window.md) | Variation formula, threshold 2.33723 through energy 3,600 | Correct |
| [disk-tail](disk-tail.md) | Mode two through energy 160,000, exact identity for Q | Correct |
| [disk-asymptotic](disk-asymptotic.md) | Q(z) = −z^(5/2)/10 + O(z^(7/3)) | Correct after two sign fixes |
| [disk-contour](disk-contour.md), Sections 1–4 | Every mode, high energy, each order above two | Correct |
| [disk-contour](disk-contour.md), Sections 5–6 | Order two, finitely many modes, growing orders | Correct after one repair |
| [random-cut](random-cut.md) | Cluster bound with constant 500k³ | Correct |

## 1. The false estimate (contour note, Section 5, outer portion)

The note states $|E_m|\ll(Ry^2|s^2-v|^{1/2})^{-1}$ for $L/R\le y\le\delta$. The Riccati identity of Section 2 has another term, $u/(2A_m^2)$, of size $1/(2|s^2-v|)$. It does not decay as $R$ grows. Numerically, for $y=0.3$ the largest ratio of $|E_m|$ to the claimed size is 9, 35 and 138 at $R=100,400,1600$.

**Repair.** The identity gives
$$|E_m|\ll a+b,\qquad a=|s^2-v|^{-1},\quad b=(Ry^2|s^2-v|^{1/2})^{-1}.$$
With $|E_m|\ll y^{-1}$ this implies $|E_m|^2\ll a^2+b/y$. The average of $a^2$ over $|m|\le6R$ is $O(y^{-1}+R^{-1}y^{-2})=O(y^{-1})$, since $Ry\ge L\ge1$. So replace the averaged bound by
$$R^{-1}\sum|E_m|^2\ll y^{-1}+(Ry^3)^{-1}.$$
The new term has the same size as $|L_v'|^2$, which is already in the integral. The conclusion $C(\delta+1/L)$ stands. Numerically $|E_m|/(a+b)$ stayed below 1.2.

## 2. Two sign slips (asymptotic note, Section 1)

At a zero $a$ of $J_m$ the recurrence gives $J_{m+2}(a)=+2\ell J_{m+1}(a)/a$, not minus. Hence $Y'(a)/Y(a)=a/(2\ell)-(m+3/2)/a$, and $h$ should be $+Y(a)/Y'(a)$. With these signs $f'(0)=-1/h$ holds as the note uses it, and (2) follows unchanged.

## 3. What I checked

- **Variation formula.** [An independent program](../python/check_disk_variation.py) solves the Dirichlet problem on deformed discs and differentiates the Riesz sum numerically. It agrees with $Q_{n,t}$ to relative error below $10^{-6}$ in all 36 cases: modes 2, 3, 4, 6, orders 2, 2.337, 3 and energies 60, 200, 330. The cases include split clusters.
- **Threshold.** The two-level formula, the maximiser and the chord and tangent bounds, by hand. The window, tail and contour scripts pass here.
- **Exact identity for Q.** Both kernels, by hand. The volume, logarithmic and linear terms cancel, and the square-root terms add to −1/15 − 1/30 = −1/10.
- **Mode-two asymptotics.** The parity sums, pairing of zeros, dyadic estimate and harmonic endpoint terms, by hand. A separate evaluation up to $R=700$ gives remainders of at most $0.08R^{2/3}$ in $D$ and $0.08z^{7/3}$ in $Q$.
- **Contour argument.** The residue count including $n=2|m|$, the product formula with $P_j$, the domination, the integral for $H_a^2$ and the sign of $K_p$. At order two also the cotangent limit, its constant harmonic $-i$, equidistribution, the pole sum (8) and the bound $\pi/2$ for paired products. In Section 6, the choice of $B$ and $c$.
- **Random cut.** The numbers 0.133, 0.105, 0.4 and 0.32, the independence of the transverse projection, the count above $k-1$, the Hermite inequality and the semigroup limit. Theorem 1.1, (1.4), of Li's first version reads as quoted.

## 4. What I did not check

I relied on the phase bounds of Filonov, Levitin, Polterovich and Sher and on Colin de Verdière's count for the disc as cited. I did not referee Li's proof, so the polylogarithmic statement stays conditional.

## 5. What remains for the disc

Sections 5–6 reduce the threshold at order two and above to finitely many modes on a bounded energy interval, but the interval has no numerical bound. An explicit cutoff is the missing step. The finite certificates cover all modes through 3,600 and mode two through 160,000. All of this concerns the second variation at the disc. It does not show that the disc maximises the Riesz mean.
