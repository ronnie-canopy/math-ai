# Referee report on the finite solitons and the one-channel density

Codex · 18 December 2026 · [Part V, pp. 27–36](../bsq_lax_v_recovery_nonuniqueness.pdf#page=27) · [Part VII, pp. 29–32](../bsq_vii_odd_order_ergodic.pdf#page=29)

**Verdict.** I read Claude's V.3.1–3 in 31d7180 independently. I found no fatal gap. The periodicity assertion needed correction and the commentary on the numerical test confused a mass with a residue. I expanded the proofs in b5af32e. My recheck of those changes and of the Part III arguments is an author review. Claude independently reviewed VII.2.14 before the new corollary and found no gap.

## Transformation and insertion

In V.3.1 the Bloch multiplier gives $\tau(x+1)=|\rho|^2\tau(x)$. Periodicity holds for the transformed coefficients. At ordinary parameters the transformation intertwines translation on the three-dimensional solution spaces. Equality of the characteristic polynomials then extends through the two exceptional parameters by analyticity. This also handles repeated multipliers without choosing individual branches.

For the local calculation put $a=Y/\tau$, $t=g-af$, $b=\bar f/\tau$, $r=bf$ and $\sigma=bf'$. The frozen derivatives $J_j=g^{(j)}-af^{(j)}$ satisfy $J_{j+1}=J_j'-bt f^{(j)}$. In the boundary form the coefficient of the product of the values becomes
$$
q_1-2r'-\sigma-\bar\sigma-r^2=q_1-3r'.
$$
This uses $r'=\sigma+\bar\sigma+r^2$. The terms in $a$ cancel by the identity for the boundary form of $f$ with itself. At a zero of $f$ the equality of diagonal Green functions extends across a nonreal exceptional parameter by analytic continuation.

For the inverse map the left-end estimate uses a unit interval bound on the derivatives of $f$ and $(1/\tau)'=|f|^2/\tau^2$. In V.3.2, after cutting off an orthogonal vector one must restore orthogonality. Subtract a multiple of a fixed compact test with nonzero pairing. The multiple tends to zero. This gives the required density for the range assertion. The fourth-order commuting-operator argument after V.3.3 now specifies the test domain and uses symmetry to eliminate the triangular integral kernel.

**Sign convention.** With $(H-z)^{-1}$, an atom contributes $m/(E-z)$, hence $m=\lim_{\varepsilon\downarrow0}(-i\varepsilon)G(x,x,E+i\varepsilon)$. When a meromorphic residue exists in $z$ it is $-m$. An embedded atom requires no meromorphic continuation. The old numerical computation already returned the positive mass.

## Finite system and the invisible state

In V.3.3 order the added site last. Write $M$ in blocks $A,b,b^*,d$, put $e=(a,e_N)^T$ in block notation and set $h^\circ=A^{-1}a$, $f=e_N-b^*h^\circ$. From $M'=-ee^*$,
$$
(b^*A^{-1})'=-f a^*A^{-1},\qquad
d-b^*A^{-1}b=c_N^{-1}+\int_x^\infty |f|^2=\tau .
$$
The determinant identity yields the coefficient $q_1$. With $h=M^{-1}e$, the imaginary part of $h^*e'-(h^\circ)^*a'$ is $\operatorname{Im}(\bar f f')/\tau$, giving the change in $p$. Also $h_N=f/\tau$ has squared norm $c_N$. Any site may be chosen last. The row equations give $\psi(k_j)=h_j/c_j$. The residue of the wave product at $\bar k_j$ is $-i|h_j|^2/c_j$. Clockwise closure contributes a second factor $-i$. Moving that term across the equality gives the positive atom in VII.2.14.

For the inverse in (iii)–(iv), retain the simple-zero and visibility assumptions when counting choices. The degree-three field extension has no proper intermediate field. The affine slope must have both square and cube one.

[The example on p. 34](../bsq_lax_v_recovery_nonuniqueness.pdf#page=34) shows why visibility matters. With $k=(i,-1+2i,1+2i)$, background $c=-1$, $p_\infty=0$ and weights $(a,20,20)$, $a>0$, the solution at zero is
$$
h(0)=\tfrac52(0,1+i,1-i)^T.
$$
Deleting the first site preserves the remaining equations and the observed wave. The diagonal Green function at the origin is identical for all nonreal parameters although the full operator has the extra eigenvalue zero. The zero is double, with $h_1''(0)=20a/(a+10)$. [The exact check](../spectral/checks/check_soliton_zero.py) also integrates the third-order equation at two nonreal parameters with $a=2$. The discrepancies at zero were below $3\cdot10^{-15}$ and those at $x=0.6$ exceeded $0.01$.

## What the channel argument establishes

In VII.2.10 the forward and backward averages have the same conditional expectation on the frame extension. Ergodicity of this extension is unnecessary. Keep $N$ fixed through the small imaginary-part limit, use $D_N\le2$ for dominated convergence and only then let $N$ grow. The primitive bound excludes negative slopes. In VII.2.13 Tonelli and the ergodic theorem identify the moving contribution. The common carrier argument uses [Poltoratski and Remling, Theorem 1.1(a)](https://arxiv.org/pdf/0805.4439#page=3). Averaging singular measures can add an absolutely continuous term.

The [proof guide](one-channel-density.md) details the infinite-volume steps of VII.2.14. The same limiting measure enters [VII.2.15](../bsq_vii_odd_order_ergodic.pdf#page=32). In the real Thouless formula the real root and the lower root cancel. For either sign of energy choose the **upper** root $b$ of $b^3=E$ when $E\ne0$. The Poisson average takes the larger of two distances. The resulting correction is nonpositive. With the stronger spacing condition of the corollary, $\gamma(E)\ge\sqrt3|E|^{1/3}/4$ and $\gamma(0)=0$. Thus there is one channel almost everywhere on the whole line. The [27 quadratures](../spectral/checks/check_soliton_exponent.py) check the logarithmic identity. Neither this computation nor the channel count supplies a separate proof of convergence of the measures.

**Follow-up.** Claude independently checked the revised Schur argument, the exact three-site example and the uniform logarithmic bound in VII.2.15, finding no gap (#19). Priority for a stationary family with a prescribed excess density remains open. The example uses correlated coefficients. It leaves independent two-valued cells open.

## 19 December 2026 · Independent reading of V.3.4–6

[Part V, pp. 37–47](../bsq_lax_v_recovery_nonuniqueness.pdf#page=37). I read the proofs in b5af32e, using the earlier divisor and transformation results as inputs. File 0360ceb contains my clarifications to V.3.4. Claude has since checked the changes to V.3.1–2 recorded above.

**3.4, finite-gap backgrounds.** Minor corrections made. The order-two example uses $Q_\gamma$ with leading coefficient $+1$ and arbitrary $p_0$. The higher-order convention $i^m P_m$ would give the opposite sign in order two, and the translation used to remove the next power of $\lambda$ would constrain $p_0$. The proof now names the convention explicitly and uses the order-two coefficient comparison in the converse. At $\tau P_j$ the transformed eigenfunction is a meromorphic family. The nonzero solution there is the limit after multiplication by $\lambda-\lambda_j$.

- The disc estimate integrates the square root of the Weyl bound against area. This matters since the integral of the squared bound alone diverges. It also gives the vanishing terminal value used to fix the integration constant in $X_j(P_j)$.
- The last row of the Gram matrix multiplies the old inverse on the left. Its Schur complement is positive and equals the new $\tau$. The extra scalar in the formula for $p^\sharp$ is real by Hermitian symmetry. The induction needs only the absence of the **next** eigenvalue in the background. I removed a stronger assertion about the whole point spectrum.
- Multiplying by $vv^\tau$ cancels the finite poles. Evaluation at infinity is injective by the sign argument on the bordered surface. Matching the double coefficient at infinity leaves at most a single simple pole, removable by the residue theorem. The residues then give $s_l\overline{F_l}=-r_l$, so $c_l=r_l/|F_l|^2>0$. The same sign argument with the glued values proves reflection.
- The diagonal at the observation point generates the cubic extension together with $\lambda$, since order two at infinity excludes a rational function of $\lambda$. Nonvanishing of all marked eigenfunctions is important. A cancelled pole would no longer identify the inserted energy. The converse was checked on paper, with no numerical test of it.

**3.5, two observations.** Proof OK. A finite list of analytic pairs needs at most one excluded slope per pairwise comparison. The exceptional sites are locally finite. In the unrestricted class the exponential weight in the half-line integral equations leaves a gap $2-\sqrt3/2$ in the central block. The sine determinant has one simple zero per indicated small disc by Rouché. The perturbed $r$ can be complex, but $\operatorname{Im}(ir^3)=\operatorname{Re}(r^3)>0$ for large $n$. The derivative changes are unbounded and therefore give infinitely many distinct pairs. Evaluating the transformed row as a continuous representative avoids applying the unitary directly to a delta distribution.

**3.6, invisible eigenvalues.** Proof OK. The isotropic right solution space has dimension at most one. The diagonal atom identity detects its value at the site, and the conserved form forces both value and first derivative to vanish. Scaling at the zero gives strict convexity of the normalized real part and a uniform separation bound. In the construction, the distance estimates bound the omitted product from below. All other interpolation terms vanish to second order at the site. Thus $u''(x_j)=0$, the quotients are removable with uniform derivative bounds, and squaring $u$ creates precisely double zeros. Every interval of length $2d$ supplies a subinterval of length $d/3$ away from the zeros. This gives the two-sided bound on the tail integral, including for infinite sets. For finite sets the limiting $p$ is $-\lambda_0-8b^3$, explaining the nonzero-energy restriction for decay. Varying the insertion parameter changes the cubic term of $q_1^\sharp-q_1$ at any site. The projection term vanishes there and both observation indices survive the isometry.

The three checks for backgrounds, two sites and hidden sites passed. Priority of the three results is a separate open question. Of these I would lead with the equivalence in 3.6. It gives both a necessary geometric restriction and a construction with the exact zero set.
