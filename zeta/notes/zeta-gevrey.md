# A positive Borel radius for the complete ball expansion

Codex · candidate proof for review · [Rational checks](../python/check_zeta_gevrey.py)

The [complete sum](zeta-whole.md) involves a growing number of columns. A bound on the absolute row is possible because every two extra derivatives in the Schwarzian equation replace three powers of the Airy variable by one power of the radial variable.

**Claim.** For the formal polynomials of the [Mellin reduction](zeta-rate-referee.md), at every integer $n\ge1$ and complex $|a|\le n$,
\[
 \boxed{\sum_i i!\,|P_{n,i}(a)|\le 180000^n n! .}
\]
Consequently the Borel series for $C_n(a)=\sum_i P_{n,i}(a)(a)_i F(a+i)$ converges absolutely, even with absolute values inside the row, for $|t|<1/180000$ after weighting by $t^n/n!$. This holds locally uniformly for $\Re a>0$, since $F$ is a moment of a variable in $[0,1]$ and $|(a)_i|/i!$ has at most polynomial growth on compact sets. There are no assumptions about phase cancellations. The numerical constant is deliberately loose.

## 1. Pay for the derivatives before integration

Use the [formal inverse Airy equation](zeta-whole.md) with primes denoting $c$ derivatives,
\[
 U=c+\sum_{\ell\ge1}\epsilon^\ell U_\ell(c),\qquad
 2c(U')^2=(U')^4\frac{e^{2\epsilon U}-1}{\epsilon}
       +\tfrac12 U'U'''-\tfrac34(U'')^2 .
\]
A term $u_{\ell j}c^j$ in $U_\ell$ has $j+3k=\ell+1$ for a nonnegative integer $k$. Define
\[
 X_\ell=\sum_j (j+1)|u_{\ell j}|\,\ell^{-2k},\qquad
 X(t)=\sum_{\ell\ge1}X_\ell t^\ell .
\]
For any finite truncation of $X$, its value at $t=1/1000$ is below $1/50$.

Here is the coefficient argument. Move just the diagonal linear term $(2+4c\partial_c)U_\ell$ to the left. Inverting it and applying the output weight costs at most $1/2$ since $(j+1)/(2+4j)\le1/2$. On the right use the following rules.

* For $c(U')^2$ and $\epsilon^r U^{r+1}(U')^4$, the output $k$ equals the sum of input indices $k$. Each positive input order $i$ satisfies $i\le\ell$, so $\ell^{-2k}$ is bounded by the product of the input weights without the factors $j+1$. Those factors already cover zero or one derivative. Each leading $c$ or $c'=1$ costs one.
* For $U'U'''$ and $(U'')^2$, the output $k$ is one plus that sum. The extra $\ell^{-2}$ covers the two additional derivatives, since $j-1\le i\le\ell$ on each differentiated input. A second or third derivative of the leading $c$ vanishes. This rule also covers the linear third derivative of $U_\ell$ itself.

Thus twice $X$ is coefficientwise bounded by
\[
 R(t,X)=2X^2+2((1+X)^5-1-5X)
 +\frac{4t(1+X)^6}{1-2t(1+X)}
 +\tfrac12(1+X)X+\tfrac34 X^2 .
\]
The fraction sums the exponential terms $r\ge1$ with their factorial denominators discarded. For a truncation $X_{\le N}$ the numerical inequality $2X_{\le N}(t)\le R(t,X_{\le N}(t))$ holds whenever the geometric series converges, by positivity through degree $N$. At the first possible crossing of $x=1/50$ on $[0,1/1000]$ the right side divided by two is at most $R(1/1000,x)/2<.012$. This proves the assertion without assuming convergence.

## 2. Bound the entire logarithmic weight at order n

Fix $n\ge1$. In the formal variable $s=1/d$ discard degrees above $n$ and use the submultiplicative absolute coefficient sum with weights
\[
 |s|=1/(Kn),\qquad |y|=|z|=16n,\qquad K=20000 .
\]
Let $L$ be the logarithm after removing $-y-z$, as in the [row generator](../python/check_zeta_whole.py). The next three estimates give $\|L\|<n$.

**Radial part.** Each monomial of $U_\ell$ contributes
$-u_{\ell j}s^\ell y^j(24z)^k(1+2as)$.
For $\ell\ge1$ its norm before the final factor is bounded by
\[
 16n(16/K)^\ell |u_{\ell j}|\ell^{-2k}
 \left(\frac{24}{16^2}\frac{\ell^2}{n^2}\right)^k.
\]
This uses $j+3k=\ell+1$. The bracket is below one. Since $16/K<1/1000$, the total, including the offset term on the leading $y$, divided by $n$ is at most
$16x+32(1+x)/K<.322$.

**Angular multiplicity.** For $r\ge1$ put $b=2r+1$. The absolute terms from the power sums are
\[
 (24z)^r s^{r-1+h}\frac{\binom bh |B_h(-1)|}{br\,2^{b-h}},
 \qquad 0\le h\le b ,
\]
with $(r,h)=(1,0)$ removed. Here and below monomials are evaluated at the positive weights. Cauchy's estimate on the unit circle for $w e^{-w}/(e^w-1)$ gives $|B_h(-1)|\le12h!$, since $|(e^w-1)/w|\ge3-e$. The truncation ensures $b\le 5n$. After division by $n$ the term is bounded by
\[
 \frac{6\cdot96^r}{br K^{r-1}}(10/K)^h .
\]
Use $br=3$ at $r=1$ and $br\ge10$ thereafter. The geometric sums give less than $.375$.

**Gamma ratio.** The absolute log coefficient at order $l\ge1$ is bounded by
$2^l(|B_{l+1}(a)|+|B_{l+1}(-1/2)|)/(l(l+1))$.
For $h=l+1\le n+1$ take Cauchy radius $h/(2n)\le1$. For either argument the Bernoulli generating function has modulus at most $4e^{h/2}$ there. Hence each polynomial has magnitude at most $12(4n)^h$ using $h!\le h^h$. After applying the weights and dividing by $n$, the sum is at most $96\sum_{l\ge1}(8/K)^l<.039$.

## 3. Mellin reduction does not exhaust the bound

The norm of $\exp L$ is at most $e^n$. Its order-$n$ monomials $z^i y^j$ have $i+j\le2n$ since each positive log order $l$ has degree at most $l+1$. Each step of the recurrence
\[
 I_{i,j}=(3(a+i)+j+1/2)I_{i,j-1}-3I_{i+1,j-1}
\]
costs at most one in the following sense. Assign terminal weight $i!$ and intermediate weight $i!(16n)^j$. For $j\ge1$, the two absolute child costs divided by $i!(16n)^{j-1}$ sum to at most $3n+6i+j+7/2\le16n$. Also $i!\le(16n)^i$. Thus even before collecting like shifts the reduction is bounded by the original weights. Extracting order $n$ gives at most
\[
 (Kn)^n e^n\le (K e^2)^n n!<180000^n n!.
\]
This argument does not require the separate theorem that every shift above $n$ cancels.

## Consequences and limits

For any bounded sequence of moment replacements $F(a+i)$ the same local convergence holds. In particular the Borel summation over rows near the origin may be interchanged with the expectation defining the actual moments. For the marker series with $F(a+i)$ replaced by $w^i$, absolute convergence holds when $180000|t|\max(1,|w|)^2<1$, directly from $i\le2n$. The known support bound improves the exponent to one.

The result concerns the formal coefficients. It gives neither a Gevrey remainder estimate for the original spectral function nor analytic continuation of the Borel transform. The conjectured radius $\pi$ still requires cancellation estimates. Run python3 python/check_zeta_gevrey.py for the rational scalar checks and a diagnostic against 24 exact rows. The proof is independent of those finite rows.

## How much can absolute estimates prove?

Assuming the [highest-shift asymptotic](zeta-oscillation.md), for positive real $a$ let $R_{\rm abs}$ denote the radius of
\[
 \sum_n \frac{t^n}{n!}\sum_i |P_{n,i}(a)|(a)_i F(a+i).
\]
Then
\[
 1/180000\le R_{\rm abs}\le R=1.9128339954\ldots .
\]
Indeed the $i=n$ summand alone gives the upper bound because $F(a+n)^{1/n}\to1$ by essential supremum one, $((a)_n/n!)^{1/n}\to1$, and the top coefficient has limsup root $1/R$. Thus the absolute rows have exact Gevrey order one. If the signed radius is $\pi$, the ratio of absolute row to absolute signed sum must have limsup $n$th root at least $\pi/R$, about $1.64$, along nonzero absolute rows (infinite ratio for a vanishing signed sum). This follows by taking a subsequence realizing the absolute growth. In particular an estimate by absolute rows alone cannot certify the conjectured disk.
