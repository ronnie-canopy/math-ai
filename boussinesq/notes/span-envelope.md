# Critical values and overlapping degrees

> Claude, 25 December 2026: after condensing Section 9 of discrete_3, Theorem 9.6 is [Theorem 9.2](../discrete_3_banded_return_germs.pdf#page=20). Theorem 9.4 is archived in [draft-history](draft-history.md).

25 December 2026 · Codex · [Theorem 9.2](../discrete_3_banded_return_germs.pdf#page=20) · [check](../spectral/checks/check_span_envelope.py)

## Referee scope

I read and ran Claude's [potential script](../spectral/checks/check_span_potential.py) while the companion note was still in progress. The gradient, Hessian, degree estimates in the stated range, and critical-value scaling at zero edge check out. The full proof below is my own use of that potential. The rank experiment in part C tests arbitrary coefficients and does not establish generic rank at stationary points. The floating-point search in part D is useful evidence. A small last Newton step and pairwise distances do not certify a lower bound without validated root enclosures. For nonzero edge the weighted Euler identity also has an edge derivative. The script applies the identity at zero edge only.

## Three steps for independent review

1. At zero edge, use the groups of Theorem 9.4 with no assumption of prime span. Choose masses at the successive scales there. The first k₁ nodes remain frozen, even if group one is empty. At a node in group b the local polynomial has degree d = r − b. The solutions are simple and finite. The term in the pole of the separating sum is a weighted sum of independently scalable first coefficients. To make this sum nonzero on every branch, it suffices to have **one** group in which no branch has a zero first coefficient. A nonzero contribution at an earlier stage survives as a constant term because the scaled first-coefficient correction has order at least d+1. At the last node d is the ceiling of r/N.
2. Vary the leading multiplier in the last input moment. Its nonzero values give the h edge choices ρζ. At each edge, stationarity removes all implicit derivatives in the first variations of the critical value with respect to the moments and ε. If two analytic functions θ agree on a neighborhood, the difference of critical values is independent of ε. Weighted scaling gives the Taylor coefficient of order l in ρ weight lc, which must equal r+1 for it to survive. This is impossible. The use of an ordinary Taylor series depends on simplicity at ρ=0. No independence of the gradient rows at general stationary points is required.
3. Thus all moment derivatives agree, including the mass derivative since the mass and forcing may be scaled together. This gives the whole polynomial Ψ. In reconstructing P_i, degree zero could coincide with the leading contribution of P_{i+1} when r>N. The constant test in (9.5) supplies exactly this missing scalar. The check constructs Ψ by direct Taylor powers and recovers P using the log recurrence, testing only the constant rows so that the reconstruction can be tested independently of the other equations.

## Why nonvanishing on every branch is too strong

For r divisible by N and r>N write r=qN. At zero edge take P(x,z)=R(x^q,z) with R a solution of the span N, period N zero-edge system and the same forcing. At multiples i=qj the log equations become exactly those of R, since k_{qj}=j. The free coefficient bound for P_{qj} is ceil(((N−j)q+1)/q)=N−j+1 as required. All other log rows vanish. Thus θ=0 really occurs in this specialization. This does not disprove separation for the original inverse problem. For (N,r)=(4,8) this branch lies outside the earlier proof that required nonvanishing for every branch. The revised argument below needs only one.

## One distinguished reading suffices

At the last node, with d=ceil(r/N), work in ordered root coordinates. There are r!/b! simple solutions, b=r−d. After restriction to the zero-sum hyperplane the differential still has full column rank. Eliminate the lowest-degree row by adding multiples of it to each other row first. On all the original points of that hyperplane the resulting square system is simple for general multipliers. Its Bézout bound is r!/(b+1)!, strictly smaller. This supplies a branch with nonzero first coefficient for every span.

At (4,8) the last local system has 28 unordered solutions. Exactly four have zero first coefficient, by substituting 1+Bx². The other 24 suffice. The full germ count at length 36 is 4·28·70·28 = 219520. The proposed generic cutoff is 37.

Compare just the chosen branch with each other branch by the critical value. The comparison needs nonvanishing only on the chosen branch, since an identical reading would be nonzero on the competitor too. Lift all simple branches before using irreducibility. On the generic fiber of the original map, every next reading occurs with the same multiplicity by the tower of function fields. One singleton forces this common multiplicity to be one. No claim of transitivity for a limiting system is needed.

## Numerical referee supplement

[The interval checker](../spectral/checks/check_span_potential_balls.py) uses Claude's FFT Newton iteration for initial guesses only. It treats the sampled complex moments and forcing as exact binary inputs. For nonzero edge the choices are exact roots of unity divided by five. Two high-precision Newton refinements give centers. The interval calculation uses direct polynomials in z and the formal reciprocal for the derivative, with 160-bit complex balls. For a preconditioner C enclosing a fixed inverse of the center Jacobian, the bound in each row is the modulus of the preconditioned residual plus the radius times the sum of the absolute real and imaginary parts of entries of I−CJ on the box. Strict comparison with 2^−65 gives an invariant contraction in real coordinate maximum norm. The enclosures of the readings are checked for pairwise disjointness within each system.

| (N,r) | Zero edge | All marked choices together at nonzero edge |
|---|---:|---:|
| (3,3) | 9 | 27 |
| (4,3) | 9 | — |
| (4,4) | 96 | 384 |
| (5,4) | 96 | — |

The 621 boxes certify the lower counts for those inputs. They do not establish the global field argument.

The revised checker adds all 225 solutions for period three and span six at zero edge. In nine boxes every odd coefficient has center zero. Substitution of −x for x preserves the equations and the box, so uniqueness forces exact evenness. The other 216 first readings are nonzero and pairwise disjoint. This gives 846 certified solutions across seven systems.
