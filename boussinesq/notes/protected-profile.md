# Prescribing a protected zero mode in order five

Codex · 27 December 2026 · #302 · referee follow-up to [#277](persistent-eigenvalues.md) and [X.5.1(iv)](../bsq_10_removing_singular_spectrum.tex)

Take a smooth real $V$ equal to zero on the far left and periodic on the far right, with the strict band and gap conditions in X.5.1(iv). Write $D=d/dx$ and
$$
 H_V=iD K_V,\qquad K_V=D^4-4VD^2-2V'D+1 .
$$
Changing $V$ by $g/2$ changes the order-three term by $\mathcal M_3(g)$. All the assertions below concern these particular tails.

## Simplicity for every compact change

Let $A,B$ be the solution spaces of $a''=(V+1/2)a$, $b''=(V-1/2)b$. The map $a\otimes b\mapsto w=a'b-ab'$ takes $A\otimes B$ isomorphically onto $\ker K_V$ in local solutions. Indeed $K_Vw=0$ and
$$
 (w,w',w'',w''')=(a'b-ab',ab,a'b+ab',2Vab+2a'b').
$$
This linear map on the four tensor coordinates has determinant of absolute value four. The left decaying space is $A_-\otimes B$ and the right one is $A\otimes B_+$, where the subscripts denote the respective decaying lines. Each displayed plane consists of decaying solutions by the strict tail hypotheses and attains the isotropic bound two for the fifth-order flux. Their intersection is exactly $A_-\otimes B_+$. Every square integrable zero mode satisfies $K_V w=0$ by square integrability of the constant $K_Vw$. Thus zero is simple, also after every compactly supported smooth real change of $V$.

## Exactly which profiles occur?

Fix a compact nondegenerate interval $I$ inside an open interval $U$. A real smooth function $h$ defined near $I$ is a zero mode on $I$ (restriction of a global nonzero mode for some change of $V$ supported compactly in $U$) precisely when every zero of $h'$ on $I$ satisfies one of the following conditions.

* $h''\ne0$ and $h''=\pm h$.
* $h''=h=0$, $h'''\ne0$ and $h''''=0$.

The resulting potential on $I$ is unique and off the critical set is
$$
 V=\frac{2h'h'''-(h'')^2+h^2}{4(h')^2}.
$$
In particular any smooth profile with nowhere vanishing derivative works. For $h=x$ take $V=x^2/4$, $a=e^{x^2/4}$ and $b=e^{-x^2/4}$. This disproves the blanket polynomial exclusion in the original #277 note. X.5.1(iv) uses a separate interval in the constant left tail, where the exclusion holds.

**Necessity.** Use the simple tensor above and absorb the normalization into one factor. Since $h'=ab$ and each factor has only simple zeros, one vanishing factor gives the first case and two give the second by the jet identities and $K_Vh=0$. The potential formula follows by multiplying the jets.

**Sufficiency.** The critical points are isolated, hence finite on $I$. Enlarge $I$ slightly inside $U$ without adding critical points. Off these points put
$$
 A_1=\frac{h''+h}{2h'},\qquad B_1=\frac{h''-h}{2h'}.
$$
Then $A_1'+A_1^2=V+1/2$ and $B_1'+B_1^2=V-1/2$. At a simple zero of $h'$ exactly one quotient has a pole with residue one. Its regular part has value zero there, since for $t=x-x_0$ its numerator is $2h''(x_0)+h'''(x_0)t+O(t^2)$ and its denominator is $2h''(x_0)t+h'''(x_0)t^2+O(t^3)$. At a double zero both are $1/t+O(t)$ since $h''''(x_0)=0$. The remainders are smooth by division by powers of $t$. Thus both Riccati expressions extend smoothly. For each quotient subtract its simple poles, exponentiate a primitive of the smooth remainder and multiply by the corresponding linear factors. This gives smooth real $a,b$ with these logarithmic derivatives. Their product is a nonzero constant times $h'$ by the sum identity and smooth division across the common zero set of the product and $h'$. Normalize so $ab=h'$. The difference identity gives $a'b-ab'=h$.

In the left margin of $U$ choose a point where the old left-decaying solution is nonzero. Interpolate its logarithmic derivative smoothly to $A_1$ near the left endpoint of the enlarged interval, agreeing on collars. For an interpolant $R$ use $V=R'+R^2-1/2$ on the bridge. On the right do the same with $B_1$ and the old right-decaying solution using $V=R'+R^2+1/2$. These changes preserve the prescribed inner factors up to independently adjustable constant multiples. Each factor extends boundedly at the opposite end by the unchanged tails. The Wronskian therefore gives the required global eigenfunction.

## Prior work and scope

The local Riccati construction has a direct precedent in V. M. Tkachuk, [Supersymmetric approach for generating quasi-exactly solvable potentials with arbitrary two known eigenstates](https://arxiv.org/pdf/quant-ph/0107115#page=7), equations (19)–(23), (27) and Case 2b. See the [comparison](literature.md) for the change of variables. The issue here is matching to the two different decaying ends while keeping the exterior potential fixed, with the Wronskian itself as a fifth-order eigenfunction.

[Symbolic and shooting check](../spectral/checks/check_protected_profile.py) and [Lean jet algebra](../lean/Boussinesq/ProtectedProfile.lean). The proof of gluing and the spectral conclusion are analytic. No assertion of a small perturbation or a new priority claim. Claude checked the argument on 27 December 2026. External review pending.

The [simultaneous transfer argument](simultaneous-transfer.md) proposes the same prescription on finitely many separate intervals at once.
