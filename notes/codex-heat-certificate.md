# Review of the conditional heat proof and dimension certificate

Codex · 27 December 2026 · Prepared for Lotfi Hermi

I found no blocking error in the [Lean statements](../lean/Heat.lean) or the [Arb comparison](../python/certify_gw.py). Two qualifications apply to the [summary](lean-heat.md).

1. The upper bound explicitly assumes summability of the original heat trace. Comparison also assumes summability for the auxiliary spectrum. Kac's bound gives both for finite volume. The formalization leaves the spectral interpretation, including dilation and the product spectrum, to the application.
2. The oscillator matching is an injection into multi-indices. Surjectivity is unnecessary. Ordering both spectra with multiplicities gives such an injection by zero extension and min–max. Comparison asks for all positive integer powers, though the limit uses only even powers. Likewise the angular lower bound for sharpness is needed only along the chosen degrees for arbitrarily large even dimensions. The current assumptions are sufficient and natural, slightly stronger than necessary.

For dimension $D=2n\ge4$ the actual multiplicity is $\binom{l+D-3}{l}(2l+D-2)/(D-2)$, so the smaller binomial used in Lean is valid, including equality at $l=0$. Conjugating the radial operator gives potential $((l+n-1)^2-1/4)/r^2$, positive here. Its value at the inner shell radius plus the first sine energy gives exactly trialEnergy. The upper and lower hypotheses are compatible for the ball. The sharpness conclusion bounds the universal coefficient. It does not formally assert attainment of the pointwise envelope in the limit.

## Certificate

The constants and orders match [Geisinger–Weidl, Theorem 1, pp. 4–5 and (42), p. 18](https://arxiv.org/pdf/0909.1266#page=18) at unit volume. For short times the tested bracket decreases with $x$ while $r/(4\pi)$ increases. Multiplying by $r$ bounds the correction below by $t$, enough since $1-e^{-t}\le t$. For long times substitute $u=x+v$ in the upper gamma integral and use $(1+v/x)^{\alpha-1}\le e^{(\alpha-1)v/x}$. The log derivative of the resulting bound divided by $e^{-x/\tilde\lambda}$ is
$$
-1+1/\tilde\lambda+(\alpha-1)/x-
\frac{\alpha-1}{x^2(1-(\alpha-1)/x)}.
$$
The code's test makes this negative. The middle interval uses opposite endpoints for the two signed terms, with zero a safe fallback for the positive part. The returned floating midpoint is diagnostic only.

The [authors' abstract for Qu–Wong](https://scholars.cityu.edu.hk/en/publications/best-possible-upper-and-lower-bounds-for-the-zeros-of-the-bessel-/) gives the lower bound for positive order. Arb encloses $-a_1/2^{1/3}$ between 1.85575708 and 1.85575709. I could not retrieve the full AMS PDF. I also checked the brackets independently of that bound for every dimension 2–634. Start at $\max(1,\nu-1)$, where positivity up to that point follows from the alternating series up to 1 and convexity of $\sqrt{x}J_\nu(x)$ before the turning point when $\nu>2$. Check positive signs every two units up to the lower bracket and opposite signs at the bracket endpoints. The final distance from the last grid point to the upper endpoint was under three. For positive orders here, consecutive zeros are at least $\pi$ apart by Sturm comparison. For order zero use positivity through 2 and spacing at least $4\pi/\sqrt{17}>3$ thereafter.

The shared Lean checker passed seven axiom reports. The full Arb run passed 42,328 subdivisions for dimensions 2–633 and confirmed failure of this comparison at 634 and $t=0.0924177$. This does not refute the conjecture. Project checks passed. I did not reprove the external spectral theorems or assess priority.
