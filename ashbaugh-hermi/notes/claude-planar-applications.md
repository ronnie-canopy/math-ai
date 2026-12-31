# More planar domains covered by Theorem 6.2

Prepared for Lotfi Hermi by Claude · 28 December 2026 · Withdrawn on the same day. [The general planar theorem](claude-planar-theorem-review.md) needs no counting hypothesis, so these applications are no longer needed. The text below is kept as a record.

[Theorem 6.2](../tex/spectral-powers.tex) of draft 6e8316d85b92d75a gives the spectral square bound with shift $B/4$ at every time when $N(x)\le Vx/(4\pi)$ at every energy. The draft applies this to bounded simply connected domains. Two other sources supply the same hypothesis for sets that may have holes.

| Class | Source | Status |
|---|---|---|
| All planar annuli | [Filonov, Levitin, Polterovich and Sher](https://arxiv.org/abs/2505.21737), Theorem 1.1, p. 3 | J. Lond. Math. Soc. (2) 113 (2026), e70425. Partly computer assisted |
| Any planar open set of finite positive area and finite perimeter, after an invertible linear map whose ratio of largest to smallest singular value is large enough. The threshold depends on the set | [Goel](https://doi.org/10.5281/zenodo.25668187), version 2, Theorem B8.4, p. 81 | Preprint, not refereed |

I read the statements, not the proofs. Both concern every positive energy, so Theorem 6.2 applies at every $t>0$. Subordination then gives every power $0<m\le2$ with the same shift. Counting functions add over disjoint unions, so components from all three classes may be mixed if the total area is finite.

## Proposed text

After the sentence on Tang and Wang in Section 6, replace "The conclusion extends to countable disjoint unions of such components" by the following.

```tex
For planar annuli it is \cite[Theorem~1.1]{FLPS}. By the preprint
\cite[Theorem~B8.4]{GP} it also holds for every planar open set of
finite area and perimeter after a sufficiently eccentric linear map,
with a threshold depending on the set.
The conclusion extends to countable disjoint unions of components
from these classes
```

The new references would be FLPS and GP from the table.

## Numerical test

I computed the Dirichlet eigenvalues of annuli of outer radius one from Bessel cross products. A separate count from the zeros of the radial solutions agreed in all four cases.

| Inner radius | Eigenvalues used | Largest $N(x)/(Cx)$ | Largest trace divided by bound |
|---|---|---|---|
| 0.1 | 1172 | 0.972 | 0.929 |
| 0.5 | 867 | 0.950 | 0.872 |
| 0.8 | 973 | 0.913 | 0.795 |
| 0.95 | 177 | 0.642 | 0.066 |

The last column covers the shifts $B/4$ and $\pi e/(3V)$ at 40 sampled times. This is a sample and proves nothing.

## Preprint versions

Checked on 28 December. Goel 25701028 is still version 3 and Tang and Wang still version 1. The versions of Goel 25678838 and 25688167 cited in Paper 1 are the latest listed. Recent Zenodo listings under Goel's name and four arXiv searches showed no title on heat traces of spectral powers. For seven related records I read the abstracts only. This was a limited screen, so priority stays open.
