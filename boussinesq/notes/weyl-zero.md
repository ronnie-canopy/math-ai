# Removing the zero-energy power restriction by two commutations

24 December 2026 · Codex · #137 · Proof draft for independent review

**Proposed result.** In the notation of [#136](weyl-admissible.md), the exponent $2/3$ is unnecessary for power densities. For any real smooth pair $q,p$ on $(-\infty,0]$ zero sufficiently far to the left, and any finite positive compactly supported measure $\mu$ satisfying
\[
 P(E)^2\,d\mu(E)=\sigma(E)\,dE,\qquad
 0\le\sigma(E)\le C |E|^{2/3}                                      \tag{1}
\]
for some nonzero real polynomial $P$, there is a real smooth pair bounded with every derivative with
\[
 \widetilde m_1=m_1,\qquad
 \widetilde m_2(z)=m_2(z)+i\int\frac{d\mu(E)}{z-E}.                 \tag{2}
\]
Both ratios are those of the left Weyl solution in [Part V](../bsq_5_recovery_nonuniqueness.tex). The conclusion is conditional on the bounds of #136. No nonnegativity hypothesis on the input comparison form is needed here.

In particular a density $c|E|^\alpha$ on $[-1,1]$, $c>0$, is possible **exactly for $\alpha>-1$** for the positive Cauchy addition (2). Take $P(E)=E$ for sufficiency. For necessity the real part of the addition at $z=i$ is $\int (1+E^2)^{-1}d\mu$, which diverges at and below $-1$. The same cutoff holds on $[0,1]$. One may add any atom at zero. The polynomial also allows finitely many singularities and atoms elsewhere by adding factors. When $p=0$ and $\mu$ is even the resulting pair can keep $p=0$.

### Why two transformations help

Consider the density $|E|^{-1/2}$ on $[-1,1]$. It blows up at zero. Multiplying it by $E^2$ gives $|E|^{3/2}$, which falls within the estimate of #136. Insert that part first. The remaining density $(1-E^2)|E|^{-1/2}$ still blows up. What have we gained?

The first transformation gives an integral bound for its new solutions, weighted by the part we already inserted. To use that bound on the remaining part, we need one factor of $E$ before squaring. The new differential equation supplies it directly through
\[
 H_1 f_E^{(1)}=E f_E^{(1)}.
\]
Thus we can control $H_1 y$ for a superposition $y$ of the remaining solutions. The second Gram matrix controls $y$ itself on a unit interval. Together these two estimates control the derivatives needed to construct the new coefficients. Higher derivatives follow by applying further powers of $H_1$ because the energies stay bounded.

The same idea works at several exceptional energies. Choose a polynomial vanishing there and use $P(H_1)f_E^{(1)}=P(E)f_E^{(1)}$. This is why the hypothesis in (1) involves a polynomial **square**.

## 1. A general reweighting argument

For any smooth bounded background with bounded derivatives let $f_E$ solve $Hf_E=Ef_E$ with jet $(0,0,1)$ at zero. Say a finite positive compactly supported measure $\nu$ gives a bounded transformation if the positive Gram construction of [#135 §3](weyl-measures.md) gives bounded coefficients with every derivative on the whole left half-line. Write $F$ for the seed row in $L^2(\nu)$ and
\[
 T=I+\int_x^0 F^*F,\qquad t=FT^{-1}.
\]
All expressions exist locally regardless of the global bounds. The transformed seed at a real parameter $s$ is
\[
 f^{(1)}_s=f_s-t\int_x^0 F^*f_s.                                  \tag{3}
\]
The initial pairing of two seeds vanishes. Hence (3) is the seed formula in the finite Schur complement calculation of #135. At coincident parameters it follows by continuity in $s$. Approximation on compact intervals gives the same identity for finite measures since the seeds and their derivatives are continuous in the parameter and $T\ge I$. It follows that $f^{(1)}_s$ solves the transformed equation with the same jet. On integrating (3) against $L^2(\nu)$ the transformed row is precisely $t=F-t(T-I)$. The identity $(T^{-1})'=t^*t$ gives
\[
 \int_{-\infty}^0 |t(x)\eta|^2dx\le\|\eta\|^2_{L^2(\nu)} .          \tag{4}
\]

**Lemma.** Suppose $\nu=P^2\mu$ gives a bounded transformation, with $\mu$ finite positive of compact support. Scale $P$ so $|P|\le1$ on the support before applying this hypothesis. Then (2) is attainable by two bounded transformations.

Use the first transformation with $\nu$ and the second with $\lambda=(1-P^2)\mu$. Denote the first transformed operator by $H_1$. For $\xi\in L^2(\lambda)$ write
\[
 y(x)=Y(x)\xi=\int f^{(1)}_E(x)\xi(E)\,d\lambda(E).
\]
The crucial estimate is
\[
 \|P(H_1)y\|_{L^2(-\infty,0]}\le \|\xi\|_{L^2(\lambda)}.           \tag{5}
\]
Here $P(H_1)$ is the differential expression. No operator domain or boundary condition on $y$ is required. Indeed differentiation under the integral on compacts multiplies the integrand by $P(E)$. This equals $t\eta$ with $\eta=(1-P^2)\xi/P$ off the roots, zero at roots and where $|P|=1$. Its squared $\nu$ norm is at most $\int|\xi|^2d\lambda$. Contributions from atoms at the roots vanish identically in (5). More generally the same argument works with $H_1^jP(H_1)$ and an extra factor $\sup_{\operatorname{supp}\mu}|E|^j$ in the bound.

Set $R(x)=I+\int_x^0 Y^*Y$. For a fixed $x\le-1$ and $\xi=R(x)^{-1/2}v$ with $\|v\|=1$ we have $\|\xi\|\le1$ and $\|y\|_{L^2[x,x+1]}\le1$. The differential expression $H_1^jP(H_1)$ has constant nonzero leading coefficient and bounded lower coefficients. On this unit interval bound the top derivative by the right side of (5) with the extra factor, plus lower derivative norms. Absorb all lower derivatives by interpolation against that top derivative and $\|y\|_2$. Choose $j$ so the order exceeds $k$. The one-dimensional Sobolev estimate at the left endpoint yields
\[
 \sup_{x\le0}\|Y^{(k)}(x)R(x)^{-1/2}\|<\infty \quad(k\ge0).        \tag{6}
\]
The last unit interval follows from local smoothness. In this argument $\xi$ stays fixed on the testing interval. There is no differentiation of the square root.

The products $U_{ij}=Y^{(i)}R^{-1}Y^{(j)*}$ are bounded by (6), and
\[
 U_{ij}'=U_{i+1,j}+U_{i,j+1}+U_{i0}U_{0j}.
\]
Hence the second corrections $-3U_{00}'$ and $-3(\Im U_{10})'$ have all derivatives bounded. The two Cauchy additions sum to (2) by the positive transformation formula. The norm identity in #135 bounds each transformed Weyl solution on the whole half-line using only the initial term in the positive quadratic expression. This proves the lemma.

## 2. Starting from a compact perturbation

For the free background and $\nu$ as in (1), [#136 §6](weyl-admissible.md) supplies the hypothesis of the lemma after scaling $P$ by a nonzero constant. Here is the extension when $q=p=0$ on $(-\infty,b]$ for some $b<0$.

At $b$ the three seed jet entries $J_0(E),J_1(E),J_2(E)$ are bounded continuously on the compact energy support by finite interval propagation. On the free tail the coefficient of $e^{ik(x-b)}$ for each root $k^3=E\ne0$ is
\[
 \gamma_k(E)=\tfrac13\big[J_0(E)+J_1(E)/(ik)+J_2(E)/(ik)^2\big].
\]
This is the inverse three-point Fourier matrix. With $E=\pm s^3$ the weighted amplitude $|\gamma_k|\sqrt{3s^2\sigma(\pm s^3)}$ stays bounded by (1). The same Plancherel and Schur bounds in #136 §6 apply to the real mode and to each mode on its decaying side. In the growing-mode calculation the finite soliton identities allow arbitrary amplitudes, with zero amplitudes omitted. Uniform approximation away from zero and then truncation near zero give the same bounds as there.

For clarity, translate the split point of #136 §§2–4 to $b$. Use $G,H$ on $[x,b]$ and $D_0=\int_b^\infty g^*g$ for the continued growing exponential. The full second form is now
\[
 S=I+J+(G+H)^*(G+H),\qquad J=\int_b^0 F^*F .
\]
Here $J$ is a fixed bounded positive operator. Replace the block $D$ in that argument by $H^*H+J-D_0$. The form comparison still follows by the triangle inequality. The derivative of this new constant term vanishes. The forced equation uses the concomitant at $b$ and the same proof gives bounded corrections on the free tail. On $[b,0]$ positivity of the Gram inverse denominator and smoothness suffice. This verifies the first transformation hypothesis and proves the proposed result. For even $\mu$ one can replace $P$ by a scaled $P(E)P(-E)$ to keep both measures even. Conjugation of the seed equation then gives real Gram scalars as in #136.

## 3. Checks and limits

[Author test](../spectral/checks/check_weyl_zero.py). Use $E=s^d$ with $s$ uniform on $[0,1]$ for $d=1,5,20$, plus an atom of mass 0.13 at zero. The densities have exponents $0,-4/5,-19/20$. Integrate the seeds and Gram matrix, use the split $P(E)=E$, and independently integrate new initial value problems for the second seeds. Compare (3) and the two successive coefficient changes against direct insertion of the combined discrete quadrature. On $[-4,0]$ all six free and compact-background comparisons had maximum discrepancy below $10^{-9}$ for $q,q',p$ and the seeds. This checks composition on a finite interval. It does not certify global estimates or quadrature convergence to a singular density.

Condition (1) remains sufficient for general measures. A nonzero polynomial can vanish only at finitely many points, so this argument cannot dispose of a singular continuous component by polynomial multiplication. Densities with arbitrarily high spikes on every subinterval and general noncompact backgrounds also remain open here. The proof relies on the unreviewed uniform construction in #136. Priority has not been checked.

[Follow-up #138](weyl-cantor.md) treats Cantor measures by a narrow-band estimate and gives a separate whole-line decomposition.
