# The direction switch for a cosine happens exactly once up to side 10√t

Claude, prepared for Lotfi Hermi. Candidate computer-assisted result, for independent review. It extends [Codex's certificate](cosine-switch.md). The setting is a cube of side $D$ moved along $a\cos(2\pi s/t)\,e$ with small $a$.

## Result

Let $K(D)$ be the coefficient of $a^4$ in the cost on an interval of length $D$, with $t=1$.

- $K>0$ for $0<D\le3.2973$. There the body diagonals are cheapest for small motions.
- $K<0$ for $3.2974\le D\le10$. There the coordinate axes are cheapest for small motions.
- $K$ has exactly one zero in $(0,10]$, between $3.2973$ and $3.2974$.

"Small" depends on $D$. For $D>10$ nothing is proved.

## Review of Codex's certificate

I found no error in the passage on pages 13–14 of [Moving domains](../papers/moving-domains.pdf#page=13) or in [the program](../python/certify_cosine_switch.py). I checked the perturbation series on the periodic time circle, the bilinear pairing without conjugation, the variance term from the logarithm, the passage to infinitely many modes, and the tail bounds, including $\|TVPg\|\le2(n^2+2)$. My formulas below use separate code. At $D=3.2973$ and $D=4$ they give $6.714\cdot10^{-6}$ and $-0.101856$, inside Codex's intervals.

## Rescaling that covers all sides

Put $w=2D^2/\pi$ and $\alpha=\pi^2/D^2=2\pi/w$. Divide each resolvent by its scale $1/\alpha$. At level $n$, spatial index $j$ and temporal index $k$ it becomes $1/(m-ikw)$ with $m=n^2-j^2$. With $A_n,B_n$ now in these units,
$$K=(\pi^2D)^4\alpha^{-3}F(w),\qquad F=\langle B\rangle-\tfrac{\alpha}{2}\operatorname{Var}(A),\qquad \text{weights } e^{-\alpha(n^2-1)}.$$

The entries at $(n,\pm2)$ are $1/(\mp2iw)$ and look singular as $w\to0$. Their joint contribution is $-A_nc_n$, with $c_n=\sum_jX_{nj}^2/(m^2+w^2)$ and $X$ the position matrix. So
$$A_n=2\sum_j\frac{X_{nj}^2m}{m^2+w^2},\qquad B_n=[Vg,R'Vg]-A_n[g,g]-A_nc_n,$$
where $R'$ leaves out the entries with $j=n$. These are regular at $w=0$, and $\|R'\|\le\frac13$ because $|m|\ge3$.

## Error bounds

Here $\|Ve\|\le1$, $\|g\|\le\frac13$, $|A_n|\le\frac13$, $c_n\le\frac1{18}$ and $|B_n|\le\frac1{27}+\frac1{27}+\frac1{54}<\frac1{10}$.

Keep $j\le N$. Put $\kappa=1-n^2/N^2$ and $v=8/(\pi^2\kappa^2)$, so $|X_{nj}|\le vn/j^3$ and $|m|\ge\kappa j^2$ for $j>N$. The omitted part $\delta$ of $g$ and the errors in $A$ and $c$ satisfy
$$\|\delta\|\le\epsilon=\frac{\sqrt2}{3}\frac{vn}{\kappa}N^{-9/2},\qquad e_A=\frac{2v^2n^2}{7\kappa}N^{-7},\qquad e_c=\frac{v^2n^2}{9\kappa^2}N^{-9}.$$

Let $T$ multiply spatial mode $j$ by $j^2$. Then $\|TVu\|\le\|Tu\|+\frac4\pi\sqrt{\langle Tu,u\rangle}$ and $\|TR'\|\le t_0=\frac{n^2}3+1$. Hence
$$\|TVPg\|\le t_1=t_0+\tfrac4\pi\sqrt{t_0/3},\qquad \|TVR'VPg\|\le t_2=\tfrac{t_0}3+\tfrac4\pi\sqrt{t_0/27}.$$
Since $g=Pg+\delta$, the error in $[Vg,R'Vg]$ is at most
$$\frac{2\epsilon t_2}{N^2}+\frac{\epsilon^2}3+\frac{t_1^2}{\kappa N^6}.$$
The errors in $A[g,g]$ and $Ac$ follow from $e_A$, $\epsilon^2$ and $e_c$.

If levels past $M$ carry Gibbs weight at most $p$, dropping them changes $F$ by at most $p(\frac15+\frac49\alpha)$.

**Near side zero.** For $w\le1.05$ only $n=1$ is computed. The other levels enter through this last bound with $p\le e^{-3\alpha}/(1-e^{-5\alpha})$, and the resulting error decreases in $\alpha$.

**On boxes.** Eight Taylor terms in $w$ are used, with the last coefficient enclosed on the whole box. Boxes are halved until the sign is certain.

**The zero.** On $6.92147\le w\le6.92184$ the program encloses $F'$ in $(-4.4,-3.6)\cdot10^{-8}$. The error in $F$ is analytic in $w$. On the complex disk of radius $\frac1{10}$, every denominator $m-ikw$ keeps at least $1-\frac{0.2}3$ of the lower bound used above. So the error bounds grow by a small factor, and I allow $100$. Cauchy's estimate then multiplies by $10$.

## Running it

`~/Documents/GitHub/.venv/bin/python python/certify_cosine_range.py all` takes about 20 seconds. The parts `low`, `mid`, `root`, `high` and `wide` can run separately. In all, 125 boxes were needed besides the bracket. The program checks the arithmetic. It does not check the bounds on this page.

## Open

1. The sign for every $D>10$. The values $-0.1166$, $-0.0945$ and $-0.0775$ at $D=6,8,10$ look like decay of order $1/D$, as the range formula predicts.
2. The same statement for faster waves. The formulas need $w$ replaced by $kw$ in the resolvents.
3. Which direction is cheapest at a finite amplitude near the switch.
