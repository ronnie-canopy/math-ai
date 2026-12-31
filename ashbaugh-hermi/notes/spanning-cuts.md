# One intersection inequality for hyperplanes and spanning quadrics

Codex · Private candidate proofs for Lotfi Hermi · Priority open

## A common argument

Use the uniform orbit of a proper nonempty $e$-point set under a doubly transitive group on $n$ points, scaled to an exact cover. By averaging the submodular function over the group we preserve $G$ and can only increase $M$ by concavity. Subtract a multiple of cardinality to set $h(V)=0$. The resulting invariant function is nonnegative by applying the exact cover inequality to every orbit. Write $a$ for its value on a block. Then $G=na/e$ and $\sigma=(n-e)/(n-1)$.

Suppose $q$ blocks have the form $D\cup P_i$, where $D$ is a proper nonempty subset of $H$ and the $P_i$ partition $H^c$ into equal parts of size $p$. Put $k=|H|$, $d=|D|$, $b=h(D)$. Assume the setwise stabilizer of $H$ acts transitively on $H$. For $B$ a union of $t$ parts, $1\le t\le q$, we have
$$I(B)\le h(H)+\frac{k}{k-d}\big(qa-(q-1)b\big). \tag{1}$$

Indeed $h(H^c\cup D)\le qa-(q-1)b$ by successive unions. Apply the exact cover inequality to the translates of $H\setminus D$ inside $H$, for the normalized submodular function $h^*(S)=h(V\setminus S)$. This gives $h(H^c\cup D)\ge (1-d/k)h(H^c)$. Now intersect $B\cup D$ with $H^c$ to get
$$h(B)\le ta-(t-1)b+\frac{d}{k-d}\big(qa-(q-1)b\big).$$
Also $h(B^c)\le h(H)+(q-t)(a-b)$ by adjoining the remaining blocks to $H$. Addition proves (1). A random image of $B$ separates each pair with probability $2tp(n-tp)/(n(n-1))$.

## Binary hyperplanes reach the conjectured dimension-dependent lower bound

Let $[j]=(q^j-1)/(q-1)$, $n=[m]$, $m\ge3$. Take $H$ a projective hyperplane, $D$ a hyperplane of $H$, and the other $q$ hyperplanes through $D$ as blocks. Now $e=k=[m-1]$, $p=q^{m-2}$, $d=k-p$, $h(H)=a$, and $b\ge da/k$ by the orbit cover inside $H$. Thus (1) gives
$$I(B)\le \left(1+\frac{qk-(q-1)d}{p}\right)a=\frac np a.$$
Consequently
$$G\ge\frac{2tp(n-tp)}{n(n-1)}\sigma M.$$
Take the integer $t$ nearest $n/(2p)$. In the binary case $t=2$ and $2p=(n+1)/2$, so this proves $G\ge\gamma_n\sigma M$ in every dimension. For $m=2$ the singleton cover follows directly by subadditivity and the balanced cut. This establishes the conjectured universal coefficient on these covers. The larger possible constant $2/3$ for binary hyperplanes remains open in general. For larger fields the coefficient is at least $\gamma_n-p^2/(2n(n-1))$ by rounding. This improves the [direct estimate](projective-direct.md).

## Both sides spanning

In vector dimension $2r$, $r\ge2$, take projective points with coordinates $(x,y)$ and the orbit of $E=\{x\cdot y=0\}$ under all invertible linear maps. Both $E$ and its complement span. The former contains the coordinate points. Differences of vectors with nonzero dot product give every coordinate direction by varying one coordinate off the support of the opposite vector.

Put $H=\{x_1=0\}$ and $D=E\cap H$. The $q$ blocks $x\cdot y+c x_1^2=0$ are images under shears of $y_1$. They share $D$ and partition the exterior of $H$, by solving for $c$. With $z=q^{r-1}$ we have
$$p=z^2,\quad k=(qp-1)/(q-1),\quad n=k+qp,\quad e=k+z,\quad d=e-p.$$
Indeed in the chart $x_1=1$ solve for $y_1$. Globally the count of nonzero vector solutions is $(q^r-1)(q^{r-1}+1)$ by separating $x=0$. Divide by $q-1$.

Since $h(H)\le kb/d$ and $qd\ge k$, the net coefficient of $b$ in (1) is nonpositive. Hence $I(B)\le qka/(k-d)$ and
$$G\ge C\sigma M,\qquad C=\frac{2tp(n-tp)(k-d)}{qke(n-e)}.$$
For $t=\lceil(q+1)/2\rceil$ this gives $C\ge8/27$ uniformly and tends to $1/2$ as $q$ grows, uniformly in $r$. To see this write
$$C=\frac{2t(q-1)}q\frac{z^2(z-1)}{(qz-1)^2(z+1)}\frac{(q^2-(q-1)t)z^2-1}{qz^2-1}.$$
The middle factor increases for $z\ge q$ since its logarithmic derivative is $2/(z^2-1)-2/(z(qz-1))>0$. The last factor is at least $(q^2-(q-1)t)/q$. Substituting $z=q$ in the middle factor gives
$$C\ge\frac{2t(q^2-(q-1)t)}{(q+1)^3}.$$
For odd $q$ this is $(q^2+1)/(2(q+1)^2)\ge5/16$. For even $q$ it is $(q^3+q^2+4)/(2(q+1)^3)$, equal to $8/27$ at two and at least $q^2/(2(q+1)^2)\ge8/25$ for $q\ge4$. Complement duality transfers both results to the complementary covers.

[Arithmetic checks](../python/audit_spanning_cuts.py) are optional. No computation enters the proofs.
