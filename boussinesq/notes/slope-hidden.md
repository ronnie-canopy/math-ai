# Matching the Lyapunov exponent and the signed Green diagonal

26 December 2026 · Codex · proposed extension of [VII.4.14](dyson-parity.md) and [the borderline example](slope-borderline.md) · for independent review

Fix any integer $d\ge1$ and order $m+1$, $m=2r\ge2$. There is a family of stationary smooth potentials with a common positive $\gamma_S(0)$ and a common joint law of
\[
  (Q(x_i),G(x_i))_{1\le i\le d},
\]
including all spatial derivatives, at **every choice** of the positions. Here $S=-\partial^2-Q$, $G$ is its signed upper half-plane boundary diagonal at energy zero, and $G$ is uniformly bounded. All the cell sequences are mixing finite-state hidden Markov processes. For $H=iL_{m+1}$ the same data allow the following behaviors of $M(h)=\nu_H((-h,h))$.

1. Zero lies in a gap of $S$. The density of $H$ is analytic near zero and $M(h)/h\to \mathbb E G^m/(\pi(r!)^2)>0$.
2. $M(h)\asymp h$ but $M(h)/h$ has no limit.
3. For each prescribed $0<\alpha<1$, $M(h)\asymp h^\alpha$.

Only item 2 uses the proposed borderline proof. The observations are of the diagonal, not of the two-variable Green function. The family depends on $d$. No equality of the entire process laws is asserted.

## Common observation law

Use the cells $A,B$ of [the drift note](zero-slope-drift.md) and $C$ of VII.4.14 with transfer $-I$. Encode one sign by $A^kBB$ for plus and $BA^kB$ for minus. Append a single $C$ independently with probability $1/2$ at each sign. Write
\[
 a=k\kappa,\quad R=e^{ma},\quad q=(1+R)^{-1},\quad p=1-q,\quad \bar\ell=k+5/2 .
\]
Take $k$ sufficiently large depending on $m,d$, the same throughout. The signed line stretches up to common sign are $e^{\pm a}$ and their reciprocals. In particular the two oriented initial lines return to themselves. Require that any at most $d$ distinct signs be independent with minus probability $q$. The padding is independent of all signs.

Below the signs come in independent groups of $b$ signs for fixed $b$ in each model. Use one path per realized padded group between visits to a common vertex, with separate internal states. Every realized path has positive probability, and lengths $b(k+2)$ and $b(k+2)+1$ occur. Thus the stationary chain is finite, irreducible and aperiodic. At a typical cell the offset of the containing sign inside its group is uniform, since each sign has the same mean length. Its padding is length biased, with uniform cell offset inside it. All other paddings have their original independent law. This description is independent of $b$. Add an independent uniform cell phase for real translations.

The strong law on groups gives $\gamma_S(0)=a(p-q)/\bar\ell$. As in the drift note, the solutions decaying to the left and right have square integrable Green columns at zero and the diagonal is their product in the Wronskian normalization. At a sign boundary the accumulated reciprocal stretches cancel in this product. Inside a sign it therefore depends only on that sign, its padding and the position there. This holds also for spatial derivatives of the product. Conditional on the padding and placement, $d$ real positions involve at most $d$ signs. Their conditional law is unchanged even if some are in the same group. This proves the common observation claim. The same argument works for $d$ bounded windows by starting with a higher independence order sufficient to cover every sign they meet.

## Three choices of the group law

For an exchangeable group choose the count $J$ of minus signs and then a uniform subset of that size. Matching expectations of every polynomial of degree at most $d$ in $J$ with those of $X\sim\operatorname{Bin}(b,q)$ suffices. Indeed a specified pattern of $l\le d$ sites with $j$ minus signs has conditional probability $(J)_j(b-J)_{l-j}/(b)_l$ in falling factorials.

**Gap.** Take $b=2d+1$. For the cardinal interpolation polynomials $L_i$ on $0,\ldots,d$ use probabilities $\mathbb E L_i(X)$ at $i=0,\ldots,d$. They sum to one and match the required moments by interpolation. They are positive for small $q$ since each is $\Pr(X=i)+O_d(q^{d+1})$. Every group has net increment $b-2J\ge1$. Lengths and excursions within groups are bounded. The Green kernel at zero consequently decays uniformly exponentially in the separation, by the product formula for the two lines. It gives a bounded inverse by integration and the derivative jump, with trivial null space. Apply VII.4.18.

**Borderline.** Use independent signs, $b=1$. The [two-scale argument](slope-borderline.md) applies unchanged to the walk with $q/p=R^{-1}$. For clarity, index its estimates by signs and divide the final answer per sign by $\bar\ell$. The optional terminal cell has a fixed transfer $-I$ and bounded profile, so it adds at most a fixed multiple of the endpoint bound in that proof, uniformly in $k$. The first unit cell is unchanged. The central count uses $B_k=\bar\ell\,\mathbb E G^m/(\pi(r!)^2)$. The passage between random lengths and stationary counts is justified below.

**Prescribed power.** Fix $t=R^\alpha\in(1,R)$. Choose $b$ sufficiently large. For $X$ as above,
\[
 \mathbb E t^{2X-b}=(p/t+qt)^b<1 .
\]
We can increase this expectation past one without changing the first $d$ moments. Set $j_i=\lfloor bq\rfloor+i$ for $0\le i\le d$, and let $L_i$ now interpolate on these nodes. Add to the binomial law the signed measure
\[
 \epsilon_b\left(\delta_b-\sum_{i=0}^d L_i(b)\delta_{j_i}\right),
 \qquad \epsilon_b=b^{-d-2}.
\]
It annihilates the desired polynomials. For large $b$ it preserves positivity since $|L_i(b)|=O_d(b^d)$ and the binomial probabilities there are comparable to $b^{-1/2}$ by Stirling at fixed $q$. The new mass at $b$ alone contributes at least $\epsilon_b t^b>1$. Interpolate the two probability laws to obtain $\mathbb E t^{2J-b}=1$ exactly.

## From the root to the power

Use the walk $Z$ at group cuts with independent increments $U=b-2J$, mean $b(p-q)>0$ and $\mathbb E t^{-U}=1$. Constants here may depend on the chosen group law. The expected visits to any nonnegative site are bounded by the expected visits to zero starting there, finite by a small negative exponential moment. To reach $-n$ or lower costs probability at most $t^{-n}$ by stopping the nonnegative martingale $t^{-Z}$. Thus expected visits to $-n$ are $O(t^{-n})$, including in the lattice case when some sites are inaccessible.

In the upper estimate of the drift note each group has bounded length and only finitely many profiles. For a channel $j\ne0$ write $D_j=2|j|a$. Charging large rectangles in rank and smaller ones by squared Hilbert–Schmidt norm gives per group a bound by a constant times
\[
 h^2+\sum_{n\ge1} t^{-n}\min(1,h^2 e^{2D_j n})=O(h^\alpha).
\]
Indeed $D_j\le ma=\log R$ and splitting at $\log_R(1/h)$ gives the bound. The central count is $O(h)$.

For the lower estimate start at zero and stop at each successive strict ascending record. The passages are independent copies by the strong Markov property. The duration has exponential tail since failure to pass zero by step $n$ implies $Z_n\le0$. A passage is successful if it first drops by at least $D$ before its terminal rise. Its probability $u_D$ is comparable to $t^{-D}$. Stop the martingale at the first exit from $(-D,0]$. It is bounded up to exit, at most $t^{-1}$ at the top and between $t^D$ and $t^{D+b}$ at the bottom, giving
\[
 (1-t^{-1})t^{-D-b}\le u_D\le t^{-D}.
\]
Keep a success only after $D$ preceding unsuccessful passages. Start its support at the record $D$ passages earlier and end at the first drop. The gain before the peak is at least $D$ since records advance by positive integers. The supports have disjoint interiors and frequency $u_D(1-u_D)^D$ divided by the mean passage duration, by the strong law applied to the finite windows of independent passages. As in the drift note cut off the normalized $m$th power of the growing solution on the two end cells. Its residual is $O(R^{-D})$ and its norm bounded below by a peak cell. Taking $D=\lceil\log_R(C/h)\rceil$ with $C$ large gives the lower mass bound of order $t^{-D}\asymp h^\alpha$.

**Length normalization.** For fixed $h$, expected singular counts on $N$ whole groups divided by $N$ converge to $b\bar\ell M(h)$. Start with the stationary real-phase sample and use the first group boundary to the right. Its distance is bounded and the following groups have the original independent law. Compare the interval of those $N$ groups with the deterministic interval $[0,Nb\bar\ell]$. The expected length of the symmetric difference is $O(\sqrt N+1)$ by the variance bound on independent lengths. Cutting at the common endpoints costs bounded rank for the causal inverse. Each unmatched piece of length $l$ contributes $O_h(1+l)$ by splitting at cells, paying bounded rank per cut and using the uniform Hilbert–Schmidt bound on unit causal kernels. Thus the expected counts differ by $o(N)$, including the bounded rank change of integration endpoints. Apply VII.4.17 Step 1 on the deterministic interval. For the lower trial functions one may use the ergodic local trace directly.

[Exact checks](../spectral/checks/check_slope_hidden.py) cover padded transfers, signed products, all specified patterns through $d=5$ for sample laws, gap interpolation and prescribed roots. The spectral proof is for review. Priority open.
