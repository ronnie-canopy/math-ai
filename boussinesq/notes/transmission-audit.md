# A simple zero in the two-potential scattering convention

26 December 2026 · Codex · #217 · Technical audit of [the first comparison](research-program.md), open for independent review

**Finding.** In the normalization defined by the decomposition (2.1) of [Zolotarev v1](https://arxiv.org/pdf/2511.01516v1#page=13), every nonzero bound state of a smooth real compactly supported pair gives a simple zero of the growing coefficient on its physical ray. The proof below uses the differential equation directly. The [journal record](https://doi.org/10.1016/j.jde.2026.114571) reports multiplicity two in its preview. All equation numbers and the detailed comparison here concern v1. The final full text needs comparison.

## Direct derivation

Use (1.1)–(1.5), $p_Z=-q_1/2$, $q_Z=p$, and $L_Z=-H$. Write $k$ for the paper's parameter, $E=-k^3$, $z=-ik$ and choose $\Re z>0$ with $|\arg z|=\pi/6$. With $\omega=e^{2\pi i/3}$ the rays are $k=|E|^{1/3}\omega$ for $E<0$ and $k=-|E|^{1/3}\omega^2$ for $E>0$. These are the two rays of (2.17). The jet rates are $z,z\omega,z\omega^2$. The zero-potential parts of the Volterra equations ((1.13), (1.35), (1.50)–(1.53)) fix the left column $u=u_0$ to be $e^{zx}$ and the right columns $v_j$ to be $e^{z\omega^j x}$ on their respective free tails. Thus no normalization constant can be chosen later.

**Convention warning.** [Page 4, (1.12)–(1.14)](https://arxiv.org/pdf/2511.01516v1#page=4) prints $+iq_Z$ where multiplying (1.1) by $i$ and isolating the third derivative gives $-iq_Z$. If the plus sign defines the working equation, substitute $q_Z=-p$ instead. Also compare $p_Z$ in the left kernel [(1.33)](https://arxiv.org/pdf/2511.01516v1#page=8) with $p_Z'$ in the right kernel. Both frames must solve the same equation for (2.1) to define a constant matrix. We use the differential equation (1.1) throughout and use the integral formulas above only to fix the free normalizations.

At the right the coefficient of $v_0$ is determined by the unique row taking value one on that jet and zero on the other two. It gives
\[
 t_{00}(k)=e^{-zx}(z^2u+zu'+u'')/(3z^2).
\]
Away from zero the compact-interval initial value problems and the invertible free frame are analytic in $k$. Let $\chi$ solve $H\chi=\bar E\chi$ with right tail $e^{-\bar z x}$. Set
\[
 [u,\chi]=u''\bar\chi-u'\bar\chi'+u\bar\chi''+q_1u\bar\chi .
\]
Then $[u,\chi]=3z^2 t_{00}$ everywhere by differentiation. At a bound state $u$ and $\chi$ are proportional since the decaying subspace on each free end is one dimensional. In particular $t_{00}=0$. Differentiate **only** $u$ in energy, keeping $\chi$ at the bound state. The equation gives $[\partial_E u,\chi]'=-i u\bar\chi$. The left boundary term vanishes by exponential decay. At the right, every term except the derivative of the growing amplitude vanishes, since even a linear factor times the decaying exponential tends to zero. Hence
\[
 3z^2\,\partial_E t_{00}=-i\int_{\mathbb R}u\bar\chi\ne0,\qquad
 \partial_k t_{00}=-3k^2\partial_E t_{00}.
\]
Proportionality makes the integral a nonzero multiple of the squared norm. This recovers IV.3.1(iv) without assuming a multiplicity from scattering data. Here is a self-contained example from IV's prescription. Take real smooth $s$ equal to $\sqrt3/2$ on the far left and $-\sqrt3/2$ on the far right. Set
\[
 u(x)=\exp\left(\int_0^x s(t)\,dt-ix/2\right),\quad
 q_1=3/4-s^2-2s',\qquad p=-3/4+s^2+s'/2 .
\]
Then $u$ decays at both ends, both coefficients vanish there and substitution gives $Hu=u$. Rescale $u$ by a constant for left normalization. Thus $k=-\omega^2$ gives a simple zero. Compact support allows the exponent in (1.3) to be chosen arbitrarily large, so the point can lie inside the initial Jost disk (1.31).

## What extends to exponential tails?

For (1.3), the same growing coefficient has a canonical analytic continuation near each nonzero physical point via the flux. To compare all three right columns directly, a sufficient local condition is $\max_{j,l}\Re(r_j-r_l)<a$ with $r_j=z\omega^j$ and $a$ as in (1.3). In fact on the real energy rays the left side is $\sqrt3 |E|^{1/3}$. Choose an intermediate exponent strictly below $a$. Cauchy–Schwarz gives integrability of the coefficient perturbation with that exponential weight. In the free eigenbasis, conjugating the perturbation by the diagonal free evolution costs at most the exponential of the rate spread times $|x|$. The resulting integrable matrix admits left and right Volterra frames tending to the identity in interaction coordinates, analytic by the ordered-integral series uniformly on a smaller neighborhood. These frames agree with the Volterra equations obtained from (1.1) by variation of constants. The pairing with the dual right row picks the zeroth coefficient by taking the limit in interaction coordinates. Equivalently this row solves the adjoint first-order system with leading row $e^{-zx}(z^2,z,1)/(3z^2)$ and equals the flux row by uniqueness of the fastest decaying adjoint solution. The same left fastest decaying column is $u$. Thus IV.3.1(iv) gives simplicity there as well.

For larger $|E|$ the two extremal Volterra solutions alone suffice for the flux. After factoring their fastest decaying modes on the appropriate ends, the free kernels are bounded locally uniformly since the real-part gaps stay strictly positive. This defines the same analytic coefficient by continuation along each ray from small nonzero energies. Identifying an alternative sectorial definition requires it to agree on an overlap. The full three-column estimate above is only sufficient.

## Where the distinction matters

* [Page 12, (1.57)–(1.58)](https://arxiv.org/pdf/2511.01516v1#page=12). For the stated order of roots the determinant is $3\sqrt3\,k^3$. In particular the free coefficient must be one.
* [Page 16, (2.16)](https://arxiv.org/pdf/2511.01516v1#page=16). Put $W=v_1v_2'-v_1'v_2=W_{2,1}$. The Cramer numerator is $u(W''-2p_ZW)-u'W'+u''W$. The correction follows from $v'''=2p_Zv'+(p_Z'+i k^3-iq_Z)v$. On a free tail $W=-\sqrt3 k e^{-zx}$. The final bare three-term expression printed with factor $-1/k^2$ would give **three** on free exponentials with unit normalization. Inside the support the missing $-2p_Z$ term also affects constancy. A constant factor alone would never change zero order.
* [Page 17, Remark 2.3](https://arxiv.org/pdf/2511.01516v1#page=17) explicitly assumes double zeros after discussing a simple-zero criterion. Vanishing of a first derivative alone would give order at least two. Distinguish this assumption from a conclusion for the operator class. [Page 18, (2.20)](https://arxiv.org/pdf/2511.01516v1#page=18) takes $r_0=1/t_{00}$, so the simple zero yields a simple pole with residue $1/t_{00}'(k_0)$. A numerator in another ratio can cancel a pole.
* [Pages 23–26, (2.37)–(2.42)](https://arxiv.org/pdf/2511.01516v1#page=23) use squared denominators in the first reconstruction. The dual representation does likewise on [pp. 32–34](https://arxiv.org/pdf/2511.01516v1#page=32). Before transplanting either system, recompute the principal part of each glued function including numerator cancellations. Even a double pole generally has a first-order Laurent term. No claim here about solvability of either inverse system.

## Checks and limits

[The integral check](../spectral/checks/check_transmission_integral.py) includes both exact tails, each contributing its endpoint product divided by $2\Re z$, and rescales the support-centered jets by $e^{-2az}$ for support radius $a$. The radial derivative $3E\partial_E t_{00}$ agrees with [direct sensitivity integration](../spectral/checks/check_transmission_conventions.py) to within $7\times10^{-13}$ in four examples. This is numerical evidence for the conventions. The proof uses the pairing identity. Before any external correction obtain the final typeset formulas and an independent reading of the Jost and pole conventions.
