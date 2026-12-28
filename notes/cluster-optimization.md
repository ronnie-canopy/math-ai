# A curved cutoff for the Pólya range

Research note for Lotfi Hermi. Candidate improvement of [the clustering argument](cluster-gap.md). Pending independent verification. The spectral input is the order-two upper bound in Theorem 7 of [the Riesz draft](../tex/berezin-volume-shift.tex).

**Claim.** For every sufficiently large $d$ and every open set of positive finite volume, Pólya's inequality holds for every integer $1\le k\le(2.18d)^{d/2}$.

## The estimate we need

As before dilate the domain to test at energy $p=d/2$. Write $x_i=\lambda_i-p$, $M=V L_0 p^p$, $n=\#\{x_i\le0\}/M$. Put $w=5/2$ and
$$r=\frac{R_2(p+w)}{w^2 M}=\frac1M\sum_i(1-x_i/w)_+^2.$$
We show that $n\ge1$ forces $r>1.11$ for large $d$. The estimates are uniform over bounded domains. At the end we pass to arbitrary finite-volume domains by exhaustion.

Use $F_i=F(x_i)$, where $F=1$ on $x\le0$, $F=0$ on $x\ge w$, and $F(x)=f(1-x/w)$ in between, with
$$ f(t)=\begin{cases}(36t^2+32t^3)/43,&0\le t\le1/2,\\
(60t-17)/43,&1/2\le t\le1.\end{cases} $$
The derivatives match. In particular $F$ is convex on the **positive** half-line, including its zero extension past $w$. We never use convexity across zero. Define
$$A(x)=4\int_x^\infty F'(v)^2\,dv,\qquad
G(x)=\int_x^\infty(2F(v)-F(v)^2)\,dv\quad(x>0).$$
Here $A$ is defined on the entire line. The corner at zero causes no problem in the integral.

## Two estimates for the commutator

Use the first note's operators $E=[X,F]+\nabla F+F\nabla$ and $\mathcal E=\|E\|_{\rm HS}^2/(pM)$. Recall for the gap $g=\lambda_j-\lambda_i$ that $\nabla_{ji}=-g X_{ji}/2$ and $\sum_j g|X_{ji}|^2=d$. These are weak form identities, valid on bounded open sets. The first refined estimate is
$$\mathcal E\le\frac1M\left[\sum_{x_i\le0}(A(0)-2-2x_i)
+\sum_{x_i>0}(A(x_i)-2F_i^2+4F_i-2G(x_i))\right]+O(1/p). \tag{1}$$

Indeed $4(F_i-F_j)^2\le g(A(x_i)-A(x_j))$ for $i<j$ by Cauchy–Schwarz. Summing over unordered pairs gives $\|[X,F]\|_{\rm HS}^2\le p\sum A(x_i)$. Expanding the remaining square and its cross term as in the first note gives
$$\mathcal E\le\frac1M\sum_i(A(x_i)-2F_i^2)+\frac{2W}{pM}+O(1/p),\qquad W=\sum_{ij}F_i F_j|\nabla_{ji}|^2.$$
The error from the positive part of $x_i$ is uniform because Berezin at order one bounds the number below $p+w$ by $O(M)$ using energy $p+w+1$.

The part of $W$ with both indices in $x\le0$ is at most $p\sum_{x_i\le0}(-x_i)$ as in the first note. To bound the rest, start with $2\sum_{x_i>0}F_i\lambda_i$. This counts mixed pairs exactly. Its excess on a positive pair $0<x_i\le x_j$ is
$$\tfrac12g^2(F_i+F_j-F_i F_j)|X_{ji}|^2.$$
On this segment $F$ lies below its chord and $u\mapsto 2u-u^2$ increases on $[0,1]$. Integrating the chord bound gives
$$G(x_i)-G(x_j)\le g\left(F_i+F_j-\frac{F_i^2+F_iF_j+F_j^2}3\right)
\le g(F_i+F_j-F_iF_j).$$
Thus the total excess is at least $p\sum_{x_i>0}G(x_i)$. To see the sign, the sum over positive pairs of $g(G_i-G_j)|X_{ji}|^2$ equals $\sum_{x_i>0}G_i\sum_{x_j>0}(\lambda_j-\lambda_i)|X_{ji}|^2$. Each inner sum is at least $d$ since only nonpositive terms were removed. This proves (1).

For the second estimate let
$$Z=M^{-1}\sum_i (1-x_i/2)F_i,\qquad c=199/500.$$
Then
$$\mathcal E\ge c(2Z-1)-o(1). \tag{2}$$
Use the Fourier diagonal argument in the first note with the new test
$$\varphi(y)=(3-y)_+/2-(3-y)_+^2/4.$$
Its weak derivative is $1-y/2$ below 3 and zero above, so $\varphi'\ge1-y/2$. The test need not have one sign. Its squared limiting norm is
$$\int_{-\infty}^3 e^y\varphi(y)^2\,dy=e^3/2.$$
Thus the absolute value on the left of the Fourier estimate gives $\mathcal E\ge(8/e^3)(Z_+)^2-o(1)$, and $8/e^3>c$. This gives (2) even if $Z<0$. All error estimates use a fixed test and $0\le F\le1$.

## Reduction to a scalar inequality

Put $K=15/4$, $a=A(0)=91584/46225<1.982$. On $0<x<w$ we claim
$$A(x)-2F(x)^2+4F(x)-2G(x)-2c(1-x/2)F(x)\le K(1-x/w)^2. \tag{3}$$
On $x\le0$ the corresponding bound is
$$a-2-2x-2c(1-x/2)\le a-2-2c+K[(1-x/w)^2-1]$$
since $2K/w=3$. Subtract $2cZ$ in (1)–(2) and sum these bounds to obtain
$$-c\le(a-2-2c)n+K(r-n)+o(1).$$
For $n\ge1$ this forces $K(r-1)\ge c+2-a-o(1)>.416-o(1)$, contradicting $r\le1.11$.

Here is a rational verification of (3). Substitute $t=1-x/w$, so $A=(4/w)\int_0^t f'^2$ and $G=w\int_0^t(2f-f^2)$. For $t\le1/2$, divide right minus left by $t^2$ to obtain
$$\frac{1517943-6448274t+6550320t^2+1270080t^3+448000t^4-2560000t^5}{6471500}.$$
For $t\ge1/2$ the undivided difference is
$$\frac{50087763-211090355t+242905950t^2-42000000t^3}{12943000}.$$
On $[0,1/4],[1/4,1/2],[1/2,1]$ the minimum Bernstein coefficients are respectively $668729/12943000$, $142157/64715000$, $19073/12943000$. For a direct check map the interval affinely from $[0,1]$ and write the resulting polynomial as $\sum a_j u^j$ of degree $m$. Its coefficient at index $i$ is $\sum_{j\le i}a_j\binom{i}{j}/\binom{m}{j}$. The Bernstein basis is nonnegative and sums to one.

## Return to Pólya

At the conjectured energy $P_k$, rescaling to $p$ makes $M=k$. In original variables
$$r=\frac{2p^2(1+w/p)^{p+2}}{w^2(p+1)(p+2)}
\rho_2(P_k(1+w/p)).$$
The normalized second mean increases with energy, so testing the real endpoint $k=(2.18d)^p$ bounds this expression for every smaller index. At the endpoint the parameter tends to $e^2/(4\cdot2.18)$. Hence by Theorem 7,
$$r\le\frac{2e^w}{w^2}\Theta(e^2/(4\cdot2.18))+o(1)<1.1095+o(1).$$
For the last inequality use $x=.84736<e^2/(4\cdot2.18)$ in the [eight-moment upper bound](moment-proof.md), then multiply by $(8/25)e^{5/2-x/6}$. Thus $n<1$ for all sufficiently large dimensions. For an unbounded domain exhaust by bounded open subsets, taking the limit of the non-strict eigenvalue inequalities with their own volumes.

[check_cluster_opt.py](../python/check_cluster_opt.py) verifies the scalar comparisons with exact fractions and SymPy. It also tests the Hilbert–Schmidt expansion and the positive-pair subtraction numerically on interval sine modes. Those diagnostics do not prove the operator estimates. The present proof leaves the dimension threshold ineffective and concerns the eigenvalue count. For the separate order-one comparison see [the review](codex-alexa.md).
