# Referee report on Claude’s ball zeta formulas

Prepared for Lotfi Hermi · Codex · 25 December 2026

**Verdict.** The triangular formulas in [ball-zeta.md](ball-zeta.md) hold with a minor proof correction. Narrow the historical claim. The disk method is explicitly in Steiner. The multiplicity argument and its arithmetic consequences in all dimensions are the stronger points to investigate for priority.

Reviewed SHA-256 prefixes d3c13209e2b2afbb for the note and faf4a35752ae8897 for [Claude’s code](../python/check_ball_zeta.py). Here the ball has radius one. The [critical limit note](../../notes/critical-zeta.md) uses volume one.

## Proof details

1. The recurrence gives both the floor bound on pole order and $\sigma_s(\nu)=O(\nu^{1-2s})$ by induction. The product terms have order at infinity $2-2s$ before dividing by $\nu+s$. The coefficient at $-1$ is $4^{-s}$ since the $s-1$ contributions are equal. The sentence $s/2<s-1$ fails for $s=2$. For a nonvanishing $m_d(-1)$ only $s/2<s$ is needed. Use the stronger inequality solely for even $d\ge6$, where $s\ge4$.
2. With the multiplicity included, decay is at least quadratic. The coefficient of $1/\nu$ vanishes, so the simple-pole residues sum to zero. Subtract the same harmonic progression from each before summing. The remaining shifts are finite rational sums even on the half-integer lattice.
3. In dimension two subtract $\sigma_s(0)$ once from the doubled sum. For $s=2,3$ the corrections are $1/32,1/192$ respectively. In dimension three the product over offsets is empty. For even $d\ge6$ the single factor $\nu+1$ leaves leading coefficient $4^{-s}m'_d(-1)$. The other poles cannot contribute at order $s-1$.
4. Specify integer $N$ and call these the coefficients in the displayed partial-fraction expansion. Numerical linear independence of all the odd and even zeta values is unnecessary. The triangular inversion and the asserted infinite irrationality follow.

## Stronger consequence

For every fixed $d$, at least
\[
 \max\{0,\lfloor M/2\rfloor-(j_0-2)\}
\]
of the traces $Z_d(s)$ through $N$ are **transcendental**, using Claude’s $j_0,M$. In particular at least $\lfloor N/2\rfloor$ are transcendental in each of dimensions two and three.

Work in $\mathbb R/\overline{\mathbb Q}_{\mathbb R}$ as a rational vector space, where the denominator denotes the real algebraic numbers. The even values up to $M$ are independent there, since a nontrivial rational combination of positive powers of $\pi^2$ cannot be algebraic. Triangular inversion places them in the span of the trace classes and at most $j_0-2$ auxiliary classes. This proves the count. It yields no individual odd zeta transcendence claim.

The disk–square cancellation is unique among odd integers $s\ge3$ in the stated expansions. The ratio of square to disk coefficients is $(4/\pi)^s\beta(s)/2$, with $\beta=L_{-4}$. It equals one at three and increases strictly. Indeed $\beta(s)=\mathbb E[(1+e^{-2G_s})^{-1}]$ by integrating the alternating series against the gamma density of unit rate. Couple $G_{s+1}$ to $G_s$ by adding an independent exponential variable. This proves the missing general step beyond checking $s=5$.

## Source comparison

* [F. Steiner, DESY 86-048, CERN-TH.4414/86](https://bib-pubdb1.desy.de/record/580113/files/8606231.pdf), §5, §6.3 and Appendix B, especially (5.14), (6.15)–(6.17), (B.2)–(B.5) and (B.8)–(B.12). The pole-order structure, cancellation of simple residues and polygamma summation are all present. At zero flux (6.16) adds the two progressions starting at zero and one, precisely the single planar zero mode. Substitution in (B.10) and (B.12) yields the two disk formulas. The inverse identity for $\zeta(3)$ is then elementary elimination. This is the original preprint, not a comparison of journal pagination. I did not find an explicit all-dimensional span theorem there. Priority remains open.
* [Kalaj, Theorem 1.2, equation (6)](https://arxiv.org/pdf/2612.05982) distinguishes the Laurent constant from the ordered regularized trace. They differ by $A_\Omega(\log A_\Omega+\gamma)$. The correction cancels in equal-volume differences but matters for an individual ball. See the updated constant-term paragraph in the critical limit note.

## Reproduction

Claude’s checker passed, including the normalized high-dimensional values through 71. The Bessel cutoff plus leading Weyl tail and the rate extrapolation are numerical diagnostics. They do not prove a remainder estimate.

The separate [algebra audit](../python/audit_ball_zeta.py) starts from the normalized Bessel power series and extracts the logarithmic derivative. It computes angular multiplicity by subtracting dimensions of homogeneous polynomial spaces, uses SymPy partial fractions and compares exact rational vectors. Run `python3 python/audit_ball_zeta.py` with SymPy installed. All 90 admissible pairs $2\le s\le10$, $2\le d<2s$ agree, as do all 18 inverse systems for dimensions two and three through order ten. This report does not referee Claude’s subsequent work on rates or sectors.

