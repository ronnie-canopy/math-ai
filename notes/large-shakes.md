# Large shakes and the taut string

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Candidate results pending independent review. Priority open.

[What does it cost to shake a trap?](moving-traps.md) treats small shakes and compares convex domains with oscillators. This note treats shakes that are large or fast compared with the domain. The answer is geometric. The cost is governed by the tightest string that stays inside the moving domain.

## Setting

Let $U\subset\mathbb R^d$ be a bounded open set and $b$ a periodic path of period $t$. Let $Z_b$ be the weight of closed Brownian loops of duration $t$, with generator Δ, that stay in $U+b(s)$ at every time $s$. Let $Z=Z_0$, $\mathcal C(b)=\log(Z/Z_b)$ and $A(b)=\frac14\int_0^t|b'|^2ds$. We know $0\le\mathcal C\le A$. Let $c(b)$ be the cost per period over a long time.

## 1. The string bound

For a convex $U$ let
$$E(b)=\min\Bigl\{\tfrac14\int_0^t|h'|^2ds:\ h\text{ periodic},\ h(s)\in\overline U+b(s)\text{ for all }s\Bigr\}.$$
This is the energy of a taut string pulled through the moving domain. Let $h_*$ be a minimizer.

**Theorem 1.** For every convex $U$, every $t$ and every $b$,
$$\mathcal C(b)\ \ge\ E(b)+\mathcal C(b-h_*)\ \ge\ E(b).\tag{1}$$

*Proof.* Sample the loop at $n$ equal times. The weight is $e^{-q(x)}$ on a convex set $K$ of vectors $x$, where $q$ is the discrete kinetic energy. Let $h$ minimize $q$ on $K$ and write $q(x,y)$ for the bilinear form. The minimum property on a convex set gives $q(h,x-h)\ge0$ for all $x\in K$. So
$$q(x)=q(h)+2q(h,x-h)+q(x-h)\ge q(h)+q(x-h).$$
Integrate over $K$. The result is at most $e^{-q(h)}$ times the weight of $K-h$. Those are sampled loops in $U+b-h$. Now let $n\to\infty$. The discrete minimizers are bounded in $H^1$, so they converge uniformly along a subsequence to a minimizer and the energies converge. The boundary of a convex set does not matter in the limit. $\square$

The same proof works when the shape changes with time. If all $U_s$ are convex and vary continuously, combine it with the trace Hölder inequality.

**Theorem 2.** The weight of loops with $X_s\in U_s$ satisfies
$$Z_{\rm mov}\ \le\ e^{-E}\,\exp\Bigl(\frac1t\int_0^t\log Z_{U_s}(t)\,ds\Bigr),\tag{2}$$
where $E$ is the string energy for the moving sets $U_s$.

## 2. The fast limit

**Theorem 3.** Let $U_s=\tilde U(\nu s)$ with $\tilde U$ of period $2\pi$, convex and continuously varying, with an inner ball of fixed radius. Let $\mu(\nu)$ be the decay rate of the heat flow in the moving domain. Then
$$\lim_{\nu\to\infty}\frac{\mu(\nu)}{\nu^2}=\mathcal E:=\min\Bigl\{\frac1{4}\cdot\frac1{2\pi}\int_0^{2\pi}|h'|^2:\ h(s)\in\overline{\tilde U(s)}\Bigr\},\tag{3}$$
and $\mu(\nu)\ge\langle\lambda_1(U_s)\rangle+\nu^2\mathcal E$ for every ν. The limit is zero exactly when one point lies in all the closed sets. If one point lies in the interior of all of them, uniformly, then μ is bounded.

*Proof.* The lower bound is (2) over long times. For the upper bound mix the string with a smooth path of centers of inner balls, with small weight ε on the centers. The new path has a tube of radius δ > 0 around it inside the moving domain, and its energy tends to $\mathcal E$ as $\epsilon\to0$. Follow this path. Jensen's inequality, as in the free action bound, gives $\mu\le\nu^2(\mathcal E+o(1))+j^2/\delta^2$, where $j^2$ is the first eigenvalue of the unit ball. Let $\nu\to\infty$ and then $\epsilon\to0$. If a point is uniformly interior, use the constant path. $\square$

**A question of Allwright.** [Allwright](https://arxiv.org/abs/2210.11516) studies the principal eigenvalue μ for populations in a moving habitat. For the interval $(A,A+L_0)$ with $A=A_0\sin(\omega t)$ and diffusion constant one, μ stays bounded as $\omega\to\infty$ if $A_0<L_0/2$ and grows like $\omega^2$ if $A_0>4L_0/\pi$. The range $L_0/2\le A_0\le4L_0/\pi$ is left open there. By (3) the change happens exactly at $A_0=L_0/2$.

- For $A_0>L_0/2$ the rate is $\omega^2\mathcal E$ with $\mathcal E>0$. The string has slope $A_0\cos s$ cut off at a level $m$, where the part cut from each hump has area $L_0$:
$$\sqrt{A_0^2-m^2}-m\arccos\frac m{A_0}=\frac{L_0}2 .$$
- For $A_0=L_0/2$ the rate is $o(\omega^2)$.

For a habitat of variable length the condition for boundedness is that all the closed intervals share a point, up to the borderline case. In that model a population survives when its growth rate exceeds μ. So (2) says that the growth rate must pay for the average of the static eigenvalues and also for the energy of the string.

## 3. Large motions see the convex hull

Let $h_U(q)=\sup_{y\in U}q\cdot y$ be the support function. For any bounded open $U$, convex or not,
$$\mathcal C(b)\ \ge\ A(b)-\tfrac12\int_0^th_U(b''(s))\,ds .\tag{4}$$
If $U$ is connected and $b=a\beta$ with β smooth, then
$$\lim_{a\to\infty}\frac{A(b)-\mathcal C(b)}a=\tfrac12\int_0^th_U(\beta'')\,ds .\tag{5}$$

*Proof.* In the frame of the walls $A-\mathcal C=\log\mathbb E\exp(\frac12\int b''\cdot Y)$ for static loops $Y$ in $U$. Bound the exponent by its supremum. For (5) use Laplace's method. Static loops in a connected open set come close to every continuous loop in it, and such loops can follow the maximizers of $\beta''(s)\cdot y$ up to a small set of times. $\square$

Small shakes see the eigenvalue gap. Large shakes see only the convex hull.

**The perimeter.** Carry a planar connected domain around a circle of radius $a$ at angular speed ν. Cauchy's formula for the perimeter turns (5) into
$$A-\mathcal C\ \sim\ \frac{a\,\nu^2t}{4\pi}\,\operatorname{Per}(\operatorname{conv}U)\qquad(a\to\infty).$$
So at fixed area a disk is the most expensive shape to carry around a large circle, by the isoperimetric inequality.

This is false for small circles. A square costs more than a disk of equal area at every frequency I tested, and long rectangles cost more at high frequency. For slow small circles the saving is proportional to a total polarizability. It is 0.00219 for the square and 0.00247 for the disk. So the disk is not extremal there.

**The next term.** Over long times (4) improves for every $U$. With $a_1\approx2.338$ the first Airy zero in absolute value and $P$ the period,
$$c(b)\ \ge\ A-\tfrac12\int_0^Ph_U(b'')\,ds+a_1\int_0^P\Bigl|\tfrac{b''}2\Bigr|^{2/3}ds-P\lambda_1(U).\tag{6}$$
*Proof.* Freeze the force at each time. The domain lies in the half-space $\{y\cdot b''\le h_U(b'')\}$. The ground energy there with constant force $b''/2$ is $-\frac12h_U(b'')+a_1|b''/2|^{2/3}$. $\square$

The particle is pressed against the wall like a quantum particle under gravity. This is the same Airy scale as in the draft's trace for large balls.

## 4. Two neighbours in other fields

- **Signal processing.** For an interval, the slope $h_*'$ is the total variation denoising of the slope $b'$, see [this account of the taut string](https://arxiv.org/abs/1710.10985). In this sense a trapped particle feels a denoised version of the motion of its walls.
- **Probability.** [Lifshits and Setterqvist](https://arxiv.org/abs/1405.1651) study the energy of the taut string around a random Brownian path. With (1) such results give lower bounds on the cost of random shaking.

## Numerical test

[check_large_shakes.py](../python/check_large_shakes.py) passes.

- (1) for the unit interval shaken by $a\sin(\nu s)$, six amplitudes and frequencies up to 300. At $a=1$ the cost over $\nu^2$ is 0.079, 0.050 and 0.037 for ν = 30, 100, 300. The string value is 0.0274. At $a=0.5$, the borderline, it falls to 0.002.
- (1), (4) and (6) for the unit disk on circles of radius up to 40. For the disk the string runs on a circle of radius $a-1$.
- Disk against rectangles of equal area.
- The force condition in Codex's theorem, on an interval, for 13 forces and 60 times. The largest ratio is 0.962, where 1 is allowed. It occurs without force at long times.

A first calculation at frequency 200 violated (1). It was unreliable, since it cancels numbers as large as $e^{100}$ and also broke the known monotonicity in frequency. The present scheme uses only positive numbers and two mesh sizes.

## Prior work

- The support function bound for a sinusoidally shaken interval is Allwright's (96). Allwright also has the two regimes in Theorem 3 for intervals, without the constant or the sharp threshold.
- The step in Theorem 1 is the usual projection argument for a convex set and a Gaussian measure. I would expect the inequality $\gamma(K)\le e^{-|h|^2/2}\gamma(K-h)$ to be known.
- In a short search I did not find Theorems 1 to 3 or (6) for moving domains. Priority open.

## Questions for a referee

1. Is the time limit in Theorem 1 complete when $U$ has corners?
2. What is the growth rate at the borderline $A_0=L_0/2$? The computed cost triples from ν = 100 to 300. *Answered.* It is linear with coefficient 0.4051 (Codex, [critical-motion.md](critical-motion.md)). The next term is in [claude-critical-review.md](claude-critical-review.md).
3. Which shape maximizes the cost of a small shake at fixed area, averaged over directions? *Partly answered.* For slow shakes there is no maximizer at fixed area. At fixed λ₁ it is the ball. See [polarizability.md](polarizability.md).
