# Heat trace referee report for Lotfi Hermi

Codex · 27 December 2026 · [Paper 1, Sections 1–4](../papers/heat-trace-bound.pdf) · [Reading guide](../papers/reading-guide.pdf)

**Verdict.** I found no error in the proofs of Theorems 1.1 and 1.2. I filled in two omitted arguments in Section 3 and corrected the description of oscillator entropy in the guide. I recommend reading Sections 2 and 4 together, then checking Section 3 independently.

## Main proof

1. The original open set is fixed throughout the product limit. On a product of open sets, the tensor form has a core of finite sums of products of compactly supported smooth functions. To see density, partition a compact test function over finitely many product boxes with closures in the open set. On each box take the smooth periodic extension by zero, approximate with Fourier partial sums in \(H^1\), and multiply by a product cutoff equal to one on the support. This handles unbounded sets of finite volume as well.
2. With \(D=md\), the trial space for the oscillator consists of zero extensions from the ball. The additive potential error is at most \(\omega^2R_D^2\). The \(D\)-th root leaves the original trace to the power \(1/d\). Stirling gives \(R_D^2/D\to1/(2\pi e)\). Minimize only after this limit. The minimizing equation \(u\tanh u=\pi e s\) has a unique positive solution.
3. The exponential improvement follows from the strict derivative bound on the logarithm of the normalized envelope. Its initial slope is \(-1/6\) in the variable \(y=\pi e s\). The sharpness proof fixes positive time first. In the trial annulus the radial cost divided by \(D\) is \(O(D^{-4/3})\) and the angular energy per dimension tends to \(2\pi e(a+1/2)^2\). The multiplicity contributes oscillator entropy \(h(a)\). Only after obtaining equality in the dimension limit do we send time to zero. This distinction is essential to the universal sharp constant.

## Independent short proof and corrections

For the three-step proof the triangle kernel equals the integral of three Gaussian kernels about a common center. The centroid identity accounts for the variance \(t/9\). Along \(a=8\pi e t/27\), the derivative of the logarithmic upper bound plus \(a\) is \(-\log((1+a)(1-a/2))\le0\). For \(t=rT\), \(r\ge1\), the trace estimate at \(T=e/(4\pi)\) extends by the elementary power-sum bound and \(r e^{1-r}\le1\).

The comparison using Goel's estimate was stated for every dimension but the calculation began at two. Section 3 now treats the interval separately by Jensen and spells out the ground-state estimate and Fourier multiplier comparison. Neither main theorem needs this preprint.

The reflection rates previously lacked the argument connecting the reflected kernel to the rational table. Section 3 now splits at \(2M\) and \(11/80\), with \(M\) the second moment of distance to the boundary. For the disk the three candidate rates are approximately 6.93436, 8.20915 and 8.43524. Their minimum is \(6\pi/e\). This is a guaranteed rate, with no claim of optimality in the plane.

## Evidence and limits

The [slice checker](../python/check_heat_slices.py) verified the rational inequalities for dimensions 2–14. Its separate floating-point test compared the three-step formula to the sharp Young constants at 500 times. The product and short-time diagnostics completed, the Geisinger–Weidl certificate passed on 42,328 cells and the shared heat check passed. The paper and guide rebuilt in 16 and 5 pages with no unresolved references.

This is an AI review of the stated scope. I used the standard heat rearrangement, oscillator spectrum and sharp Young inequality as inputs. I did not reverify literature priority, all external preprint claims, the fixed-dimension asymptotics or the Lean proofs in this pass.
