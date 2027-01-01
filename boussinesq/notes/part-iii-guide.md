# Which solutions contribute to the spectrum?

Read pages 11–33 of the [Part VII reading copy](../papers/bsq_7_odd_order.pdf). Theorem 2.8 counts the independent channels at an energy. Corollary 2.9 identifies the solutions that supply them.

## Start with a polynomial

Take H = i(∂⁵ + 5∂³ + 4∂). A wave exp(iκx) has energy

    E = −κ⁵ + 5κ³ − 4κ.

Draw a horizontal line at height E across this graph. Each real intersection supplies an oscillating wave. The remaining roots come in conjugate pairs. In each pair one wave grows exponentially to the right and its partner grows exponentially to the left.

| E | Real roots | Growing and decaying pairs | Absolutely continuous multiplicity |
|---|---:|---:|---:|
| 0.3 | 5 | 0 | 5 |
| 2.5 | 3 | 1 | 3 |
| 40 | 1 | 2 | 1 |

The middle row is the first genuinely intermediate case. A cubic has only the two extremes. When the coefficients vary, we lose the polynomial. We can still track the exponential growth rates of the solution and its first four derivatives taken together. These five numbers are the Lyapunov exponents. Stationarity and ergodicity make their values almost surely independent of which sample we use at fixed energy. The conserved Lagrange form pairs the positive and negative rates. Call the number of positive rates r, counting multiplicities.

## Why counting is difficult

For order n the arithmetic leaves n − 2r zero rates. Zero exponential growth still allows slow growth, and this count alone says nothing about spectral weight. To connect the two, take the initial values of a solution and its first n − 1 derivatives as a single vector, its jet. The imaginary part of the resolvent kernel gives a positive matrix K on these data. K divided by π is the absolutely continuous spectral density in the paper's normalization.

1. **Upper bound.** The local estimate and the weighted integral in Proposition 2.1 put every column of the square root of K in the zero-rate space. Two-sided growth matters. A solution that decays exponentially to the right could otherwise slip through a one-sided test.
2. **Lower bound.** At one point the equation samples just the first coordinate. Over an interval every nonzero solution is detected, since a solution vanishing throughout an interval has zero initial data. Proposition 2.4 uses this observation to limit how many dimensions can disappear as the imaginary part of the energy goes to zero.
3. **Why a subsequence suffices.** The short argument after Theorem 2.8 integrates a logarithmic kernel over energy. Its change is bounded in integral by π times the vertical displacement per unit mass. Fatou's lemma gives a good sequence of heights at almost every energy. The same sequence works for all the required partial sums, and the boundary spaces have limits independent of the sequence. This proves the count. The original argument also controls every sufficiently small height.
4. **Identification.** Two nested finite-dimensional spaces of equal dimension coincide. So precisely the initial jets with zero rate at both ends make up the range of K. This last deduction is short once the multiplicity theorem is proved.

## How fast do the zero rates separate?

Move the energy a distance $\varepsilon$ into the upper half-plane. The added argument in [Theorem 2.8](../papers/bsq_7_odd_order.pdf#page=12) says that at almost every real energy each zero exponent becomes $d_i\varepsilon+o(\varepsilon)$ with $d_i\ne0$. In the polynomial example the size of that slope is the reciprocal of the absolute group velocity. The sign records which way the solution grows.

In general the sum of the absolute slopes is bounded above by $2\pi$ times the density of states. Equation (1) identifies the difference using the sum of the $r$ largest exponents. When all exponents vanish the difference is zero. For the [soliton example](one-channel-density.md) the difference equals $2\pi$ times the density from localized states after averaging. The new general bound and its proof are explained in [the slope guide](normal-slopes.md).

## When only one solution remains

For a nonzero solution ψ spanning that line, the formula is

    Im G(x,x,E+i0) = |ψ(x)|² / (2 |B(ψ,ψ)|).

B is the conserved Lagrange form. Rescaling ψ changes numerator and denominator by the same factor. The factor 2 follows from the trace of K times the matrix of B, which is always +1/2 or −1/2 in this setting. This gives a direct way to read the density from one solution even without a plane-wave formula.

**Limits.** The statements apply to almost every sample and Lebesgue-almost every energy. The channel count alone leaves open boundedness of zero-rate solutions, wave-packet motion and the presence of singular spectrum. Theorem 2.12 addresses motion separately. The numerical tests reproduce all three rows above and repeat them with a periodic perturbation 0.25 cos(2πx + 0.4). They check examples. The general claim rests on the proof.

## Three channels and the question of weights

At E = 2.5 in the example, the root count gives three waves. Their contributions need not be equal. A plane wave has mean squared amplitude one, and its weight in the diagonal density is the reciprocal of 2π times the absolute slope of the dispersion curve at that root. A slow wave gives more density per unit of energy.

Theorem 2.10 proposes the corresponding rule when the coefficients vary. Here is the procedure at an energy where the theorem holds.

1. Start with any basis of the solutions of zero exponential rate in both directions. Their initial jets are the columns of X.
2. Compute the matrix J of the conserved flux on this basis. Compute a second matrix M by averaging the products of solutions, conjugating the first factor. Either half-line gives the same limit.
3. Solve J c = b M c, choosing the eigenvectors orthonormal for M. This is an ordinary Hermitian eigenvalue problem after a change of coordinates. The resulting solutions ψ have mean square one and are mutually orthogonal in that average.
4. At the observation point x, sum |ψ(x)|² / (2π |b|) over these solutions. That is the diagonal absolutely continuous spectral density. The paper writes the imaginary part of the Green function, which is π times that density.

**Why a second form enters.** The flux need not be positive. For example let J = diag(1,1,−1) and let R act on the first and third coordinates by the symmetric matrix with diagonal 5/3 and off-diagonal 4/3, fixing the second coordinate. Then R* J R = J, but R R* differs from the identity. Both K = I/2 and K = R R*/2 satisfy (2KJ)² = I and tr(KJ) = 1/2. So even these two identities together leave the density ambiguous in linear algebra. This example does not construct two different differential operators with identical data. The theorem supplies a sufficient extra datum through the spatial average.

**What makes the proof work.** Approach a real energy from a distance ε and watch the decaying solution over a distance of order 1/ε. In the new distance coordinate t, its components in the zero-rate space satisfy a limiting equation J a′ = −M a. Each independent mode varies like exp(−t/b). A negative b would force exponential growth, contradicting the integral bound on a decaying solution. The same argument selects the same directions from both half-lines. This agreement inside the zero-rate space is the partial reflectionless identity. The full left and right spaces can differ.

The proof uses the existence and covariance of the spectral density to establish convergence of the means. The final reconstruction requires only the real-energy solutions and the Lagrange form. The step called “Discarding the other directions” controls the error from the growing and decaying modes.

**Why the projection can be large.** Two nearly parallel vectors can almost cancel. Separating their contributions can produce very large individual terms. The revised proof compares the squared size of the discarded part with a sum that includes both the original vector and its projected part. The ratio is at most two by the triangle inequality. It also includes observations at distances N to the left and right. As N increases, any persistent component outside the zero-rate space would force growth at one of those endpoints. This makes the ratio tend to zero.

The order matters. First bring the imaginary offset ε to zero with N fixed. Only then increase N. Estimates for the change of energy over a fixed window can deteriorate rapidly with N, and the argument allows that.

**What the test means.** For the quasiperiodic fifth-order example the test computes the real-energy basis by propagating the two growing directions from opposite ends and removing them using the flux form. It computes the comparison density from Weyl spaces at complex energies. The experiment assumes the three-dimensional center suggested by the Lyapunov exponents. A finite orbit cannot certify zero exponents or prove a statement about almost every energy.

## How far does the response to a point source reach?

Corollary 2.11 on pages 18–19 gives a second interpretation of the numbers b. Put a source at the origin and look at the Green function at energy E + iε, with ε small and positive. Measure distance in the variable t = ε|x|. That keeps a point at distance 1/ε in view as ε shrinks.

A channel with positive b contributes to the left, and one with negative b contributes to the right. In the approximation, its real-energy wave is multiplied by an envelope exp(−t/|b|) and a coefficient determined by its value at the source. The squared envelope is exp(−2t/|b|). For example, if |b| = 4, the fraction of that channel’s limiting mass beyond distance 2/ε is exp(−1), about 37%. The waves still oscillate and can interfere at individual points. The result concerns an integrated squared error.

The full contribution of that channel to the scaled mass is |ψ(0)|²/(2|b|). Dividing by π gives exactly its contribution to the spectral density in Theorem 2.10. This also explains why the approximation works all the way to infinity. The flux identity gives the total mass independently, and the predicted waves account for all of it.

Here t measures scaled distance. The next argument connects this calculation to physical time.

## Which way does the wave packet go?

Theorem 2.12 on pages 19–23 uses t for **physical time**. Let the wave evolve by U(t) = exp(−itH). Suppose the initial wave packet is normalized and belongs to the absolutely continuous subspace. Measure position at time t and divide the answer by t. The theorem predicts the limiting distribution of that ratio. In spectral coordinates, give each energy and channel its share of the packet’s squared norm and assign it velocity −b. The minus sign comes from the convention for the Lagrange form.

For the fifth-order polynomial at the beginning of this guide, here are the three possibilities at energy 2.5. Each velocity is the derivative of the polynomial at the indicated root.

| Wave number κ | Flux b for a mean-square-one wave | Velocity −b | Direction for positive time |
|---:|---:|---:|---|
| −2.0873 | 33.557 | −33.557 | left |
| 1.3623 | −6.617 | 6.617 | right |
| 1.8577 | 11.780 | −11.780 | left |

A single plane wave extends across the whole line. A localized packet uses a range of energies, and even a single channel can give a spread of velocities. For the third-order operator on the set where the Lyapunov exponent γ is positive, only one channel remains. Its velocity is positive almost everywhere there. For an absolutely continuous packet supported on those energies, the probability of finding it to the left of the origin tends to zero in forward time. This allows arbitrarily slow positive velocities.

### Why a spatial decay calculation can reveal a velocity

1. Observe the evolution with an exponentially decreasing weight in time. The Fourier transform in time converts it into the resolvent calculation from Corollary 2.11.
2. Keep the scale of position fixed at T and vary the rate a of the exponential weight independently. The channel envelope gives exactly the averages predicted by motion at velocity −b.
3. One weighted average could conceal fluctuations. By combining several exponential weights we can make a positive weight that concentrates near scaled time one. The commutator with a smooth position measurement bounds how rapidly that measurement can vary, uniformly as T increases. This lets us recover the result at the individual time T.
4. Position is unbounded. For the strong position limit the proof first cuts off large distances, estimates the error using derivatives of the evolving wave, then removes the cutoff.

The conclusions have different scopes. The distributional prediction applies to every absolutely continuous packet for almost every realization. The average current converges as a vector when Hf is square integrable. If xf is square integrable too, the position divided by time converges as a vector after undoing the evolution. This last assertion is strong ballistic transport. The argument leaves singular spectral states open.

## A direct check in a quasiperiodic medium

Pages 45–46 give a second way of finding a speed. Start with the positive function

    u(x) = 1 + 0.28 cos(x + 0.3) + 0.23 cos(√2 x − 0.6).

Choose the coefficient q₁ so that u solves the third-order equation at energy zero with flux −4. The two other independent solutions grow exponentially at opposite ends. The mean of u² is m = 1 + (0.28² + 0.23²)/2. The flux rule predicts a velocity of 4/m, about **3.75358 to the right**.

Now multiply u by a broad Gaussian of width W. The new calculation uses the differential equation directly. It finds a change of position coordinate that stays a bounded distance from the usual one. In this coordinate the leading term in the equation moves the envelope at speed 4/m. The remaining error in the equation is of order 1/W² in norm. Following the packet for a time proportional to W costs one factor of W, leaving an error of order 1/W.

| Width W and elapsed time | Forward displacement divided by time | Error in the normalized packet in L² |
|---:|---:|---:|
| 8 | 3.79380 | 0.04466 |
| 16 | 3.76378 | 0.02065 |
| 32 | 3.75613 | 0.00978 |
| 64 | 3.75422 | 0.00457 |

These are numerical solutions of the time-dependent equation. The speed also agrees when the evolution is run backwards, with both displacement and time negative. Halving the time step at width 64 changed the forward speed by about 0.000025.

**Why keep the arguments separate?** A theorem that holds at almost every energy may miss zero. This example addresses zero directly. Each row also uses a different initial packet. Theorem 2.12 holds the initial packet fixed and takes time to infinity. The direct check gives independent evidence for the normalization under a different limit.

## Does speed determine the density of states?

For one moving channel a slower wave spends longer in a fixed region. With the normalization in this paper the density contributed by that channel is $1/(2\pi v)$, where $v$ denotes speed. Corollary 2.13 adds these contributions. The one possible additional term comes from singular spectral measures averaged over the samples. To see why this matters, choose one uniformly random point of an interval. A unit mass at that point is singular in each sample. Averaging gives uniform density over the interval.

Theorem 2.7 eliminates this possibility for a concrete smooth random model. Each unit cell carries $m\ge1$ fixed linearly independent smooth profile pairs $(Q_j,P_j)$ with random amplitudes. The amplitudes can be correlated within a cell. The vectors in different cells are independent, with one common compactly supported law that dominates a multiple of a measure bounded by a product of $\theta$-Hölder laws, $\theta>1/2$. One uniform amplitude, or one amplitude with the middle-thirds Cantor law ($\theta=\log2/\log3$), per cell suffices. Even a mixture with atoms works. At almost every energy there is one channel, and its speed determines the full density. For a different ergodic model the answer changes.

**Theorem 2.14 on [pages 24–27](../papers/bsq_7_odd_order.pdf#page=24)** puts one localized eigenstate near each point of a grid of spacing $L$. Their energies form a dense countable set in $[1,2]$ in the simplest example. Each sample has atoms, but averaging their locations in energy spreads one unit of mass per length $L$ uniformly over that interval. The moving channel contributes $1/(2\pi v)$ and the localized states add $1/L$. For a general bounded probability density $w$ the extra contribution is $w/L$. See the [proof guide](one-channel-density.md) for how to keep these states localized as their number grows.

[Corollary 2.15](../papers/bsq_7_odd_order.pdf#page=27) checks the channel count a second way. Put the whole averaged density into the Thouless formula, including both the added atoms and the change in the moving waves. For this family the Lyapunov exponent is at least $\sqrt3|E|^{1/3}/4$ for sufficiently large spacing. The moving part has multiplicity one almost everywhere on the entire line. The extra density is supported only where the energies of the localized states are distributed.

**How concentrated can the extra measure be?** [Theorem 2.16](../papers/bsq_7_odd_order.pdf#page=28) gives a test. For each centre $x$, add up the masses within distance $e^{-s}$ by integrating over all $s>0$. The total must stay bounded independently of $x$. This is equivalent to a bounded logarithmic potential. It allows even a continuous distribution on a Cantor set of Hausdorff dimension zero.

[Corollary 2.17](../papers/bsq_7_odd_order.pdf#page=29) uses a different example. A small mass $m$ spread over an interval of radius $e^{-1/m}$ changes the logarithmic potential at its centre by $1+m$. Thus arbitrarily little mass can still produce a visible dip in the exponent. Place these intervals near a prescribed closed nowhere dense set and repeat with smaller weights. For example, one can arrange that the exponent is discontinuous exactly at the rational points of $[1,2]$. The density of states measure in this example is absolutely continuous.

## What happens at zero?

Theorem III.2.8 on [pages 17–21 of the Part III reading copy](../papers/bsq_3_ergodic_density_of_states.pdf#page=17) gives a case where the density becomes unbounded near one specific energy. In each cell set $p=0$ and take $q_1$ to be a smooth nonnegative bump times an independent amplitude uniform on $[-1,1]$. For any compactly supported bounded amplitude density there is a test. Can we choose finitely many allowed cells so the second-order transfer through them has trace strictly between $-2$ and $2$? This is condition (E). It holds in this example. Even when each individual transfer is hyperbolic, a pair can pass the test. It uses an assumption beyond those of Theorem 2.7, so this calculation does not settle the Cantor case.

At exactly zero the third-order equation can be solved using products of solutions of $y''+q_1y/4=0$. Choose the solutions decaying at the two ends. Write $m_-$ and $m_+$ for their slopes $y'/y$ at the observation point. Theorem 2.5 now identifies the left and right limits **at each fixed energy with positive exponent**. In this case their Green function is

$$
G_*=\frac{i}{2(m_--m_+)^2}.
$$

When the slopes nearly coincide the denominator is very small. To get $|G_*|>s$ their difference must be less than $1/\sqrt{2s}$ in absolute value. Once we fix the position and amplitude of the cell containing the observation point, the other cells on the two sides are independent. The slope difference has a continuous density positive at zero. That is why the chance of this event is asymptotic to a positive constant times $1/\sqrt s$.

The value is finite almost surely but its imaginary part has infinite mean. Fix one typical sample. Theorem 2.5(iv) at zero gives
$$
\nu_\omega((-h,h))=\frac{2h}{\pi}\operatorname{Im}G_*+O_\omega(h^3).
$$
The linear term is the height of the local density times the interval length. Integrating over a symmetric interval cancels odd powers of the energy, leaving only odd powers of $h$ to every finite order. The error estimate depends on the sample.

Averaging the linear coefficient would give infinity. Fatou's lemma applied to the nonnegative mass divided by $2h$ gives $\nu((-h,h))/(2h)\to\infty$. This is compatible with pure absolute continuity. The mass in the shrinking interval tends to zero, yet its ratio to the interval length grows without bound. By Corollary 2.13 the harmonic mean of the speed there tends to zero. We have no pointwise rate for the speed.


**If no product passes the test**, the chance of two directions getting within $\varepsilon$ of each other falls faster than every power of $\varepsilon$. Even supports that just touch are allowed. Every positive moment of $|G_*|$ is then finite, and the mass in $(-h,h)$ is asymptotic to $2h\,\mathbb E\operatorname{Im}G_*/\pi$. The harmonic mean speed tends to $1/(2\mathbb E\operatorname{Im}G_*)$.

## How fast does the mass shrink?

Theorem III.2.9 on [pages 21–24 of the Part III reading copy](../papers/bsq_3_ergodic_density_of_states.pdf#page=21) gives the rate. Let $h$ denote both the height above the real axis and the half-width of the energy interval. Under condition (E) of Theorem 2.8,
$$
\nu((-h,h))\sim 2K\sqrt h,\qquad
\frac{\nu((-h,h))}{2h}\sim\frac{K}{\sqrt h}.
$$
For example, shrinking the interval by a factor of four eventually halves its mass and doubles its average density. The harmonic mean of the speed on that interval is asymptotic to $\sqrt h/(2\pi K)$.

**Why one cell is enough.** Freeze every random choice except the amplitude $a$ in a full cell just to the left of the observation cell. The right decaying solution is fixed. The left direction rotates as $a$ varies. At a matching amplitude $a_j$, the two slopes agree. Write their difference as $\Delta(a)$ and the sum of the fourth-power integrals of the normalized second-order solutions as $N(a)$.

The Lagrange identity controls the true solutions at imaginary energies. It shows that in the narrow region $a=a_j+\sqrt h\,t$,
$$
 h\operatorname{Im}G(0,0,ih)\ \longrightarrow\
 \frac{1}{2\Delta'(a_j)^2t^2+N(a_j)}.
$$
A peak of height proportional to $1/h$ and width proportional to $\sqrt h$ contributes an area proportional to $1/\sqrt h$. The difficult part is justifying the average over all the frozen cells. Slopes can become infinite. Encoding the solutions by points of a closed disc gives an integral bound independent of those cells.

The proof then recovers interval masses from the Green function at every rescaled height. The limiting measure has density $(K/2)|t|^{-1/2}$. This leaves open whether the original density has that pointwise asymptotic. For the bump and uniform law in the numerical check, $K$ is estimated at $0.1894\pm0.0021$. Its value depends on the model.

## Can a density blow up near an energy and still be finite there?

Yes. [Theorem III.2.18](../papers/bsq_3_ergodic_density_of_states.pdf#page=33) gives an example with tall, narrow peaks at positive energies approaching zero. Their combined contribution at zero stays finite. Every energy is a Lebesgue point, so averaging over a shrinking interval recovers the value there. Yet the worst values on small sets approach the weak $L^{3/2}$ bound so slowly that every finite Lorentz refinement fails near zero.

Which sets can behave like this? If the density is finite everywhere, the set of points with unbounded density in every neighborhood can be **any compact set with empty interior**. For instance, it can be a Cantor set of positive length. An entire open interval is impossible. On such an interval, for each integer $N$, the open set where the density exceeds $N$ would have to be dense. Baire's theorem would give points belonging to all these sets. The [proof guide](dos-endpoint.md) explains how the picture changes when infinite values are allowed.
