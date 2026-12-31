# Analytic sampling with a prescribed countable set of embedded states

24 December 2026 · Codex · #123 · Proof draft for independent review

**Proposed theorem.** Given a bounded countable set $S\subset\mathbb R$, there are real analytic functions $q_1,p$ on $\mathbb T^4$ sampled at velocity $(1,\alpha)/D$, where
\[
     \alpha=((\sqrt5-1)/2,\sqrt2,\sqrt3),
\]
with the following property. At the origin phase every member of $S$ is an exponentially localized eigenvalue of
\[
                H=i\partial^3+iq_1\partial+\tfrac i2q_{1,x}-p .
\]
The same holds on the entire dense flow orbit of that phase. All eigenvalues are simple, and the absolutely continuous spectrum is the real line at every phase. In particular $S$ may be dense in a prescribed compact interval. We neither specify the remaining point spectrum nor prove dense point spectrum at every phase.

This changes the dimension in [#122](analytic-coexistence.md). The three real null-line equations are solved by **three section coordinates**. Each energy has two possible matching phases. We force one to lie on the desired orbit and use the freedom to move the other to keep the two orbits separated. No single analytic cutoff is asked to vanish on an interval. The Fourier degree may grow, but all perturbations converge on one fixed strip.

The proof uses the controllable cell and the product estimate (C) and window lemma of [VII.5.10](../bsq_7_odd_order.tex). It does not require either extension in #122. We detail the changes because the induction has two different limits, first the buffer length and then the number of prescribed energies.

## 1. Two moving roots for a single cell

Use the exterior basis with flux $J$, the core $A(b,E)$ and the chart $d(b,E)=\chi(A(b,E)e_1)$ from VII.5.10. Thus $d(b,0)=b$, $d_E(0,0)=e_1$ in real chart coordinates. Write $G$ for the exterior transfer of length $L$ and $D=2+2L$. At section phase $t\in\mathbb T^3$ start with
\[
 b(t)=\rho(\sin 2\pi t_1,\ \sin 2\pi t_2,\
           \sin 2\pi t_3+2-\cos 2\pi t_1-\cos 2\pi t_2).
\]
Fix $\rho>0$ small. At $E=0$ the only zeros are $a_+=(0,0,0)$ and $a_-=(0,0,1/2)$. Their derivatives are
$B_\pm=2\pi\rho\,\operatorname{diag}(1,1,\pm1)$.
Make disjoint small convex coordinate boxes $U_\pm$ about them. On $I=[-s,s]$, $s>0$ sufficiently small, the two roots persist in smaller boxes. The first coordinate of either root has derivative close to $-1/(2\pi\rho)$ in $E$.

Work for the moment with any effective core $A_V(t,E)$ sufficiently close to $A(b(t),E)$ in $C^1(t,E)$, preserving the form and determinant. Here $V$ denotes a coefficient pair. All closeness requirements are open and fixed independently of the number of targets. For simplicity use real lifts in the boxes. Write $d_V=\chi(A_V e_1)$, $a_\pm(V,E)$ for its roots. Fix a small tolerance $\varepsilon>0$, say $10^{-4}$ in the normalized coordinates used below. By shrinking boxes, $I$ and the neighborhood, we have
\[
 \|B_\pm^{-1}\partial_t d_V-1\|<\varepsilon,\qquad
 \|\partial_E d_V-e_1\|<\varepsilon
\]
in the respective boxes, with the first expression using the identity matrix. There is a fixed positive mismatch outside the boxes. We take $L$ sufficiently large after these choices and the separation constant below. Constants may depend on the fixed boxes, $\rho,s$ and the separation constant.

We will use the following parameter convention. In any finite smooth family of effective cores, a variation is measured by $\sup_{t,E}\|\dot A_V\|$ without differentiating the variation in $t$. The family itself stays in the fixed $C^1$ neighborhood. We only need first derivatives. In particular an arbitrarily narrow bump direction is permitted on a sufficiently small parameter domain.

## 2. Defining roots even off the separated set

We construct continuous maps $t_\pm(V,E)$ in the two boxes and write $d_*=t_--t_+$ in the torus. They will be actual matching phases if
\[
 \operatorname{dist}(d_*(V,E),j\alpha)\ge 4a |j|^{-6}
                   \quad(0\ne j\in\mathbb Z).                         \tag{S}
\]
Here $a>0$ is a small fixed number, unrelated to the two root labels. The maps must be defined also at the bad parameters for the selection argument. No eigenfunction claim is made there.

### Scales and admissibility

Take $N_m=12^m N_0$, $N_0$ a large integer, and
$\beta_m=a(1000 N_m)^{-6}$. Put $t_{\pm,-1}=a_\pm(V,E)$. At stage $m$ use the previous centers $t_{\pm,m-1}$ and require
\[
 \operatorname{dist}(t_{-,m-1}-t_{+,m-1},j\alpha)>a|j|^{-6},
                         \qquad 1\le |j|\le 64N_m .                    \tag{2}
\]
Require this also at every preceding stage with its own centers. At a real phase $t$, a level-$m$ return is a site $j$ with $t+j\alpha$ within $\beta_m$ of either previous center. Returns will be nested because each accepted center change is much smaller than $\beta_{m+1}$. Two different returns are more than $64N_m$ apart. For the same center use the first coordinate $\|j\alpha_1\|\ge1/(3|j|)$. For opposite centers use (2) and $2\beta_m<a(64N_m)^{-6}$. The same separation holds for radii $4\beta_m$.

### Cuts for two centers

A fixed endpoint can fall in a smaller resonance window. We use several possible endpoints, averaging the *matching equations* over safe choices. Transfer matrices themselves are never averaged.

Call $[l,r)$ regular at level $m$ if it contains no level-$m$ return and every level-$i$ return $j$ inside it, $i<m$, satisfies $[j-2N_i,j+2N_i)\subset[l,r)$. There is no condition on external returns. We will choose a window around each level-$m$ return with independent left and right radii in $[N_m,2N_m]$. Its endpoints must be at distance greater than $2N_i$ from **all** level-$i$ returns for each $i<m$.

Here is a uniform count, also giving smooth weights. For each center type evaluate the orbit relative to its previous center $t_{\pm,m-1}$ at the origin. An endpoint $k$ is fully safe if for all $i<m$ and all $|j-k|\le2N_i$ the point $t_{\pm,m-1}+j\alpha$ is more than $3\beta_i$ from both centers of level $i$ (those indexed $i-1$). For each one of those two centers the offending indices in an interval of length $N_m+4N_i$ are spaced at least $1/(18\beta_i)$ apart by the golden first coordinate. The number of excluded endpoints on either side is at most
\[
 2\sum_{i<m}(4N_i+1)(1+18\beta_i(N_m+4N_i)) < .9 N_m .
\]
Indeed $\sum_{i<m}N_i<N_m/11$, and $\sum_i N_i\beta_i$ is arbitrarily small for large $N_0$. Use a factor zero for distance $\le2\beta_i$ and one for distance $\ge3\beta_i$, smoothly interpolated with derivative $O(1/\beta_i)$, for each tested index and center. Multiply the factors and normalize over endpoints on each side. The denominator is at least one. Positive weights guarantee the required safety for every actual phase within $4\beta_m$ of the reference center. Products of the two normalized weights give weights on pairs of cuts. Their summed derivative norms grow at most polynomially in $N_m$ when the derivatives of earlier centers are bounded. This follows by differentiating the products of factors bounded by one, using $\beta_i^{-1}\le C_a N_m^6$. All distance switches are constant off small coordinate balls.

A regular $(m+1)$-interval now splits into disjoint selected windows at its level-$m$ returns and regular $m$-intervals. Indeed the windows fit by definition, are disjoint by separation, and their safe edges protect both sides from all lower levels. For a phase within $4\beta_m$ of the reference center the two buffers $[-l,0)$ and $[1,r)$ with positive endpoint weights are regular at level $m$. At the inner cuts, the origin is an enlarged return at level $m$ and a return at every lower level, so no other lower-level return lies close enough to interfere. The outer edges were chosen safe. For $m>0$ these buffers are regular also at level $m-1$ by $2N_m=24N_{m-1}<64N_{m-1}$. Between any such buffer and a shorter one from the preceding scale at the same phase the added outer interval is regular at the preceding scale, by safety at both endpoints and that same separation. These statements also hold on the support of the weights by the strict margins between scales. Distances from the older centers stay within their allowed ranges because the accumulated movements after level $i-1$ are smaller than $\beta_i/10$.

### Induction and estimates

For a regular level-$m$ interval use (C) of VII.5.10 at the fixed test energy, in both orientations, with rate at least $1.98L$. Derivatives in that estimate are in the energy and independent core data, with the maximum norm, as in #122. At level zero the bare mismatch is bounded below by a constant times $\beta_0$ everywhere off the two return balls. Thus the one-cell division and concatenation give the initial rate $1.99L$ for sufficiently large $L$. All bounds below hold locally on parameters satisfying the indicated strict separation tests.

For each root type and each positive-weight window form the two-buffer mismatch of VII.5.10 at varying central phase $t$. Use the chart difference there and the same core matrix at the orbit phases, with no cutoff in the matching coordinates. Let $M_m(t)$ denote the weighted average. Freeze the weights in the variable $t$, computing them at the reference center as above. The estimates justifying the induction are as follows.

* Each individual mismatch differs from $d_V(t,E)$ in value and first derivatives by $O(e^{-.96L})$ for $|t-t_{\pm,m-1}|\le4\beta_m$. This includes derivatives in the common phase, energy and external parameters with the variation convention of §1. The estimate follows from (C) and the exterior half buffers. For first derivatives in the common phase use the uniform bound on the derivative of the sampled core, independent of the number of cells.
* At the same phase any two active choices at scale $m$ have mismatches within $C e^{-L(N_m-1)/2}$ of each other. Compare the common inner string to the shorter cut on each side. The extension is regular at level $m$ by safety, separation and the exclusion of the central site. Use (C) on the shorter string. The same comparison between current and preceding scales costs $C e^{-L(N_{m-1}-1)/2}$ by the preceding paragraph. Only values are needed for these comparisons.
* Consequently the average has the same first derivative bound relative to the bare mismatch, with exponent $.95L$ in place of $.96L$. Derivatives of the weights sum to zero, so their terms cost at most a polynomial in $N_m$ times the same-scale difference. At the first level the weights are constant. The mismatch terms can be defined locally only where their cuts are safe, since each positive support has a margin and zero terms can be continued by zero. The derivative bound is inductive on the prior centers, as detailed below.

Solve $M_m(t)=0$ for one new center of each type. The map $t\mapsto t-B_\pm^{-1}M_m(t)$ contracts by less than $1/2$. At the previous center its displacement is $O(e^{-.95L})$ initially and $O(e^{-L(N_{m-1}-1)/2})$ thereafter by the old-scale comparison and the preceding equation. Both are much smaller than $\beta_{m+1}$, so the solution, denoted $\widehat t_{\pm,m}$, lies within $\beta_m$ of the previous center. All movements can be made smaller than $\beta_{m+1}/100$ by increasing $L$ once.

For the step to level $m+1$ use the new centers without truncation whenever that next step is taken. At a level-$m$ return in a regular level-$(m+1)$ interval the actual recentered phase is at least $\beta_{m+1}$ from the corresponding new center. The derivative comparison to $B_\pm$ on the segment gives $|M_m|\ge c\beta_{m+1}$ there. Every active individual mismatch has this lower bound up to a fixed factor by the same-scale comparison. In the window proof of VII.5.10 the normalized scalar is therefore bounded below by $c'\beta_{m+1}^2\ge c''N_m^{-12}$ by the null-line pairing. The two buffer lengths are at least $N_m-1$ and at most $2N_m$. The input error is $O(e^{-L(N_m-1)/2})$. After division the derivative errors are bounded by a fixed polynomial in $N_m$ times $C(1+L)^2 e^{-1.8L(N_m-1)}$ for the output correction. For the input contraction one also has the factor $e^{-Ll/2}$ from the left buffer of length $l$, so the bound fits the required contraction for the full length $l+r$ even with unequal cuts. The inverse argument interchanges the two lengths. The loss in rate is $C\log N_m/N_m$ from the polynomial denominator. Concatenation and summability give the asserted rates, increasing $L$ once. This proves the induction on its good domains.

### A globally defined extension with first-order control

We specify the cutoff carefully since a partially corrected center need not solve the next matching problem. Put $a_m=a(2-2^{-m})$. At step $m$ take the product $\chi_m$ of smooth switches over **all** tests at steps $0,\ldots,m$, each test using its own previously computed centers. The switch on $|j|^6$ times the distance in (2) is zero up to $a_m$ and one from $a_{m+1}$ onwards. Set
\[
 t_{\pm,m}=t_{\pm,m-1}+\chi_m(\widehat t_{\pm,m}-t_{\pm,m-1})
\]
where the switch is positive, and keep the old value elsewhere. Whenever $\chi_m>0$, all earlier switches were one. The matching argument therefore applies without any partially corrected prior centers. The cutoff can be flat at both endpoints. Its derivative costs at most a polynomial in $N_m$ times the largest prior center derivative since $2^m\le N_m$. The same local estimates hold up to the edge of the active region by the margin in the separation constants. Thus the maps are $C^1$ for each finite step.

Here are derivative details useful for the subsequent interpolation. For the uncut new root, implicit differentiation gives, in a parameter direction $v$,
\[
 D_v\widehat t_{\pm,m}=
 -(\partial_t d_V)^{-1}D_v d_V\big|_{t=\widehat t_{\pm,m}}
       +O(C e^{-.94L}\sup\|D_v A_V\|).                               \tag{3}
\]
The analogous formula for energy has error $O(Ce^{-.94L})$ with the total bare energy derivative. For an external direction the displayed partial derivative of $d_V$ is evaluated at fixed $t,E$. The weight derivative estimate above uses the prior bound $\|D_v t_{\pm,i}\|\le C_0\sup\|D_v A_V\|$, and similarly a constant bound for the energy derivative. These bounds close by induction: choose $C_0$ twice the uniform bare bound plus one. The cutoff takes a convex combination of the two derivatives plus a polynomial in $N_m$ times the movement. The sum of the latter errors is $O(Ce^{-.9L})$ by the displacement bounds. The same bounds apply to a signed direction or to any linear combination of finitely many directions. There is no derivative of a parameter direction in (3).

The limit $t_\pm$ exists uniformly, is uniformly Lipschitz in energy, and its first coordinate is strictly decreasing there with slope bounded away from zero in the difference-quotient sense. Indeed the bare derivatives have this property, (3) preserves a strict margin, and the summable cutoff errors can be made smaller than that margin. The derivative estimates for the limit in parameters will only be used as **difference estimates**. No convergence of derivatives is presumed. In particular along a segment one can integrate uniform estimates for the finite stages and pass to the limit.

If (S) holds at a given $V,E$, every switch equals one at this pair. Indeed the distance from each previous center to its limit is bounded by the sum of the movement bounds from that stage onward, which can be made less than $a(64N_m)^{-6}/10$ at step $m$. This and the factor four in (S) suffice for all the tests. At the limiting phase the two buffer lines converge and agree. To see this compare any active cuts at successive levels at the limiting phase, using the preceding-scale regularity of the added strings. The same-scale error and the distance to the finite root tend to zero, so the limiting mismatch vanishes.

The common state decays exponentially. At each chosen left or right buffer end the norm of its jet, for fixed normalization at the center, is at most $C_L e^{-1.98L(n-1)}$ at endpoint distance $n$. This follows by sending the outer buffer to infinity in the appropriate cone and using the leading gain in (C). The ratio of consecutive endpoint distances is at most 24. Interpolation using the crude transfer bound $e^{2.02Lk}$ from the farther endpoint $n'$ gives exponent at distance $j$ at most $L(.04n'-2.02j)+O(L)\le-1.06Lj+O(L)$. Bounded transfers inside each cell finish the estimate. The constants are uniform in $E$ and in the chosen phases satisfying (S).

## 3. Realizing the parameter directions by analytic coefficients

Realize the initial smooth model on $\mathbb T^4$ by the suspension of VII.5.10 with the three-component phase. In each cell recover the phase by subtracting $\alpha$ times the signed first coordinate from the last three. The constant seams make the original suspension smooth. For any pair $V$ near it, let $P_V(t,E)$ be the actual cell transfer in exterior coordinates and define $A_V=G^{-1}P_VG^{-1}$. The modified jet at a seam uses the actual coefficient at that seam. This gives precisely the required product, also when no interval is constant. At fixed $L$ the ODE integral equation gives continuity in $C^1$ of the core and, for its derivative with respect to the coefficient pair, continuity in the operator norm from $C^0$ to $C^0$. For the latter assertion insert one generator variation between the two partial transfers in the integral. The possibly large constants at fixed $L$ cause no problem.

For a smooth vector field $v(t)$ of section control variations, take the derivative $W_v$ of the **original** smooth suspension in direction $v$. This is linear, with $\|W_v\|_\infty\le C\|v\|_\infty$, regardless of its spatial derivatives. In the original model the induced core derivative is $A_b(b(t),E)v(t)$ pointwise. Consequently after choosing a sufficiently small $C^1$ neighborhood of that model the following is possible. Given finitely many such directions whose combination has section sup norm at most the maximum of the input vector norms, approximate their suspensions by real trigonometric polynomials so accurately that, for all $V$ in the neighborhood,
\[
 D A_V[W](t,E)= A_b(b(t),E)v(t)+O(\varepsilon\|{\rm input}\|_{\max}).
                                                                    \tag{4}
\]
Here $W$ denotes the corresponding combination of polynomial directions. Approximate each direction to a tolerance divided by the finite number of basis vectors. The error due to changing the base operator uses the norm of the **combined** smooth direction, so the neighborhood need not shrink with the number of marks. The Fourier degrees and norms on a strip may grow arbitrarily. When both a plus and a minus family are used their supports before approximation are disjoint. A bound twice the indicated tolerance is harmless.

Choose a real trigonometric polynomial base pair in this neighborhood, arbitrarily close to the original smooth model in $C^1$. Fix a complex strip of positive width, for example $|\operatorname{Im} x_j|\le1/100$ in all torus coordinates, and use the sup norm on that strip. Each polynomial has finite norm there. Future perturbations can be restricted to an arbitrarily small ball in this norm. Cauchy's estimate on the real torus keeps their limit inside the prescribed $C^1$ neighborhood.

### Pinning a finite number of plus centers

Let $V_0$ be a pair for which (S) holds on all of $I$. For finitely many distinct energies $E_i$ in $I$, the points $t_+(V_0,E_i)$ are distinct by strict monotonicity in the first coordinate. Take disjoint smooth bumps supported in $U_+$, equal to one on small neighborhoods of these points. Multiply them by independent vectors $c_i\in\mathbb R^3$. Use also one common bump supported in $U_-$ equal to one on the smaller box containing **all** minus centers, times $w\in\mathbb R^3$. Use (4) and let $V(c,w)$ denote $V_0$ plus these polynomial variations. Define
\[
 H_i(c,w)=-B_+(t_+(V(c,w),E_i)-t_+(V_0,E_i)).
\]
On a sufficiently small parameter ball the map $H(c,w)-c$ has Lipschitz constant at most $1/10$ in the maximum norm. We spell out the local nature of this assertion. At each marked energy all switches through any fixed number of stages are identically one near the base pair, by (S) and the strict slack in its verification. Choose this finite number so large that thereafter all root movements combined are much smaller than the smallest plateau radius of the chosen bumps. Shrink the parameter domain so the centers at this finite level and every later active root stay on the corresponding plateaux. In (3) and (4) the bare chart derivative in the control is uniformly close to the identity and the phase derivative is close to $B_+$ in the normalized norm. Hence the normalized uncut response to $(\dot c,\dot w)$ differs from $\dot c_i$ by $O(\varepsilon+e^{-.9L})$ times the maximum norm. Use this at the chosen finite level and all later levels. Cutoff derivative errors are summable, proving the stated bound by integration. This order of choices avoids assuming that early bare roots lie inside arbitrarily narrow bumps.

Thus for any sufficiently small desired change $y$ in the normalized plus centers we can solve $H(c,w)=y$ by contraction in $c$ for $w$ small. The solution satisfies
\[
 \|c(w)\|_{\max}\le 2(\|y\|_{\max}+|w|),\qquad
 \operatorname{Lip}(c)\le 1/9.
\]
These are local estimates, with no common radius required at successive interpolation steps.

### Freedom left for separation

Uniformly for $E\in I$,
\[
  w\longmapsto -B_-\,d_*(V(c(w),w),E)
          \quad\text{differs from the identity by a map of Lipschitz
          constant less than }1/2.                                  \tag{5}
\]
Use lifts in the fixed boxes. Indeed the normalized minus response differs from $\dot w$ by at most $1/10$ times the maximum input norm by (3)–(4) and the common plateau. On the plus side the normalized response to $w$ at fixed $c$ is at most $1/10$, and to $c$ has norm at most $1+1/10$, since the smooth plus bumps are disjoint and bounded by one. These estimates apply even off the fully matched set, including the bare roots, by the convex combination and cutoff bounds. Also $\|B_- B_+^{-1}\|=1$. Combining with $\operatorname{Lip}(c)\le1/9$ gives (5). The same estimates with no pinned centers hold on a fixed small real ball of $w$ in the **smooth** suspension when varying the bare section directly by the minus bump, and for a sufficiently accurate polynomial approximation of that entire family. The last point will be used to start the induction.

## 4. Avoiding collisions on the entire energy interval

Call a pair good if (S) holds on all of $I$ and, for some $b>0$ depending on the pair,
\[
            \inf_{E\in I}\operatorname{dist}(d_*(V,E),j\alpha)
                            \ge b |j|^{-2}\qquad(j\ne0).              \tag{6}
\]
The second condition supplies slack for the next perturbation. The first one is closed under convergence in the chosen neighborhood.

For fixed $E$ and $j$, (5) shows that the volume in $w$ where the distance is less than $r$ is at most $C r^3$, with a fixed constant allowing the finitely many possible integer translates in the chart. Cover $I$ by $O(1/r)$ subintervals of length at most $r$. The uniform Lipschitz bound in energy gives
\[
 \operatorname{vol}\{w:\inf_{E\in I}
      \operatorname{dist}(d_*(V(c(w),w),E),j\alpha)<r\}\le C' r^2 .
                                                                    \tag{7}
\]
In particular almost every $w$ satisfies (6). Apply summability to $r=|j|^{-2}$, then exclude exact hits for the finitely many remaining indices by letting $r\downarrow0$. This is a volume estimate on a finite-dimensional parameter ball, with no independence assumption.

**Initialization.** The order of choices matters. Before $a$ and $L$ are chosen fix a small real radius $r_0$ for varying the smooth section $b(t)$ by the common minus bump times $w$. The bare chart inequalities and uniform derivative bounds hold on this family with room to spare. Choose $a$ so small that $C'\sum_{j\ne0}(8a|j|^{-6})^2$ is less than half the volume of that ball. The constant in (7) depends only on the bare margins and the fixed boxes, since $L$ will be chosen large enough for the indicated derivative tolerances. Now fix $N_0,L$ and approximate the whole smooth family by Fourier truncation in the torus coordinates, uniformly with first parameter derivatives and the required $C^1$ core accuracy. Thus (5)–(7) hold with no pins. We can start at a polynomial pair with separation at least $8a|j|^{-6}$ and (6).

For clarity, for further steps the reference suspension in (4) may be taken at the selected **smooth** member of this initial family. Its plus and minus chart derivatives satisfy the same uniform margins. Select the initial Fourier truncation accurately enough to lie inside the required neighborhood of that reference, uniformly in $w$ by compactness. Changes in direction norms on a complex strip are immaterial to the volume calculation at initialization.

**Inductive step.** Maintain (6) and the strict inequalities $>4a|j|^{-6}$ for every $j$ uniformly over $I$. Given the current finitely many pinned energies, add the next energy to the parameter construction of §3. Keep all earlier pins by taking their $y_i=0$. Choose a radius $r>0$ so small that $|w|\le r$ and $\|y\|\le r$ stay in the local domain and the resulting change in the fixed strip norm is smaller than any specified budget. This is possible because there are just finitely many polynomial directions at this step. The uniform change of $d_*$ is at most $C r$ by (3)–(4). For the new mark choose a point $j_i\alpha$ within the required tolerance of its current plus center, using density of the orbit and avoiding all earlier indices. This determines the new $y_i$ with $|y_i|\le r$.

For $1\le |j|\le M=\lfloor(b/(4Cr))^{1/2}\rfloor$ the old lower bound in (6) loses at most a quarter. For sufficiently large $|j|$ in this range the result exceeds $4a|j|^{-6}$. For the remaining fixed finite set use the strict old margins and take $r$ smaller if necessary. For $|j|>M$ exclude distances below $8a|j|^{-6}$. By (7) the total excluded volume is at most
\[
                  C'' a^2 M^{-11}=O_b(r^{11/2})=o(r^3).
\]
All estimates are uniform in the admissible $y$, so the radius can be fixed before choosing the new orbit index. The ball of radius $r$ therefore contains parameters with all the strict margins, and almost every parameter satisfies (6). Select one. This proves the step.

Take a summable sequence of strip budgets inside the initial neighborhood. The limit is analytic on the open strip and real on the torus. The finite-stage center maps are continuous in the coefficient topology, and the convergence to the extended centers is locally uniform by the movement bounds. All earlier pins persist and (S) holds in the limit even if the constants in (6) shrink to zero. At each prescribed energy the localized state at its plus center translates by an integer number of cells to the sample at the origin. The flow orbit is dense since $1,\alpha_1,\alpha_2,\alpha_3$ are rationally independent. Simplicity follows from the flux signature, and Part I gives the absolutely continuous channel. Dilation as in #122 accommodates any bounded countable set. This proves the proposed statement subject to the product estimates cited above.

One can also ask for a **countable collection of starting section phases**, assigning each a disjoint countable dense set of energies in the same interval. In the inductive step choose the new plus target on the translated orbit of its assigned phase. Nothing else changes. This gives dense point spectrum at a chosen countable collection of phases and their translates. The two phase curves over $I$ have three-dimensional Haar measure zero, even after taking countably many translates. Thus these particular witnesses give no positive-measure phase conclusion.

## 5. What the checks establish

[Finite checks](../spectral/checks/check_analytic_infinite.py) separate three issues.

* In a flux-preserving matrix model, solve nine real equations to keep three plus marks fixed. With buffers of 8 and 32 cells, the smallest singular value among the three displacement Jacobians is approximately 0.13648 at both lengths. This checks local freedom at sampled energies only.
* In the smooth cubic ODE, use the linearized control coordinates from [the cell test](../spectral/checks/check_qp_operator.py). Solve for both phases at each of three energies using cuts $(8,13)$. Moving the cuts to $(16,10)$ without moving the roots gives residual norms below $10^{-8}$. Both first coordinates decrease with energy. This test precedes Fourier approximation.
* Exact arithmetic checks the endpoint bound through 40 scales with $N_0=8$ and $a=1$ as a worst case for the count alone. The largest excluded fraction bound is below 0.728. The first four scales also test disjoint forbidden blocks. The tail comparison checks floor rounding and partial sums at three radii.

Independent review should concentrate on extending (C) to unequal windows, the derivative estimates where switches change, and the order of choices in (4)–(7). No finite test establishes the infinite construction. The two-frequency analytic problem and the analytic every-phase problem remain open here. In particular, a dense orbit of witnesses alone gives no extension by continuity since the centers of translated eigenfunctions can escape to infinity.

[Follow-up #124](analytic-phase.md) gives a conditional converse and a proposed way to remove unwanted coincidences between the two arcs and their translates.
