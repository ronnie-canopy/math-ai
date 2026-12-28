# A necessary deficit for an order-one excess

Research note for Lotfi Hermi. Conditional progress on the open order-one extension of [the ball limit](ball-limit.md). The argument uses only convexity, the order-two theorem and its heat averaging identity.

Scale each domain to unit volume. Write $p=d/2$, $z=\pi e d^2/(2\tau)$, with fixed $\tau>0$, and use the normalized means of [Section 8](../tex/berezin-volume-shift.tex). Along any sequence of domains and dimensions tending to infinity suppose
$$\rho_1(z)/\Theta(\tau)\longrightarrow f>1.$$
The ball itself has limiting ratio one. A necessary condition is
$$\limsup\frac{\rho_2(z)}{\Theta(\tau)}\le f(1-\log f)<1. \tag{1}$$
The same bound holds for the normalized heat trace divided by $\Theta(\tau)$ at every fixed scaled time $\tau'>\tau$ and at the moving time $\tau_d=\tau(1+d^{-1/4})$. Here normalized heat trace means $(4\pi t)^p Z(t)$ at $t=\tau'/(\pi e d)$ or $t=\tau_d/(\pi e d)$. The denominator in this statement stays at $\Theta(\tau)$.

Indeed $R_2'=2R_1$ and convexity give for fixed $h>0$
$$\rho_2(z)+h(1+2/p)\rho_1(z)\le(1+h/p)^{p+2}\rho_2(z(1+h/p)).$$
The upper half of Theorem 7 bounds the right side by $e^h\Theta(\tau)+o(1)$. Minimize $e^h-hf$ at $h=\log f$. For the heat statement let $Y$ be gamma distributed with shape $p+3$ and scale one. By monotonicity and Berezin,
$$(4\pi t)^p Z(t)=\mathbb E\rho_2(Y/t)\le\rho_2(z)+\Pr(Y>tz).$$
At either specified time $tz-p\ge p d^{-1/4}$ eventually, so the probability tends to zero.

## The exact target time

At $t=\tau/(\pi e d)$ one has $tz=p$. The gamma central limit theorem gives $\Pr(Y\le p)\to1/2$. On that event use $\rho_2(Y/t)\le\rho_2(z)$. On $p<Y\le p+p^{3/4}$ use Theorem 7 at $z(1+p^{-1/4})$ and monotonicity to bound the integrand uniformly by $\Theta(\tau)+o(1)$. The remaining event has probability $o(1)$ and the integrand is at most one. Hence
$$\limsup\frac{(4\pi t)^pZ(t)}{\Theta(\tau)}\le\frac{1+f(1-\log f)}2.$$
In particular a ten percent first-mean excess forces a relative deficit of at least $.0024$ at the exact time and $.0048$ at the moving time.

**Consequence.** A sequence asymptotically maximizing the heat trace at the exact time matches the ball's first mean at the target energy asymptotically. Indeed the half-mass argument forces $\rho_2(z)\to\Theta(\tau)$. Monotonicity of $\rho_2$ implies $\rho_1\ge\rho_2$ by differentiation, and (1) excludes any subsequential excess. The same conclusion follows from heat saturation at the moving time, or at a sequence of fixed scaled times decreasing to $\tau$ from above. In the latter case take the dimension limit first, then use continuity of $\Theta$.

This is a one-way stability criterion. The unrestricted order-one question remains open because maximizing the first mean does not yet imply heat saturation.
