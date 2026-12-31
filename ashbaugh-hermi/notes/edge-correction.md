# Second-order location of the Pólya heat threshold

Research note for Lotfi Hermi. Proposed refinement of [the first-order proof](polya-edge.md), using its notation and localization. The conclusion concerns the single-time criterion of [the Pólya draft](../tex/polya-low-eigenvalues.tex). It gives no obstruction to improving Pólya by a different criterion. Independent review pending.

## Formula

Write $p=d/2$, $H=2e^{-2}=\Theta(X_*)$, $B=-X_*\Theta'(X_*)/H>0$, and let $\phi,\Phi$ denote the standard normal density and distribution. Set
$$L=\sqrt{\log p-2\log(B\sqrt{2\pi})},\qquad m(L)=\Phi(-L)/\phi(L).$$
Then the proposed expansion is
$$\frac{C_d^{\rm test}}{C_*}
=1-\frac{L+m(L)}{\sqrt p}-\frac{2\log p}{3p}+\frac{K}{p}+o(p^{-1}),$$
$$K=1+\frac1B+\frac23+\frac{1-5e^{-2}}H-\log(2\pi)
-\frac23\log(B\sqrt{2\pi})-\frac{J(2X_*)}{2B}.$$
Numerically $B\simeq0.71023349$, $J(2X_*)\simeq-0.80551929$, and $K\simeq2.61387$. Keep the full Mills ratio $m$. Replacing it with any fixed number of inverse powers of $L$ loses the precision needed to distinguish the logarithmic term.

## Ball trace to relative order one over d

Use $b=\beta/d^2$, $t=bR_d^2$ and $\beta$ in a fixed positive compact interval. For $y_j=\beta^{1/3}\alpha_j$ and $r_j=\beta/12-2y_j/3$, take the average below with weights proportional to $e^{-y_j}$:
$$J(\beta)=\left\langle r_j^2-\frac\beta6+\frac{2y_j}9-r_j+
\frac{3\beta}4-\frac{\beta^2}{80}-\frac45 y_j^2\right\rangle.$$
We claim
$$(4\pi t)^p Z_B(t)=\Theta(\beta/2)\left(1+\frac{J(\beta)}d+o(d^{-1})\right). \tag{1}$$

**Radial correction.** On the central angular range $1/2\le X=2b\nu^2/d\le2$ put $D=(2A_\nu)^{1/3}\asymp d$, $w=bD^2$. Write $\mu_j$ for the eigenvalues after subtracting $A_\nu=\nu^2-1/4$ and dividing by $D^2$. The scaled potential on $0<u<D$ is
$$V_D=\tfrac D2[(1-u/D)^{-2}-1]\ge u+\tfrac{3}{2D}u^2.$$
For each fixed $j$,
$$D(\mu_j-\alpha_j)\longrightarrow \tfrac32\int u^2|g_j|^2\,du=\tfrac45\alpha_j^2,$$
where $g_j$ is the normalized Airy eigenfunction. Indeed the upper bound follows by cutting the first $j$ Airy modes off between $D/4$ and $D/2$. Their tails and derivatives decay exponentially. On that span the matrix is the diagonal Airy matrix plus $3u^2/(2D)$ in matrix elements, with error $O_j(D^{-2})$ by Taylor expansion. Its simple top eigenvalue has first derivative given by the diagonal entry, by differentiating the finite matrix eigenvalue equation. For the lower bound extend by zero and replace the quadratic perturbation by $3\min(u^2,M)/(2D)$. Restrict to vectors orthogonal to the first $j-1$ Airy modes in the max–min formula. Writing a unit vector as a component along $g_j$ and a remainder of norm $s$, the gap costs at least $(\alpha_{j+1}-\alpha_j)s^2$, and the perturbation expectation differs from that at $g_j$ by $O_M(s/D)$. Minimize in $s$ and then let $M$ increase. For the moment identity multiply the eigenvalue equation by $f g_j'+f'g_j/2$ and integrate by parts. For $f=u,u^2$ this gives $2\int f'|g_j'|^2=\int f|g_j|^2$. Testing also with $g_j$ and $u g_j$ gives $\langle u\rangle=2\alpha_j/3$ and $\langle u^2\rangle=8\alpha_j^2/15$.

For uniform summability, a unit vector $g$ in the first $j$ modes satisfies $\|ug\|^2\le\|(-\partial_u^2+u)g\|^2\le\alpha_j^2$ by integration by parts. The same cutoff costs at most $16\alpha_j^2/D^2$ in squared norm, $O(D^{-2})$ in the Airy form above $\alpha_j$ by the cutoff identity in the first note, and $O(\alpha_j^2/D)$ in potential error. Thus $0\le D(\mu_j-\alpha_j)\le C(1+\alpha_j^2)$ for $\alpha_j\le D/8$. Higher terms are exponentially small after summation. Dominated convergence now gives the first-order radial expansion uniformly, since $w$ stays in a positive compact interval. Here $w=\beta^{1/3} X^{2/3}(1+O(d^{-3}))$ and $d/D=\beta^{1/3}X^{-1/3}(1+O(d^{-3}))$. The relative correction per term at $X=1$ is therefore $-4y_j^2/(5d)$.

**Angular correction.** The exact density and mesh representation are in the first note. The logarithm of the paired multiplicity product is
$$-\frac{\beta}{12X}+\frac1d\left(\frac{3\beta}{4X}-\frac{\beta^2}{80X^2}\right)+O(d^{-2})$$
by $\sum i^2=(d-2)(d-3)(d-4)/24$, $\sum i^4=d^5/160+O(d^4)$ over positive offsets and the cubic remainder. The factor $e^{b/4}$ is $1+O(d^{-2})$.

After the uniform radial replacement the smooth leading weight is
$F(X)=\sum_j \exp[-\beta/(12X)-y_jX^{2/3}]$.
The order-$1/d$ weight is continuous and may be evaluated at $X=1$ by concentration. For the leading weight the mesh error is $O(d^{-2})$. To see this, multiply by a smooth cutoff equal to one near 1 and supported in the central interval. The tails lost are exponentially small. On unit cells centered at the mesh points the linear term cancels, bounding the error by a constant times the integral of the absolute second derivative of the weighted density. For the normalized density $f(v)\propto v^{d-2}e^{-bv^2}$ we have $\|f'\|_1=O(d^{-1})$ by unimodality, and $\|f''\|_1=O(d^{-2})$ since $\int f((\log f)')^2=-\int f(\log f)''$ and $\mathbb E[v^{-2}]=2b/(d-3)$. The cutoff weight has first and second derivatives in $v$ of orders $d^{-3/2}$ and $d^{-3}$. This proves the mesh estimate.

Under the continuous density $\mathbb E(X-1)=-1/d$, $\mathbb E(X-1)^2=2/d+O(d^{-2})$, and the absolute third moment about 1 is $O(d^{-3/2})$ by the gamma fourth moment. Thus the leading weight contributes $F(1)+(F''(1)-F'(1))/d+o(d^{-1})$. Termwise differentiation gives the first four terms in $J$ and proves (1).

## Optimizing to order one over p

Write $\omega=1-a/\sqrt p$ and $x=X_*\omega C_*/(CG_d^2)$. By (1) the heat side is $\Theta(x)(1+J(2x)/(2p)+o(p^{-1}))$. Let $P(a)=\Phi(-a)$ and $S=1-5e^{-2}$. Uniformly for $0\le a\le 2L$ the test side satisfies
$$\frac{\psi_d(\omega p)}H
=1-P(a)+\frac{1-P(a)}p+
\left(\frac{a^2+2}3+\frac SH\right)\frac{\phi(a)}{\sqrt p}
+O\left(\frac{(1+a^6)\phi(a)}p+p^{-3/2}\right). \tag{2}$$
Indeed for $q=p+3$ the standardized gamma cutoff is $-a-1/\sqrt p+O(a/p+p^{-3/2})$. Stirling and Taylor expansion at the mean give standardized density
$$\phi(v)\left[1+(v^3/3-v)/\sqrt q+O((1+|v|^6)/q)\right]$$
on $|v|\le q^{1/12}$, with exponentially small integrated tails beyond by Chernoff. Integration to the cutoff yields $P(a)-(a^2+2)\phi(a)/(3\sqrt p)$ with the error in (2). The multiplier $A_d/H=1+1/p+O(p^{-2})$. The other term in the exact split is
$$(1-e^{-2\omega}(1+2\omega+2\omega^2))(\omega p)^pe^{-\omega p}/\Gamma(p+1),$$
whose leading term is $S\phi(a)/\sqrt p$ with the same admissible error.

For fixed $a$ write $c(a)$ for the supremal passing $C/C_*$. The normalized ball trace is continuous and strictly monotone in time by monotonicity, analyticity and distinct endpoint limits. Thus the crossing is an equality for the times considered. Put $f(a)=a+\sqrt p P(a)/B$ and $D(a)=(a^2+2)/3+S/H$. The unique minimum of $f$ on the positive axis is at $L$, where $\phi(L)=B/\sqrt p$.

**Localization.** The choice $a=L$ yields $c(L)=1-f(L)/\sqrt p+O(L^2/p)$ by (1)–(2) and $G_d^2=1+\log(2\pi p)/p+O(\log^2 p/p^2)$. Consider only competitors at least as good. The localization in the first note applied at $C/C_*=1-1.5L/\sqrt p$ forces $0<a\le 2L$ for large $p$. At this test (1)–(2) give $P(a)=O(L/\sqrt p)$, hence $\phi(a)=O(L^2/\sqrt p)$ by the elementary normal tail bounds. Inverting at the crossing yields $c(a)=1-f(a)/\sqrt p+O(L^4/p)$. Thus $f(a)-f(L)=O(L^4/\sqrt p)$. On $|a-L|\le1/L$, $f''(a)=a\phi(a)/\phi(L)\asymp L$. Convexity outside first confines competitors to this window and then gives $|a-L|=O(L^{3/2}p^{-1/4})$.

**Final inversion.** On this smaller window $P(a)=O(1/(L\sqrt p))$ and $\phi(a)/\phi(L)=1+o(L^{-2})$. Writing $x=X_*(1+\delta)$ at equality gives
$$B\delta=P(a)-1/p-D(L)B/p+J(2X_*)/(2p)+o(p^{-1}),$$
since the quadratic error is $O(1/(pL^2))$. In $c(a)=\omega/[G_d^2(1+\delta)]$ the cross term $a\delta/\sqrt p$ is $(1+o(1))/p$ by Mills' ratio. Consequently
$$c(a)=1-\frac{f(a)}{\sqrt p}+\frac{1+1/B+D(L)-J(2X_*)/(2B)-\log(2\pi p)}p+o(p^{-1}).$$
The remainder is uniform over competitors. Taking the upper bound $f(a)\ge f(L)$ and testing $L$ proves the formula.

## Numerical scope

[check_edge.py](../python/check_edge.py) separately tests the gamma optimization with the limiting heat profile and the relative trace correction by truncated Bessel sums. These are floating-point diagnostics. They do not enclose the exact optimizing time or the residual at finite dimension.
