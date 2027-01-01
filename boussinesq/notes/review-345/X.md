# X · A logarithmic bound on integrated return probabilities

[Proposition 4.2](../../tex/bsq_10_removing_singular_spectrum.tex#L469) · [Previous density estimate](../review-341/X.md)

Fix a compact interval $J$ away from $F$ and a compact spatial interval $B$. Denote the random parameter by $\omega$. For $L^2$ functions $f,g$ supported on $B$ with $L^1$ norms at most one, and any Borel multiplier $b$ supported on $J$ with $|b|\le1$, put
\[
 U(t)=\langle f,e^{-itH_\omega} b(H_\omega)g\rangle .
\]
Finite complex spatial measures of total variation at most one, including point probes, are allowed after projection to $J$. There is a common measurable majorant $Z_T(\omega)$ for
\[
 \sup_s\int_s^{s+T}|U(t)|^2dt,\qquad T\ge2,
 \qquad \mathbb E Z_T\le C_{B,J}\log(eT).
\]
In particular almost surely, simultaneously for all the above probes, multipliers and time origins, the integral is
\[
 o_\omega\!\left(\log T\,(\log\log T)^{1+\epsilon}\right)
 \quad\text{for every }\epsilon>0 .
\]
Divide by $T$ for the averaged return probability. This strengthens the subcritical Hausdorff–Young time estimate. No pointwise rate follows.

**A common random envelope.** Enlarge $J$ slightly to $I$ off $F$. From the matching tail in 4.2,
\[
 W(E,\omega)=1+\liminf_{l\to\infty}\|S(E+i/l)^{-1}\|,\qquad
 \mathbb P\{W>u\}\le C_I u^{-2}\quad (u\ge2).
\]
Indeed eventual exceedance of the smaller level suffices. The constant in the resolvent estimate can be made independent of the parameters on $B$: the proof of [the lead resolvent lemma](../../tex/lead_1_unequal_channels.tex#L143) uses only finite-interval transfers and inverses, uniformly bounded by the summable coefficient norms and Gronwall. By 4.2 the measures on $I$ are absolutely continuous. Taking Poisson limits in that estimate bounds each diagonal density by $C W$ almost everywhere. The same holds for the total variation density of a mixed measure by positivity of the two-by-two spectral matrix. These are measure inequalities. The energy null sets can depend on the probes. Equivalently, to avoid simultaneous differentiation, use a countable dense set of probes then approximate in the projected norm. The uniform graph estimate bounds the projected norm by $C\|f\|_1$ by duality and bounds the total variation of each mixed measure by a common constant. Compactly supported measures follow by mollification and equicontinuity on the projected unit ball.

**Truncation.** Write $U$ as the Fourier transform of a density $w$ on $J$, with $\|w\|_1\le C$, $|w|\le CW$. On $W\le T$ use Plancherel on the full time axis. The remaining part has sup norm at most $C\min(1,\int_J W\mathbf1_{W>T})$. Squaring and using $\min(1,a)^2\le a$ gives the measurable majorant
\[
 Z_T=C'\left(\int_J W^2\mathbf1_{W\le T}\,dE
   +T\int_J W\mathbf1_{W>T}\,dE\right).
\]
The tail gives expectations $O(\log T)$ and $O(1)$ respectively. This proof also applies to any common weak-square envelope on parameter times energy with a uniform mass bound.

For the almost sure claim the [logarithmically weighted integrability](../review-341/X.md) applies to $W$ itself, and also to $W^2/(\log(e+W)(\log\log(e^e+W))^{1+\epsilon})$ by integrating the same tail. Divide $Z_T$ by the claimed rate and use dominated convergence. On $W>T$ use the eventual decrease of $\log(e+u)(\log\log(e^e+u))^{1+\epsilon}/u$. A countable exhaustion handles all compact intervals and positive exponents. None of this assumes a strong $L^2$ density or a uniform bound on the boundary matching inverse.
