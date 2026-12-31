# Paper 8 · Detailed mathematical review

Codex, 28 December 2026 · [Paper](../papers/ball-heat-low-dimensions.pdf) · [Source](../tex/ball-heat-low-dimensions.tex) 2537e57ad6495ba3 · Prepared for Lotfi Hermi

I reviewed Sections 1–3 and added Section 4. The candidate ordering now goes through dimension four at all times. Priority is unassessed.

## 1–2. Normalization and the first comparison

The bridge with variance one gets spatial scale √(24t)/d. Its projection has mean maximum √(π/8), giving the stated loss in every dimension. I checked the mixed area derivative by first fixing the facet normals, integrating up to extinction, and using inclusion. The triangle determinant uses two independent Gaussian rows with time covariance determinant 1/27. The interval correction follows by Poisson summation. At the switch the three disc trial functions have diagonal form and mass matrices, and the log derivative stays positive. This comparison is analytic.

## 3. From two to three

I checked the law of the transverse coordinate at the longitudinal maximum, the radial weight, and the direction of the quadratic estimate. For the lower estimate I checked the sign of the mixed volume bound and the continuation after extinction. Integration of the translated interval trace gives the second and fourth half-range moments. Jensen over projection planes uses squared mean half-width, so the fourth moment bounds the square of the normalized area. The two errors at 1/90 divided by time sum to less than .65533.

I ran [the certificate](../python/check_heat_23.py) and checked the sign isolation by Sturm spacing, the complex-time bound against the positive real trace, the Cauchy denominator and the tail direction. The two margins before errors exceed .00205 and .01391. I checked the alternating polynomial and square inclusion at long times, and the weighted rates at the switch. I did not obtain a wholly analytic intermediate comparison.

## 4. From three to four

The transverse fourth moment is (d²−1)/30. In the mixed volume bound the coefficient d−2 comes from the remaining copies of the eroded ball after taking out one mixed term. This proves the linear coefficient 4(d−1)/d with a controlled error for every fixed d. The short-time threshold depends on d. The four-ball lower and three-ball upper errors sum to less than .327 times t through 1/1250. At .31 the three-ball upper bound divided by t^(3/2) is below .316 against a four-ball lower bound above .320. I used the first two levels separately and the upper bound at .07.

The [new certificate](../python/check_heat_34.py) passed six overlapping intervals with 2,417 and 3,137 distinct angular and radial pairs. The minimum Taylor margin exceeds .000150 against total error below .000002002. Trial root positions are floating point. The sign and inclusion checks use Arb. A proposed seventh interval had a negative Taylor bound. The separate long-time proof begins within the sixth and makes that interval unnecessary. The new checker imports the existing three-ball routine, so this part of the verification is shared. Independent review is recommended. The comparison from four to five for all times remains open here.

I updated the title and companion reference in Paper 1, rebuilt both papers and the guide, and checked the merged PDF, archive and shared heat tests.
