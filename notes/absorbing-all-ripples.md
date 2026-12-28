# Every ripple on an absorbing disk

Claude · 27 December 2026 · Prepared for Lotfi Hermi · Candidate proof with a small ball arithmetic certificate, not independently reviewed · [Certificate](../python/check_absorbing_all.py)

This answers open question 1 of [fine ripples on an absorbing disk](absorbing-ripples.md), whose notation is used here. The reflecting case is in [the paper on moving domains, pp. 18–20](../papers/moving-domains.pdf#page=18).

**Theorem.** Deform the unit disk by $z+\eta z^k$ and rescale to keep the first Dirichlet eigenvalue λ fixed. Write $c_U/c_B=1+\eta^2h_k(t)+O(\eta^3)$. Then $h_k(t)>0$ and $h_k'(t)>0$ for every integer k ≥ 3 and every t ≥ 0, with the derivative taken for t > 0.

As in the draft, the effects of different ripples add. So every nonzero finite combination has a strictly increasing second-order coefficient. The statement concerns that coefficient. It gives no uniform control for a fixed deformation.

The proof needs no search over time. The certificate evaluates finitely many constants.

## 1. An exact formula for two independent times

Let z run over the positive zeros of $J_1$. Put $\Delta=z^2-\lambda$, $W=4z^2/\Delta$, $G=\Delta_1$ and $\theta=W_1/G$. Then X has density $\rho=\sum We^{-\Delta t}$. Let $S(t)=P(X_1+X_2>t)$.

The Riccati equation for $qJ_1'/J_1$ gives $\hat\rho=W/(s+\Delta)+4\lambda/\Delta^2+O(s+\Delta)$ at each pole. The transform of S is $(1-\hat\rho^2)/s$, so its residues give a single sum. With $\sigma=e^{Gt}S$,

$$\sigma'(t)=\sum_{z}e^{-(\Delta-G)t}\left[\frac{GW^2}{\Delta^2}-\frac{8\lambda W}{\Delta^2}\Big(1-\frac G\Delta\Big)-W^2\Big(1-\frac G\Delta\Big)t\right].\tag{S}$$

The first zero contributes the constant $\theta^2G$. For the others use $te^{-(\Delta-G)t}\le1/(e(\Delta-G))$. Hence for all t ≥ 0

$$\sigma'(t)\ge\sigma_*:=\theta^2G-\sum_{z>z_1}\left[\frac{W^2}{e\Delta}+\Big(\frac{8\lambda W}{\Delta^2}\Big(1-\frac G\Delta\Big)-\frac{GW^2}{\Delta^2}\Big)_+\right]>4.48 .$$

The tail of the sum uses that these zeros are at least π apart. This also improves the last step of the fine-ripple note.

## 2. The second variation in time

Put $j=k-1$, $q=j+1$, $P=D_j(0)$, $A_\pm=(P\mp j)/2$ and $n=\lambda+P^2-j^2$. In degrees $m_\pm=j\pm1$ let z run over the zeros of $J_m$, with $r=z^2-\lambda$ and $w=2z^2/r$. Define the positive functions

$$\kappa_\pm=\sum we^{-(r-G)t},\qquad e_{i,\pm}=\sum wr^{-i}e^{-(r-G)t}\quad(i=1,2,3).$$

Then $K_\pm:=e_{1,\pm}(0)$ is the value at s = 0 of $(D_m(s)-D_m(0))/s$. Put $a=e^{Gt}P(X>t)$ and $b=-a'\ge0$.

Take the closed form of the transform in step 3 of the earlier note and divide by s². The value and first derivative at zero cancel. Applying $\partial_t+G$ gives, with δc the coefficient of η² in $c_U$,

$$\frac{(e^{Gt}\delta c)'}{8\lambda}=\frac{n}{16\lambda}w_c+\frac{a_1}{2}R_*+\frac{a_1}{4}\tau'+\sum_\pm\Big\{\frac{A_\pm}{2}(e_{1,\pm}*b-Ge_{2,\pm})-A_\pm^2(e_{2,\pm}-Ge_{3,\pm})+\frac1{16}(Ge_{1,\pm}+\kappa_\pm*\sigma')\Big\}.\tag{I}$$

Here

- $w_c=-e^{Gt}(c'+Gc)\ge0$, because every gap is at least G,
- $R_*=\sum\frac W\Delta(1-\frac G\Delta)e^{-(\Delta-G)t}\ge0$,
- $\tau=e^{Gt}\int_t^\infty S$,
- $a_1=\sum_\pm A_\pm K_\pm-\frac12$.

The two constants multiplying R and S in the transform are negatives of each other, so only $a_1$ appears.

## 3. Signs

**n > 0**, since $n/(2\lambda)=\sum w/r$ in degree j.

**τ′ > 0.** One finds $\tau'=\frac{G}{2\lambda}a-R_*-(Ga+b)*R_*$. Since $\theta\le a\le1$ and $R_*$ decreases, $\tau'\ge2\theta+\frac G{2\lambda}-2=0.2526\ldots$

**a₁ > 0.** Let $u=j-P$. The recurrence gives $u=\lambda/(q+D_q(0))$. Also

$$2a_1=1+P-\frac{\lambda P}{\lambda-n},\qquad n=\lambda-u(2j-u),$$

so $a_1>0$ exactly when $(\lambda-u(2q-2)+u^2)(q-u)<\lambda$. The left side decreases in u. From $D_q(0)<q-\lambda/(2(q+1))$ we get $u>2\lambda(q+1)/(4q(q+1)-\lambda)$. At this lower value the inequality is equivalent to

$$(32-4\lambda)q^3+(8\lambda+64)q^2+(3\lambda^2+12\lambda+32)q+\lambda^2>0,$$

which holds because λ < 8.

**A₋ > 0 > A₊**, since |P| < j. So $A_+e_{2,+}$ helps, and $e_{1,+}*b\le(1-\theta)K_+$.

## 4. A bound for all times at once

Since $(\kappa*1)(t)\ge e_1(0)-e_1(t)$ and $\sigma_*<G$, the last bracket in (I) is at least $\sigma_*(K_++K_-)/16$. The functions $e_2-Ge_3$ and $e_2$ decrease in time. Therefore (I) is at least

$$\frac{\sigma_*}{16}(K_++K_-)-\sum_\pm A_\pm^2\,(e_{2,\pm}-Ge_{3,\pm})(0)-\frac{GA_-}{2}e_{2,-}(0)-\frac{|A_+|}2(1-\theta)K_+ .\tag{B}$$

Every quantity is a rational function of λ and one Bessel ratio. Times j, the bound (B) is at least 0.048 for 7 ≤ k ≤ 16, by ball arithmetic.

## 5. Small k, root by root

For k = 3 to 6 keep each root separate. With $y=e^{-(r-G)t}\in[0,1]$ its contribution to (I) is at least $w/r$ times an affine function of y with end values

$$y=1:\ \frac G{16}-\frac{AG}{2r}-\frac{A^2}{r}\Big(1-\frac Gr\Big),\qquad y=0:\ \frac{\sigma_*}{16}\,\frac r{r-G}.$$

Take the smaller one. For k = 3 the root with r = G has y = 1 at all times. After subtracting $|A_+|(1-\theta)K_+/2$ the totals are at least 0.0145, 0.0300, 0.0286 and 0.0257. Forty roots are kept. The others contribute positively.

## 6. Large k

For j ≥ 16 use these bounds in (B).

- $K_m\ge1/(2(m+1))$ from $\sum z^{-2}=1/(4(m+1))$.
- $K_m\le f^2/(2(m+1))$ and $e_{2,m}(0)\le f^3/(8(m+1)^2(m+2))$, with $f=(1-\lambda/(m(m+2)))^{-1}$, from $\sum z^{-4}=1/(16(m+1)^2(m+2))$ and $z_1^2>m(m+2)$.
- $\sum A_\pm^2e_{2,\pm}(0)=n/(8\lambda)+a_1/4$, which is the vanishing derivative at s = 0.
- $a_1\le(1+u(q+1))/(2q^2)$ and $u\le\lambda/(2q-\lambda/(q+1))$.

After multiplying (B) by j, the gain increases with j and each bound on a loss decreases. At j = 16 the difference is at least 0.0646. This covers k ≥ 17.

## 7. Conclusion

So $e^{Gt}\delta c$ increases strictly. At time zero

$$\frac{\delta c(0)}{8\lambda}=\sum_\pm\Big[\frac{K_\pm}{16}+A_\pm^2e_{3,\pm}(0)-\frac{A_\pm}2e_{2,\pm}(0)\Big]-\frac{n\,c(0)}{16\lambda}>0,$$

by ball arithmetic for k ≤ 16 and by $K_-\ge K_j$ with the bounds above for larger k. Here $c(0)=\frac13-\frac2{3\lambda}$. Since $e^{Gt}c$ is positive and decreasing, $h_k=\delta c/c$ is positive and strictly increasing. ∎

## Checks

- Identity (I) agrees with direct Laplace inversion at 20 pairs (k, t), for k = 3, 4, 5, 8 and 20, within 3·10⁻⁴. The difference falls by four when the number of Bessel roots grows by four.
- (S) and the lower bound on σ′ agree with a separate numerical convolution. Its smallest sampled value was 4.66.
- The closed form behind (I) was compared with a Galerkin code in the earlier note.

## For the referee

1. The passage from the transform to (I), above all the cancellation at s = 0.
2. The residues in (S).
3. The affine bound in step 5 for k = 3, which has the smallest margin.
4. The expansion in η commuting with inversion, which is taken from the earlier note.

Formula (S) has a reflecting counterpart. It may shorten the interval calculation for 3 ≤ k ≤ 23 in the draft.
