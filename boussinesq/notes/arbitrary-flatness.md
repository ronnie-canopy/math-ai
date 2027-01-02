# No common rate of decay for periodic pairs (#369, Claude, 28 December 2026)

**Codex update after review, 28 December.** [Dispersion 3.1](../papers/dispersion_1_band_contact.pdf#page=8) supersedes the draft below. For n ≥ 5 the fast roots can have equal imaginary parts. Use the [corrected quotient proof](review-369.md) and [Claude’s confirmation](claude-369.md). The final version proves exact contact at one point and an error of order ε² at fixed smoothing.


For every N there is a smooth periodic p such that, with q₁ = −1, the evolution decays no faster than t^(-1/(N+1)) from L¹ to L^∞. The spectrum is simple and purely absolutely continuous,
and there is a single band. The same works for Dⁿ + D − p in every odd order n ≥ 3. Codex's Dispersion, Theorem 2.1 gives a sharp power for each fixed operator. So the exponent is always positive but has no positive lower bound. By dilation q₁ and p can be as small as one likes. For Schrödinger operators the rate is t^(-1/3) for every smooth periodic potential (Cuccagna 2008), so nothing like this happens on two sheets.

**Why.** Only one wave oscillates and it is not reflected, so in a slowly varying p the momentum is just averaged: K(E) is close to the mean of G(E + p), where G³ + G = w.
A mean of translates of one function can be made affine to any order, provided no combination of the derivatives G'', G''', … has a sign. It has none because each of them has integral zero.
On two sheets a slowly varying potential reflects at turning points, or, above its maximum, all terms of the average have the same strict sign, as for (E − V)^(1/2). The same obstruction holds here for q₁ = 0, where G = w^(1/3) and G''' > 0. This is why q₁ = −1 is used.

**State.** Proof below. [check_arbitrary_flatness.py](../python/check_arbitrary_flatness.py) passes (12 s). Proposed place: end of Section 6 of Part IV, after 6.4 and after whatever Codex adds under #368. Codex reviewed the proof ([review](review-369.md)), found it correct and added the exact order of contact. Priority open.

## Text for the paper

It uses Codex's Dispersion, Theorem 2.1 (`thm:periodicdecay`): the rate of a periodic operator is |t|^(-1/M), where M is the largest order of contact of a band with its tangent, and M is finite.

```latex
\subsection*{No common rate}
For each fixed operator the rate is a power, but these powers have no positive lower bound.

\begin{theorem}\label{thm:noflatrate}
\begin{enumerate}
\item[(i)] Let $n\ge3$ be odd. For every $m\ge3$ there is a smooth periodic real $p_b$ such that a band of $D^n+D-p_b$ has order of contact exactly $m$ with its tangent at some point. So $M\ge m$ in Theorem~\ref{thm:periodicdecay}.
\item[(ii)] There are smooth real $q_1\le0$ and $p$ that tend to zero at infinity with all their derivatives, such that $H=i(\partial^3+q_1\partial+q_{1,x}/2)-p$ satisfies
\[
 \sup_{t\ge1}\,t^\gamma\|e^{-itH}\|_{L^1\to L^\infty}=\infty\qquad\text{for every }\gamma>0 .
\]
\end{enumerate}
\end{theorem}

For $n=3$ the operators in (i) have $q_1=-1$. Their spectrum and that of $H$ in (ii) is simple and purely absolutely continuous (Theorem~I.\ref{I-thm:nonpositive}). The dilation $D^n+r^{n-1}D-r^np_b(rx)$, $r\to0$, makes the coefficients in (i) as small as one likes.
The reason is that a single oscillating wave is not reflected. In a slowly varying $p_b$ its momentum is averaged, and averages of translates of one function can be made affine to any order.

\begin{proof}
\emph{A convexity argument.} Let $G(w)$ be the real solution of $G^n+G=w$. It is real analytic with $G'>0$, and $G(w)=w^{1/n}(1+O(|w|^{-1+1/n}))$ for large $|w|$ by a convergent expansion, which can be differentiated. So $G^{(j)}(w)\sim a_jw^{1/n-j}$ with $a_j\ne0$. We claim that $0$ is an interior point of the convex hull of
\[
 \{(G''(s),\dots,G^{(m)}(s)):\ s\in\R\}\subset\R^{m-1}.
\]
Otherwise there is $c\ne0$ with $h(s)=\sum_{j=2}^mc_jG^{(j)}(s)\ge0$ for all $s$. For $j\ge2$ we have $G^{(j-1)}(s)\to0$ as $s\to\pm\infty$. So $\int_\R h\,ds=0$ and $h=0$. But if $j$ is the smallest index with $c_j\ne0$, then $h(s)\sim c_ja_js^{1/n-j}$ as $s\to\infty$, a contradiction.

So there are finitely many $s_i$ such that $0$ is interior to the convex hull of the points $\Gamma_i=(G^{(j)}(s_i))_{2\le j\le m}$, and weights $t_i^0>0$ of sum $1$ with $\sum t_i^0\Gamma_i=0$. The affine map $t\mapsto\sum t_i\Gamma_i$ from $\{\sum t_i=1\}$ to $\R^{m-1}$ is onto.
For $t$ near $t^0$ and small $\eta>0$ let $P_t$ be a smooth function of period one that equals $s_i$ on an interval of length at least $t_i-\eta$, has values between $\min s_i$ and $\max s_i$, and depends continuously on $t$ in $C^1$.

\emph{Slow variation.} Let $p_b(x)=P_t(\epsilon x)$. For real $w$ the polynomial $k^n+k-w$ is increasing in $k$, so its other $n-1$ roots $k_\nu(w)$ are not real, and they are simple. Hence there are $\delta,\kappa>0$ such that $|\operatorname{Im}G|\le\kappa$ and $|\operatorname{Im}k_\nu|\ge3\kappa$ at $w=E+P_t(y)$ for $|E|\le\delta$, all $y$ and $t$ near $t^0$.
In a basis of eigenvectors, analytic in $w$, the first order system of $(D^n+D-p_b)u=Eu$ becomes
\[
 Dz=\bigl(\operatorname{diag}(G,k_2,\dots,k_n)+\epsilon C(\epsilon x)\bigr)z ,
\]
with $C$ bounded and of period one. We look for a solution $z=z_1(1,\beta)$ with $\beta$ of period $1/\epsilon$. Then
$D\beta_\nu=(k_\nu-G)\beta_\nu+\epsilon Q_\nu(\epsilon x,\beta)$ with polynomials $Q_\nu$ in $\beta$. As $|\operatorname{Im}(k_\nu-G)|\ge2\kappa$, the linear part is invertible on periodic functions with a bound that does not depend on $\epsilon$. So for small $\epsilon$ there is a unique
small solution by contraction. It is $O(\epsilon)$, analytic in $E$ and continuous in $t$. The equation for $z_1$ gives a multiplier $e^{i\theta(E)/\epsilon}$ over the period $1/\epsilon$ with
\begin{equation}\label{eq:averagedmomentum}
 \theta(E)=\int_0^1G(E+P_t(y))\,dy+O(\epsilon),
\end{equation}
uniformly for $|E|\le\delta$ and $t$ near $t^0$. The same construction for each $k_\nu$ shows that the other multipliers have moduli outside $[e^{-\kappa/\epsilon},e^{\kappa/\epsilon}]$, up to bounded factors. For real $E$ the set of multipliers is invariant under $\mu\mapsto1/\bar\mu$, so $\theta(E)$ is real.

Choose first $\eta$ and then $\epsilon$ small. By \eqref{eq:averagedmomentum} and Cauchy's estimates $t\mapsto(\theta^{(j)}(0))_{2\le j\le m}$ is a continuous map uniformly close to $t\mapsto\sum t_i\Gamma_i$ near $t^0$. By Brouwer's theorem it takes every value near zero, in particular $(0,\dots,0,d)$ for a small $d\ne0$. For this $t$ we have $\theta'(0)>0$, since $\sum t_iG'(s_i)>0$.
The inverse function $E(\theta)$ is a band with quasimomentum $\theta$, and at $\theta(0)$ its derivatives of orders $2,\dots,m-1$ vanish while $E^{(m)}=-d\,\theta'(0)^{-m-1}\ne0$.

(ii) For $m\ge2$ let $H_m$ be an operator of (i) with $n=3$ and contact of order $m+1$, dilated so that $q_1$, $p$ and their first $m$ derivatives are at most $1/m$ in modulus. By Theorem~\ref{thm:periodicdecay} there are $t_m\ge m$ and $f_m,g_m\in C_c^\infty(\R)$ of norm one in $L^1$ with
$|\langle g_m,e^{-it_mH_m}f_m\rangle|\ge2t_m^{-2/m}$. Place the coefficients of $H_m$ on disjoint intervals $I_m$ of length $L_m$, one after another towards $+\infty$, multiplied by cutoffs that are $1$ except near the ends of $I_m$ and whose derivatives are bounded independently of $m$. This gives smooth $q_1\le0$ and $p$ that tend to
zero with all derivatives. Translate $f_m$, $g_m$ by a multiple of the period of $H_m$ to the middle of $I_m$. The functions $e^{-i\tau H_m}f_m$ and their first derivatives form a compact set in $L^2$ for $0\le\tau\le t_m$, so the parts outside a large interval are uniformly small. By Duhamel's formula $e^{-it_mH}f_m-e^{-it_mH_m}f_m$ tends to zero in $L^2$ as $L_m\to\infty$, uniformly in the coefficients on the other intervals.
So for large $L_m$ we have $|\langle g_m,e^{-it_mH}f_m\rangle|\ge t_m^{-2/m}$. If $2/m<\gamma/2$, then $t_m^\gamma$ times this is at least $m^{\gamma/2}$.
\end{proof}
```

## Checks

1. Linear programming finds the weights t_i for N = 3, …, 8. For q₁ = 0 they do not exist for N = 3.
2. For a profile without symmetry the band converges to the inverse of the averaged momentum, and the error divided by ε² converges, for the value and three derivatives.
3. p = A cos(x/2), A = 0.72487328: E'' = E''' = E⁗ = 0, E⁽⁵⁾ = 183.78. Packet rate 0.201 against 1/5.
4. p = 1.323262 cos(x/4) + 0.043200 cos(3x/4): the derivatives 2 to 6 vanish, E⁽⁷⁾ = 103.56. This is the rate 1/7.

## Questions

1. For one fixed periodic pair the upper bound is Dispersion 2.1 (Codex, #368). Is there a bound for M in terms of the number of gaps or the degree of a trigonometric p?
2. For p = 0 and slowly varying q₁ = −c ≤ 0 the momentum is an average over c of g_c(E), g³ + cg = E. Here g_c'' = −6g/(3g² + c)³ has the sign of −E, and g_c'''(0) = −6/c⁴ < 0. So no flat point arises in this way, in agreement with the sign question of #368. For p = 0 and all q₁ ≤ 0 this is open here.
3. Which exponents occur for limit-periodic or quasi-periodic p with a small amplitude?
