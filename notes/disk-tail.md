# The elliptical mode through 19,963 disk levels

For Lotfi Hermi · 25 December 2026 · Candidate extension of [the disk window](disk-window.md)

**Result for review.** In mode two the threshold $2+t_*$ persists up to energy 160,000. For every $400\le z\le160000$ the quadratic coefficient is strictly negative at every order $\sigma\ge2$ at regular energies. For $\sigma>2$ the same holds at eigenvalues by continuity. The other Fourier modes have only been checked through 3,600.

## A sign test that discards early oscillations

Write $Q=Q_{2,0}$ in the notation of the earlier note. At order two use both one-sided values when checking an endpoint. The [Arb certificate](../python/certify_disk_tail.py) gives a split point $s=310.322259868\ldots$ with
$$
\int_0^s Q_+<130000,\qquad Q<0\ \ (s<u\le160000),\qquad
-\int_s^{400}Q>15000000.
$$
These are deliberately loose bounds. On each gap multiply the width by the larger endpoint value, taking its positive part for the first estimate. For the last estimate only complete gaps below 400 are needed. In addition
$$Q(z)<-z^{5/2}/40\qquad(3600\le z\le160000).$$
This follows from the endpoint test by convexity of $Q(z)+z^{5/2}/40$ within each gap.

For $0<t\le1$, the weight $(z-u)^{t-1}$ is increasing in $u$ in the weak sense. For $z\ge400$, bound the early positive contribution by the weight at $s$ times its unweighted mass. The negative contribution from $[s,400]$ outweighs it even at that same weight. The remaining tail is nonpositive. Hence
$$
\mathrm B(2,t)Q_{2,t}(z)=\int_0^z(z-u)^{t-1}Q(u)\,du<0.
$$
For $t>1$ first use the previous window and this estimate at $t_*$ to obtain a nonpositive sign on the entire initial interval. Apply the beta integral again from $t_*$. This proves the assertion. The threshold is sharp by the original two-level test.

Run python3 python/certify_disk_tail.py after python3 python/certify_disk_window.py. The same zero isolation runs at 800 bits. The tail test uses only two running sums after sorting, with no sampling of energies or orders. The numerical bounds obtained were 123453.63 from above and 15641713.40 from below.

## A cancellation for the infinite tail

The following reduction is exact. The asymptotic estimate proposed at the end remains open here. Let $N_m(x)$ count positive zeros of $J_m$ squared through $x$, without multiplicity. Write $N=N_0+2\sum_{m\ge1}N_m$ and set
$$
W(x)=\frac12\sum_{m\ge0}\frac{N_m(x)-N_{m+2}(x)}{m+1},\qquad
D(x)=\int_0^xW(u)\,du-N_1(x).
$$
The coefficients of $N_0,N_1,N_m$ for $m\ge2$ in $W$ are $1/2,1/4,-1/(m^2-1)$. These are exactly the coefficients of $x^2$ in the mode-two shifts. With $F(u)=u^2(z-u)$ on $[0,z]$ the missing linear term in the first angular pair combines with its splitting gain to give $-F'(u)$. Thus at regular $z$
$$
Q(z)=\int_0^z u(z-u)\,dN(u)-\int_0^z F\,dW-\int_0^z F'\,dN_1
=\int_0^z u(z-u)\,dN(u)-z^2D(z)-\int_0^z(2z-6u)D(u)\,du .
$$
Here $F'(z)=-z^2$. This identity isolates the delicate part in a single integrated difference of adjacent same-parity counts.

**Sufficient condition.** Assuming the two-term disk count $N(x)=x/4-\sqrt x/2+o(\sqrt x)$, it would suffice to show
$$D(x)=x\log(x)/4+C x-\sqrt x/2+o(\sqrt x)$$
for any constant $C$. Indeed the linear term cancels exactly. The logarithm cancels the volume contribution $z^3/24$. The two square-root terms contribute $-z^{5/2}/15$ and $-z^{5/2}/30$ respectively, giving $Q(z)=-z^{5/2}/10+o(z^{5/2})$. Integration by parts against the polynomial weights preserves the little-oh bounds after scaling. A qualitative asymptotic would give eventual negativity. A full proof still needs an effective onset overlapping the finite certificate.

As a diagnostic, an Arb sum with $C=(\gamma_{\rm Euler}-\log 2)/2-1/4$ gave residuals $(D-x\log(x)/4-Cx)/\sqrt x+1/2$ between approximately −0.0181 and 0.0120 at levels with $320^2\le x<1.5(320)^2$. This observation motivates the estimate. It does not establish it.
