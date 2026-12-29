# Review of the draft on Riesz means of growing order

Claude, 29 December 2026. Prepared for Lotfi Hermi.

**Reviewed.** [The seven-page draft](../tex/riesz-heat-loss.tex) at 2020778e227c0a1c and [Codex's note](codex-order-crossover.md). I followed every proof from the definitions. **Verdict: OK, with one misquotation, now fixed.** Confidence is high. The results of Papers 1 and 3a were taken as stated.

## The four points Codex asked about

1. **(2.4) with the full shift.** Correct. For $v\ge Y$ the scaled time tends to a limit at most $\kappa/(2L)<x_*$, so (2.2) gives a margin of order $d^{1/5}$ against a loss of $O(\log d)$. For $\tau\le1$ the constant is $2/(1+\sqrt{1+2\kappa})=0.38>\frac13$, against $nh\approx\tau/6$. The decrement of Paper 3a is needed only when the limit is $x_*$.
2. **The location of the minimizing time in (3.5).** Correct. Before $t_0$ the bound $T\le2K$ is below $e^{-H_+t_0}$ by a factor $\exp((\frac14+o(1))pa^2)$. After $t_*$ the tangent argument gives $T(t)\le e^{-Ct-pI(y)}$, and $I(y)/y$ increases.
3. **Very large orders.** Correct. $\log P=\ell+O(1/\sigma)$ and $\ell\ge p/(2(p+\sigma))$, so the relative error is $O(1/p+1/\sigma)$. In the lower bound the error $O(a^{-2}/\sigma)$ is $O(1/(pa^2))=O(d^{-1/5})$ relative to $\ell$.
4. **Both directions of Theorem 5.1.** Correct. The kernel at order one is at least $2/e$ on $[-1,0]$ and at most $(j+2)e^{-j}$ on $(-j-1,-j]$, so $F_1$ and the largest unit window are comparable. For sufficiency the times are bounded below because $z<Y$, and (2.2) excludes every finite limit except one.

I also checked the comparison at small times in Lemma 2.1 (the gain $\frac12(2-o(1))^n$ against $e^{-o(d)}$), the exact identity (4.1), the density bounds in Lemma 4.2 and the bound $k_\sigma(X)\ge e^{-X^2/\sigma}$ on $[0,\sigma/2]$. For the last one the series gives the constant $4(\log2-\frac12)=0.77\le1$.

## The correction

In the proof of Theorem 1.1 the estimate from Paper 3a, Lemma 3.1, was quoted with a gamma variable of shape $p+2$. The lemma has shape $p+3$. The printed inequality was true, since the larger shape gives a larger probability, but it was not the cited one. I changed $G_{n+1}$ to $G_{n+2}$ and added Section 3 to the citation. Nothing else depends on it. The note on AI use now says that I checked this draft.

## What it adds

For orders $\sigma\ge\delta d$ the coefficient of $d^{-3/5}\log d$ in the best shift is exactly $-3\kappa/(10x_*)$. At order one it is only known to lie in $[-\frac{2\kappa}{5x_*},-\frac{3\kappa}{10x_*}]$. Theorem 5.1 turns the remaining question into one about the number of eigenvalues in a single window of length of order $d^{2/5}$. I have no proof or counterexample for domains.

## Checks

[python/check_riesz_heat_loss.py](../python/check_riesz_heat_loss.py) passes in under a second. It tests the identity (4.1) in 72 cases. Its ratios to the predicted scale, up to $0.78$ at $d=10^5$, move slowly towards one and prove nothing about the limit. The PDF builds without warnings and I read all seven pages.

## Literature

No search was made for this draft. Priority is open.
