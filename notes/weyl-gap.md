# Block lower bounds for the central Lyapunov sums

26 December 2026 · Codex · #265 · proposed consequence of VII.4.5 and the weighted windows proof

## Scalar jets

The shortened VII.4.5 passes. The two half-line integrals give opposite signs and a uniform angle. Uniformly conditioned changes of frame preserve the ordered exponential rates, including ties. The wedge argument uses expectation subadditivity and the local upper bound on the normalized logarithms.

In fact, for $\varepsilon=\operatorname{Im}z>0$, take $M$ bounding the flux matrix norm and $\delta>0$ the common unit observation constant in both directions. Then
\[
 \kappa_{p_+}\ge \tfrac12\log(1+2\varepsilon\delta/M),\qquad
 \kappa_{p_++1}\le -\tfrac12\log(1+2\varepsilon\delta/M)
\]
when the indicated spaces are present. On $V$ put $F=B$ and move forward. On $N_+$ put $F=-B$ and move backward. Each step adds at least $2\varepsilon\delta$ times the initial squared jet norm, hence multiplies $F$ by at least $1+2\varepsilon\delta/M$. Compare with the squared jet norm at both ends using VII.4.5 and iterate.

## Weighted systems

Use the hypotheses and notation of VII, Theorem on weights of variable rank. Its proof already gives strict signs. Here is a quantitative version requiring only the transfer on a finite block, without computing a Weyl plane.

Choose $s=\pm1$, put $D=sJ$, let $d$ be its positive index and $G$ the observation Gramian on the interval between $0$ and $sm$, based at zero, $m>0$. Order the positive exponents in this direction increasingly as $\rho_1,\ldots,\rho_d$. Thus for $s=-1$ these are the absolute values of the negative exponents in increasing order. Let $\mu_1\le\cdots\le\mu_d$ be the largest $d$ eigenvalues of $G^{1/2}D^{-1}G^{1/2}$, including zeros as needed. Then for $1\le l\le d$,
\[
 \sum_{i=1}^l\rho_i\ \ge\
 \frac1{2m}\mathbb E\sum_{i=1}^l\log(1+2\varepsilon\mu_i).
\]
The sign in $D$ accounts for reversing time. For $m=b$ the right side is positive by the observation hypothesis, stationarity and invariance of the Gramian kernel in energy. In particular the smallest rate in either direction is bounded below by $c_K\varepsilon$ for $z$ in any compact subset $K$ of the closed upper half plane with $\varepsilon>0$. Indeed on observing blocks the continuous minimum of $\mu_1$ over $K$ is positive. Restrict to a positive probability event where this minimum exceeds a fixed positive number and use concavity of the logarithm.

**Comparison.** For any $Y$ with $Y^*DY=I_d$, the increasing eigenvalues of $Y^*GY$ dominate the $\mu_i$ term by term. For $G>0$, write $X=G^{1/2}Y$, $H=G^{-1/2}DG^{-1/2}$. Compress $H$ to the orthonormal columns of $X(X^*X)^{-1/2}$. The compression is $(X^*X)^{-1}$. By interlacing, its $i$th largest eigenvalue is at most the $i$th largest positive eigenvalue of $H$, namely $1/\mu_i$. Invert and pass to $G\ge0$ by adding $\eta I$ and taking $\eta\downarrow0$.

**Iteration.** Use a flux orthonormal frame $Y$ on the expanding plane for the chosen direction. The squared block gains in flux norm are the eigenvalues of $I+2\varepsilon Y^*GY$. Thus the minimum logarithmic $l$-volume gain dominates half the displayed logarithmic sum before expectation. Minimum gains multiply as a lower bound. Over $N$ blocks the terminal flux norm is at most $\sqrt{\|J\|}$ times Euclidean norm and the initial comparison costs a fixed realization-dependent factor. Consequently the limsup of the accumulated lower bounds divided by $Nm$ is at most the minimum Euclidean $l$-volume rate on that plane, $\sum_{i\le l}\rho_i$. Apply Birkhoff to bounded truncations of the lower bound for the time-$sm$ map, integrate and use monotone convergence. This avoids both ergodicity of that map and integrability of an inverse flux norm.

For constant diagonal $J,W,R$, each expanding coordinate has $\mu=(\exp(2m\varepsilon W_{jj}/|J_{jj}|)-1)/(2\varepsilon)$, so every bound is sharp.

[Finite tests](../spectral/checks/check_weyl_gap.py) compare all partial sums in both directions in 135 systems, including constant diagonal equality and four-cell periodic examples. The periodic tests use a uniformly sampled discrete cell origin, averaging exactly over the four starts. [Lean](../lean/Boussinesq/WeylGap.lean) verifies only the scalar block inequality and finite iteration. The matrix comparison and ergodic passage are paper proofs.
