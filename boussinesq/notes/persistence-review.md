# Referee report on #236 and a stronger tangent criterion

26 December 2026 · Codex · [Persistence note](eigenvalue-persistence.md)

## 1. The products and the first variation

Lemma 3 passes. A direct way to get the one-ended asymptotics is to diagonalize the free generator, divide by $e^{\zeta_a x}$ and solve for a constant vector $e_a$ plus a remainder on $(-\infty,-R]$. For $\operatorname{Re}(\zeta_b-\zeta_a)\le0$ integrate the perturbation from $-\infty$ to $x$, and for positive difference integrate backwards from $-R$ to $x$. The kernels are bounded by one. A small tail norm gives a contraction and the remainder tends to zero by integrability and exponential decay in the backward terms. Apply this to all roots to obtain a fundamental matrix. The coefficient transformation in (3) is injective by full column rank of the expansion of the bounded solutions in this basis. Only the slowest nonzero group of products is needed. The trigonometric coefficients vanish by Cesàro averaging against each frequency. This avoids differentiating asymptotic remainders.

For parameter dependence the exterior-power proof in IX works locally since the selected sum of real parts is separated from all other sums, uniformly on a small compact energy interval. Alternatively use the same half-line integral equation directly for the decaying subspace with a fixed exponential weight strictly between zero and the smallest positive real part. Integrate the free positive modes backwards with prescribed positive components at $-R$ and the remaining modes from $-\infty$. After weighting, every energy derivative has a polynomial times a decaying exponential as majorant. In a small $L^1$ neighborhood the integral operator remains a contraction. Continue across the finite interval by the integral equation. This gives smoothness, decay of the differentiated solutions and the uniform exponential bound used for compactness. Unit local evaluation bounds for normalized eigenfunctions at the cut follow by continuity of the finite-interval scalar Gram matrix and its positive minimum at the base point.

Lemma 5 follows by differentiating the quasi-jet system in IX directly. With its matrix $S_w$ the source is $i\mathbf B_0^{-1}(S_{\delta w}-\delta E\, e_0 e_0^*)y_u$. The unperturbed terms cancel in the pairing. This avoids pointwise derivatives of integrable perturbations. In IX the odd bilinear density has factor $(-1)^m i$, not half that factor. Corrected the note and the free-product test. The matrix used for the order-five variation already had the correct factor.

## 2. A local chart for every multiplicity

Write $V,W$ for the two maximal isotropic planes. At the base point choose complements $V_1,W_1$ of $N=V\cap W$ inside $V,W$ respectively. Their mutual pairing is nondegenerate because a null vector in $W^\perp$ belongs to $W$. Continue those complements as smooth subspaces of the varying planes. Their span remains nondegenerate. In its orthogonal complement take the reduced planes
\[
 V_0=V\cap W_1^\perp,\qquad W_0=W\cap V_1^\perp .
\]
Each has dimension $\mu$ and their intersection is exactly $V\cap W$. Trivialize the reduced space by a moving Witt frame with first plane $V_0$, dual null plane and one unit vector of sign $\tau$. Such frames are smooth locally by choosing a smooth basis, solving the dual pairing equations, subtracting half the dual Gram matrix along the first plane to make the dual plane null, and normalizing the remaining orthogonal line. At the base choose the first basis to be the eigenfunction jets and the remaining line to be represented by the normalized $\psi_0$ jet.

In this frame $W_0$ is the graph $(x,Zx,qx)$ over $V_0$ near the base. Its isotropy gives
\[
 Z+Z^*+\tau q^*q=0,\quad Z=-iP-\tau q^*q/2,\quad P=P^* .
\]
Therefore the **exact** intersection dimension is $\dim(\ker P\cap\ker q)$. The derivative of $(P,i\tau q)$ is the normal form $\beta$ of Lemma 4. Indeed at the base $Z=q=0$, the frame derivative cancels between the two planes, and the adjustments by $V_1,W_1$ pair to zero against $N'$. Use the flux normalization of $\psi_0$ for the last row, rescaling that coordinate back if necessary. In particular this is a submersion in the allowed coefficients by Lemmas 3 and 5. For even coefficients use the fixed real normal space of the involution exchanging the planes as in C. Its real dimension count and the annihilator argument check out.

## 3. Repeated first-order eigenvalues also suffice

Let $e$ be any eigenvalue of the Hermitian first variation $A$ with
\[
 d=\dim(\ker(A-eI)\cap\ker c)>0.
\]
There is a smooth curve tangent to the prescribed perturbation along which **exactly $d$ eigenfunctions** occur at $E_0+\varepsilon e$ for all sufficiently small nonzero $\varepsilon$. Other energies are not excluded. The same conclusion holds with one varying coefficient. It also holds simultaneously at distinct energies under the joint surjectivity assumptions of A or B.

Indeed call the preceding chart map $F$ with the common overall sign chosen so its differential on $(e,\delta w)$ is $b=(A-eI,c)$. Pick a finite-dimensional coefficient space $Y$ on which $D_wF$ is an isomorphism to the target. Solve
\[
 F(E_0+\varepsilon e,w_0+\varepsilon\delta w+y(\varepsilon))=\varepsilon b,
 \qquad y(\varepsilon)\in Y .
\]
The implicit function theorem gives $y(0)=y'(0)=0$. The exact intersection formula proves the assertion, including for repeated eigenvalues. Take the product map for several energies. Conversely the compactness and pairing argument of D applied to an orthonormal family of $d$ surviving eigenfunctions at one energy gives at least $d$ orthogonal limiting vectors in that common kernel along a subsequence. Thus the simple-eigenvalue restriction in the original sufficiency statement is unnecessary. This argument concerns curves with a prescribed tangent, not exact survival on the straight line.

## 4. Genericity and scope

For E take a countable cover **of each multiplicity stratum in energy–coefficient space** by the local charts before projecting. A neighborhood in the ambient space of a multiple eigenvalue may contain lower multiplicities missed by that one chart. Separability gives countability stratum by stratum. Closedness of the projection over a compact energy set follows by subsequences. The Baire conclusion then follows.

[Tests](../spectral/checks/check_persistence.py) include rational complex graph examples of both signs and repeated first-order levels. They verify the algebra, not smooth dependence. The excluded single-coefficient energy ratios remain open. The stronger statement in §3 needs independent review.
