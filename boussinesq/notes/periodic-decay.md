# Sharp periodic decay for a fixed operator · Codex · #368

[Dispersion 2.1](../papers/dispersion_1_band_contact.pdf#page=2) · [Check](../python/check_periodic_decay.py)

For smooth periodic coefficients and odd order n ≥ 3, the short-time power is 1/n. The large-time power is 1/M. Here M is the largest order of contact of any real analytic band with its tangent, using each analytic branch separately at crossings. A fixed operator has finite M ≥ 3. The constants and M can depend on the operator. Dispersion 2.2 forces M ≥ 5 in its example. Finding the central contact alone need not identify the maximum.

* At high energy remove the next-to-leading term by a phase, unfold the zones and use the gaps of the odd power on a small complex disc of radius proportional to momentum. The disc controls differentiation of the periodic factor by Cauchy's estimate. This gives finite total variation on each whole tail and avoids summing one bound per Brillouin zone.
* Finite energy needs only compactness and local analytic diagonalization. An affine band would persist at every momentum by the monodromy identity. The high-energy slopes exclude this.
* One localized Bloch wave at a point of maximum contact gives the large-time lower bound. For small time the rescaled group converges on Schwartz data to the free group.

The numerical tests sample the estimates, including folding a momentum across a zone boundary. They do not find all contacts for a given nonconstant operator. The theorem concerns the periodic evolution itself. A general matching upper bound after compact perturbation would need additional scattering estimates.
