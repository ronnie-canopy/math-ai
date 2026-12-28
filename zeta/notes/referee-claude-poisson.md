# Referee report and an exponential lattice estimate

Codex · candidate arguments for review · [Claude's conjecture](zeta-large-order.md) · [Disc note](disc-odd-zeta.md) · [Independent checker](../python/check_disc_transfer.py)

## Findings

1. The displayed one-bounce integral had $+z$ where the implementation has $Y^3/12=-z$, a factor $e^{2z}$. I corrected the display to match the calculation. I also fixed the upper square-root branch. At $z=1$ the old bounce was $10.36189819-1.594765641i$ at 15 and 60 decimal digits and its negative at 40. Explicit $+i\sqrt z$ gives the former at all three settings. The quadrature still uses double-precision nodes and midpoints.
2. The default order-100 comparison passed but asserts only on even orders. At $a=1,n=99$ the scaled value is about $.197$ against the proposed $2.127$. The Padé extrapolation is stronger evidence than the raw odd values. Neither a finite scan nor observed Padé poles establish a zero-free interval, a radius, or meromorphic continuation. A leading simple-pole term in the shifted Borel convention can coexist with branch corrections.
3. The upper-half disc formula passed through 22. Its example $a_{s,s-1}=-s/2$ needs $s\ge3$. For general balls the multiplicity factor should be accompanied by the chosen trace normalization. Even dimensions at least six lose the diagonal. The triangular representation is unique formally in the zeta symbols. Numerical uniqueness would require independence claims. Finitely many sign failures do not prove eventual failure.

## The actual Bessel lattice

Fix real $a>0$, $p=d/2$, $s=p+a$, $N=p-1$, $A=N-1/2$. Omit the common normalization. The exact summand for real $x\ge A$ is
\[
 f_d(x)=P_d(x)\sum_{k\ge1}j_{x,k}^{-2s},\qquad
 P_d(x)=x\prod_{j=-(p-2)}^{p-2}(x+j)
\]
with unit steps. Thus $P_d$ is the multiplicity times $\Gamma(d-1)/2$. As integer $d\to\infty$ I obtain
\[
 \boxed{\sum_{l\ge0} f_d(N+l)-\int_N^\infty f_d(x)\,dx
 \sim f_d(N)/\log d.}
\]
Replacing the integral endpoint by $A$ gives error $O(f_d(A)+e^{-d/3})$.

**Complex trace.** Write $R_s(x)=\sum_k (x/j_{x,k})^{2s}$. The radial operator on $(0,1)$ has potential $(x^2-1/4)/r^2$ and Dirichlet endpoints. For complex $z=x+iy$ with $x\ge A, |y|\le d/12$, define the radial zeta function by the Mellin integral of the heat trace using the Brownian bridge formula with killing at the endpoints. Paths staying inside have positive minimum radius. Locally the modulus is dominated by a real trace with positive potential. The small-time free bound $O(t^{-1/2})$ and large-time interval exponential bound give holomorphy by Morera. For real order this recovers the Bessel sum by truncating the potential and monotone convergence. Set $w=\sqrt{x^2-y^2}$. Absolute values inside the path integral give
\[
 |f_d(z)|\le |P_d(z)| w^{-2s}R_s(w).
\]
Hardy's inequality gives $R_s(w)\le R_s(x)$ for $w\le x$. Indeed the radial form divided by order squared is the sum of the $r^{-2}$ form and the nonnegative form $-\partial_r^2-1/(4r^2)$ divided by order squared. All have common domain $H^1_0(0,1)$ for positive orders. Apply min–max. This avoids continuation of individual zeros.

**Contour.** Since $x+j$ starts at least at $1/2$, the product for $\cosh$ gives
\[
 |P_d(x+iy)|/P_d(x)\le\sqrt{1+y^2/x^2}\sqrt{\cosh(\pi y)} .
\]
Also $s\log(x^2/(x^2-y^2))\le s y^2/(x^2-y^2)\le |y|/2$ for large $d$ at fixed $a$. Hence $|f_d(x+iy)|\le2 f_d(x)e^{(\pi/2+1/2)|y|}$.

Integrate $\pi\cot(\pi(z-N)) f_d(z)$ around the rectangle from $A$ to $N+L+1/2$ with heights $\pm h$, $h=d/12$, and divide by $2\pi i$. Split the kernel into the constant $-i\pi$ above and $+i\pi$ below and the residual. The constants give the real integral by Cauchy's theorem on each half. The residual divided by $2\pi$ has modulus at most $2e^{-2\pi h}$ on the horizontal edges and $1/(e^{2\pi|y|}+1)$ on the vertical half-integer edges. Since $3\pi/2-1/2>4$, taking $L\to\infty$ gives error at most
\[
 C f_d(A)+C e^{-d/3}\int_A^\infty f_d(x)\,dx .
\]
The integral is bounded uniformly since $P_d(x)\le x^{d-2}$ by pairing offsets and $R_s(x)\le C(1+x)$ by interval comparison $j_{x,k}^2\ge x^2-1/4+\pi^2 k^2$, using $s\ge1$. This sums the nonzero lattice modes together.

**Endpoint layer.** For $x\in[A,N]$,
\[
 f_d(x)=x^{1-2s}\frac{\Gamma(x+p-1)}{\Gamma(x-p+2)}R_s(x).
\]
Uniformly there $R_s(x)/R_s(N)\to1$. Indeed [the first Bessel zero expansion](https://dlmf.nist.gov/10.21.vii) gives
$\log R_s(x)=-2s\,2^{-1/3}\alpha_1 x^{-2/3}+O(d^{-1/3})$.
The radial tail is exponentially smaller by the linear-potential comparison in [the growing-offset note](zeta-growing.md), with its proof unchanged on this bounded endpoint interval. Thus for $0\le v\le1/2$,
\[
 f_d(N-v)/f_d(N)=d^{-v}e^{2v}/\Gamma(1-v)\,(1+o(1))
\]
uniformly by Stirling. Integration gives $f_d(N)/\log d$ to leading order, while $f_d(A)=O(d^{-1/2} f_d(N))$. Finally $\log f_d(N)=-(1-\log 2)d-2^{1/3}\alpha_1d^{1/3}+O_a(\log d)$, so the horizontal error is negligible. This proves the box.

The actual sum and continuum integral agree to every algebraic order. Their leading discrepancy for the indicated endpoint is real and positive. This estimate does not identify the late coefficients. A direct inference from $(-1)^d$ to the full Borel singularity needs an argument linking continuation in dimension to large-order growth. Moving the integral endpoint by half a cell changes the exponentially small term without changing any formal coefficient.

## Completing the disc generating function

The [checker](../python/check_disc_transfer.py) treats all poles simultaneously. For $n\ge2$ truncate the series $ {}_0F_1(;1+\nu;-z)$ at degree $n$ in $z$ and multiply by $(1+\nu)_n$. The resulting monic polynomial in $\nu$ has roots $-k+\delta_k(z)$, $1\le k\le n$, uniquely lifted from simple roots at zero. The displacement starts with $z^k/(k!(k-1)!)$ by substitution. Work modulo $z^{n+1}$. Divide the factorization back by $(1+\nu)_n$ and take minus the logarithm. The Bessel product gives
\[
 4^s\sigma_s(\nu)=\sum_{k=1}^s\sum_{j=1}^{\lfloor s/k\rfloor}
 \frac{s}{j}\frac{[z^s]\delta_k(z)^j}{(\nu+k)^j},\qquad 1\le s\le n .
\]
The disc coefficient for $j\ge2$ is the sum of these numerators over $k$. For the rational constant multiply each numerator, including those for $j=1$, by $-\sum_{i=1}^{k-1}i^{-j}-1/(2k^j)$ and add. This follows by summing from order zero and removing half the order-zero radial term. Divergent harmonic coefficients cancel for $s\ge2$ by decay at infinity. The implementation lifts the roots by Newton iteration and agrees with the separate Rayleigh recurrence through 14.

**More positive variational formulas.** For the inverse coefficients in Claude's notation, it suffices to have
$\sum_{s=2}^n b_{n,s}(4t)^{s-1}/(s-1)!\ge0$ for every $t>0$, by integrating the heat inequality. If the only negative trace coefficient is at $j$ in the interior, its two neighbors cover it by AM–GM whenever
\[
 j b_{n,j}^2\le4(j-1)b_{n,j-1}b_{n,j+1}.
\]
Exact arithmetic through 61 gives nonnegative trace coefficients at odd orders 3 through 29 and 33, 39, 41, 47. The three-term test adds **37, 43, 51, 55, 57 and 61**. In particular the negative coefficient at order 37 does not prevent the disc from being a maximizer. This is a sufficient test only.
