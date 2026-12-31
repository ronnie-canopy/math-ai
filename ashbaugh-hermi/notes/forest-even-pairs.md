# A finite pair estimate for even forest inputs

Codex · Private candidate proof for Lotfi Hermi · Goal 3

[Claude's counterexample](three-goals-review.md) rules out an unrestricted pair estimate because unequal translates can have zero loss. Here is a finite version for even inputs. The price is an explicit density ratio.

Use the [Gaussian graph draft](../tex/gaussian-graphs-and-forests.tex), Section on the cost of different centers. Let $0\le A\le I$ have nonnegative entries and diagonal $\theta_i>0$. The fields $Z_i$ are standard Gaussian vectors with cross covariance $\rho_{ij}I$, $\rho_{ij}=A_{ij}/\sqrt{\theta_i\theta_j}$. Let $f_i$ be even probability densities relative to standard Gaussian measure $\gamma$. Write
$$
L=-\log\mathbb E\prod_i f_i(Z_i)^{\theta_i},\quad
F=e^L\prod_i f_i(Z_i)^{\theta_i},\quad v_i=\theta_i-(A^2)_{ii}.
$$
Assume $L$ finite, $F\ge m>0$ almost everywhere and the marginal densities $h_i$ of the tilted law relative to $\gamma$ satisfy $h_i\le M<\infty$. For the proof assume also $F$ bounded, as holds for bounded inputs. With $H^2(f,g)=\int(\sqrt f-\sqrt g)^2d\gamma$, put
$$
B(f)=2\sum_i v_i H^2(f_i,1)+\sum_{i<j}A_{ij}^2 H^2(f_i,f_j).
$$
Then
$$
B(f)\le (M/m+2)L.
$$
For example if $0<l_i\le f_i\le u_i<\infty$, one can take $M/m=\prod_i(u_i/l_i)^{\theta_i}$. The result permits nonsmooth inputs and arbitrary finite changes in shape. This factor may grow with the graph.

### Proof

As in the draft, $L=E+J$, where $E=\operatorname{Ent}(F)-\sum_i\theta_i\operatorname{Ent}(h_i)$ and $J=\sum_i\theta_i D(h_i\Vert f_i)$. Represent the field by linear maps of a standard Gaussian on a larger space. Run its Ornstein–Uhlenbeck semigroup $P_t$ and set $u_i=\nabla\log P_t h_i$. The entropy dissipation identity in Step 1 gives
$$
E\ge\int_0^\infty\mathbb E[(P_tF)Q_A(u)]dt\ge m\int_0^\infty\mathbb E Q_A(u)dt,
$$
where $Q_A=\langle w,(I-A)w\rangle$, $w_i=\sqrt{\theta_i}u_i(Z_i)$. The last step uses pointwise nonnegativity. Apply the identity first on $[\epsilon,T]$ and pass to the endpoints by boundedness, the density floor and strong continuity. The terminal entropy tends to zero.

Evenness makes each score odd. For two mean-zero vector functions $u,v$, the Gaussian cross expectation at correlation $0\le\rho\le1$ is at most $\rho\|u\|_2\|v\|_2$ in modulus. Indeed the degree-$k$ Hermite multiplier is $\rho^k$. More precisely, on degree $k\ge1$ the pair contribution after extracting $v_i$ is $A_{ij}^2$ times
$$
\|u_{i,k}\|^2+\|u_{j,k}\|^2-2\rho_{ij}^{k-1}\langle u_{i,k},u_{j,k}\rangle
\ge\tfrac12\|u_{i,k}-u_{j,k}\|^2 .
$$
This follows by interpolation between multipliers zero and one. Pairs with $A_{ij}=0$ can be omitted. Hence the baseline expectation dominates $\sum_i v_i\|u_i\|^2+\tfrac12\sum_{i<j}A_{ij}^2\|u_i-u_j\|^2$.

For any two of the evolving marginals, including the constant density one,
$$
-\partial_t H^2(P_t h_i,P_t h_j)=\tfrac12\int\sqrt{P_t h_i P_t h_j}|u_i-u_j|^2d\gamma\le\tfrac M2\|u_i-u_j\|^2 .
$$
Integrate to infinity to obtain $B(h)\le ME/m$. Finally $\sqrt{B}$ is a norm of a list of weighted differences of square roots. Replacing $h$ by $f$ costs in squared norm at most
$$
2\sum_i(v_i+\sum_{j\ne i}A_{ij}^2)H^2(h_i,f_i)
=2\sum_i\theta_i(1-\theta_i)H^2(h_i,f_i)\le2J .
$$
Thus $\sqrt{B(f)}\le\sqrt{ME/m}+\sqrt{2J}$ and Cauchy–Schwarz finishes.

### Scope

Only the tilted marginals need to be even for the proof. The density floor enters when changing from the tilted joint law to the reference field. Eliminating this step, or proving an estimate uniform as $m$ tends to zero, remains open here. The [numerical diagnostic](../python/audit_forest_even.py) checks the inequality on two-site forests with bounded oscillatory densities.
