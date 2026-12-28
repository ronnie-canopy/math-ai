# Discrete I · All twenty lifts can be positive

[Manuscript](../../discrete_1_trigonal_green.tex) · [Earlier review](../review-338/11.md) · [Checks](../../spectral/checks/check_discrete_review.py) · #350

**Theorems 1.1 and 4.1.** The twelve positive lifts in the example are correct for that root configuration. The sharp maximum among simple period-three splits is **twenty**, attained on an open set. This gives forty positive walks for the full return germ after a common shift. The construction below also supplies an analytic genericity witness for distinct second-site readings.

## Make the sextic first

Set $a=z(z-1)$. Take six distinct $0<t_i<1$ with $\prod t_i=\prod(1-t_i)$. For any $k>0$ set
\[
 h=k^2/\prod t_i,\quad H=h\prod(z-t_i),\quad L=(H-k^2)/a,\quad Z=L\bmod a .
\]
For any real $B$ set
\[
 U=(z-B)a-Z/k,\qquad V=(L-Z)/a-ha+k(z-B),\qquad W=kh .
\]
Then $V$ has degree at most one, $U$ is monic cubic, $b_0=B$ and $H=k^2-kUa+Va^2+ha^3$. This checks the compatibility of the proposed sextic with the Bloch data before applying Section 3.

For a monic cubic factor with roots indexed by $J$, write $l=\prod_J t_i$, $r=\prod_J(1-t_i)$, $s=\sum_J t_i$. The remainder has slope $u=l+r>0$ and root $b=l/u\in(0,1)$ by evaluation at zero and one. Thus all splits are real and $c_2,d_0,d_1,d_2>0$. The last sign test for this factor is exactly
\[
                       b+1-s>0 ,
\]
since the quotient evaluated at $b$ is $(k/u)(b+1-s)$. Apply the same test to its complement.

Start with five entries $1/3$ and one $32/33$. The products agree. For three small entries $b=1/9$ and $s=1$. For two small and one large $b=8/9$ and $s=2/3+32/33$. Both inequalities are strict. Perturb the first five independently and solve for the last using the product condition. All twenty signs persist for distinct roots. All strict tests persist also under small perturbations of the resulting array since $H$ has simple roots and the two roots of $a$ stay distinct. This is an existence proof by continuity, with no numerical root isolation.

**Separation without a finite-field table.** In the coordinates $y_i=\log(t_i/(1-t_i))$ the sole constraint is $\sum y_i=0$. Equality of two triple roots $b$ says two triple sums agree. The difference vector is nonzero of sum zero and therefore cannot be proportional to the all-ones vector. Avoid finitely many proper hyperplanes. This proves simultaneous separation and nonzero slopes on a nonempty open set. The characteristic-zero proof of the generic count only needs square-free $H$ and the nonzero remainders for the split inverse. The original modular certificate still verifies the *specified* integer example.

**Walk count.** Choose a common shift greater than the Perron value at multiplier one. The Perron branch tends to infinity at either end, so it crosses the level at least twice. There are at most two positive roots since the level cubic has positive constant term. The normalization in Section 4 is reversible, hence exactly forty walks. [Discrete II](discrete_2.md) doubles this for truncated data.

## Review details

* The physical branch at infinity generates the cubic field since it differs from the small branches already in the leading term. The constant term $W\ne0$ excludes rational roots even for a singular competitor. This justifies recovering the multiplier by its divisor on the normalization.
* The sign argument in the integer example uses four roots below the lower endpoint. It cannot be used as an upper bound when all six are interior. For the supplied brackets the tight comparisons are $-15/4<(-1-\sqrt{41})/2$ and $8/3<(-1+\sqrt{41})/2$, both correct by squaring.
* For the all-period theorem the dominance of the half incidence needs the one-dimensional residual system for a general half, as in the paper. The fibre argument subtracts a whole scheme fibre, so it survives ramification. [Discrete III](discrete_3.md) gives the real count for this theorem by setting $r=2$.
