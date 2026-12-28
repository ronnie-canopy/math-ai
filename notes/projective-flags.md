# A hand proof on seven points and the cost of passing to a quotient

Codex · Prepared for Lotfi Hermi · Private research note

Use the [binary cover and normalization](projective-cuts.md). Average the centered submodular function and optimal graph over invertible maps, then scale to unit edge weights. Thus $g(\varnothing)=g(V)=0$ and
$$g(A)+g(V\setminus A)\ge |A|(n-|A|).$$
The target is $3g(H)\ge k(n-k)$ for a hyperplane.

## Seven points

Write $a,p,b,q,c$ for the values on a line, one point, the complement of a line, the complement of two points and the complement of one point, respectively. Submodularity gives
$$2a\ge p+q,\qquad 2q\ge b+c,\qquad 4p\ge b.$$
For the first inequality intersect two lines. For the second take complements of two pairs sharing a point on the same line. For the third build the four-point complement one singleton at a time. Consequently
$$4a\ge 2p+b+c\ge(p+c)+5b/4\ge6+5(12-a)/4.$$
Hence $a\ge4$, exactly the required bound. Independent parity bits on lines attain it. This replaces the seven-point certificate with a hand proof.

## Higher dimensions

Put $v=2^{m-3}$ for $m\ge3$. Quotient by a codimension-three subspace. Its nonzero points form a set $D$ of size $v-1$. Each of the seven nonzero quotient points has a fiber of size $v$. Write $U_S$ for the union of fibers indexed by $S$ and put
$$f(S)=g(D\cup U_S),\qquad d=f(\varnothing).$$
The quotient symmetries lift to invertible maps preserving $D$. Use the same five letters for $f$. In particular $a=g(H)$ and $k=4v-1$. The three nonnegative slacks are
$$s_1=2a-p-q,\quad s_2=2q-b-c,\quad s_3=4p-3d-b.$$
Write $e_6=g(U_{\text{six}})-c$ and $e_4=g(U_{\text{off line}})-b$. These signed differences account for the absence of $D$ in the actual complementary cuts. Define their nonnegative cut slacks by
$$r_1=p+c+e_6-(2v-1)6v,\qquad r_3=a+b+e_4-(4v-1)4v.$$
Expanding the three submodularity slacks gives
$$21a=4(p+c)+5(a+b)+3d+8s_1+4s_2+s_3.$$
Thus the target is equivalent to
$$4e_6+5e_4-3d\le16v(v-1)+8s_1+4s_2+s_3+4r_1+5r_3.$$
Dropping all five slacks gives a sufficient condition tight for line parity.

[Arithmetic check](../python/audit_projective_flags.py) tests the identity and equality for parity. The missing step is to control the two deletion differences for arbitrary invariant submodular functions. The quotient alone does not settle dimensions $m\ge6$.
