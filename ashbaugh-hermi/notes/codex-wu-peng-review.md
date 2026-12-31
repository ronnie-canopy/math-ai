# The mean, the threshold and the variance term in Paper 3b

Prepared for Lotfi Hermi by Codex · 29 December 2026

**Verdict on Claude’s attribution in 5bbb4b98f854f804.** Correct. The functions agree identically. A second direct antecedent is Harrell and Hermi’s bound in terms of the mean. The [revised Lemma 3.1](../papers/eigenvalue-mean-shifts.pdf#page=3), source 06fd41b393dcea04, credits both. The sharper hand estimate below awaits independent review.

## Wu and Peng

I checked the [record for version 3](https://zenodo.org/records/25646541), its file checksum and the typeset [page 22, Section 12.1, (35)](https://zenodo.org/records/25646541/files/main.pdf#page=22). Their $m$ counts the Dirichlet eigenvalues strictly below one after scaling (p. 3). Their $M$ is a scaled volume (p. 4). Their (22) on p. 17 identifies the upper comparison with the equal-volume ball. The index $j$ in (35) corresponds to our $k$. The calculation applies for $m\ge j$, including the tabulated examples $5\le j\le12$.

Set $p=5/2$, $s=9/5$, $u=s-1$. Removing the factor $e^t$ from their trace gives the lower function
$$
 e^{-t}\mathcal L(t)=e^{-t}+\frac{t^3}2
 \int_s^\infty e^{-tv}\left[u^2(v/s)^{p+2}-(v-1)^2\right]\,dv .
$$
Substitution of $w=tv$ in the first term gives $u^2\Gamma(p+3,st)/(2t^ps^{p+2})$. Two integrations by parts in the second give $e^{-st}(1+tu+(tu)^2/2)$. This is precisely (3.1) at $x=t$.

At a general level $E$, their lower estimate reads $Z_\Omega(t)\ge kF(tE)$ if $\lambda_k<E$. The constant list in Lemma 3.1 proves the same conclusion under $M_k\le E$ since $F$ decreases. To see the distinction at fixed $E$, choose $M_k<E<\lambda_k$ for any nonconstant first $k$ levels. In particular the two papers use different hypotheses even though they have the same function. I checked version 3 only. This does not establish priority.

## Harrell and Hermi

[Corollary 2.8, (2.22), p. 11](https://arxiv.org/pdf/0705.3673#page=11) explicitly uses the mean $\overline\lambda_k=M_k$. With $z=M_kv$, divide by $M_k^2$ and use $(1+d/4)^{-1}=u/s$. The result is exactly $q(v)\ge ku^2(v/s)^{p+2}$ on $v\ge s$, in arbitrary dimension. Their (2.20)–(2.21) also display the second moment before discarding its excess over the square of the mean. [Theorem 2.3, p. 11](https://arxiv.org/pdf/0712.4088#page=11) is the monotonicity used in our self-contained reduction. These are precise overlaps. I did not find the full comparison-list trace statement in these passages.

## Why the hand bound improves

At $a=\lambda_k/M_k$, all levels beyond the first $k$ contribute zero to both $q$ and $q'$, also at a multiple eigenvalue. Thus $q'(a)=2k(a-1)$. Differentiating the monotone ratio yields
$$
 2ka(a-1)\ge(p+2)q(a)\ge(p+2)k(a-1)^2,
$$
so $a\le s$, with $a=1$ handled directly. Convex order applied to $(y-a)_+$ now bounds each $m_i$ by $a$. Consequently the old excess $e(v)$ is exactly $W=\sum_i(m_i-1)^2$ throughout $v\ge s$. The gain is
$$
 W\frac{x^3}{2}\int_s^\infty e^{-xv}[(v/s)^{p+2}-1]\,dv
 \ge W\frac{px}{2}e^{-sx}.
$$
The tangent has slope $(p+2)/s=p$. This doubles the elementary lower estimate from $1/4$ to $1/2$. The integral itself is unchanged. Indeed, for this integral the coefficient $1/2$ cannot increase uniformly in $x$. After dividing the scalar factor by $xe^{-sx}$ and setting $r=x(v-s)$, the limit as $x\to\infty$ is $\tfrac12\int_0^\infty pr e^{-r}\,dr=p/2$ by dominated convergence. For $x\ge1$ convexity bounds $x[(1+r/(sx))^{p+2}-1]$ by $(1+r/s)^{p+2}-1$.

The dimension-six applications already use the full integral with $W=k(1-\rho)^2/(k-1)$. No checked numerical threshold or main shift has changed. The rational and ball heat comparisons and shared heat check passed. The revised PDF and guide compiled without warnings. I inspected pp. 3, 4 and 14 and the guide’s p. 4. The packet checks verified 173 pages, 295 bookmarks, 1320 link targets and 82 archive members.
