# Prescribing multiplicity with the two lowest coefficients

26 December 2026 · Codex · Proposed extension of VII.2.17 · [Exact tests](../spectral/checks/check_odd_multiplicity.py) · [Independent transfer and zero arguments](odd-prescription.md)

## Target

For $n=2k+1\ge3$ prescribe every multiplicity from 1 to k at every requested energy, including zero if desired. The necessary and sufficient condition on the set is summability of the $(n-2)/(n-1)$ powers of the absolute energies. The construction should use only $g_0$ and $r_0$. The key issue is to keep the blocks cheap for multiplicity larger than one. At scale $L=|E|^{-1/(n-1)}$ all the higher derivative controls would generally violate the cost estimate. The two available controls have degrees $n-1,n-2$ in the lower triangular grading.

## Reversing the drift

Let $N$ be the upper shift, $G$ the determinant-one flux group, and $C$ the set of generators whose positive semigroup is in the closure of the semigroup of transfers at zero using just the two controls, with time unrestricted. It is a closed convex cone by the product formula. Its lineality $D=C\cap(-C)$ is a Lie algebra and $C$ is invariant under $\operatorname{Ad}(\exp D)$. The drift $N\in C$. Short pulses put $i e_{n1}$ and $e_{n-1,1}+e_{n,2}$ in D, with indices starting at 1.

Degree d means the d-th subdiagonal. The column of entries u has length $n-d$ and satisfies $u_{n-d+1-j}=(-1)^{d+1}\bar u_j$. Its trace against $N^d$ is its sum. Commuting with N multiplies the generating polynomial of u by $1-z$, hence takes the next deeper degree bijectively to the zero-sum hyperplane. Suppose all degrees greater than d are in D. For $U\in D$ of degree h with $2h-1>d$, expand $\operatorname{Ad}(\exp(tU))N$. Terms quadratic and higher lie in D and can be subtracted. Divide by $|t|$ and take both signs at infinity. Thus $[N,U]\in D$. In particular we have the zero-sum part of degree d. The two pulse directions now settle $d=n-1,n-2$.

For $2\le d\le n-3$ we may descend from degree $d+1$ as far as degree $a=\lceil d/2\rceil$ by this same rule. The centered entries below are padded on both sides with equal numbers of zeros. This does not change a trace because it merely translates both sequences in the correlation formula
$$\operatorname{tr}(N^{p+q} UV)=\sum_j u_{j+q}v_j$$
for subdiagonals p and q.

* Even $d=2a$. Descend from $(1,1)$ and $(i,-i)$ by $a+1$ brackets with N to obtain U and V. The trace of their bracket against $N^{2a}$ is $(-1)^{a+1}2ia(2a+3)$. Up to the factor $(-1)^{a+1}2i$ this is the coefficient of $z^2$ in $(1-z)^{2a+2}(1-z^2)$. This supplies the missing direction.
* Odd $d=2a-1$, $a\ge2$. Descend a times from $i(x,y,x)$ with real x,y to U. After subtraction of the terms of order three and higher and division by $t^2$, the same adjoint expansion gives $[U,[U,N]]\in C$. Its trace against $N^d$ is $2(-1)^{a+1}$ times
$$\left(2b+\binom b3\right)x^2-2\left(1+\binom b2\right)xy+by^2,\qquad b=2a+1.$$
The quadratic is minus the coefficient of $z^3$ in $(1-z)^b(x+yz+xz^2)^2$. Its determinant is $-(b+2)(b^3-2b^2-9b+6)/12<0$ for $b\ge5$. Both signs occur. Modulo the zero-sum part this fills the whole line, so degree d is in D.

For $d=1$, $n\ge5$, D already contains a nonzero real zero-sum subdiagonal U. Its double bracket gives a negative sum since $\operatorname{tr}(N[U,[U,N]])=-\operatorname{tr}([U,N]^2)<0$ for the nonzero real diagonal $[U,N]$. Thus $-N^T\in C$ after adding a zero-sum direction and rescaling. For $n=3$ we already have this by a pulse. The matrix $N-N^T$ is skew-symmetric, hence recurrent, and $-(N-N^T)\in C$. Adding $-N^T$ gives $-N\in C$. Consequently the drift belongs to D.

To finish, $N$ and $i e_{n1}$ generate the complexified algebra. For instance at any nonzero constant scalar control the free roots form a regular odd polygon with distinct nonzero differences. The repeated brackets with its companion matrix isolate all off-diagonal matrix units in its eigenbasis, and brackets give traceless diagonals. Thus the closure is G. A nonempty open subset of exact smooth transfers follows from the scalar control derivative in the companion note. Any g factors through a regular smooth transfer and another smooth transfer by density. This also gives local smooth sections through every target, on one fixed interval per target.

## Cheap blocks

Inside an interval of length $O(L)$ use $y=x/L$ and cancel E by $r_0=E$. Add $L^{-n}R(y)$ and $L^{-(n-1)}G(y)$ to $r_0,g_0$ on the core. In y units the core is the zero energy transfer just treated. Outside, the exponents have modulus $L|E|^{1/n}\to\infty$, so the two incoming null planes tend to the last k-coordinate plane by Vandermonde minors. Smooth the two jumps of $r_0$ on intervals of fixed physical width. In y variables each transition has length $1/L$ and the coefficient of $i e_{n1}$ is of order L. The transition transfer therefore tends to a shear by this generator, which fixes the last k-coordinate plane. Choose a target transfer giving the desired intersection of the two limiting planes. Use smooth sections of the group action to adjust for the actual incoming and outgoing planes. The core controls stay bounded in every smooth norm. Both costs are $O(L^{-(n-2)})$, and the fixed-order sup norms tend to zero. The regular scalar germ can be retained, so removal of undesired energies preserves these estimates. The joining proof should reserve neighborhoods of the achieved intersection dimensions at each fixed core to avoid increases in the limit.

## Zero of arbitrary multiplicity

Take $g_0=\gamma |x|^{-2k}$ and $r_0=0$ on both tails. Choose $2\gamma=(-1)^k B^{2k}$ for large B. Apart from $z=0$, the scaled roots $z/B$ tend to the simple roots of $Z^{2k}=(-1)^{k+1}$, none imaginary. Thus the indicial powers $s=k+z$ consist of k exponents of real part below $-1/2$, k of real part above $2k+1/2$, and k itself as the central exponent. This gives k-dimensional decaying planes on both tails, with any intersection attainable by the regular transfer on a middle interval.

Inserting a fixed compact block at R, take its inverse zero transfer transverse on the first k coordinate plane. The incoming right tail plane at $R+b$ tends to that first plane, and transported to R has an invertible bottom k minor. Scale rows by $R^j$, $0\le j\le2k$, then normalize the bottom minor to the identity. The top rows are $O(R^{-1})$. The constant Euler matrix has columns of falling factorials with the last entry shifted by $\gamma$. The projection of the last k coordinate plane to decaying Euler coefficients is invertible by the complementary Vandermonde minor of the other $k+1$ columns. Thus for any fixed vector of decaying coefficients the generated nondecaying coefficients are $O(R^{-a-\operatorname{Re}s_j})$, $-a$ the greatest real part of a decaying exponent. On undoing the row scaling the block jet is $O(R^{-a-k-1})$. The block and right tail then have squared norms $O(R^{1-2a})$, as does the change on the gap. All graph estimates hold with first parameter derivatives for the matching. This gives a summable sequence of changes of zero states by taking R sufficiently large.

## Limits of the tests

The finite checks verify the algebra of the traces with matrices and coefficient extraction and the normalized Euler graph in orders through nine. They do not verify local-to-global transfer control, smooth matching or any infinite-limit argument. The two control restriction, the realization of all multiplicities and the independent transfer argument need review.

## Fixed length and the limiting zero space

The final version in [VII.2.18](../bsq_7_odd_order.pdf#page=33) uses the short-time cone. Its lineality contains the lower diagonals by the trace calculations above and one sign of the principal lowering matrix. Reversing the periodic flow over a time just short of a full period gives the other sign. It matters that the omitted spectral term is of order $\delta^n$ in the rescaled frame. Conjugation back loses at most $n-1$ powers. Leave a regular subinterval for exact matching.

At zero normalize all k columns of the right plane in a fixed chart on the unchanged left side. Require summable changes of these columns and of the corresponding solutions on the right half-line. Isotropy then implies that the k limiting solutions exhaust that half-line space. Tracking the matched columns alone would give only a lower bound on multiplicity.
