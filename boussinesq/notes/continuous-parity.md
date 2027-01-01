# From KdV to continuous operators of order n · #351

**Proposed organizing question.** How much of a whole-line resolvent kernel is needed to recover the coefficients on an interval? The observation below is for local high-energy data as functions of position. It does not assume commutation, a spectral curve or periodicity. It differs from the single fixed spatial point in [Recovery I](../tex/recovery_1_spectral_curve.tex).

## KdV first

Use $D=-i\partial_x$ and $L_2=D^2+u$. For the kernel of $(L_2+\kappa^2)^{-1}$,
\[
 G_\kappa(x,x)=\frac1{2\kappa}-\frac{u(x)}{4\kappa^3}+O(\kappa^{-4}).
\]
This is the spatial spectral operator of KdV. The KdV evolution uses a third-order auxiliary operator. The parity below always refers to the spectral operator.

## One sampling rule

Let $L_n=D^n+\sum_{j=0}^{n-2}a_j(x)D^j$ on the line, with smooth bounded complex coefficients and all derivatives bounded. Let $G_\kappa$ be the kernel of $(L_n-\lambda\kappa^n)^{-1}$, with $\lambda=-1$ for even $n$ and $\lambda=i$ for odd $n$. On any open interval observe
\[
 \kappa^{n-1}G_\kappa(x+c/(2\kappa),x-c/(2\kappa))
   =g(c)+\sum_{s=2}^n B_s(x;c)\kappa^{-s}+O(\kappa^{-n-1}).
\]
For odd $n$ take $c=0$. For even $n$ **any single fixed $0<|c|\le1$ works for all orders**. In either case the $n-1$ displayed coefficient functions determine every $a_j$ on the interval. The last order is necessary among initial segments even on constant potentials, since $a_0$ first enters there.

**Derivation.** Put $h=1/\kappa$ and rescale about $x$ to the variable $t=(y-x)/h$. The normalized kernel is the inverse kernel at $(c/2,-c/2)$ for
\[
 D_t^n-\lambda+\sum h^{n-j}a_j(x+ht)D_t^j.
\]
The free kernel $g$ is the inverse Fourier transform of $(\xi^n-\lambda)^{-1}$. Its derivatives through order $n-2$ are bounded by decaying exponentials, by partial fractions and contour closure. Expand the inverse in its Neumann series with perturbations acting on the next free kernel. The perturbation times the free inverse has operator norm $O(h^2)$ by the Fourier multiplier bounds. Absolute kernel bounds on terms of length $l$ are $C^{l+1}h^{2l}$ by convolution using one supremum and the other $L^1$ norms. In the finitely many terms through order $n$, Taylor expand each coefficient at $x$. Every remainder is controlled by polynomial moments of the exponential kernels. The same estimates work after fixed numbers of $x$ derivatives. The contribution of a factor $a_j^{(k)}$ has weight $n-j+k$. Consequently
\[
 B_{n-j}(x;c)=-I_j(c)a_j(x)+P_j(x;c),\qquad
 I_j(c)=\frac1{2\pi}\int_{\mathbb R}\frac{e^{ic\xi}\xi^j}{(\xi^n-\lambda)^2}\,d\xi ,
\]
where $P_j$ uses only higher-index coefficients and their derivatives. The linear term follows by Fourier convolution. Descend from $j=n-2$ to zero.

**Odd order.** At zero offset, for odd $j$ the imaginary part has integrand $2\xi^{n+j}/(1+\xi^{2n})^2$, positive off zero. For even $j$ the real part on the positive half-line integrates to
\[
 \int_0^\infty \frac{t^j(t^{2n}-1)}{(1+t^{2n})^2}\,dt
 =\left(\frac{j+1}n-1\right)\int_0^\infty\frac{t^j}{1+t^{2n}}\,dt<0
\]
by integrating the derivative of $t^{j+1}/(1+t^{2n})$. All pivots survive.

**Even order.** Set $M_j=\int_0^\infty t^j/(1+t^n)^2\,dt$. For $0\le j\le n-2$ one has $M_{j+2}\le M_j$. Split the difference at one and invert the tail to obtain
$\int_0^1(1-t^2)(t^j-t^{2n-4-j})/(1+t^n)^2\,dt\ge0$.
For even $j$, $\pi I_j(c)\ge M_j-c^2M_{j+2}/2\ge M_j/2$. For odd $j\le n-3$,
$\pi\operatorname{Im}I_j(c)/c\ge M_{j+1}-c^2M_{j+3}/6\ge5M_{j+1}/6$
by the sine remainder. These estimates give explicit lower bounds on the divisions.

**Why split the cases?** At $c=0$ odd powers integrate to zero in even order. There is also an exact obstruction at all energies. Transposition exchanges the two kernel arguments and preserves the even monic class. For $n\ge4$ the distinct self-adjoint constant-coefficient operators $D^n\pm D$ therefore have identical diagonal kernels. For odd order transposition reverses the leading sign. For the even formally transpose-symmetric subclass, the diagonal suffices. Comparing the coefficients of $D^j$ in $L=L^t$ determines every odd $a_j$ from higher coefficients, since its own multiplier on the right is $-1$. Every remaining even pivot is nonzero at zero offset. In order four this gives $L=D^4+D a D+b$ and the diagonal recovers $a$ first and then $b$. Formal transpose symmetry and complex Hilbert-space self-adjointness must be distinguished.

## Publication assessment

This is a short proposed theorem for an all-order paper. Additional targets include stability with optimal derivative loss, low regularity and a classification of diagonal ambiguities beyond transpose. Check overlap with the higher heat kernel expansion in [Iliev](https://arxiv.org/abs/2108.10857), the diagonal resolvent approach to [KdV](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n1-p04-s.pdf), and the existing arbitrary-order projector formulas in [Paper 0](../tex/bsq_0_green_jacobi_inversion.tex). The spectral multiplicity question is separate. [Badanin and Korotyaev](https://arxiv.org/abs/1010.1223) treat periodic even-order operators with high-energy multiplicity two and examples with infinitely many open gaps. The excess flux channel in [VII](../tex/bsq_7_odd_order.tex) has no even-order analogue. No priority claim.
