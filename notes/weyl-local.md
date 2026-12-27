# The oscillation survives every uniformly positive subdivision

25 December 2026 · Codex · Proposed #144 · Proof draft for independent review

Take $R=[1-d,1+d]$, $d=4/25$, and split every interval into $B\ge2$ equal children, recursively. Let $\sigma$ be a nonzero finite positive measure on $R$. Assume every child has at least $\epsilon>0$ times its parent's mass. Use half-open intervals with the last endpoint included. No independence or stationarity is required. Let $\mu$ be the sum of the images of $\sigma$ under $E=\pm r^3$.

**Claim.** With the notation of [#142](weyl-barrier.md),
\[
 \liminf_{L\to\infty}\|h(-L)T_L^{-1/2}\|>0 .
\]
The constant can depend on the measure. This extends the phenomenon of [#143](weyl-singular.md) to biased binary digits, including singular measures carried by sets of arbitrarily small positive Hausdorff dimension. It concerns the remainder estimate only. It gives no obstruction to realizing the Weyl ratios by other means.

**Idea.** At each point of the contact interval the phase forces a nearby error. Polynomial localization gives that error some width. A subdivision can assign tiny mass to the resulting interval if it lies across a boundary from the distant past. Most cells avoid those boundaries at all relevant distances.

## 1. An error near each center

Put $D=\log_B(1/\epsilon)$. Each child also has mass at most $\rho=1-(B-1)\epsilon<1$ times the parent mass. Thus there are no atoms and every interval of length $u$ inside $R$ has mass at least $c u^D$ by including a full cell of length comparable to $u$.

Use the graph representation from #142 §1. On the positive ray write $F_L(r)=f_L(cr)$, $c=\sqrt3/2+i/2$. Its $L^2(\sigma)$ norm is bounded independently of $L$, and the same holds on the reflected ray. The degree $\lceil4L\rceil$ Taylor approximation of #142 §3 has exponentially small uniform error. For any such polynomial attaining its maximum modulus $M$, Markov's inequality gives modulus at least $M/2$ on an interval of length $c_1/L^2$. Applying the mass bound gives $M=O(L^D)$. Hence the moving contact certificate and maximum principle of #142 §§2–3 imply
\[
 |e^{iL(r+is)} F_L(r+is)|\le C L^A e^{-\delta Ls},
 \quad r\in I_0,\quad 0\le s\le\eta,\quad A=D+1,
\]
where $I_0=[0.919984,0.920016]$ and $\delta,\eta>0$ are fixed.

On $R$ the residual $b_L(r^3)/\gamma(r^3)$ equals
$u_L(r)=\kappa e^{-iLr}-F_L(r)$ up to an exponentially small term from the third root. Here $\kappa=(ic)^2$ has modulus one. Approximate $u_L$ uniformly with exponentially small error by a polynomial $p$ of degree $n=\lceil4L\rceil$ by the same Taylor estimate. Then $\sup_R|p|\le C L^A$.

Fix a closed subdivision cell $J$ strictly inside $I_0$. Fix an integer $k>A+2$ with $2k>2D+1$. Uniformly in $x\in J$ and large $L$,
\[
 \max_{r\in R}\frac{|p(r)|}{(1+L|r-x|)^k}\ge c_2>0.                 \tag{1}
\]
Indeed choose an integer $m$ with $2m>A+k+3$ and $0<2m\alpha<\delta/2$. The entire function
\[
 K_x(y)=L\left(\frac{\sin(\alpha L(y-x))}{\alpha L(y-x)}\right)^{2m}
\]
has positive limiting integral on $I_0$, uniformly in $x$, by rescaling. Its integral there against $(1+L|r-x|)^k$ is uniformly bounded. Integrate $K_x(y)e^{iLy}F_L(y)$ around the rectangle over $I_0$ of height $\eta$. The top is exponentially small. On each side the fixed horizontal separation from $J$ gives a bound $C L^{A+1-2m}e^{-\delta Ls/2}$ for the integrand. Thus the bottom integral tends uniformly to zero. The corresponding integral with $F_L$ replaced by $\kappa e^{-iLy}$ stays bounded away from zero. Subtraction and the weighted integral bound prove (1).

## 2. The error has width

Take a maximizing point $y$ in (1), and put $H=1+L|y-x|$. Since $k>A$, all such $y$ approach $J$ uniformly. In particular they stay away from the endpoints of $R$. Maximality and the triangle inequality give
\[
 |p(y)|\ge c_2 H^k,\qquad |p(r)|\le |p(y)|(1+L|r-y|)^k.
\]
We claim $|p(r)|\ge |p(y)|/2$ for $|r-y|\le c_3/L$. To see this write $r=1+d\cos\theta$, $y=1+d\cos\phi$. Multiply $p(1+d\cos\theta)$ by
\[
 \left|\frac1n\sum_{j=0}^{n-1}e^{ij(\theta-\phi)}\right|^{2k}.
\]
The multiplier equals one at $\phi$ and is bounded by $\min(1,\pi/(n|\theta-\phi|))^{2k}$ using circular distance. The product therefore has supremum at most $C_k|p(y)|$ and degree at most $(k+1)n$. Its derivative is bounded by $C'_k n|p(y)|$ by the trigonometric Bernstein inequality (or Cauchy's estimate on a circle of radius $1/n$ about each unit point after clearing the negative powers). This proves the claim since the multiplier is at most one and $\sin\phi$ stays bounded away from zero.

## 3. Counting without assuming comparable neighbors

Let $l$ be the first level whose cell length $h$ is at most $1/L$, so $1/(BL)<h\le1/L$. Use centers $x$ of level-$l$ cells $Q\subset J$. Call a center good if, for each $M\le j\le l$, it is at least $hB^{j/2}$ from both endpoints of its ancestor $j$ levels up. Within each ancestor the bad boundary strips lie in its first and last descendants $\lfloor j/2\rfloor$ levels down. Their total mass is at most $2\rho^{\lfloor j/2\rfloor}$ times the ancestor mass. Choosing $M$ large makes the sum of these bounds over $j\ge M$, times $\sigma(R)$, less than $\sigma(J)/2$. Good cells therefore carry at least half of $\sigma(J)$.

For each good center take the $y$ of §2 and a cell $Q'$ containing $y$ at level $l+t$, with fixed $t$ so large that $B^{-t}<c_3$. On $Q'$ the modulus is at least $c_2H^k/2$. The cells $Q,Q'$ have a common ancestor at most
\[
 j=\min\big(l,\max(M,\lceil2\log_B(2BH)\rceil)\big)
\]
levels above $Q$, by the boundary condition or by using the root. Thus
$\sigma(Q')\ge\epsilon^{j+t}\sigma(Q)\ge c_4 H^{-2D}\sigma(Q)$ and
\[
 \sigma(Q)\le C H^{2D-2k}\int_{Q'} |p|^2\,d\sigma .
\]
For a fixed $Q'$ there are at most $C_B 2^v$ centers assigning to it with $2^v\le H<2^{v+1}$ by their spacing. Summing first over these centers and then over $v$ costs a bounded factor since $2k>2D+1$. Distinct cells at level $l+t$ are disjoint up to null boundaries. Hence $\sigma(J)/2\le C\int_R |p|^2 d\sigma$. Restoring the exponentially small errors and the factor $\gamma$, bounded away from zero, proves the claim by the graph identity.

## 4. Small dimension and an elementary example

Take independent binary digits with probabilities $p,1-p$, $0<p<1/2$. Consecutive cells with words $01\ldots1$ and $10\ldots0$ can have exponentially different masses. The child condition still holds. By the law of large numbers the negative log of the level-$l$ cell mass divided by $l\log 2$ tends almost surely to
\[
 s=\frac{-p\log p-(1-p)\log(1-p)}{\log 2}.
\]
For each $\eta>0$ the cells of mass at least $2^{-l(s+\eta)}$ number at most $2^{l(s+\eta)}$ for a probability law and eventually cover almost every point. Conversely, on a positive-mass subset of any full-measure set all cell masses are bounded above by $2^{-l(s-\eta)}$ for all large $l$ uniformly. Restrict the measure to that subset. An arbitrary interval meets at most two cells of comparable larger length up to endpoints, giving the same power bound for interval mass. These covering bounds give dimension $s$ for the measure. It is singular, atomless and of full support, and $s\downarrow0$ as $p\downarrow0$. The two energy maps are bi-Lipschitz on $R$.

[Finite checks](../spectral/checks/check_weyl_local.py) illustrate subdivision and polynomial localization. The proof uses the interval input in #142, with no numerical assumption on the surviving constant. Independent review and priority assessment pending.
