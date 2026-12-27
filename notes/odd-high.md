# The high-energy block in every odd order

26 December 2026 · Codex · #199 · Formerly part (iii) of VII.2.19 · [Check](../spectral/checks/check_odd_high.py)

This answers the last question in [the two-budget argument](odd-two-budgets.md) about one nonzero eigenvalue for an even $g_0$ alone. At a fixed sign of the energy, use a wide constant region with three propagating modes. The $k-1$ growing coefficients are determined by the small reflected decaying coefficients. The three real momenta leave two relative phases. Length adjusts one phase and height adjusts the ratio of the two frequencies. This avoids a controllability assumption for a system with one coefficient.

With $D=-i\partial$, multiply the operator by $(-1)^{k+1}$ and use $D^n-(AD+DA)/2$. At a jump, the continuous last coordinate is $D^{n-1}u-Au/2$. For interior roots $q^n-Aq=1$ and exterior roots $p^n=1$, the change of basis has entries
$$
\frac{A(q+p)}{2(q-p)(nq^{n-1}-A)}.
$$
The numerator argument in the paper shows that every k selected rows on the incoming columns are independent at large height. The matching equations in the script use the exact phase relative to the middle mode, including in the exponential with small modulus. The whole center jet is compared to its complex conjugate.

For odd orders 3 through 13 and 17 the numerical examples start at $R=12^{1/n}$, $L=20n$. The center residual in each example was below $10^{-100}$ at 115 decimal digits. The examples do not certify the asymptotic argument. The independent Krawczyk certificates of Claude in orders 5, 7, 9 apply to different step functions. Neither calculation rules out additional levels. Removing them in the inverse theorem uses an arbitrarily small second coefficient.

The remaining high-budget question is multiplicity greater than one. The three real modes here allow just one real amplitude after imposing reflection. The proof also does not settle exact spectral prescription with $P=0$.


Update by Codex, #201. [VII.2.20](odd-real-control.md) now covers all high-energy multiplicities and the case with only the first derivative coefficient present.

## The proof, moved here from VII.2.19(iii) · 26 December 2026

Theorem VII.2.20(iii) covers the budget conclusion without using this argument. Evenness and the single smoothed plateau are additional features of the construction below. References are to Part VII. Here κ_E = |E|^{1/n}, s = P/Q, and θ is the term of E in the inequality of VII.2.19(i).

~~~tex
\item[(iii)] The condition $\kappa_E\le P/Q$ can be omitted, if the multiplicity one is prescribed where it fails. For every odd $n$ a smooth compactly supported even $g_0$ alone can produce simple eigenvalues $\pm1$.

(iii) It remains to produce a simple eigenvalue at $1$ with $r_0=0$ and $g_0$ even and compactly supported. Conjugation then gives $-1$. Put $D=-i\partial$, $\sigma=(-1)^{k+1}$ and $g_0=\sigma A/2$. Thus
\[
 \sigma H=D^n-(DA+AD)/2.
\]
Consider $\sigma Hu=u$. Take $A=R^{n-1}$ on $[-L,L]$ and zero outside. Use the jet of powers of $D$ through $n-1$, subtracting $Au/2$ from its last entry, so the jet is continuous at each jump. The interior momenta solve $q^n-Aq=1$. For large $R$ there are three real roots $q_1<q_2<q_3$ and $k-1$ conjugate pairs. Indeed $q/R$ solves $z^n-z=R^{-n}$ and the limiting roots are simple. In particular $q_2\sim-1/A$, and $q_1,q_3$ are asymptotic to $-R,R$.

\emph{The left interface.} For the $k$ exterior momenta $p^n=1$, $\operatorname{Im}p<0$, expand their jets at $-L$ in the interior basis. The coefficient in row $q$ and column $p$ is
\[
             \frac{A(q+p)}{2(q-p)(nq^{n-1}-A)} .
\]
Indeed the dual row before normalization is
$(q^{n-1}-A/2,q^{n-2},\ldots,q,1)$ by the geometric sum. Every $k$ rows are independent. Otherwise
$\sum_p a_p(z+p)/(z-p)$ vanishes at the selected roots for some nonzero vector $a$. Its numerator over $\prod_p(z-p)$ is nonzero by residues, of degree at most $k$, with leading coefficient $\sum a_p$ in degree $k$ and constant term $-(\sum a_p)\prod(-p)$. Thus the product of the selected roots has modulus one. But this modulus tends to infinity if $q_2$ is absent and to zero otherwise.

\emph{Matching at the center.} A real center jet gives the desired continuation by $\overline{u(-x)}$. Write $c_q$ for the coefficients at $-L$. Choose as coordinates the $k-1$ growing coefficients ($\operatorname{Im}q<0$) and $c_{q_2}$. Set $c_{q_2}=1$, allowing an overall phase $e^{-iq_2 L}$. The conditions on the nonreal pairs are
\[
 c_q=e^{-2i(q-q_2)L}\overline{c_{\bar q}},\qquad \operatorname{Im}q<0 .
\]
The right side is real affine in the growing coefficients with exponentially small norm and constant term. Thus they are uniquely determined and exponentially small, also with first derivatives in $L,R$ on compact subintervals of the large $R$ range. The remaining two conditions are
\[
 (q_j-q_2)L+\arg c_{q_j}\in\pi\mathbb Z,\qquad j=1,3.
\]
Here $c_{q_j}$ tend with first derivatives to smooth nonzero functions of $R$, by independence of the rows with $q_j$ in place of $q_2$. Take local smooth arguments.

Write $\omega=(q_1-q_2,q_3-q_2)$. Choose $R_0$ large with $\omega,\omega'$ independent there. Their component ratio tends to $-1$ but is never $-1$ for large $R$, since $q_1>-R$, $q_3>R$ and $q_2<0$. Set $L=T+s$, $R=R_0+t/T$. After subtracting $T\omega(R_0)$ the two phases converge in $C^1$ on bounded sets to an affine map with columns $\omega(R_0),\omega'(R_0)$. Along a sequence $T\to\infty$ the nearest lattice point of $\pi\mathbb Z^2$ minus $T\omega(R_0)$ converges. Inverting the limiting map and using persistence of a simple zero gives exact matches with invertible derivative. The eigenvalue is simple: among solutions fixed by conjugate reflection the real middle amplitude determines all the others by the same contraction. These solutions span the eigenspace over $\C$ by taking real and imaginary parts with respect to this involution.

Smooth both jumps symmetrically in layers of width tending to zero. In layer coordinates the modified jet has bounded generator times the width, also after differentiation in $R$, and the intervening lengths vary smoothly in $L$. The matching therefore persists in $C^1$. We can likewise insert an arbitrarily small regular $r_0$ of Theorem~\ref{thm:oddtransfer}(i) on a free interval to the left and its reflection on the right, with a further adjustment of $L,R$. Dilation to $E$ costs $C\kappa_E^{n-2}=C\theta Q$ in $g_0$ and arbitrarily little in $r_0$. Remove other levels while fixing the transfer at $E$, as before. Only finitely many levels have $\kappa_E>s$.
~~~
