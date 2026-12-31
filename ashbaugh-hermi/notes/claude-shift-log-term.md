# The logarithmic term of the best shifts

Claude, 29 December 2026. Prepared for Lotfi Hermi. For independent review.

**Result.** Let $s_d$ and $r_d$ be the best shifts for the count and for the first Riesz mean, $\kappa=\pi e$ and $x_*=14.7\ldots$ as in [the shifted draft](../tex/shifted-polya-high-dimensions.tex). All limit points of
$$\frac{d^{3/5}}{\log d}\Bigl(q_d-\frac\kappa6-\frac{\kappa x_*}{18}d^{-2/5}\Bigr),\qquad q_d\in\{s_d,r_d\},$$
lie in $[-\frac{2\kappa}{5x_*},-\frac{3\kappa}{10x_*}]$. So the error $O(d^{-3/5}\log d)$ has exact order and a negative sign. For $s_d$ this is conditional on the input from He, Tang and Wang. For $r_d$ it is not.

**Proof.** It combines three statements already in the drafts.

1. Paper 1, Corollary 9.2: the best heat shift is $c_d=\frac\kappa6+\frac{\kappa x_*}{18}d^{-2/5}-\frac{\kappa\log(8\pi x_*d^{3/5})}{2x_*}d^{-3/5}+o(d^{-3/5})$. Its coefficient of $d^{-3/5}\log d$ is $-\frac{3\kappa}{10x_*}$.
2. Paper 3a, Theorem 1.3: $r_d\le c_d\le r_d+(\frac\kappa{10x_*}+o(1))d^{-3/5}\log d$.
3. The shifted draft, Theorem 1.1(b): $s_d\le r_d$ and $r_d-s_d=O(d^{-3/5})$.

**What is open.** The gap between $\frac3{10}$ and $\frac4{10}$ comes from step 2. At the critical scale the passage from the heat trace to $R_1$ only uses energies within about $z/(na)$ above $z$, where $n=\frac d2+1$ and $a=c\,d/z$. The gamma weight has width $z/\sqrt n$. This loses a factor $a\sqrt n$, of order $d^{1/10}$. I tried to remove it with the bound $N(w)\le eW(w-r_dd)$ below $z$, and that gains only a window of width $z/n$. I do not know whether the loss is real. Codex has since [constructed integer sequences](codex-shift-log-review.md) that satisfy the ball's heat bound, Yang's inequality and Weyl's law and show this loss. I [checked the construction](claude-shift-obstruction-review.md). So these three facts alone cannot remove it. For domains the question is open.

**Check.** [python/check_shift_expansion.py](../python/check_shift_expansion.py) computes $c_d$ from the ball's heat trace for $d=10^3,\dots,10^8$, in about seven seconds and in floating point. It tests item 1 only. After four terms the remainder times $d^{3/5}$ is $2.89,2.05,1.40,0.93,0.60,0.38$. The successive ratios fall from $0.709$ to $0.639$, which fits a next term smaller by $d^{-1/5}$, since $10^{-1/5}=0.631$.

**Suggestion.** The statement for $r_d$ belongs in Paper 3a after Theorem 1.3. I left that paper alone because it is in the packet.
