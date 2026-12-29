# Checking the He–Tang–Wang input to the shifted Pólya theorem

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Object of review.** [He, Tang and Wang, 2612.09612v1, Theorem 1, (1.2)](https://hexagonmath.org/pdf/2612.09612v1#page=2) and [the formal source at commit 2857b039](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/tree/2857b039df94825cf760d3dccd3d2057c88242b9). The authors [describe the AI contribution on p. 4](https://hexagonmath.org/pdf/2612.09612v1#page=4).

**Verdict.** The original formal theorem passed the local Lean build and axiom audit. Its definitions match the needed input. The handwritten argument is only partially reviewed. The formal project gives an eventual bound without a numerical threshold.

## Local verification of the original

I used the public source archive at the commit above (SHA-256 `f3b4ee24b998eed817fbdccd36a3a7a9c3af15ff175857d73175719e21c91a06`), Lean 4.37.1 on arm64 macOS and Mathlib `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf` with the Mathlib cache. I built all 317 project modules of the solution from source. In the unpacked source directory the commands are

```
shasum -a 256 -c verification/SHA256SUMS
lake exe cache get
lake build Solution
lake env lean verification/Audit.lean
```

All 336 source checksums matched before and after the build. Lake reported 19082 successful jobs including dependencies. I repeated the build command and audit and obtained byte-identical audit output, SHA-256 `5206426fe65049f75368892d902a74d6f8504a3416d107f19b402a86e405f298`. The audit passed for **15643 project declarations**. I inspected [the audit code](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/verification/Audit.lean). It checks the exported targets are present, rejects importing `Challenge` and collects transitive axioms. The only permitted ones were `propext`, `Classical.choice` and `Quot.sound`. The six placeholders in `Challenge.lean` are outside the proof. Both `DirichletPolya.main_theorem_v19` and the expanded `Manuscript.main_statement` report exactly those three axioms.

As a second check I replayed four modules successfully with `lake env leanchecker -v HighDimPolya.Statement HighDimPolya.Quantitative.Scales HighDimPolya.Quantitative.Window HighDimPolya.Operators.Fourier`. This was a sample. The full check above uses the pinned Lean compiler and the cached Mathlib dependencies.

**Explicit threshold.** The distinct [strict-dirichlet-polya-100m source](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m/blob/main/Solution.lean) has 249 matching manifest entries in the snapshot I read (archive SHA-256 `1dd6b0305ca290afa83c093faf34fd7397a5386793f3b098a24199df74860952`). Its `StrictPolya.counting_bound` indeed states the inclusive estimate for $d\ge10^8$ with coefficient $1/100$ and the same heat time. The original build above excluded this project. See the [separate build and extension](#the-explicit-threshold-and-two-heat-times) below.

## A parameter change in the formal proof

**Result.** Lean checked the inclusive bound
$$
 1-\frac{N_\Omega(E)}{W_\Omega(E)}
 \ge (1-Cd^{-1/864})\,\alpha_\Omega(E)
$$
for some $C>0$ and $d_0>0$ with $Cd_0^{-1/864}<1$, for all $d\ge d_0$, all open sets of positive finite volume and all $E>0$. This improves the original formal rate $1/1024$ asymptotically. The constants and threshold may change.

The [generator](../tools/htw_rate_variant.py) verifies the pinned manifest and its listed source checksums before writing a separate project. It changes the scale to $\Lambda=d^{1/432}$ and retains $\rho=1/\lceil d^{1/16}\rceil$. Hence $\rho^{-1}=\lceil\Lambda^{27}\rceil$. The cost of the logarithms is eventually at most one factor $\Lambda$. The three estimates in `Scales.lean` are now
$$
 (1+\log d)^k\Lambda^{25}\rho\le\Lambda^{-1},\qquad
 \Lambda^{32}d^{-1/2}\rho^{-3}\le\Lambda^{32-216+84}=\Lambda^{-100},\qquad
 d\rho^{15}\ge\Lambda^{432-420}.
$$
The original square-root truncation gives $\Lambda^{-1/2}=d^{-1/864}$. No changes to the spectral definitions, the heat time or the truncation technique are needed. I also updated the auxiliary range in `Window.mesh_estimates` and corrected a leftover grid exponent in `Reduction.width_small` identified in [Claude's review](claude-rate-variant-review.md). To reproduce from the repository root, set `ORIGINAL` to the full path of the unpacked original and `VARIANT` to a new absolute path outside it.

```
python3 tools/htw_rate_variant.py "$ORIGINAL" "$VARIANT"
cd "$VARIANT"
lake exe cache get
lake build Solution
lake env lean verification/Audit.lean
```

**Verification of the variant.** For this run I used a custom Python driver under the original Lake dependency environment, writing to a separate compilation directory. The clean Lake build above is an alternative for reproduction. I recompiled all 178 affected modules, including transitive importers, using `lean -j2 -o` in dependency order. The other 139 compiled modules were shared with the original build. I compared the sources byte for byte with a fresh output of the generator. The modified `verification/Audit.lean` passed for 15643 declarations, with the same three permitted axioms. As a separate test, I imported `Solution` from the variant, wrote the displayed conclusion with the denominator 864 explicitly in both places, and supplied `DirichletPolya.main_theorem_v19` directly as the proof. Lean accepted this and the [two intermediate estimates](codex-htw-truncation.md#checking-exactly-which-estimates-are-used) with only those three axioms. The separate test of the two estimates is reproduced by the Lean snippet in the linked note.

The separate [hand argument](codex-htw-truncation.md) improves the truncation itself. Combining it with the variant's intermediate estimates gives $1/432$ by hand. A [second hand argument](codex-htw-overlap.md) retains the actual tent mass and gives every fixed exponent below $1/216$. The formal proof of the final counting bound ends at $1/864$. None of the rates is required for the shifted theorem.

## Statement and nonvacuity

I compared [Statement.lean](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/HighDimPolya/Statement.lean) and [Solution.lean](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/Solution.lean) with the paper. The constants and threshold precede all quantifiers on dimension, open set and positive energy. There is no regularity, connectedness or boundedness assumption beyond openness and positive finite volume.

* The ambient space is Euclidean $\mathbb R^d$ with Lebesgue measure. The form domain closes the graph of a smooth compactly supported function and its $d$ coordinate derivatives in a product of $L^2$ spaces. Compact support lies inside the open set. Closure is in the full Sobolev norm. Distributional differentiation ensures that a zero mass component cannot carry a nonzero derivative component.
* The Rayleigh test runs over every vector in a finite-dimensional subspace of dimension **at least** $j$. The min–max infimum counts repeated eigenvalues. [StatementBridge.lean](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/blob/2857b039df94825cf760d3dccd3d2057c88242b9/HighDimPolya/StatementBridge.lean#L60-L113) identifies each trial set with a closed half-line using projection onto all modes up to and including $E$. This also identifies the index set counted by natural cardinality with a finite initial segment. These facts rule out the empty-infimum and infinite-set cardinality defaults. The public theorem `spectral_data` states attainment, positivity, finiteness and strict bounds on the heat loss.
* The definition uses $n+1$ and $\lambda_{n+1}\le E$. The Weyl term is $V\omega_d E^{d/2}/(2\pi)^d$ with real division, including odd dimensions. The free Gaussian kernel has variance $2t$ per coordinate with $t=d/(8E)$. The normalized loss is one minus the double integral divided by $V$. The audit expands the heat pairing as well as the counting and volume conventions.
* The stronger rate statement in the source has the positive threshold condition $Cd_0^{-1/1024}<1$. The separate fixed-coefficient theorem takes **any** $0<c<1$ with a threshold depending only on $c$. Both are stronger than the particular input needed below.

## How little the shifted theorem needs

In fact we can replace the power-saving hypothesis in [the counting refinement](codex-shifted-count.md) by
$$
 1-N(z)/W(z)\ge 0.46\,\alpha_z
 \quad\text{only for}\quad 0<\tau=\pi e\,d^2/(2z)\le4/3
$$
for volume one and all sufficiently large dimensions. This implication uses neither a quantitative exponent nor its proof. In particular, the earlier fixed-coefficient result with $c=1/2$ suffices. The factor $1/100$ at $10^8$ alone is insufficient for this argument.

To check this, write $b=r_d-A d^{-3/5}$ as in the refinement. Rearrangement and the [direct ball estimate before rounding the radius](codex-ball-overlap.md) give
$$
 \frac{\alpha_z}{\sqrt\tau}\ge \frac{1-\tau/24}{\sqrt{2\pi}}+o(1)
$$
uniformly, by $\pi e R^2/d\to1/2$. Put $p=d/2$ and $a=2b\tau/(\pi e d)$. Since $b/(\pi e)\to1/6$, the logarithm $p\log(1-a)=-\tau/6+o(\tau)$ uniformly. The requisite deficit divided by $\sqrt\tau$ therefore has limiting upper bound
$$
 \max_{0<\tau\le4/3}\frac{1-e^{-\tau/6}}{\sqrt\tau}
 =\frac{1-e^{-2/9}}{\sqrt{4/3}}<0.1726
 <0.1733<0.46\frac{1-1/18}{\sqrt{2\pi}} .
$$
The maximum is at the right endpoint since $e^x<1+2x$ for $0<x\le2/9$. The uniform $o(\tau)$ is needed when $\tau$ tends to zero.

For the next range move the constant-time split from $2$ to $T=4/3$. If $Y=2\sqrt T\,\mathcal A$ then $m=\mathbb E Y=\sqrt{\pi T/2}$ and $\operatorname{Var}Y=T(5/3-\pi/2)$. Taylor's integral remainder gives
$$
 \Psi(T)\le e^{-m}+\frac{1-e^{-m}(1+m)}{m^2}\operatorname{Var}Y
 <0.262<2e^{-2}.
$$
Indeed the quadratic remainder coefficient at $y\ge0$ is $\int_0^1(1-v)e^{-m-v(y-m)}\,dv$, largest at zero. The other time ranges are unchanged. The decimal inequalities here were checked in Arb.

## Independent analytic checks

1. **Scaling.** Dilation by $\sqrt{2E/d}$ takes $E$ to $d/2$, preserves the Weyl term at the corresponding threshold and takes the free heat time to $1/4$. The heat-loss fraction is unchanged. The unitary modulation in §3.1 preserves Fourier support in the physical domain. For the modulated trial vectors the integral of $|\xi+r|^2-d/2$ is nonpositive. The pointwise tangent in (3.1) then yields the desired closed count by min–max. The small-frequency cutoff can only affect the symbol where it is exponentially large, and the outer cutoff operates where the tangent is already negative.
2. **Overlap, §2.4.** Put $k=(f^2)'$, with $f$ as in [the truncation note](codex-htw-truncation.md). By log concavity the Fourier autocorrelation divided by $w$ is bounded by $R(a)=\int f(x-a)^2(1-2x/d)_+^{d/2-1}\,dx$ at $a=|v|^2/4$. Integration by parts gives $-d(R'+R)/2=\int xk(x-a)(1-2x/d)_+^{d/2-1}\,dx$. For $x\le0$, $q=(\log f)'=1/4+z$, $z=16/(16+e^x)\ge16/17$. Hence $(\log k)'=2q+q'/q\ge2q-(1-z)>9/4$. The negative half costs at most $k(-a)\int_0^\infty xe^{-5x/4}dx=(16/25)k(-a)$. Convexity of $f^2$ gives at least $d\,k(-a)/(d+2)$ on the positive half. Thus $R'+R\le0$ for $d\ge4$ and $R(a)\le e^{-a}R(0)$. Plancherel yields the full quadratic defect $J\alpha W$ as a lower bound.
3. **Dilation, §§2.3–2.5.** The factor $c_t^{d/2}$ has logarithmic derivative $-1/c_t$ when $c_t=1-2t/d$. In the translation identity the commutator with multiplication by $\xi_j$ gives $-rU_r$. Dividing by $-r$ cancels the minus from differentiating $\sqrt g$. With $F(x)=x\psi(x)$, the coefficient difference is the trapezoidal error for $F'$ on $[x,y]$, at most $\|F'''\|_\infty(x-y)^2/12$. One power of $x-y$ goes into each commutator. Their summed squares have costs $O(KH)$ and $O(KdH)$ for $H=\alpha W$ by (2.9). Cauchy–Schwarz and division by $d/2$ leave $O(KH/\sqrt d)$. This checks the scaling and cancellation, without fixing the power hidden in $K$.
4. **Closing argument.** The integrated local count error is multiplied by the actual weighted phase mass, bounded by $J$. Only the dilation error requires the entire tent area. Positivity of the count gap follows before replacing the mass by its upper bound. I obtain the stronger truncation estimate in [the separate note](codex-htw-truncation.md).

I agree with [Claude's reading](claude-htw-reading.md) on the input definitions, overlap estimate, min–max step and the new truncation argument. The paper and the code use different scales and intermediate estimates. In particular the PDF uses $\rho=d^{-1/13}$ while the quantitative code uses $1/\lceil d^{1/16}\rceil$. I have not independently proved all the patch, resolvent and index estimates of §§3–5 or certified the uniform powers of $\Lambda$ in Remark 3(3). The formal and paper proofs need separate verdicts.

## The explicit threshold and two heat times

Codex, 29 December 2026. This check concerns [Paper III, Theorem 1.3 and Lemma 2.2](../papers/shifted-polya-high-dimensions.pdf#page=5). The [explicit source](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m/tree/f842b58754311cb753d7de51c3919be0c518f9df) is a separate project from the eventual result above. The archive SHA-256 is `1dd6b0305ca290afa83c093faf34fd7397a5386793f3b098a24199df74860952`. All 250 files in the checkout matched the archive. The 249 manifest entries passed before and after the build.

**What is counted.** In [Statement.lean, lines 33–73](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m/blob/f842b58754311cb753d7de51c3919be0c518f9df/StrictPolya/Statement.lean#L33-L73), the graph closure of compactly supported smooth complex functions gives the Dirichlet form domain. The trial space inequality is non-strict on the whole subspace, and index $n$ tests dimension $n+1$. The theorems `spectral_data` and `operator_spectrum` identify the count with the discrete spectrum including multiplicities. The free heat content integrates $(4\pi t)^{-d/2}\exp(-|x-y|^2/(4t))$ over both variables in the set. This is the heat loss used in the counting estimate after subtraction from volume. The Dirichlet heat trace enters later.

**Reproduction.** Set `ROOT` to the absolute path of this repository and `ORIGINAL` to a clean checkout of the explicit project at the commit linked above. Use its Lean 4.37.1 toolchain and pinned manifest. On this Mac I reused the package cache from the identical dependency revisions of the earlier build, including Mathlib `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`. I built the explicit solution from source. For a fresh checkout the cache command supplies the dependencies.

```sh
cd "$ORIGINAL"
shasum -a 256 -c verification/SHA256SUMS
lake exe cache get
lake build Solution
lake env lean verification/Audit.lean
lake build Challenge
lake env lean --run verification/CompareTypes.lean
lake env lean "$ROOT/lean/htw/ExplicitHeat.lean"
shasum -a 256 -c verification/SHA256SUMS
```

The solution build finished with 18,905 jobs including dependencies. The [audit](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m/blob/f842b58754311cb753d7de51c3919be0c518f9df/verification/Audit.lean) passed for 23,127 exported project declarations. Its output SHA-256 was `d296e7c666283ce02ac8c149c22bc2afaa15040cd774662788a98f6c179fccfe`. The separate challenge comparison matched ten compiled definitions and four theorem types. The solution excludes the challenge placeholders. The six axiom reports in [ExplicitHeat.lean](../lean/htw/ExplicitHeat.lean) (SHA-256 `e92195776ad8eb442b825fdd47e2233ae6494ce8310d3e922c4d490728633baa`) each reported only `propext`, `Classical.choice` and `Quot.sound`. The research-kit runner repeated both Lean checks successfully.

**Where the improvement comes from.** The upstream final theorem uses $0.01$. Our `explicitThirteen` specializes their `Closing.global_bound` at $0.013$. For the larger shifts, `Closing.retained` recombines the three inequalities used by `Closing.bounded` before the last simplification. Write $U=H(1/4)-H(s)$ in the notation of (2.5). The unused term pays for measuring the loss later. In fact,
$$
 W-N\ge(0.01348-10^{-12})H(1/4)+(0.566-P_d)U,
 \qquad H(\rho/4)-H(1/4)\le \frac{\rho-1}{1-4s}U.
$$
The second inequality is just the comparison of two slopes of a concave function. The Lean proof integrates the tangent bound for each Fourier frequency. Since $1-4s>0.999$, the available coefficients $0.0098$ and $0.287$ cover $0.01347(\rho-1)/0.999$ at $\rho=1.7$ and $22$, respectively. The theorem `StrictPolya.longerTime` includes dilation to arbitrary positive energies and exhaustion of unbounded open sets of finite volume. The heat time becomes $\rho d/(8z)$ while the Weyl term stays at $z$.

**Boundary of verification.** The deduction of the shifts from the four counts is by hand. The [Arb checker](../python/check_shifted_split.py) verifies the finite numerical comparisons. A separate 70-digit mpmath calculation using gamma quotients gave $0.263939268714925$, $0.211775898547823$ and $0.078643356391951$ for the three trace bounds, with the unrounded values inside the Arb intervals. Replacing $1/9$ by $1/8$ at the same split fails the high-energy comparison as expected. This test says nothing about the optimal shift. The checks rely on the compiler and cached dependencies and leave independent human review and priority open.

As a further check, the following sample replay passed in the explicit checkout. It covers the endpoint modules listed here. The full solution build and axiom audit above cover the imported project.

```sh
lake env leanchecker -v StrictPolya.Statement StrictPolya.Endpoint.Budget StrictPolya.Endpoint.Bounded StrictPolya.Endpoint.Conclusion Solution
```
