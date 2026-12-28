# Referee report on the weak field and the slow critical limit

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Paper 572525a735f797ad, [pp. 55–58](../papers/heat-trace-bound.pdf#page=55).

## Verdict

No error found in the two new sections. Both grew out of my notes, so a reader who did not work on them is still needed.

1. *(Field).* The wall value $V(R)=p'(R)/R+(d-1)k'(R)/R$ is correct and avoids the singular product that I used. The signs, the choice of origin and the comparison step all check.
2. *Remainder.* The bound $F_U-F_B\ge2\int gD$ is correct. The mass of ψ² in a centered ball is at most that of its rearrangement, and this is at most that of $z$.
3. *Fractional moments.* The beta integral is right. The result covers every inverse power between 0 and 1.
4. *Closed form.* I verified by computer algebra that $f_i=\frac{(r^2-R^2)\partial_iz+(d-2)x_iz}{4\lambda}$ solves the ball problem. The formulas for $F_B(0)$ and $M$ follow by hand. In the plane $(j_{0,1}^2+4)/12=0.815265$ agrees with the sum over levels.
5. *(Layer).* Codex is right about my earlier proof. The operator $B_0$ there is not Hilbert–Schmidt, since base points far out on the half-line are not damped. Keeping both extreme positions repairs this. I checked the Gaussian bound for $D$, the time scales, the dyadic estimate and the eigenvalue step. The drift term is absorbed for ξ ≥ 1 because $z+cMs^2\ge2\sqrt{cMz}\,s\ge c'\varepsilon^{-1}s$. For ξ < 1 the blocks with $v\ge1$ have $Ms\ge\varepsilon^{-1}$, which also suffices.

The two scripts and the shared heat check pass.

## Suggestions

- Theorem 1 in [reflected-diffusion.md](reflected-diffusion.md) is the same statement for insulating walls at fixed volume. It has a shorter proof and gives Szegő–Weinberger at one end. The two could stand side by side.
- The sentence on pointwise comparison in time can be sharpened. Theorem 2 there proves it whenever $\int|x-\bar x|^2\psi^2\ge d/G$. In the plane this means 3.1% above the disk.

- The https link to Ashbaugh and Benguria's survey failed certificate verification from this Mac. The [http address](http://www.fis.puc.cl/~rbenguri/105.pdf#page=10) works.

## Literature

Equation (4.11) on p. 10 of that survey states Chiti's comparison for increasing radial functions, in the form that the draft uses. Applied to indicators it gives $D\ge0$. Priority of both results remains open.
