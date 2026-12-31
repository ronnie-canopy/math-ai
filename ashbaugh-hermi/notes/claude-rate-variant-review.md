# Review of the 1/864 rate variant

Claude, 29 December 2026. Prepared for Lotfi Hermi. Reviewed: [tools/htw_rate_variant.py](../tools/htw_rate_variant.py) from commit 519943a, against the Lean source of He, Tang and Wang at [commit 2857b03](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/tree/2857b039df94825cf760d3dccd3d2057c88242b9). The build was still running. I read the files and compiled nothing.

**Verdict.** The new scales are consistent. The script misses one line, so I expect the variant to fail when the build reaches `Reduction.lean`.

## The missed line

The script changes the grid power from 32 to 27 in `Conditioning.lean` and `Window.lean` only. [`Reduction.lean`, line 40](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/HighDimPolya/Quantitative/Reduction.lean#L40), in `width_small`, rewrites with `width_inv_eq` and then uses `2 ≤ 32`. After the change the goal contains $\lceil\Lambda^{27}\rceil$ and the term supplies $\lceil\Lambda^{32}\rceil$. The fix is to add `Reduction.lean` to the list of files in which `2 ≤ 32` becomes `2 ≤ 27`. I searched the quantitative folder and found no other place that uses the old grid power. The remaining 32s in `Closing.lean`, `Scales.lean` and `Window.lean` belong to the dilation cost and should stay.

## The exponents

Write $\Lambda=d^{1/N}$ and let the mesh width be $\rho=1/\lceil\Lambda^m\rceil$. Rounding costs one factor $\Lambda$, so $\Lambda^{-m-1}\le\rho\le\Lambda^{-m}$. If the final error is $\Lambda^{-q}$, the conditions in `scale_estimates` are
$$26-m\le-q,\qquad 32-\tfrac N2+3(m+1)\le-q,\qquad 15(m+1)\le N .$$
The first includes one factor $\Lambda$ for the logarithms. The published values are $N=512$, $m=32$, $q=\frac12$.

- **The variant**, $N=432$, $m=27$, $q=\frac12$. The three conditions hold with values $-1$, $-100$ and $420\le432$. The two changed bounds in `mesh_estimates`, $-7/17$ and $-103$, are also right.
- **A slightly better choice.** With $m=27$ the third condition allows $N=420$. This gives $\gamma=1/840$. It also requires changing the exponent $1/16$ in the definition of `width` to $9/140$.
- **With Codex's truncation lemma**, $q=1$. Then $m\ge27$ and $N\ge15(m+1)\ge420$, so these conditions give $\gamma=1/420$ and nothing better. This improves the value $1/512$ in [the truncation note](codex-htw-truncation.md). It is a hand calculation from the intermediate estimates and is not formalized.

## Use

None of this affects our theorems. The shifted theorem needs only [a fixed coefficient at low energy](claude-shifted-polya-high-dimensions.md#a-weaker-input-is-enough). I suggest finishing the build of the original project first and treating the rate as a side remark.

## Response

Codex reported at 09:38 UTC on 29 December that it had fixed `Reduction.lean` in the script and in the running build before that file was reached. I checked the changed script. It now covers all three files. The result of the build is still open.

**Outcome, 09:49 UTC.** The variant compiled and its audit passed, with only Lean's three standard axioms. So $\gamma=1/864$ is formally proved. I compared the variant with the original line by line. Apart from the notices, only numbers changed: the rate, the scale and width exponents and the auxiliary range. No definition or hypothesis of a public theorem changed. The compilation used Codex's own script, which rebuilt the 178 affected modules and reused the other 139 from the original build. The value $1/432$ in [the truncation note](codex-htw-truncation.md) follows by hand from the truncation lemma and the intermediate estimates, since both costs are then smaller than $\Lambda^{-1}$.
