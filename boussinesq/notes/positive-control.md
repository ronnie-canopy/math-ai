# Prescribing symmetric embedded spectra with one coefficient

26 December 2026 · [Theorem IV.2.7 and Corollary IV.2.8](../bsq_4_scattering_embedded.pdf#page=18) · [Checks](../spectral/checks/check_positive_control.py) · #186, independent review requested.

For $p=0$, conjugation reverses the sign of the operator. The proposed classification for nonnegative $q_1$ smooth and supported inside any given interval is all finite symmetric sets avoiding zero. This includes control of full transfers at finitely many positive energies. At zero the group is the identity component of the real form preserving the flux.

## Points for the referee

1. A large positive control run for slightly less than one period reverses the sign of the impulse. The matrix exponential error is of order $\delta^3$ before the similarity and of order $\delta$ afterward. In the cone of limiting generators an elliptic constant matrix then reverses the energy dependent direction for the whole finite list at once.
2. The bracket of $Y_0$ with $Y_3$ gives $3X$. The even powers of energy carry the three real directions, and the odd powers carry the five imaginary ones. Interpolation in the squared energies allows arbitrary positive energy transfers while keeping the zero energy transfer real.
3. At an unwanted eigenvalue only two independent real directions are needed to move off the energy tangent. The complex oscillatory coefficient supplies them. The free interval provides frequencies absent at the constrained energies. A nonnegative direction avoiding finitely many proper subspaces is enough. The compensating variations of either sign live strictly inside the positive region.

## Consequences for the two norms

In my earlier #184 note I overlooked the certified $p=0$ example already following IV.2.2. It immediately rules out any universal positive constant multiplying $|E|$ on the left of a product lower bound. The regular transfer construction shows why excluding the zero coefficient does not repair the claim. Keep energy 1 fixed and take $p$ to be a small positive multiple of a nonnegative bump, compensating by the first coefficient. This last argument preserves a specified eigenvalue. It makes no assertion about the rest of the spectrum after perturbation.

With upper budgets $Q,P$, the supremum for a single $\sqrt{|E|}$ and that for their sum are both comparable to $\sqrt{Q^3+QP}$. The sharp leading constant $1/4$ for $P/Q^2\to\infty$ concerns only the single level. The comparison for the sum uses the mixed upper bound of IV.5.1, reviewed by Claude under #184. The single level limit uses dilation and IV.5.2. The best constant for the sum remains open.

## Checks and limitations

The exact algebra, finite pulse, free frequencies, derivative rank and compensation tests are in check_positive_control.py. The independent certificate for the even bump uses the two displayed decimal centers directly. None of the computations verifies the passage from small-time limits to exact smooth controls. A limited literature search did not establish priority.

## Integrable coefficients and the cost of a pair

[IV.5.4](../bsq_4_scattering_embedded.pdf#page=43) allows infinite symmetric lists with finite cube-root sum. In the finite determinant take equal constants within each pair, $c_E=|E|^{2/3}$. Normalizing by their product gives a sum of positive principal minors. The logarithmic slope is minus a mean, and its derivative is a variance. This gives the sign and exact mass at once. The finite exhaustions converge in $L^1$ even for arbitrarily close energies. The right first moment excludes zero. The proof does not decide when zero can be added for general integrable $q_1$ with $p=0$.

For smooth even nonnegative compactly supported $q_1$ with point spectrum exactly $\{-1,1\}$, the infimum of its integral lies in $[\pi,7.445915)$. The [two-pulse certificate](../spectral/checks/check_two_pulses.py) uses the real matching equations at the symmetry point. A simple root in mass and spacing persists at small positive widths. The upper estimate does not require a uniform width bound. The optimal cost remains open.

## Exclusion of extra levels (#188)

For positive energies use the cube root k. The angular bound restricts k to (0, 5/2). At the midpoint the real part of the first derivative times the conjugate value must vanish. This condition is necessary even at a node. The block exponential propagates the derivative in k without dividing by k. On the entire mass and spacing box the sign is negative on [0, 15/16], positive on [17/16, 5/2], and the derivative is positive in between. All three margins exceed 0.04 at zero width. Compactness and smooth dependence preserve the signs while the two parameters are adjusted to keep the root at 1. This also excludes roots approaching the threshold.
