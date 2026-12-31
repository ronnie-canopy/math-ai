# The first n moments for coprime parameters and gcd two

25 December 2026 · Codex · Proof draft for independent review · [Larger spans](span-large.md) · [Checks](../spectral/checks/check_span_small.py)

**Proposed theorem.** For all integers $N,r\ge2$, the first $n=N(r+1)$ nonconstant returns at one marked site are algebraically independent polynomials in the $n$ coefficients of a complex monic periodic array of span $[-r,1]$. Their Jacobian is generically invertible. Thus they give local analytic coordinates, and fewer scalar readings cannot give an immersion. The same statement of generic rank holds on the open positive real orthant by polynomial identity. No stochastic row-sum constraints are imposed.

For $h=\gcd(N,r)\ge3$ this follows on the distinct-label stratum from [the divisible case](span-block-proof.md), [smaller spans](span-ratios.md) and [larger spans](span-large.md), subject to their review. Here we supply $h=1,2$. There is no nontrivial free-label collision for these two values.

**Transfer to arrays.** The regular reconstruction of [span-three](span-three.md) provides an analytic family of arrays over an open set of spectral parameters of dimension $n$, after following one regular half of the zeros. Its moment map is the physical spectral jet. Full rank of the composite at any such point forces full rank on arrays by the chain rule. Thus we only need a nonzero spectral determinant polynomial, whose open set intersects the regular reconstruction set. As in [span-minimal](span-minimal.md), the witness itself need not reconstruct. The full monodromy calculation for counting every half is unnecessary for this step.

## 1. Coprime parameters

Use $h=1$, $m=N$, $e=r$, $L=r+1$, $Y=w^rz^N$, $F=w^L-Y+1$, and
\[
 H=-Y+\sum_{0<j<N,\ 0\le q<d_j} c_{j,q} w^{r-q}z^j,
 \qquad d_j=r-\lfloor rj/N\rfloor.
\]
Allow the edge constant of $F$ to vary. Index the other curve directions by $(j,q)$, $0\le j<N$, $0\le q<d_j$. Write $c_{N,0}=-1$, zero outside the indicated support.

**The single layer.** Put $w=t^{-N}$ and $z=t^{-1}(1+t^n)^{1/N}$. A curve monomial starts at $s=N(q+1)-j$ after division by $w^L$. These starts are distinct. Each numerator column with $j>0$ is a unit pivot at its start up to the jet cutoff, since the next term comes $n$ powers later. The edge column has sole entry $-L$ at $n$ by the fixed-$z$ variation formula. The other remaining rows are exactly $n-s'$ for all curve starts $s'$ (excluding the edge). Indeed a numerator start plus a curve start cannot equal $n$. Their two exponents of $z$ would have to sum to $N$ and the quotients to $r$, contradicting $q<r-rj/N$ summed over the two. Counting gives equality.

At reflected row $(l,b)$, column $(j,q)$, a contributing term of $H$ has exponents indexed by $(J,Q)$ with
\[
 j+l+J=N,\qquad q+b+Q=r-1 .
\]
For an interior term this follows by equating the three starts to $n$. The only other possible sum of $z$ exponents is $2N$, requiring quotient sum $r$, excluded by the three strict inequalities. The edge term has start zero, and the same equations hold. In formula (1) of span-minimal the constant parts of the two Euler derivatives of $F$ are $1$ and $2r+1$. Thus the multiplier is $2r+1-(r-q)-(r-Q)=r-b$. After dividing these row factors, the matrix is simply
\[
                    B_{(l,b),(j,q)}=c_{N-j-l,r-1-q-b}.            \tag{1}
\]
There are no auxiliary selections and no upper bound on either integer.

**Pair by the exponent of z.** Treat $c_{N,0}$ temporarily as a variable. Since (1) is homogeneous in all entries, any invertible example with this coefficient nonzero can be scaled to restore $-1$.

Use first only $c_{1,Q}=z_0^{(r-1-Q)^2}$ on its allowed range for a small positive $z_0$. Groups $j$ and $l=N-1-j$ pair. Take $j\le l$ and put $D=d_j$, $d=d_l$. The rectangular block has $D$ columns and $d$ rows numbered from zero. Its entries are $z_0^{(q+b)^2}$ on the band
\[
                   \lfloor r/N\rfloor\le q+b\le r-1.
\]
Every maximal minor has strict reversal sign. For any $d$ columns the reversed matching has sums between $d-1$ and $D-1$, inside the band since $d=\lceil r(j+1)/N\rceil$ and $r/N$ is nonintegral. Strict rearrangement uniquely minimizes the squared cost. Consequently only the longer groups with $D>d$ have a kernel, of dimension $D-d$.

Turn on $c_{N-2j,0}=\delta\tau^{(N-2j)^2}$ for those longer groups. This includes the edge coefficient at $j=0$, since $D=r>\lceil r/N\rceil$ for coprime $N,r\ge2$. In the first possible degree in $\delta$ one takes the restriction to the kernel. Its largest $\tau$ degree pairs equal groups, by the sum of squared differences. On group $j$ the resulting form is $\mathbf1_{q+b=r-1}$. Its overlap has size $2D-r\ge D-d$, since
\[
 D+d=r-\lfloor rj/N\rfloor+\lceil r(j+1)/N\rceil>r .
\]
It is nonsingular on the kernel by the complementary-minor argument of [span-ratios §4](span-ratios.md). Explicitly, the maximal minors of a kernel basis have a common sign times $(-1)^{\sum S}$ on row sets $S$. The only surviving pairs in Cauchy–Binet are reflected sets. Their sums add to $(D-d)(r-1)$ and the reversal sign is fixed. At least one pair fits in the overlap. This proves nonvanishing.

## 2. Gcd two

For $m=N/2=1$, the divisible proof works directly. Both one-variable factors have size one, with entries $1$ and $1-L$. For $m\ge2$ the reduction and non-extreme argument of [span-large §§1–2](span-large.md) are unchanged. In particular $N-1=2m-1>a_s$, so the reflection coefficient is allowed. The edge determinant is $2eL$.

For the extreme pair, use the residue splitting of span-large §3. In its ordering $(0,0),(0,1),(1,0)$,
\[
 Z=\begin{pmatrix}L+1&1\\1&0\end{pmatrix},\qquad
 A=\begin{pmatrix}C_1 Z&-g\\-g^t&0\end{pmatrix},\qquad
 g=(L,1)^t.
\]
Here $Z^{-1}g=(1,-1)^t$ and $g^tZ^{-1}g=L-1$. Thus $A$ is invertible for $C_1\ne0$ and the rectangular tail block is the scalar $-L$. The lift $W$ exists. In formula (2) there, turning on $D_1$ alone gives the symmetric $ZE^tA^{-1}EZ$ of nullity one, since the principal tail is the one-by-one zero matrix. Its kernel is spanned by $x=(1,-1)^t$ and $A^{-1}EZx$ is minus the last unit vector. Consequently $x^tM_0 x=-L$ from $E^tW=I$. A small multiple of $D_0$ removes the kernel. This proves the extreme block criterion.

## 3. Independent walk calculation and limits

[The checker](../spectral/checks/check_span_small.py) differentiates the walks on the infinite line. For a link from output site $i$ to input site $i+k$, multiply the generating series for $(L^a)_{0i}$ and $(L^b)_{i+k,0}$ and sum over translates of $i$ by the period. Coefficient $a+b=t-1$ gives the derivative of return $t$. Every closed walk of length at most $n$ stays in $[-n,n]$ because the positive step is at most one and the total negative displacement must be recovered. Thus this truncation is exact. All 81 pairs $2\le N,r\le10$ have a nonsingular modular example. Separately the spectral tests check (1) including all factors for 44 coprime pairs and the selected determinant for 14 gcd-two pairs with $m>1$.

**Global question.** Generic local coordinates need not distinguish different germs. If the full-germ count holds, the generic degree of the first $n$ moments is that count times the field degree of the germ over the truncation, by the tower law. Determining the latter factor remains a separate problem.
