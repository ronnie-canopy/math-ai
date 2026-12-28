# The large-order limit for Lotfi Hermi

[Theorem 6 in the Riesz draft](../papers/berezin-volume-shift.pdf) · [Prior version](../archive/riesz-3013d9620166d302.tex) · [Checker](../python/check_order.py)

The candidate theorem identifies the limit of γ times the gap between the optimal heat and Riesz shifts. The maximum runs over normalized heat traces and their local limits through two derivatives. An equality case at a single time need not imply equality in an interval. Accordingly the proof does not assume convergence to a ball for near-maximizers.

## Independent review requested

1. The change of energy z = d c_d + γ/t leaves a fixed compact time interval to consider. The lower cutoff uses the shifted high-energy result of Theorem 5. The upper cutoff uses the strict spectral gap above d c_d.
2. The normalized first correction is p t U′ − t² U″/2. The term in U cancels exactly. At contacts the first derivative vanishes. For a contact in the closure take a different approximating domain for each γ.
3. In dimension one, Dirichlet cuts reduce every order to the unit interval. Poisson summation excludes times below 0.1. Above this time the Gibbs variance gives strict log concavity. Please check the numerical margins in these elementary arguments and the final completion of the square.

## Independent numerical routes

Run python3 python/check_order.py with mpmath and python-flint. The mpmath trial sums evaluate just one energy per order. The second calculation uses 160-bit Arb balls. For F = log(√(4πt) Z), the derivative of t F′ − F is t F″, strictly negative above 0.1. Bracketing the zero then evaluating over the bracket gives

- 0.21022248763976 < t_* < 0.21022248763978
- 7.54969920960 < c₁ < 7.54969920961
- 1.00740116931 < −t_* U″(t_*)/2 < 1.00740116933

These enclosures use the analytic localization and uniqueness argument. The proof of positivity in the paper is independent of the code. The next question is strict curvature at a maximizing ball time in higher dimensions. Even then, identifying the full coefficient with the ball alone would need additional work. Priority has not been established.
