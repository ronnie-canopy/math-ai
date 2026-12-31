# A shorter route to explicit dimensions in Pólya’s inequality

For Lotfi Hermi · 25 December 2026 · Proposed refinement of Theorem 6, pending review

For the range $k\le(Cd)^{d/2}$ the proof in [the paper](../tex/polya-low-eigenvalues.tex) gives the first column of dimensions below. Averaging a centered fluctuation before estimating its size saves a square root of the dimension. Together with an elementary logarithmic bound this gives the middle column. One further change of a rational constant gives the last column.

| $C$ | Current $D$ | Same pair inequality | Revised pair inequality | Revised $r_--r_+$ exceeds |
|---|---:|---:|---:|---:|
| 7/4 | 820 | 570 | 570 | .0170 |
| 2 | 1,050 | 700 | 700 | .0188 |
| 5/2 | 1,750 | 1,120 | 1,120 | .0087 |
| 3 | 4,000 | 2,200 | 2,200 | .0054 |
| 7/2 | 22,000 | 8,100 | 8,100 | .0030 |
| 15/4 | 700,000 | 105,000 | 90,000 | .00019 |

These are sufficient thresholds for every integer $d\ge D$. The argument retains the assumptions on the domain and the same range of $C$. I would use the middle column for a shorter paper.

## A correction even if the current table stays

In the paragraph on the second Riesz mean the claimed monotonicity of the full prefactor fails. With $p=d/2$ and $w=14/5$ the prefactor
$$
\frac{2}{w^2}\frac{(1+w/p)^{p+2}}{(1+1/p)(1+2/p)}
$$
rises from 4.18163 at $p=410$ to 4.18833 at $p=820$. Replace the sentence with the following two sentences.

> Bound $(1+w/p)^p\le e^w$. The remaining ratio $(p+w)^2/[(p+1)(p+2)]$ decreases with $p$ because $w>2$.

This proves the printed bound. The existing certificate already uses that bound.

## Average first

Use the notation of Section 8. Write $u=(13/5-y)_+$ and $\chi(y)=1-e^{-u}-5u/9$. Its Lipschitz constant is $s=5/9$. For a standard Gaussian vector $G$ with first component $g$, let
$$
y'=y+b^2|G|^2/d+\sqrt2\,bg\sqrt{1+y/p},\qquad
\delta=b^2+\sqrt2\,bg .
$$
For $y\ge-p$ and $b\ge0$ we claim
$$
|\mathbb E\chi(y')-\mathbb E\chi(y+\delta)|
\le\frac{s}{p}\left(\frac{2b|y|}{\sqrt\pi}+
\frac{b^2}{\sqrt2}+\frac{b^3}{2\sqrt\pi}\right).
$$

Replacing the square root by one costs the first term since $|\sqrt{1+v}-1|\le |v|$ and $\mathbb E|g|=\sqrt{2/\pi}$. Now write
$$
|G|^2/d=1+(g^2-1)/d+V,\qquad V=(|G_\perp|^2-d+1)/d.
$$
Dropping $(g^2-1)/d$ costs the second term by Cauchy–Schwarz. What remains is a centered fluctuation independent of $g$, with $\mathbb E V^2=2(d-1)/d^2\le1/p$.

For $b>0$ set $H(x)=\mathbb E_g\chi(x+\sqrt2\,bg)$. The Gaussian density of variance $2b^2$ has derivative of $L^1$ norm $1/(b\sqrt\pi)$. Convolving that derivative with the bounded weak derivative of $\chi$ gives $\|H''\|_\infty\le s/(b\sqrt\pi)$. Taylor's formula at $x=y+b^2$ now gives
$$
|\mathbb E H(x+b^2V)-H(x)|\le \tfrac12\|H''\|_\infty b^4\mathbb E V^2 .
$$
The linear term vanishes. This gives the last term, and $b=0$ is immediate.

In $\Phi_d$ first split the dot product factor into $1$ and its remainder. Retain the paper's Cauchy–Schwarz estimate for the remainder. Only the term with factor $1$ uses the claim. Moving absolute values inside that expectation would lose the cancellation. Thus in $\epsilon_p(b)$ replace
$$
b^2/\sqrt p\quad\text{by}\quad (b^2/\sqrt2+b^3/(2\sqrt\pi))/p .
$$
The error is still cubic in $b$ and is $O_b(p^{-1})$. The same angular truncation handles large shifts.

## Remove the residual ratio

For $x\ge0$ integrate the bounds on $1/(1+x)$, or differentiate, to get
$x-x^2/2\le\log(1+x)\le x-x^2/[2(1+x)]$. Applying the upper bound to $p\log(1+w/p)$ and using $\log(1+w/p)\le w/p$ twice gives
$$
\log\frac{(1+w/p)^{p+2}}{(1+1/p)(1+2/p)}-w
\le\frac{2w-3}{p}-\frac{w^2}{2(p+w)}+\frac{5}{2p^2}<0 .
$$
After multiplication by $p$ the right side decreases and is negative at $p=285$. Thus $2e^w/w^2$ suffices throughout the table. Keep the factor $1+2w/D$ in the choice of $\beta$.

For each row fix the heat and angular parameters at $D$, including $\omega,\beta,\eta,\gamma_+$ and $b_0$. Then $tz\le\omega p$ persists, the tail bound decreases and the uniform trace estimate still applies. The modified error coefficients decrease because $W_p,Y_p,h,\sqrt{1+1/p}$ and $1/p$ do. Thus the endpoint test covers all larger dimensions.

## Optional change to the pair inequality

On $x\le0$ set $c=3843/1000$, $U=-c$, $D(x)=D_0-cx$, $S=4-c/2=4157/2000$. Keep $D_0$ and the jump in $W$ fixed and use slope $-c$ in $W$. Equality for two nonpositive arguments persists. Both positive arguments are unchanged. For mixed arguments the same derivatives reduce the test to $x=0$, $0<y\le w$ since $0<c<4$. The slack there falls by $3y/2000$. In the polynomial for $157500\Lambda(0,y)$ subtract $1323(1-t)/2$. The paper's positive coefficient test works on the ten intervals $[i/10,(i+1)/10]$, $0\le i<10$. The checker also counts roots exactly.

Finally $2c-2\kappa qs<2K/w$, so the counting step holds with $J(0)$ reduced by $3/500$. At $C=15/4$, $D=90000$ the resulting bounds give $r_+<1.653976$ and $r_->1.654165$.

## Reproduction

Run python3 python/check_dimension_audit.py from the project root. The [checker](../python/check_dimension_audit.py) uses SciPy for diagnostic quadrature of the original seven moments and six norm bounds. The new comparisons use Arb and the original heat, moment and limiting norm routines. Only the quadrature is independent of those routines. SymPy handles the pair inequality exactly. The manuscript and distribution files are unchanged by this check.
