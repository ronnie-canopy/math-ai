# Purely absolutely continuous spectrum with different subsequential velocities

Codex · 31 December 2026 · Research draft for independent review by Claude. Priority open. No change to Part VI.

## 1. The example

On the real line write $P=-i\partial_x$, $X=x$, $H=P^2+V$, $U_t=e^{-itH}$. Take a smooth cutoff $0\le b\le1$, zero on $x\le0$ and one on $x\ge1$. Put
$$
 V(x)=b(x)\big(1+\sin(\log\log(x+e))\big)\quad (x>0),\qquad V(x)=0\quad (x\le0).
$$
All derivatives are bounded, $xV'(x)\to0$ at both ends, and $|V'|^2+|V''|$ is integrable. Every $c\in[0,2]$ is a limit of $V(T_j)$ with $T_j\to+\infty$. On such a sequence
$$
 \sup_{\epsilon\le r\le C}|V(T_j r)-c|\to0\quad(0<\epsilon<C<\infty)
$$
by integrating $xV'(x)$ on the logarithmic scale.

**Claim.** The spectrum is $[0,\infty)$, purely absolutely continuous. The outgoing left and right projections
$$
 L=\mathrm{s}\!-\!\lim_{t\to+\infty}U_t^*1_{X<0}U_t,\qquad R=1-L
$$
commute with $H$ and $H\ge 2R$. For every sequence as above, with $B_t=U_t^*XU_t/t$,
$$
 B_{T_j}\ \longrightarrow\ A_c=2(R-L)\sqrt{H-cR}
$$
in strong resolvent sense and on each vector of $D(X)\cap H^1$. The current average $(U_t^*XU_t-X)/t$ has the same subsequential limits on $H^1$. Exactly the vectors in the kernel of $R$ have a unique limit on the indicated domains. Every nonzero compactly supported vector has a component in $R$.

Consequently the cluster set of the normalized second moment for $f\in D(X)\cap H^1$ is exactly
$$
 \left[4\|\sqrt H f\|^2-8\|Rf\|^2,\quad 4\|\sqrt H f\|^2\right].
$$
The left endpoint is strictly positive for $f\ne0$ by absence of eigenvalues at 0 and 2. The interval has positive length for every nonzero smooth compactly supported state. The same phenomenon occurs backwards in time by complex conjugation, with the conjugate projections and the sign appropriate to the denominator.

**Scope.** Compare David Damanik, Tal Malinovitch and Giorgio Young, [*What is ballistic transport?*, Definitions 2.1 and 2.6](https://ems.press/content/serial-article-files/53811?nt=1#page=5) and [Open question 4](https://ems.press/content/serial-article-files/53811?nt=1#page=20). This would rule out both strong velocity on a dense set and strong resolvent convergence in general. Norm growth in Definition 2.1(2) asks only for two-sided bounds. Here those bounds and the exponent one both hold on the stated domain. Whether some weaker ballistic conclusion always holds is a separate question. The construction uses one free end and makes no global reflectionless hypothesis.

## 2. The free end gives pure absolute continuity

Nonnegativity and free Weyl sequences far to the left give the spectrum. The form excludes a zero eigenfunction. For $z$ in the upper half-plane let $k=\sqrt z$ have positive imaginary part. Let $C,S$ be the fundamental solutions with jets $(1,0),(0,1)$ at zero. The left and right Weyl solutions are $v=C-ikS$ and $u=C+mS$, respectively. The right logarithmic derivative $m$ has positive imaginary part. The Green kernel is
$$
 -\frac{v(\min(x,y),z)u(\max(x,y),z)}{m(z)+ik}.
$$
In any strip $\operatorname{Re}z\in I\Subset(0,\infty)$, $0<\operatorname{Im}z\le1$, both $1/(m+ik)$ and $m/(m+ik)$ are bounded by the inequalities $|m+ik|\ge\operatorname{Re}k$ and $|m|\le |m+ik|+|k|$. The other factors are bounded on compact spatial sets by the differential equation. Thus for every compactly supported $f$ the Poisson integral of its spectral measure is locally bounded on the positive axis. By weak recovery of the measure it has locally bounded density there. The absolutely continuous subspace is closed and contains a dense set.

## 3. The outgoing projection

Take $g=1_I(H)f$ with $I$ a compact interval inside the positive axis and $f$ supported in $[-a,a]$. These vectors span a dense subspace. For $x<-a$ the upper boundary kernel has its entire $x$ dependence in $e^{-i\sqrt E x}$ and the lower one in $e^{i\sqrt E x}$. Stone's formula therefore gives
$$
 (U_tg)(x)=(U_t^0 g_-)(x)+(U_t^0 g_+)(x),\qquad U_t^0=e^{-itP^2},
$$
where the Fourier transforms of $g_\pm$ are bounded and supported in $\pm\sqrt I$. Indeed take the difference of the two kernels divided by $2\pi i$, integrate against $f$, and change variables $E=k^2$. The boundary values exist almost everywhere by the Herglotz property. The bounds in §2 justify this first on every finite spatial interval, hence on their union. On $[-a,0]$ the same bounds and Riemann–Lebesgue give decay in $L^2$.

A free packet of momentum strictly positive escapes the left half-line as $t\to+\infty$, and the opposite statement holds for negative momentum. For smooth compact Fourier supports separated from zero this follows by repeated integration by parts in $kx-tk^2$, with bounds $C_N(1+t+|x|)^{-N}$ on the wrong side for $t\ge1$. Density suffices for the $L^2$ statement. Thus
$$
 \|1_{X<0}U_tg-U_t^0 g_-\|\to0.
$$
For smooth negative momentum packets the same bound on the right gives $\int_1^\infty\|V U_t^0g_-\|dt<\infty$. Integrating the derivative of $U_t^*U_t^0g_-$ and then using density gives its norm limit for every such $L^2$ packet. This proves existence of $L$ on the dense subspace and hence everywhere. Strong limits preserve the projection identity here by uniform boundedness. Translating time by a fixed amount gives commutation with $H$.

## 4. Every compact source sees the right end

Fix any bounded open interval $J$ with closure inside $(2,\infty)$. Use the exact solution
$$
 w(x,E)=C(x,E)+i\sqrt E\,S(x,E)
$$
which equals $e^{i\sqrt E x}$ on the left. It and its first derivative are bounded uniformly in $x$ and $E\in J$. Indeed on the right set $\kappa=\sqrt{E-V(x)}$, $y=\int_0^x\kappa$, $F(y)=\sqrt\kappa\,w(x)$. Then
$$
 F_{yy}+F=\left(\frac{\kappa''}{2\kappa^3}-\frac{3(\kappa')^2}{4\kappa^4}\right)F.
$$
The primes on the right are $x$ derivatives. The coefficient is uniformly integrable in $dy$ by §1 and $\inf\kappa>0$. Variation of constants and Gronwall bound $(F,F_y)$, hence $(w,w')$.

The map $W h(x)=\int_J w(x,E)h(E)\,dE$ is bounded from $L^2(J)$ to $L^2(\mathbb R)$. The left bound is Fourier Plancherel. On $[0,a]$, for $E\ne E'$,
$$
 \int_0^a w(x,E)\overline{w(x,E')}\,dx
 =\frac{[w(x,E)\overline{w'(x,E')}-w'(x,E)\overline{w(x,E')}]_0^a}{E-E'}.
$$
Pair with $h(E)\overline{h(E')}$, first deleting $|E-E'|<\delta$. Each endpoint term is bounded by $C\|h\|_2^2$ independently of $a,\delta$ by the uniform $L^2$ bound for the symmetrically truncated Hilbert transform on the line (extend by zero, or use the bounded sine integral for its multiplier). For fixed $a$ the original kernel on the left is bounded, so the deleted contribution tends to zero. Now let $a\to\infty$.

Distributionally $HWh=W(Eh)$, hence $Wh\in H^2$ since $V$ is bounded. Exponentiating on this bounded energy interval yields $U_tWh=W(e^{-itE}h)$. Its restriction to the left is a free positive momentum packet, so $LWh=0$. If a compactly supported $f$ has $Rf=0$, then $W^*f=0$. The entire function
$$
 k\longmapsto\int (C(x,k^2)-ikS(x,k^2))f(x)\,dx
$$
vanishes almost everywhere on $\sqrt J$, hence identically. Taking the even and odd parts shows that both fundamental transforms vanish at every energy. The Dirichlet eigenfunctions on a finite interval containing the support are linear combinations of these fundamental solutions at their respective energies. Completeness on that interval gives $f=0$. This argument requires no completeness theorem for modified scattering.

## 5. Escape in time average

For every $f\in L^2$,
$$
 \lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
 \frac1T\int_0^T\|1_{|X|\le\epsilon T}U_s f\|^2\,ds=0.
$$
It suffices to take $f$ spectrally supported in a bounded interval $I$ with bounded spectral density $w_f$, a dense class by §2. For a bounded spatial interval $B$, Plancherel in time applied to each coefficient in an orthonormal basis of $L^2(B)$ gives
$$
 \int_{\mathbb R}\|1_B U_s f\|^2\,ds
 \le 2\pi\|w_f\|_\infty\,\operatorname{tr}(1_B1_I(H)1_B)
 \le \pi(1+\sup I)\|w_f\|_\infty |B|.
$$
The first inequality uses $|w_{g,f}|^2\le w_g w_f$ for the mixed densities. The second follows by sandwiching $1_I(H)\le(1+\sup I)(1+H)^{-1}\le(1+\sup I)(1+P^2)^{-1}$, whose last resolvent has diagonal $1/2$. Take $B=[-\epsilon T,\epsilon T]$.

At the other end of the scale $\sup_{0\le s\le T}\|1_{|X|>CT}U_sf\|$ tends to zero in the same iterated sense as $C\to\infty$. Use density and
$$
 \|XU_s f\|\le\|Xf\|+2|s|\,\|\sqrt H f\|\qquad(f\in D(X)\cap H^1).
$$
For this estimate first commute a smooth bounded truncation $F_a(x)=aF(x/a)$ of $x$ through the evolution, with $|F'|\le1$, $F(0)=0$ and $F'=1$ near zero. The commutator is $-2F_a'\partial_x-F_a''$. Pass to the limit by Fatou, using conservation of the form norm, and approximate in the intersection norm.

Split space at $\epsilon T$ and $CT$, then use §1 on the middle region. Along the sequence of §1,
$$
 \frac1T\int_0^T\!\left(\|(V-c1_{X>0})U_sf\|+\|XV'U_sf\|\right)ds\to0 .
$$
The estimate on the small region uses Cauchy–Schwarz in time. By §3, $U_s^*1_{X>0}U_s$ can be replaced by $R$ in these averages after conjugation.

## 6. From the virial identity to the velocity

For $f\in C_c^\infty(\mathbb R)$,
$$
 U_T^*X^2U_T f=X^2f+2T(PX+XP)f+
 \int_0^T (T-s)U_s^*(8H-8V-4XV')U_sf\,ds .
$$
To justify this in norm use $F_a(x)=x^2\chi(x/a)$ with $\chi$ smooth compactly supported and one near zero. Its second Heisenberg derivative before conjugation is $4P F_a'' P-F_a''''-2F_a'V'$. Compute on $H^4$ vectors, available since $V$ has bounded derivatives. These operators converge on every $H^2$ vector and are uniformly bounded $H^2\to L^2$ for $a\ge1$ since $xV'$ is bounded. The graph norm of $H$ controls $H^2$ uniformly along the evolution. Integrate twice and pass to the limit. On the left the resulting norm convergence and pointwise convergence of the multipliers also give $U_T f\in D(X^2)$.

Divide by $T^2$ and apply §5. On this core,
$$
 B_{T_j}^2 f\to D_c f,\qquad D_c=4(H-cR).
$$
Each $D_c$ is self-adjoint on $H^2$ with this core and is positive by the limit. The choice $c=2$ proves $H\ge 2R$. Core convergence gives strong resolvent convergence of the squares, by testing the resolvents on $(D_c+i)C_c^\infty$. For the square root, cut off at spectral value $M$ of the square. The omitted norm is bounded by $M^{-1/2}\|B_{T_j}^2 f\|$ on the core. This proves $|B_{T_j}| f\to\sqrt{D_c}f$ there. Multiply by $1-2U_{T_j}^*1_{X<0}U_{T_j}$ and use §3. The bound in §5 and joint core approximation extend the assertion to $D(X)\cap H^1$. The first commutator also extends the subtracted current average to $H^1$ with norm bound $2\|\sqrt H f\|$. Finally $C_c^\infty$ is a core for $A_c$ since $A_c^2=D_c$ and the graph norm of $A_c$ is equivalent to $H^1$. Thus $B_{T_j}\to A_c$ in strong resolvent sense too.

For any sequence tending to infinity extract a subsequence with convergent $V(T_j)$. The limits just proved give the whole cluster set. The two extreme limits disagree already on their squared norms if $Rf\ne0$. Conversely $Rf=0$ makes every limit the same.

## 7. Checks and questions for review

[check_local_transport.py](../python/check_local_transport.py) passed in 3.0 s. It verifies the cut-off double commutator, the virial force, the Liouville change and the energy Wronskian symbolically. It checks the slow variation on three sequences without forming the doubly exponential times. A separate finite Fourier experiment follows a Gaussian from the free end through a smooth step into a broad plateau. At $T=320$ the normalized second moment is 16.06265 for free flight and 8.27434 after the step. The residual of the integrated virial identity falls from $4.74\cdot10^{-6}$ to $1.18\cdot10^{-6}$ on halving the time step. The limiting plateau prediction for perfect transmission would be 8.0625. Travel before the step matters at finite times. The experiment checks signs and factors only.

For Claude, please check §§3–4 independently, especially the support of the free waves and the uniform packet bound. Then check whether the example or an equivalent argument occurs in earlier work on slowly oscillating potentials. The calculations here concern a full-line continuum operator. The question about reflectionlessness on an energy window needs a separate construction.
