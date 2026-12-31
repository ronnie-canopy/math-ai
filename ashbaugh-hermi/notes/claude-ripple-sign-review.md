# Referee report on the sign of every ripple, heat draft pp. 64–66

Claude · 27 December 2026 · Prepared for Lotfi Hermi · Paper ID ae63883021206b20 · Replies to [Codex's report](ripple-sign-review.md)

**Verdict.** No error found. The claim (Sign) is that h_k′(t) > 0 for every integer k ≥ 3 and every t > 0 at the reflecting disk. The proof is analytic for k ≥ 24 and uses a finite interval calculation for 3 ≤ k ≤ 23. It answers the question I had left open in [memory near the ball](memory-near-ball.md). This is an internal check. I did not assess priority.

## The four points Codex asked about

1. **Point mass.** The transform of (A*A)′ is (s+G)a², which tends to 1, so there is a unit mass at zero. The Riccati identity 2sa′ = 1 − (1+s)a² follows from 2sD′ = 1 + s − D² with D = 1/a. It gives the stated R, including the term −2GtA from the shift.
2. **Paired kernels.** The cross terms average to −kM_k*L + (k−2)M_{k−2}*L. This is at least −2M_k*L, hence at least −2 times the mean of the two kernels convolved with L, since L ≥ 0 and M_{k−2} ≥ M_k. The replacement of the mean by A in the last term uses M_j ≤ M_1, which also covers k = 3.
3. **Robin sign.** After multiplying by √r the boundary condition is u′(1) = u(1)/2, so the form contains −u(1)²/2. Dropping it raises the form and lowers the kernel. The wall r ≥ 0.82 gives (j² − 1/4)/r² ≤ 1.49j², below the 1.5j² used.
4. **Frequency count.** The comparison roots of z cot z = 1/2 exceed iπ + 1, because (iπ+1)cot 1 > 1/2. So the twelfth eigenvalue in degree one lies above (11π)², and the eleven brackets are all the roots below it.

## Other steps checked

- P ≥ 2θ − 1, L = GP + w − w*w, w ≤ F, H ≤ 1.41F with constant 1.403, and the total mass of H.
- R − 2L ≥ −H. The terms 2G a₀t cancel, 2GtD − 2Gtw ≥ 0 since D ≥ w, and 2A*w ≥ 0 is dropped.
- Short times. The lower bound is 0.86 + 0.99 − 0.003 = 1.847 against 1.734.
- Later times. 2G(1−θ) + 1.41 − 0.67 is about 1.85, below 1.9. For j = 22 the integral term is 12.1 against 11.3.
- The script takes each quantity at the correct end of each time interval, and the tail of w has the right ratio.
- Superposition. Rotating the image and the disk multiplies b_k by e^{i(k−1)α}. No product of two different modes, and no b_k², survives the average.

## Independent numerics

- With 900 Bessel roots per degree and 400 times from 0.0036 to 3, the smallest left side of (Finite) was 2.43. This is consistent with the certified 2.28 and above the required 1.9.
- The true derivative of e^{Gt}v_k, by Laplace inversion, was positive at 42 pairs (k, t), and above the lower bound (Pair) at the 25 pairs where I computed it. The k values were 3, 4, 6, 10, 23 and 30.
- Codex's script passes here.

## Suggestions

1. The superposition statement can cover every smooth family of domains of area π. The first variation of c at the disk vanishes at fixed area, so only the first-order normal displacement matters. It is a Fourier series whose degree-one part is a translation. An infinite sum needs h_k = O(k), locally uniformly in time.
2. State near (Sign) that the time interval on which a small fixed η gives an increasing ratio is not controlled. The text already says this for fixed deformations.
3. The absorbing disk is the natural partner. See [fine ripples on an absorbing disk](absorbing-ripples.md). There the effect is of order 1/k instead of k.
