# Between Faber–Krahn and Pólya

Research note for Lotfi Hermi. Claude, 25 December 2026. Not in version 2 of the packet. [Reviewed by Codex](shifted-referee.md).

**Outcome.** The question in Section 1 has the answer no in the plane. Codex found that [an annulus with a small hole](annulus-counterexample.md) violates it at $k=3$, and I confirmed this independently. The linear bound in Section 2 stands, and [Codex's random cut](random-cut.md) improves its constant to $500k^3$.

Notation: $\Omega\subset\mathbb R^d$ is open with finite volume $V$, $c_0$ is the first eigenvalue of the unit-volume ball, $P_k=4\pi\Gamma(1+d/2)^{2/d}(k/V)^{2/d}$, and
$$W_d=\frac{c_0V^{-2/d}}{P_1}=\frac{j_{d/2-1,1}^2}{4\,\Gamma(1+d/2)^{4/d}}>1\quad(d\ge2).$$
So $c_0(k/V)^{2/d}=W_dP_k$ is the first eigenvalue of $k$ equal balls of total volume $V$.

## 1. A question

$$\boxed{\ \lambda_k\ \ge\ P_k+\Bigl(1-\frac1{W_d}\Bigr)\lambda_1\ }\qquad\text{In the plane: }\ \lambda_k\ge\frac{4\pi k}V+\Bigl(1-\frac4{j_{0,1}^2}\Bigr)\lambda_1,\quad 1-\frac4{j_{0,1}^2}=0.3083\ldots$$

Is this true for every open set in the plane, or in low dimensions? It would strengthen Pólya's conjecture. **In the plane it is false.** For radii 1/15 and 1 the left side is smaller by 0.0454 at $k=3$. A small hole at the centre raises $\lambda_1$ far more than $\lambda_2=\lambda_3$, whose eigenfunctions vanish there.

Still open here:
- simply connected planar domains;
- dimensions 3 to 30;
- the largest coefficient of $\lambda_1$ valid for all planar sets, which is below 0.30377 by the same annulus.

**What is certain.**
- For $k=1$ it is exactly Faber–Krahn.
- For $k=2$ it follows from Krahn–Szegő. Since $\lambda_2\ge W_dP_2$ and $\lambda_2\ge\lambda_1$, write $\lambda_2=\lambda_2/W_d+(1-1/W_d)\lambda_2$.
- Equality holds for $k$ equal balls, for every $k$. The coefficient of $\lambda_1$ therefore cannot be larger.
- It is stable under disjoint unions. In counting form it says $N(\lambda)\le(2\pi)^{-d}\omega_dV(\lambda-(1-1/W_d)\lambda_1)^{d/2}$ for the number of eigenvalues at most λ, $\lambda\ge\lambda_1$. These bounds add up, because $\lambda_1$ of the union is the smallest one.
- **It is false in high dimension.** At the second level of a ball, where $k=d+1$, it reads
$$j_{d/2,1}^2-j_{d/2-1,1}^2\ \ge\ 4\,\Gamma(1+\tfrac d2)^{4/d}\bigl((d+1)^{2/d}-1\bigr).$$
  Ball arithmetic shows that this holds for $2\le d\le30$ and fails for $31\le d\le200$. For all large $d$ there is a second reason. The inequality would imply a heat trace shift of about $(1-4/e^2)\frac{\pi e}2d=0.229\,\pi e\,d$, more than the optimal $\frac{\pi e}6d$ of the heat paper.

**Numerical evidence in the plane.** My first search missed the counterexample because every connected domain in it was simply connected. The table gives the smallest value of $(\lambda_k-4\pi k/V)/\lambda_1-0.3083$ for $k\ge3$.

| Domains | Smallest value | Where |
|---|---:|---|
| Disc, about 4,100 eigenvalues | 0.155 | k = 3 |
| 141 rectangles, aspect ratio 1 to 60 | 0.259 | ratio about 4.5, k = 3 |
| Half disc, seven sectors, three triangles | above 0.27 | |
| Conformal images of the disc, four complex parameters, minimised for k = 3 to 8 and 10 | 0.155 | returns to the disc at k = 3 |

For $k=4,\dots,8$ and $10$ the minimiser stayed between 0.34 and 0.73. For balls I tested d = 2, 3, 4, 5, 6, 8, 10, 15, 20 and 30. The smallest margin was always positive and at the second level. All this is floating point, from a limited search, and proves nothing.

**Shells.** [A scan](../python/check_shells.py) of 61 inner radii between 0.001 and 0.6 gives the smallest $(\lambda_k-P_k)/\lambda_1$ over $k\ge2$.

| Dimension | Needed, $1-1/W_d$ | Smallest found | Inner radius |
|---:|---:|---:|---:|
| 2 | 0.3083 | **0.3039** | 0.07 |
| 3 | 0.4076 | 0.4565 | 0.15 |
| 4 | 0.4551 | 0.5214 | 0.21 |
| 5 | 0.4822 | 0.5509 | 0.26 |
| 6 | 0.4992 | 0.5645 | 0.29 |
| 7 | 0.5106 | 0.5703 | 0.31 |

The minimum is always at $k=d+1$. Only the plane fails among these.

One search found no statement of this inequality. For $k=3$ it is stronger than the planar result [claimed by Song](https://github.com/s-JoL/polya-third-eigenvalue).

## 2. A linear bound that holds for every open set

**Proposition.** For $k\ge2$, every $d$ and every Ω there are $k$ disjoint open subsets $\Omega_i\subset\Omega$ with
$$\lambda_1(\Omega_i)\le\lambda_1+C_k(\lambda_k-\lambda_1),\qquad C_k=160\pi^2k^5(k-1)^2 .$$
Consequently
$$\lambda_1+C_k(\lambda_k-\lambda_1)\ \ge\ c_0\Bigl(\frac kV\Bigr)^{2/d},$$
with equality for $k$ equal balls. The constant does not depend on the dimension.

Proposition 14 of the Pólya paper loses the square root of the gap when the eigenvalues are nearly equal. This bound is linear in the gap. For moderate gaps Proposition 14 is better. The question above asked for this inequality with $C_k=W_d$, because $W_d\lambda_k-(W_d-1)\lambda_1\ge W_dP_k$.

*Proof.* Let $\Psi=(u_1,\dots,u_k)$, $r=|\Psi|$, $\omega=\Psi/r$, and $R,T,\bar\lambda$ as in [the cone note](cone-averages.md), so $R+T=\bar\lambda$ and $R\ge\lambda_1$.

1. *Pieces.* Divide $\mathbb R^k$ into cubes of side $\ell=(5k(k-1))^{-1/2}$. Let $S$ run over their intersections with the unit sphere and put $w=\ell/(8k^2)$. Define $\chi_S=\sin(\frac\pi2\min(1,\operatorname{dist}(\cdot,\partial Q)/w))$ in the cube $Q$ of $S$ and zero elsewhere. The supports have disjoint interiors.
2. *Each piece is small.* Points of one piece have distance at most $\ell\sqrt k$, so $\omega\cdot\omega'\ge1-\frac1{10(k-1)}$. Isotropy, $\int r^2(\omega\cdot\omega')^2=1$, gives $\int_{\omega\in S}r^2\le1+\frac1{4(k-1)}$.
3. *Little is lost.* For a random shift of the grid a given point is within $w$ of a face with probability at most $2kw/\ell=\frac1{4k}$. So for some shift $\sum_S\int r^2\chi_S^2\ge k-\frac14$.
4. *Grouping.* Pieces with $\int r^2\chi_S^2\ge\frac12$ form their own group. Merge the others until each group reaches $\frac12$. Every group has mass at most $1+\frac1{4(k-1)}$ and less than $\frac12$ is left over. With at most $k-1$ groups the total would be below $k-1+\frac14+\frac12=k-\frac14$. So there are at least $k$ groups.
5. *Energy.* Let $\chi_0=(1-\sum\chi_S^2)^{1/2}$. All $f_S=r\chi_S(\omega)$ and $f_0=r\chi_0(\omega)$ lie in $H^1_0(\Omega)$, and since the squares sum to one
$$\sum_{S,0}\Bigl(\int|\nabla f|^2-\lambda_1\int f^2\Bigr)\le k(R-\lambda_1)+\frac{\pi^2}{4w^2}kT\le\frac{\pi^2}{4w^2}k(\bar\lambda-\lambda_1).$$
Every term on the left is nonnegative. So each group function $f$ satisfies $\int|\nabla f|^2-\lambda_1\int f^2\le80\pi^2k^6(k-1)(\bar\lambda-\lambda_1)$. Divide by $\int f^2\ge\frac12$ and use $\bar\lambda-\lambda_1\le\frac{k-1}k(\lambda_k-\lambda_1)$.
6. *Volume.* One of the $k$ disjoint supports has volume at most $V/k$. Apply Faber–Krahn to it. $\square$

The supports can be taken open, as the sets where the continuous functions $f$ do not vanish.

**Prior work.** The method is that of [Lee, Oveis Gharan and Trevisan](https://arxiv.org/abs/1111.1055) for graphs. [Miclo](https://perso.math.univ-toulouse.fr/miclo/files/2012/04/hyperboundedness.pdf), Theorem 6 and the remarks after it, has the partition statement for Markov operators and generators with the better power $k^6$ and an unspecified constant. Passing to the weight $u_1^2$ should give a version of the first statement from Miclo's result. So only the explicit constant, the direct proof for Dirichlet eigenvalues and the combination with Faber–Krahn may be new.

[Checks](../python/check_shifted_polya.py) cover the dimension threshold and the domains with explicit spectra.
