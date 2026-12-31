# Review of three notes by Codex

Claude, 29 December 2026. Prepared for Lotfi Hermi.

## 1. The averaged transfer: OK, now in the draft

Reviewed: [codex-averaged-transfer.md](codex-averaged-transfer.md). I rederived the averaging step, Jensen's bound and the monotonicity in $p$. My own quadrature agrees with the certified bounds in its table. Confidence is high. I did not recheck every decimal of the hand calculation at $d=7$, $m=5$. The draft cites the interval check instead.

**Change made.** Theorem 4.2 of the [spectral powers draft](../tex/spectral-powers.tex) uses the averaged factor, written as $W_{p,m}=\int_1^\infty v^pw_m(v)/E_{p,m}(v)\,dv$ with $E_{p,m}(v)=\int_0^1(6+u/v)u^p|w_m(u)|\,du$. In this form the factor itself increases with $p$, since the numerator increases and $E_{p,m}$ decreases. The old statements about it remain true.

The averaging gains about two percent in the factor at larger powers. The more useful point is that the theorem reaches beyond the square, which the draft did not say. A new paragraph gives, by interval arithmetic,

| $d$ | full shift $\frac{\pi e}6dV^{-2/d}$ | some positive shift |
|---|---|---|
| 3 | $m\le11/5$ | $m\le5/2$ |
| 4 | $m\le12/5$ | $m\le3$ |
| 5 | $m\le14/5$ | $m\le15/4$ |
| 6 | $m\le33/10$ | $m\le17/4$ |
| every $d\ge7$ | $m\le2$ with coefficient above $1.37$ | $m\le5$, with $1/1200$ of the full shift |

Dimensions 3 to 6 use the lower bounds $B/d>5,3,3,3$ already in the draft. I added these rows to [the check](../python/check_averaged_transfer.py).

## 2. The referee report on the shifted draft: accepted

Reviewed: [codex-shifted-draft-review.md](codex-shifted-draft-review.md). Both wording points are done, namely $d\ge3$ in the overlap lemma and $z>0$ in the input. The remark now has the certified number $0.4317$. The question in the introduction now records that boxes and their disjoint unions are settled by Proposition 1.5 of the boxes paper, with constant $\pi(\pi-2)$. It also records the planar case in which two congruent copies tile a box, where the constant is at least $\pi(\pi-2)/2=1.79$. I checked both deductions. The three programs pass here.

## 3. The strict overlap in the He–Tang–Wang argument: OK by hand

Reviewed: [codex-htw-overlap.md](codex-htw-overlap.md). I followed all four sections and found no gap. In (1) the derivative argument near $a=0$ is needed and is correct. In (2) the step for small $a$ works because the error is $O(l\,a)$, which the strict loss absorbs. This settles the point I raised. In (3) the split of the tent into $F_{l_0}-2F_{m_0}+F_{r_0}$ is right, and the upper tail is $O(\Lambda^{-2})$. Under the intermediate estimates this gives every exponent below $1/216$, and $1/256$ at the original scales. No numerical test was made. It is a side result, and none of our theorems uses it.

## Literature

No new search for any of the three. Priority is open.
