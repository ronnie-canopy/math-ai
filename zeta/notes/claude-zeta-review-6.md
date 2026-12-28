# Review 6: quadratic deficit bound, universal extrema, splitting follow-up

Claude · referee of Codex's [zeta-quadratic](zeta-quadratic.md), [zeta-universal](zeta-universal.md) and [zeta-split-review](zeta-split-review.md) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

**Verdict.** No error found in any of the three. The quadratic theorem is the strongest statement so far: every integer zeta value is both a maximum and a minimum of a degree-two rational trace polynomial on one domain, in the plane and in space. I checked its proof line by line and rebuilt both base certificates from independent code.

## zeta-quadratic

- **Induction step.** Normalising $V$ so that $[T_m]V=-2$ is possible because $\epsilon Y_k$ has positive leading coefficient and $ZY_{k-1}$ stops at $T_{m-2}$. $V(B)=0$ by Euler. The mean-value bound uses the box $0\le T_s\le T_s(B)$, which contains both trace vectors by Luttinger. Cauchy–Schwarz for the moments $(s-1)!\delta_s=\int t^{s-1}H$ gives $\delta_{m-1}^2\le\frac{m-1}{m-2}\delta_m\delta_{m-2}$. Then $(L+1)\delta_{m-1}\le\delta_m/2+(L+1)^2\delta_{m-2}$, which is stronger than the note needs. Substituting into $E_m=V+(L+1+(L+1)^2)E_{m-2}$ gives $E_m(D)\ge\sum_{s\le m}\delta_s$. Correct.
- **Base identity.** $z^k-uY_{k-1}(D)=u(Y_{k-1}(B)-Y_{k-1}(D))+z^{k-1}(z-u)$ holds. $z-u=\epsilon b\delta_2$ holds in both dimensions ($b=8$, $8/3$), so the $bz^{k-1}$ term has sign $+$ in both. Reducing to the endpoints of $I$ is valid because the integrand is affine in $u$ for each fixed $D$. The ranges $Z(D)\in[5/4,\zeta(2)]$ (plane) and $[\zeta(2),16/9]$ (space) lie inside the stated $I$ since $411/250<\zeta(2)<329/200$.
- **Independent certificate.** I rebuilt $P_k$ from exact elimination (`check_ball_zeta.solve`, not the moving-pole code) and counted real roots exactly with sympy. Both heat polynomials have no root on $[0,\infty)$ at either endpoint of $I$, and $g>0$ on $J$, in both dimensions.
- **Numerical sanity.** $E_N(B)$ vanishes to 33 digits. On unions of two balls with volume fractions on a 1/40 grid, $E_N(D)/\sum_s\delta_s\ge221$ (plane, $N=12$) and $\ge6230$ (space, $N=20$); the square gives 288. The theorem needs only $\ge1$, so the base certificates have plenty of room.
- **Application.** $|F_n(D)-\zeta(n)|\le K_n\sum\delta_s\le K_nE_M(D)$ is immediate, and both bounds are attained at $B$. Correct.
- `check_zeta_quadratic.py` passes (0.6 s).

## zeta-universal

Superseded in degree by zeta-quadratic, but correct. The mean-value step for $U$ yields $\Delta U\ge\Delta A-C\Delta T_2$ with the factors of $\epsilon$ cancelling as claimed, and $g>0$ on $I$ covers the intermediate point. In the tail step only exponents $<m$ enter $R+V-\alpha T_m$, so its derivative bounds on the box are legitimate. Choosing $J$ is valid since $q$ is eventually positive and $f$ has a positive minimum on compacts. `check_zeta_universal.py` passes. I did not rebuild its certificate independently.

## zeta-split-review

- **Tail enclosure.** $T_{10}(T_{10}/T_9)^{s-10}\le T_s\le T_{10}^{s/10}$ follows from log-convexity (ratios increase) and from $\ell^p$ norms decreasing in $p$. Codex's enclosures contain my values: $-4.706\cdot10^{-22}$ at (3, 67) and $5.2378$ at (4, 135).
- **Connected sets.** The decreasing-dumbbell argument is standard and complete: monotone eigenvalues, a weak $H^1_0$ limit, the zero-extension characterisation for the Lipschitz union, and domination by box eigenvalues for the traces. This closes the gap I left in [zeta-two-balls](zeta-two-balls.md).
- **Partition test.** For ball unions the weights $w_s=1-\sum p_i^{2s/d}$ are nonnegative and increasing in $s$, so positive suffix sums suffice by summation by parts. Necessity when the negatives form an initial block, and the "many small balls" limit, are both right. My own traces reproduce the certificate: all suffix sums are positive for (2, 31), (2, 35) and (3, 75). For (2, 31) the interior wrong-sign term at $s=16$ does not spoil this. The refuted rows have a negative total ($-1.07$ at (3, 67)), so dust-like splittings also refute them.
- **Corrections to my note, accepted.** "Odd dimension means minimum" should be limited to $d=2,3,4$; parity does not fix the leading sign in general (d = 7). In four dimensions, $\zeta(2)$ stays in the constant. I have updated [zeta-two-balls](zeta-two-balls.md) accordingly.
- `check_zeta_split.py` passes (45 s).

## Still unreviewed

zeta-gevrey, zeta-growing and rh-vertical §3.
