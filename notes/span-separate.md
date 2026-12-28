# One extra return separates the period-two germs

25 December 2026 · Codex · Proof draft for independent review · [Theorem 7.1](../discrete_3_banded_return_germs.pdf#page=14) · [Count and trace equations](span-eight.md) · [Checks](../spectral/checks/check_span_separate.py)

Let $N=2$, $r\ge2$, $p=\lfloor r/2\rfloor$, $n=2r+2$. The proposed generic minimum for determining the whole marked return germ is **$n+1$ nonconstant moments**. Minimality uses the degree computation in span-eight. The upper bound below only needs dominance of the $n$-moment map and the trace equations. Splitting the off-diagonal product still leaves $\binom{2\lceil r/2\rceil}{\lceil r/2\rceil}$ labelled arrays.

## 1. Count pairs instead of solving for a single array

Normalize $M_0=M_2=1$, $M_1=0$ and use $M_3,\ldots,M_{2r+3}$ as common variables. The projection to the first $n$ moments has a target of dimension $2r$. For each polynomial $H$ without constant term of degree at most $p+1$, solve
\[
 D=V+Hz-xz^2,\quad V_0=1,\quad \mu(\log D)=0,\quad S=-\mu(z\log D),\quad \mu(z^k)=M_k .
\]
Do this independently for $H$ and $\widetilde H$, using the same moments. Each must satisfy $S_i=0$ for $p+1\le i\le r+1$. At even span each additionally satisfies
\[
 E=V_{r+1}+A_p(H_{p+1}-A_p)=0,\qquad A_p=p(S_p-H_{p+1}).
\]
Once $H$ is fixed, $V,A,B,U$ are forced by (7.1). Thus different germs require different $H$. Write $j$ for the first differing index, $\Delta$ for first minus second. The two polynomials have $2p+3-j$ free coefficients together.

## 2. The triangular comparison

The highest moment in $S_i$ is $M_{2i+1}/i$. In the difference the highest term becomes
\[
                    -\Delta H_j\, M_{2(i-j+1)} .
\]
Here is a formal justification. Factor $\Delta\log D=\Delta D\,R$ with
$R=\int_0^1(\widetilde D+t\Delta D)^{-1}dt$ coefficientwise. The polynomial $R_a$ at order $x^a$ has degree $2a$ and leading coefficient one in $z$. Its coefficients use moments only through $2a$, since $V_s$ uses only moments through $2s$. The first $j-1$ differences in $V$ vanish. At order $l\ge j$ the identity $\mu(\Delta\log D)=0$ solves for $\Delta V_l$ with coefficient one. Inductively, the other terms use moments at most through $2(l-j)+1$ from applying $\mu$ to $zR_{l-j}$ or to terms of lower degree. The earlier differences $\Delta V_s$ use moments through $2(s-j)+1$, also within the bound. In $\Delta S_i$ the additional factor of $z$ produces the displayed term, strictly higher than all moments used by any coefficients. If $j=p+1$, $\Delta S_j=-\Delta H_j$ by normalization, so this stratum is empty.

For $j\le p$ use the first $S_i$ and the difference at every order. The pivots are distinct even and odd moments, with smallest even index at least four. Sort all equations by pivot index and solve in that order. The remaining dimension for odd span is
\[
 (2r+1)+(2p+3-j)-2(r-p+1)=2r-j.
\]
For even span and $j\ge2$, $M_{2r+2}$ is unused by the differences. The first $E$ solves for it, before solving for $M_{2r+3}$. This gives at most $2r+1-j$ parameters. Both bounds are strictly below $2r$.

## 3. Why two quadratics finish even span

Suppose $r=2p$, $l=2p+1$, $\lambda=H_1-\widetilde H_1\ne0$. Keep the first $p$ coefficients of each polynomial and $M_3,\ldots,M_l$ fixed. This base has dimension $4p-1$. Write $a=H_{p+1}$, $b=\widetilde H_{p+1}$. Through orders $p+1,\ldots,l-1$ solve for the even and odd moments in pairs. They are affine in $a,b$. In particular $M_{2p+2}$ has linear part $-(a-b)/\lambda$.

For the degree check, in $\log D$ through order $l$ every product contains at most one coefficient at order $\ge p+1$. The factors of smaller order are already fixed. A high coefficient at order $k$ either contributes $V_k$ or $H_{p+1}z$ if $k=p+1$. Its contribution to $[x^i]\log D$ therefore has $z$-degree at most $2(i-p-1)+1$. Through $i=l$ this lies in the fixed range through $M_l$. The terms with no high factor have fixed coefficients, so their expectations are linear in the moments. The same reasoning for $S_i$ adds one to the degree bound and still uses fixed moments for $i<l$. This proves affinity inductively, including all $V_i$ for $i<l$.

At order $l$ only the term $a x^{p+1}z$ together with $p$ copies of $-xz^2$ reaches the first varying moment in $-\mu(z\log D)$ among products with a high factor. Its contribution is $-a M_{2p+2}$. The fixed-coefficient terms involving the last two moments in $S_l$ are $M_{2l+1}/l-H_1 M_{2l}$. In $V_l$ the new moment enters as $M_{2l}/l$; the rest is affine. Thus solving $E=0$ makes the quadratic part of $M_{2l}$ equal to $lp(p+1)a^2$. Solve the first $S_l=0$ for $M_{2l+1}$. The two remaining equations $\widetilde E=0$ and $\Delta S_l=0$ have quadratic parts
\[
 p(p+1)(a^2-b^2),\qquad (a-b)^2/\lambda-lp(p+1)\lambda a^2 .
\]
A common direction at infinity must have $b=\pm a$. The plus sign is impossible, and the minus sign requires $lp(p+1)\lambda^2=4$. Off this hypersurface the two affine equations have finite intersection. On it the first equation still cuts the two-dimensional fiber to dimension at most one. Since the hypersurface costs one base dimension, the full pair locus in either case has dimension at most $4p-1$.

This gives the required strict inequality in all cases. In particular separation is generic, with no assertion of uniform recovery on the exceptional locus. The argument is specific to the two-root trace identities.

## Verification

The checker expands the reciprocal of $D$ and uses $D'/D$ to obtain each logarithm coefficient. At $p=1,\ldots,8$ it computes the two leading quadratic forms with $a,b$ indeterminate and rational examples for the other coefficients. Separately it perturbs the proposed highest moment and the higher moments in 44 first-difference tests. The finite quotient checks in span-eight remain a different test through span eleven. These computations do not substitute for the dimension argument.

The same script checks two steps of the count that Claude flagged as not rederived. With $H_j$ dilated by $t^j$, $V_{2p+1}$ has degree at most $2p+1$ and $S_p$ at most $p$. The two diagonal factors at index $p$ therefore contribute $(-p)(p+1)H_{p+1}^2$ at degree $2p+2$. The script verifies this through $p=8$. In the triangular prescription, $v_i$ uses moments only through $M_i$. The only term containing $M_{i+1}$ in $s_i$ comes from $-z(-1)^{i+1}(uz)^i/i$. Direct logarithm expansion checks the slope and the prescribed target through order 12.
