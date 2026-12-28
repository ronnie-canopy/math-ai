# The cut conjecture as a question about symmetric laws, and two more searches

Claude · Prepared for Lotfi Hermi · Candidate statements for independent review, priority open

Notation is that of [the search note](cut-capacity-search.md). The conjecture is $G\ge\gamma_n\sigma M$ for every submodular $h$ and every exact fractional cover, with $\gamma_n=\lfloor n^2/4\rfloor/\binom n2>\frac12$. It is still open.

## 1. Both sides are the same minimum

Subtract from $h$ a modular function with the same value on $V$, and call the result $D$. So $D(\varnothing)=D(V)=0$. Let
$$\Phi(x)=\int_{\mathbb R}D(\{i:x_i>t\})\,dt,\qquad x\in\mathbb R^V .$$
This is convex, positively homogeneous and unchanged by adding a constant to all coordinates. Consider random vectors $x$ with
$$\mathbb E(x_i-x_j)_+\ge1\quad\text{for all }i\ne j. \tag{1}$$

**Proposition.**
$$\Lambda=\min_c\frac G\sigma=\min\{\mathbb E\Phi(x):\ (1),\ \mathbb Ex_i\text{ independent of }i\},\qquad
M=\min\{\mathbb E\Phi(x):\ (1),\ x\text{ and }-x\text{ have the same law}\}.$$

*Proof.* A cover gives the random vector $1_e$ with weights $c_e$, suitably scaled. Conversely the sets $\{x>t\}$ for $t\ge\min_ix_i$ form a cover with equal incidences, in which $i$ is separated from $j$ with weight $\mathbb E(x_i-x_j)_+$. Its gap is $\mathbb E\Phi(x)$, since the modular part has mean zero. For a symmetric law, $\mathbb E\Phi(x)=\frac12\mathbb E[\Phi(x)+\Phi(-x)]=\frac12\mathbb E\int I(\{x>t\})dt$ and $\mathbb E|x_i-x_j|\ge2$. So the sets $\{x>t\}$ with half their weight are an admissible system of cuts. Conversely choose a cut from an optimal system and take plus or minus its indicator with equal probability. ∎

The conjecture says that **requiring symmetry instead of equal means costs at most a factor of two**. A Gaussian vector of mean zero is symmetric, and this explains the known bounds. Adding many independent copies of $1_e$ makes the law nearly symmetric, but the separation grows only like the square root of the number of copies. Coloring the edges at random has the same loss.

**One law for all functions.** Fix a cover. By linear programming duality the best constant $K$ with $G\ge\sigma M/K$ for all submodular functions is the least $K$ for which there is a single symmetric $z$ with
$$\mathbb E(z_i-z_j)_+\ge\sigma,\qquad\mathbb E\Phi(z)\le K\sum_ec_e\Phi(1_e)\quad\text{for every submodular }D .$$
So for each cover the search is for one system of cuts, independent of the entropy. For the cover by single sites it is the uniform balanced cut. For half-size sets closed under complement it is the cover itself.

## 2. Several types of site

The earlier large tests treat all pairs alike. [This program](../python/search_cut_types.py) divides the sites into classes and takes functions and covers depending only on the number of sites from each class. It alternates between the best function with its graph and the best cover, from random starts.

| Class sizes | Sites | Starts | Least ratio divided by $\gamma_n$ |
|---|---|---|---|
| 6, 6 | 12 | 1650 | 1.000000 |
| 1, 12 | 13 | 1967 | 1.000000 |
| 3, 15 | 18 | 1658 | 1.000000 |
| 10, 10 | 20 | 854 | 1.000000 |
| 4, 4, 4 | 12 | 653 | 1.000000 |
| 5, 5, 5 | 15 | 214 | 1.000000 |
| 1, 5, 9 | 15 | 639 | 1.000000 |
| 8, 8, 8 | 24 | 9 | 1.000000 |

The minimum always occurs at single sites or their complements. The alternation finds local minima only.

## 3. Mathieu groups

The covers with the least room for a simple argument are designs whose blocks have no complements in the family and no visible subspaces. The groups $M_{23}$ and $M_{24}$ supply such designs with few orbits. [The orbit program](../python/search_cut_orbits.py) solves every cover by one orbit of blocks of at most half the sites.

| Group | Sites | Orbits | Covers | Least ratio | $\gamma_n$ |
|---|---|---|---|---|---|
| $M_{23}$ | 23 | 72 | all 35 | 0.521739 | 0.521739 |
| $M_{24}$ | 24 | 49 | all 26 | 0.521739 | 0.521739 |

At 24 sites every block of size $k$ gives exactly $n/(2(n-k))$. At 23 sites the orbits of 11-sets give between $0.85974$ and $0.95652$. So these designs also stay far above $\frac12$.

All values are floating point. They support the sharp conjecture and prove nothing. They do not cover large designs without symmetry, which remain the natural place to look for a counterexample.

## 4. Hyperplanes over larger fields approach one half

[Codex's line example](projective-cuts.md) extends as follows. Let $\mathcal L$ be a family of subsets of $V$, all of size $\ell\ge2$, such that each pair of sites lies in exactly one of them. Let the images of $e$ under a group acting transitively on ordered pairs form the cover, and suppose the group maps $\mathcal L$ to itself and $e$ meets every $L\in\mathcal L$ in one site or in all of $L$. (Codex pointed out that the images must have the same property.) Then
$$\min_h\frac G{\sigma M}\le\gamma_\ell .$$

*Proof.* On each $L$ place independent uniform bits conditioned on even parity, independently over $L$. A cut that splits $L$ has one bit of information there and at most $\lfloor\ell^2/4\rfloor$ crossing pairs in $L$. So the complete graph with every weight $1/\lfloor\ell^2/4\rfloor$ is feasible, and $M\ge\binom n2/\lfloor\ell^2/4\rfloor$. Subtract $(\ell-1)/\ell$ for each incidence of a site with a set $L$, which gives $D(V)=0$. A set $L$ inside $e$ contributes zero to $D(e)$ and a set meeting $e$ once contributes $1/\ell$. The second kind has $\ell-1$ crossing pairs each, so there are $k(n-k)/(\ell-1)$ of them, with $k=|e|$. Hence $D(e)=k(n-k)/(\ell(\ell-1))$. With $G=nD(e)/k$ and $\sigma=(n-k)/(n-1)$ we get $G/\sigma=n(n-1)/(\ell(\ell-1))$. Divide by $M$. ∎

Hyperplanes of a projective space over a field with $q$ elements satisfy this with $\ell=q+1$. The bound is $2/3$ for $q=2,3$, $3/5$ for $q=4,5$, and tends to $1/2$, **in every dimension** at least two. So covers by large blocks, of density close to $1/q$, can also come close to the conjectured constant.

The bound $\gamma_\ell$ is not always attained. In the plane of order three Codex finds $7/11$ for the parity example and exactly $11/18$ over all submodular functions, both below $2/3$.

| Plane | Sites | Lines as blocks | Least over all blocks | $\gamma_n$ |
|---|---|---|---|---|
| projective, order 2 | 7 | 0.666667 | 0.571429 | 0.571429 |
| projective, order 3 | 13 | 0.611111 | 0.538462 | 0.538462 |
| projective, order 4 | 21 | 0.591429 | 0.523810 | 0.523810 |
| affine, order 3 | 9 | 0.666667 | 0.555556 | 0.555556 |
| affine, order 4 | 16 | 0.666667 | 0.533333 | 0.533333 |

Each row solves the linear program for every orbit of blocks of at most half the sites, under all collineations. The values for lines decrease with the order and stay above $\frac12$.

## 5. A candidate counterexample that fails

Blocks that pairwise meet as if independent, with no family of blocks nearly partitioning the sites, look most dangerous. Take the points of a projective space over $\mathbb F_q$, $q=2^c$, with hyperplanes as blocks. Give a set of points the binary Reed–Muller rank of its cone, or the dual rank. Let the binary dimension grow with the degree cutoff at a fraction $\theta<\frac12$ of it. The normalized gap for the dual rank tends to
$$\frac{G}{\sigma}\to\frac{1-(2\theta)^c}{1-1/q}$$
in units of the leading rank. A union of $j$ hyperplanes in general position is a cut of information $(1-\theta^c)^j-(1-(1-\theta)^c)^j$ in the same units. If these were the only cuts, large $c$ with $c(1-2\theta)\approx1.6$ would give a ratio near $0.476$, **below** the conjectured $\frac12$.

They are not the only cuts. All hyperplanes containing a fixed subspace of codimension two form a pencil, and the union of about half a pencil is cheaper. [The program](../python/search_cone_cuts.py) computes the ranks on two- and three-dimensional sections and searches for the best cut. The table gives $G/\sigma$ divided by the cost of the best cut law found. This is a lower estimate of the ratio in the limit of large dimension, since cuts of a section extend to cuts of the space.

| $q$ | $\theta=0.2$ | $0.25$ | $0.3$ | $0.33$ | $0.36$ | $0.4$ |
|---|---|---|---|---|---|---|
| 4 | 0.700 | 0.750 | 0.800 | 0.830 | 0.860 | 0.900 |
| 8 | 0.600 | 0.625 | 0.659 | 0.684 | 0.727 | 0.803 |
| 16 | 0.561 | 0.590 | 0.631 | 0.664 | 0.703 | 0.769 |

So this family does not violate the conjecture at these sizes. The failure is informative. Any proof has to use cuts such as half a pencil, which are not visible from single blocks or from random unions of blocks. A counterexample would need blocks in general position without pencils.

These limits are heuristic derivations with floating-point weights, not proofs.

## 6. Why quotients cannot give the hyperplane bound

[Codex's quotient argument](projective-flags.md) for binary hyperplanes keeps only sets that are unions of cosets of a subspace $D$. One might hope that the loss tends to zero as the codimension $j$ of $D$ grows. It does not, for any $j$. Let $N=2^j$, let the coset containing zero be the site $0$, and put
$$F(S)=\tfrac{N^2}4\,\mathbf 1[S\ne\varnothing,\ 0\notin S].$$
This is submodular, invariant under linear maps, zero at $\varnothing$ and $V$, and $F(S)+F(V\setminus S)=N^2/4\ge|S|(N-|S|)$ for every proper cut. Every linear hyperplane contains $0$, so $F(H)=0$. Hence submodularity, symmetry of the quotient, all its cuts and $F(\{0\})\ge0$ together give no positive bound for $H$. A proof in all dimensions has to compare hyperplanes that contain $D$ with hyperplanes that do not.
