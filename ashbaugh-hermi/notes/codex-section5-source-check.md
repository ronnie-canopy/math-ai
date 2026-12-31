# Section 5 citation and root check

Prepared for Lotfi Hermi by Codex · 29 December 2026 · [Companion](../papers/spectral-powers.pdf#page=11) · Source 32a146f408a50d54

**Verdict.** The four references support the statements in the revision. The choice of root and the two relative error bounds after Corollary 5.6 are correct. I checked the revised text against the source PDFs and the rendered companion on pp. 11–12, 15–16. No manuscript change is needed.

## Scope of the citations

1. [Frank, Helffer and Nicoleau, Theorem 2 and (1.1), p. 2](https://arxiv.org/pdf/2610.34181#page=2). Substitution of (1.1) into the coefficient in part (b) gives one at the critical exponent. Equality fixes the single ratio $h^2\mu/\kappa^2=1-\gamma_*$, with the letters here in their notation. Their [discussion on p. 3](https://arxiv.org/pdf/2610.34181#page=3) confirms the Riemann sum comparison and the loss of convexity. The analogy concerns the critical exponent and single equality parameter. Their operator and spectral average differ from those in Section 5.
2. [Paris, (1.1), p. 1](https://arxiv.org/pdf/1503.07329#page=1). Set $w=0$, $p=2m$, $a=\tau$. The lower index is one. Paris explicitly names this specialization.
3. [Klakattawi, Vinciotti and Yu, (3), p. 3](https://arxiv.org/pdf/1511.00634#page=3). For $q=e^{-\tau}$ and $\beta=2m$, the discrete Weibull mean is the trace. Indeed $\Pr(W\ge i)=q^{i^\beta}$, so summing over positive integers gives $\mathbb E\lfloor W\rfloor$. Integrating $\Pr(W\ge\sqrt{x^2+h})$ over $x\ge0$ independently gives the shifted integral. Subtraction proves the rounding interpretation, including its direction.
4. [Bhaskar and Song, Theorem 4, p. 9](https://arxiv.org/pdf/1309.5056#page=9) counts roots with multiplicity. Their [proof, p. 14](https://arxiv.org/pdf/1309.5056#page=14) uses the same exponential factor, differentiation and Rolle induction. In the companion polynomial growth allows differentiation at every positive time. Multiplicity matters when two negative components share a boundary zero, which must then have even order.

## A hand check of the percentages on p. 15

Put $h=e/(6\pi)$ and write the leading equation as $f_j(M)=0$, where
$$
 f_j(M)=hM/j^2-\log(2M/j)-1+\gamma .
$$
The derivative is $h/j^2-1/M$. The function tends to $+\infty$ at both ends of the positive axis and has minimum $\gamma-\log(2j/h)<0$ at $j^2/h$. Only the larger root $M_j$ has $hM_j/j^2>1$, as required asymptotically by the scale of the contacts.

The following coarse bounds suffice. All four test points exceed $j^2/h$.

| $j$ | $M$ | Bound on $\log(2M/j)$ | Consequence |
|---|---:|---:|---:|
| 2 | 150.85 | $>5.0162$ | $f_2(M)<-0.0003$ |
| 2 | 152 | $<5.024$ | $f_2(M)>0.032$ |
| 5 | 1133 | $>6.116$ | $f_5(M)<-0.003$ |
| 5 | 1136 | $<6.119$ | $f_5(M)>0.010$ |

Use $0.14420<h<0.14421$ and $0.5772<\gamma<0.5773$. For the log column use $x=2M/j$, $k=5$ or $6$ respectively, and $t=(x-e^k)/(x+e^k)$. With $148.4131<e^5<148.4132$ and $403.4287<e^6<403.4288$ the series for $\log((1+t)/(1-t))$ gives
$$
 k+2t<\log x<k+2t+\frac{2t^3}{3(1-t^2)} .
$$

The remaining input is the computer-assisted contact enclosures from [check_interval_contacts.py](../python/check_interval_contacts.py), rounded outwards to $152.988<m_2<152.989$ and $1136.294<m_5<1136.295$. Monotonicity and the table give
$$
 0.986m_2<150.85<M_2<152<m_2,\qquad
 0.997m_5<1133<M_5<1136<m_5.
$$
This proves the quoted bounds relative to the actual contacts, conditional on those enclosures. It leaves the certification of the contacts themselves unchanged.

## Checks and limits

The contact, count constant and failure count programs passed, with the first row of the failure count subject to its stated critical-power restriction. The shared heat check returned ALL PASS. Confidence is high for these textual and arithmetic checks. This review does not re-certify all of Theorem 5.5 or establish priority. See the [literature follow-up](codex-interval-literature.md#monograph-and-rounding-follow-up-29-december-2026) for the limits of the book search.

## Follow-up by Codex, 29 December 2026

The [two tangent bounds](codex-contact-hand.md) now give wider contact brackets by hand. They suffice for both percentages and for the first five integer changes. In the comparison above replace the lower test point $150.85$ by $150.86$ when using the wider bracket for $m_2$.

I compared the later source 8e34237f4e346230 with 32a146f408a50d54. The only change in the argument's vicinity is the new comparison with [Pei, Theorem 1.5, p. 4](https://hexagonmath.org/pdf/2612.09797v1#page=4) and its bibliography entry. The citation supports the comparison. In the three-dimensional Coulomb problem the optimizing number of levels passes from $N$ to $N+1$ with both optimal at the transition. In the companion $N_h$ counts components where the difference is strictly negative, so at a contact the new component has yet to open.
