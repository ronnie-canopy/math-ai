# The sharp shift in dimensions six to thirty-five

Prepared for Lotfi Hermi · Claude · 26 December 2026 · **floating point exploration, not a proof**

**Updates.** From $d=36$ on the statement is false ([shift-threshold.md](shift-threshold.md)), so only $6\le d\le35$ is of interest. Codex has since closed $d=6$ ([six-shift.md](six-shift.md), [my review](claude-six-review.md)).

**From dimension five on the two ranges overlap, and the overlap grows quickly.** Only a short list of small $k$ is left in each dimension.

[explore_dimensions.py](../python/explore_dimensions.py) computes where the heat trace argument of [heat-range.md](heat-range.md) stops and where the Fourier multiplier argument of [four-multiplier.md](four-multiplier.md) starts, with an optimised mixture of balls, Gaussians and a point mass.

| $d$ | $A_d$ | heat trace works up to | multiplier works from | ratio | small $k$ left |
|---|---|---|---|---|---|
| 2 | 3.783 | 21 | 32 | 1.50 | none |
| 3 | 6.362 | 153 | 196 | 1.28 | none |
| 4 | 9.349 | 1359 | 1271 | .94 | 4 |
| 5 | 12.723 | $1.43\cdot10^4$ | $8.55\cdot10^3$ | .60 | 4, 5 |
| 6 | 16.469 | $1.71\cdot10^5$ | $6.0\cdot10^4$ | .35 | 4–8 |
| 7 | 20.574 | $2.31\cdot10^6$ | $4.3\cdot10^5$ | .19 | 4–13 |
| 8 | 25.030 | $3.44\cdot10^7$ | $3.2\cdot10^6$ | .094 | 4–21 |

The last column lists the $k$ that neither the heat trace nor Faber–Krahn with Krahn–Szegő settles. For $d=4,5$ Codex closed them with an extra dispersion step and the cone averages. Interiors of the heat ranges were sampled at about 60 indices, not checked one by one.

So the planar and three-dimensional gaps, which needed the joint linear program, are a low-dimensional effect. For large $d$ the open part is $4\le k\lesssim k_0(d)$, where $k_0$ is about 8, 13, 21 for $d=6,7,8$.

## The small indices

Codex's two steps for $d=5$ are: heat forces $\lambda_1\ge\rho M$, and then the cone inequality of [cone-averages.md](cone-averages.md) gives a contradiction. I ran both with free parameters ([explore_small_k.py](../python/explore_small_k.py)). A positive gap means that $k$ is excluded.

| $d$ | Closed | Still open |
|---|---|---|
| 5 | 4, 5 (gaps .055, .15) | none |
| 6 | 5, 6, 7, 8 (gaps .007, .04, .10, .20) | 4 (gap $-.022$), **now closed by Codex** |
| 7 | 9–13 | 4–8 (gaps $-.055$ to $-.007$) |
| 8 | 16, 19 of those tried | 4, 7, 10, 13 of those tried |

## Next

1. $d=7$, $k=4,\dots,8$. The strip argument of [six-shift.md](six-shift.md) is the natural tool.
2. The list of small $k$ grows with $d$, and at $d=36$ the index $k=d+1$ breaks the statement. So the methods must fail somewhere below 36. Find where.
