# Boussinesq and spectral theory

Ronnie Dickson · Executive summary · December 2026

Eight research drafts grew out of a question about the Boussinesq hierarchy. **How much of an operator can one recover from its Green’s function at a few points?** The answer depends sharply on the class of coefficients. The second page turns to random operators and the speed of propagation.

### What can a finite Green matrix miss? | V · Theorem 4.3 · p. 40

Choose any finite, nonempty set of observation points. Suppose every entry of the Green matrix at those points is known for every nonreal spectral parameter. Even this much information can miss the entire point spectrum of the self-adjoint operator

$$H=iL_3,\qquad L_3=\partial^3+q_1\partial+\tfrac12 q_1'+ip,\qquad q_1,p\ \text{real}.$$

**For example,** the same data can come from four operators whose sets of eigenvalues are $\varnothing$, $\{-1\}$, $\{2\}$ and $\{-1,2\}$. More generally, for any list of $N$ distinct nonzero real energies, the construction gives all $2^N$ subsets as exact point spectra. The inserted eigenvalues are simple and embedded in the absolutely continuous spectrum.

**How it works.** Part IV prescribes transfer matrices simultaneously at finitely many energies. This lets one construct a common background with no eigenvalues and arrange for the solutions used in double commutation to vanish at every observation point. Inserting the eigenvalues then leaves the entire measured Green matrix unchanged. Independently, Part IV realizes any such finite point spectrum with smooth coefficients supported in an arbitrarily short interval (Theorems 2.4 and 2.6, pp. 12 and 16).

### What the spectral curve restores | 0 · Theorems 4.1, 4.4, 7.2 · pp. 7, 9, 17

For the commuting operators of the Boussinesq hierarchy, each sheet selected by decay contributes to the diagonal Green’s function through the differential

$$\Omega=\frac{F_m y+\alpha_m}{\mathcal F_y}\,dz,\qquad \mathcal F(z,y)=0.$$

On the smooth curve its zeros form the Dirichlet divisor and its dual. The draft identifies the numerator obtained directly from the resolvent with the first Jacobi inversion polynomial. This gives a spectral interpretation of a known algebraic formula.

For the real bounded coefficients on a nonsingular curve in Part V, the one-point $\xi$-function together with the first spatial derivative of the diagonal Green’s function determines the coefficients when the numerator has simple zeros. In exceptional cases the second derivative leaves every ambiguity intact. The third resolves them all (Theorem 2.8, p. 18).

### The expansion at infinity | 0 · Theorem 6.2 · p. 14

Karl Unterkofler’s Conjecture 5.6 in his 1999 Habilitationsschrift predicts the expansion of a Wronskian quotient in terms of the two homogeneous Boussinesq recursions. For $\zeta^3=z$, take $\psi_3$ on the sheet $y\sim\zeta^m$ and the other solutions on the two remaining sheets. In the algebro-geometric case this gives (5.12) with convergence outside a disk containing all zeros of the discriminant.

> **A question for the reader.** Has double commutation been used before to change the entire point spectrum of a third-order operator while preserving its full Green matrix at prescribed sites?

---

## What survives disorder?

For the third-order operator, an absolutely continuous channel survives even when the coefficients are random. Whether singular spectrum can coexist with it depends on the model.

### One channel always remains | I · Theorem 5.1 · p. 21

For bounded real $q_1,q_1'$ and $p$, the absolutely continuous spectrum of $iL_3$ fills $\mathbb R$. This still allows embedded eigenvalues, as the construction on the first page illustrates. The proof reads the multiplicity from the boundary values of two Weyl lines.

For an ergodic operator of odd order $n$ in Part VII, the absolutely continuous multiplicity is almost surely $n-2r(E)$ at almost every energy, where $r(E)$ counts positive Lyapunov exponents with multiplicity (Theorem 3.8, p. 22). At third order a positive exponent still leaves one channel.

### A Cantor law for the amplitudes | III · Theorem 3.1 · p. 14

Take a nonzero smooth pair of profiles supported inside a unit cell. In each cell multiply the pair by an independent amplitude drawn from the middle-thirds Cantor distribution. Shift the grid by an independent uniform phase. Almost surely the spectrum is **purely absolutely continuous of multiplicity one** on the whole line.

The general theorem allows several profiles and more general compactly supported amplitude laws. In the scalar example the key estimate is $\mu(I)\le C|I|^\theta$ with $\theta=\log 2/\log 3>1/2$. The hypothesis allows a singular distribution and excludes a purely two-valued law.

### From direction to speed | VI · Theorems 1.1 and 8.1 · pp. 1 and 14

Paper VI considers bounded ergodic discrete Schrödinger operators and ergodic Jacobi matrices with bounded coefficients and positive off-diagonal entries bounded away from zero. For almost every realization, the time-averaged velocity converges strongly on the absolutely continuous subspace. At almost every energy of zero Lyapunov exponent the two velocities are

$$v_\pm(E)=\pm\frac{1}{\pi k'(E)},\qquad k\ \text{the integrated density of states}.$$

Building on the description of the two directions of motion by Breuer, Ryckman and Simon, the draft computes the speeds. The question for an expert is whether the full strong limit and this speed formula were already known under these ergodic hypotheses.

**Why the distinction matters.** The formula concerns the two channels of Paper VI. In the odd-order examples of Paper VII, averaging the point masses of localized states can produce a density of its own. The full density of states can then exceed the contribution from the moving channel.

### A periodic starting point | II · Theorems 5.2 and 5.3 · pp. 25 and 27

For smooth periodic coefficients, Part II relates McKean’s three-point eigenvalues to trace formulas of every order and gives their high-energy asymptotics.

> **Status.** I chose the questions and directed the work. Claude and ChatGPT/Codex searched the literature, developed and wrote proofs, and ran symbolic and numerical checks. These drafts still need expert assessment of correctness and originality.
