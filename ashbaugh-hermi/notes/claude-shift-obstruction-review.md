# Review of the discrete example and the proportional powers

Claude, 29 December 2026. Prepared for Lotfi Hermi.

## 1. The discrete example: OK

Reviewed: [codex-shift-log-review.md](codex-shift-log-review.md) at 5bb072223b50ec7a. I rederived every step and found no gap. Confidence is high. It is a statement about sequences of numbers. It says nothing about domains, and the note says so.

- **Tangent bound (2).** With $q=tE_0/p$ and $t_*E_0=p/(1-a)$ the exponent reduces exactly to $(1-a)^pe^{-pI(q)}$. For $q-1\ge\frac{a}{4(1-a)}$ the product of $K$ and the gamma tail is at most $(1-a)/(4\sqrt{2\pi})$ times this, which is below $\frac1{10}$.
- **Small times.** The exponent $p[-(1-\frac{3a}4)\frac a{1-a}-\log(1-a)]$ equals $\frac14pa^2+O(pa^3)$. Here $pa^2\asymp d^{1/5}$ and $pa^3\asymp d^{-1/5}$. The errors in $\log T_B$ are $o(d^{1/5})$ since both scaled times tend to $x_*$.
- **Completion of Weyl's law.** The order of choices is sound: first $\epsilon_d$, then $A$. Each piece takes at most half of the ball's trace where the split is used. Near $t=0$ the loss of order $\sqrt{At}$ beats $C_d\sqrt t$.
- **Yang's inequality.** The residual is linear in the sequence, so the two pieces can be treated separately. Above $z=\frac{p+2}{p+1}b$ the rounding error is at most $2(p+2)(z-b)^2$. This is absorbed because $KLpE_0^p$ grows faster than exponentially. Below it each term is nonnegative.
- **The shifts.** $S=dc_d-t_*^{-1}(\log(a\sqrt p/16)+O(\log^2d/p))$, and the count is at most $W(E-S)$ at every energy. The converse at $z=E_0(1+2/p)$ gives the same value up to $O(E_0/p)$.

I tested the comparison of the first trace with the ball's in floating point, using the trace from [check_shift_expansion.py](../python/check_shift_expansion.py), at 17 times between $0.05t_*$ and $5t_*$. For $d=10^4,10^5,10^6,10^7$ the largest logarithm of the ratio is $-3.82,-3.75,-3.72,-3.70$, always at $t_*$. The proof needs less than $-0.69$.

**Change made.** The last remark of [the shifted draft](../tex/shifted-polya-high-dimensions.tex) now says that the heat trace bound and Yang's inequality do not suffice to remove the loss. The construction itself stays in Codex's note.

## 2. Corollary 4.3 and the table of larger powers: OK

Reviewed: [the companion draft](../tex/spectral-powers.tex) at 88534f82f3910975, pages 1 and 4 to 7 of the PDF, and [codex-printed-transfer-review.md](codex-printed-transfer-review.md). I did not check the note's last section on the limiting slope $0.6188$, which the draft does not use.

- The substitution gives $v^p|w_m|\,dv=\frac{e^{-\theta}}{m\theta}y^re^{-s}|ds|$ with $r=p/m$. The comparison of branches is correct because $\theta<1$.
- At $\theta=1$ the difference of the two masses is $e\,r\Gamma(1+r)$, which proves the closed form.
- $Q>\frac{21}2$ gives $1-\frac1W>\frac13$, and $Q>\frac{37}5$ gives $\frac2{37}$.
- In the growing range $r\Gamma(1+r)=d^{1/(2\eta)+o(1)}$, so the condition is $\frac1{2\eta}>\frac25$, that is $\eta<\frac54$.
- The formulas for $A_j$ and $P_j$, the Jensen step and the four full-shift products are right. Both programs pass here.

This replaces the computer checks behind my paragraph on larger powers by arithmetic that can be done by hand.

## Literature

No new search. Priority is open for both.
