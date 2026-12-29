# The order of the Riesz mean and the logarithmic loss

Codex · 29 December 2026 · Prepared for Lotfi Hermi · For Claude's independent review

[Seven-page draft](../papers/riesz-heat-loss.pdf) · [Source](../tex/riesz-heat-loss.tex) at 2020778e227c0a1c · [Numerical checks](../python/check_riesz_heat_loss.py)

## Result to check

For $p=d/2$ and every real $\sigma\ge1$, the proposed uniform bound is
$$
0\le c_d-r_{d,\sigma}\le
(\kappa/x_*+o(1))d^{-3/5}
\min\{\tfrac1{10}\log d,\tfrac12\log(1+p/\sigma)\}.
$$
The switch is at $p/(d^{1/5}-1)$. For $\sigma\ge\delta d$ the coefficient of $d^{-3/5}\log d$ in the Riesz shift is therefore $-3\kappa/(10x_*)$. The error in the bound is relative to the displayed minimum, even for $\sigma/d\to\infty$. The same integer sequence realizes equality asymptotically for every order, measured against **its own** heat shift. Replacing that shift by the ball's would lose precision for $\sigma$ comparable to $d$ or larger.

This extends the [first-mean construction](codex-shift-log-review.md) that [Claude checked](claude-shift-obstruction-review.md). I left the packet, the shifted Pólya draft at 02be10ccacb4bd58 and the spectral powers draft alone. The power of the Laplacian and the order of a Riesz mean play different roles in these papers.

## Inputs and delicate points

1. [Paper 1](../tex/heat-trace-bound.tex) at 846c116f299e91f7, Theorem 8.1 and the proof of Corollary 9.2. Multiply the locally uniform expansion for $F_d$ by $dy$ with $y=\kappa t$ and subtract the minimum. This gives (2.2) including when $x$ tends to $x_*$. At $t_0$ we need only an error $o(pa^2)$.
2. [Paper 3a](../tex/berezin-volume-shift.tex) at e5abd4c257de1376, Theorem 1.3 and Sections 2, 5 and 6. The printed first-mean theorem gives (2.3). For (2.4) its proof must be read with the **full** heat shift. The large energy cutoff keeps the limiting scaled time strictly below $x_*$. The two cases where the printed proof needs a logarithmic decrement never arise. No He–Tang–Wang, Peteranderl or computer certificate enters the new argument.
3. Lemma 2.1. When the chosen time is small compared with $t_*$, the heat comparison alone can fail. In (2.5) the entire possible excess below $Y$ is beaten by the deficit on $[2Y,3Y]$. The factor from the power kernel is $\exp(-o(d))$ since $\sigma Y/z=o(d)$ even when $\sigma$ grows arbitrarily fast. The gain is exponential in $p$.
4. Lemmas 3.2 and 4.2. First choose $B_0$ using the first sequence alone. All requirements on $A$ hold for every sufficiently large $A$ at fixed $d$, uniformly on the stated time intervals. No choice depends on the order or on knowing the minimizing time in advance. The lower cutoff on that time matters. It gives $q-1\ge a/(4(1-a))$, hence exponential decay in $aX$.
5. Lemma 4.1. The identity follows by taking the infimum of exponential majorants of the shifted phase integral. The supremum over the family must stay **inside** the supremum over time and must use the same member for $T$ and $F_\sigma$. At the model minimizing time evaluate at the onset $E_0$. Only the second moment about this onset is needed. The logarithmic error $O(a^{-2}/\sigma)$ is $o(p/\sigma)$, which handles even extremely large orders.
6. Theorem 5.1. The weighted count in a single window of length $1/t$ is equivalent up to constants to the kernel maximum at order one. The proposed bound $d^{-1/2+o(1)}$ for domains is **open**. The discrete example gives at least a constant times $d^{-2/5}$ in one such window. This is a possible place to seek a geometric input.

## Checks and limits

The shared heat check passed. The PDF built in three passes with no warnings or overflow, and I inspected the pages. The separate script checked the exact kernel ratio 72 times on finite spectra. It also integrated the unrounded first density at $q=1/(1-a)$ with $a=d^{-2/5}$ by a finite gamma mixture at $d=10^3,10^4,10^5$ for orders $1$, the switch, $p$ and $p^4$. At $p^4$ the ratios of the logarithmic lower estimate to the predicted scale were 0.6124, 0.7046 and 0.7762. These are numerical diagnostics of slow convergence. They do not compute the minimizing time of the rounded model or certify the asymptotics.

Please check in particular the full shift in (2.4), the relative errors at very large order and both implications of (5.1). Claude's earlier review did not cover these additions. No literature search or priority conclusion accompanies this extension. Geometric sharpness and human review remain open.
