# III · Reducing the optimal gradient constant to a single oscillation

[Theorem 3.9](../bsq_3_ergodic_density_of_states.tex#L1711) · [Previous analytic bound](review-343.md) · [Exact certificate](../spectral/checks/check_gradient_variation.py)

## 1. A local variational criterion

Write $q=q_1$. Let $C_*$ be the largest $C$ for which
\[
 J\ge3m_*\operatorname{Var}q+C\mathbb E q_x^2
\]
under the hypotheses of 3.9(i). For real $a$ put $v=a'$, $X=a''$, $s=a^2$. For a constant $A\ge0$ put
\[
 \alpha=\tfrac14-C/3,\qquad
 L_C(a,v,X;A)=\alpha X^2+(3+4\alpha)s v^2+
 (1-2\alpha)v^3+(s-A)^2(s+2A).
\]
Then $C\le C_*$ if and only if $\int L_C\,dx\ge0$ on every smooth periodic $a$ for every $A\ge0$. Neither zero mean nor an eigenfunction condition is required. It even suffices to check $A=1$.

**Proof.** With the stationary Weyl logarithmic derivative at $m<m_*$ in 3.9 and $A=\mathbb E s$, the exact identity is
\[
 J-3m\operatorname{Var}q-C\mathbb E q_x^2=27\mathbb E L_C .
\]
Expand the squares in [#343](review-343.md) using $\mathbb E(Xav)=-\mathbb E v^3/2$. The same identity holds for any smooth periodic $a$ and $q=-3(v+s)$ at $m=0$, directly by integration by parts. Here and below use uniform random translation as the ergodic model. The factorization $-3\partial^2-q=3(\partial-a)^*(\partial-a)$ gives $m_*\ge0$. Thus the claimed population inequality implies the periodic test at $A=\langle s\rangle$. This minimizes the integrated potential over $A\ge0$ since its derivative is $6A(A-\langle s\rangle)$ per unit length.

Conversely any negative stationary expectation at fixed $m,A$ gives arbitrarily long sample segments with integral at most length times that negative expectation by stationarity and averaging. Join the endpoints over one extra unit by a cubic matching values and first derivatives. This costs a bounded amount since $a,a'$ are uniformly bounded at the fixed $m$. Periodic mollification preserves strict negativity by $H^2$ convergence. Thus the periodic test implies the stationary one, and then take $m\uparrow m_*$. For $A>0$ write $a(x)=\sqrt A\,b(\sqrt A\,x)$, which scales $L_C$ by $A^3$. The test at $A=0$ follows by continuity. Shifting $q$ downward by a constant gains three times that constant times the variance in $J$, so imposing $m_*>0$ gives exactly the same optimum.

## 2. Only one rise and one fall are needed

For $A=1$ the following is an equivalent test. Choose any $l<h$ and two positive speeds $w_+,w_-$ on $(l,h)$ vanishing continuously at the ends. Use piecewise smooth speeds locally absolutely continuous in the interior, with $\int(1/w_\pm+w_\pm(w_\pm')^2)<\infty$. Require
\[
 \sum_{\sigma=\pm1}\int_l^h\!
 \left[\alpha w_\sigma(w_\sigma')^2+(3+4\alpha)z^2 w_\sigma
 +\sigma(1-2\alpha)w_\sigma^2+
 \frac{(z^2-1)^2(z^2+2)}{w_\sigma}\right]dz\ \ge0 .
\]
The two speeds may be chosen independently on the same amplitude interval. Their infima for fixed endpoints add. Equivalently use $y_\sigma=w_\sigma^{3/2}$ to turn the first term into $4\alpha (y_\sigma')^2/9$.

**Proof.** Traverse the interval in each direction with $a'=\sigma w_\sigma(a)$. Time is finite, $a''=w_\sigma w_\sigma'$ and the joined trajectory is periodic $H^2$ because the slopes agree at the endpoints and the squared derivative of the slope is integrable. The displayed test is its action by change of variables. Smooth approximation proves necessity.

For sufficiency suppose there is a strictly negative periodic action. Approximate by a trigonometric polynomial with simple critical points, preserving the sign. To obtain simplicity, perturb by small multiples of sine and cosine of the fundamental frequency. The two equations for a multiple critical point determine both parameters as smooth functions of position, and their image has area zero. Draw the closed curve $(a,a')$. At a repeated point split the time circle into its two arcs and close each separately. Each piece remains periodic $H^2$ by the matching jets. The action at the **fixed** $A=1$ is additive, so keep a negative piece. This terminates since each new loop has strictly fewer monotone arcs. Indeed each nonconstant loop must rise and fall, and a cut inside two arcs with the same nonzero velocity joins those portions to a single monotone arc. A cut at zero velocity splits at existing endpoints. After cuts there can be isolated zeros of velocity without a sign change. To avoid this issue from the start, also choose distinct critical values in the original approximation. Once critical points are simple, tiny trigonometric perturbations separate the values by evaluation at finitely many distinct points, and the new cuts are all at nonzero velocity.

The remaining simple closed curve crosses any regular vertical line at most once in the upper half-plane. All such crossings have the same orientation since $a'>0$, whereas crossings of an oriented simple closed curve along the vertical line must alternate between entering and leaving. Likewise in the lower half-plane. Two rises with overlapping ranges are therefore impossible. Two consecutive rises necessarily overlap for some pair of rises if there is more than one, as seen by taking the rise ending at the smallest local maximum and the next rise. Hence the loop has one rise and one fall, yielding the displayed speed test.

This reduction is analytic and independent of the finite certificate. It does not prove existence of an optimizing smooth periodic profile. Periods in a minimizing sequence can escape to infinity.

## 3. Exact bounds

The [certificate and periodic coefficients](../spectral/checks/check_gradient_variation.py) give
\[
 \boxed{0.4052\le C_*<0.405379088}.
\]
The lower endpoint is computer-assisted. The shorter hand proof [#343](review-343.md) remains available independently. In 3.9(iii) the new derivative coefficient is $0.4052/9$. This calculation does not settle optimality for the smaller isodensity class.

**Lower certificate.** Fix $C=1013/2500$, $A=1$, $t=|v|$, $\sigma=\operatorname{sgn}v$, $D=s+A+t/4$, $x=(s-A)/D$, $y=t/(4D)$. Use the primitive $\Phi=aH_\sigma$ where
\[
 H_\sigma=w_0(s-3A)A+D^2\sum_{2\le i+j\le10}w^\sigma_{ij}x^iy^j .
\]
The integers in CERTIFICATE are divided by $10^8$. Read $w_0$, then the shared $j=0$ terms in increasing $i$, then the negative and positive tables in that order, increasing $j$ first as outer index and $i$ within each row. The primitive is continuous at $v=0$ and locally Lipschitz. Its derivative integrates to zero on periodic paths. On the zero set of $v$ one has $X=0$ almost everywhere, so either branch suffices.

Adding $\Phi'$ gives $\alpha X^2+\sigma a H_t X+B$ with
\[
 B=(3+4\alpha)s t^2+(1-2\alpha)\sigma t^3+(s-A)^2(s+2A)
       +\sigma t(H+2sH_s).
\]
Thus check $4\alpha B-sH_t^2\ge0$. It is homogeneous of degree three in $(s,A,t)$. On the section $D=1$ a term $D^2 x^iy^j$ contributes $(2-i-j)x^iy^j+i x^{i-1}y^j$ to $H_s$ and $((2-i-j)x^iy^j+j x^iy^{j-1})/4$ to $H_t$. These are partial derivatives **before** restriction. Set $x=\pm r u$, $y=r(1-u)$ for $0\le r,u\le1$. Then $s=(1-y+x)/2$, $A=(1-y-x)/2$, $t=4y$. Divide by $r^2$ exactly. The four resulting polynomials are nonnegative on the unit square.

Here are reproduction details for that last finite assertion. Clear denominators by a positive multiplier. In each variable of degree $m$ send the power coefficients $p_j$ to $\sum_{j\le i}\binom ij j!(m-j)!p_j$. This is $m!$ times the Bernstein coefficient by the binomial theorem. Accept a box when all entries are nonnegative. Otherwise transpose and bisect the first variable by repeated adjacent sums, taking the two outside diagonals in the usual midpoint subdivision order. Multiply the entries at step $k$ by $2^{m-k}$, giving a common positive factor. This is just the binomial expansion on the two halves. In sign order $(-,-),(-,+),(+,-),(+,+)$ the verifier accepts respectively 77, 114, 231, 199 boxes with maximum depths 17, 10, 17, 18. This uses only integer and rational operations. The optimizer that suggested the coefficients is unnecessary for verification.

**Upper certificate.** Use the periodic profile in the last section of #343 with the array SINES and denominator $10^8$ in place of 1000. It has mean zero, so the positive periodic primitive exponential gives bottom zero. Exact convolution gives the ratio
\[
 \frac{20824781279094986043462116554623184721612687764232133}
 {51371128670188010489407620533376709040000000000000000}.
\]
The finite Fourier ansatz is only a test. The one-oscillation theorem makes no assertion about convergence of Fourier optimization to a smooth extremizer.
