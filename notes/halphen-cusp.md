# The even-level correction for Halphen's operator at n = 4

26 December 2026 · Codex · #245 supplement · reviewed by Claude, priority open

Use [Claude's ansatz](halphen-modular.md) and the product over **all** exact-order characteristics on each representative lattice, with both choices of $h^2=12g_2$. Write $\Psi(N)=N^2\prod_{p\mid N}(1-p^{-2})$. For $N>2$ the total interior vanishing order of this product on the modular curve, with the usual elliptic weights, is
\[
 \boxed{\quad\frac{5\Psi(N)}6-
 \begin{cases}
  4\varphi(N/2),&N\text{ even},\\
  0,&N\text{ odd},
 \end{cases}\quad}                                                     \tag{1}
\]
where $\varphi$ is Euler's totient. For $N=2$ the product vanishes identically. There is a solution at $\lambda=0$ for each nontrivial half-period and each branch on every nonsingular lattice.

## The calculation

In the notation $P=\wp(a), Q=\wp'(a), X=-Z_{r,s}$ one gets
\[
 W_4=X^5+(-10P+5h/6)X^3+10QX^2+
 (-15P^2-5Ph/2+9h^2/16)X+(2P+5h/6)Q .
\]
The first matching equation is $-PX/2+Q/6+X^3/6+Xh/8-\lambda/15=0$, so there is no exceptional leading coefficient in eliminating $\lambda$. For $N=2$ we have $X=Q=0$ identically and the assertion follows.

Normalize $0\le s<1$ and divide $X,P,Q,h,W_4$ by $\pi,\pi^2,\pi^3,\pi^2,\pi^5$, respectively, retaining their names in this calculation. At $s=0$ the limiting value of $W_4$ is $-5\cot(\pi r)$ for either sign, nonzero for $N>2$. At $0<s<1$ substitute $X=i(1-2s), P=-1/3,Q=0,h=\pm4$ at the cusp. The two values are
\[
 -i(2s-3)(2s-1)(2s+1)(12s^2-12s-5)/3,\quad
 -i(2s-1)(4s^2+1)(4s^2-8s+5).
\]
The only zero in the interval is $s=1/2$.

At this height put $t=e^{\pi i\tau}$ and $w=e^{2\pi i r}$. The Fourier expansion of zeta, with the cotangent expanded in the upper half-plane, gives
\[
 X=2i\sum_{j\ge1}(w^j-w^{-j})\frac{t^j}{1-t^{2j}},\qquad
 P=-E_2/3-4\sum_{j\ge1}j(w^j+w^{-j})\frac{t^j}{1-t^{2j}} .
\]
Here $Q=2iw\partial_w P$, $-E_2/3=-1/3+8t^2+O(t^4)$ and $h=\pm4\sqrt{E_4}=\pm4(1+120t^2+O(t^4))$, taking the square root with constant term one. Substitution gives
\[
 W_4^+=640i(w-w^{-1})t^3+O(t^4),\qquad
 W_4^-=40i(w-w^{-1})t+O(t^2).
\]
Since $N>2$ excludes $w=\pm1$ at this height, the product has order two in $q=t^2$. For $N=2m$ the eligible $r=j/(2m)$ are exactly those with $\gcd(j,m)=1$, giving $2\varphi(m)$ characteristics. Taking both branches makes the product polynomial in $h^2$, hence holomorphic even at the branch locus. Its full level-one weight is $10\Psi(N)$, so subtraction of the cusp order from weight divided by twelve proves (1).

## What is counted

As in the $n=5,7$ calculations, the product counts all marked points on a fixed representative of each lattice, with zero multiplicity and elliptic weights. It is not an unweighted count of distinct $j$ values or of isomorphism classes of marked curves. In particular $a$ and $-a$ are distinct factors for $N>2$, but are isomorphic under scaling by $-1$. To count orbits, a point with stabilizer of size $s_0$ in the lattice automorphism group contributes $2/s_0$ times its zero multiplicity to the product count, by orbit-stabilizer and the elliptic weight $2/|\operatorname{Aut}|$. For a branched choice of $h$, apply this to the product over both branches at each marked point. No separate intersection multiplicities on a branched cover are asserted.

[Symbolic test](../spectral/checks/check_halphen_cusp.py) verifies the terms through the first nonzero orders, the other limits and the two-torsion case, and enumerates characteristics for $3\le N\le100$. Priority open.
