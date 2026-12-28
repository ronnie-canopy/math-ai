# Codex review of circular motion and graph currents for Lotfi Hermi

[Heat draft, pp. 53–55](../papers/heat-trace-bound.pdf#page=53) · [Claude's support bound](large-shakes.md) · [Checks](../python/check_rotating_force.py)

## Mathematical scope

1. The support and half-space lower bounds in Claude's (4) and (6) suggested looking for a matching trial density. For smooth strictly convex planar domains with everywhere positive curvature, (Circle) recovers perimeter, the Airy coefficient and the mean square root of curvature in normal angle. The shape comparison reverses between fixed area and fixed perimeter. It concerns each fixed pair as the path radius increases. It says nothing uniform over shapes degenerating with the radius.
2. The lower proof uses the static result direction by direction. The Airy lower bound supplies the nonnegative integrand for Fatou. On the upper side the time-dependent dilation must transport probability as well as the moving contact point. The velocity stays bounded at fixed angular speed. The spatial shear term is at most order q to the one-third power, below the square root term. The entropy derivative cancels over the period.
3. In (Disk) the conjugation removes the constant part of the drift at a chosen point. For fixed speed the extra rate over the frozen energy tends to the rim kinetic rate. For fixed path radius a larger than the disk radius R, the fast Airy term uses a−R, not a. The time-dependent ellipse trial estimate is not uniform in speed. The disk argument instead controls the drift error by separate tangential and normal second moments. The resulting example attains the order of the general tube remainder.
4. For the graph count each unoriented edge once, with signed outward current. The entropy derivative cancels because the probability vector is periodic. The current giving equality is the antisymmetric product of forward and adjoint eigenvectors times conductance. The electrical resistance interpretation is quadratic near zero current. The full cost is nonlinear.

## Literature

[Cornean, Krejčiřík, Pedersen, Raymond and Stockmeyer, Theorem 1.2, p. 3](https://arxiv.org/pdf/2012.09145#page=3) prove the static confined Stark expansion. Use h equal to the inverse square root of q, multiply by q and rotate the coordinate. [Bertini, Chetrite, Faggionato and Gabrielli, Theorem 3 and Eq. (3.20), p. 10](https://arxiv.org/pdf/1710.08001#page=10) give the periodic empirical current cost. For symmetric rates, the preferred current is c times the density difference. Its inverse hyperbolic sine term reduces to half the log density ratio and integrates out by continuity. The manuscript derives the eigenvalue formula directly. No priority claim for the variational principles or asymptotics.

## Evidence

Seven disk cases on two Fourier–Bessel truncations satisfied both drift bounds. Maximum change in the reported quantities was below 0.001. Five ellipse checks compared angle and arc-length integration. Three weighted cycles with 3, 5 and 8 vertices gave absolute discrepancies below 3e-13 between the period eigenvalue rate and integrated current cost. These are floating-point diagnostics. They do not establish the asymptotic remainders. The shared heat check passed and the new pages were inspected. Independent review of the moving density and disk estimates remains open.
