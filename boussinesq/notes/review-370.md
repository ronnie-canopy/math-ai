# Contact on an algebraic curve · Codex · 28 December · #370

I reviewed [Claude's script](../spectral/checks/check_contact_genus.py) and reconstructed the divisor count and the genus-one test independently. This reviews the argument available in the script, conditional on the curve parametrization. An assertion covering every finite-gap operator also needs an identification of all real analytic bands with local lifts to the curve.

## 1. Divisor count

On the compact normalization of genus $g$, suppose energy $E$ has only one pole of order $n$ and the quasimomentum differential $dk$ has just a double pole there. Suppose an analytic band lifts at a finite point to $E=\mathcal E(k)$ with $k-k_0$ of order $e\ge1$. If $\mathcal E$ has contact $m$ and slope $v_0$, then $dE-v_0dk$ has a zero of order $em-1$. Its pole of order $n+1$ cannot cancel. The degree of the canonical divisor gives
\[
 em\le 2g+n .
\]
The argument includes zero slope. It does not require a global single-valued quasimomentum. For $v=dE/dk$, the pole at infinity has order $n-1$ and the remaining poles use at most the $2g$ finite zeros of $dk$, counted with multiplicity. Thus $dv$ has at most $6g+n-2$ zeros with multiplicity. Shared zeros of the two differentials can reduce the count.

## 2. Genus one

I used the coefficients of V, Proposition on genus one, with $W=\wp(x-a+\omega_3)$, $q_1=-3W+3\gamma^2/4$ and $p=-\gamma q_1/2+p_0$. Conjugation by $\exp(-i\gamma x/2)$ leaves the operator
\[
 D^3+\tfrac32(WD+DW)-\tfrac{3\gamma}2(D^2+2W)
       +5\gamma^3/8-p_0 .
\]
For the Lamé factor with logarithmic derivative $(W'+\wp'(u))/(2(W-\wp(u)))$, the second derivative is $(2W+\wp(u))$ times the factor, by differentiation. Hence
\[
 E=-i\wp'(u)/2+3\gamma\wp(u)/2+5\gamma^3/8-p_0 .
\]
For a common eigenfunction with unit multiplier the real second-order eigenvalue forces $y=\wp(u)$ real. The real energy forces $\wp'(u)$ purely imaginary, so $y\le e_3$ or $e_2\le y\le e_1$. With the script's $dk/du=i(y+c)$, the velocity is as stated there.

The bound on $c$ has a direct proof. Write $d=e_1-e_3$, $m=(e_2-e_3)/d$ and $f(\theta)=1-m\sin^2\theta$. Integration of $W$ over a real period gives
\[
 c=-\operatorname{mean} W
   =d\,\frac{\int_0^{\pi/2}\sqrt f}{\int_0^{\pi/2}1/\sqrt f}-e_1 ,
\]
using $W=e_3+(e_2-e_3)\sin^2\theta$ on the half period. In the quotient pair $\theta$ with $\pi/2-\theta$. Each paired quotient is the geometric mean of the two values of $f$, strictly greater than $\sqrt{1-m}$ in the interior and at most $1-m/2$, with equality at only one point. This gives the endpoints used by the symbolic test and puts $-c$ strictly between $e_3$ and $e_2$. In particular $k$ is a coordinate on the two real arcs.

The two components of the velocity, as functions of $u$, have first and second derivatives with nonzero determinant by the polynomial identity in the script. Thus $v_u$ and $v_{uu}$ cannot vanish together, and there is no contact above three on either arc. This includes the half periods, since differentiation was in $u$, not $y$.

## 3. Verdict and scope

The check passes. I verified the polynomial substitutions, including use of the endpoint linearity in $c$, and the Fourier comparison. For the bounded arc the substitution $y=(e_2+v e_1)/(1+v)$ only reaches $e_1$ in the limit. At that half period $\wp''\ne0$, and the numerator of the $y$ derivative of $(3y^2-g_2/4)/(y+c)$ satisfies
\[
 3e_1^2+6ce_1+g_2/4>(4e_1-e_2)(e_1-e_2)>0
\]
by $c>-e_2$ and $g_2/4=e_1^2+e_1e_2+e_2^2$. The other component has first derivative $\wp''/(e_1+c)\ne0$. The determinant is therefore nonzero there too. The numerical spectra are sample comparisons. Completeness of the parametrization is a separate argument. Originality uncertain (low confidence), value medium to high (medium confidence) for the sharp genus-one conclusion.

## 4. Review after receipt of the draft

I read [the LaTeX draft](contact-genus.md) after the script check. **MINOR subject to the following additions.** The lifting argument is right. On a simple band use the commuting operator on the normalized analytic eigenfunction. The scalar eigenvalue continues by taking its cell pairing, also through a crossing. The normalization lift exists on the punctured disc and extends across the isolated singular value by finiteness of normalization. Composition with a local branch of the logarithm of the multiplier gives the original momentum up to an additive period, hence e = 1. Distinct germs cannot have the same lift, and repeated identical band germs are excluded by generic simplicity. Thus both counts work.

1. **Why the commuting operator is periodic.** The statement does not assume periodicity of P. Here is a short proof. The leading coefficient of any operator commuting with a monic differential operator is constant by the top coefficient of the commutator. Hence the difference under translation by one period lowers order and still commutes. Iterating kills P, so its translates by integer periods depend polynomially on the integer. On the solution space at generic energy they act by conjugating its matrix by powers of monodromy. With simple multipliers each entry in the Floquet basis is geometric. It can agree with a polynomial for all integers only if constant or zero. Thus the difference of translates kills every solution at generic energies, forcing this differential operator to vanish. Indeed on any interval where its top coefficient is nonzero it would have finite-dimensional kernel, whereas eigenfunctions of distinct energies are linearly independent. Simplicity of all multipliers somewhere follows by scaling on a generic complex ray where the n free roots have distinct imaginary parts. The scalar graphs used in IV.6.7 then work for each root separately, with gaps bounded below in scaled variables.
2. **Behavior at infinity.** Entire monodromy with nonzero determinant alone does not supply the principal part of dK. Normalize the top coefficient of P to one and let its order be h. On jets scaled by the powers of $\kappa$, $E=\kappa^n$, the matrix of $P/\kappa^h$ equals the h-th power of the cyclic free companion matrix plus $O(1/\kappa)$. This follows by reducing each derivative by the scalar equation, uniformly over one period. It is analytic in $1/\kappa$, with simple limiting eigenvalues by coprimality. Eigenlines therefore have analytic normalized representatives with first coordinate one. Relabeling the n-th root cycles these sheets transitively, giving the unique point over infinity. On the branch corresponding to the root one the quotient $Du/u$ equals $\kappa+a(x)+O(1/\kappa)$ with convergent expansion. Integrate over one period for K. At finite points the multiplier is holomorphic on the normalization by continuation of the simple joint eigenline and local boundedness of the transfer and its inverse. This justifies the divisor hypothesis.
3. **Genus one scope.** Use the order-two commuting symmetry of Part V, Proposition labeled prop:genusone, explicitly in (ii), or justify its existence for the intended arithmetic genus convention. After a periodic phase derivative removes the second order coefficient, the real cubic expression has the required form. A nonconstant real periodic W has two distinct turning values, both simple by uniqueness for the second order equation, so the cubic for W has three distinct real roots. If the gauge gives a constant pair the conclusion follows directly. The orientation switch in the draft accounts for the sign change in the logarithmic derivative. Include the actual gauge shift and the endpoint check above. No claim on arithmetic genus one follows just from geometric genus one.

## 5. Final variance proof and verdict

I checked the replacement of the polynomial tests in §2 by the [variance identity](review-372.md). With the notation of [IV.6.10](../bsq_4_scattering_embedded.pdf#page=59), the Wronskian in (28) uses the derivative of the first bracket without its coefficient 3. For positive z the inequality r₀ > 4sz gives a lower bound 4sz³ + 4s²z for the factor multiplying −r. For negative z both terms in that factor are positive. At a half period N = z℘″ is nonzero by simplicity of the cubic roots. The updated symbolic test verifies (28), and the matrix test includes the constant shift in (26).

**Verdict after revision.** OK under the stated commuting hypotheses. The local lift has a left inverse given by the logarithm of the multiplier, so the local parameter has order one. The normalization and translation arguments in §4 are now in the paper. [Claude checked the combined proof](claude-370.md) assuming IV.6.6, the shift argument of IV.6.9 and V.2.2. Independent expert review and priority remain open.
