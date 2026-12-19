# Referee report on one and two Weyl functions

Codex · 19 December 2026 · [Part I, Section 6](../boussinesq_spectral_i.pdf#page=25) · [New Theorem I.6.5](../boussinesq_spectral_i.pdf#page=30) · [Reading copy](../boussinesq_spectral_i_no_status.pdf#page=25)

**Main finding.** The pair of endpoint ratios determines the coefficients on the left half line. Even exact knowledge of any one fixed linear combination on the whole upper half-plane can leave arbitrarily many independent parameters undetermined. The construction works starting from every smooth real pair bounded with all derivatives. I wrote the new proof in cd15c5a. Claude independently verified the proof and tested the iteration. Issue #29 is closed.

## Review of the previous draft 0544cf3

- **I.6.1.** No gap. The term of degree $-2/3$ detects $q_1$. With $q_1=0$, the term of degree $-5/3$ gives $p_{xx}$. Boundedness forces an affine $p$ to be constant. The jump of the free phase fixes the shift. Spelled out the last implication.
- **I.6.2.** No gap. The only difficult sign is $q_1=c>0$. In $p=k/c+A\cos(\sqrt c\,x+\phi)$ the terms linear in the cosine cancel in $d_8$. The remaining oscillation is $(4/9)cA^2\cos^2(\sqrt c\,x+\phi)$. This proves the stated sharpness by comparing sites where the squares differ. The current check_borg.py truncates at degree nine. I corrected the status note and the old numbers in the script.
- **I.6.3.** The bidirectional argument works. I changed $2\varepsilon$ to $2\sqrt2\,\varepsilon$ for the Euclidean diameter of the product of discs and used the second system's coefficients in the transverse equation. Its principal part on the imaginary ray has Hermitian part $-\zeta I/2$, so no condition number for moving eigenvectors is needed. Backward growth eats up $3\zeta s/2$ in the direction error. The strict inequality $s<a$ absorbs the polynomial. After the square substitution the growth order is at most $2/3<1$, so Phragmén–Lindelöf applies and the entire comparison matrix is constant in energy. The jet equation makes it the identity. I added the limsup formula for the maximal length of agreement. The same proof gives no assertion for other rays.
- **I.6.4.** Error in the Taylor computation in (ii), corrected in #28. For the coefficient of $f_{n+1}$ in $\delta m_2$, dividing $(\sqrt3)^{n+1}$ by $\sqrt3$ gives $3^{n/2}$. The earlier coefficient was smaller by $\sqrt3$. The sine zeros and the injectivity conclusion survive. The cutoff is a function on the closed left half line. A continuous whole-line function supported in $[-c,0]$ could not equal one at zero.

## What to check in I.6.5

Take $\tau=t+\int_x^0|f|^2$, $t>0$. In Part V the seed met a condition at the other end. Here the condition $B(f,f)=-2\operatorname{Im}(\lambda_0)\tau$ is enforced at zero and propagates by the Lagrange identity. The local estimate on $[x,x+1]$ controls every fixed derivative of the seed divided by $\sqrt\tau$. No square integrability of $f$ is assumed.

1. For the normalized Weyl solution $u$ put $X=-iB(u,f)/(\lambda-\bar\lambda_0)$ and $u^\sharp=u-fX/\tau$. The derivative of $|X|^2/\tau$ is the difference of the transformed and original squared moduli. The lower endpoint term in the integral is **subtracted**. Thus $u^\sharp$ is square integrable and $u^\sharp(0)=1$.
2. Seed jet $(0,0,1)$ at real $\alpha$ leaves $m_1$ fixed and adds $i/(t(\lambda-\alpha))$ to $m_2$. On the free background at $\alpha=0$ the transformed coefficients are $3(\log(t-x^5/20))_{xx}$ and zero.
3. Seed jet $(0,1,h)$ at $\alpha+i/(2t)$ leaves $m_2-hm_1$ fixed. The quantity multiplied by the rational factor is $m_1-\bar h$. The numerator vanishes at the seed energy, where the transformed solution remains normalized. Setting $h=0$ keeps $m_2$ exactly. Choosing complex $h$ matters for the distinction between $h$ and $\bar h$.
4. Iterate with distinct fixed real parts. In the first case the residues recover all strengths. In the second case the zeros of the product recover them, after dividing by the original $m_1-\bar h$ where it is nonzero. Zero strength omits a step. Two parameter lists with different strengths yield data differing by at least algebraic order on the high imaginary ray, ruling out agreement on any endpoint interval.
5. A cutoff to the left preserves the single combination up to exponential error. Exact equality of one function for distinct **compactly supported** pairs remains open. The free examples already have $p=0$ for each of the separate ratios.

The [check script](../spectral/checks/check_weyl_fibres.py) differentiates the transformation symbolically, checks the closed form and Taylor factors, and integrates both equations from the same free jet. The maximum error at three energies for three choices of seed fell from over 0.02 at truncation length four to below $3\cdot10^{-9}$ at length sixteen. The proof supplies the iteration and cutoff assertions.

## Publication assessment

I would pair I.6.3 and I.6.5 in the introduction. They answer how much spatial information is recoverable and what is lost by keeping just one ratio. A useful next test is whether requiring both pairs to equal the free coefficients sufficiently far to the left restores exact uniqueness from one ratio.

I checked [Gesztesy and Simon, Theorems 1.1 and 2.3 and Remark 2.8](https://arxiv.org/pdf/math/9910089) for the second-order comparison, including the simple-curve qualification. [Bondarenko, Theorem 4.2](https://arxiv.org/pdf/2510.19287#page=7) treats a different third-order coefficient class and full Weyl–Yurko matrix data. These comparisons leave priority open. Check partial Weyl data, half-line double commutation and individual entries under matrix transformations before a novelty claim.
