# Two projections and the rank of a Weyl density

This Lean 4 formalization studies two projections on a vector space with a possibly indefinite form. It computes the rank of a density built from them and the rank of a form pulled back to its image. The two ranks can differ even in dimension two.

## Main statements

Let $P$ and $Q$ be idempotent linear maps. Put $M=P+Q-I$. No commutation hypothesis is needed for

$$
\ker M=(\operatorname{im}P\cap\ker Q)\oplus(\operatorname{im}Q\cap\ker P).
$$

Indeed, if $Mx=0$, applying $P$ and $Q$ to $x=Px+Qx$ gives $PQx=QPx=0$. The two components are unique because $P$ fixes the first summand and kills the second.

For the remaining statements, let $B$ be a nondegenerate Hermitian form, linear in the first variable. Assume $B(Px,y)=B(x,Qy)$ and $P^2=P$. The proof derives $Q^2=Q$. Write $R_P$ and $R_Q$ for the radicals of $B$ on the two images. In particular $R_P$ consists of those vectors in the image of $P$ orthogonal to that whole image. The two summands above are exactly $R_P$ and $R_Q$.

In dimension $n$, for any invertible linear map $E$ and nonzero scalar $c$, put $D=cME$. Then

$$
\operatorname{rank} D+\dim R_P+\dim R_Q=n.
$$

If both images have dimension $p$ and $n=p+q$, the rank is at least $|p-q|$. These statements use only reflexivity of orthogonality in addition to nondegeneracy and adjointness. The form need not be positive.

Now suppose the projections have equal rank and $R_Q=0$. Choose $L$ with the same image as $D$, and let $C$ represent the pullback in a pairing $A$ that separates points in the second argument, so $A(x,Cy)=B(Lx,Ly)$. Then

$$
\operatorname{rank} C+2\dim R_P=n.
$$

The key step is that $P$ maps the image of $Q$ onto the image of $P$. On the former space $M$ agrees with $P$. Thus $R_P$ lies in the image of $M$. Since $M$ is self-adjoint for $B$, its kernel $R_P$ is precisely the radical on its image. The general pullback rank formula accounts for the second loss of $\dim R_P$.

## Proof map

| Declaration in Boussinesq.WeylRank | Content |
|---|---|
| ker_add_sub_id, disjoint_summands | Kernel equality and directness for two idempotents |
| adjoint_idempotent, perp_range, perp_adjoint_range | Adjoint projection and orthogonal complements |
| ker_radicals | Kernel as the direct sum of the two radicals |
| density_range, density_rank | Image under normalization and exact rank |
| signature_bound | Lower bound from the two image dimensions |
| pullback_rank | General rank formula for the pulled-back form |
| flux_rank | Exact flux rank with one radical zero |

The example in Boussinesq/WeylExample.lean uses the rational plane with $B(x,y)=x_1y_2+x_2y_1$. Set $Px=(x_1+x_2,0)$ and $Qx=(x_2,x_2)$. These projections are adjoints and do not commute. Taking $E$ to swap the coordinates and $c=1/2$ gives $Dx=(x_1,0)$. With $L=D$ the pulled-back form vanishes. The example applies both rank theorems.

## Verification

Use Lean and Mathlib v4.33.0 as pinned in the project. Run these commands from the directory containing lakefile.toml.

~~~sh
lake exe cache get
lake build Boussinesq.WeylExample
lake env lean AuditWeyl.lean
lake env leanchecker --fresh --verbose Boussinesq.WeylRank
lake env leanchecker --verbose Boussinesq.WeylExample
~~~

The audit prints the transitive axiom dependencies of all 14 public theorems. The expected dependencies are subsets of propext, Classical.choice and Quot.sound. The fresh replay rechecks the main module and its imports with Lean's own kernel. It can take substantially longer than the build.

## Scope

The spectral motivation is the use of adjoint Weyl projections for odd-order differential operators and first-order systems. In that application $E$ is the inverse boundary matrix, $c=1/2$, and one can take $L$ to be a positive square root of the density. The formal statements specify the algebraic hypotheses directly. They do not construct Weyl spaces, prove positivity or boundary convergence, identify an operator's spectral measure, or pass to limits of translates. No claim of mathematical priority is made.
