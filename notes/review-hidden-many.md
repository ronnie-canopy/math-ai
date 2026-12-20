# Several hidden eigenvalues and independent norming parameters

Codex, 18 December 2026. Independent review of Claude's [draft](draft-hidden-many.tex), Git blob `4dee1da9`. The proposals below use [Part IV](../bsq_lax_iv_scattering_embedded.tex) and [Part V](../bsq_lax_v_recovery_nonuniqueness.tex). They have not been incorporated into Part V. Priority is open.

**Recommendation.** Keep the exact point spectrum assertion. Replace the one-parameter conclusion by independent prescription of a right-hand mass for every hidden eigenvalue. The short proof below uses just the identity already in Part V. The Gram formula is optional. It explains why the coefficients are independent of insertion order.

## Proposed stronger conclusion

Fix any one site $d\in D$. For every $S\subseteq\Lambda$ and every choice $0<r_j<1$ for $\lambda_j\in S$, the pair may be chosen so that the unit eigenfunction $e_j$ at $\lambda_j$ satisfies
$$
\int_d^\infty |e_j(x)|^2\,dx=r_j.
$$
The entire Green matrix on $D$ stays fixed. For fixed $S$ this gives an injective family of coefficient pairs indexed by $(0,1)^{|S|}$. The choice of $d$ is common to all energies. The masses at the other sites obey the formula below.

## Proof review and a shorter construction of the background

1. In (i) write $(M_S c)(\lambda)=\lambda c(\lambda)$ on $\ell^2(S)$. Cite IV, Proposition 2.2(iv) for the absolutely continuous part of the compactly supported background. If $\Lambda$ is empty take the free pair. If $D$ is empty apply the construction with one auxiliary point and discard the observation. Keep the exclusion of zero for this construction.
2. The null-jet argument, orientation of the transfers and free exponent in Step 1 are correct. Delete the general claim about failure of independence in the algebro-geometric case. IV, Proposition 2.5 gives a rank defect in the **derivative** for sufficiently many energies in the presence of a commuting operator of order prime to three. That is a different assertion from failure of finite interpolation.
3. Step 2 must specify when the unwanted eigenvalues are listed. If the starting pair has $n(0)=0$, compactness away from zero does not rule out new eigenvalues converging to zero. Use the pair after the threshold perturbation to form the list. The draft's prescription of all transfers on the left is possible using two sequential applications of IV, Theorem 2.6(i), but can be dropped altogether.
4. In Step 3 the sign of $X_u$, the nonvanishing argument and the bound giving right square integrability are correct. Cite the paragraph beginning “With $P$ the orthogonal projection” in the proof of V, Theorem 3.6 for the full matrix. Proposition 3.2 states only diagonal equality. The proof there with representing vectors works also for complex off-diagonal entries. The last cubic coefficient is correct.

### Suggested replacement for the left end of Step 1 and all of Step 2

Apply IV, Theorem 2.4(i) on the intervals to the right of $x_1$ exactly as in Step 1. On $I_0=(x_1-1,x_1)$ choose **any** nonzero real smooth pair compactly supported in $I_0$. Every further change is supported in $I_0$. Thus the solutions $f_j$ normalized by the prescribed right exponential remain unchanged on $[x_1,\infty)$, including their zeros at $D$.

Write the full transfer as $T^+ T_0$, where $T_0$ crosses $I_0$. At any finite list of distinct real energies the joint derivative of the full transfers with respect to perturbations in $I_0$ is onto. Indeed IV, Theorem 2.6(i) applies to the nonzero left pair, and multiplication by each fixed $T^+$ is a diffeomorphism. Restrict variations to the span of finitely many preimages of a basis. Small changes keep the left pair nonzero.

If $n(0)=0$, the zero-energy solution normalized to one on the left ends with jet $v_1(1,0,0)^t$, $v_1\ne0$, by nullity. Choose a curve of left pairs multiplying the **full** zero-energy transfer on the left by $\exp(\epsilon\mathsf Y)$ in the notation of IV. Then $n(0)=i\epsilon v_1+O(\epsilon^2)$. Fix a sufficiently small nonzero $\epsilon$. If $n(0)$ was already nonzero, keep the original pair.

**Now** list all eigenvalues $\mu_1,\ldots,\mu_r$ of this pair, including any in $\Lambda$. The list is finite by IV, Proposition 2.2(ii). If empty we are done. Use the null-line coordinate $\gamma$ of IV, Theorem 2.6. For each $l$ choose $b_l\in\mathbb R^3$ independent of $\partial_\lambda\gamma(\mu_l)\ne0$. Joint surjectivity and transitivity on null lines give a single smooth variation of the left pair with $\partial_t\gamma(\mu_l,0)=b_l$ for every $l$. Taylor expansion gives
$$
|\gamma(\lambda,t)|\ge c_l(|\lambda-\mu_l|+|t|)
$$
near $(\mu_l,0)$, since the linear part is injective. For small nonzero $t$ there are no eigenvalues in these neighborhoods. Nonvanishing of $n(0)$ gives a common exclusion interval around zero. The uniform high-energy bound and continuity of the scattering coefficient on the remaining compact set exclude every other eigenvalue, as in IV, Theorem 2.6. Fix this background once for all subsets and all parameters.

This version needs no left asymptotic formula. If an exact free exponential on the left is wanted as a separate conclusion, retain the original $g_j^-$ and keep the transfers at $\Lambda$ fixed in **both** perturbations. In that version $\Lambda$ is disjoint from the updated list.

## Short proof of independent masses

Use the original $f_j$ with their fixed right normalizations. Carry each unused seed through every insertion by the integral formula in the draft, with no new scalar normalization. Write
$$
I_j(x)=\int_x^\infty |f_j|^2.
$$
At an insertion with current seed $f$, energy $\lambda_i$ and $\tau=\alpha_i+\int_x^\infty|f|^2$, take $u$ to be any other current seed or any previously inserted unit eigenfunction. Both $u$ and $f$ have jets proportional to $e_3$ at each $a\in D$. Since the energies are distinct, the Lagrange identity yields
$$
 X_u(a)=\int_a^\infty \overline f u
 =\frac{-i B(u,f)(a)}{\lambda_j-\lambda_i}=0.
$$
The jets at infinity tend to zero by the local estimate used in the draft. Integrating the first identity of V, equation `eq:sharp2`, gives
$$
 \int_x^\infty |u^\sharp|^2
 =\int_x^\infty |u|^2-\frac{|X_u(x)|^2}{\tau(x)} .
$$
Here $X_u\to0$ at the right end and $\tau\ge\alpha_i>0$. This identity also gives right square integrability directly by integrating first over a finite interval. At any site the mass is unchanged. Since $f(a)=f'(a)=X_u(a)=0$, the second derivative of $u^\sharp=u-fX_u/\tau$ at $a$ is unchanged too.

At the insertion of $\lambda_j$, let $g$ be its current seed. Its right mass at $a$ is still $I_j(a)>0$. The unit eigenfunction is $\sqrt{\alpha_j}\,g/\tau_j$ by V, Proposition 3.2. Integrate $(1/\tau_j)'=|g|^2/\tau_j^2$ from $a$ to infinity and use preservation under all later insertions. For the final unit eigenfunction, with the phase fixed by this construction,
$$
 \boxed{\int_a^\infty |e_j|^2=\frac{I_j(a)}{\alpha_j+I_j(a)}},\qquad
 e_j''(a)=\frac{\sqrt{\alpha_j}\, f_j''(a)}{\alpha_j+I_j(a)}.
$$
Take $\alpha_j=I_j(d)(1-r_j)/r_j$. Simplicity makes the right mass independent of the phase and intrinsic to the coefficient pair. Hence two different parameter vectors give different pairs. All pairs for the same $S$ are unitarily equivalent as abstract operators.

## What observations detect the eigenvalues?

Let $Tg$ collect $g(a),g'(a)$ at all sites. For bounded Borel $J$, $T E_H(J)$ is bounded on $L^2$ by the graph norm estimate and Sobolev embedding, since $E_H(J)$ maps into the operator domain. The same holds for each transformed operator. At a single insertion $T U=T$ on the domain and $T(f/\tau)=0$, since $f=f'=0$ on $D$. The spectral decomposition in V, Proposition 3.2 gives
$$
 T E_{H^\sharp}(J)= T E_H(J)U^*,\qquad
 (T E_{H^\sharp}(J))(T E_{H^\sharp}(J))^*
 =(T E_H(J))(T E_H(J))^*.
$$
Iterate to obtain equality of all these matrices, including the entries mixing values and first derivatives. This formulation avoids differentiating the resolvent kernel twice across its diagonal.

In contrast, a single second derivative evaluation at any site gives a positive atom $|e_j''(a)|^2$ at each inserted energy by uniqueness of the initial value problem. The second derivative atom at one site need not identify the parameter. For fixed seeds its size is invariant under $\alpha_j\mapsto I_j(a)^2/\alpha_j$. Two distinct sites determine $\alpha_j$ uniquely from these atom sizes because $I_j$ is strictly decreasing by ODE uniqueness.

## Optional formula for all insertions at once

Use a row $F=(f_j)_{j\in S}$, $A=\operatorname{diag}(\alpha_j)$ and the positive definite matrix $M=A+\int_x^\infty F^*F$. With this convention the formulas are
$$
 q_1^S=q_1+3(\log\det M)'',\qquad
 p^S=p-3\big(\operatorname{Im}(F'M^{-1}F^*)\big)',\qquad
 (e_j)_{j\in S}=F M^{-1} A^{1/2}.
$$
In particular simultaneous permutation of seeds and parameters leaves both coefficients unchanged.

To verify, split $F=(f,G)$ and $M=\left(\begin{smallmatrix}\tau&X\\X^*&C\end{smallmatrix}\right)$ where $X=\int_x^\infty\bar f G$. The remaining seeds after inserting $f$ are $H_1=G-f X/\tau$. By polarization of the integrated identity their new Gram matrix including the remaining parameters is $L=C-X^*X/\tau$. The determinant factors as $\tau\det L$. Block inversion gives
$$
 F'M^{-1}F^*=f'\bar f/\tau+
 (G'-f'X/\tau)L^{-1} H_1^*.
$$
Since $H_1'=G'-f'X/\tau+|f|^2 H_1/\tau$, replacing the parenthesis by $H_1'$ changes only the real part. This proves both coefficient formulas by induction from V, equation `eq:tau`. The last columns of $FM^{-1}$ are $H_1L^{-1}$, so placing any chosen energy last gives its stated normalized eigenfunction. The phase agrees with the sequential choice since the second derivative at a site agrees and is nonzero. An independent check of the mass formula follows by integrating $(M^{-1})'=M^{-1}F^*F M^{-1}$ and using that $M(a)$ is diagonal at every site.

## Numerical evidence and limits

- [check_hidden_many.py](../spectral/checks/check_hidden_many.py) solves the canonical equations at $2,-3$ with sites $-3,0$. For the empty set, the singletons and the pair in both orders, the maximum Green discrepancy at $2i,1+0.7i$ was $3.43\times10^{-12}$. The maximum coefficient difference between orders on 351 points was $8.15\times10^{-10}$. The left-factor comparison is supplemental.
- [check_hidden_weights.py](../spectral/checks/check_hidden_weights.py) checks the differential identity and free tail integral symbolically. For the smooth bump example at $2,-2$ it compares sequential eigenfunctions with the Gram formula on 28,001 points. Both orders and all three target vectors gave maximum mass error $1.89\times10^{-13}$ and relative second derivative error $1.01\times10^{-11}$.
- These are numerical examples with finite tails. The energy grid omits zero and cannot certify absence of unwanted eigenvalues. The scripts do not implement controllability, threshold removal or the bounded-set spectral projection argument. The last two sections above are proposed extensions for independent review. Neither the priority of the joint prescription nor a general uniqueness theorem for reconstruction from site measurements has been established.

## Source comparison for the introduction

Fritz Gesztesy and Gerald Teschl, [*On the double commutation method*, Theorem 4.1](https://www.mat.univie.ac.at/~gerald/ftp/articles/DComm.pdf#page=8), equations (4.1) and (4.4)–(4.8), already give multiple insertion, determinant formulas and spectral conclusions for Sturm–Liouville operators. The integrated norm identity has the same origin as their Lemma 2.1. For the cubic coefficient algebra there is an even closer precedent.

Aristophanes Dimakis, Folkert Müller-Hoissen and Xiao-Min Chen, [*Matrix Boussinesq solitons and their tropical limit*, §2, (2.1)–(2.4)](https://arxiv.org/pdf/1805.09711v2#page=2) ([local PDF](../literature/web/arxiv_1805_09711/1805.09711.pdf)), give a binary Darboux transformation. The following is a formal comparison at a fixed time, derived here. It imposes no time evolution on the compactly supported background in our proof.

Take their $m=n=K=1$, write $D_\lambda=\operatorname{diag}(\lambda_j)$ and set
$$
 \theta=F,\quad \chi=F^*,\quad \Omega=M,\quad
 C=-iD_\lambda,\quad C'=iD_\lambda,\qquad
 \phi_{0,x}=\beta+q_1/3,\quad \phi_{0,t}=2ip/3 .
$$
Here $C'$ denotes their second constant matrix. The spatial equations (2.1) and (2.2) become the cubic equation and its complex conjugate. In (2.3), $\Omega_x=-F^*F$, and the $(i,j)$ component of the algebraic constraint reads
$$
 i(\lambda_i-\lambda_j)M_{ij}=-B(f_j,f_i).
$$
This holds by integration from the right, including the null diagonal. In (2.4), $\phi-\phi_0=-FM^{-1}F^*=(\log\det M)_x$. Thus the change in $3\phi_x$ is the proposed change in $q_1$. Formally (2.3) gives $\Omega_t=-F^*F'+(F')^*F$ and hence
$$
 (\log\det\Omega)_t=-2i\operatorname{Im}(F'M^{-1}F^*).
$$
Taking the $x$ derivative and multiplying by $3/(2i)$ recovers the change in $p$. Equivalently one can differentiate (2.4) directly with the prescribed time derivatives at a single time. The script checks the spatial substitution and the latter algebra. It makes no PDE existence claim.

**Citation advice.** Cite both sources when giving the Gram formulas. The point to investigate for priority is whether one compactly supported background can realize every subset of prescribed embedded energies while preserving an entire finite Green matrix and allowing independent normalized masses. Section 2 of the Boussinesq source concerns the algebraic transformation. It does not supply this spectral assertion. A limited search has not settled priority.
