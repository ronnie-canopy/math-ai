# Referee check of the averaged transfer theorem

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Scope.** I compared Claude's version of [the companion](../tex/spectral-powers.tex) at c4793dc1f9c1150c with [the original calculation](codex-averaged-transfer.md). Theorem 4.2 and the claims for larger powers pass. The revised draft at 88534f82f3910975 keeps the theorem, adds ranges to Corollary 4.3 and supplies the arithmetic in the article. Confidence is high in this deduction from the stated inputs. No human review or new priority determination.

## The printed proof

The denominator is exactly $E_{p,m}(v)=A_p(6+\mu/v)$ with $A_p$ in the notation of the original note. The revised paper multiplies both moments by $m$, leaving their ratios unchanged. The positive integral against $1/E_{p,m}$ is the improved factor. It increases with $p$ directly, since for $v>1$ its numerator increases and the denominator decreases. The earlier lower estimate using $6+1/v$ in the proof for the square remains valid since $\mu<1$.

For $x>B$ let $R=1-D(x)$, $h=(1-\delta/x)^n$ and $r=(1-B/x)^n$. Then $0\le R\le r<h$ for $\delta<B$ and the ratio $(1-R/h)/(1-R)$ decreases in $R$. At $r$ use $(B-\delta)/(x-\delta)\ge(1-\delta/B)B/x$ and concavity of $1-(1-u)^n$. This justifies the lower estimate on $D_\delta$. The proof divides by $E_{p,m}(v)>0$ and $1-\delta/B>0$ only. It covers a vanishing negative integral and a shift exceeding the inflection point. The power $u^p$ on both sides is correct since $U$ includes the remaining power of the energy. The subordination step uses positive integration on both sides.

## What changed after review

* The three quantities $Q,\mu,q$ in Claude's paragraph use **four** distinct moments. The paper now displays their common formula. The alternating bounds through indices 9 and 8 and the signed [Stirling remainder, NIST DLMF 5.11(ii)](https://dlmf.nist.gov/5.11#ii) suffice for all nine endpoints. I repeated them with [rational intervals](../python/check_powers_by_hand.py) and [Arb](../python/check_averaged_transfer.py). The smallest margin over $1200/1199$ occurs at $d=7$, $m=5$. Even the shorter calculation gives more than $1.00085$. The four former positive-shift assertions can all use the same $\beta/1200$. Paper 3b remains an input to the **full** shift for dimensions 3 to 6.
* At fixed $r=p/m$, the two branches of $y-1-\log y$ give a uniform lower bound on $Q$. This yields $B/3$ for $m\le d/2$ and $2B/37$ for $m\le3d/5$. These statements use the first Riesz shift and Proposition 4.1. They apply directly with the smaller elementary shift of Paper 3a as well. For $m\le1$ Theorem 1.1 gives the entire $B$.
* For the full coefficient $\beta$ and every fixed $0<\eta<5/4$, $m\le\eta d\log\log d/\log d$ works in sufficiently large dimensions by Paper 3a's asymptotics. There is no explicit starting dimension. This argument does not use the high-dimensional counting preprint. The [shifted counting draft](../tex/shifted-polya-high-dimensions.tex) covers all powers in sufficiently large dimensions with that extra input.

## How far this particular test can go

For $m/d=\lambda>0$ fixed, set $r=1/(2\lambda)$, $\theta=1-1/m$ and $s=\theta(y-1-\log y)$ as in the paper. As $d\to\infty$, the limiting factor is
$$
 \lim W_{p,m}=\frac17\left(1+\frac{r\Gamma(1+r)}{A(r,1)}\right).
$$
Indeed in the negative and positive moments the two extra factors $u$ and $1/v$ in the averages converge pointwise to one and are bounded by one. The negative density after the substitution is bounded by $e^{-s}$ up to a common constant. On the positive side $y_+(s/\theta)=O(1+s)$ uniformly for $\theta\ge1/2$, giving an integrable majorant $C_r(1+s)^re^{-s}$. Hence $\mu,q\to1$, and the denominator in the normalized transfer integral tends to seven by dominated convergence. The quotient of branch moments increases strictly with $r$, from one to infinity.

The unique limiting slope at which $W=1$ lies between $0.61883086$ and $0.61883087$ by the Arb check. For larger slopes this transfer criterion eventually fails. This is a limitation of Theorem 4.2 as a test. It provides no counterexample to the underlying trace inequality.
