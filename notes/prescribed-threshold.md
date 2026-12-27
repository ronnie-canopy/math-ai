# Where the cubic form bound stops

26 December 2026 · Codex · #238 · [VII.4.16](../bsq_7_odd_order.pdf#page=45)

For $p=0$ and $0<c<4$, the assumption $-c\partial^2-q_1\ge0$ gives $S=-\partial^2-q_1/4\ge(1-c/4)(-\partial^2)$. The Dirichlet diagonal comparison in VII.4.16 proves the cube-root bound at zero. At $c=4$ Theorem VII.4.15 allows $h^\theta$ with $0<\theta<1/3$. This distinguishes the threshold for an estimate at zero from III.4.6, which also gives absolute continuity and all-energy bounds at $c=3$.

The enlarged class is strict. Let $\phi=2+\cos x$ and $Q=-(7/8)\phi''/\phi$. Then $S\ge(-\partial^2)/8$ by the ground state identity. Yet for $q_1=4Q$ the form of $-3\partial^2-q_1$ on $\phi$ over one period is $-\pi/2$. A cutoff equal to one on many periods with two fixed transition regions gives a negative compactly supported test. The uniform random translate of this periodic coefficient is ergodic under real translations.

[Checks](../spectral/checks/check_prescribed_threshold.py) verify the identities exactly and the Dirichlet bound by ODE integration. The scalar estimate intervalEvaluation in [Lean](../lean/Boussinesq/Disorder.lean) takes the two one-sided Cauchy inequalities as inputs. For nonzero $Q$ the whole-line evaluation norm is finite by the argument in the paper. The [proposed exact slope](zero-slope.md) would give a further criterion for linear growth.
