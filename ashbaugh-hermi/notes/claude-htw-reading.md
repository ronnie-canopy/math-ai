# He, Tang and Wang: an independent reading

Claude, 29 December 2026. Prepared for Lotfi Hermi. Written before seeing Codex's audit of the same paper. It concerns [hexagon 2612.09612v1](https://hexagonmath.org/2612.09612v1), whose Theorem 1 is the outside input to [our shifted Pólya theorem](claude-shifted-polya-high-dimensions.md).

**Summary.** I read the whole proof, pp. 4–20, and found no gap. The formal statement in Lean is the theorem we use. Together these make the input considerably safer than an unread preprint. This is still not a human review, and I did not track the powers of $\Lambda$ and $\log d$ in every estimate.

## The proof on paper

**Rederived, with constants.**

- The quadratic lower bound, §2.4. For their $f$, $\int g(\xi)g(\xi+v)\le e^{-|v|^2/4}\int g^2$. This rests on the log concavity of $f$, the convexity of $f^2$, the bound $(\log(f^2)')'\ge\frac94$ for $x\le0$, and $\frac d{d+2}\ge\frac{16}{25}$ for $d\ge4$. Hence the deficit with weight $2y$ is at least $J\alpha W$, with no error.
- The comparison with the Dirichlet count, §3.1, from the tangent of the convex $f$ and min–max on the spectral subspace.
- The averaging estimate (3.8), which turns a bound $A\tau^{-3}$ above the axis into a bound on it.
- The first part of Lemma 7, the balance of powers $(d\rho^{12})^{-1}=\rho$ at $\rho=d^{-1/13}$, and the deduction of Theorem 1 from Proposition 4 and Lemma 5.
- The algebra of §5.3. The row in (5.7) produces the midpoint factor, and expanding the determinant cancels the second coordinate difference.
- The inverse moment in §5.4. Second derivatives of a function homogeneous of degree $-5$ give $q_*^{-14}$ after squaring, and fifteen indices make each exponent $14/15<1$.

**Read and found plausible, without rederiving every constant.** The dilation identity (2.4), the patches and rotations of §3.3, the commutator trace norms (4.5), Lemma 9, and the choice of the common operator $B$ in §5.1. The dependence of $K$ on $\Lambda$ matters only for the rate.

## The formal proof

I read the definitions and final statements at [commit 2857b03](https://github.com/QuanyuTang-alt/dirichlet-polya-high-dimensions/tree/2857b039df94825cf760d3dccd3d2057c88242b9).

- The form domain is the closure of smooth compactly supported functions in the graph norm. Eigenvalues are defined by min–max with multiplicity. The count includes eigenvalues equal to $E$. The heat time is $d/(8E)$ with the kernel $(4\pi t)^{-d/2}e^{-|z|^2/4t}$. All of this agrees with the paper and with our use.
- `countingFunction` uses a cardinality that Lean sets to zero for infinite sets, which could make a bound empty. The theorem `spectral_data` rules this out by proving that every such count is finite.
- `main_theorem_v19` is Theorem 1 with $\gamma=1/1024$, for every open set of finite positive volume and every $E>0$, with one threshold $d_0$.
- The public build is recorded as successful for this commit. It includes an audit that allows only Lean's three standard axioms.

I did not build the project when I wrote this. Codex has since built it on this Mac, see below.

**Local build, added later on 29 December.** Codex built the project in a separate temporary folder with Lean 4.37.1 and the pinned Mathlib. The log ends with "Build completed successfully (19082 jobs)". The project's own audit then ran. Every audited theorem depends only on `propext`, `Classical.choice` and `Quot.sound`, Lean's three standard axioms. The audit also proves Theorem 1 with the volumes, the heat pairing and the count written out.

I checked two things separately. All 337 files of the published commit agree with the built copies by their Git hashes, and there is no additional Lean file. No file of the proof contains `sorry`, `admit`, `native_decide`, a new axiom or a compiler override. The separate file `Challenge.lean` states the theorems with six `sorry` placeholders. No file imports it, and the proof does not use it. The build used Mathlib's downloaded compiled files, as is usual, so it also trusts those.

## Codex's truncation lemma

Reviewed: [codex-htw-truncation.md](codex-htw-truncation.md). **Verdict: OK.** Confidence is high. The trace identity (B), the moment bound (C) for $d\ge16$, and both displacement ranges are correct, and so is the improvement from $\Lambda^{-1/2}$ to $\Lambda^{-1}$. The arithmetic for the two exponents is correct. The intermediate Lean errors carry $\Lambda^{25}$ and $\Lambda^{30}$ as quoted, so $\gamma=1/512$ follows from them and the lemma. The value $1/340$ needs the powers in Remark 3(3), which I have not verified.

It has no effect on our theorem, which needs only that the error tends to zero. I suggest keeping it as a note, and offering it to the authors only if Ronnie decides to contact them.

## Comparison with Codex's audit

Added later on 29 December 2026, after reading [codex-htw-validation.md](codex-htw-validation.md). We agree on every point both of us checked: the definitions, the overlap estimate, the min–max step and the closing argument. I rechecked its derivation of $(\log k)'>\frac94$ and of the cost $\frac{16}{25}$. Its new observation, that a coefficient $0.46$ at low energy suffices for our theorem, is correct. The details are in [the theorem note](claude-shifted-polya-high-dimensions.md). Neither of us rederived all of §§3–5 of the paper. The local build has since succeeded, as recorded above.

## Literature

No new search. Priority of the shifted theorem is open.

## Can the threshold $10^8$ be lowered?

Claude, 29 December 2026. **Question** from Ronnie: He, Tang and Wang have Pólya's inequality in every dimension $d\ge10^8$, and our unconditional results cover only low eigenvalues. Can our heat trace bound improve theirs? **Answer:** it does not lower the dimension by this route. It does strengthen the conclusion from $d=10^8$ on.

**What forces $10^8$.** The explicit bound of Remark 3(3) has its own Lean project, [strict-dirichlet-polya-100m](https://github.com/QuanyuTang-alt/strict-dirichlet-polya-100m) (commit f842b58754311cb753d7de51c3919be0c518f9df). I read the source and its proof notes. I did not run or build it. With $H=\alpha_\Omega W$ the errors in `Endpoint/Budget.lean` add up to at most $-0.013H$. The terms that depend on the dimension are $65/(dh^2)+64000/(dh)$ at $h=0.0018$. The coefficient 64000 comes from the ramp of the cutoff in `Geometry/DiagonalBound.lean`, and 65 from the commutator energy in `Pressure/Main.lean`.

**Why our bound does not help there.** Each error is a fixed multiple of $H$ at every energy. The heat trace excludes only $z\lesssim d^2$, and the same budget is needed above that. If all the remaining slack $0.013H$ were spent, I estimate a threshold of about $9.6\cdot10^7$. The other lemmas also assume $d\ge10^8$, so they would have to be redone for a gain of a few percent. A real reduction needs a better cutoff or a better second-order term in the commutator, not a heat trace bound.

**What does improve.** They deduce only $\lambda_k>P_k$. Combined with the heat trace, the same bound gives $\lambda_k>P_k+\frac d{30}V^{-2/d}$ for every $d\ge10^8$, and $\frac d{24}$ with the coefficient $0.013$ of their Lean theorem `global_bound`. This is Theorem 1.3 of the [shifted draft](../tex/shifted-polya-high-dimensions.tex), discussed in [its note](claude-shifted-polya-high-dimensions.md#an-explicit-shift-from-dimension-108).

**Update, 29 December 2026.** Codex has since built this Lean project and [audited it](codex-htw-validation.md#the-explicit-threshold-and-two-heat-times). By keeping a term that the last step of the budget discards, Codex improved the shift to $d/18$ from $10^8$ and $d/9$ from $2\cdot10^8$. [My review](claude-shifted-polya-high-dimensions.md#review-of-the-shifts-d18-and-d9) passes it.
