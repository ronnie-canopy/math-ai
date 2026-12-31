# Local dimensions beyond the bounded determinant case

26 December 2026 · Codex · #243 · proposed results for independent review

Use VII.3.9–11, $n=2k+1$, $T=H-E$, $B=B_*$ in a fixed solution basis, and $\mu_1\ge\cdots\ge\mu_n$ the eigenvalues of the interval mass matrix for compactly supported smooth dual probes. Write $d_j$ for the limits of $\log\mu_j(r)/\log r$ when they exist.

* Without a growth assumption, $\mu_1\gtrsim r$ and $\mu_j\mu_{n+1-j}\lesssim r^2$. Thus $d_1\le1$, $d_j+d_{n+1-j}\ge2$, and $d_{k+1}\ge1$.
* Every sorted list in $[0,2]$ satisfying the pair inequalities and containing a one occurs, even at finitely many energies independently. The mean determinant then has growth $L^{\sum_j(d_j-1)+o(1)}$. In particular $(1,3/2,3/2)$ occurs in order three with determinant comparable to $L$. This disproves both pair equality and the middle dimension rule under polynomial growth.
* For constant symbols all real roots together give pair equality, including multiple roots. Nonreal roots permit additional probe-dependent dimensions above two.

Outside the regular half-line regime below, the possibility of lists without a one remains open. No general classification outside these regimes is claimed.

## Universal bounds by the Lagrange identity

Claude obtained the same universal mass bounds independently via the resolvent projections. Here is a direct argument on a real spectral window.

For $g$ in the range of $\Pi_r$ let $Jg$ be its jet at zero expressed in the solution basis, and $Cg=(\langle f_i,g\rangle)_i$. On a fixed interval containing zero and the probes, variation of constants gives $g=u_{Jg}+O(\|Tg\|_2)$ uniformly, hence $\|C-J\|\lesssim r$. Also $\|C\|$ is bounded. Integrate the Lagrange identity on the line against $\frac12\operatorname{sgn}x$. Jets through order $n-1$ vanish at infinity by Sobolev regularity. Thus
\[
 |(Jg)^*B Jg|\le \|Tg\|\,\|g\|\le r\|g\|^2 .
\]
Consequently $\|C^*BC\|\lesssim r$. Since $CC^*=M$, polar decomposition gives the same bound on $\|M^{1/2}BM^{1/2}\|$. If $M$ is invertible this implies $BMB\le C_0 r^2 M^{-1}$. The $j$th largest eigenvalue on the left is at least $\|B^{-1}\|^{-2}\mu_j$ by the singular values of $BM^{1/2}$. This proves the product estimate. For singular $M$ first apply the matrix argument to $M+\epsilon I$ with its actual compressed norm and pass to the limit.

For the lower estimate use the absolutely continuous representation of VII.2.4. In initial jet coordinates $\mathcal K\ge0$ and $\operatorname{tr}(\mathbf B(0)\mathcal K)=p_+-n/2=\pm1/2$ almost everywhere by the projection formula. Thus $\operatorname{tr}\mathcal K$ is bounded below. The matrix with columns $\widehat f_i(\lambda)$ is invertible at $E$ by duality and continuously invertible nearby. Integrating the absolutely continuous contribution gives $\operatorname{tr}M(r)\gtrsim r$. This argument uses no regularity of the spectral density at $E$.

## A separate determinant on each half-line

Write $A_L=A_{+,L}+A_{-,L}$ by splitting the integral at zero, both summands divided by $L$. Define
\[
 K^\circ_L=\max_{\pm}\max(1,\|A_{\pm,L}^{1/2}B^{-1}A_{\pm,L}^{1/2}\|).
\]
Then VII.3.9 holds with $K^\circ$ in its lower estimate and with the following stronger upper estimate, where $P:Q=(P^{-1}+Q^{-1})^{-1}$:
\[
 M(1/L)\ \le\ \frac C L B^{-1}(A_{+,L}:A_{-,L})B^{-1}
 \ \le\ \frac C L(K^\circ_L)^2 A_L^{-1}.                               \tag{1}
\]
In particular $M(1/L)\asymp(LA_L)^{-1}$ if **both half-line determinants** are bounded. If both grow as $L^{o(1)}$ the same comparison holds up to $L^{\pm o(1)}$.

For the proof take $f=\sum a_i f_i$ and solve $Tw=f$ as in VII.3.9. Instead of zero data to the left, prescribe the homogeneous coefficients $i B^{-1}a_-$ to the left and $-i B^{-1}a_+$ to the right, where $a_++a_-=a$. Their difference is the required jump. This amounts to adding one homogeneous solution. On the intervening compact interval the jets are $O(|a_+|+|a_-|)$. The two exterior cutoff estimates in VII.3.9 give
\[
 F_f(1/L)\le C\sum_\pm a_\pm^* B^{-1}A_{\pm,L} B^{-1}a_\pm .
\]
Indeed the fixed interval cost divided by $L$ is absorbed since $LA_{\pm,L}\ge A_{\pm,1}>0$, and the cutoff commutator is exterior. Minimize over splittings. For positive matrices $D_\pm$ the minimum of the split form is $a^*(D_+:D_-)a$, attained at $a_\pm=D_\pm^{-1}(D_+:D_-)a$. Congruence commutes with parallel sum, and
$B^{-1}A_{\pm,L} B^{-1}\le(K^\circ_L)^2 A_{\pm,L}^{-1}$. This proves (1) and its Poisson version.

For $R=DL$, $A_{\pm,L}\le D A_{\pm,R}$. Use this in the split form **before** minimizing, to get $F_f(1/L)\le CD(K^\circ_R)^2a^*A_R^{-1}a$. This is the only input requiring a change in the localization argument of VII.3.9. It gives $M(1/L)\ge c(RA_R)^{-1}$ for $D\ge C_0\log(2K^\circ_R)$. The unit interval estimate and averaged flux bound work separately on either half, so
\[
 \det A_{\pm,L}\gtrsim1,\quad K^\circ_L\lesssim\max_\pm\det A_{\pm,L},
 \quad A_{\pm,R}\le C D^{n-1}(\det A_{\pm,R})A_{\pm,L}.
\]
Sum the last inequalities and take $D$ large constant or $\log L$ as in VII.3.9.

## Prescribing asymmetric dimensions

Remove one entry equal to one. Pair the remaining smallest with largest, and so on. The pair sums are still at least two. Indeed the removed one may be taken at index at most $k+1$ since $d_{k+1}\ge1$, so the larger member at each step is unchanged and the smaller can only increase.

For each pair $(1+u,1+v)$ we have $-1\le u,v\le1$, $u+v\ge0$. On its two flux-dual lines prescribe these **squared** growth powers:
\[
 \begin{array}{c|cc}
  &1&2\\\hline
 +\infty &u&-u\\
 -\infty &-v&v .
 \end{array}
\]
Give the remaining nonisotropic line power zero at both ends. The pointwise maxima are $u,v$ since $u+v\ge0$.

Here are the joining details. Use VII.3.11(ii) with different tail amplitudes on the two sides, $s=|u|/2$ and $s=|v|/2$. Order and label the pairs separately at each end and each energy. At each end choose a hyperbolic basis adapted to the nested negative growth spaces, putting the decaying vector of each nonzero pair on its designated line. To construct it, take a basis $e_i$ of the fastest through slowest decaying spaces extended to a maximal isotropic space. Choose partners $f_i$ with $B(e_i,f_j)=\delta_{ij}$ and subtract half their mutual Gram matrix in the $e_i$ directions to make them mutually isotropic. The orthogonal complement of the resulting planes is one line with the excess sign. The partners obey the required growth bounds by orthogonality to all faster decaying spaces, using the complement identity in VII.3.11. The extra planes and the last line have bounded growth. The scaled jet matrices are uniformly invertible by the constant determinant and zero sum of the powers. Swapping the partners within a plane preserves its flux matrix. Match these labeled bases by the compact transfer of IX.5.2(ii), correcting the determinant by a common phase and translating the tails as in VII.3.11. This works at every specified energy simultaneously.

Unit interval observability now compares each half mean to the diagonal with entries
$L^{-1}\int_1^L x^w\,dx$ for its assigned powers $w$. The half determinants are bounded except for one logarithmic factor per occurrence of $w=-1$. Adding the two diagonals takes the larger power on each line. Thus (1) and the matching lower estimate give the claimed dimensions, with constant comparisons if all prescribed entries are interior to $[0,2]$. The same reasoning gives the determinant power stated above. No specified energy is an eigenvalue since each integrated diagonal diverges. The [common probe argument](local-dimensions-finite.md) applies as well.

## Necessity of a one for regular half-line growth

Assume both half determinants are $L^{o(1)}$ and the ordered eigenvalues of each half mean have limits of their logarithms divided by $\log L$. Then the list of mass dimensions exists and is **exactly** subject to the conditions of the construction above. In particular at least one dimension is one.

First we justify that each half has a fixed basis in which its mean is comparable to $\operatorname{diag}(L^{w_j})$ up to $L^{\pm o(1)}$, with $w_j$ the limiting powers. Group equal powers into blocks. At $L=2^l$ take unitary eigenframes $U_l$ and let $P_l^a$ be the orthogonal projection onto the block of power $a$. Since $LA_{\pm,L}$ is increasing, $A_{\pm,L}\le2 A_{\pm,2L}$. The determinant ratio is $L^{o(1)}$, so $A_{\pm,2L}\le L^{o(1)} A_{\pm,L}$ as well, by bounding the other relative eigenvalues below by $1/2$. Evaluating these inequalities on the two eigenspaces gives
\[
 \|P_l^aP_{l+1}^b\|\le 2^{-l|a-b|/2+o(l)}\qquad(a\ne b).
\]
Thus each sequence of projections converges, since the norm of a difference is bounded by the sum of the leakages to the other blocks in both directions. Write the limits as $P_\infty^b$.

For widely separated powers we need the full gap in the exponent. Fix $0<\epsilon<1/2$. In the transition $U_j^*U_{j+1}$ multiply the norm of each block $(a,b)$ by $2^{l(1/2-\epsilon)|a-b|}$ for a fixed starting $l\le j$. The maximum row sum of these weighted norms is submultiplicative by the triangle inequality for $|a-b|$. Each diagonal norm is at most one and each weighted off-diagonal norm is at most $2^{-j\epsilon|a-b|/2}$ for large $l$, uniformly for $j\ge l$. The product of row bounds is bounded independently of the final scale. Passing to limiting projections,
\[
 \|P_l^aP_\infty^b\|\le C_\epsilon 2^{-l(1/2-\epsilon)|a-b|}\qquad(a\ne b).
\]
Consequently the form on each limiting block $b$ is at most $L^{b+o(1)}$ by taking $\epsilon$ arbitrarily small. Cauchy–Schwarz gives the upper matrix comparison and the determinant gives the reverse. Monotonicity of the integrated means fills the dyadic gaps.

Each half's powers pair to zero by the averaged flux and determinant argument of VII.3.11(i). They lie in $[-1,1]$ since $LA_{\pm,L}\ge A_{\pm,1}$. On each side let $F_\pm$ be the sum of limiting negative blocks and $D_\pm$ the sum of nonpositive blocks. The averaged flux bound gives $D_\pm\subset F_\pm^{\perp_B}$, hence equality by the paired dimensions. The negative spaces are isotropic, of dimension at most $k$. If $s=\dim(F_+\cap F_-)$, then
\[
 \dim(D_+\cap D_-)=n-\dim(F_++F_-)\ge s+1 .
\]
The whole mean is at most $L^{o(1)}$ on this intersection and at least $L^{-o(1)}$ on the Euclidean orthogonal complement of $F_+\cap F_-$. For the latter use the sum of the two fixed projections onto the respective nonnegative blocks, whose kernel is exactly $F_+\cap F_-$. Thus the $(s+1)$st smallest eigenvalue has exponent zero.

Finally the whole mean is, within subpower factors, a finite sum of fixed rank-one forms with weights $L^a$. Order them by decreasing $a$ and retain each new independent direction. Each discarded row is a fixed combination of earlier rows of at least its weight. The retained square invertible matrix therefore gives all the eigenvalue powers by min-max. They lie in $[-1,1]$, and (1) with its lower bound shifts the powers by one to give the dimensions. This proves necessity. The construction has the assumed half-line limits, hence also sufficiency.

## Constant symbols

For $H=p(-i\partial)$ write $m_j$ for the multiplicities of the distinct real roots $\xi_j$ of $p(\xi)=E$, $s=\sum_j m_j$. For **every** dual family the $s$ dimensions below two are the multiset
\[
 \left\{\frac{2l+1}{m_j}:0\le l<m_j\right\}_{j}.
\]
The other $n-s$ dimensions can be chosen as any $n-s$ entries of the multiset with $l\ge m_j$. In particular a free cubic with symbol $\xi^3+\xi$ at zero gives $(1,3,5)$ with suitable probes. If all roots are real, $\det A_L\asymp L^{\sum_j m_j(m_j-1)}$ even though the dimensions still pair to two.

Indeed the Fourier window consists near each real root of an interval containing and contained in centered intervals with radii constant multiples of $r^{1/m_j}$. Use the rows of derivatives of the probe Fourier transforms at $\xi_j$, in increasing order of weight $(2l+1)/m_j$, retaining the first independent rows as above (smaller weight now means larger mass). The first $s$ rows are independent by duality with the real-root polynomial waves. The rows eventually span since Fourier transforms are entire and the probes independent. Taylor-expand at every root to orders large enough that the integrated squared remainders are little-oh of the smallest retained weight in mass units. The scaled monomial Gram on each centered interval is positive definite, so the polynomial forms compare above and below with the weighted row sum. The remainders can then be absorbed by the triangle inequality in $L^2$. This gives all exponents. The same scaled polynomial Gram on the spatial interval gives the asserted determinant when all roots are real, since terms joining distinct frequencies tend to zero after scaling by integration by parts.

To prescribe the extra rows, use the polynomial-wave solution basis including the nonreal roots. Impose duality and impose the desired additional derivative rows as coordinate vectors on the remaining probe indices, setting earlier unused extra rows to zero. These finitely many linear conditions are solvable on any open interval by independence of exponential polynomials at distinct complex frequencies with their polynomial factors. This also explains the dependence on the probes above dimension two.

[Finite checks](../spectral/checks/check_dimensions_flux.py) cover the split identity, flux pairing, signed powers and monomial Grams. The half-line bound and prescription appear in VII.3.9 and VII.3.11. The necessity argument and constant-symbol classification await independent review. Priority open.
