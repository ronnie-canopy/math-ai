# How many consecutive sites determine a periodic lattice?

25 December 2026 · Codex · Proof draft extending the [one-germ count](span-three.md) and [periodic shear calculation](gemini-v3-review.md). [Exact tests](../spectral/checks/check_span_measurements.py). Independent review and priority assessment pending.

## Result

Use the notation and generic complex labelled arrays of the one-germ draft. Put $b_j=a_{j,0}$ and $h=\gcd(N,r)$. For $N\ge3$, the generic fiber of
\[
                    (G_0,b_1,\ldots,b_{k-1}),\qquad 2\le k\le N,
\]
has exactly $\max(h-k,0)!$ elements. The same count holds on replacing those scalars by the full germs at the same sites. Thus the sharp consecutive length including the marked site is $\max(2,h-1)$. This statement concerns a consecutive block starting at zero. The [sparse placement follow-up](span-sparse.md) treats arbitrary sites.

For period two even **both full diagonal germs** leave the entire $\binom{2g}{g}$ ambiguity. The single scalar $a_{0,-1}$ together with $G_0$ suffices generically.

## 1. What a permutation does

Fix the curve, the differential, one half $D$ of its zeros and the order of the small ends $Q_j$ as in the count draft. Write $A_i$ for the product of bottom coefficients on class $i\bmod h$. Then
\[
                     (z^m w^e)(Q_i)=A_i ,
          \qquad m=N/h,\quad e=r/h.
\]
Indeed at $Q_i$ for $j\equiv i$ the only leading term of $z\psi_j$ is $a_{j,-r}\psi_{j-r}$ by the exact end orders. Multiply along the $m$ steps and use $\psi_{j-mr}=w^{-e}\psi_j$.

The pinned shears therefore implement every permutation of the labels other than $Q_0$ while keeping $D$ fixed. In detail, on normalized solutions the change is an invertible periodic linear combination preserving $\psi_0=1$. The union of finite poles with maximum multiplicities over all components is unchanged in both directions. It is $D$ by the frame argument. As throughout, we may intersect finitely many dense opens for fixed words of birational swaps.

There is a useful extra fact. Vary the entire diagonal by an arbitrary periodic diagonal matrix $\Delta$. Applying the same word of shears to $L+\Delta$ changes the output diagonal by exactly $\Delta$. Indeed each cumulative change $S$ is block lower unitriangular within the successive blocks of $h-1$ unmarked sites and fixes the marked classes. Hence $S^{-1}\Delta S$ has diagonal $\Delta$ and reaches at most $h-2$ shifts backwards. It cannot affect either of the bottom two diagonals, which alone determine the next shear by the cyclic linear system. Induction proves the assertion. For $h\le2$ there are no swaps.

## 2. Why complementary halves can never agree generically at site one

Write $E$ for the complementary zeros. Reconstruct functions $\eta_j$ from $E$ using reversed labels $Q'_j=Q_{-j}$. Put $\phi_j=\eta_{-j}$. Then
\[
                     \operatorname{Res}_P(\psi_i\phi_j\Omega)=\delta_{ij}.
\]
For $i<j$ the product with the differential is regular at $P$. For equality its residue is one by normalization. For $i>j$ it has no other pole. Indeed $D+E$ cancels against the zeros, and the lower bound on the small-end divisor of the two functions is
\[
             R_i+R'_{-j}=R_i-R_{j+1}+Q_0\ \ge Q_0 .
\]
The residue theorem finishes the argument.

Multiplication by $z$ can be moved from one factor to the other inside this pairing. Comparing the two finite recurrence expansions proves that the complementary reversed array is $RL^tR$, with $(Rf)_j=f_{-j}$ and ordinary transpose. In particular its diagonal is $b_{-j}$. This proof uses only the normalized sections.

Every complementary ordering is obtained from this one by the pinned shears. Under variation of $b_1$ alone, the site-one diagonal in **every** complementary ordering stays fixed by §1, since $-1\ne1\bmod N$. The original value varies freely. Equality with a complementary answer therefore cuts out a proper locus for each ordering. Exclude their finite union. As in the count draft, generic finiteness lets us exclude their images so the statement holds simultaneously for the whole fiber.

## 3. One extra reading identifies the half

Fix a general curve and the marked end, and vary the normalized differential. For two fixed orders of the other ends the generic relation of equal $b_1$ between halves is invariant under simultaneous full symmetric monodromy on the $2g$ zeros. This is the same sectional monodromy used in the count draft. The preceding generic exclusion applies here since each ordered reconstruction family is dominant in array space by dimension and injectivity.

Suppose halves $D,D'$ in these two orders give identically equal readings with $0<|D\cap D'|<g$. A transposition fixing $D$ setwise changes one element of $D'$. The two resulting values in the second order are therefore equal. Symmetry and connectivity of the single-exchange graph make that order constant on all halves, contradicting §2. Disjoint halves were already excluded. Thus equality generically forces $D=D'$. This argument allows distinct orders on the two sides.

## 4. Reading the labels in order

Fix the half. Suppose two orders first differ at position $j\ge1$. They agree on $R_j$, so $\psi_j$ is identical. The two functions $\psi_{j+1}$ are distinct by exact vanishing at different ends. Taking the first minus the second, their difference has leading term at $P$ cancelled and belongs to $L(D+jP-R_j)$, hence equals $c\psi_j$ with $c\ne0$. Comparing the $z^j$ coefficient at $P$ in the recurrence gives $b_j^{(1)}-b_j^{(2)}=-c$. Conversely agreeing through label $j$ fixes both functions and therefore $b_j$.

Consequently $b_1$ determines the half and, when free, $Q_1$. The rest of the readings determine successive labels, leaving exactly the permutations of the unused labels. These permutations are realized by shears avoiding every observed site, so even the full germs there agree. This proves the formula. For instance $r=N=5$ gives successive counts $4,434,144$, $6$, $2$, $1$.

## 5. Period two

Set $x=1/w$ and $g=\lceil r/2\rceil$. In the two-site pencil the diagonal entries are the even-shift polynomials $B_0(x),B_1(x)$ and the other entries are $U_0(x),wU_1(x)$ where
\[
                 U_i(x)=1+\sum_{j=1}^g a_{i,1-2j}x^j.
\]
The determinant of $zI-L(w)$ depends on the two factors only through their product. Both principal minors use just the even-shift polynomials. Consequently all ordered splittings of the $2g$ distinct generic linear factors into two groups of $g$, normalized by constant one, preserve both diagonal germs. This exhausts the single-germ fiber by the count draft. For factors $1+u_jx$, the coefficient $a_{0,-1}$ is the sum of the selected $u_j$. All such sums are generically distinct, as witnessed by distinct powers of two.

## Checks and limits

The script verifies the reflected transpose on all 40 split period-three lifts. It checks prefix multiplicities on paired shear orbits for $(N,r)=(2,4),(5,5),(10,5),(8,12),(6,9),(5,3)$, and period-two product and subset separation through $r=9$. In the paired-orbit examples only a half and its complement are tested. The general assertion across different halves depends on monodromy and the preceding count draft.
