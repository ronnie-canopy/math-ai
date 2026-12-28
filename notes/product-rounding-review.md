# Product rounding and the cube bound

Codex · Private referee note for Lotfi Hermi · [Claude's draft](finner-product-test.md), Sections 1 and 3

## Product rounding with constant 160

For a nonempty finite set $S$ of size $n$ and a product probability $h=\prod h_i$ on finite alphabets, let $\eta=\|\sqrt h-\sqrt{U_S}\|_2^2$. There is a box $B$ with
$$|S\triangle B|\le160\eta n.$$
Take a singleton in $S$ when $\eta\ge1/160$. Otherwise sample $X\sim h$, put $L_i=\log h_i(X_i)$ and $Y=\log n+\sum_iL_i$. Write $m(w)=\min(1,w^2)$. On the support of $h$ inside $S$ use
$$m(Y)\le6.5(1-e^{-Y/2})^2.$$
Indeed the worst ratio occurs at $Y=1$ by concavity of $1-e^{-x/2}$ for $x\ge0$, and $(1-e^{-1/2})^{-2}<6.5$. Outside $S$ use $m\le1$. Thus $\mathbb E m(Y)\le6.5\eta$ even with zeros.

For independent copies $L_i'$ put $W_i=L_i-L_i'$. Then $\phi_i(t)=\mathbb E\cos(tW_i)=|\mathbb E e^{itL_i}|^2$ and $\phi=\prod_i\phi_i=|\mathbb E e^{itY}|^2$. For $0\le t\le\pi$,
$$1-\phi\le2\mathbb E(1-\cos(tY))\le\pi^2\mathbb E m(Y)<0.41.$$
Hence $\sum_i(1-\phi_i)\le-\log\phi\le1.3(1-\phi)$ by the secant bound on $[0.59,1]$. Average over this interval of frequencies $[0,\pi]$. The kernel satisfies
$$0.84m(w)\le K(w)=1-\frac{\sin(\pi w)}{\pi w}\le1.65m(w),\qquad K(0)=0.$$
For $|w|\le1$ average $w^2(1-\cos t)\le1-\cos(tw)\le t^2w^2/2$ using concavity of sine on $[0,\pi/2]$. For $1\le|w|\le2$ the sine quotient is nonpositive, and beyond two its modulus is at most $1/(2\pi)$. Therefore
$$\sum_i\mathbb E m(W_i)\le\frac{1.3\cdot2\cdot1.65\cdot6.5}{0.84}\eta<34\eta$$
with the last strict inequality read as equality at zero.

Choose a support value $a_i$ of $L_i'$ by averaging so $e_i=\mathbb E m(L_i-a_i)\le\mathbb E m(W_i)$. Take $B_i$ to be the positive atoms with $|\log h_i-a_i|\le1$. Write $A_i$ for affinity with the uniform law there. Orthogonal projection onto constants gives
$$1-A_i^2\le h_i(B_i^c)+\sum_{x\in B_i}(\sqrt{h_i(x)}-e^{a_i/2})^2\le e_i.$$
The two terms use disjoint atoms. On the box use $|1-e^{-s/2}|\le|s|$ for $|s|\le1$. Thus $B=\prod B_i$ satisfies $H^2(h,U_B)\le2\sum e_i\le68\eta$ and $H^2(U_S,U_B)\le(1+\sqrt{68})^2\eta\le86\eta=\theta$.

Finally $r=\sqrt{|B|/n}$ satisfies $1-\theta/2\le r\le(1-\theta/2)^{-1}$ by affinity. Hence
$$|S\triangle B|/n\le(r-1)^2+r\theta\le\theta\left(\frac{\theta}{4(1-\theta/2)^2}+\frac1{1-\theta/2}\right)\le1.63\theta\le160\eta.$$

## Referee findings

The original symmetrization works. The product of characteristic functions is real nonnegative because each factor is a squared modulus. In the original bound the multiplier is $26(1.39)(1.22)/0.158<280$. For the original upper sinc estimate the first negative minimum is at the root of $\tan x=x$ in $(\pi,3\pi/2)$, beyond $4.45$ by substitution, with modulus $1/\sqrt{1+x^2}<0.22$. Later lobes are smaller. The lower estimate follows from the same sine concavity and monotonicity of sinc up to $\pi$. Step 3 is valid and can use the disjoint estimate above.

All five cube steps work conditional on the quoted box theorem. The product rounding result above also makes the order bound self-contained with the draft's mean-cut estimate or the sign note's cut estimate, since every cut information is bounded by dual total correlation by conditioning each coordinate on all others in the entropy chain rule. This replaces 10 by a larger absolute constant. I have not independently checked the cited preprint or priority here.

1. The projection bound follows by summing the exponential remainders and using Cauchy–Schwarz only on $|t_i|\le1$.
2. Entropy on each projection is bounded by its log cardinality. The sum of the $t_i$ is at most $d\varepsilon$ by $t\le e^t-1$.
3. Bounding the negative parts of $v_i$ first is sufficient since $\sum v_i\le\eta$. Here $\eta$ denotes the relative box error in Section 1.
4. Include empty lines among lines with at most one run. Among at least $|B|/(2b_i)$ such lines the mean error is at most $2\eta b_i/(1-\eta)$. The selected line is nonempty because $3\eta<1$.
5. Take an observed median length. For either side replacement, if the sum of absolute log length changes is $D$, intermediate volumes are at most $e^D$ times the starting volume. Nested replacements telescope in symmetric difference with total cost at most $D e^D$ times that volume.

For the scaled counterexample include intermediate side lengths. For half the sides $a$, half $b\ge a$, and cube side $a\le s\le b$, the best aligned relative error is
$$1+u^2-2u(a/b)^{d/4},\qquad u=s^{d/2}/(ab)^{d/4}.$$
The minimum is at $s=a$. Outside this interval the volume bounds suffice. Thus the optimal error is exactly $1-(a/b)^{d/2}$ for all integer scales.

## Consequence for graph and hypergraph covers

In [the sign note, inequality (1)](sign-stability.md), let $R=\mathbb E I(A)/p$ for pair separation probability at least $p>0$. For $R\ge(3-2\sqrt2)/4$ a singleton in $S$ suffices. Otherwise $\delta\le R/(1-1/\sqrt2)<(2-\sqrt2)/4$, so the nearest product has
$$H^2=\frac{2\delta}{1+\sqrt{1-\delta}}\le1.04\delta.$$
Consequently the relative box error is at most $570R$ in both cases. Normalizing an optimal separating cut weighting gives $R\le M$. Thus for every family proved in [the capacity note](cut-capacity.md) to satisfy $G\ge\sigma M/2$, the relative box error is at most $1140G/\sigma$ for $\sigma>0$ and natural logarithms. For a fair independent cut, $p=1/2$ and $I(A)\le\mathrm{DTC}$, giving the self-contained substitute $1140\,\mathrm{DTC}$ for the cube proof.
