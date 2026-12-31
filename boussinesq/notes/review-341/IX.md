# IX · A single even coefficient · #341

[Theorem 5.7(ii–iii)](../../bsq_9_point_spectra.tex#L1215). Proposed answer to the even half of the question immediately following the theorem. For **every odd $n\ge9$ and every even $2\le j\le n-3$**, one can realize a nonzero eigenvalue with just $c_j$ smooth and compactly supported. Thus (ii) applies. This removes the order-nine even cases from the Krawczyk argument. Orders five and seven and the highest odd index are outside this proof.

## Two sources

Put $D=-i\partial$, $j=2m$. Multiplying the operator by a sign and absorbing another sign in the real control gives $D^n+D^m v D^m$ at energy 1. Put
\[
 K(s)=\frac1{2\pi}\operatorname{pv}\int_{\mathbb R}\frac{p^j e^{i(p-1)s}}{p^n-1}\,dp .
\]
It is continuous, $K(-s)=\overline{K(s)}$. We need only $\Im K(L)=0$ for some $L>0$. Indeed take the free forced solution
\[
 (D^n-1)u=D^m(\delta_0-e^{iL}\delta_L).
\]
The numerator $p^m(1-e^{i(1-p)L})$ cancels the real pole. Both tails decay exponentially and are nonzero by the residues at nonreal roots. The two values of $D^mu$, after removing the factors $1,-e^{iL}$ respectively, are $K(0)-K(-L)$ and $K(0)-K(L)$. If their common real value is nonzero, two equal real delta strengths equal to minus its reciprocal give the desired jumps.

**Even a zero common value is harmless.** In the free jet coordinates let $T$ propagate by $L$, let $\ell$ read $D^m u$, and let $b$ be the jump of a unit source. By the canonical system (926–930) $b$ is proportional to the flux dual of $\ell$, $\ell b=0$, and a delta control acts by $y\mapsto y-v b\ell y$. Equivalently integrate the scalar equation across the source, which jumps only derivative $n-1-m$. Write $y$ for the left exterior jet. It is null. Vary it on the null cone so that
\[
 \ell y=\epsilon,\qquad \ell T(y+b)=-e^{iL}\epsilon
\]
for small nonzero real $\epsilon$. This is possible by the real implicit function theorem. The two complex forms are independent and their flux duals $b,T^{-1}b$ do not span $y$. Indeed in free exponential coordinates $b$ has all entries nonzero (the residues of $p^m/(p^n-1)$), and on the right-decaying coordinates where $y$ vanishes the factors $e^{-ipL}$ have at least two distinct moduli since $n$ is odd and $n\ge9$. Thus the null constraint adds one independent real equation. The two fixed jumps are now achieved with finite strengths $-1/\epsilon$. The resulting right exterior jet is null by flux preservation and tends to the original nonzero right jet.

**Realization.** Each finite jump is approximated in transfer by smooth narrow real pulses of the same area, by rescaling the canonical system to unit length. In the zero-value case first choose $\epsilon$ and only then choose the pulse widths. At either exterior end, every nearby null line lies in a nearby maximal null plane, by completing a Witt basis continuously. The free-interval submersion proved in the “Blocks” paragraph of (ii) realizes any such small motion of the decaying plane, on either side by reversing the transfer. Choose the left plane through the chosen incoming line, then the right plane through its actual transported line. These are independent compactly supported corrections in the same coefficient. This gives an exact eigenfunction. Only the local free-interval calculation of (ii) is used, which does not require a seed.

## A sign change uniform in the order

With $h=2\pi/n$, $a=j+1$ (or $j+1-n$), residues in the upper half-plane give for $x>0$
\[
 2\pi\Im K(x)=h\left(\tfrac12+\sum_{l=1}^{(n-1)/2} f(lh)\right),\quad
 f(t)=e^{-x\sin t}\cos(at+x(\cos t-1)).
\]
The half residue gives a positive limit as $x\to\infty$. We show a negative value.

### Middle indices

Take $a=j+1\ge5$, $b=n-a\ge6$, $t=\pi/n$, $x=3\pi/4$. Split the original imaginary integral at zero and change variable on the negative half. Its two integrands on $p>0$ are
\[
 \frac{p^{a-1}\sin((p-1)x)}{p^n-1},\qquad
 -\frac{p^{a-1}\cos((p-1)x)}{1+p^n}.
\]
Bound the first by replacing sine by its argument (the denominator changes sign at one), the second by $-1+x^2(p-1)^2/2$ times the weight. Divide by $M=t\csc(at)$. The result is at most
\[
 xu-1+\tfrac12 x^2 V,\quad
 u=\frac{\sin t}{\sin((a+1)t)},\quad
 V=1-2\frac{\sin(at)}{\sin((a+1)t)}+\frac{\sin(at)}{\sin((a+2)t)}.
\]
The moments follow from integrating $p^{a-1}/(1+p^n)$ and the principal value with $p^n-1$, giving $t\csc(at)$ and $-t\cot(at)$ respectively. For example integrate on a sector of angle $2\pi/n$, indenting the boundary poles by semicircles in the second case.

Write $c=\cos t$, $l=\sin t\cot((a+1)t)$. Then $V=2(u^2-(1-c))/(c+l)$. Here $l\ge-1/5$ since $b-1\ge5$ and $\cot y\le1/y$ on $(0,\pi)$. Also $c>.959$, $u\le\sin t/\sin(5t)<.285$. For $s=\sin^2t\le .0794$,
\[
 u^2-(1-c)\le (5-20s+16s^2)^{-2}-s/2<.042 .
\]
The right side before the last inequality is convex by differentiation, so check the endpoints. Thus $V<.111$ and the asserted upper bound is negative.

### Three boundary indices

Use $(a,x)=(3,2.55),(-2,1.95),(-4,2.10)$ respectively for $j=2,n-3,n-5$. For $n\ge23$ use Euler–Maclaurin with a half step at the right endpoint. The endpoint weights are half at zero and zero at $\pi$. The correction of order two is
$-h^2 f'(\pi)/24-h^2 f'(0)/12\le h^2 x/8$ since $f'(0)=-x$ and $f'(\pi)=(-1)^a(x\cos(2x)+(a-x)\sin(2x))\ge-x$ in these three cases. The absolute sum of the fourth-order endpoint term and remainder is at most $h^4(600+2200\pi)/720$. Indeed for the complex exponential the first derivative of the exponent is bounded by 6.1 and higher ones by 2.55. The product rule gives bounds 300 and 2200 for the third and fourth derivatives. Use $|B_4|\le1/30$ on the unit interval. The total upper error is below .083.

The three integrals are respectively in $(-.117,-.115),(-.094,-.092),(-.102,-.101)$. To verify by hand sum
\[
 \Re e^{-ix}\sum_{m=0}^{18}\frac{(ix)^m}{m!}I_{a+m},
 \quad I_0=\pi,\quad I_b=i(1-(-1)^b)/b\quad(b\ne0).
\]
Expand $e^{ix e^{it}}$ along a radial segment, giving error at most $\pi x^{19}/19!$. For the remaining orders the following entries give the finite sum including the factor $h$, within .001. For $n=9$ only use $x=2.40,1.98,2.18$ respectively.

| $a$ | 9 | 11 | 13 | 15 | 17 | 19 | 21 |
|---|---|---|---|---|---|---|---|
| 3 | −.019 | −.051 | −.073 | −.086 | −.093 | −.098 | −.102 |
| −2 | −.009 | −.037 | −.053 | −.063 | −.070 | −.074 | −.078 |
| −4 | −.035 | −.064 | −.078 | −.085 | −.089 | −.092 | −.094 |

For an elementary check use $3.14159265358<\pi<3.14159265360$, reduce final cosine arguments modulo $2\pi$ to absolute value at most 3.15, and use degree 18 Taylor polynomials throughout. Each elementary truncation costs less than $3.15^{19}/19!<3\cdot10^{-8}$, leaving ample margin even after composition. This completes the sign change.

[Check](../../spectral/checks/check_even_seed.py). The check verifies the signs, including the three boundary integrals, and samples all even indices through 201. It does not verify the geometric smoothing step. The analytic argument reduces the remaining finite calculations to elementary sums. No uniqueness of pulse parameters or optimal cost is claimed. The old script still certifies particular square wells, a different assertion. Independent review should begin with the jump when both values vanish and the plane submersion. Priority unassessed.

The independent jet-transfer test uses the two actual jump matrices separated by the exponential of the free companion matrix. At orders 9, 11, 17 and 25 the largest smallest singular value of the matching matrix over the tested even indices was below $1.3\cdot10^{-11}$. This checks signs and matching for ideal pulses.
