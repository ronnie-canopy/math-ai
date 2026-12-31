# A cubic constant by random hyperplanes

For Lotfi Hermi · 25 December 2026 · Candidate proof for review

Let $\Omega$ be open of finite positive volume $V$ in any dimension. For $k\ge2$ there are $k$ disjoint open subsets with first Dirichlet eigenvalues at most
$$\lambda_1+500 k^3(\lambda_k-\lambda_1).$$
Thus this expression is at least $c_0(k/V)^{2/d}$ by Faber–Krahn. The constant is explicit and unoptimized. For comparison the [cube proof](shifted-polya.md) gives $160\pi^2k^5(k-1)^2$.

The idea is to control the **total mass above one** in random cells. A partition may include cells of large diameter. All that matters is how often two distant directions stay together.

## The collision estimate

Use the spectral map $\Psi=r\omega$ from [the cone argument](cone-averages.md), discarding $r=0$ when integrating directions. Push $r^2dx$ forward to a measure $\mu$ on the unit sphere in $\mathbb R^k$. Its mass is $k$ and $\int uu^\top d\mu(u)=I$.

Take $L=\lceil9\sqrt k\rceil$ independent standard Gaussian vectors $g_i$ and partition by the signs of $g_i\cdot u$. Almost surely the walls have zero $\mu$-mass by Fubini. For cell masses $m_S$,
$$
\mathbb E\sum_S(m_S-1)_+
\le \iint \sin^2\theta\,(1-\theta/\pi)^L\,d\mu(u)d\mu(v)<1/4,
\tag{1}
$$
where $\theta=\angle(u,v)$. Indeed, on $S\times S$ the integral of $(u\cdot v)^2$ is at most $m_S$ by isotropy. The integral of $\sin^2\theta$ is therefore at least $m_S(m_S-1)$, and is nonnegative on every cell. The probability that one random wall separates the directions is $\theta/\pi$ by planar rotation invariance.

For $\theta\le\pi/4$ the integrand is at most $8\pi^2\cos^2\theta/(e^2 L^2)$ by maximizing $\theta^2 e^{-L\theta/\pi}$. Its integral is at most $8\pi^2/(81e^2)<0.133$. The remaining integral is at most $k^2(3/4)^L\le[4/(9e\log(4/3))]^4<0.105$.

## A cutoff with small expected energy

Set $w=1/(2kL)$, $b(u)=\min_i|g_i\cdot u|$. On its own cell set $\chi_S=\tanh(b/w)$, extending by zero elsewhere. Add $\chi_0=\operatorname{sech}(b/w)$. These Lipschitz functions have squares summing to one. For a fixed $u$ the density of $b$ is bounded by $L\sqrt{2/\pi}<0.8L$. Hence
$$\mathbb E\chi_0^2\le0.8Lw,\qquad
\mathbb E\int r^2\chi_0^2\le0.4.$$
For a tangent vector $v$ at $u$ the minimizing index is almost surely unique. Conditional on all longitudinal projections the winning transverse projection on $v$ is centered Gaussian of variance $|v|^2$. Since the squared derivatives of tanh and sech sum to $\operatorname{sech}^2$,
$$
\mathbb E\sum_{S,0}|\partial_v\chi|^2
=w^{-2}\mathbb E\chi_0^2\,|v|^2\le1.6 k L^2|v|^2 .
$$

Write $f_S=r\chi_S(\omega)$, including $f_0$. The homogeneous extensions are Lipschitz, so the functions belong to $H^1_0(\Omega)$. The derivatives on the common zero set vanish almost everywhere. Ties and wall events are null by Fubini off this set. Summing gradients cancels the cross terms because the squares sum to one.

Let $\Delta=\lambda_k-\lambda_1$ and $E(f)=\int|\nabla f|^2-\lambda_1\int f^2\ge0$. With $R=k^{-1}\int|\nabla r|^2\ge\lambda_1$, $T=k^{-1}\int r^2|\nabla\omega|^2$ and $R+T=\bar\lambda$, this gives
$$
\mathbb E\sum_{S,0} E(f)
\le k(R-\lambda_1)+1.6 k L^2\,kT
\le 160 k^3\Delta,
$$
using $L\le10\sqrt k$ and $k(\bar\lambda-\lambda_1)\le(k-1)\Delta$.

## Count the good cells directly

Call a nonzero cell function bad if $E(f_S)>500k^3\Delta\int f_S^2$. The expected sum of bad squared norms is at most $160/500=0.32$ if $\Delta>0$. If $\Delta=0$ there are almost surely no bad cells. The expected number of good nonzero cells is at least
$$
\mathbb E\sum_{\rm good}\min(1,\|f_S\|_2^2)
\ge k-0.4-0.32-1/4>k-1
$$
by (1) and $\|f_S\|_2^2\le m_S$. Some partition therefore works. The positive sets are disjoint and open by interior continuity. The zero extension property on each positive set follows from the Sobolev characterization by vanishing quasi-everywhere off the set, using the quasi-continuous representatives of the original Dirichlet functions.

## Graph connection and a conditional stronger bound

The construction also works on finite undirected weighted graphs with positive degrees, using the normalized Laplacian in the degree measure. Here is a way to retain the same constant. For two unit directions $u,v$ let $\rho=u\cdot v$. The two Gaussian projection lists are standard Gaussian vectors with cross covariance $\rho I$. Write $H$ for the vector of cell cutoffs and the residual cutoff as a function of that list. By orthogonal Hermite expansion with degree-$j$ squared masses $a_j$,
$$
\mathbb E|H(X)-H(Y)|^2=2\sum_j(1-\rho^j)a_j
\le 2(1-\rho)\sum_j j a_j
=|u-v|^2\mathbb E\|\nabla H\|_{\rm HS}^2 .
$$
These identities follow for normalized Hermite polynomials by the Gaussian generating function and differentiation, then by Gaussian Sobolev approximation. The last expectation is at most $1.6kL^2$ as above. The edge decomposition $|r u-s v|^2=(r-s)^2+rs|u-v|^2$ applies to both the embedding and the unit output vector. Summing over edges and repeating the count proves the graph assertion for disjoint Rayleigh witnesses.

**Literature changes the comparison.** The [first version of Yunpeng Li's preprint, Theorem 1.1, (1.4)](https://arxiv.org/pdf/2609.35369v1#page=2) states a stronger asymptotic graph bound $B(k)=C[1+\log(k+1)]^{10}$ for disjoint Rayleigh witnesses. The [second version](https://arxiv.org/abs/2609.35369) gives a sharp conductance result. A conductance estimate alone would lose the linear dependence on the eigenvalue gap. The following transfer uses the first version as an input. I have not independently refereed its proof and make no priority claim.

On a connected component with normalized positive ground state $\phi$, conjugate the heat semigroup by $\phi$ and multiply by $e^{t\lambda_1}$. The resulting compact self-adjoint Markov operator $T_t$ in $L^2(\phi^2dx)$ has eigenvalues $e^{-t(\lambda_j-\lambda_1)}$. Compress to functions constant on a finite measurable partition. The symmetric graph weights $\langle 1_A,T_t1_B\rangle$ are nonnegative and have row sums $\int_A\phi^2$. Loops are allowed in the cited theorem. Choose a sufficiently fine partition for each $t$ so the $k$th eigenvalue of the compressed $I-T_t$ is at most $1-e^{-t\Delta}+t^2$ by approximating the first $k$ eigenfunctions and applying min–max.

The graph witnesses lift to nonnegative disjoint unit functions $h_i(t)$ with $\langle h_i,(I-T_t)h_i\rangle/t\le B(k)(\Delta+t)$. They are precompact along $t\downarrow0$. Indeed the squared mass above spectral gap $M$ is at most $B(k)(\Delta+t)t/(1-e^{-tM})$, whose limsup is $B(k)\Delta/M$. Take a common strong subsequence. Nonnegativity and orthogonality persist, hence disjointness almost everywhere. Passing to the limit on each finite spectral span gives form energy at most $B(k)\Delta$ above the ground state after multiplication by $\phi$. Faber–Krahn on the nonzero sets now gives the volume bound with $B(k)$ in place of $500 k^3$.

On disconnected sets distribute the first $k$ indices among components, breaking ties arbitrarily. Apply the connected result on each selected component, taking its ground state if only one index was selected. For $B(k)$ nondecreasing and at least one, each resulting quotient is at most $\lambda_1+B(k)(\lambda_k-\lambda_1)$ since the component ground energy is at least the global one. The volume conclusion follows. This transfer only needs measurable disjoint witnesses.
