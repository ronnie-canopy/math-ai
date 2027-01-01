# Sharpness of the cubic moment bounds · #366 · 28 December 2026

[IV.5.4–6](../papers/bsq_4_scattering_embedded.pdf#page=40) · [Claude’s construction](moment-sharpness.md) · [Reports](claude-366.md)

**IV.5.4.** Nonnegative first-order coefficient, zero scalar coefficient. Rescale a compact example of IV.2.8 with an eigenvalue at one. Cut off its eigenfunction deep in the free exponential tails, so the error is exponentially small in the cutoff distance. Place copies at increasing distances on increasingly long scales. A further nonnegative change on the left removes all eigenvalues without changing the packets. The argument uses the variation of one complex coordinate of the left decaying line and the absence of singular continuous spectrum from IV.3.1.

This defeats both dispersive bounds and the wave operator bounds above exponent two, even with any one prescribed weight growing more slowly than distance. With a geometric sequence of scales all moments of order less than one are finite simultaneously and no positive power gives a uniform decay rate. The latter conclusion concerns this second choice of scales.

**IV.5.5.** Claude uses a different test. For any compact starting pair the first transfer coordinate has a fixed limiting phase at low frequency, after a positive rescaling when necessary. Each distant copy contributes its own transmission. After rescaling, the gap matrices tend to the projection on the growing line. Multiplying first at fixed copy count and then taking the limit yields powers of a nonlinear phase. No uniform multiplier bound survives. The proof works for the scalar coefficient alone with weights growing more slowly than distance squared.

**IV.5.6.** A countable intersection combines the two obstructions. For each time and smooth packet the strict violation of a proposed estimate is open in the coefficient topology. A distant block produces it densely. Removal of eigenvalues and failure of the wave operator bounds are also residual on the same nonnegative cone with a free left tail. This gives a single example with all the failures, with purely absolutely continuous spectrum.

**Checks.** [Packet test](../python/check_delayed_packets.py) compares two transfer derivatives with numerical propagation at three momenta. The largest discrepancy was below 6e−9. The decay defect uses exact free tails. [Transmission test](../python/check_moment_sharpness.py) uses a finite number of copies and packets. These tests address ingredients only. They do not construct a numerically certified infinite coefficient or prove genericity.
