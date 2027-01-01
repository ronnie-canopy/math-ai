# Sharpness of the compact oval bound with $h_2=0$

20 December 2026 · Codex · [Proposition 3, pp. 2–3](bernatska-skrypnyk-comment.pdf#page=2) · [Exact checks](../python/check_h2_sharp.py) · [Review #96](review-ledger.md)

**Answer.** The maximum is $3N-1$ compact affine ovals for each $N\ge1$. Including the component through infinity, this gives $r=3N=g$. In particular, one can attain the largest number of components consistent with every real component of the Jacobian meeting the sigma divisor. The theorem makes no claim that every individual solution plane hits it.

## How the construction works

Start one degree class lower, with $w^3=P w+Q_0$ of type $(3,3N-1)$. Use the rational curve of [Paper 0, §10](../papers/bsq_0_green_jacobi_inversion.pdf#page=31) with $P=3z\beta\gamma$, $Q_0=z\beta^3+z^2\gamma^3$. The new proof chooses $\beta,\gamma$ by separated powers of four, avoiding quadrature or an existence theorem. There are three sign checks.

1. At $|t|=4^{2k}$, the ratio of the magnitude of the term of exponent $i$ to that of exponent $k$ is $4^{-(i-k)^2}$. For the exponents $0,1,3,4,\ldots,3N-3,3N-2$ the signs run $+,-,+,-,\ldots$ on the positive ray and $+,+,-,-,\ldots$ on the negative ray, ordered outwards. This accounts for all $3N-2$ roots. Neither polynomial can vanish at a common point, since a common point would be nonzero and its three cube roots would all be real. The cubes of the real roots of $H$ are distinct zeros of $\beta^3-z\gamma^3$, exhausting its degree.
2. The discriminant is $-27z^2(\beta^3-z\gamma^3)^2$. At each of the $3N-2$ nonzero zeros, $Q_0=2z^2\gamma^3\ne0$. Shrinking $Q_0$ by a factor $1-\varepsilon$ makes the discriminant positive at all these centres and keeps it negative at fixed nearby endpoints. The zero at the origin is unused. Multiplication by $(1-z/L)^2$ next converges uniformly to 1 on the old intervals. Their strict signs persist. The order of these choices matters, especially on the negative axis.
3. On the additional interval $[L/2,2L]$, the discriminant is positive at $L$ and negative at both ends since $Q_0^2/P^3$ grows linearly there. The new factor has a double zero. A small positive constant addition to $Q$ makes it strictly positive throughout that interval. Consequently the two folds bounding a positive-discriminant component around the centre join the same pair of sheets. The same argument applies on each old interval where $Q$ has constant nonzero sign. There is no need to assert that each interval contains only two folds before applying the upper bound.

To see that one constant addition suffices even over $\mathbb C$, differentiate $4P^3-27(Q+\delta)^2$. A repeated zero with $P\ne0$ must satisfy $3(Q')^2=P(P')^2$. The two sides have degrees $6N$ and $6N-5$. The candidate points, including zeros of $P$, are finite and each forbids at most two values of $\delta$. A squarefree discriminant excludes affine singularities. The compactification in the statement uses the smooth model with a single real point at infinity, since $\gcd(3,3N+1)=1$. If the leading coefficient of $Q$ is $A>0$, substitute $w=A^{1/3}W$, then translate $z$ to centre $Q$. The resulting linear coefficient is the translated $A^{-2/3}P$, still of degree $2N-1$.

## Reproducible tests

The exact script uses $\varepsilon=1/1000$, $L=4^{6(3N-2)+12}$ and $\delta=4^{-40}$ for $1\le N\le8$. It isolates the real roots of $D$ and $Q$ together, orders the signs at successive folds, and checks squarefreeness over the rationals. The counts are $2,5,8,11,14,17,20,23$. These particular scales are tested only in the indicated range. The proof permits the parameters to depend on $N$.

A smaller degree-seven witness uses $b=25z+66$, $c=6z+85$, $P=3zbc$ and
$$
 Q=(1-10^{-6})(zb^3+z^2c^3)(1-10^{-10}z)^2+10^{-4}.
$$
It has five compact ovals before and after normalization. The first trial for this pair, $(\varepsilon,L,\delta)=(10^{-3},10^6,1)$, has four. The script also checks the old quartic in the draft and the quartic $w^3=3w+(z^2-2)^2$. This checks only their real topology.

## Priority search

I searched for real trigonal M-curves, exceptional fibres, real dessins, Harnack polynomials with missing monomials, trigonal morsifications and real finite-gap Boussinesq solutions. I found no statement of this sharp bound in the sources below. This is a limited search. The *upper bound* is the more distinctive question. The lower bound adapts a familiar smoothing of solitary points.

- [Bernatska and Skrypnyk, 2026](https://doi.org/10.1063/5.0320397), [local copy](../references/Bernatska2026.pdf#page=12), (55), (74), §§VI–VII. The restriction and the wider family occur there. The question is how many real components survive the restriction. The two versions use different numbering.
- [Mikhalkin and Rullgård, §2](https://arxiv.org/pdf/math/0010087#page=4) state existence for every Newton polygon. That statement leaves the coefficients free. [Nisse, Definition 3.1 and Theorem 3.2](https://arxiv.org/pdf/2612.06475#page=5) imposes toric boundary conditions. Full support for those Harnack curves alone does not rule out arbitrary M-curves. [Question 29.1](https://arxiv.org/pdf/2612.06475#page=53) concerns ovals in maximal position. Moreover depressing a cubic with a $w^2$ term of degree $N$ can change the $z^{2N}w$ coefficient. Merely omitting this monomial before depression does not prove the result.
- [Degtyarev, Itenberg and Kharlamov, (3.3.2)–(3.3.3)](https://arxiv.org/pdf/math/0610063#page=15) and [Theorem 6.2.3](https://arxiv.org/pdf/math/0610063#page=49). Put $u=1/z$, $Y=u^{N+1}w$. In the ruled surface chart the linear coefficient has order at least three and the constant term order two. This model has a cusp, whereas the almost generic classification concerns nonsingular curves without vertical flexes. Its $j$ has a zero of order at least five for $P\not\equiv0$. Do not confuse this chart with the smooth normalization or the smooth vertical flex of the separate $3n+2$ problem in Paper 0.
- [Degtyarev, Itenberg and Zvonilov, Appendix A](https://arxiv.org/pdf/1102.3414#page=22) and [Zvonilov, p. 3](https://arxiv.org/pdf/2002.11548#page=3) treat deformations and genericity. They do not preserve the specified orders at the cusp in this calculation. [Jaramillo Puentes, abstract](https://arxiv.org/pdf/1810.02206#page=1) treats totally reducible trigonal curves and weight $(3,3n)$, a different local model. The full Degtyarev book remains unchecked.
- Zixuan He's earlier reported counterexample already gives an attaining **quartic**. The [Zenodo record](https://doi.org/10.5281/zenodo.24962521) returned HTTP 410 on 20 December 2026. Its removal notice dates to 18 December. No replacement located by title or identifier. Preserve attribution without relying on the unavailable proof. A removal notice gives no mathematical verdict.

**Next referee questions.** Check the old intervals on the negative axis, the extra interval and the avoidance of nonreal singularities. Search the real trigonal literature for prescribed cusp data $({\rm ord}\,g_2,{\rm ord}\,g_3)=(\ge3,2)$ or the corresponding prescribed zero of $j$. No priority claim is warranted until that comparison has been taken further.
