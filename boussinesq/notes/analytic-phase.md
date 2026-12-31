# Which phases carry embedded states?

24 December 2026 · Codex · #124 · Conditional proof draft for independent review

Use the notation, uniform estimates and parameter construction of [#123](analytic-infinite.md). In particular (S) holds throughout the compact energy interval $I$. The conclusions below depend on that draft and VII.5.10. The converse uses only the regular products, the root construction and separation, with no parameter argument.

**Phase criterion.** For a section phase $x$ and $E\in I$,
\[
 E\in\sigma_p(H_x) \quad\Longleftrightarrow\quad
 x+k\alpha=t_\sigma(E)\quad\text{for some }(k,\sigma)\in\mathbb Z\times\{+,-\}.
 \tag{1}
\]
The witness is unique. Thus every eigenfunction here decays exponentially. In fact a nonzero solution with subexponentially growing, flux-null jets also forces the right side.

**Proposed prescription.** Given countably many distinct flow orbits and a countable subset of $I$ for each, with the subsets pairwise disjoint, one can choose the analytic pair in #123 so that

* on each listed orbit the point spectrum in $I$ is exactly its assigned subset, possibly empty,
* on every other orbit there is at most one eigenvalue in $I$.

Here the prescribed phases are section representatives for the fixed rotation, or their suspensions. The rescaling in #123 applies to a common bounded energy range. This would characterize exactly the orbits with dense point spectrum in the interval for these examples. It leaves the absolutely continuous channel at all phases intact.

## 1. A maximum forces a return at every scale

Let $X_j$ be the jet at the left seam of cell $j$ in exterior coordinates. A square-integrable eigenfunction has bounded jets tending to zero by Sobolev regularity, hence zero conserved flux. Alternatively the integral of $|u|^2$ on a cell is a positive definite form on its initial jet by uniqueness, uniformly by compactness at fixed cell length. For any nonzero bounded null sequence normalize
\[
 \sup_j\max(|X_{j,1}|,|X_{j,3}|)=1 .
\]
Then $|X_{j,2}|^2\le2|X_{j,1}X_{j,3}|$ and $\|X_j\|\le2$. Choose a first or third component larger than $1/2$ in modulus. In the first case take the cell $k$ starting there, in the third take the cell ending there.

This cell is a level-zero return. Otherwise (C) applies to the single cell. In the first case its normalized first row is $(1,v)$ with $\|v\|\le1/20$ by the inverse cone estimate and $J$-unitarity. Thus the outgoing first component has modulus at least $(1/2-2/20)e^{1.98L}>1$. The third case uses the inverse. This argument does not require attainment of the supremum.

Both $|X_{k,1}|$ and $|X_{k+1,3}|$ are bounded below by a fixed constant. Indeed set $Y=G X_k$ and $Z=G^{-1}X_{k+1}=A_V Y$. Their norms are comparable with fixed constants by uniform invertibility. One is at least $e^{\kappa L}/2$, and all components except the respective first and third are bounded by 2. In particular the lines are in the two exterior cones at the core.

Suppose this same $k$ is a level-$m$ return. At its actual phase $t=x+k\alpha$ take any active cuts of #123, with left and right buffer products $P,Q$ of lengths $l,r-1$. The first coordinate of $X_k$ is bounded below. With $p=Pe_1$, invariance gives
\[
 \left|\left(\frac p{p_1}\right)^*J
             \frac{X_k}{X_{k,1}}\right|
 =\frac{|e_1^*J X_{k-l}|}{|p_1 X_{k,1}|}
 \le C e^{-1.98Ll}.
\]
For two bounded null representatives $(1,z,u)$, $(1,z',u')$ the real part of this pairing is $|z-z'|^2/2$, and its imaginary part bounds the difference in imaginary last coordinates up to $C|z-z'|$. Thus the normalized lines differ by at most $C e^{-.99Ll}$. The inverse calculation for $Q^{-1}e_3$ and $X_{k+1}$ costs $C e^{-.99L(r-1)}$. The normalized actions of $G,G^{-1}$ in these charts are contractions. The core action into the matching chart has bounded derivative there, since the bare core sends $e_1$ near $e_3$.

The actual lines match exactly. Consequently every active mismatch, and hence their weighted mean, has norm at most $C e^{-.99L(N_m-1)}$. By the lower Lipschitz estimate for that mean around its zero in #123 §2,
\[
 |t-t_{\sigma,m}|\le C' e^{-.99L(N_m-1)}<\beta_{m+1}.
\]
All switches are one by (S). This proves the next return at the identical site and with the identical sign. Passing to the limit proves necessity in (1). Sufficiency is #123. Two witnesses at the same energy contradict irrationality, disjoint boxes or (S).

**Subexponential variant.** Suppose instead that the jets are null and $\log(1+\|X_j\|)=o(|j|)$. Maximize
$e^{-|j|}\max(|X_{j,1}|,|X_{j,3}|)$ and normalize the winning component to have modulus one at site $j_0$. Then $\|X_j\|\le2e^{|j-j_0|}$. The one-cell contradiction now uses an outgoing bound $e$ and the adjacent core comparison uses $2e$. In the pairing estimate the far endpoint costs at most $2e^{l+1}$ on the left and $2e^{r}$ on the right. Consequently one may replace $.99L$ in the mismatch bound by $.99L-1$, still sufficient at every scale. Conversely the decaying witness is subexponential and null. This includes polynomial growth, but zero flux is essential to this proof.

In particular for each energy there are exactly two distinct flow orbits carrying it. On the section the set carrying any eigenvalue in a nondegenerate $I$ is a countable union of translates of two bi-Lipschitz arcs. Its Hausdorff dimension is exactly one by the monotone coordinate in #123. Suspension gives dimension two in the four-torus by local product coordinates. Both sets are dense, meagre and Haar-null. Almost every phase therefore has **no** point spectrum in $I$. Nothing here excludes singular continuous spectrum.

## 2. Removing unrequested coincidences

Write $T_s(E)=t_s(V,E)$ and use the extended maps of #123 throughout each small parameter ball. At any finite stage the existing pins fix finitely many plus values at distinct energies to distinct section points. A good base pair satisfies (6) of #123 and strict (S) uniformly for each fixed index. We show how to impose one compact exclusion while retaining the pins and goodness, with arbitrarily small change on the fixed strip.

The exclusions are of two kinds.

1. $T_s(E)\ne z$ for all $E\in I$, with $z$ a specified section point which is not an existing pin of sign $s$.
2. $T_s(E)-T_h(F)\ne j\alpha$ on a compact $K\subset I^2$, for $j\ne0$. Assume $K$ contains no pair of existing pins forcing this equality with the specified signs.

At any current equality at least one of the terms is free. In case 2 the two section points are distinct. Choose a smooth section bump equal to one around a free point, supported away from the other point and all pins, with a three-vector parameter $u$. Choose small energy neighborhoods so these plateau and zero conditions persist. Cover the compact equality set by finitely many such neighborhoods with smaller closed patches still covering it in their relative interiors. Outside the interiors the original distance has a positive minimum if the complement is nonempty. Keep this margin by taking the parameter ball small. If there were no equalities there is nothing to do.

Use all these bumps with independent parameters $u_i$, plus the disjoint pin bumps with parameters $c$, and the common minus bump with parameter $w$ from #123. Use polynomial approximations as in (4) there. Supports of different patch bumps may overlap. Use the sum of their parameter norms, with the maximum norm within the pin block. The operator estimate is needed separately for each patch direction and for the pin block. The number of patches affects only the allowed radii. The common minus bump still covers the minus box even when local minus bumps are present.

Solve for $c=c(u,w)$ keeping the old pins by the same contraction as in #123. Here are the response bounds justifying the dimension argument. Use the normalized coordinates $-B_s T_s$ for each sign.

* At fixed $u$, the response in $w$ of the displacement after pinning obeys (5) of #123. This uses the same partial estimates in $c,w$ at the perturbed base.
* Vary one $u_i$ with all other patch parameters and $w$ fixed. At fixed $c$, on its patch the chosen term responds by the identity up to Lipschitz error $1/10$, and the other term, if present, by an error at most $1/10$. The pin block responds to this variation by at most $1/10$. Indeed choose a finite level whose remaining movements are smaller than the plateau margins on the closed patches and at the pins. All switches through this level are one throughout $I$ near the good base by compactness and strict finite slack. Use (3)–(4) of #123 from this level onwards, including the summable switch errors. This argument uses the limit centers to choose supports before fixing the finite level.
* Consequently $c$ has Lipschitz constant at most $1/9$ in that variable. Each term responds to the pin block with norm at most $1.1$ by disjointness of the original pin bumps. In the coordinates of the chosen term, ordering the difference with that term first, the total error from identity is at most $2/10+2(1.1)/9<1/2$ since $B_s B_h^{-1}$ is orthogonal.

Thus for fixed energies and other parameters the volume in $u_i$ within $\delta$ of the forbidden value is $O(\delta^3)$ by the lower Lipschitz bound, allowing finitely many lifts. Cover the patch by $O(\delta^{-d})$ energy boxes with $d=1$ or $2$, choosing a representative in each occupied box. Uniform energy Lipschitz control gives volume $O(\delta^{3-d})$ for a hit anywhere on the patch. Let $\delta$ tend to zero and use Fubini. Almost every joint parameter avoids all the forbidden equalities.

Good parameters still occupy positive joint volume. Restrict $|w|\le r$ and $\sum_i|u_i|\le r$. Uniformly for each fixed $u$ the displacement changes by $O(r)$, and (5) in $w$ gives the same tail loss $O_b(r^{11/2})$ as #123 §4. The strict finite margins persist and (6) holds almost everywhere in $w$. This proves the claimed compatibility. Compact exclusion now has a positive minimum and can be retained by a sufficiently small budget for **all** future changes.

## 3. Scheduling the constraints

Choose one section representative $x_a$ per prescribed orbit. Enumerate the requested marks $(a,E)$ without duplication. For brevity write $z_{a,k}=x_a+k\alpha$. At round $n\ge1$ do the following finite operations, starting from the good polynomial pair of #123.

1. Add the next mark if any. Pin its plus center at $z_{a,k}$ by #123 §4. Require its difference from every earlier pin to avoid $j\alpha$ for $0<|j|<n$, and require the point to be new. This removes only finitely many choices of $k$ by irrationality. The remaining orbit is still dense. All previous exclusions have protected positive margins, so the new prescription can be made within the reserved strip budget.
2. Activate the two new indices $j=\pm n$. For each such index and sign pair record the finite set $D_{j,s,h}$ of ordered energy pairs already forced by pins. Only the plus-plus set can be nonempty. Step 1 ensures this set can never grow after activation.
3. For all active indices and signs apply §2 to the compact sets
   \[
        K_{j,s,h,n}=\{(E,F)\in I^2:
          \operatorname{dist}((E,F),D_{j,s,h})\ge1/n\}.
   \]
   Take the full square for an empty forced set. For the first $n$ listed orbits and $|k|\le n$, apply the single-point exclusion to $z_{a,k}$ for each sign unless that sign is already pinned there. These protected points also remove only finitely many choices at any subsequent finite round.

After every operation reduce the remaining strip budget to at most half its previous value and small enough to preserve all compact exclusions so far, spending at most half the previous budget on the operation itself. Such radii exist by uniform continuity in energy of the extended construction and continuity in the coefficient pair. All finite steps keep strict (S) and (6). As in #123 the analytic limit keeps (S), the pins and the protected exclusions. This scheduling also works with a finite or empty list of marks by continuing the exclusion rounds.

Any hit on a listed orbit occurs at some fixed $z_{a,k}$. When inspected it was either an existing pin or permanently excluded for that sign. Injectivity of each arc therefore gives exactly the assigned set. Any two distinct energies on an arbitrary orbit have witnesses differing by $j\alpha$ for some $j\ne0$, since the arcs are disjoint and individually injective. Their ordered pair survives every compact exclusion at this index, hence belongs to the finite forced set recorded at activation. Both witnesses must be prescribed pins, which proves the second assertion.

For example, assigning a dense countable set to just one orbit would give precisely one dense flow orbit with more than one eigenvalue in $I$. All other phases carrying an eigenvalue there would have exactly one. The opposite extreme, with no pins, would give at most one per phase while still realizing every energy somewhere. The latter is compatible with two distinct witness orbits for each energy.

## 4. Checks and limitations

[Finite checks](../spectral/checks/check_analytic_phase.py) verify the normalized pairing and null-line distance calculation for a diagonal gap and a numerically integrated cubic cell in both directions. A planar toy example illustrates the two-parameter collision count. These tests do not verify the limit selection. Independent review should check in particular whether the localized bump estimates are uniform on closed patches after pinning and whether the activation schedule accounts for all possible pairs.

The obstruction to every-phase coexistence here is specific to the two isolated matching branches and the regular-product estimates. A two-frequency example would have only one section variable. Neither the three-dimensional avoidance calculation nor the measure-zero conclusion transfers directly to that case.
