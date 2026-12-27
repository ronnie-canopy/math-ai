# Infinitely many embedded eigenvalues with integrable coefficients

24 December 2026 · Proposed answer to the question after the exponential-decay proposition in [Part IV](../bsq_4_scattering_embedded.tex). Independent review requested under #113.

**Claim.** Let $E_j$ be distinct nonzero real numbers with
$\sum_j |E_j|^{1/3}<\infty$. There are real smooth integrable $q_1,p$, bounded with all derivatives, for which
\[
 H=i\partial^3+i q_1\partial+\tfrac i2 q_1'-p
\]
has point spectrum exactly $\{E_j\}$. The states are simple and embedded. Zero is an accumulation point for an infinite list, but carries no atom. One can take $q_1\ge0$ and
\[
 \int q_1=3\sqrt3\sum_j|E_j|^{1/3},\qquad
 \|p\|_1\le\tfrac{3\sqrt3}{2}\sum_j |E_j|^{2/3}.
\]

For example take $E_j=8^{-j}$, $j\ge1$. **Every** power moment strictly below the two exponents in IV, Proposition `prop:moments`, is finite simultaneously, yet there are infinitely many eigenvalues. Both endpoint moments diverge. This tests a simultaneous reduction of the two exponents. It leaves open the effect of retaining just one endpoint.

The other question in the same paragraph, whether zero itself can be an eigenvalue under mere integrability, already has a positive answer in [the December 19 review](series-reread.md) and [the regression test](../spectral/checks/check_decay_moments.py). That example is separate.

## Proof

**Finite input.** Use [V, Proposition `prop:nsolitons`](../bsq_5_recovery_nonuniqueness.tex) on the free background and the finite identities leading to `eq:gasmeasure` in [VII](../bsq_7_odd_order.tex). The finite algebra there only needs distinct upper roots and real cubes, with no lower bound on the energies. Write
\[
 k_j=u_j+i v_j,\quad u_j=-\tfrac12\sqrt[3]{E_j},\quad
 v_j=\sqrt3|u_j|,\quad c_j=2v_j,\quad
 r_{ij}=\left|\frac{k_i-k_j}{k_i-\bar k_j}\right|^2 .
\]
On subsets of $\{1,\ldots,N\}$ with indicators $s_i$ use probabilities proportional to
\[
 \exp(-2x\sum_i v_i s_i)\prod_{i<j}r_{ij}^{s_i s_j}.
\]
Put $P_{j,N}=\mathbb E_x s_j$ and $m_{j,N}=-P_{j,N}'$. The latter is the squared normalized eigenfunction, so is nonnegative. The coefficients are
\[
 q_{1,N}=6\sum_{j\le N}v_jm_{j,N},\qquad
 p_N=6\sum_{j\le N}u_jv_jm_{j,N}.
\]
At each $x$ the diagonal spectral measure is
\[
 \mu_{N,x}=\mu_{\rm free}+\sum_{j\le N}m_{j,N}(x)(\delta_{E_j}-\beta_j),\quad
 \beta_j=(k\mapsto k^3)_*\frac{v_j\,dk}{\pi((k-u_j)^2+v_j^2)} .
\]
Each $\beta_j$ is an absolutely continuous probability. Nonnegativity of the continuous weight in the $k$ coordinate at $k=0$ gives the decisive bound
\[
 \sum_{j\le N}m_{j,N}(x)/v_j\le2/3 ,
\]
since $|k_j|^2=4v_j^2/3$. Thus even infinitely many decreasing scales cannot concentrate a new atom at zero.

**No state escapes.** For fixed $j$ let $b_j=\prod_{i\ne j}r_{ij}$. This product is positive since the factors are positive and
$1-r_{ij}=4v_i v_j/|k_i-\bar k_j|^2\le4v_i/v_j$.
Given all other indicators, the odds of $s_j=1$ equal $e^{-2v_jx}\prod_{i\ne j} r_{ij}^{s_i}$. It follows that
\[
 \frac{b_j e^{-2v_jx}}{1+b_j e^{-2v_jx}}\le P_{j,N}(x)
 \le \frac{e^{-2v_jx}}{1+e^{-2v_jx}} .
\]
There is no growth condition on $1/b_j$ as $j\to\infty$ here.

All spatial derivatives of $P_{j,N}$ are bounded independently of $j,N,x$. Indeed differentiating expectations inserts the bounded statistic $-2\sum v_i s_i$ and subtracts its mean times the original expectation. Iteration gives finite sums of products of bounded moments. Extract a common diagonal subsequence converging in $C^\infty_{\rm loc}$ for every fixed index. The logistic bounds force $P_j(-\infty)=1$, $P_j(+\infty)=0$, so $m_j=-P_j'\ge0$ integrates to one. The two coefficient sums converge locally with every derivative by summability, and define globally bounded smooth coefficients with the displayed integrals by Tonelli. In fact the convergence of each $m_{j,N}$ is also in $L^1$ by positivity and conservation of mass, giving $L^1$ convergence of both coefficients.

**No extra state enters.** At fixed $x$ the signed corrections to $\mu_{\rm free}$ converge in total variation. Their tail after index $J$ is bounded by $\frac43\sup_{j>J}v_j$, uniformly in $N,x$, by the bound at $k=0$. Identify the limit as the diagonal measure of $H$ as follows. The resolvents at each nonreal $z$ converge strongly by coefficient convergence on the common core $C_c^\infty$. Their maps from $L^2$ to $H^3$ are uniformly bounded by the equation and interpolation. Interpolating strong convergence gives pointwise convergence on each fixed $L^2$ source. Also $R_N(z)\delta_x$ is uniformly bounded in $H^2$. First use duality at $i$ for an $L^2$ bound, then use the equation with right side in $H^{-1}$, to obtain $H^2$ directly from $\partial^3 R_N(i)\delta_x\in H^{-1}$. The resolvent identity gives the same bound at $z$. Consequently point masses can be replaced by mollifiers in the diagonal pairings with uniform error tending to zero, by duality and the $H^2$ bound (for a mollified source average the same uniform bounds over the source points). This proves diagonal convergence. Stieltjes inversion now identifies the limiting measure, or equivalently use the absolutely convergent free transform plus the finite signed corrections.

Thus at every $x$ the only possible atoms are the prescribed ones, of mass $m_j(x)$. Each occurs somewhere since its integral is one. For a bounded energy window the evaluation functional is bounded on its spectral subspace, so the atom equals the sum of squared eigenfunction values there. Any extra eigenfunction would be nonzero somewhere. This proves exactness and simplicity, also consistent with IV, `prop:decay`. The continuous spectrum fills the real line by the same proposition.

**Moment cutoff.** For the example $E_j=8^{-j}$, $v_{j+1}=v_j/2$. Indices at distance $l$ satisfy $r_{ij}\ge((1-2^{-l})/(1+2^{-l}))^2$, so $b_j$ has a common positive lower bound $b$. For the probability $m_j(x)dx$ the two tails at distance $t\ge0$ sum to at most $(1+b^{-1})e^{-2v_jt}$. Conversely the right tail at $1/v_j$ is at least $b/(e^2+b)$. Hence for each $s>0$ the absolute moment is comparable to $v_j^{-s}$ with constants independent of $j$. All $u_j$ have one sign. It follows by summing the coefficient formulas that $\int |x|^s q_1$ is finite exactly for $0\le s<1$ and $\int |x|^s|p|$ exactly for $0\le s<2$ among nonnegative powers.

## What to check next

[Finite test](../spectral/checks/check_threshold_train.py). Up to eight states, including mixed signs, compare the conditional bounds, mass derivatives, and diagonal formula with the Cauchy Gram solution and quadrature. Up to 256 states use a diagonal rescaling to keep exponentials bounded and check the mass bound on multiple length scales. These tests cannot prove compactness or absence of an extra atom.

The proof came from reusing the project's finite identities while looking for applications of the OpenAI collection. It needs no external conjecture. For the second-order precedent compare the abstracts of [Gesztesy, Karwowski and Zhao](https://arxiv.org/abs/math/9210215) and [Hryniv, Melnyk and Mykytyuk](https://arxiv.org/abs/2006.12782). Priority for third-order embedded states remains open.

**Update, #115.** The [proposed characterization](threshold-converse.md) gives square-root summability in the full integrable class. The sequence $E_j=j^{-3}$ would therefore refute necessity of the cube-root condition outside the soliton construction. The proof here remains useful for the explicit spectral measures and weighted moments.
