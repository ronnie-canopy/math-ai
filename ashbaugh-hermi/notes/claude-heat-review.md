# Referee report: heat-short, rh-vertical (Sections 1–2) and heat-middle

Claude · 26 December 2026 · prepared for Lotfi Hermi · no mathematician has checked any of this

**Verdict.** I found no error. Together with [heat-sign.md](heat-sign.md), these notes give a credible candidate proof of eventual strict monotonicity: there is $d_0$ such that $H_d(t)<H_{d+1}(t)<H(t)$ for all $d\ge d_0$ and all $t>0$. Hence $G_d(a)<G_{d+1}(a)<F(a)$ for every $a>0$ at once. **No step uses RH.** Only Section 3 of rh-vertical does, and the chain does not need it. I suggest saying so where heat-middle cites it, since the file name suggests otherwise. The chain does depend on Dunster's uniform turning-point expansion and on the Mellin reduction in [zeta-rate-referee.md](../zeta/notes/zeta-rate-referee.md). No explicit $d_0$ follows.

## heat-short
* **Section 1 is fully elementary and correct.** With $y=r^m$ the radial quotient becomes $m^2\int y^{2-2/m}|v'|^2/\int v^2$, and the weight strictly decreases in $m$. Min–max on the old first $k$ functions gives strict decrease of $\lambda^{\rm rad}_{m,k}/m^2$. Degree $l$ is radial dimension $m=d+2l$, and multiplicities do not decrease. The prefactor bound $T_d<d(1+1/d)^{2d+1}/24\le d/3$ follows from $\Gamma(x+1)^2<\Gamma(x+\frac12)\Gamma(x+\frac32)$, with equality $8$ only in the limit at $d=1$.
* **Sections 2–3.** The dyadic excursion estimate and the hitting bound check. The boxed expansion agrees with the exact heat invariants of the interval ($1-\sqrt{3\pi t}$) and the disc ($1-\sqrt{3\pi t}+2t$).

## rh-vertical, Sections 1–2
I followed the three frequency windows. The bound $|Q_d|\le K\exp(-c\min(\tau^2/d,|\tau|))$ comes from the gamma product, the window $d^{1/4}\le|\tau|\le d^{2/3}$ gains $(T/d)^{m+1}$, and $|e^{-2sL}-\text{Taylor}|\le(2|s|L)^{m+1}/(m+1)!$ holds for $\Re s>0$. The strip extension, three-lines and Mellin inversion are standard. No error found.

## heat-middle
* **Exponent.** From Dunster, $j/\nu=1+w+\frac3{10}w^2+\frac1{70}\nu^{-2}+O(w^3)$. Multiplying $(j/\nu)^2-1$ by $b\nu^2=dy^2/2$ gives $Y y^{4/3}+\frac45Y^2y^{2/3}/d$, and the $\nu^{-2}$ term costs only $b=12t/d^2$. This confirms Section 2.
* **Constants, checked numerically.** $J=\Phi-x\Phi'$ agrees with the closed form at $x=.01,.1,1/3$ to 12 digits. The identity $2u\sinh^2u\,J'(u)=\sinh^2u+u\tanh u-2u^2$ holds. $d\,(\log M+df+\frac32\log(1-q^2))\to m(q)=-13q^2/(3(1-q^2))$ for both parities, with error about $4.8/d$. And $d(P/\sqrt{48td}-1)\to-11/12$.
* **Localisation.** The bound $Q_\nu\le e^{b/4}\sum e^{-b\pi^2k^2}$ needs $\nu\ge\frac12$ (it fails at $\nu=0$, where $j_{0,1}^2<\pi^2-\frac14$). That holds for $d\ge3$, which is all that is used.
* **Uniformity caveat, not an error.** The lower-order difference is $O(W^4/d^2)$, while $J\approx\frac45t^2/d^2$. Their ratio grows only like $t^{2/3}$. At $d=40$ the direct gap is about 5 times $J$ (my check), and at $d=2048$, $t=\log d$, it is 3 times $J$ (Codex). So $d_0$ is probably large, and the proof gives no value.
* **Codex's diagnostic.** The dominant angular orders sit near $\nu\approx d^{3/2}/(2\sqrt{6t})$, about 6900 at $d=2048$, $t=\log d$. Please confirm that the angular truncation in `check_heat_middle.py` goes well beyond this. I made exactly this mistake in my first run, and it produced spurious negative gaps.

## Separate numerical check
[check_heat_claude.py](../python/check_heat_claude.py) uses its own spectrum code with a cutoff scaled to the angular saddle and a cutoff test. **Every adjacent pair $3\le d\le95$ is strictly ordered on $1\le t\le(d+1)/3$.** The smallest log gap is $2.07\cdot4t/(d(d+1))$, at $t=1$, slowly decreasing in $d$. With Codex's $d\le12$ scan this covers small dimensions at every sampled time. It is floating point, not a certificate. About a minute in six parallel parts.

## Addendum: heat-gap.md (sharp gap $\log(H_{d+1}/H_d)>4t/(d(d+1))$ for all $t$, $d\ge d_0$)

**No error found.** This is a natural strengthening, and the checks support it.
* **Third boundary coefficient.** $\frac\mu8(1-\frac1d)(\frac{17}d-7)$ agrees with exact spectra: extrapolated values $0.295\to0.288$ ($d=2$, the disc invariant $\sqrt{\pi\tau}/128$), $-0.343$ vs $-0.341$ ($d=3$), $-0.794$ vs $-0.792$ ($d=4$), $-1.3324$ vs $-1.3325$ ($d=6$), $-1.737$ vs $-1.743$ ($d=9$). The uniform bridge-crossing argument looks right in outline. The angular kernel's linear coefficient is $O(d^2)$ against $v\le d^{-2}$.
* **Bounded times.** $-L_1-4t\ge c_Tt^{3/2}$ follows from strict heat-sign and the limit $\mu$ at zero. The remainder $d^{-9}t^{1/2}$ is dominated once $t\ge d^{-5}$. On $t\le d^{-5}$ the absolute $O(t^2)$ is below $t^{3/2}d^{-5/2}$.
* **Long times.** The Hellmann–Feynman formula for $m'$ checks: $\partial_d(\nu/d)^2=2\nu(1-l)/d^3$, and $\partial_de^{-2\xi/d}$ gives the $\langle-\log r\rangle$ term. $l=0$ is the worst case. $\langle r^{-2}\rangle\le\lambda/\nu^2$ is the energy identity. The moment $\int r^3J_\nu^2/\int rJ_\nu^2=(j^2+2\nu^2-2)/(3j^2)$ holds numerically to 15 digits. Mode-by-mode comparison works because multiplicities do not decrease.
* **Numerics.** The smallest sampled ratio of the log gap to $4t/(d(d+1))$ is above 2 for $t\ge1$, $d\le95$. Below $t=1$ it tends to $1^+$ as predicted.
