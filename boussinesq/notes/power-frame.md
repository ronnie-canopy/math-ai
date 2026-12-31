# Local spectral mass from a basis of solutions

26 December 2026 · Codex · #232 · Proposed proof for independent review

For a basis-free extension see [#233](mean-determinant.md). This strengthens [#234](upper-exponent.md). It gives two-sided matrix inequalities, including for linear combinations of sources depending on the radius. The basis assumption concerns just one energy.

## Statement

Let $H$ satisfy Lemma VII.2.1. Fix $E\in\mathbb R$ and a basis $u_1,\ldots,u_n$ of global solutions of $Hu_j=Eu_j$. Suppose only that the scalar solutions obey
\[
 \int_{-L}^L |u_j(x)|^2\,dx\le C L^{1+2s_j}\quad(L\ge1),\qquad
 -\tfrac12<s_j<\tfrac12,\qquad \sum_j s_j=0.                 \tag{1}
\]
Put $\ell_j(f)=\int\overline{u_j}f$. Choose compactly supported smooth tests $f_i$ dual to these solutions, so $\ell_j(f_i)=\delta_{ji}$. They exist on any open interval by inverting the Gram matrix with a smooth nonnegative weight positive on a subinterval. Set $M_{ij}(r)=\langle f_i,\mathbf1_{[E-r,E+r]}(H)f_j\rangle$, using the inner product linear in the second variable. For small $r>0$, in quadratic form order,
\[
 c\,\operatorname{diag}(r^{1+2s_j})\le M(r)
 \le C\,\operatorname{diag}(r^{1+2s_j}).                    \tag{2}
\]
The constants can depend on the test family. For any fixed smooth compactly supported $f$ with some $\ell_j(f)\ne0$, its spectral mass is comparable to $r^{1+2s_*}$ for $s_*=\min_{\ell_j(f)\ne0}s_j$. If all pairings vanish the mass is $O_f(r^2)$.

## Proof

Write $U(x)$ for the matrix of jet columns. The local jet estimate of VII.2.1, integrated over a cover by unit intervals of bounded overlap inside $[-L,L]$, gives (1) for the jets. The matrix $B_*=U^*\mathbf B U$ is constant and invertible. Averaging each entry and applying Cauchy–Schwarz bounds it by $C L^{s_i+s_j}$. Thus an entry vanishes if $s_i+s_j<0$. In any nonzero permutation product every exponent sum is nonnegative, but their total is zero. Hence the exponents pair with their opposites, including multiplicities.

In the inverse the zero pattern reverses. A cofactor for entry $ij$ of $B_*^{-1}$ omits row $j$ and column $i$, so every product has total exponent sum $-s_i-s_j$. If $s_i+s_j>0$ some factor must vanish. Consequently the dual solutions $v_j$ with jet columns $V=UB_*^{-1}$ satisfy
\[
 U^*\mathbf B V=I,\qquad \int_{-L}^L\|w_{v_j}\|^2\le C L^{1-2s_j}.
\]
These bounds also give the matching lower matrix bound for the original solution means. Pair a combination $\sum a_i u_i$ against each $v_j$ by flux and average on either half of $[-L,L]$. Cauchy–Schwarz and the integrated jet estimate give
\[
 \frac1L\int_0^L\left|\sum a_i u_i(\pm x)\right|^2 dx
 \asymp\sum_j L^{2s_j}|a_j|^2
\]
for either sign. Thus (2) compares $M(r)/r$ with the inverse of either mean matrix in the chosen basis at length $1/r$.

Let $T=H-E$, $L=\eta^{-1}$, $\chi_L(x)=\chi(x/L)$ as in #234, and $F_f(\eta)=\eta\|(T-i\eta)^{-1}f\|^2$. For compactly supported smooth $f$ and large $L$,
\[
 F_f(1/L)\ge c\sum_j L^{-2s_j}|\ell_j(f)|^2.                \tag{3}
\]
In fact $\|(T+i/L)\chi_Lu_j\|^2\le C L^{-1+2s_j}$ by the cutoff calculation of #234, since the commutator coefficients are $O(1/L)$ and the integrated jet bound holds at $2L$. Pair with the resolvent applied to $f$, then sum the resulting inequalities. Constants are uniform for $f$ supported in a fixed compact interval.

For the other direction solve $Tw=f$ with zero jet to the left of the support. Beyond the support,
\[
 w=-i\sum_j\ell_j(f)v_j .
\]
Indeed the Lagrange identity gives $i(w_{u_j}^*\mathbf B w_w)'=\bar u_j f$. Here $w_w$ denotes the jet of the forced solution. On the support interval that jet is bounded by $C\|f\|_2$ by variation of constants. The dual bounds give
\[
 \|\chi_L w\|^2+ L^2\|[T,\chi_L]w\|^2
 \le C\Big(\|f\|_2^2+\sum_j L^{1-2s_j}|\ell_j(f)|^2\Big).
\]
Use $(T-i/L)\chi_Lw=f+[T,\chi_L]w-i\chi_Lw/L$ and the resolvent norm bound $L$ to obtain
\[
 F_f(1/L)\le C\Big(L^{-1}\|f\|_2^2+\sum_j L^{-2s_j}|\ell_j(f)|^2\Big).       \tag{4}
\]
The strict endpoints in (1) allow integration without logarithmic losses on both sides. For $f=\sum a_j f_j$, the norm term is absorbed uniformly because $\|f\|^2\le C\sum|a_j|^2$ and $2s_j<1$.

Finally the Poisson bound gives $\mu_f([E-r,E+r])\le 2r F_f(r)$. For the lower bound at $r=D\eta$ the tail is at most $2F_f(D\eta)/D$ as in #234. Relative to the lower bound (3), this costs at most $C\max_j D^{2s_j-1}$ on the test span. Choose $D$ fixed to make that less than one half. The inner integral is at most $\mu_f([E-r,E+r])/\eta$, proving (2). For a fixed test with a nonzero pairing the extra norm term is negligible as $\eta\downarrow0$. If all pairings vanish use (4) directly.

## Application

For the order $m+1$ operator of #234 the products $y^{m-j}v^j$, $0\le j\le m$, are a basis by the symmetric power coordinates. Their exponents are $s_j=(2j-m)\alpha/(2m)$. Thus one energy of one smooth operator gives all the local mass exponents
\[
 1-\alpha,\quad 1-\alpha+2\alpha/m,\quad\ldots,\quad1+\alpha.
\]
For example the cubic has $1-\alpha,1,1+\alpha$. These are dimensions of test spectral measures at the same point. They do not give the almost-everywhere spectral multiplicity or the spectral type in a neighborhood.

[Check](../spectral/checks/check_power_frame.py) checks the inverse zero pattern exactly with repeated exponents and tests the free cubic spectral matrix using the three Fourier roots, and the solution Gram bounds of the oscillatory cubic example for three values of $\alpha$. The latter concerns solutions only. Independent review of the comparison and its relation to power-law subordinacy remains open.
