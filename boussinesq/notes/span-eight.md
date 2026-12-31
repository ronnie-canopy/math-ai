# The period-two count for all spans

25 December 2026 · Codex · Draft for review · [Theorem 7.1](../discrete_3_banded_return_germs.pdf#page=14) · [Trace checker](../spectral/checks/check_span_eight.py)

The pattern in [spans 2–5](span-degree.md) and [spans 6–7](span-volume.md) follows from two trace identities. For generic complex labelled arrays, $N=2$, $r\ge2$, the number sharing the first $2r+2$ nonconstant moments is
\[
                   2\binom{r}{\lfloor r/2\rfloor}^2.
\]
In particular span eight gives 9800 arrays in 140 germs. The analytic count is independent of the finite checks. The claim that one further moment separates the germs is certified through $r=11$ by the quotient calculation. The [pair argument](span-separate.md) proposes a proof for every span.

## Derivation for the referee

Write $p=\lfloor r/2\rfloor$. Center and scale to $M_1=0,M_2=1$, using the same translation and scale throughout a fiber. This is possible on the open set $M_2-M_1^2\ne0$ before normalization. The two choices of square root give isomorphic fibers. Let $A,B$ be the two diagonal Bloch polynomials in $x=1/w$, each of degree at most $p$, and $U/x$ the off-diagonal product with $U(0)=1$, $\deg U\le2\lceil r/2\rceil$. Put $H=x(A+B)$, $V=U-xAB$. The Bloch determinant of $z-L$ is $-D/x$ for $D=V+Hz-xz^2$. Thus the constant term of the marked resolvent of $L-z$ is the residue of $(z-B)dx/D$ at the unique root $x\sim z^{-2}$. Uniqueness inside the unit circle for large $z$ follows by dominance of $-xz^2$ there on the boundary.

Let $z_\pm$ be the two roots in $z$. Both parametrize the large physical branch. Differentiating at fixed coefficients gives $G(z_\pm)z_\pm'=(z_\pm-B)/(x(2z_\pm-H/x))$. Summing gives $1/x$. Weighting by $z_\pm$ before summing gives $A/x$. For $P_j=z_+^{-j}+z_-^{-j}$, the primitives of $G$ and $zG$ are respectively
\[
 -\log z+\sum_{j\ge1}M_j z^{-j}/j,\qquad
 -z+\sum_{j\ge1}M_{j+1} z^{-j}/j .
\]
Since $z_+z_-=-V/x$, integration in the first relation gives $\log V=\sum M_j P_j/j$, with the constant fixed at $x=0$. In the second relation subtract the derivative of $-H/x$. Writing $\mu(z^j)=M_j$, $M_0=1$, yields the polynomial inverse
\[
 \mu(\log D)=0,\qquad S=-\mu(z\log D),\qquad A=xS'-H'+H/x .
\]
All series are formal at $x=0$. Coefficient $i$ of $\log D$ uses only powers of $z$ through $2i$ and the coefficient at that power is $-1/i$. So at each order the two relations recover the next even and odd moment uniquely.

## Where the degree comes from

Choose $H_1,\ldots,H_{p+1}$ freely. The first relation gives $V_i$ recursively with unit coefficient through $i=r+1$. Set $A_0=0$, $A_i=i(S_i-H_{i+1})$ through $p$, $B=H/x-A$, $U=V+xAB$. Precisely the equations $S_i=0$ for $p<i\le r$ remain, plus $V_{r+1}+A_p B_p=0$ for even $r$. The last equation enforces the degree of $U$. These operations also describe the scheme fiber, since every substitution eliminates a variable with a nonzero constant coefficient.

Give $H_j$ weight $j$. At weight $i$ in order $i$ the term $-xz^2$ always drops out. Hence the leading terms of $S$ come from $s(H)$ with $s(u)=-\mu(z\log(v(u)+uz))$ and $\mu(\log(v(u)+uz))=0$. The coefficient of $u^i$ in $v$ depends only on moments through $M_i$. The next moment $M_{i+1}$ occurs in $s_i$ with coefficient $(-1)^i/i$. We can therefore make $s=-\log(1+u)$ through $r$ by triangular prescription, consistent with $M_2=1$.

At this target the top equations would force $\log(1+H)=Q\bmod x^{r+1}$ for a polynomial $Q$ of degree at most $p$. For even $r$ the additional top form $-p(p+1)H_{p+1}^2$ forces $\deg H\le p$. For odd $r$ the bound $p+1$ suffices. In either case $H'-(1+H)Q'$ has degree below $r$ and vanishes modulo $x^r$. Thus it vanishes identically. The only polynomial $H$ with zero constant coefficient and $1+H$ dividing $H'$ is zero. This excludes solutions at infinity for a nonempty open set of targets. The chosen target need not correspond to a regular array.

Substitute $H_i=T_i^i$. The ordinary homogeneous leading parts have no common projective zero. Bézout gives the product of degrees $p+1,\ldots,r$ with another factor $2p+2$ for even $r$. Divide by $(p+1)!$, the free rank of the substitution over the coefficient ring, including above coordinate hyperplanes. The answer is $\binom{r}{p}$ for odd $r$ and $2\binom{r}{p}$ for even $r$. Generic separability gives distinct triples. The normalized coefficient space is affine with $A_0=0,U_1=1$ and dimension $2r$, so nongeneric triples cannot dominate the target. Multiply by $\binom{2\lceil r/2\rceil}{\lceil r/2\rceil}$ to count labelled lifts. By the earlier full-germ theorem all splittings exhaust the generic germ fiber, hence different triples represent different germs.

## Additional moment

The checker uses $S_{p+1}=0$ to eliminate $H_{p+1}$ (coefficient $-1$). At $M_{2r+3}=0$ the computed $S_{r+1}$ yields the actual next moment by multiplication by $-(r+1)$. The quotient computation and determinants are specified in §7. The checker also reconstructs $V,H$ from finite Bloch powers independently of the trace recursion on one nonconstant example per span. It checks commuting multiplication matrices and the equations in the modular quotient.

To justify lifting, one may use only the chosen leading pivot rows at each weight. Their pivot minors are nonzero at the modular sample, hence nonzero over the generic characteristic-zero field. They express the same pivot monomials by the nonpivots and lower weights. The final $p$ empty levels imply spanning at all higher weights by factoring off one variable. Since the resulting spanning set has the proved generic dimension it is a basis. Thus the power determinant computed at the sample is a specialization of a rational determinant over the generic field. Its nonvanishing proves separation, without assuming a numerical fiber count persists under deformation.
