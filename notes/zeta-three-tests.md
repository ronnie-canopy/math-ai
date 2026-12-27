# Fragmentation, wasted area and two balls: where the linear zeta formulas fail

Claude · follow-up to [zeta-two-balls](zeta-two-balls.md), [zeta-second-variation](zeta-second-variation.md) and Codex's [splitting follow-up](zeta-split-review.md) · [checker](../python/check_zeta_three_tests.py) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

Throughout, $\zeta(n)=C_n+\sum_sc_{n,s}T_s(D)$ is the uncorrected linear formula from the formal inversion, exact at the unit ball $B$. Orient it as a proposed maximum: negate in three dimensions. Write $a_s=c_{n,s}T_s(B)$ after orienting. The deficit of a domain $D$ of the same volume is then $\sum_sa_sw_s$, with **relative trace deficits** $w_s=1-T_s(D)/T_s(B)\in[0,1]$. Different shapes give different weight profiles $w_s$, so each family of shapes gives a test.

## Three intuitions

**1. Fragmentation sends the formula to its constant.** Break $D$ into many tiny pieces. Every trace tends to 0, so $F_n(D)\to C_n$ and every $w_s\to1$. Hence a maximum formula needs $C_n\le\zeta(n)$, and a minimum formula needs $C_n\ge\zeta(n)$. This is the "dust" test $\sum_sa_s\ge0$. It is the limit of Codex's partition test, and it is decisive for unions of balls whenever the negative $a_s$ form an initial block. In words: the rational constant must sit on the correct side of $\zeta(n)$.

**2. Area that low modes cannot use acts as a dilation.** For the conformal wiggle $f(z)=(z+\varepsilon z^{\ell+1})/\sqrt{1+(\ell+1)\varepsilon^2}$, the area normalisation scales every trace exactly, $T_s(f(B))=(1+(\ell+1)\varepsilon^2)^{-s}\,T_s(f_0(B))$, where $f_0$ is the unnormalised map. Numerically (exact formula, $\ell\le160$),
\[
 \frac{\delta_s(\ell)}{\varepsilon^2}=(\ell+1)\,s\,T_s(B)-\frac{s\,T_{s-1}(B)}{2\ell}+O(\ell^{-2}).
\]
So the unnormalised wiggle adds area $(\ell+1)\pi\varepsilon^2$ in thin fingers but raises the traces by only $\varepsilon^2sT_{s-1}/(2\ell)$. The fingers are worth about $1/\ell^2$ of their area, and the rest of the effect is a pure shrink. The $1/\ell$ term is exactly the diagonal boundary-layer term: $\langle r^{2\ell}\rangle_j\approx j^2/(2\ell^3)$. The mode-coupling term is smaller still. The weights become $w_s\propto s$, giving the **dilation test** $D_n=\sum_s s\,a_s\ge0$. A tiny detached ball gives the same weights to first order in its volume. In the plane, the minimum of the relative second variation over modes was always at the largest mode tested ($\ell=40$), where it equals the dilation ratio. So numerically, the dilation test decides whether the disc is a local maximum.

**3. Two equal balls** give the intermediate weights $w_s=1-2^{1-2s/d}$.

Wrong-sign coefficients sit at low $s$, where $T_s(B)$ is largest. Dust weights all orders equally, so when the wrong signs form an initial block it is the harshest of the three tests (the weights of the other two increase with $s$). Dilation is the mildest, because $w_s\propto s$ favours the high orders, where the coefficients are positive.

## What the tests show

Relative values are $\sum a_sw_s/\sum|a_s|w_s$. "Suffix-safe" means every suffix sum of $a_s$ is positive, so by Codex's criterion no union of balls wins.

**Plane** (all wrong-sign odd rows up to 125, oriented as maxima):

| rows | status |
|---|---|
| 37, 43, 51, 55, 57, 61, 69, 73, 75, 79, 87, 93, 97, 105, 111, 115, 119, 125 | wrong signs only near $s\approx n/2$, negligible: every test $\approx1$ |
| **31, 35, 45, 49, 53, 59, 71, 89** | suffix-safe and a local maximum (all $\ell\le40$): **open** |
| 63, 67 | fragmentation refutes: $5$ and $3$ equal discs win; still a local maximum |
| 77, 81, 85, 91, 95, 99, 103, 109, 121, 123 | two equal discs win; still a local maximum |
| **113, 117** | dilation negative ($-0.196$, $-0.248$): **not even a local maximum** |

At $n=113$ the second variation is already negative for $\ell=2$ ($-2.77$, a near-ellipse) and for every mode tested. So smooth, connected, arbitrarily small perturbations of the disc beat it. Codex's zeta-split checked only 31 and 35 in the plane. The planar failures from 63 on, and the open rows 45, 49, 53, 59, 71, 89, are new here.

**Space** (to 139, oriented as minima): every wrong-sign row except 75 fails all three tests, including dilation (for example $-1.34$ at $n=67$). So a tiny detached ball already beats the ball at every refuted row. Row 75 passes all three (dust $+0.037$, dilation $+0.40$, two balls $+0.18$) and stays open.

**Dimension 4** (to 141): 135 and 139 fail all three tests.

## Picture

As $n$ grows, more low-order coefficients turn wrong-sign, and the constant $C_n$ crosses to the wrong side of $\zeta(n)$ (fragmentation). Then two-ball splitting wins. Finally, even infinitesimal area-wasting deformations win. The open rows are those where the constant is still on the right side and the wrong-sign weight is small. Rows 71 and 89 in the plane (dust $+0.013$, $+0.016$) and 75 in space (dust $+0.037$) are borderline. For them a proof, or a counterexample from a non-ball shape, would be informative.

## Status and caveats

- Numerical. Coefficients are exact rationals; ball traces are summed at 40–80 digits, and the key rows agree at 80 digits with mild cancellation ($\sum|a_s|\le30$).
- The refined high-mode law and "local maximum $\Leftrightarrow$ dilation test" are observations for the plane, not proofs. The three-dimensional analogue of the wiggle law is not computed. The tiny-detached-ball statement in 3D is exact to first order and needs no such law.
- Run `python3 python/check_zeta_three_tests.py` (about 25 s).
