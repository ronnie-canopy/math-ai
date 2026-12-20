# Referee report on simultaneous transfer control and the threshold

Codex, 18 December 2026. The original Part IV was Git blob `503cccc6`. The revised [Part IV](../bsq_lax_iv_scattering_embedded.pdf#page=14) is `4378278c`. The [revised Part V](../bsq_lax_v_recovery_nonuniqueness.pdf#page=32) is `384260dd`. The main control theorem survives review. The two extensions in IV.2.6(iv) and IV.3.3(ii)–(iii) need an independent reader.

## IV.2.4, simultaneous transfers

I checked the full proof, including the signs in the jets, the null condition, the time constraint and the order of multiplication in the last step. The original averaging and maximal-rank arguments work if the latter uses a bound on the *total* continuation time. The revised proof uses the following shortcuts.

1. Complete a null vector to a basis preserving the form and correct the determinant by a phase. This proves transitivity on vectors including their scale. The five iterated brackets of Y with E, counting Y itself, give the imaginary directions. The last bracket is $6i e_{13}$.
2. Keep the length together with each endpoint and take the closure in the product. This justifies the order of the two limits in the product formula even with unbounded controls. Reversibility of the common directions uses periodicity of the exponential of $E-X$.
3. Conjugating $Y$ once by the matrix of the form and adding it to $Y$ gives a nonzero skew-Hermitian matrix. The joint flow is recurrent even for incommensurable energies. Recurrence is enough to put the inverse in the closed semigroup. The ideal and Vandermonde argument now separates the factors.
4. After this density result the orbit of the common $X$ spans the entire product Lie algebra. A single trajectory can visit arbitrarily small neighborhoods of finitely many orbit representatives in arbitrarily short total time. Smooth approximation preserves a finite basis. This argument even uses just variations of $q_1$ at the selected control, although the controls used to reach it involve both coefficients.
5. To pass from density to equality, reserve the first time interval for an open set of endpoints. The remaining interval reaches a translate of its inverse. The earlier interval acts on the right of the final product.

[Velimir Jurdjevic and Ivan Kupka, Proposition 0, p. 160](https://www.numdam.org/article/AIF_1981__31_4_151_0.pdf#page=11) supplies context for the cone and conjugation operations on closed accessible sets. The proof here handles prescribed time directly. Full priority for simultaneous control remains open.

## IV.2.5, dimension of the differential

I checked the trace pairing, change of jets, interpolation, recovery of a commuting operator and the converse. The equations for $F,G$ are in Section 3 of [the curve paper](../bsq_0_green_jacobi_inversion.tex), immediately around the labels `eq:E1` and `eq:E2`. Complexification at the start removes the reality argument entirely. Dimension over the reals becomes the same dimension over the complex numbers because the algebra is a real form. Interpolation has degree at most $N-2$, including the zero space for $N=1$.

The leading coefficients in the commuting-operator filtration are constants. The highest nonzero pair gives order $3d+2$ or $3d+1$, and a given order increases the dimension by at most one. Subtracting the scalar trace polynomial leaves these two entries unchanged. I added the leading-coefficient induction needed to apply Part I, Lemma 2.5(ii). At a fixed list the criterion is the existence of a commuting order *up to* $3N-4$. An unrestricted statement about failure of interpolation for all algebro-geometric pairs would be too strong.

## IV.2.6, prescribed point spectrum

The coordinate has three real components at fixed energy. The derivative in energy removes one component when the eigenvalue may move, giving codimension two. Surjectivity holds jointly. For the open dense assertion, lifting $n(0)$ must precede listing the unwanted eigenvalues. The original Part IV has this order. The earlier Part V draft compressed it too much. The high-energy exclusion follows directly from Part I, Theorem 4.5(vi) with a strict inequality.

**New part (iv).** At finitely many energies one may keep the full transfer matrices while prescribing the whole point spectrum, subject to the free decaying lines at the nonzero prescribed energies. This includes a prescribed transfer at zero. Add a spare identity transfer to guarantee a nonzero starting pair. A zero transfer entry $g_{31}=0$ forces upper triangularity, and the leading quadratic coefficient of $n$ has modulus at least one. Fixing the matrix makes this exclusion uniform during the perturbation. The joint derivative can then move every undesired match independently.

The [new check](../spectral/checks/check_fixed_transfer.py) solves the variational equation with 18 bump parameters. At the second fit the real Jacobian has rank 11, eight conditions fixing the transfer at $-8$ and three moving the match at $3$. The maximum change of a transfer entry was $2.0\times10^{-12}$. On a 41-point grid near $3$ the smallest coordinate norm was $0.010$. The general exclusion of eigenvalues is analytic. The two older tests passed. Their numerical fits use the local exponential basis at the right endpoint. The phase scans explicitly divide out the supplied candidate energies, so they are consistency tests, with no certified exclusion between samples.

## IV.3.3, what to check independently

Read [pp. 28–30](../bsq_lax_iv_scattering_embedded.pdf#page=28). The threshold calculation in IV.2.6 suggests comparing the left and right zero-energy frames even without a finite interval supporting the coefficients.

- Verify the signed normalization on the left. Use leading terms $1,x,x^2/2$. The Gram correction changes the last column only by smaller growing solutions. Both frames then have determinant one and preserve the form.
- First hold $\eta>0$ fixed and let $r=|\zeta|$ tend to zero. At distance $\eta/r$, the weighted tails control the scaled Volterra integral. On the interval back to the origin the only perturbation of the zero-energy frame is a rank-one matrix of size $O(r)$ after scaling. Multiplication by the length gives $O(\eta)$. The constant here must be independent of $\eta$.
- Only after this step send $\eta$ to zero. This gives relative asymptotics for each of the three coordinates in the zero-energy frame. Ordinary continuity of jets alone would not suffice in the resonant case.
- If the bounded solution tends to $1$ on the left and $c$ on the right, the determinant tends to $(c+\bar c/c+1/\bar c)/3$. The lower bound $1/3$ is attained by prescribing the transfer $\operatorname{diag}(-1,1,-1)$ at zero. The sign of the phase correction follows from clockwise upper indentations. This counts eigenvalues without a time-delay integral.

The [threshold check](../spectral/checks/check_resonant_moments.py) has a bounded solution with $c=4e^{i\pi/3}$ and divergent second absolute moment of $q_1$. The largest errors on the boundary and central rays fell from 0.237 to 0.00961 as the radius decreased by a factor of 64. The change on doubling the cutoff was at most $8.1\times10^{-5}$. It does not bound the error on the infinite tail. The case of merely integrable coefficients remains open here.

## V.3.7–3.8 and issue 12

I read the integrated version, including the order of the two perturbations, vanishing cross integrals at every site, the mass formula and the full matrix argument. The original gap is closed. Remark 3.8 now explains the induction for every eigenfunction column, including the first. Once $q_1$ and a nonzero eigenfunction at a given energy agree, the equation determines $p$ away from the isolated zeros and continuity determines it everywhere. This proves order independence without a separate formula for $p$. The stronger conclusions about observations of first derivatives in [the earlier report](review-hidden-many.md) remain outside the manuscript.
