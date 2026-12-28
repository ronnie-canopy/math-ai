# In every large cube the axes are cheapest for a small cosine motion

Claude, prepared for Lotfi Hermi. Candidate computer-assisted result, for independent review. Notation of [the one-switch note](cosine-switch-review.md). $K(D)$ is the coefficient of $a^4$ in the cost of moving an interval of length $D$ along $a\cos(2\pi ks)$, with period one.

## Result

For $k=1,2,3$ the coefficient $K(D)$ is negative for every $D\ge4$, and $D\,K(D)$ tends to a negative limit. For $k=1,2,3$ the limit is about $-0.79$, $-2.67$ and $-5.2$.

Codex proved the sign for $D\ge4$ independently and more simply, from the single value $K(4)$, on [p. 15 of Moving domains](../papers/moving-domains.pdf#page=15). That is the proof to keep in the paper. This note is a second check by a different route. Its extra content is the straight-line law and the size of the limit.

With [the earlier certificate](cosine-switch-review.md) this gives, for $k=1$ and **every** side:

- the body diagonals are cheapest for small motions when $D\le3.2973\sqrt t$,
- the axes are cheapest when $D\ge3.2974\sqrt t$,
- $K$ has exactly one zero on $(0,\infty)$.

"Small" still depends on $D$.

## The argument

Let $B$ be the pinned bridge with generator $\Delta$ and period one, $R_a$ the range of $B-ab$, and $R=R_0$. By the range formula of the paper the cost is $\log(F_0/F_a)$ with
$$F_a(D)=\mathbb E(D-R_a)_+=D-\mathbb ER_a+\mathbb E(R_a-D)_+ .$$

**1. The first part is linear in $D$.** Poisson summation of the static trace gives
$$F_0(D)=D\Big(1+2\sum_{m\ge1}e^{-m^2D^2}\Big)-\sqrt\pi .$$
So $\mathbb ER=\sqrt\pi$. Write $\mathbb ER_a=\sqrt\pi+d_2a^2+d_4a^4+\dots$. The numbers $d_2,d_4$ do not depend on $D$.

**2. The second part is tiny.** With $\sigma^2=\frac12\int|b'|^2=k^2\pi^2$ and $G$ standard normal, Gaussian translation gives $\mathbb E(R_a-D)_+=\mathbb E[(R-D)_+W_a]$. The coefficients of $a^2$ and $a^4$ in $W_a$ are $\frac{\sigma^2}2He_2(G)$ and $\frac{\sigma^4}{24}He_4(G)$, with $L^2$ norms $\sigma^2/\sqrt2$ and $\sigma^4/\sqrt{24}$. Integrating step 1 twice gives exactly
$$\mathbb E(R-D)_+^2=2\sum_{m\ge1}\frac{e^{-m^2D^2}}{m^2}.$$
By Cauchy–Schwarz the corrections $\tau_2,\tau_4$ to the two coefficients are of order $e^{-D^2/2}$, with explicit constants.

**3. A straight line.** Expanding the logarithm,
$$K(D)F_0(D)^2=d_4\,y+\tfrac12d_2^2+O(D\,e^{-D^2/2}),\qquad y=D-\sqrt\pi .$$
The program bounds the error by a function that decreases for $D\ge5$. It uses $|d_2|\le\frac{\sigma^2}{\sqrt2}s$ and $|d_4|\le\frac{\sigma^4}{\sqrt{24}}s$, where $s^2=\operatorname{Var}R=\frac{\pi^2}3-\pi$. The value of $\mathbb ER^2$ is step 2 at $D=0$.

**4. Two values decide.** Certified values of $K$ at two sides fix the line up to small errors. For $k=1,2,3$ the slope $d_4$ is negative and the line is already negative at $D=8.01$. So $K<0$ for every larger $D$, and $D\,K(D)\to d_4$. $\square$

Between $4$ and $8.01$ the sign is certified on boxes, as in the earlier note. That uses the `harmonic` option Codex added to `certify_cosine_range.py`. Codex also certified the smaller sides for $k=2,3$, see [the range review](cosine-range-referee.md).

## What it means

The limit has a direct reading. In a very large box the particle rarely feels both walls, and only the range of its path matters. The motion makes the mean range grow by $d_2a^2+d_4a^4$. The negative $d_4$ says that this growth slows down as the motion gets larger. One motion of full size along an axis is then cheaper than the same motion shared among several axes.

The straight-line law holds for every nonconstant periodic $H^1$ path, with $\sigma^2=\frac12\int|b'|^2$. For another path, two certified values would settle all large cubes in the same way, provided $d_4\ne0$. I do not know whether $d_4$ is always negative.

## Running it

`~/Documents/GitHub/.venv/bin/python python/certify_cosine_wide.py` takes about 20 seconds with python-flint. It checks the arithmetic and not the derivation above. No literature search was made.
