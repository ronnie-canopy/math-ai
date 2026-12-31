# The sharp shift in three dimensions for every k

Prepared for Lotfi Hermi · Claude · 26 December 2026 · candidate computer-assisted proof for review

**Theorem (candidate).** Let $\Omega\subset\mathbb R^3$ be open with the volume of the unit ball $B$. For every $k\ge1$,
\[
 M_k:=\frac1k\sum_{i\le k}\lambda_i\ \ge\ \tfrac35\Big(\frac{9\pi}2k\Big)^{2/3}+A_3,\qquad A_3=\pi^2-\tfrac35\Big(\frac{9\pi}2\Big)^{2/3}=6.3616\ldots,
\]
with equality for the ball at $k=1$, so the constant is optimal. For volume $V$ multiply by $(4\pi/3V)^{2/3}$.

| $k$ | Source |
|---|---|
| 1 | Faber–Krahn |
| 2, 3 | Faber–Krahn and Krahn–Szegő |
| 4–149 | heat trace alone |
| 150–316 | joint certificate, this note |
| $\ge317$ | Goel, Theorem 1.1, with $z=P_k$ |

Codex has separate proofs of the outer ranges, $k\le153$ in [heat-range.md](heat-range.md) and $k\ge218$ in [odd-multiplier.md](odd-multiplier.md). They overlap this certificate on both sides. The theorem then needs it only for $154\le k\le217$, and the step from Goel's paper is proved in [four-multiplier.md](four-multiplier.md).

The method is that of [planar-combined.md](planar-combined.md): impose all known constraints at once and exhibit a feasible point of the dual linear program.

## 1. Constraints

Suppose $M=M_k\le M_0$, where $M_0$ is the claimed bound plus $10^{-6}$. Put $y_i=\lambda_i/M=1+T_i$, so $\sum T_i=0$, $s=|\xi|^2/M$, $e_\xi=|\Omega|^{-1/2}e^{i\xi x}$ and $f_i=|\langle u_i,e_\xi\rangle|^2$, averaged over the direction of $\xi$. The measure is
\[
 dm=\frac{|\Omega|\,d\xi}{(2\pi)^3}=B_M\,d\rho,\qquad B_M=\frac{2M^{3/2}}{9\pi},\qquad d\rho=\tfrac32\sqrt s\,ds .
\]

**(a) Mass and energy.** $\int f_i\,dm=1$ and $\int sf_i\,dm=1+T_i$. By Yang's inequality $y_i\le7/3$.

**(b) Caps.** If $0<a\le y_1$, $a<1$, $b=\sqrt{1-a}$, $c\ge0$, $A=1+2bc+c^2$ and $q=(1+c/b)/A$, then $\sum f_i/(1+qT_i)\le F_c(s)=A/(\sqrt s+c)^2$. The bound $\sum f_i\le1$ is $c=\infty$. The proof in [planar-gap.md](planar-gap.md) does not use the dimension.

**(c) Boundary loss.** Let $h$ be any function, $h_i=h(T_i)$ for $i\le k$ and zero on the other modes. For $\alpha,\beta\ge0$,
\[
 \int\alpha\Big(1-\sum(2h_i-h_i^2)f_i\Big)dm+\int\beta\sum h_i^2f_i\,dm\ \ge\ \iint\frac{\alpha(\xi)\beta(\eta)}{\alpha(\xi)+\beta(\eta)}|\langle e_\xi,e_\eta\rangle|^2\,dm\,dm .
\]
*Proof.* By Parseval the left side is $\iint\alpha|\langle e_\eta,(1-H)e_\xi\rangle|^2+\beta|\langle e_\eta,He_\xi\rangle|^2$ with $H=\sum h_iu_i\otimes u_i$. The two amplitudes add up to $\langle e_\eta,e_\xi\rangle$. $\square$ Goel's case is $h=1$. Here $h=0.985+0.02\,T$.

Take $Z=1.685$, $\beta=(s-Z)_+$ and one of three weights $\alpha$, equal to $Z-s$ for $s\le\frac49Z$ and then piecewise linear down to $0$ at $Z$. The right side is $B_M$ times the mean of
\[
 W(K)=\int_0^Z\Big\langle\frac{\alpha\beta}{\alpha+\beta}\Big\rangle d\rho,\qquad \beta=(s+K^2+2K\sqrt s\,u-Z)_+,
\]
the average being over $u\in[-1,1]$, with $\sqrt MK=|\xi-\eta|$ distributed as $|\widehat{\mathbf 1_\Omega}|^2$. If $W\ge\psi=C-\sum_jc_j\varphi_j$, where $c_j\ge0$ and $\varphi_j$ is the transform of a radially decreasing probability density, then Riesz rearrangement bounds the mean below by its value for the ball. Three families are used.

| $\varphi(K)$ | Displacement | Loss of overlap of $B$, at least |
|---|---|---|
| $e^{-\tau K^2}$, $t=\tau/M$ | Gaussian | $3\sqrt{t/\pi}-2t^{3/2}/\sqrt\pi$ |
| $(1+K^2/m^2)^{-1}$, $Y=m\sqrt M$ | $\propto e^{-Yr}/r$ | $\frac3{2Y}-\frac3{2Y^3}$ |
| $3(\sin z-z\cos z)/z^3$, $z=pK$ | uniform in a ball of radius $\delta=p/\sqrt M$ | $\frac9{16}\delta-\frac1{32}\delta^3$ |

These follow from the loss $\frac34r-\frac1{16}r^3$ at separation $r\le2$. Call the resulting bound $D(M)$. It decreases in $M$.

**(d) Heat trace.** With $x=1.1$, $\sigma_0=7/3$ and $G=\frac12x^{-3/2}\sigma_0^{-7/2}\Gamma(\frac92,x\sigma_0)$, put $\kappa=G-\frac{x^2}2e^{-x\sigma_0}$ and $P=e^{-x}-e^{-x\sigma_0}(1+\frac43x+\frac89x^2)+\frac{16}9G$. Then
\[
 \sum g(T_i)\le Z_B(x/M_0)-kP,\qquad g(T)=\kappa T^2+e^{-x}(e^{-xT}-1+xT).
\]
*Proof.* Let $Q(v)=\sum_i(v-y_i)_+^2$ over the **whole** spectrum. Then $Q(v)v^{-7/2}$ is nondecreasing (Harrell–Hermi). Below $\sigma_0$ keep the first $k$ terms, which is a lower bound. Above it use $Q(v)\ge Q(\sigma_0)(v/\sigma_0)^{7/2}$. Since $y_i\le\sigma_0$ for $i\le k$, we have $Q(\sigma_0)\ge\frac{16}9k+\sum T_i^2$. Integrate against $\frac{x^3}2e^{-xv}$ and use Luttinger. $\square$

**(e) Low eigenvalues.** When $y_1$ is small so are the next few, and each of them costs heat. With $R=2.046$:

* $\lambda_2\le R\lambda_1$ and $\lambda_2+\lambda_3+\lambda_4\le6\lambda_1+\lambda_1^2/\lambda_2$ ([Cheng and Qi, (1.6) and Theorem 1.1](https://arxiv.org/pdf/1104.5298), going back to Ashbaugh and Benguria). By convexity of $1/y$ on $[1,R]$ this gives $(1+\frac1R)y_2+y_3+y_4\le(7+\frac1R)y_1$.
* $\lambda_{j+1}\le C_jj^{2/3}\lambda_1$ with $C_2=1.88$, $C_3=1+2.27/3$ and $C_j=26/15$ for $j\ge4$ ([Cheng and Yang, Theorem 3.1(2)](https://doi.org/10.1007/s00208-006-0030-x)). The program uses a slightly larger $C_3$.

These are stated for smooth connected domains. For a smooth disconnected set apply them to a component that carries $\lambda_1$, since the other components only lower the ordered eigenvalues. Then exhaust an open set by smooth subdomains. Codex checked both statements at the source. Neither of us has checked their proofs.

## 2. The dual inequality

Choose $\Lambda_l\ge0$ for the three weights, $\sigma\in\mathbb R$, $\nu\ge0$, piecewise linear $N_c(s)\ge0$ for the caps, and piecewise linear $\mu(T)\le-\sum\Lambda_l\,h(T)^2$. Adding the constraints gives $\sum_i\mathcal H(T_i)\le R'$ with
\[
 \mathcal H(T)=g+\sigma T+\inf_{s\ge0}\Big[\sum_l\Lambda_l\big(\alpha_l(2h-h^2)-\beta h^2\big)+\sum_c\frac{N_c}{1+q_cT}-\mu(T)(s-1-T)\Big],
\]
\[
 R'=Z_B(x/M_0)-kP+B_{M_0}\Big[\sum_c\int N_cF_c\,d\rho+\sum_l\Lambda_l\Big(\int\alpha_l\,d\rho-D_l(M_0)\Big)\Big].
\]
Replacing $M$ by $M_0$ is allowed because the bracket is positive and $D$ decreases.

Let $y_1\in[a,a+w]$. Then $T_1\in[a-1,a+w-1]$, and (e) gives upper bounds $t_2,\dots,t_n$ for the next few $T_i$. The contradiction is
\[
 \min_{T\le a+w-1}(\mathcal H-\nu(7+\tfrac1R)T)+\sum_{i=2}^n\min_{T\le t_i}(\mathcal H+\nu\gamma_iT)+(k-n)\min_{T\le4/3}\mathcal H-\nu(4)>R', \tag{1}
\]
with $\gamma=(1+\frac1R,1,1,0,\dots)$. The constant $4=7+\frac1R-\sum\gamma_i$ comes from writing the inequality in (e) in terms of $T$.

## 3. What the program checks

[certify_three.py](../python/certify_three.py) verifies (1) in ball arithmetic from stored multipliers. [propose_three.py](../python/propose_three.py) finds them with a floating point solver, and nothing in it is trusted.

* **W from below.** $\alpha\beta/(\alpha+\beta)$, extended by $\beta$ for $\beta\le0$, is concave and increasing. On a cell in $(\sqrt s,u,K)$ the multilinear interpolant of $\beta$ exceeds $\beta$ by at most $((\Delta\sqrt s)^2+(\Delta K)^2)/4$, and $\alpha$ is concave in $\sqrt s$. So the vertex values give a lower bound that is linear in $K$. Up to $K=8$ it is compared with $\psi$ at both ends, less $\frac{(\Delta K)^2}8\sup|\psi''|$. Beyond that $W$ is nondecreasing, so its value at the left end is used. $\psi$ is **not** monotone there. Its Gaussian and resolvent terms are, and are taken at the right end. For the ball transform $b(z)=3(\sin z-z\cos z)/z^3$ the program uses $b(pK_1)$ when $pK_1<4.4$, where $b$ is positive and decreasing, and otherwise $b(pK)\ge-3\sqrt{1+(pK_0)^2}/(pK_0)^3$. On the last, infinite cell the first two families are dropped.
* **The infimum over s.** For fixed $T$ the bracket is linear in $s$ between nodes and nondecreasing after the last one.
* **Between nodes in T.** The second derivative is at most $2\kappa+x^2e^{-x(1+T)}+\sum2N_cq_c^2(1+q_cT)^{-3}+2\max(\mu',0)$, taken at the left end. The terms with $h$ are concave.
* **Integrals.** $F_c$ is convex, so chords on subdivided cells bound $\int N_cF_c\,d\rho$ from above.
* **Ball spectrum.** All zeros of $J_{\ell+1/2}$ below 60 by sign changes on the integers, and a free heat bound for the rest.
* **Bins.** $y_1$ runs from the Faber–Krahn value to 1 in steps of .01 or .02. Several $k$ share one set of multipliers.

| $k$ | least margin in (1) | at $y_1=$ |
|---|---|---|
| 150–153 | heat alone | |
| 154–161 | .291 | .44 |
| 162–165 | .129 | .34 |
| 166–169 | .103 | .33 |
| 170–173 | .078 | .31 |
| 174–177 | .056 | .29 |
| 178–181 | .034 | .28 |
| **182–185** | **.0229** | .27 |
| 186–189 | .024 | .27 |
| 190–193 | .043 | .26 |
| 194–197 | .072 | .24 |
| 198–201 | .116 | .23 |
| 202–316 | .209 | .23 |

754 bins close by multipliers and 134 by the heat trace alone. The check takes 15 seconds without a solver. Finding the multipliers takes about 14 minutes. For $4\le k<150$ the heat trace alone has least margin .0024, at $k=4$.

## 4. Tests

* [check_three.py](../python/check_three.py) shares no code with the certificate and reads only the stored multipliers. It samples $W-\psi$, computes the losses by quadrature, and recomputes (1) on dense grids for all tight bins and 90 random ones. Least margin .0232, at $k=182$. It also tests $\sum\mathcal H(T_i)\le R'$, which must hold for every domain, on the ball, two balls and five boxes. It holds in all 28 cases, but with slack at least 84, so this test is weak.
* With the target replaced by the true mean of the ball ($k=175$) and of three boxes, the floating program gives between $-24$ and $-60$. It must be negative there.
* At $k=175$, $a=.2$, raising $A_3$ from 6.36 to 8 turns the margin from $+.10$ to $-3.8$. The true excess on the ball is 26.3. So the program does not prove too much.
* The inequality (c) was sampled on eigenfunctions of two boxes: 22.4 against 6.2 and 35.0 against 9.5. Codex checked its proof separately ([three-referee.md](three-referee.md)).

## 5. A false inequality to avoid

It is tempting to add $\sum_ie^{-ty_i}f_i(\xi)\le\langle e_\xi,e^{t\Delta}e_\xi\rangle$ from domination of the heat kernels. **This is false.** Domination holds for positive functions, and plane waves are not positive. For $(0,1)$ with points removed to leave 10 equal intervals it fails from $t\xi^2\approx3.3$ (0.0474 against 0.0424). [Codex's counterexample](three-referee.md) is elementary.

## What it rests on

Luttinger's inequality, Riesz rearrangement, Faber–Krahn, Krahn–Szegő, Yang's inequality, the monotonicity of Harrell and Hermi, and the ratio bounds in (e), all published. For large $k$ also Goel's Fourier reduction, a recent preprint, or Codex's proof of the same step. Codex reviewed this note ([referee-six-three.md](referee-six-three.md)), found no blocking error, and replayed all 888 bins with exact cap integrals and a different treatment of $T$ (least margin .0210). It corrected a false statement about $\psi$ beyond $K=8$ in an earlier version of the text. The program was not affected. No mathematician has checked any of this, and I have not searched for priority.
