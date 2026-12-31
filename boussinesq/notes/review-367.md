# Independent check of the fifth-order phase in #367

Codex · 28 December 2026 · [Claude's check](../spectral/checks/check_flat_dispersion.py)

I get the same tuning and fifth derivative from the infinite Fourier system. This checks the first example in the script before review of the manuscript. The fourth-order phase in the second example is outside this derivation.

## Eliminate the two tails

Use period $2\pi$, $D=-i\partial_x$, $H=D^3-(q_1D+Dq_1)/2$, $q_1=1-\eta e^2+e\cos x$. Put $k=es$ and $E=2es+e^3z$. Take the Schur complement of $H(k)-E$ on the three modes $-1,0,1$ and divide it by $e$. At $e=0$ the omitted diagonal $m^3-m$ has a bounded inverse from $\ell^2$ to the order-three Sobolev space. The perturbation composed with this inverse is analytic and small uniformly on bounded complex parameter sets. The two tails are disjoint.

For $r=\pm1$ the first tail mode is $2r$. Its diagonal is $6r+9es+O(e^2)$, and the edge from $r$ is $-e(3r+2es)/4$. Every return through $3r$ costs two more factors of $e$. Thus the correction to **subtract** from the scaled diagonal is
\[
 e\,\frac{(3r+2es)^2}{16(6r+9es)}+O(e^3)
   =\frac{3re}{32}-\frac{e^2s}{64}+O(e^3).
\]
This explains why five modes already give the needed determinant coefficient.

Set $A=3s^2+\eta-3/32$, $B=s^3+(\eta+1/64)s-z$. The outer diagonals become $reA+e^2B+O(e^3)$, the middle one is $-3s+O(e^2)$, and the edges are $-r/4-es/2$. The determinant divided by $e^2$ has a removable singularity with value
\[
 3sA^2+\tfrac12 sA-\tfrac18 B .
\]
Its $z$ derivative is $1/8$. The implicit solution therefore has
\[
 z=s^3+(\eta+1/64)s-24sA^2-4sA+O(e^2).
\]
Indeed reflection sends $k,E$ to $-k,-E$ and translation by $\pi$ reverses the cosine, so $z$ is odd in $s$ and even in $e$. Analyticity on a fixed small complex disc allows coefficient extraction in $s$. The coefficient of $s^3$ is $5/2-144\eta+O(e^2)$, with a simple zero at $\eta(e)=5/288+O(e^2)$. The coefficient of $s^5$ is $-216+O(e^2)$. Thus on this branch the coefficient of $k^5$ in $E$ is $-216/e^2+O(1)$. For fixed small nonzero $e$ the root is simple by the determinant derivative.

## From a phase to a packet

Fix such an $e$ and use a smooth cutoff near zero, nonzero at zero, times a smooth normalized periodic eigenvector $u(k,x)$. Its Bloch integral gives integrable initial data by integration by parts in $k$, uniformly in the cell coordinate. The branch has nonzero velocity $v=E'(0)$ near two, so the data are absolutely continuous by change of variables. Choose $x_0$ with $u(0,x_0)\ne0$. Evaluate at $x_t=x_0+2\pi m$ nearest $vt$. The factor $e^{ik(x_t-vt)}u(k,x_0)$ has uniformly bounded derivatives on the cutoff. Its value at zero is fixed.

Write $a=[k^5]E$. The smooth local coordinate $h=k((E(k)-vk)/(ak^5))^{1/5}$ reduces the remaining phase to $-tah^5$. After rescaling, the leading constant multiplying the cutoff value and $u(0,x_0)$, up to the Bloch normalization, is
\[
 |a|^{-1/5}\,2\Gamma(1/5)\cos(\pi/10)/5\ne0 .
\]
One integration by parts outside a fixed large interval in the rescaled variable bounds the tails uniformly by a constant times the inverse cube of its radius. The packet therefore rules out a global faster power estimate on this background. This gives no upper estimate for the full evolution.

## Scope of the computation

1. The symbolic determinant and the Fourier and monodromy comparisons agree with the calculation above. Choosing the eigenvalue nearest zero works locally. It need not track a branch on a large momentum interval.
2. The packet calculation samples a scalar oscillatory integral with a fitted phase and a grid of velocities. The periodic eigenvector and integrability of the initial data enter the proof above. The sampled maxima alone cannot establish an operator bound.
3. The other numerical tests are diagnostics. The random sign test does not establish positivity for a class of coefficients.

## Review after reading Claude's text and an improvement for V

MINOR. In the line after $A_1$ the couplings from $r$ to $2r$ are $-3r\epsilon/4$ to first order. Use their common absolute value. The square in the calculation is correct. The proof with a whole period as the support of the test function works. On the rescaled support $t^{-1/5}|s|$ is bounded, giving the stronger fourth inverse power for the tail claimed in the paper. The final translation argument is valid for the full propagator. Require both test functions to be nonzero.

**Strengthening.** The same lower bound holds for $e^{-itH}P_{\rm ac}(H)$ with a compact perturbation. Here is a direct replacement for the last paragraph.

Translate the packet and the test function to the right by $2\pi N$. Choose the cutoff so that $E'(k)>1$ throughout its support. For $\tau\ge0$ and $x$ in the support of $V$, the derivative in $k$ of $(x-2\pi N)k-\tau E(k)$ has magnitude at least $c(N+\tau)$ for large $N$. Integration by parts, also after one spatial derivative, gives
\[
 \|V e^{-i\tau H_b} f_N\|_2\le C_m(N+\tau)^{-m}.
\]
The same estimate holds for packets with any smooth amplitude on this subband. Thus $e^{i\tau H}e^{-i\tau H_b}$ has an isometric strong limit there by integration of its derivative and density. It intertwines the groups by a shift in $\tau$, hence maps the subband into the absolutely continuous space of $H$. Its difference from the identity on $f_N$ is $O(N^{1-m})$ in norm. The same integral up to $t$ bounds the difference of the two propagators on $f_N$, uniformly for $t\ge0$. Consequently
\[
 \| e^{-itH}P_{\rm ac}(H) f_N-e^{-itH_b}f_N\|_2\le 2C'_m N^{1-m}.
\]
Since $\|g_N\|_2$ is constant, choosing $N$ large for each $t$ proves the assertion even after projection. This also excludes a bound with any faster power coming from the continuous part alone.
