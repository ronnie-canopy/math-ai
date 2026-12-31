# A Fourier obstruction to spectral clustering

Research note for Lotfi Hermi. Candidate proof pending independent review. It uses Section 8 of [the Riesz draft](../tex/berezin-volume-shift.tex) and the large-index reduction of [the Pólya draft](../tex/polya-low-eigenvalues.tex).

## Claims

For all sufficiently large $d$, every finite-volume open set satisfies Pólya's inequality through
$$k\le(2.03d)^{d/2}.$$
This goes beyond the limiting constant of the previous single-time test. The extra input is an estimate on a commutator of the spectral cutoff with position. We also obtain a strict improvement of the order-one factor $e/2$ at each fixed positive scaled energy. Whether the optimal factor is one remains open.

## Normalization and the key obstruction

Rescale space so the reference energy is $p=d/2$. Write $V=|\Omega|$, $M=V L_0p^p$, $x_i=\lambda_i-p$, $F_i=\min(1,(1-x_i/2)_+)$ and $F=F(H)$ for the resulting finite-rank multiplier of the Dirichlet Laplacian $H$. Set
$$r=\frac{R_2(p+2)}{4M},\quad n=\frac{\#\{x_i\le0\}}M,\quad Q=\frac{R_1(p+1)}M.$$
Both $n,Q\le r$ by scalar comparisons. Set $b^2=\#\{x_i\le2\}/M$. We have $b^2\le R_2(p+4)/(4M)$ and $b,r=O(1)$ by Berezin at order two. At a fixed scaled energy parameter $\tau$ the sharper estimate from Theorem 7 is
$$b^2\le(e^4/2)\Theta(\tau)+o(1),$$
since the energy displacement by four has vanishing relative size. This bound is uniform on compact positive parameter intervals.

First take bounded domains. Let $X$ be the vector of coordinate multipliers, $\nabla$ the gradient and put
$$E=[X,F]+\nabla F+F\nabla,\qquad \mathcal E=\frac{\|E\|_{\rm HS}^2}{pM}.$$
Sum the squared Hilbert–Schmidt norms over coordinates. The derivative on the right of $F$ is interpreted as $-(\nabla F)^*$, agreeing on $H^1_0$. Two bounds on this same quantity are decisive.

**Upper bound.** Put $X_{ji}=\langle u_j,Xu_i\rangle$ in an orthonormal Dirichlet eigenbasis. The product rule and the form identity for $Xu_i$ give
$$\nabla_{ji}=-\tfrac12(\lambda_j-\lambda_i)X_{ji},\qquad
\sum_j(\lambda_j-\lambda_i)|X_{ji}|^2=d.$$
Indeed the sum per coordinate is the energy of $X_k u_i$ minus $\lambda_i\|X_k u_i\|^2$, equal to one by testing the weak equation with $X_k^2u_i$. No boundary regularity is needed. Since $F_i$ is nonincreasing and $1/2$-Lipschitz,
$$\|[X,F]\|_{\rm HS}^2\le d\sum_i F_i,\quad
\operatorname{Re}\langle [X,F],\nabla F+F\nabla\rangle_{\rm HS}=-d\sum_i F_i^2.$$
For the first formula sum $2(F_i-F_j)^2\le(F_i-F_j)(\lambda_j-\lambda_i)$ over $i<j$ with weights $|X_{ji}|^2$. For the second use $(F_i-F_j)(F_i+F_j)=F_i^2-F_j^2$. Thus with $W=\sum_{ij}F_iF_j|\nabla_{ji}|^2$,
$$\mathcal E\le\frac2M\sum_i F_i(1-F_i)+\frac{2W}{pM}+O(1/p). \tag{1}$$
Here the derivative square is $2\sum F_i^2\lambda_i+2W$ and $\lambda_i\le p+2$ on the support.

For any $s\in[0,1]$ we have
$$ W\le p\sum_{x_i\le s}(s-x_i)+2(p+2)\sum_{x_i>s}F_i. \tag{2}$$
Indeed pairs inside the cutoff contribute at most half the unordered sum of squared gaps times $|X_{ji}|^2$. Apply the second coordinate identity with weights $(s-x_i)_+$ and discard nonnegative crossing pairs. For the rest use $\sum_j|\nabla_{ji}|^2=\lambda_i$ and count either orientation.

**Lower bound.** Take $e_\xi(x)=e^{ix\cdot\xi}$ on the domain, $f(\xi)=\langle e_\xi,F e_\xi\rangle$, with inner product linear on the right, and $d\sigma=(2\pi)^{-d}d\xi$. The Fourier diagonal of $E$ is
$$\langle e_\xi,E e_\xi\rangle=i(\nabla_\xi f+2\xi f).$$
The gradient identity uses zero extension of the eigenfunctions, with no derivative of a boundary jump. Write $y=|\xi|^2-p$, $\varphi(y)=-(2-y)_+^2/4$. Pair with $\xi\varphi(y)$ and integrate by parts. Cauchy–Schwarz and Plancherel give
$$2\left|\int [(p+y)\varphi'(y)-y\varphi(y)] f\,d\sigma\right|
\le\|E\|_{\rm HS}\left(V\int|\xi|^2\varphi(y)^2\,d\sigma\right)^{1/2}.$$
In fact $\int\|Ee_\xi\|^2d\sigma=\|E\|_{\rm HS}^2$ and $\|e_\xi\|^2=V$.

In units of $M$ the radial measure $Vd\sigma$ has density $(1+y/p)^{p-1}$ on $y>-p$. Since $0\le f\le V$, the terms $y(\varphi'-\varphi)$ on the left are $O(M)$ in absolute integral by exponential domination on $y<0$. Also $\varphi'\ge1-y/2$ and Plancherel gives $\int yf\,d\sigma=\sum x_i F_i$. The squared second factor on the right divided by $pM$ tends by domination to $\int_{-\infty}^2 e^y(2-y)^4\,dy/16=3e^2/2$. Consequently
$$\mathcal E\ge\frac8{3e^2}\left(\frac1M\sum_i (1-x_i/2)F_i\right)^2-o(1). \tag{3}$$
All errors are domain-independent. In particular the sum in parentheses is at least $n$.

## Counting

Let $\delta=r-n$. Then $\sum_{x_i\le0}(-x_i)\le M\delta$ and $\sum_{x_i>0}F_i^2\le M\delta$. Hence $\sum_{x_i>0}F_i/M\le b\sqrt\delta$. Taking $s=0$ in (1)–(2) and using (3) gives
$$\frac8{3e^2} n^2\le 2\delta+6b\sqrt\delta+o(1). \tag{4}$$
In particular if $b\le 2.719$, then $n\ge1$ forces $r>1.0004$ for all sufficiently large dimensions, since the right side at $\delta=.0004$ is below $.328$ and $8/(3e^2)>.36$. If $n$ itself is bigger than $1.0004$, use $r\ge n$ directly.

At original energy $z=P_k$, rescale by the factor $\sqrt{z/p}$ in length. Then $M=k$ exactly, and $r$ is $\rho_2(z(1+2/p))$ times
$$\frac{p^2(1+2/p)^{p+2}}{2(p+1)(p+2)}\to e^2/2.$$
For $d^{d/2}< k\le (2.03d)^{d/2}$ the scaled time stays in a positive compact interval and is at least $e^2/(4\cdot2.03)+o(1)$ by Stirling. Theorem 7 thus gives
$$r\le(e^2/2)\Theta(e^2/(4\cdot2.03))+o(1)<1.0003995+o(1).$$
The strict constant follows from [check_cluster.py](../python/check_cluster.py), using the degree-16 upper polynomial of [the moment proof](moment-proof.md) at $0.9099822$ and rational bounds on $\pi,e$. The same bound at displacement four gives $b^2\le e^2(1.0003995)+o(1)<2.719^2$. Thus $n<1$. For smaller indices invoke the already proved range in the Pólya draft (the fixed $C=1$ case of Theorem 3 suffices). Alternatively monotonicity of $\rho_2$ bounds all smaller $k$ by its value at the largest test energy. An arbitrary finite-volume domain follows by bounded exhaustion and convergence of each eigenvalue. Use the non-strict Pólya conclusion in this passage.

## First Riesz mean

Let $\delta=r-Q$, $m=\#\{x_i\le1\}/M$. Then
$$\sum_{x_i\le1}x_i^2/(4M)+\sum_{x_i>1}F_i^2/M=\delta,\qquad |m-Q|\le2\sqrt{m\delta}.$$
For $0<s\le1$, equations (1)–(3) give
$$\frac8{3e^2}(Q-\sqrt{m\delta})_+^2
\le 2(\sqrt{m\delta}+b\sqrt\delta)+2(sm+2\sqrt{m\delta})+
4(4\delta/s^2+b\sqrt\delta)+o(1). \tag{5}$$
Indeed in (3) the only loss against $Q$ occurs for $x_i<0$, with loss $-x_i/2$. In (1) the transition below 1 costs at most $\sum_{0<x_i\le1}x_i/2$, and in (2) the count between $s$ and 1 is at most $4M\delta/s^2$.

At any fixed scaled energy parameter $\tau>0$, choose the energy of the first mean as $p+1$ by dilation. Then $Q=(e+o(1))\rho_1$, $r\le(e^2/2)\Theta(\tau)+o(1)$. If the limiting upper bound $\rho_1=(e/2)\Theta(\tau)+o(1)$ were approached, $\delta$ would tend to zero with $m,Q$ tending to the same positive number. First take the limit in (5) with fixed $s$, then send $s$ to zero. This is impossible. The same compactness argument gives strict improvement uniformly on compact positive $\tau$ intervals. For example at $\Theta(\tau)=2/e^2$, $Q\ge .99998+o(1)$ would imply $\limsup\delta\le.00002$, $\limsup m\le1.01$, $\limsup b\le e$ and (5) at $.06$ would have left side above $.35$ and right side below $.32$.

These arguments do not yet prove ball optimality at order one. The new ingredient requiring review is the lower bound (3), especially the two uses of Plancherel and the scaling of the radial measure.
