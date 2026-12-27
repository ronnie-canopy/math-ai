# The highest shift in the ball zeta expansion

Prepared for Lotfi Hermi · Codex · 25 December 2026 · candidate proof for review

This continues [Claude’s expansion](zeta-rate.md) and the [Mellin argument](zeta-rate-referee.md). Write the order $d^{-n}$ term produced by that reduction as
\[
 \sum_{i=0}^n P_{n,i}(a)(a)_i F(a+i),\qquad P_n=P_{n,n}.
\]
The claim concerns these formal coefficients. No independence of the numerical values $F(a+i)$ is assumed.

**Result.** Define the inverse germ $u=u(V)$ at zero parametrically by
\[
 u=\frac{\sinh^2 r}{6},\qquad V=\frac{r\coth r-1}{2}.
\]
Both are analytic in $r^2$ near zero with leading term $r^2/6$. Then
\[
 \boxed{\displaystyle \sum_{n\ge0} P_n(a)V^n
      = u'(V)\left(\frac{u(V)}{V}\right)^a .} \tag{1}
\]
Each $P_n$ is a polynomial of degree exactly $n$ with leading coefficient $(12/5)^n/n!$. Thus the shift bound $n$ is sharp as a polynomial identity. At special positive parameters this last term can vanish. The first such order is 23. For every fixed real $a>0$ the sequence $P_n(a)$ has infinitely many positive and infinitely many negative terms. Consequently positive roots occur at arbitrarily large orders and are unbounded as a set.

## 1. Extracting the coefficient

Follow the local phase change in §2 of the referee report. Write $q^2=6v$, $T=\operatorname{atanh}(q)/q$ and
\[
 \Phi=f(v)+g(w)=V+W,\qquad V=v h^3,\quad W=w h.
\]
The integration variable is changed along curves of constant $w^3/v$. Set $L=v\partial_v+(w/3)\partial_w$, $\lambda=L\log V$. The leading amplitude **before** this change is
\[
 A_0(v,w;a)=(1-6v)^{-3/2}\exp(-2a g(w)).
\]
Indeed the log multiplicity is half the symmetric sum of $\log(1-6v t^2)$ at mesh $2/d$ from $-1+4/d$ to $1-4/d$. Starting with the full closed grid, delete two terms at each end. The endpoint contribution after halving is $(1/2-2)\log(1-6v)$. The first correction to the uniform Bessel ratio has order $\nu^{-2}=24v/d^2$ and hence contributes nothing to this amplitude after multiplication by $d+2a$ at fixed $v,w$. The gamma ratio starts at one.

After the change, with measure $z^{a-1/2}dz$ and $z=dv$, the leading amplitude is
\[
 B_0(V,W;a)=A_0(v,w;a)(v/V)^{a+1/2}/\lambda .
\]
Only its degree $n$ homogeneous part can reach shift $n$ at order $n$. Every explicit factor $d^{-j}$ with $j>0$ leaves degree at most $n-j$. A monomial $V^iW^j$ contributes $(-3)^j$ to the coefficient of its highest shift after removing $(a)_{i+j}$, by the integration by parts recurrence in the report. Hence the desired generating function is exactly $B_0(V,-3V;a)$.

## 2. Evaluating the Jacobian on the critical curve

On $W=-3V$ we have $L\Phi=0$ and
\[
 V=(T-1)/2,\qquad \theta=i\operatorname{atanh}q,\qquad
 g(w)=\tfrac12\log(1-q^2).
\]
The derivative along a fixed Airy mode is different from the derivative along this curve. To obtain the former, differentiate the phase twice **before** restricting. Since $L\Phi=\lambda(V+W/3)$,
\[
 L^2\Phi\big|_{W=-3V}=\tfrac23 V\lambda^2.
\]
On the original side $L\Phi=(T-\theta/\tan\theta)/2$. Using $Lq=q/2$ and $L\theta=(\tan\theta-\theta)/(2\tan^2\theta)$ gives
\[
 L^2\Phi\big|_{W=-3V}=
 \frac{[1-(1-q^2)T]^2}{4q^2(1-q^2)} .
\]
Take the square root with $\lambda(0)=1$. Put $r=\operatorname{atanh}q$ and $u=v/(1-q^2)$. Direct simplification yields
\[
 \frac{(v/V)^{1/2}}{(1-q^2)^{3/2}\lambda}
 =\frac{2q^2}{3(1-q^2)[1-(1-q^2)T]}
 =\frac{du}{dV}.
\]
The remaining power is $(u/V)^a$, proving (1).

## 3. Exact coefficients and the first positive zero

Changing variables in the coefficient residue of (1) gives
\[
 P_n(a)=[u^n]\,B(u)^{-a-n-1},\quad
 B(u)=\frac{V(u)}u
 =3\int_0^1\frac{t^2\,dt}{1+6u(1-t^2)}
 =\sum_{j\ge0}\frac{(-6)^j j!}{(5/2)_j}u^j .
\]
For nonintegral $a$ take analytic powers of units with constant term one. Since $B=1-12u/5+\cdots$, the degree and leading coefficient follow. Also $P_n(-n-1)=0$ for $n\ge1$. For example the next polynomial after Claude’s three is
\[
 P_4(a)=\frac{864}{336875}(a+5)(539a^3+2079a^2+2574a+1024).
\]

The [exact checker](../python/check_zeta_top.py) obtains the series of $B^{-a-n-1}$ by logarithmic differentiation. It also computes the inverse independently from
\[
 (3u-V)u'=2u(1+6u),\quad u=V+O(V^2).
\]
The two routes agree through order nine by polynomial interpolation. The first three agree with Claude’s code. All polynomial coefficients are positive through order 22. At order 23 there is precisely one positive root, simple, in
\[
 (2833/24009,\ 733/6212).
\]
These are exact polynomial checks. For $a=1/2$ the coefficient at order 30 is negative. The claim says nothing about the sign of the complete order-30 correction.

## 4. Why the signs cannot settle

Write $A_a(V)$ for (1). Its germ continues analytically along the entire positive real axis since $V(r)$ increases from zero to infinity with nonzero derivative for $r>0$. But the radius of convergence at zero is finite. Otherwise the identity
\[
 A_a(V(r))V'(r)=\frac{\sinh(2r)}{6}
                 \left(\frac{u(r)}{V(r)}\right)^a
\]
would continue to a nonzero complex root of $\sinh(2r)=2r$ along a path avoiding poles and zeros of $u,V$ away from zero. At that root $V'(r)=0$, $u'(r)=r/3\ne0$ with differentiation in $r$, and $V(r)=\sinh^2 r/2\ne0$. Any continued branch of the power is nonzero, a contradiction.

For existence, take $x>0$ and $y=2\pi+\arccos(x/\sinh x)$. Then $\sinh x\cos y=x$ and $\cosh x\sin y-y$ changes sign from negative to positive as $x$ runs from zero to infinity. At a zero take $2r=x+iy$.

By [Pringsheim’s theorem, Flajolet and Sedgewick, Chapter IV](https://algo.inria.fr/flajolet/Publications/book061023.pdf#page=237), an eventually nonnegative coefficient sequence of finite positive radius would have a singularity at the positive radius. Subtract a polynomial first to remove any initial exceptions. The same argument applied to $-A_a$ excludes eventual nonpositivity. Finally for every $a>0$ infinitely many $P_n(a)$ are negative while each of these polynomials tends to positive infinity along the real axis. Each therefore has a real zero greater than $a$.

## Scope

The link to the ball zeta function depends on the uniform expansion and analytic phase change in the preceding report. The inverse-series identity and sign argument need independent review. No convergence of the full dimension expansion or claim to priority is intended. Run `python3 python/check_zeta_top.py` with SymPy and mpmath installed.

