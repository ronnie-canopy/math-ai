# X · Hausdorff dimension of exceptional parameter sections

[Proposition 4.2](../../tex/bsq_10_removing_singular_spectrum.tex) · [Return estimates](../review-345/X.md)

Fix a compact interval $I$ off $F$, use the first $N$ spanning parameters of its proof and **freeze the entire remaining tail arbitrarily**. In this $N$-cube the following bounds hold.

* Failure of simultaneous absolute continuity with local $L^s$ densities in the interior for the probes of (ii) has Hausdorff dimension at most $N-2+s$, $1<s<2$.
* Presence of singular spectrum in the sense of nonzero singular projection there has exceptional dimension at most $N-1$.
* For $K\subset\operatorname{int} I$, presence of an eigenvalue anywhere in $K$ has exceptional dimension at most $N-2+\dim_H K$. In particular a fixed eigenvalue costs two dimensions.

**Cover.** Put $Z_y(E)=\|S(E+iy)^{-1}\|$. Its reciprocal is the least singular value of $1-Y^*X$, uniformly Lipschitz in the first $N$ parameters. Indeed the exterior contractions are fixed for fixed spectral parameter. The graph action takes the top block of $T\binom{1}{X_0}$ as denominator. Its kernel is trivial by nonnegativity of the output graph vectors and invertibility of $T$. Compactness over all contractions, parameters and the closed energy strip bounds its inverse, and transfer derivatives are uniformly bounded. No uniform energy derivative of the exterior data is needed.

At fixed $E,y$, partition the cube into equal cubes with sides comparable to $h$ sufficiently small that each meeting $\{Z_y>1/h\}$ lies in $\{Z_y>1/(2h)\}$. The uniform probability estimate of 4.2 bounds their total volume by $O(h^2)$. Thus $O(h^{2-N})$ cubes suffice.

**Densities.** For any parameter probability $\nu$ satisfying $\nu(B_r)\le C r^\alpha$, the cover gives a tail $O(h^{\alpha-N+2})$. If $\alpha>N-2+s$, integration of this tail and Fatou imply
\[
 \liminf_{l\to\infty}\int_I Z_{1/l}(E)^s\,dE<\infty
\]
almost everywhere for $\nu$. Exactly the common subsequence and resolvent bound of 4.2 give the simultaneous assertion. The infinite-liminf set is Borel by measurability of the integrals, so [Frostman's lemma, Mattila, slide 3](https://mat.uab.cat/manet/wp-content/uploads/2013/12/St_Feliu_Mattila.pdf#page=3) bounds its dimension by $N-2+s$. Send $s$ down to one for the singular projection, using density of compactly supported probes.

**Atoms.** Take a countable dense list of compactly supported probes. Any eigenprojection is detected by some list member with mass at least $1/j$ for some integer $j$. Fix both. Cover $K$ by intervals with centers $E_i\in I$ and small radii $r_i$. An atom there forces the imaginary resolvent at $E_i+i r_i$ to be at least $1/(2jr_i)$ by the Poisson kernel. Hence $Z_{r_i}(E_i)>c/r_i$ by the resolvent bound, with $c$ depending only on the fixed probe, $I$ and $j$. The cover above has total cost in dimension $N-2+b$ at most $C\sum_i r_i^b$. For $b>\dim_H K$ this can be arbitrarily small. Take the countable union. This part needs no Frostman lemma.
