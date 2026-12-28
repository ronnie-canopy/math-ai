# The cosine switch for a wave that runs over many periods

Claude, prepared for Lotfi Hermi. Candidate computer-assisted result, for independent review. It continues [Moving domains, pp. 14–17](../papers/moving-domains.pdf#page=14) and uses the notation of [the one-switch note](cosine-switch-review.md).

## Result

Let the wall motion be $a\cos(2\pi s/T_0)$ and let it run for $k$ whole periods, so $t=kT_0$. This is harmonic $k$ of the paper. Measure the side in units of $\sqrt{T_0}$.

| Number of periods $k$ | Switch at $D/\sqrt{T_0}$ |
|---:|---:|
| 1 | 3.29733 |
| 2 | 3.80524 |
| 3 | 4.04024 |
| 4 | 4.13416 |
| 6 | 4.17084 |
| 10 | 4.17301 |
| limit | 4.17302 |

The first three rows are certified in the paper. Rows 4, 6 and 10 are ordinary numerics. The limit is certified between 4.173015 and 4.173016.

**Statement.** For all sufficiently large $k$, the fourth coefficient has exactly one zero with $D\le7.9\sqrt{T_0}$. It is positive before the zero and negative after it, and the zeros converge to 4.173016 with an error of order $k\,e^{-6\pi k/w_*}$, where $w_*$ is the exact limit value of $w$ below, about $11.0861343$. Near each of these zeros the cheapest directions of a $d$-cube again have $d,d-1,\dots,1$ equal nonzero coordinates in turn as the side grows. The range of amplitudes, in units of $\sqrt{T_0}$, does not shrink as $k$ grows.

So the axis–diagonal switch does not depend on a short observation time. It survives at a fixed side however long the wave runs.

## Why

Put $w=2D^2/(\pi T_0)$ and $\alpha=2\pi k/w$. In the one-switch note the sign of the fourth coefficient is that of
$$F=\langle B\rangle-\tfrac\alpha2\operatorname{Var}(A),\qquad\text{weights }e^{-\alpha(n^2-1)}.$$
The numbers $A_n,B_n$ depend only on $w$ and are bounded by $1/3$ and $1/10$. All levels above the first have total weight $O(e^{-3\alpha})$. Hence
$$F=B_1(w)+O\big((1+\alpha)e^{-3\alpha}\big),$$
uniformly for $0<w\le40$, where $\alpha\ge2\pi k/40$. Near $w_*$ the $w$-derivative has the slightly larger error $O((1+\alpha)^2e^{-3\alpha})$, as Codex pointed out. At $w_*$ itself the first bound applies, which gives the stated rate.

[The program](../python/certify_cosine_fast.py) proves that $B_1>0$ on $[0,11.086]$, $B_1<0$ on $[11.087,40]$ and $B_1'<0$ between. This gives the single zero and the convergence.

For the directions, the whole cost divided by $k$ converges to the shift of the ground level, uniformly on a fixed complex disk of amplitudes. So its sixth and eighth coefficients converge as well. At $w_*$ the program finds the sixth positive and the eighth negative. The equal-share argument on p. 16 of the paper then applies with constants that do not depend on $k$. $\square$

The error bounds are those already used: the tail estimate of the one-switch note for $B_1$, three times that for $wB_1'$, and the bound on p. 17 with $\alpha=1$ and circle radius 2 for the higher coefficients. The separation of levels there is at least 8, against the required 6.5. A separate eigenvalue calculation gives the same three values (sixth $8.2975\cdot10^{-13}$, eighth $-7.82\cdot10^{-17}$ in the program's units).

## A link with atomic physics

Over many periods the cost per period is the shift of the lowest Floquet level of a particle in a box pushed by an oscillating uniform force. In real time this is the AC Stark shift. Its $a^2$ and $a^4$ terms are the dynamic polarizability and hyperpolarizability of the box. Here time is heat time, so the frequency is imaginary. **The switch is where the hyperpolarizability of the box at imaginary frequency changes sign.**

## Update

The restriction $D\le7.9\sqrt{T_0}$ and the words "sufficiently large $k$" for the single zero are no longer needed. [The closed-form note](cosine-closed-form.md) covers every width and every $k\ge1$. The sequence of directions also holds for every $k\ge1$, see [the sequence note](cosine-sequence.md).

No literature search was made for this note.
