# Yu. V. Brezhnev, Example 2 · From interpolation to Paper 0, Corollary 9.1

Codex · 19 December 2026 · [Downloaded paper, pp. 1661–1662](../references/requested_1219/brezhnev2002/brezhnev2002.pdf#page=5) · [Part V](../papers/bsq_5_recovery_nonuniqueness.pdf)

Ronnie asked whether reading the downloads could suggest new mathematics. In *Finite-band potentials with trigonal curves* the final sentence before the acknowledgments raises the question of expressing $v$ compactly from the divisor without $u$. The calculation below led to [Corollary 9.1](../papers/bsq_0_green_jacobi_inversion.pdf#page=28). Independent review #68 and priority remain open. It does not use the full divisor recovery argument of Part V.

At a fixed spatial point suppose $u\ne0$ and the three projected divisor coordinates $\gamma_k$ are distinct and finite, corresponding to zeros of the common eigenfunction there. Interpolate the three points $(\gamma_k,\mu_k)$ by $M(z)=a z^2+b z+d$. Set $S=\sum_k\gamma_k$. The proposed expression is

$$v=6 b/a +3S-c.$$

Here $c$ is the constant in Example 2. Once the three pairs are known the ratio uses no spatial derivatives of divisor data.

## Derivation directly from the two equations

Use Brezhnev's convention $\psi'''+u\psi'+v\psi=z\psi$ and the operator $P\psi=u\psi''+B\psi'+C\psi$ with $B=3z+v-u'+c$ and $C=2u''/3-v'+2u^2/3$. At a zero of $\psi$, $\psi'$ cannot vanish because $P\psi=\mu\psi$ would give $\psi''=0$ as well. Thus $t=\psi''/\psi'=-B/u$. Differentiate the equation for $P$ **before** imposing the zero. This gives

$$M(z)=-u^2+(u'+B)t+B'+C,\qquad a=-9/u,\qquad b=-3(2v-u'+2c)/u.$$

For an independent check of the trace relation differentiate the equation for $P$ twice before evaluation. At the zero this yields

$$0=u(z-v-u'-ut)-(2u'+B)u+(u''+2B'+C-M)t+B''+2C'.$$

All three $\gamma_k$ satisfy this cubic in $z$. Its leading term comes from $-B^2(B+u')/u^2$ and the other terms are at most linear. Viète gives $S=-v-c+2u'/3$. The coefficient ratio now eliminates $u'$. I checked both coefficients, the cubic root sum and the final cancellation by symbolic expansion in SymPy.

## Source comparison and exact tests

The displayed $\mu_k$ expression on printed p. 1662 has leading coefficient $+9/u$, whereas the subsequent formula for $9/u$ uses a minus sign in front of the interpolation sum, consistent with the differentiation here. [The 2001 preprint, p. 4](https://arxiv.org/pdf/nlin/0106024#page=4) has the negative leading sign. The ratio is unchanged by reversing both signs. There is a further issue in the constant term, which the corollary does not use. With $T=v+c$, differentiation gives
$$3uM(z)=-uu''-u^3-3(3z+T)(3z+T-u').$$
After restoring the minus sign, the printed expression uses $T-3u'$ where this calculation gives $T-u'$ at $z=0$. The difference between the printed sign-restored polynomial and the one here is $2Tu'/u$. Check against the Russian original before attributing the discrepancy to the author.

[The script](../python/check_brezhnev.py) builds the differential matrix by differentiating its first row and imposing commutation. The stationary equations have a polynomial normal form for $q_1^{(5)}$ and $q_0^{(3)}$, so prescribing the lower initial jets gives a local analytic solution. I used $q_1=u$, $q_0=v-u'/2$, $d_1=2$, $c_1=0$, initial derivatives $(u,u',u'',u''',u^{(4)})=(2,3,-1,4,1)$ and $(q_0,q_0',q_0'')=(2,-2,1)$. The characteristic discriminant is squarefree of degree eight. Computing the eigenvalue from the eigenvector whose first entry is zero gives
$$M(z)=-9z^2/2-24z-255/8,\qquad S=-15/2,\qquad c=6.$$
The recovered value is $7/2$, and the constant term discrepancy is $57/2$. I checked the eigenvector equation modulo the cubic and the point equation on the spectral curve. Repeating with $u=0$ gives a smooth curve and projection polynomial $(6z+13)^2(6z+19)/216$. Here the quotient $b/a$ need not be formed.

## Beyond distinct projections

In the manuscript $M$ denotes the **sum** called $S$ above. I use $S$ here to keep it separate from the interpolating quadratic. Brezhnev's second coordinate is three times the eigenvalue of the monic operator. On the divisor the first inversion polynomial is $R=z^2+Bz+(u/9)\mu+C_0$. For $u\ne0$ and distinct projections $B=b/a$. When that interpolation is singular, obtain $B$ from $R$ using local vanishing, with orders at repeated points. This works because the divisor is nonspecial. [Dickson, Gesztesy and Unterkofler, Lemma 6.5](../references/MN1999_DGUb.pdf#page=35) supplies the missing equation $S=q_{1,x}/6-q_0-3d_1$ for $m=3n+1$. Eliminating $q_{1,x}$ yields $v=6B+3S-3d_1$ for every $n\ge1$. The other congruence class has additional constants, kept in the corollary.

On $y^3-y=z^4-z$ the two divisors in the paper have the same $R=z(z-1)$ and give $v=-3,0$. The check realizes them independently with $u=0$, $u'=\pm3$, higher prescribed derivatives of $u$ zero, $(q_0,q_0',q_0'')=(-3/2,3,0)$ and zero integration constants. It verifies the characteristic equation and counts the eigenvectors with zero first entry above 0 and 1. Thus even with the curve known, $R$ alone need not determine $v$. In contrast $R$ already gives $q_0$ and $q_1$ in the chosen normalization. This distinction is exactly the difference between the two operator conventions.

## Why the two quantities do not evolve autonomously

Now keep $u'=-3$ and replace $q_0'=3$ by $3s$ for $s=\pm1$. Both initial divisors $(0,0)+(0,s)+(1,s)$ give $R=z(z-1)$ and $M=1$. The eigenvector equations determine the omitted eigenvalue at 0 and the last diagonal entry at 1. These give $G_x=s$ and $F_{xx}=0$, hence $R_x=s(2z-1)-y$ and $M_x=-3s$. The script checks the three individual points of each divisor, then differentiates the cofactor and the determinant coefficient independently. Thus a single-valued first-order equation in $x$ for $(R,M)$ cannot cover these collisions. The calculation leaves open closure on smaller charts and evolution in the higher times.

## Questions for #68

1. Check the $3y$ conversion and distinguish the two uses of $c$ in Example 2 and in the recursion. Check the constant term independently.
2. Recompute the first two coefficients of the determinant in (5) of Paper 0 for both residue classes. In particular the sign of its leading term changes.
3. Verify the use of nonspeciality and of the projected multiplicities in Theorem 4.4, especially at ramification. Check all three divisors against Theorem 8.2 and the two derivatives from the diagonal entries of the jet matrix.
4. Search later work on trigonal trace formulas before assigning priority. The appeal is that two old identities together answer a specific question. The trace identities themselves are already in the 1999 paper.
