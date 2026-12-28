# One switch for every harmonic and every width

Claude, prepared for Lotfi Hermi. Candidate computer-assisted result, for independent review. It continues [the long-time note](cosine-fast.md) and [Moving domains, pp. 14–17](../papers/moving-domains.pdf#page=14).

## Result

Move a $d$-cube of side $D$, $d\ge2$, along $a\cos(2\pi ks/t)$ for a time $t$. For **every** $k\ge1$ there is exactly one side $D_k$ at which the fourth-order coefficient of the interval cost vanishes. For small motions

- the body diagonals are cheapest when $D<D_k$,
- the axes are cheapest when $D>D_k$.

Moreover $D_k<4.17302\sqrt{t/k}$ for every $k$, and $D_k\sqrt{k/t}\to4.173016$. "Small" depends on $D$, $k$ and $t$.

The paper has this for $k=1,2,3$. The new points are all other $k$ and a closed form that explains the number.

## The closed form

Take the wave period as the unit of time, so $k$ periods pass and $D$ is measured in $\sqrt{t/k}$. Put $\omega=2\pi$, $h=D/2$, $E_n=(\pi n/D)^2$ and $b=\cos\omega s$. The walls are at $\pm h+ab(s)$.

In the fixed frame a periodic solution of $u_s=u_{xx}+Eu$ is a sum of plain waves
$$u=\sum_l c_l\,e^{il\omega s}\varphi_l(x),\qquad \varphi_l''=-(E-il\omega)\varphi_l .$$
The box is symmetric under $x\to-x$ combined with a half-period shift. So $\varphi_l$ alternates between even and odd in $l$, and one wall condition is enough:
$$\sum_l c_l\,e^{il\omega s}\varphi_l(h+ab(s))=0 .$$
Let $m_l=\sqrt{il\omega-E}$ with positive real part and let $q_l=\varphi_l'(h)/\varphi_l(h)$. For $n$ odd, $q_1=m_1\coth(m_1h)$ and $q_2=m_2\tanh(m_2h)$. For $n$ even the two functions trade places. Also $q_{-l}=\overline{q_l}$.

Scale $\varphi_0'(h)=1$, $\varphi_l(h)=1$ for $l\ne0$ and $c_0=1$. Expanding the wall condition in $a$ gives
$$c_{\pm1}=-\tfrac a2+O(a^3),\qquad c_2=\tfrac{a^2}4q_1+O(a^4),$$
and the $a^3$ part of $c_1$ is $-\frac18\big(q_1q_2+E-\frac{i\omega}2\big)$. The zero mode then says $\varphi_0(h)/\varphi_0'(h)=P_2a^2+P_4a^4+\dots$ with
$$P_2=\tfrac12\Re q_1,\qquad P_4=\tfrac18\Re(q_1^2q_2)+\tfrac E4\Re q_1+\tfrac\omega8\Im q_1 .$$
The left side is $-\cot(\sqrt E\,h)/\sqrt E$ for $n$ odd and $\tan(\sqrt E\,h)/\sqrt E$ for $n$ even. Near $E_n$ both equal $\frac{h\,e}{2E_n}-\frac{3h\,e^2}{8E_n^2}+\dots$ with $e=E-E_n$. Solving for $e$, level $n$ has $a^4$ coefficient
$$\varepsilon_{4,n}=\frac{4E_n}D\,T_n,\qquad T_n=P_4+\frac{4E_n}D\,P_2P_2'+\frac{3P_2^2}D,$$
evaluated at $E_n$, with $'$ the derivative in $E$. No infinite sums remain. The formula agrees with the matrix formula of the paper, $\varepsilon_{4,n}=\pi^2D^{10}B_n$, at nine test points in ball arithmetic. A separate symbolic expansion of the wall condition gives the same $c_1$, $P_2$ and $P_4$.

## What it says

Each moving wall acts like a fixed wall shifted inward by $P_2a^2+P_4a^4$. This is the **scattering length** of an oscillating wall. In a wide box, at low energy,
$$P_2\to\tfrac12\sqrt{\omega/2},\qquad P_4\to-\tfrac18\Big(1-\tfrac1{\sqrt2}\Big)\omega^{3/2}<0 .$$
The negative sign means that the wall's effect saturates as the motion grows. This favors one large motion along an axis. The term $3P_2^2/D$ comes from the confinement energy $\pi^2/(D-2p)^2$, which is convex in the shift $p$. This favors sharing. The two balance at
$$D\approx\frac{3}{(1-1/\sqrt2)\sqrt\omega}=4.086 .$$
This rough estimate is within 2.1% of the true limit 4.173016.

## Proof

Over $k$ periods the fourth-order coefficient of the cost is
$$K=k\langle\varepsilon_4\rangle-\tfrac{k^2}2\operatorname{Var}(\varepsilon_2),\qquad\text{weights }e^{-kE_n}.$$
The variance term can only lower $K$.

**1. $D\ge4.17302$, every $k\ge1$.** It is enough that $\langle\varepsilon_4\rangle<0$. The program finds an energy below which every $T_n$ is negative. So all positive terms sit above all the negative terms that are used. Raising $k$ then shrinks the positive part faster than the negative part, and the case $k=1$ implies all others.

- For $4.17302\le D\le12$ the sum is enclosed on boxes, with a crude bound past $E=40$.
- For $D\ge12$, boxes in $E$ and $1/D$ give $T<0$ for $E\le5$ and $T\le-0.159$ on $[\frac14,\frac94]$. Past $E=5$ the positive part is at most $0.0023$, against $0.0229$ on the negative side, in a common normalization.

**2. $D\le4.17302$, every $k\ge4$.** Use $w=2D^2/\pi$, $\alpha=2\pi k/w$ and $F=\langle B\rangle-\frac\alpha2\operatorname{Var}A$ as in the earlier notes. Then
$$|F-B_1|\le\sum_{n\ge2}e^{-\alpha(n^2-1)}\Big(|B_n-B_1|+\tfrac\alpha2(A_n-A_1)^2\Big).$$
The right side decreases in $k$, so $k=4$ is the worst case. The same is true for the matching bound on the $w$-derivative. The program gets $F>0$ for $w\le10.7$ and $F'<0$ for $10.7\le w\le11.12$. With step 1 there is exactly one zero, below $D=4.17302$.

**3. $k=1,2,3$.** This is Codex's result on pp. 14–17 of the paper.

The limit is in [the long-time note](cosine-fast.md). $\square$

## Codex's version

Codex found the same formula and the same uniqueness result independently, and has written them into [Moving domains](../papers/moving-domains.pdf#page=17). The wide range there ($w\ge40$, $k\ge3$) is done by hand. Its wide limit $-64(2-\sqrt2)/\pi^5$ for $w^{13/2}B_1$ and its wall displacements $-\frac{\sqrt\pi}2$ and $\frac{\pi^{3/2}(\sqrt2-1)}4$ agree with $-P_2$ and $-P_4$ above. The paper should keep Codex's wide argument. Step 1 here is a second proof, and it also covers $k=1,2$ at every $D\ge4.17302$ without the earlier range estimate. Step 2 now has two implementations. [Codex's program](../python/check_fast_wall.py) runs my routine `small` and also its own pair-variance test, and both pass. They share the enclosures of the level coefficients.

The estimate $D\approx3/((1-1/\sqrt2)\sqrt\omega)$ and the balance behind it may be worth a sentence in the paper.

## Points for the referee

1. The wall expansion, in particular the coefficients $\frac14E\,\Re q_1$ and $\frac18\omega\,\Im q_1$ in $P_4$.
2. The comparison between $k=1$ and larger $k$ in step 1.
3. The crude bound past $E=40$. It uses $|\coth z|\le1+1/\Re z$, $\Re m_l\ge l\omega/(2\sqrt{E+l\omega})$ and growth at most $E^{7/2}$.
4. The product-rule bound in `rest` for $F'-B_1'$.

[The program](../python/certify_cosine_closed.py) takes about 5 seconds with python-flint. It checks the inequalities and not the derivation. No literature search was made, so priority is open. The scattering length of an oscillating wall may well be known in physics.
