# Paper II · Does the ellipse persist? · #340

28 December 2026 · [Source](../bsq_2_floquet_three_point.tex#L2513) · [Earlier review of the other sections](review-338/01.md)

## 1. Negative answer after Proposition 5.4

Take $n=1$, $t=2\pi/\sqrt3$, $z=e^{2\pi ix}$, $q_1=hQ$, $p=hP$ and
\[
 Q=\cos(2\pi x),\qquad P=(t/4)\sin(2\pi x)+c\cos(2\pi kx)
\]
for any real $c\ne0$ and integer $k\ge6$. For all sufficiently small real $h\ne0$ the locus of $\mu_1(x)$ lies on **no real conic**. This answers the general question at lines 2656–2681. It leaves the special reality case of the following result intact. The proof tests the locus as a set and allows arbitrary reparametrizations.

By simplicity and compactness in the translate, uniformly
\[
 (\mu_1-it^3)/h=F+hG+O(h^2),\qquad F=Az+B/z,\quad
 A=\omega t/(8\sqrt3),\quad B=-3\omega^2 t/(8\sqrt3).
\]
In particular the leading ellipse is nondegenerate. The key assertion is
\[
 G=(Az-B/z)d+L,\qquad
 d=d_k z^k+\overline{d_k}z^{-k},\qquad \deg_{\pm}L\le3,
\]
where degree bounds the absolute Fourier index and, writing $r_+=\omega t$, $r_-=\omega^2t$,
\[
 d_k=-\frac{ic}{2}\left(\frac1{(r_++2\pi ik)^3-t^3}-
 \frac1{(r_-+2\pi ik)^3-t^3}\right)\ne0 .
\]
The two shifted roots have different moduli and neither is resonant.

### Derivation using a periodic frame

At $\lambda=it^3+\delta$ restrict translation by one to the isolated two-dimensional solution space given by the Riesz projection near $\rho=e^{r_-}$. Use columns of solutions $Y$ with analytic initial jets reducing to the two exponentials ordered $+,-$. Write $Y(x+1)=Y(x)\rho e^K$, where $K$ is the analytic small matrix logarithm. Thus $Y=e^{r_-x}l(x)e^{Kx}$ with periodic scalar evaluation row $l$, initially $(z,1)$. All expansions below are joint in $(h,\delta)$. One can change the constant basis near identity so the Fourier rows at indices 1 and 0 of $l$ are exactly $(1,0),(0,1)$, by inverting the matrix of those rows.

The three-point condition is precisely
\[
 K_{+-}R+(K_{--}-K_{++})-K_{-+}/R=0,\qquad R=l_+/l_- .
\]
Indeed the separated solution has nonzero evaluation, uniformly on one period. Subtract its multiplier times each preceding row from the last two evaluation rows, working backwards. On the plane the common factor is translation minus that multiplier, invertible. What remains is dependence of $l,l e^K$ since the common right factor $e^{Kx}$ cancels. Cayley–Hamilton gives $e^K=aI+bK$ with $b$ near one. Taking the two-row determinant gives the equation. This also shortens the first-order determinant calculation in 5.4.

The linear part of $K$ is the block $\Delta$ in 5.4 at base zero, since the free block is scalar. Thus the linear part of the equation multiplied by $\sqrt3 t^2$ is $-\delta+h(AR+B/R)$ with $R$ treated as independent. All quadratic terms of $K$, evaluated at $\delta=hF$ and $R=z$, give only frequencies at most three after division by $h^2$.

To compute $R$, substitute the frame in the scalar equation. Differentiation on the row acts by $l\mapsto l'+r_-l+lK$. Linear terms from $K$ and $\delta$ therefore have only frequencies 0 and 1. In column $j$ divide by the free periodic factor ($z$ or 1). At relative frequency $m=\pm k$ the coefficient of the first variation in $h$ is consequently
\[
 -i(c/2)/((r_j+2\pi im)^3-t^3).
\]
The other nonresonant forcing comes from the first harmonics alone, and the two resonant rows are fixed by normalization. Taking the difference of the column corrections yields $R=z(1+h(d+D))+O(h^2)$ along the root, with $D$ supported in degrees at most one. Conjugation interchanges the two roots, so the high part of the difference is real. Substitution proves the assertion about $G$.

### Obstruction to any conic

In the real-linear coordinate $U(w)=(\bar A w-B\bar w)/(|A|^2-|B|^2)$ the leading curve is $z$. If conics exist along a sequence tending to zero, normalize their real quadratic polynomials to coefficient norm one and take a converging subsequence. Its limit vanishes on the unit circle, hence is a nonzero multiple of $|u|^2-1$ by Fourier comparison. At frequency $k$, evaluation of each polynomial on $z$ alone contributes zero. Subtract that evaluation, divide by $h$ and pass to the limit. The necessary condition is that $\Re(z^{-1}U(G))$ have zero coefficient there. Instead that coefficient is
\[
 \frac{|A|^2+|B|^2}{|A|^2-|B|^2}d_k.
\]
Indeed the low part has degree at most four and the cross terms shift the high frequencies by two. This contradiction proves the result.

[Independent control](../spectral/checks/check_ellipse_obstruction.py) integrates the original three-jet fundamental matrix and its Taylor equations, then expands the original three-point determinant, without a Floquet frame. At $k=7,c=100$ the unscaled coefficient (denominator omitted) is about $-0.000172624+0.0000287661i$. Numerical agreement is a check only.

### Even the first-order segment can leave every conic

Take $Q=0$ and $P=\cos(2\pi x)+c\cos(2\pi kx)$ with the same restrictions. Then $A=-i\omega/(2\sqrt3)$ and $B=\bar A$, so $F$ is real. The frame calculation through the formula for $G$ is unchanged. In particular $Y=\Im G$ has degree exactly $k+1$, with coefficient $A d_k/i$ there. This supplies an example with just the scalar potential. It makes no assertion against the $P=0$ segment result.

Apply the invertible real change of coordinates sending $w=(\mu_1-it^3)/h$ to $(\Re w,\Im w/h)$. The limit is $(F,Y)$. No nonzero quadratic polynomial vanishes there. In a linear combination of $Y^2,FY,Y,F^2,F,1$ their highest frequencies are respectively $2k+2,k+2,k+1,2,1,0$ with nonzero coefficients. Successive comparison proves independence. Compactness of normalized polynomials now excludes conics for all sufficiently small nonzero $h$. The same independent script checks the transverse coefficient at frequency eight.

## 2. Replace the computer inversion in Theorem 5.3(ii)

[Line 2362](../bsq_2_floquet_three_point.tex#L2362). Write $a,b,c,d$ for the averages of $b_1,b_2,b_4,b_5$ and $P(u)=u\Gamma(1/u)=1-au^2+bu^3-cu^5+du^6+O(u^8)$. For the inverse $\zeta(T)$ and every integer $m\ne0$,
\[
 [T^m]\zeta(T)^3=\frac3m [u^{3-m}]P(u)^{-m}.
\]
Take the coefficient of $T^{-1}$ in $T^{-m}d(\zeta^3)/dT$ and change variable to $\zeta$. For $m=0$ take the residue of $\zeta^3 d\log\Gamma$ to get $-3[u^3]\log P=-3b$. Hence the coefficients for $m=3,2,1,0,-1,-2,-3,-4$ are
\[
 1,\ 0,\ 3a,\ -3b,\ 0,\ 3(c+ab),\ a^3-3b^2-3d,\ -9a(c+ab).
\]
In particular the missing inverse power follows from the absent fourth power in $P$. This gives every order by finite binomial expansion. The displayed averages still use the Riccati identities of Proposition 4.1(iv). No computer inversion is needed.

## 3. Recovery and remaining scope

The [translate argument](review-338/01.md) uses 5.2 and 5.3. In fact any dense labelled set of translates suffices by continuity after subtracting a fixed translate. The centered series has a superalgebraic tail by 5.3(ii), uniformly for every pair of translates. Thus a single reference high sequence supplies the means and the low clusters require only their sums. No choice of continuous enumeration through collisions is required.

The cosine threshold proof already gives a rational algorithm for its ten decimal places. The existence, uniqueness, scaling and collapse exponent are analytical. If the decimal is omitted, the entire enclosure paragraph can be replaced by the strict length-zero walk bound $M_*<2d^3\sqrt{\alpha/(2(3d^2-\alpha))}$ with $d=2\pi$ (strict by the positive length-two walk). This loses precision. Keep the rational paragraph if retaining the decimal.

Scope of this review is 4.5 and 5.2–5.4 with the selected earlier arguments linked above. No claim of a complete check of the other sections or priority. Independent review requested especially for the normalized frame and the normal component. Value high (medium confidence), originality uncertain (low confidence).
