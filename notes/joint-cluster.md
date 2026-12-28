# A joint pair estimate and the ranges (5d/2)^{d/2} and (7d/2)^{d/2}

Research note for Lotfi Hermi. Claude, 2026-12-25. Codex reviewed the first part and found no error. The last section is pending review. It builds on Codex's notes [cluster-gap.md](cluster-gap.md) for the coordinate identities and [weighted-cluster.md](weighted-cluster.md) for the weight B and the Fourier test.

**Claim.** For all sufficiently large $d$, Pólya's inequality holds on every open set of finite positive volume for every integer $1\le k\le(5d/2)^{d/2}$. With the overlap estimate of [overlap-cluster.md](overlap-cluster.md) the range extends to $1\le k\le(7d/2)^{d/2}$, as shown in the last section.

The earlier notes estimate the commutator, the cross term and the interaction $W$ one after another. Here all three are estimated together for each pair of eigenvalues. This uses slack that is lost otherwise, mainly for distant pairs.

## Notation

Let $\Omega$ be bounded, scaled so that the test energy is $p=d/2$. Write $x_i=\lambda_i-p$, $M=VL_0p^p$, $n=M^{-1}\#\{x_i\le0\}$, $F_i=F(x_i)$ and
$$E_B=[X,F]+B(\nabla F+F\nabla),\qquad \mathcal E_B=\|E_B\|_{\rm HS}^2/(pM).$$
For $\lambda_i<\lambda_j$ put $g=\lambda_j-\lambda_i$ and $w_{ij}=w_{ji}=g\,|X_{ji}|^2\ge0$, summed over the coordinates. Pairs with $\lambda_i=\lambda_j$ have $\nabla_{ji}=0$ and $F_i=F_j$. They contribute nothing and are left out of all sums. Since $\nabla_{ji}=-gX_{ji}/2$, the two exact sum rules are
$$\sum_{j:\lambda_j>\lambda_i}w_{ij}-\sum_{j:\lambda_j<\lambda_i}w_{ij}=d,\qquad \sum_{j}|\lambda_i-\lambda_j|\,w_{ij}=4\lambda_i. \tag{1}$$

## The joint estimate

Expanding the square, with $\Delta F=F_i-F_j$,
$$\|E_B\|_{\rm HS}^2=\sum_{i<j}w_{ij}\Bigl[\frac{2(\Delta F)^2}g-2B(F_i^2-F_j^2)+\frac{B^2g}2(F_i+F_j)^2\Bigr]. \tag{2}$$
Suppose $A$ and $E,P$ are functions such that for all $x<y$, with $g=y-x$,
$$E(y)-E(x)\le\frac g2\bigl(P(x)+P(y)\bigr)+\frac{B^2g}2(F(x)-F(y))^2+\frac{A(x)-A(y)}2-\frac{2(F(x)-F(y))^2}g. \tag{3}$$
Use $(F_i+F_j)^2=2F_i^2+2F_j^2-(\Delta F)^2$. The bracket in (2) is then at most $D_i-D_j+g(S_i+S_j)$ with
$$D=\tfrac12A-2BF^2+E,\qquad S=B^2F^2+\tfrac12P.$$
By (1), $\|E_B\|^2_{\rm HS}\le d\sum D_i+4\sum\lambda_iS_i$. All functions vanish for large $x$, so the sums converge absolutely by the form identities. Since $\lambda_i=p+x_i$ and $S\ge0$ on $x\le0$,
$$\mathcal E_B\le\frac1M\sum_iU(x_i)+O(1/p),\qquad U=A+4B(B-1)F^2+2(E+P). \tag{4}$$
The error is uniform because Berezin's bound controls the number of eigenvalues below $p+w$ in units of $M$.

## Reduction of (3) to one variable

Let $F=1$ on $x\le0$, $0\le F\le1$, $F=0$ for $x\ge w$, and $A(x)=4\int_x^\infty F'^2$. Choose $P\ge0$ convex on $(0,\infty)$ and zero for $x\ge w$. Set
$$E(x)=-\int_x^\infty P\ \ (x>0),\qquad E(x)=E_0-c_0x,\ \ P(x)=-c_0\ \ (x\le0),\qquad E_0=E(0+)+J.$$

- **Both points nonpositive.** Equality holds in (3).
- **Both points positive.** The trapezoidal rule gives $E(y)-E(x)=\int_x^yP\le\frac g2(P(x)+P(y))$. Cauchy–Schwarz gives $2(\Delta F)^2/g\le\frac12(A(x)-A(y))$.
- **One of each.** Let $x=-\alpha\le0<y$. The right side of (3) minus the left side has $\alpha$-derivative $\frac12(P(y)+c_0+B^2(1-F(y))^2)+2(1-F(y))^2/(\alpha+y)^2\ge0$. So it suffices to take $\alpha=0$. For $0<y\le w$ this is
$$J\ge E(y)-E(0+)+\frac{c_0y}2-\frac{yP(y)}2-\frac{B^2y}2(1-F(y))^2-\frac{A(0)-A(y)}2+\frac{2(1-F(y))^2}y. \tag{5}$$
For $y\ge w$ the right side is nonincreasing in $y$ if $c_0\le B^2$, so (5) at $y=w$ covers these points.

## The Fourier side

For $\frac1s+\frac1B=T$ the test in [weighted-cluster.md](weighted-cluster.md) gives, with $Z=M^{-1}\sum(1-sx_i)F_i$,
$$\mathcal E_B\ge\frac{2B^2e^{-T}}{s^2}(Z_+)^2-o(1)\ge\kappa(2qZ-q^2)-o(1)\qquad\text{if }0<\kappa\le 2B^2e^{-T}/s^2,\ q\ge0. \tag{6}$$

## Rational choices

Put $t=1-x/w$ on $0\le x\le w$ and take
$$w=\tfrac{14}5,\quad B=\tfrac65,\quad s=\tfrac12,\quad \kappa=\tfrac{677}{1000},\quad q=\tfrac{29}{25},\quad K=\tfrac{147}{50},\quad c_0=\tfrac{143}{100},\quad J=\tfrac{181}{100},$$
$$F=t^3,\qquad P=\tfrac{73}{50}t^2+\tfrac{129}{100}t^3 .$$
Then $A=\frac{18}7t^5$, $E=-w\bigl(\frac{73}{150}t^3+\frac{129}{400}t^4\bigr)$, $E_0=-\frac{1367}{3000}$. Put $m=2\kappa q$. In (5) the last term is the polynomial $2(1-t^3)(1+t+t^2)/w$.

Two polynomial inequalities on $0\le t\le1$ are needed. The first is (5). The second is
$$U(x)-m(1-sx)F(x)\le Kt^2\qquad(0<x<w). \tag{7}$$
After division of (7) by $t^2$, all Bernstein coefficients on each of 32 equal pieces are positive. The least are above $3.9\cdot10^{-4}$ for (5) and $4.7\cdot10^{-3}$ for (7).

For $x\le0$ write $j_0=A(0)+4B(B-1)+2E_0-2c_0-m=-\frac{118817}{65625}$. Since $2c_0\le ms+2K/w$,
$$U(x)-m(1-sx)\le j_0+K\bigl[(1-x/w)^2-1\bigr]. \tag{8}$$

## Counting

Let $r=R_2(p+w)/(w^2M)=M^{-1}\sum(1-x_i/w)_+^2$. Sum (7) and (8) and combine with (4) and (6):
$$-\kappa q^2\le j_0n+K(r-n)+o(1).$$
If $n\ge1$, then, since $j_0<0$,
$$r\ge1-\frac{j_0+\kappa q^2}K-o(1)>1.3059-o(1).$$
At the energy $P_k$ with $k=(5d/2)^{d/2}$, Theorem 7 of [riesz.tex](../tex/berezin-volume-shift.tex) gives
$$r\le\frac{2e^w}{w^2}\,\Theta\Bigl(\frac{e^2}{10}\Bigr)+o(1)<1.3058+o(1).$$
The last bound uses $\Theta(0.7389)$ and the twelve-moment polynomial of [moment-proof.md](moment-proof.md). Hence $n<1$ for large $d$, which is Pólya's inequality at this index. Smaller $k$ and unbounded sets are treated as in [cluster-optimization.md](cluster-optimization.md), by monotonicity of the normalized second mean and by exhaustion.

## Checks and limits

[check_joint.py](../python/check_joint.py) verifies (5), (7), (8) and the scalar conclusion exactly. In floating point it tests (3) on 2.4 million pairs, and (4) before the limit on two intervals and three boxes. The margin in the last step is small, about $2.6\cdot10^{-4}$, but both sides are exact rational bounds.

The dimension threshold is not explicit. A numerical optimization over cutoffs and multipliers, with the same sum rules and Fourier test, stops near $C\approx2.75$ to $2.8$. That is an estimate on a grid and not a proved limit. Reaching larger $C$ by this route needs a new ingredient.

## With the overlap estimate: k ≤ (7d/2)^{d/2}

[overlap-cluster.md](overlap-cluster.md) shows that the squared norm of the Fourier test may be multiplied by a factor $Q$. For $M\le(Cd)^p$,
$$\limsup Q\le\frac4\pi\int_0^{\pi/2}\cos^2\theta\ \operatorname{erfc}(\alpha\sec\theta)\,d\theta,\qquad \alpha=\frac e{4\sqrt{2C}},$$
for every fixed $B>1$ and $s>0$. So (6) holds for any $\kappa$ with $\kappa Q_0\le2B^2e^{-T}/s^2$, where $Q_0$ is a number above this bound. Nothing else in the argument changes.

Let $C=7/2$. Use $\operatorname{erf}z\ge2(z-z^3/3)/\sqrt\pi$ on the arc $0\le\sin\theta\le\frac{112}{113}$, where the integral of the secant is $\log15$. With $a_0=0.2568<\alpha$,
$$Q\le1-\frac{8a_0}{\pi^{3/2}}\Bigl(\frac{112}{113}-\frac{a_0^2}3\log15\Bigr)+o(1)<0.6564 .$$
Take
$$w=3,\quad B=\tfrac74,\quad s=\tfrac59,\quad\kappa=\tfrac{141}{50},\quad q=\tfrac{13}{10},\quad K=\tfrac{11}4,\quad c_0=\tfrac{29}{10},\quad J=\tfrac85,$$
$$F=t^5,\qquad P=\tfrac65t^2+\tfrac{11}5t^3 .$$
Here $T=\frac{83}{35}$, $A=\frac{100}{27}t^9$ and $j_0=-\frac{90157}{13500}$. All Bernstein coefficients on 32 equal pieces are positive, with least values above $5.2\cdot10^{-3}$ for (5) and $1.2\cdot10^{-2}$ for (7). The counting step gives, if $n\ge1$,
$$r\ge1-\frac{j_0+\kappa q^2}K-o(1)>1.695-o(1),$$
while at the endpoint
$$r\le\frac{2e^3}9\,\Theta\Bigl(\frac{e^2}{14}\Bigr)+o(1)<1.685+o(1).$$
So $n<1$ for large $d$. Smaller indices have a smaller second mean and a smaller comparison ball, so the same constants apply to them.

[check_joint_overlap.py](../python/check_joint_overlap.py) verifies all of this in exact arithmetic. It also tests the pair inequality on a grid and the limiting kernel law at $p=400$.

The same grid optimization as above now stops near $C\approx4$. The solver reported reduced accuracy in some of these runs, so this is only a rough guide.
