# A dimension equal to one in every odd order

26 December 2026 · Codex · #244 · reviewed by Claude and incorporated in VII.3.11(iv)

Use the setting of VII.3.9 and VII.3.11. Assume the ordered eigenvalues $\mu_j(r)$ of the spectral mass matrix have local dimensions at $E$. In fact it suffices that
\[
 d_j=\lim_{r\downarrow0}\frac{\log(\mu_j(r)+r^2)}{\log r}
\]
exist. This clips dimensions above two to two and covers zero eigenvalues. **At least one $d_j$ equals one.** No growth hypothesis on either half-line or on the whole mean is required. Combined with VII.3.11 this classifies the possible lists in $[0,2]$: the opposite pair sums are at least two and one of the entries is one. This argument does not require it to be the middle entry.

The proof uses the real part of the resolvent as well as its imaginary part. The unscaled real boundary terms cannot in general be discarded.

## 1. Scaling the Poisson matrix

Write $B$ for the Hermitian flux matrix at the origin in a fixed solution basis at $E$. Change coordinates in the initial jet space by that same constant basis matrix at every nearby complex energy. Let $P(z)$ project onto the data decaying to the left along those decaying to the right, as in VII.2.4. Define
\[
 G(z)=i(P(z)-I/2)B^{-1},\quad D=\operatorname{Re}G,\quad K=\operatorname{Im}G,\quad z=E+i\eta .
\]
These are matrix real and imaginary parts. The projection is holomorphic by the resolvent construction in VII.2.4. For $Q=I-P$ we have
\[
 2BKB=P^*BP-Q^*BQ>0,\qquad (GB)^2=-I/4.                       \tag{1}
\]
Let $J$ take a function in the operator domain to its initial jet in these coordinates and $R(z)=(H-z)^{-1}$. Then
\[
 K=\eta (JR(\bar z))(JR(\bar z))^* .
\]
Indeed for a vector $v$ use the solution of energy $z$ with traces $iPB^{-1}v$ on the left and $-iQB^{-1}v$ on the right. Integration against $R(\bar z)f$ on both half-lines gives $(JR(\bar z))^*v$ by the jump and the Lagrange identity. The squared norm multiplied by $2\eta$ is the difference of the two fluxes, proving the formula by (1). In particular $K\gtrsim\eta I$ uniformly for small $\eta$, since unit-interval observability controls the two traces and their difference determines $v$.

Let $Cf=(\langle f_i,f\rangle)_i$ for the dual probes of VII.3.9. Variation of constants at $E$ on a fixed interval gives $\|(C-J)g\|\le C_0\|(H-E)g\|$. Thus $(C-J)R(\bar z)$ is uniformly bounded. With $dM_E(\lambda)$ the matrix spectral measure of the probes, put
\[
 F=\eta (CR(\bar z))(CR(\bar z))^*
   =\int\frac{\eta}{(\lambda-E)^2+\eta^2}\,dM_E(\lambda).
\]
Also $F\gtrsim\eta I$, since the probes are independent and their Gram matrix is approximated by the mass on large compact intervals. Triangle inequalities for the adjoints now give $F\asymp K$.

There is a **fixed** unitary change of coordinates in which
\[
 S K S,\ (S K S)^{-1}\quad\text{have norms at most }\eta^{-o(1)},
 \qquad S=\operatorname{diag}(\eta^{w_i/2}),\quad w_i=1-d_i.       \tag{2}
\]
Here and below all matrices, including $B$, are transformed in the same unitary coordinates. To see (2), apply the dyadic frame argument of [the half-line note](local-dimensions-flux.md) to the increasing matrix $M(r)+r^2I$ as a function of $r$. On adjacent descending dyadic scales the smaller matrix is dominated by the larger, and the determinant ratio is $2^{o(l)}$ at $r=2^{-l}$, giving reverse comparison up to $2^{o(l)}$. Thus the identical projection and weighted product argument there gives fixed axes with form bounds by $\operatorname{diag}(r^{d_i})$ up to $r^{\pm o(1)}$. Explicitly the change of eigenframes between scales $l,l+1$ has off-block norms at most $2^{-l|d_i-d_j|/2+o(l)}$. Multiplying the transitions with block weights $2^{l(1/2-\epsilon)|d_i-d_j|}$ from that starting scale gives a bounded product of row sums, since the excess over one at step $j\ge l$ is $O(2^{-c_\epsilon j})$. This gives the full gap estimate against the limiting projections. The upper form comparison follows blockwise and the determinant gives the reverse.

For the Poisson lower bound use $F\gtrsim M(\eta)/\eta+\eta I$. For the upper bound sum the dyadic shells of radii $r\ge\eta$ with weights $O(\eta/r^2)$. Each diagonal entry is $O_\epsilon(\eta^{d_i-1-\epsilon})$ since $d_i\le2$, including the endpoint. Outside a fixed interval the cost is $O(\eta)$. Positivity bounds the form, proving (2).

## 2. Two bounded products

Set
\[
 K'=SKS,\qquad D'=SDS,\qquad B'=S^{-1}BS^{-1}.
\]
Primes denote scalings, not derivatives. Both $K'B'$ and $D'B'$ have norm at most $\eta^{-o(1)}$. In fact put
\[
 X=(K')^{1/2}B'(K')^{1/2},\qquad Y=(K')^{-1/2}D'B'(K')^{1/2}.
\]
The imaginary part of $GBG=-B^{-1}/4$ gives $DBK+KBD=0$, so $Y^*=-Y$. Its real part gives $Y^2-X^2=-I/4$ by similarity. Thus $X^2+Y^*Y=I/4$, bounding both norms by $1/2$. Now use (2) to undo the similarities. In particular $B'$ itself has subpower norm. Its entries are constants times $\eta^{-(w_i+w_j)/2}$, so
\[
 B_{ij}=0\quad(w_i+w_j>0),\qquad B'=B_0+O(\eta^c),\qquad
 (B_0)_{ij}=B_{ij}\mathbf1_{w_i+w_j=0}                           \tag{3}
\]
for some $c>0$ (which can decrease from line to line).

## 3. Extracting the real boundary terms

For the analytic matrix $G$ in the upper half-plane,
\[
 |\partial_\eta G_{ij}(E+i\eta)|\le C\eta^{-1}\sqrt{K_{ii}K_{jj}} .
\]
Indeed apply the scalar Schwarz lemma in half-plane coordinates to $v^*Gv$, giving $|v^*G'_{\rm analytic}v|\le v^*Kv/\eta$, and polarize after normalizing the two coordinate vectors by their $K$ norms. The same estimate holds for $D$. By (2) the right side is at most $\eta^{-1-(w_i+w_j)/2-o(1)}$. For $w_i+w_j<0$ this is integrable. Let $D_0$ equal the limiting entries of $D$ there, and zero elsewhere. This is Hermitian. Integrating from zero for those entries and from fixed height for the others yields
\[
 D'=S D_0 S + H_\eta,\qquad \|H_\eta\|\le\eta^{-o(1)}.             \tag{4}
\]
For zero weight sum any logarithm is absorbed by the subpower bound.

It follows that $A_\eta=S D_0 B S^{-1}=D'B'-H_\eta B'$ has subpower norm. Its entries are constants times $\eta^{(w_i-w_j)/2}$. As in (3) the divergent entries have zero coefficient. Hence $A_\eta=A+O(\eta^c)$ for a fixed matrix $A$. Moreover
\[
 B_0 A=A^* B_0,\qquad \operatorname{tr}A=\operatorname{tr}(D_0 B)\in\mathbb R, \tag{5}
\]
by passing to the limit in $B'A_\eta=A_\eta^*B'$ and taking traces.

## 4. Parity

Let $W=\ker B_0$. By (5) it is $A$-invariant. On $W$, (3) and (4) give
\[
 K'B'|_W=O(\eta^{c-o(1)}),\qquad D'B'|_W=A|_W+O(\eta^{c-o(1)}).
\]
Both full products are subpower bounded. Consequently we can square these estimates on $W$ using invariance of $W$ under $A$, even though the approximating products need not preserve $W$. The real part of (1) gives
\[
 (A|_W)^2=-I_W/4 .
\]
On the quotient by $W$ the induced operator is self-adjoint for the nonsingular Hermitian form induced by $B_0$. Its trace is real because it is similar to its adjoint. By (5) the trace on $W$ is therefore real too. Indeed $P_W=I_W/2+iA|_W$ is idempotent, with real part of its trace equal to $\dim W/2$. Its trace is its rank. Thus $\dim W$ is even. The [Lean lemma radicalEven](../lean/Boussinesq/Disorder.lean) formalizes this last implication from the square and real trace hypotheses.

Since $n$ is odd, $B_0$ has odd rank. But nonzero weights in (3) contribute only blocks of the form $\left(\begin{smallmatrix}0&C\\C^*&0\end{smallmatrix}\right)$ of even rank. The zero-weight block must have odd rank. Hence some $w_i=0$, as claimed.

[Exact checks](../spectral/checks/check_dimensions_index.py) concern the projection identities, the real boundary term on a nontrivial radical and the parity of sample flux supports. They do not formalize the analytic proof. Priority remains open.
