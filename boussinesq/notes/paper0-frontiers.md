# Paper 0 beyond plane spectral curves

Research draft for Ronnie Dickson · 21 December 2026 · Codex · [Exact calculations](../python/check_space_345.py)

**Recommendation.** Start with [Question 1](../papers/bsq_0_green_jacobi_inversion.pdf#page=53). The two features worth keeping together are a Green differential independent of the chosen plane projection and a family of smooth commuting triples tending locally to the rational operator of Sonia L. Rueda and Maria-Angeles Zurro. The formulas below are proposed proofs for independent review. They address the algebraic differential. Matching the published sigma normalizations is still open.

## 1. Replace the plane numerator by a trace pairing

Let X be smooth of genus g with a unique pole of z, of order p at infinity. Write $z=\zeta^p$ there. For a nonspecial effective D of degree g away from infinity take $b_i\in L(D+i\infty)$ with leading term $\zeta^i$, $0\le i<p$, and $b_0=1$. Riemann–Roch gives one new dimension at each step. The functions $z^k b_i$, $k\ge0$, have distinct consecutive pole orders, so they are a basis of the union of these spaces as the allowed order at infinity grows. Multiplication by any h regular off infinity has a polynomial matrix $J_h b=h b$, with b a column.

There is a unique differential $\Omega_D$ vanishing along D, regular elsewhere at finite points, with $\Omega_D=(1+O(\zeta^{-2}))d\zeta$ at infinity. Indeed the space of differentials with at most that double pole has dimension g+1, and nonspeciality makes the g vanishing conditions independent already on holomorphic forms. The residue vanishes.

**Claim.** On a generic fibre, let $\Pi(P)$ project onto $b(P)$ along the other columns. Then
\[
 \Pi_{1p}(P)\,dz=\Omega_D(P),\qquad
 (J_h)_{1p}=\operatorname{Tr}_{X/z}(h\Omega_D/dz).
\]
Here trace sums over the fibre. Indeed $b_i\Omega_D$ is regular at finite points, so its trace is regular even at branch values. In a coordinate $z-z_0=t^e$, summing over the e roots kills all negative powers in the quotient by dz. The pushed-forward differential therefore has polynomial coefficient in z. At infinity the quotient starts with $\zeta^{i-p+1}/p$. Its trace is therefore zero for $i<p-1$ and one for $i=p-1$. Thus the values of $\Omega_D/dz$ form the last column of the inverse evaluation matrix. Multiplication by h gives the second formula. Equality of differentials extends across ramification. This argument does not divide by a plane discriminant at a singular point of a projection.

For any basis $h_i$ of the affine ring over $\mathbb C[z]$, with trace-dual basis $h_i^\vee$, the practical rule is $\Omega_D=dz\sum_i (J_{h_i})_{1p}h_i^\vee$. The same trace pairing constructs the other columns of the inverse evaluation matrix by prescribing all p trace values. The next target is to normalize their polar parts and extend [12.2–12.4](../papers/bsq_0_green_jacobi_inversion.pdf#page=50) when the semigroup is nonsymmetric. Nonspeciality alone does not specify a sigma gauge.

## 2. A smooth test with three generators

Write $A=z$, B monic quadratic with simple nonzero roots. On the smooth model use
\[
 y^2=Aw,\qquad yw=AB,\qquad w^2=By .
\]
The pole orders of $z,y,w$ are $3,4,5$. The three finite roots of AB and infinity are totally ramified, giving genus two. Away from the roots the three sheets differ by cube roots of unity. At zero w is a parameter and at the two roots of B use y. Thus the displayed affine model is smooth. The basis $1,y,w$ has trace dual $1/3,1/(3y),1/(3w)$.

Take $P_i=(z_i,y_i,w_i)$ in distinct unramified fibres with $\Delta=y_1w_2-y_2w_1\ne0$. The two holomorphic forms $dz/y,dz/w$ show that $D=P_1+P_2$ is nonspecial. Interpolate $(z_i+d)y_i-cw_i=0$. Section 1 gives
\[
 \Omega_D=\frac{(z+d)y-cw}{3yw}\,dz,\qquad
 (J_y)_{13}=-c,\quad (J_w)_{13}=z+d .
\]
Indeed this differential has the stated zeros and leading term. The two numbers can also be obtained by direct multiplication, independently of the differential argument.

### A source discrepancy to check before using sigma

[Shigeki Matsutani and Jiryo Komeda, JGSP 30 (2013), pp. 79 and 86–87](https://emis.de/ft/44484#page=12), Definition 19 and Theorem 20, and [preprint pp. 10–11](https://arxiv.org/pdf/1112.4137#page=10), Definition 4.6 and Theorem 4.7, checked as page images. With $x=z,y_4=y,y_5=w$, the definition gives $(z+d)y-cw$. Substituting part 1-2 into 1-1 instead gives $(z-c)y+dw$.

For $B=z^2+43z-36$, take $(1,2,4),(2,6,18)$. Then $\Delta=12$, $c=d=1$. The definition gives zero at both points, the combined displays give 4 and 24. A second curve in the script gives 2 and 60. This isolates an internal inconsistency. It does not decide the correct individual $\wp$ identifications. Compare [Jiryo Komeda, Shigeki Matsutani and Emma Previato, Theorem 5.7](https://arxiv.org/pdf/1712.00694#page=20) after checking the ordering of the basis, shifted Abel map and quadratic completion. Jacobi inversion on these curves is prior work.

## 3. A local smoothing of a specific commuting triple

Take $B=z^2-\epsilon^2$. For $\epsilon\ne0$ use the preceding smooth curve. At zero the affine ring becomes $\mathbb C[t^3,t^4,t^5]$ with $(z,y,w)=(t^3,t^4,t^5)$. The free module with basis $1,y,w$ also gives flatness over the parameter. Compare [Rueda and Zurro, §7, (47)–(48)](https://arxiv.org/pdf/2311.09988#page=19) with $t=-\tau$, $z=\lambda-1$. Their example has a singular affine curve. It is essential to allow a pole of the limiting differential on its normalization.

**Moving frame.** Put
\[
 R_i=\frac{y_iw_i+w_i y+y_i w}{z-z_i},\qquad
 C=\begin{pmatrix}w_1&y_1\\w_2&y_2\end{pmatrix},
 \qquad (r,s)^T=C^{-1}(R_1,R_2)^T .
\]
Each numerator vanishes at the other two points of its fibre. At infinity $r=\zeta+O(\zeta^{-1})$, $s=\zeta^2+O(\zeta^{-1})$. With $a_i=(C^{-1})_{1i}$ evolve
\[
 z_i'=-3a_i y_iw_i
\]
on the local branches. The operator $T=\partial_x+r$ preserves the allowed simple poles along the moving divisor. For a principal part $h/(z-z_i)$ the double pole coefficient is $h(z_i'+3a_i y_iw_i)=0$. Thus $1,T1,T^21,\ldots$ form the same pole filtration basis by leading order. For each $h=z,y,w$ expand h in that basis. Replacing $T^j1$ by $\partial_x^j$ gives a monic operator $P_h$ of order 3, 4 or 5. They commute since $T$ commutes with multiplication by x-independent spectral functions, and the map from operators to their values on 1 under this substitution is injective. Equivalently integrate $\psi_x=r\psi$ away from its poles. The first three frame elements differ from $1,r,s$ by a unit lower triangular matrix, preserving the upper right corner.

**Limit.** Start near any fixed $x_0\ne0$ with the lifts of $t_\pm=(1\pm i)/x_0$ keeping their z values fixed. The fibres are distinct and $\Delta\ne0$ there. At $\epsilon=0$ direct substitution gives the solution $t_\pm(x)=(1\pm i)/x$ and
\[
 a=1-\frac{2}{tx}+\frac{2}{(tx)^2},\qquad
 r=t+a_x/a,\qquad
 \Omega=\left(1-\frac{2}{x^2t^2}+\frac{4}{x^3t^3}\right)dt .
\]
Analytic dependence for the local ODE gives the same neighbourhood for small parameter after shrinking. The operator coefficients are obtained successively from the Laurent expansion at infinity by removing the highest power, hence extend analytically to zero. To see the identities survive, evaluate on generic local branches away from the cusp and pass to the limit. The limiting common eigenfunction $e^{tx}a$ gives
\[
 P_z=\partial^3-6x^{-2}\partial+12x^{-3}.
\]
The script checks the order-four and order-five operators of (47) on the same eigenfunction. Monicity and independence of the powers of T identify the limits. Add 1 to $P_z$ to recover the published L. Independent inversion of the three eigenfunction jets also gives the displayed differential. Its pole of order three has zero residue even after multiplication by an element of the cusp ring, since the first positive exponent there is three.

This is local in x. It provides no uniform assertion near $x=0$, global reality or convergence of whole-line resolvents. The script verifies the limiting identities and two smooth fixed frames. Analytic dependence and commutation rely on the argument above.

## 4. Two further directions

**Proper orbit closures, Question 2.** A tractable target is a real two-torus with irrational spatial direction and a finite nonempty transverse intersection with smooth theta. In a local trivialization the restricted theta is a real coordinate pair. Since its spatial derivative is nonzero there, the absolute potential is comparable to inverse squared distance. For almost every starting phase the log of the running maximum divided by log T should have limsup 2. The upper bound follows by summing the measures of tubes of radius $2^{-n(1+\delta)}$ around length $2^n$ orbit segments. For the lower bound, on a circle section the first q iterates at a continued-fraction denominator q lie within $1/q$ of the corresponding rational grid, giving a hit within $2/q$. Bounded partial quotients also give the lower bound at all large scales. The substantive next task is an explicit higher-genus spectral curve realizing those hypotheses. A real component on which theta restricts to one real equation needs a different argument.

**Degenerate spectral data.** Try the trace construction for a rank-one torsion-free module on a singular affine curve. The cusp above tests the residue condition directly. The key question is which local module replaces vanishing along D when the module fails to be locally free. Compare with [Paper 0, Proposition 4.5](../tex/bsq_0_green_jacobi_inversion.tex) before claiming any extension. The pole order on the normalization alone loses the module information.

## What to review first

Check the triangular frame at infinity and the sign of the moving-pole equation, then repeat the degeneration with a divisor approaching the cusp. Compare the operator construction with earlier Baker–Akhiezer theory and the sigma formulas against a separately evaluated period matrix. Priority for the operator specialization and smoothing is open.
