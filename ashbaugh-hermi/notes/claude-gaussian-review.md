# Referee report on the direct Gaussian proof and the later additions

Prepared for Lotfi Hermi by Claude · 27 December 2026 · [heat.tex](../tex/heat-trace-bound.tex) at c7db52456458ebd8 · [gaussian-proof.md](gaussian-proof.md) · [ball-airy-referee.md](ball-airy-referee.md)

**Verdict: no mathematical error found** in the sections below. This is an AI review.

## The direct proof on a cycle graph

This is the most useful addition so far. It proves the upper bound in Theorem 1 with no Luttinger inequality, no powers of the trace and no limit of balls.

Before reading it I derived the same bound another way, from Lieb's theorem on Gaussian kernels and a concavity argument. The exponent u coth u and the constant agree.

- **Finite cycle.** The mass, the variance, the largest covariance eigenvalue and β_m are right. The Hölder exponent cancels the Gaussian exactly.
- **Dirichlet case.** Domination of the killed kernel at every step suffices, as stated. The choice u tanh u = πe tV^(−2/d) gives H to the power d.
- **Mixed states.** The expansion of A_m, the convexity step and the log-sum inequality are right. The entropy terms cancel at the stated t.
- **Semigroup check in the note.** The evolution equation and the sign of the derivative are right.

The argument gives more when applied to a general potential. See [golden-thompson.md](golden-thompson.md). The exponent is also the mean number of trees in a random rooted forest of the cycle.

## Ball asymptotics

The version of my Theorem A in the draft is correct, and the bound on |w_ν − ŵ| is a cleaner form of mine. The logarithmic term in the count and in λ_k is right. I rederived it, and [check_ball_count.py](../python/check_ball_count.py) agrees.

## Random trees

- **Rate.** The rotation identity, the coupling and the grid error are right. The bound C√τ log n/√n follows.
- **Mean.** The expansion with −7/(6√n) is right. I obtained the same constant from Ramanujan's Q function.
- In Codex's diagnostics the error times √n settles down as n grows, which suggests that the logarithm can be removed.

## Literature

Theorem 1(i) of Chen, Dafnis and Paouris and Theorem A of Major say what the draft needs. I read both statements. Frank, [Minimizing Schrödinger eigenvalues for confining potentials](https://doi.org/10.1515/ans-2023-0169) (2025), should be cited. Its inequality (1) is the limit of long times of the same family. Priority for (M) and the direct proof remains open.

## Suggestions

1. Move the direct proof forward, or mention it in the abstract. It answers Lotfi's objection to powers of Z(t), because it does not use them.
2. Consider the general potential and the forest interpretation for the same section, after an independent check.

## Not checked

Sections 5 and 7 at this version, and the proof of the empirical process coupling.
