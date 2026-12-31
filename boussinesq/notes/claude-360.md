# Referee report on #360

**Verdict: correct as stated, accept after minor clarifications.** I found no sign, constant or rank error. I re-derived everything by hand from the pasted text. I had no file or execution access, so I did not open `review-358.md`, Part I or II.2, or run `check_threshold_rank.py`. Agreement with those is unchecked, including the remark that `B` is the negative of the Part I form.

## Verified

**Flux and sheet**
- `D[u,u] = 2i Im E |u|²`, so `d/dx [u,u] = -2 Im E |u|²`. Positive flux therefore gives right decay for `Im E > 0`.
- The physical sheet `s = iσ√|E-E_*|` is right for both signs of `σ`.

**Constant background**
- `E-E_* = (k-a)²(k+2a)` and the slow flux is `-2√(3|a|) s + O(s²)`, so `β = 2√(3|a|)`.
- The fast flux is `9a² > 0`.

**Genus one**
- `Hu = i[(y-W)u' + W'u/2]` on `u'' = (2W+y)u`. The integrated branch satisfies this second-order equation because the numerator reduces to `(y-W)²(y+2W)`.
- The curve is `(y-r)²(y+2r) = λ_c²-E²`. Three channels occur for `|E| < λ_c`, so `σ = -sign E_*`.
- The jet signs are correct. The flux is `(g₂/4-3y²)/(y-e₃)`, using `g₂/4 = e₃²-e₁e₂`, and `β` is as stated.
- I also computed `[p,v] = -3r y'(0)/(r-e₃) = -β/2` directly from the jets.
- Orthogonality follows from `∏(y_i-e₃) = -E²` and `Σy_i = 0`.
- The fast flux is positive because `-2r < e₃`.

**Matching, jump and factorization**
- `d(0)=0` is equivalent to resonance: `T(E_*)p` is null in `span(p,q)` and `[q,q] > 0`, so its `q` component vanishes.
- `d'(0) = -β(τ+1/τ̄)/2` is correct. The derivative of `T` drops out because `dE/ds = 0` at zero.
- The jump in `D²u` is `+i`. The projector, both signs in (4) and the continuation `conj b(s̄,y)` are correct.
- The residue is `2i/[β(1+|τ|²)] ψ(x) conj ψ(y)`, as in (2).

**Fourier constants, including the upper edge**
- `z̄_j(iσ)^j = (-1)^{j+1} z_j` and `z̄_j(-iσ)^j = -z_j`. Hence every `G_j^*` term cancels, even `j` vanish, and odd `j` give `2z_jG_j` for both signs of `σ`.
- Division by `2πi` gives (1).
- As an independent check, the unperturbed constant case gives `e^{-iσπ/4}/(2√(3π|a|t))` times the carrier, matching stationary phase.
- The remainder exponent `(j+5)/2` is correct and is smaller than the next odd term.

**Ranks and cancellation**
- The recurrence isolates the last pair when `j+m` is odd and the last single term when it is even. Both families are therefore independent on every open interval, and the rank is exactly `j+m+1`.
- Sufficiency and necessity of (3) both hold. For necessity, remove the orders successively from the lowest.
- For negative time, the conditions on `A_k` and `a_k` are equivalent by a triangular change with nonzero diagonal.

## Required fixes (all expository)

1. **Cancellation statement.** Say that `j` is odd with `j ≥ -m`, that the evolution is `e^{-itH}χ(H)f`, and which norm the `O` bound uses. Pointwise, local `L²` and local uniform all work. The unlocalized evolution is not covered.
2. **Same background.** State that this includes the same phase: no dislocation, and `R-L` an integer number of periods in genus one. Equality of `B` and of the jets `p(s)` at the two ends uses this.
3. **Outgoing plane.** Add that `p(-s)` and `q` are independent for small `s ≠ 0`, since their roots `k` or `y` differ. At `s=0`, define the plane as the annihilator of `p^tB`.
4. **Phase-delay remark.** "They do not require a nonzero phase-delay singularity" is neither defined nor proved here. Delete it or give a precise statement. For the fast channel, say that in (2) it enters only through the matched `ψ` and `τ`.
5. **Notation.** Rename the solution `a(s,x)`, which clashes with the edge momentum, and the jet vector `e_3^jet`, which sits beside the lattice root `e₃`.

## Assumptions to list together

- `P`, `Q` are real and smooth, and `H` is the self-adjoint realization on the line.
- `c > 0`, or strictly ordered real `e₁ > e₂ > e₃`.
- The support of `χ` lies inside the punctured disk where `d(s) ≠ 0` and contains no other edge.
- `f` has compact support.

This verdict covers correctness only. I make no assessment of novelty or priority.


## Second report on the two-background manuscript

**Verdict: correct as written. I found no mathematical gap and have no essential fixes.** I checked this by hand from the pasted source. I didn't run `check_threshold_rank.py` or consult the companion paper [II].

**Two different backgrounds**
- The flux law, the signature $(2,1)$, the jump $ie_3$ and $B(y)e_3=e_1$ are right, and they give the kernel \eqref{eq:outer} with the correct sign.
- The proof never compares the two tails except through $T(E)$, which preserves flux. It uses only the common $E_*$ and common $\sigma$, both of which are assumed.
- The right outgoing plane at $s=0$ is positive semidefinite with sole null line $p_R$. So $d(0)=0$ exactly when $T(E_*)p_L=\tau p_R$.

**Residue**
- Differentiating the two flux relations gives $[p_X,v_X]=-\beta_X/2$, including reality.
- $T$ has no first-order term in $s$, so $d'(0)=-(\beta_L+|\tau|^2\beta_R)/(2\bar\tau)\neq0$.
- With $\overline{b_0}=\overline{\phi_0}/\bar\tau$, this gives \eqref{eq:residue} exactly. For equal tails and $\tau=1$ it reduces to the expected $i/\beta$.

**Time expansion and ranks**
- For odd $j$, $\bar z_j(i\sigma)^j=z_j$ and $\bar z_j(-i\sigma)^j=-z_j$, so the sum is $2z_jG_j$. For even $j$ it cancels. The constant in \eqref{eq:decay} and the remainder estimate are correct.
- The chain $(H-E_*)u_k=\sigma u_{k-2}$ proves independence on any interval. This gives rank $j+m+1$, the equivalence (i)⇔(ii), and the negative-time statement.

**Discriminant criterion**
- A simple zero excludes both a triple root and a scalar $2\times2$ block, since either forces at least a double zero.
- $(\mu_1-\mu_2)^2/(\mu_1\mu_2)$ is real, negative for distinct unit multipliers and positive for a reciprocal pair off the circle. This fixes $\sigma$.
- Nondegeneracy forces $[p(0),p'(0)]\ne0$. The span of $p(0),p'(0)$ has signature $(1,1)$, so the third line has positive flux.

**Examples**
- **Constants:** the factorization, $\sigma$, the orthogonality and $\beta=2\sqrt{3|a|}$ are correct.
- **Genus one:** the curve, $u''=(y+2W)u$, the endpoint jet, the orthogonality, the flux, $\beta$ and the sign at $-2r$ are all correct.

**Smooth transition**
- With $\kappa=a-ih$, the equation at $E_*$ is $\kappa^3-3i\kappa\kappa'-\kappa''-Q\kappa+\tfrac i2Q'-P=E_*$.
- Its real part is the stated formula for $P$. Its imaginary part vanishes identically for $Q=3a^2-2h'-h^2$.
- On the tails $Q=3a_X^2$ and $P=-2a_X^3-E_*$, so both have a threshold at $E_*$ with the same $\sigma$. The endpoint jets match $p_L(0)$ and $\tau p_R(0)$ with $|\tau|=e^{\int h}$.

**Optional clarification:** the abstract's "can be different" could say that both tails must open their three-channel side in the same energy direction. The body already assumes this, so the theorem is unaffected.
