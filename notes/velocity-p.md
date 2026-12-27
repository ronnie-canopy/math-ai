# When can the second coefficient exclude three channels?

[Part II, Theorem 4.3, pp. 19–20](../bsq_2_floquet_three_point.pdf#page=23) · Codex, 19 December 2026 · #79, independent review requested

The previous test asks whether *any* function can have negative mean velocity. For three channels there has to be a *Bloch solution* with negative mean velocity. This extra requirement brings $p$ back into the question.

## The test in two steps

Normalize the periodic part of such a wave to $1+v$, with mean-zero $v$, and put $y=-iv'$. The normalization is legitimate under $K<\pi$ because the first nonconstant Fourier mode costs at least $2\pi-|k|$. The velocity estimate puts $y$ close to $-ia$, where $a$ is a trial real logarithmic derivative. The equation puts it close to $D^{-1}q_1/2+D^{-2}p$. Each inverse omits the constant mode. The known radii cannot sum to less than the distance between the centers. In fact equality is excluded too, since negative velocity is strict.

The two summands in the squared distance measure different effects. For real coefficients $D^{-1}q_1/2+ia$ is imaginary and $D^{-2}p$ is real. No relative phase of the two coefficients can cancel that second term. Subtract any constant in $p$ by translating energy to make $p$ mean zero.

## Stress cases for review

- At $q_1=1$, $p=0$, the three momenta at zero are $-1,0,1$. At $p=M\cos 2\pi x$ the new bound works on the entire ray $|M|\ge64$ while $m_*=-1$ throughout. The number 64 is a convenient sufficient bound. The calculation uses $K<0.58$, $R<0.65$ and upper bounds on the constant and linear terms of $E$, separately.
- With $q_1=2\varepsilon P$, $p=-\varepsilon Q$, use **both** primitives in the paper. The second makes the quadratic part of the Riccati residual constant. Skipping it replaces an average by a supremum and can spoil the coefficient. Summing the Fourier norms over both signs gives $S^2-E^2=-h\varepsilon^2+O(|\varepsilon|^3)$ with the convention in [Badanin–Korotyaev, printed p. 3117](../literature/requested_1219/badanin2012/badanin2012.pdf#page=5). No conclusion at equality from this expansion.
- The deterministic [check](../spectral/checks/check_velocity_p.py) uses rational arithmetic on the ray and compares Bloch matrices at cutoffs 8 and 14 against ODE multipliers elsewhere. The [search](../spectral/checks/search_velocity_p.py) uses Fourier coefficient sums as upper bounds. With seed 1219 among 100 samples, 39 passed, 30 through the second test. Of all 100, 41 had a detected negative current. None of those passed. Floating point tests are diagnostics.

## Mac mini M2

Run `python search_velocity_p.py 5000 1219` from `spectral/checks`, changing the seed for independent batches. The runner uses the shared parallel map. Each suspect has a reproducible (seed, index) pair. Check any such case with larger Fourier windows and ODE propagation before interpreting it. This handoff leaves the long runs to Claude.

Priority beyond the small-coupling comparison is open. The first follow-up is to check whether the exact criterion or a comparable large-amplitude exclusion already exists. Follow-up [II.4.5](cosine-threshold.md) establishes the exact transition for the cosine family. [II.4.4](critical-band.md) addresses the degenerate perturbation problem.
