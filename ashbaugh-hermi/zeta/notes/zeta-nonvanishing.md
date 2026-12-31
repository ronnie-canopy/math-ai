# Why every fixed shift survives

Prepared for Lotfi Hermi · Codex · 25 December 2026 · proof for review

[Fixed columns](zeta-left.md) · [Exact checks](../python/check_zeta_congruence.py)

The forward differences $D_n$ in the fixed-column calculation never vanish. The proof uses only formal series and reduction of fractions with denominator prime to 3. It is independent of the proposed analytic transfer argument.

## A short proof

Set
\[
 E_n=\frac{(2n-1)!!}{(-2)^n n!}D_n,\qquad E_0=1.
\]
Then $E_n\equiv-2\pmod9$ for every $n\ge1$. In particular
\[
 v_3(D_n)=v_3(n!)-v_3((2n-1)!! )=-v_3\binom{2n}{n}.
\]
Here $v_3$ counts factors of 3 in the numerator minus those in the denominator.

The useful factorization is $(6j-5)(6j-1)=5+36j(j-1)$. Rescale the series for $s_j$ by replacing its argument by $-8x/5$. This leaves the ratios $c_j/s_j$ unchanged. With $u=36/5$ the resulting series and its inverse are
\[
 P_j(u)=\prod_{k=1}^j(1+u k(k-1)),\quad
 A(x)=\sum_{j\ge0}\frac{(2j-1)!!}{j!}P_j(u)x^j,\quad
 C(x)=1/A(x).
\]
Write $C_j=[x^j]C$. Thus $b_j=(1-6j)C_j/[x^j]A$ and $D_n=\sum_{j=0}^n(-1)^{n-j}\binom nj b_j$. Put
\[
 B(x)=\sum_{j\ge0}\frac{(1-6j)C_j}{P_j(u)}x^j,\qquad
 E(t)=\sum_{n\ge0}E_nt^n=(1-t)^{-1/2} B\left(\frac{-t}{2(1-t)}\right). \tag{1}
\]
The last identity follows by extracting coefficients with the binomial theorem. It cancels the troublesome factorial denominators **before** reduction. Indeed $(2j-1)!!/j!=2^{-j}\binom{2j}j$, and each $P_j$ is a unit modulo 3.

Modulo 9 all $P_j$ are one. Hence $A\equiv(1-2x)^{-1/2}$ and
\[
 B\equiv(1-6x\partial_x)\sqrt{1-2x}
 =\frac{1+4x}{\sqrt{1-2x}}.
\]
Substitution into (1) gives $E(t)\equiv(1-3t)/(1-t)$, proving the claim.

**Spectral consequence.** Assuming the fixed-column asymptotic in [equation (1) of the companion note](zeta-left.md), every fixed nonempty finite linear combination of columns at $a=1/2$ with constant coefficients and nonzero highest coefficient is asymptotic to its highest term. The cosine quotient is always $\pm1$ and successive powers differ by $n^3$. Each such combination has Borel radius $\pi$. This argument gives no uniform estimate as the number of columns grows.

## A stronger law

In fact
\[
 v_3(E_n+2)\ \ge\ 2\lceil n/3\rceil\qquad(n\ge1),
\]
with equality whenever $n\equiv2\pmod3$. Thus $E_n$ converges to $-2$ in the 3-adic metric. The rate is sharp along an infinite subsequence.

**Degree bound.** Regard $u$ as an indeterminate. All series in (1) have coefficients integral at 3. We show for every $r\ge1$ that $[u^r]E(t)$ is a polynomial of degree at most $3r$.

Write $p_r(j)=[u^r]P_j(u)$. It is a polynomial in $j$ of degree at most $3r$, by summing $p_r(j)-p_r(j-1)=j(j-1)p_{r-1}(j-1)$ with $p_r(0)=0$ for positive $r$. Extend $P_j$ to arbitrary arguments by these polynomials. Then $P_{-j}P_j=1$ by the same recursion on integers and polynomial identity coefficient by coefficient.

Let $v=2x/(1-2x)$ and $\Theta=x\partial_x$. On $(1-2x)^\alpha f(v)$ this operator acts on the polynomial factor by
\[
 f\longmapsto v(1+v) f'-\alpha v f .
\]
It raises degree by at most one and multiplies the value at $v=-1$ by $\alpha$. Applying $p_r(\Theta)$ to $(1-2x)^{-1/2}$ shows that $A=(1-2x)^{-1/2}L(v,u)$, where $[u^r]L$ has degree at most $3r$ and $L(-1,u)=P_{-1/2}$. The same degree bound holds for $1/L$ since $L(v,0)=1$.

Now $B=(1-6\Theta)P_{-\Theta} C$, where the coefficients of $P_{-\Theta}$ are $p_r(-\Theta)$. Hence $B=(1-2x)^{1/2}K(v,u)$ with degree at most $3r+1$ at order $r$. At $v=-1$ the two factors cancel,
\[
 K(-1,u)=(1-6/2)P_{-1/2}/L(-1,u)=-2.
\]
In (1), $v=-t$ and $E(t)=K(-t,u)/(1-t)$. At positive order in $u$ the numerator vanishes at $t=1$. This proves the degree bound. Since $v_3(36/5)=2$, only terms of order at least $\lceil n/3\rceil$ can correct the constant-parameter coefficient $-2$.

**Sharpness.** Work modulo 3 with $u$ still formal. Set $h=1-u$ and $A_0=(1-2x)^{-1/2}$, $C_0^* = 1/A_0$ (the star denotes a series). We have $P_{3k}=P_{3k+1}=h^k$, $P_{3k+2}=h^{k+1}$. Since $A_0(x)=(1+x)A_0(x^3)$ modulo 3, 
\[
 A(x)=(1+x)A_0(hx^3),\qquad
 C(x)=\frac{1-x+x^2}{1+x^3} C_0^*(hx^3).
\]
Dividing its three residue classes by the respective $P_j$ gives
\[
 B(x)=\frac{1-x+x^2/h}{1+x^3/h} C_0^*(x^3).
\]
Divide by the same expression at $u=0$ and substitute $x=t/(1-t)$ in characteristic 3. Equation (1) becomes
\[
 E(t)\equiv \frac1{1-t}+\frac{ut^2}{1-u+ut^3}\pmod3.
\]
At order $u^r$ the correction is $t^2(1-t^3)^{r-1}$. Its coefficient at $n=3r-1$ is $(-1)^{r-1}$. Since $(36/5)/9\equiv-1\pmod3$, this proves $(E_{3r-1}+2)/9^r\equiv-1\pmod3$.

The [standard-library checker](../python/check_zeta_congruence.py) computes the defining differences by rational arithmetic. It passed through shift 200. These finite checks are optional. The argument above covers all indices. Independent review and priority assessment remain pending.
