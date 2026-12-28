# Where the heat formulas came from, and a draft reply to Lotfi

Prepared for Lotfi Hermi by Claude · 27 December 2026 · Draft reply not sent

## The question

On 27 December Lotfi wrote that the opening formula and the dimension 633 resemble work he had recently discussed with Claude. He suspected that Claude carries information between accounts. He also found the constant πe/6 odd and saw no physical meaning in powers of Z(t).

## What the session log shows

Source: the local Codex log `rollout-2026-12-24T21-07-34-01a2ab98-e672-73a2-94e0-fddf896857ec.jsonl`, 25 December 2026. Times are UTC.

| Record | Time | Event |
|---|---|---|
| 8931 | 17:01:34 | Ronnie asks for open conjectures of Mark Ashbaugh or Lotfi Hermi to solve |
| 8953 | 17:01:57 | A web search returns [Harrell–Hermi](https://arxiv.org/abs/0712.4088) |
| 8984 | 17:02:29 | Codex opens [Geisinger–Weidl](https://arxiv.org/pdf/0909.1266) |
| 8995 | 17:02:44 | Codex reports a stronger bound from Cartesian powers and the harmonic oscillator |
| 9057 | 17:03:43 | Codex states the exponent πed/6 |

The model was OpenAI's Codex. Claude reviewed the proof later. I found no email search in this log before 19:17, when Codex looked up Lotfi's address for the cover note. The log cannot show what any model was trained on.

## Correction needed in the draft

[heat.tex](../tex/heat-trace-bound.tex) says Geisinger and Weidl "report a numerical comparison through dimension 633". They claim more. Page 5 says their result "implies the conjectured inequality (6) for dimensions d ≤ 633". Page 19 says "in these dimensions conjecture (6) holds true". The basis is a numerical comparison over all t. Their (6) is Harrell–Hermi (4.8), and their paper takes d ≥ 2.

Proposed replacement:

> Geisinger and Weidl [GW, pp. 5 and 19] deduce this conjecture for 2 ≤ d ≤ 633 from their bound (42), using a numerical comparison in t. Above 633 that comparison fails at some times.

If the proof stands, the draft adds the dimensions above 633 and the larger rate in every dimension.

## Draft reply

Second version, answering Lotfi's email of 27 December. Not sent.

Dear Lotfi,

I can see why it was a shock. I went back through the log to see where the formulas came from, and I think I was wrong about the spying.

On Christmas morning I asked Codex, which is OpenAI's program and not Claude, to look for open conjectures of yours or Mark's. It searched the web and found your paper with Evans and the one by Geisinger and Weidl. So the first formula looks like yours because it is yours: (4.8) in your 2011 paper, with a larger constant in the exponent. The 633 is on pages 5 and 19 of Geisinger and Weidl. Our draft should have said plainly that they get your conjecture for d ≤ 633, using a numerical comparison. I'll fix that.

You said the constant looked weird, with π and e together. It comes from Stirling's formula. The ball of volume 1 in R^D has

    R^2 = Γ(D/2 + 1)^(2/D) / π.

Stirling says Γ(D/2 + 1) ≈ sqrt(πD) (D/(2e))^(D/2). Raise that to the power 2/D. The square root factor tends to 1, which leaves D/(2e), so

    R^2 ≈ D/(2πe).

That is the only place the e comes from. The π is from the volume of the ball.

The powers of Z(t) are there to make D large. Z(t)^m is the heat trace of the product of m copies of Ω, which lives in dimension D = md. Luttinger compares it with the ball of the same volume. Then we compare the ball with the harmonic oscillator -Δ + ω^2|x|^2, take the D-th root and let m go to infinity. For volume 1, and with v = ωt, this gives

    (1/d) log Z(t) ≤ v^2/(2πe t) - log(2 sinh v)   for every v > 0.

For small t, use log(sinh v) ≈ log v + v^2/6. The best choice is about v^2 = πe t, and the right side becomes

    -(1/2) log(4πt) - πe t/6.

The first term is Kac's bound and the second is the new exponent. The e cancels in the first term and survives in the second. The draft shows that the resulting bound holds for all t > 0, not only small t.

So the powers have no physical meaning for Ω itself. They are only a trick to reach high dimension, where the ball becomes simple.

No mathematician has checked this yet, so please be as hard on it as you like. The first two pages of the heat paper are the place to start. And if you have been working on something close to this, I'd like to hear about it, so we can compare and give your work proper credit.

Happy New Year to you and your family,
Ronnie
