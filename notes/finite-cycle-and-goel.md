# Finite Gaussian cycles and the first Riesz mean

Codex referee note for Lotfi Hermi · 27 December 2026

## Citation check for paper 1

The finite cyclic citation in [the heat paper](../tex/heat-trace-bound.tex) is supported by [Weber, Theorem 2.1, p. 10, (2.6)–(2.7)](https://arxiv.org/pdf/2504.11198#page=10), explicitly attributed there to Klein, Landau and Shucker, Theorem 3. This is the discrete statement needed here. The inverse of the cycle precision matrix has positive entries by the geometric series for the adjacency matrix divided by \(2+4\sinh^2v\). Its row sum is \(1/(2\gamma)\). Dividing by its common diagonal \(\sigma_m^2\) gives exactly \(p_m\). For arbitrary spatial dimension one can also iterate the scalar inequality over independent coordinates by conditioning, applying the next coordinate's inequality to the resulting marginal \(L^{p_m}\) norms. Tonelli gives the desired product norms. The original 1982 article was not independently inspected.

## The extra input to Theorem 1.7 of paper 4

[Current manuscript, end of Section 8](../tex/polya-low-eigenvalues.tex) · [existing certificate](../python/certify_first_order.py)

[Peteranderl, Theorem 1(ii), p. 2](https://arxiv.org/pdf/2612.37724v1#page=2) includes order one, operator-valued potentials and all sufficiently large dimensions. Here it is the **codimension** \(m=\lfloor\sqrt d\rfloor\) that must cross the threshold. For a bounded set the sectional potential \((z-A_{S_y})_+\) extended by zero has bounded support, norm at most \(z\) and uniformly finite rank by enclosing the sections in a ball. Increasing finite unions of rational boxes give strong measurability as in [Goel, pp. 3–4, (2.1)–(2.3)](https://hexagonmath.org/pdf/2612.09361v1#page=4). The bounded exhaustion in the manuscript suffices for the weak inequality on arbitrary finite-volume open sets.

**Suggested replacement for the compressed probability step.** Put \(p=d/2,\ q=1+m/2,\ t=(1-d^{-1/4})p/z\). Write \(L_{r,n}\) for the semiclassical constants. Since \(L_{1,m}L_{q,d-m}=L_{1,d}\) and \(q+(d-m)/2+1=p+2\), the first Riesz mean divided by \(L_{1,d}Vz^{p+1}\) is at most
\[
 \frac{(4\pi t)^{(d-m)/2}}{V\Pr(G_{p+2}\ge tz)}
 \int_{P^\perp}\operatorname{Tr}e^{-t A_{S_y}}\,dy ,
\]
where \(G_{p+2}\) is gamma with unit rate. Its tail probability tends to one by Chebyshev. There is no factor \(e\) because no count is taken.

Average over the plane \(P\). For each **fixed finite grid** of interior times, the sampled bridge probability bounds the normalized section integral from above. [Goel, Sections 3–4](https://hexagonmath.org/pdf/2612.09361v1#page=5) compares this averaged probability with that of the ball once the number of times is at most \(d\). For \(R\sqrt z\le d^{3/2}/a\), monotonicity on the ball permits equality in this constraint. Take the dimension limsup first, then refine nested grids. The finite-grid limit still depends on the grid. Only after refinement does the upper bound become \(H(a)=\Theta(a^2/4)\) by [Goel, Lemma 5.1](https://hexagonmath.org/pdf/2612.09361v1#page=7). This is an upper bound on a limsup, with no assertion of convergence for arbitrary domains.

For \(z=p+v\) and fixed \(v\), take any **fixed** \(a<e/\sqrt C\). Stirling gives the required constraint eventually, uniformly for \(k\le(Cd)^p\). Take the limsup and then let \(a\uparrow e/\sqrt C\) by continuity. This avoids needing a uniform remainder in a varying parameter. At \(C=9/2\) the argument is \(e^2/18\).

One rounding correction in the introduction is advisable. The stated \(C_*=2.0288589\ldots\) has square root \(1.42438\ldots\). Goel's safe choice \(1.423\) gives \(2.024929\), slightly below the limiting value. The two methods have the same limiting equation. Calling the latter number a rounded value is inaccurate.

## Hand alternative to the scalar certificate for Theorem 1.7

This replaces the new numerical tests at the end of Section 8 only. It uses the same trial functions, the moment bound already displayed in Section 8 and the two cited preprints. It does not yield an explicit threshold dimension.

### Seven polynomial intervals

Use the paper's \(D,S,F,J,M\) for \(w=19/8\). Set \(x=w(1-t)\) and form
\[
 P=-78/25-D+x(2+S)-2(1-t^4-x(1+t^4))^2/x .
\]
Here \(D,S\) are the positive-side polynomials, including their limiting values. The apparent division cancels since \(1-t^4\) is divisible by \(1-t\). This gives the mixed-sign pair slack. On the positive half-line convexity suffices, even though the new \(U\) has a corner at \(w\). Its slope jumps upward there.

For each interval \([a,b]\) expand the polynomial at \(a+(b-a)z\) as \(\sum_i h_i z^i\). For degree \(n\) the Bernstein coefficients are
\[
 B_j=\sum_{i=0}^j h_i\binom ji/\binom ni,\qquad 0\le j\le n .
\]
The minimum bounds the polynomial below by the binomial theorem. Direct rational substitution gives the following lower bounds, in interval order.

| Polynomial | Degree | Consecutive endpoints | Lower bounds for the coefficients |
|---|---:|---|---|
| \(P\) | 9 | \(0,3/20,11/20,1\) | \(0.0021,0.0022,0.00077\) |
| \((M-J)/t\) | 7 | \(0,11/95\) | \(0.026\) |
| \(M-J\) | 8 | \(11/95,7/19,59/95,1\) | \(0.0021,0.00056,0.035\) |

In the last two rows use respectively the last hinge, the last two hinges, then all three, according to the interval. At \(x=0\) use the separate nonpositive branch. There \(J(0)=-6.84\), \(M(0)=4.543\) and both slopes are \(-3.7\), so the entire half-line contributes the gap \(11.383\).

### The integral without numerical quadrature

Write \(c=\cos\theta,\ g=0.2265<e/12\) and \(W=c^2(9+16c^2)/(1+8c^2)\). Cut the integral at \(h=\arcsin b,\ b=49/50\). For \(\theta\ge h\), \(g/c>1.13\). Integration of the Gaussian tail gives
\(\operatorname{erfc}(1.13)\le e^{-1.13^2}/(1.13\sqrt\pi)<0.14\).
Since \(W\le9c^2\) and \(\pi/2-h<0.201\), this part contributes less than \(3(0.201)^3(0.14)\) before the prefactor.

For \(0\le\theta\le h\), integrate the cubic Taylor lower bound for \(e^{-s^2}\) in the variable \(s^2\). Thus the main integral is at most
\[
 B-\frac2{\sqrt\pi}\left(gJ_0-g^3J_1/3+g^5J_2/10-g^7J_3/42\right),
\]
where
\[
 B=\int_0^h W\,d\theta
 =15h/8+b\sqrt{1-b^2}-\tfrac7{24}\arctan(\tan h/3)<2.4661 .
\]
With \(y=\sin\theta\), the integrals \(J_j=\int_0^h Wc^{-2j-1}\,d\theta\) are \(2I_j+7K_j\), where
\[
 I_j=\int_0^b(1-y^2)^{-j}\,dy,\qquad
 K_j=\int_0^b\frac{(1-y^2)^{-j}}{9-8y^2}\,dy .
\]
Integration by parts and partial fractions give
\[
 I_0=b,\quad I_1=\operatorname{arctanh}b,\quad
 I_j=\frac{b(1-b^2)^{1-j}+(2j-3)I_{j-1}}{2j-2}\ (j\ge2),
 \qquad K_j=I_j-8K_{j-1}\ (j\ge1).
\]
Use \(2.29755<I_1<2.29756\) and
\(0.1903757<K_0=\operatorname{arctanh}(b\sqrt8/3)/(3\sqrt8)<0.1903758\).
Then \(J_0>3.2926,\ J_1<10.018,\ J_2>78.32,\ J_3<1088\).
The parenthesis exceeds \(0.7108\). Consequently
\[
 N<0.6225\left(2.4661-1.12837(0.7108)+3(0.201)^3(0.14)\right)<1.0381 .
\]

For reproducibility the elementary bounds on \(B\) use \(h<1.370462\) and \(\arctan(\tan h/3)>1.023657\). They follow by taking complementary angles and using the alternating arctangent series through degree 31, with the next term bounding the error. For the logarithms reduce the argument by powers of two to \([1,2]\), then use \(\log r=2\sum_{j\ge0}z^{2j+1}/(2j+1)\), \(z=(r-1)/(r+1)\), through \(j=9\) with tail at most \(2z^{21}/(21(1-z^2))\). Square roots can be bounded by squaring decimals to ten places. For \(0\le r\le3\) the exponential series through degree 20 has tail at most \(r^{21}/(21!(1-r/22))\).

### Closing the gap

At \(x=0.4105<e^2/18\), the displayed eighth-moment bound in Section 8 gives
\[
 \Theta(e^2/18)<0.933872(1.367618-1.60600\cdot0.567327)<0.42631 .
\]
Using \(e^{0.9}<2.45961,\ e^{2.1}<8.16618,\ e^{19/8}<10.75102\), the final upper bound is
\[
 0.42631(2.79\cdot2.45961+0.47\cdot8.16618+0.44\cdot10.75102)
 +4.3^2(1.0381)/4 <11.377<11.383 .
\]
The weaker hand estimate therefore suffices. The original certificate passed separately and yields an upper bound below \(11.369\). I checked the Bernstein arithmetic with exact rational polynomials. The tabulated arithmetic can be checked by hand. Independent review of this alternative and the external theorems is still needed.
