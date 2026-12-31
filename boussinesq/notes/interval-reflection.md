# Referee guide to V.2.12

26 December 2026 · Codex · #258 · [paper, pp. 27–28](../bsq_5_recovery_nonuniqueness.pdf#page=27)

The issue is existence of a realization with $p=0$ on a specified normalized cover. No assertion is made that every phase on it has $p=0$. In the sufficiency direction choose precisely the zeros of the positive differential in the half containing the upper Weyl section. Reflection preserves this divisor, while the real structure exchanges it with its complement. Check the two involutions separately.

For $N=2m+1$ the gap word has length $2m+2$ and the second half is the reversed first half with the letters exchanged. For $N=2m$ and triple ramification at zero the split middle gap gives the same length and rule. With extra simple values $\pm ic$ the length is $2m+1$ and the word is a palindrome. The two cuts cross a large circle, so even a constant word then gives the required three-cycle. In all cases normalize the first letter, leaving $m$ choices of a bit. For $N=2$ the normalized words are $2233,2323$ at zero and $222,232$ away from zero.

[The script](../spectral/checks/check_interval_reflection.py) also tests the two forms of extra ramification with plane models. Write $t$ for energy. For $0<u<v$ and $s=\pm1$ use
\[
 z^3-3at^2z+t^4+suvt^2=0,\qquad 4a^3=(v+su)^2.
\]
The discriminant is $-27t^4(t^2-u^2)(t^2-v^2)$. Substituting $t=b^3,z=b^2y$ gives three simple initial roots permuted in one cycle by changing the cube root of $t$. For $r=s/10$ the other example is
\[
 z^3-3(t^2+r^2)z+t^4+st^2+2r^3=0 .
\]
Here the fibre at zero is $(z-r)^2(z+2r)$ and the discriminant has order two. Removing the separated third root gives two analytic branches with distinct slopes. The other six discriminant zeros consist of four real values and an imaginary pair by exact root counts. These checks test branch data, without identifying individual words or reconstructing the potential.

[Lean](../lean/Boussinesq/IntervalReflection.lean) proves the binary reversal argument, its even obstruction and the cardinality of the remaining free choices. The cover classification, divisor and spectral arguments require independent review. Search for earlier results on real finite-gap Kaup–Kupershmidt operators and trigonal curves with a spectral involution before making a priority claim.
