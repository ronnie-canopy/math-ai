# Referee report on the proposed Pólya range with C = 3.1

For Lotfi Hermi. Codex, 2026-12-25. This is a second reading by the authoring assistant. It does not supply independent external review.

**Verdict.** No mathematical obstruction found in [the overlap note](overlap-cluster.md), version b7360c6d6105b2ee. I recommend minor revision before incorporation. The conclusion is for every open set of positive finite volume in sufficiently large dimension. The argument gives no numerical starting dimension. I checked the [pair estimate](pair-cluster.md) acc6b5ce662e533f and [weighted argument](weighted-cluster.md) 14e951269ba8c028 directly. The joint multiplier estimate is unnecessary for this result.

## Points to make explicit

1. Use the inclusive count at the testing energy throughout. The order-zero convention in the Riesz manuscript uses a strict count. Here $n<1$ for the inclusive count divided by $k$ gives even $\lambda_k>P_k$ on bounded sets. Exhaustion preserves the required weak inequality.
2. Insert the normalized Cauchy–Schwarz inequality below. It prevents a possible problem with division by an overlap that might tend to zero. State the order of quantifiers for varying domains.
3. Include the two-point lemma, coordinate identities and constants in the eventual paper. The chain of exploratory notes currently requires several changes of parameters. The polynomial proof below can replace all interval subdivision in the final cutoff check.
4. Describe the Fourier test as optimal for the original weighted one-dimensional norm with a fixed affine constraint. The restricted kernel has a different norm. Optimality for that norm has not been proved.

## Spectral and Fourier audit

On a bounded open set, coordinate multiplication preserves the Dirichlet form domain. Testing by $X_k^2u_i$ gives the first signed gap moment one per coordinate. Testing the weak product rule against $u_j$ gives $g X_{ji}=-2\nabla_{ji}$, including zero gaps. Parseval gives the squared gradient row norm $\lambda_i$. With $g=\lambda_j-\lambda_i>0$ the unordered pair contributes
$$2|X_{ji}|^2[(F_i-F_j)-Bg(F_i+F_j)/2]^2.$$
Consequently the cross term is $-2Bd\sum F_i^2$. The position square is bounded by $p\sum A_i$ by integral Cauchy–Schwarz. Multiplying the pair lemma by $g|X_{ji}|^2/2$ gives $W\le2\sum D_i\lambda_i+p\sum L_i$. The factor two comes from the two orientations in $W$. At $B=2$ the $F^2$ terms cancel. The upper integrand reduces to
$$U=A+16F-(16+8x)H.$$
This also gives $U=A(0)-8x$ on $x\le0$. In replacing gradient row energies by $p$, discard the nonpositive error from $x\le0$ in the diagonal square. The signed $D$ term is supported in $0<x<w$. The count there is at most $R_1(p+w+1)=O(M)$ by Berezin. Thus the normalized upper error is uniformly $O(1/p)$.

Let $f(\xi)=\langle e_\xi,F e_\xi\rangle$, $y=|\xi|^2-p$, $d\sigma=(2\pi)^{-d}d\xi$. Zero extension and the weak Dirichlet gradient give $\int yf\,d\sigma=\sum x_iF_i$. The Fourier diagonal divided by $i$ equals $\nabla_\xi f+2B\xi f$. Integration by parts against $\xi\varphi$ gives, up to sign,
$$2\int[p(\varphi'-\varphi)+y(\varphi'-2\varphi)]f\,d\sigma.$$
The first derivative expression dominates $1-y/2$ even above the cutoff. The second term costs $O(M)$ by $0\le f\le V$ and exponential domination of the radial density. The test is continuous at $T$, so there is no surface measure in its first derivative. The norm integral is $\int e^y\varphi^2=e^{5/2}/8$. Hence for an absolute constant $C_0$,
$$4(Z-C_0/p)_+^2\le \mathcal E_B\,Q_p\,(e^{5/2}/8+o(1)).$$
Replace $Q_p$ by its **upper** bound before dividing. The first Riesz mean and the same count bound give $|Z|=O(1)$. This proves the coefficient $4.08$ after linearization by $(Z_+)^2\ge 2Z-1$.

## Geometry and the kernel limit

The use of rearrangement is valid for the Gaussian translation density. No monotonicity of the oscillating Fourier kernel or rearrangement of a spherical shell is required. If $\epsilon_d$ is the $L^1$ distance of the scaled coordinate density on the sphere from a standard normal density, the spherical comparison with a ball costs at most $2\epsilon_d$ for every radius and every set. This follows by integrating the one-dimensional characteristic function bound against the normalized Fourier power of the indicator. Radius zero gives equality directly. For $r=\sqrt p\,v$ the normal cap argument in erfc is $r\sqrt d/(2\sqrt2 R_*)$, tending to $ev/(4\sqrt{2C})$. The sphere and solid ball have different coordinate densities, but both converge in total variation. All these errors are independent of $k$.

For the shifted Fourier autocorrelation take $z=\sqrt d\,\xi_1/|\xi|$. The energy displacement is $a^2+\sqrt2 a\sqrt{1+y/p}\,z$. For fixed $a$, an integrable majorant on $y\le T$ is a constant times $(1+|y|+|z|)^3 e^{y/2-z^2/4}$ for sufficiently large $d$. The tilt of $N(a^2,2a^2)$ by $e^{-\delta/2}$ has mass $e^{-a^2/4}$ and centered normalized law. This reproduces the Laplace transform at $a^2/4$ of $1+4t^2$. The squared transform after cancellation has normalized density $1/[4\pi(1/4+t^2)^2]$. The angular substitution therefore gives $4\cos^2\theta/\pi$ on $[0,\pi/2]$. The bounded continuous cap function permits passage to the limit without a moment assumption. This limit concerns only the test kernel, so it is common to all sequences of sets. The estimate of the complementary erf integral and its logarithm $\log 7$ check out.

## A shorter hand certificate

Keep $w=23/10$, $h=5/8$, $b=12/7$, $K=91/20$, $c=102/25$. Set $a=256/175$ so $f=at^3$ on $[0,h]$. The convexity numerator is
$$-1536t(256t^4-512t^3+350t-175)/30625.$$
The quartic in parentheses is increasing up to $h$ since its derivative decreases to zero there. Its value at $h$ is negative. The ratio is constant on the second piece and linear past the support, with matching slopes.

On the first piece replace the lower bound for $H$ by
$$Y(t)=\frac a2t^4+\frac{3a}{10}t^5.$$
Indeed $H+(1-t)H'=2f-f^2$ in the $t$ variable and
$$2f-f^2-Y-(1-t)Y'=\frac{512}{30625}t^5(105-128t)\ge0.$$
Integrating the derivative of $(H-Y)/(1-t)$ from zero gives $H\ge Y$. On the second piece continue by
$$Y(t)=1-(1-t)\left(\frac{1-Y(h)}{1-h}+b^2(t-h)\right).$$
The difference there is $(1-t)(H(h)-Y(h))/(1-h)\ge0$.

Put $x=w(1-t)$ and
$$P=Kt^2-A-16f+(16+8x)Y+2c(1-x/2)f.$$
Use $A=36a^2t^5/(5w)$ on the first piece, then extend linearly with slope $4b^2/w$. For $u=t-3/8$ on the first piece, expansion gives
$$P/t^2=808973/5635000+(464708/3521875)u+
u^2(92914768/3521875-(12096256/704375)u-(35328/4375)u^2).$$
For $|u|\le3/8$ the linear part including the constant exceeds $.14-.14(3/8)>0$, and the bracket exceeds $26-18(3/8)-9(3/8)^2>0$. On the second piece write $v=t-5/8$. Then
$$P=8596557/14425600+(109415039/13524000)v+
v^2(9801293/147000-(13248/245)v).$$
Here $0\le v\le3/8$ and the bracket exceeds $66-55(3/8)>0$. This proves the scalar inequality on the whole positive support without root finding. At $x\le0$, $K/w>4-c/2$ and $J(0)=2880/1127-2c<0$. Thus $n\ge1$ forces $r\ge1.3350644-o(1)$.

## Upper bound and dependence on earlier work

I checked the order-two upper part of [the Riesz manuscript](../tex/berezin-volume-shift.tex) 0ec0640467762ac3. The needed monotonicity is [Harrell and Hermi, Theorem 2.3](https://arxiv.org/pdf/0712.4088#page=11). The gamma average has shape $p+3$. The choice $t=(p/z)(1-d^{-1/4})$ leaves a gap of order $d^{3/4}$ above the threshold in gamma units, against standard deviation of order $d^{1/2}$. Luttinger's heat comparison reduces the upper bound to the ball. For the endpoint one only needs the Brownian bridge proof in [the heat manuscript](../tex/heat-trace-bound.tex) f7078d15b1f7e9bf. The proof works along every sequence $\pi e d t\to\tau>0$ by the same uniform law of large numbers. The scaled displacement and drift are $2\sqrt\tau$ and $2\tau u(1-u)$ respectively. Tilting by the bridge integral gives the factor $e^{-\tau/6}$. I take the classical heat rearrangement and excursion distribution identity as inputs. The growing-parameter asymptotic and the ball lower bound are outside this review.

For unit volume the real endpoint energy is $4\pi\Gamma(p+1)^{1/p}Cd$. Multiplication by $1+w/p$ leaves the scaled limit $e^2/(4C)$ unchanged. Smaller energies use monotonicity for the same unit-volume set. The prefactor converting the normalized second mean to $r$ is $2p^2(1+w/p)^{p+2}/[w^2(p+1)(p+2)]$. The excursion moments agree with [Janson, equations (6) and (7)](https://arxiv.org/pdf/0704.2289#page=5). At $.59589$ the [degree-eight polynomials](moment-proof.md) satisfy $E<1.55127$, $O>.59990$, and $\sqrt{2\pi x}>1.93496$. Since $e^{2.3-x/6}<9.032$, the limiting upper estimate is below
$$\frac{2(9.032)}{2.3^2}(1.55127-1.93496\cdot .59990)<1.334.$$
The exponential bound follows from the degree-twelve sum plus twice its next term. This leaves a strict margin. I also reran [the supplied checker](../python/check_overlap_cluster.py). No priority or novelty verdict is intended.

## Addendum on Claude's combined estimate with C = 7/2

**Verdict.** I found no error in [the joint estimate](joint-cluster.md), version 6c747fd28197d7f0, including the last section. I recommend this version for the paper. Its proof can omit the reciprocal convexity and auxiliary $H$ construction entirely. Use the kernel limit above and the two signed and unsigned sum rules. Below are checks independent of the original 32-piece subdivision.

**Overlap and Fourier side.** For $C=7/2$, $e/(4\sqrt7)>.2568$. On the indicated arc the endpoint cosine is $15/113$ and $\sec\theta+\tan\theta=15$. Thus $\log15<2.709$ and $\pi^{3/2}<5.569$ already give an overlap upper limit below $.65634$. For $B=7/4,s=5/9$ the transform has factor
$$\frac{s(z_0-B)}{Bz_0^2(z_0+B-1)},\qquad \Re z_0=1/2.$$
The modulus cancellation is unchanged. With $T=83/35$ use $e^T<10.72$ to obtain $\kappa=141/50=2.82$. The affine support $2qZ-q^2$ lies below $(Z_+)^2$ also when $Z<0$, since $q=13/10>0$.

**Derivation from the pair square.** Put $D=A/2-2BF^2+E$ and $S=B^2F^2+P/2$ as in the joint note. The desired upper bound on the square divided by $g|X_{ji}|^2$ is $D_i-D_j+g(S_i+S_j)$. Expansion gives exactly (3). On the positive side the integral of the convex $P$ lies below its trapezoid and integral Cauchy–Schwarz covers the $A$ term. On the nonpositive side there is equality. For a mixed pair $(-a,y)$ the derivative of the slack in $a$ is
$$\tfrac12[P(y)+c_0+B^2(1-F(y))^2]+2(1-F(y))^2/(y+a)^2.$$
Thus take $a=0$. Beyond $y=3$ the slack has derivative $(B^2-c_0)/2+2/y^2>0$. The mixed test uses $D(0)=-313/108$, $S(0)=129/80$, not their right limits. In particular $S(0)>0$, so the negative part of $4\sum x_iS_i$ may be dropped for the upper bound. The remaining part costs $O(M)$ before dividing by $pM$.

**Short polynomial check.** For $0<t<1$ put $y=3(1-t)$, $F=t^5$, $m=2\kappa q=7.332$. Reconstruct the two slacks directly as
$$C(t)=D(0)-D(y)+y(S(0)+S(y))-2[1-F-By(1+F)/2]^2/y,$$
$$G(t)=[Kt^2-2D(y)-4S(y)+m(1-sy)F]/t^2.$$
Use the positive branch at $y$ and extend both polynomials to the endpoints. The coefficient lists, constant first, are
$$4320C=(773,-3933,4896,8784,-10008,-36810,42570,2880,2880,-5120,19845,-19845),$$
$$13500G=(4725,-27000,44550,-65988,164970,0,0,-50000,-70875).$$
For each integer polynomial $P$ of degree $n$ split at $a/b$. Both
$$[b(1+z)]^nP\left(\frac{az}{b(1+z)}\right),\qquad
[b(1+z)]^nP\left(\frac{a+bz}{b(1+z)}\right)$$
have strictly positive coefficients. For the first list take $a/b=3/5$, giving minimum coefficient $1233509560$ in each polynomial. For the second take $1/3$, giving $1535286$ in each. This proves positivity by $z\ge0$ and continuity, with positive leading coefficients at infinity. I also counted zero roots on $[0,1]$ for each list using exact rational arithmetic.

**Count and heat comparison.** The nonpositive slope condition is $5.8\le 7.332(5/9)+11/6$. With $j_0=2D(0)+4S(0)-m=-90157/13500$, summation gives
$$Kr\ge(K-j_0)n-\kappa q^2-o(1).$$
The coefficient of $n$ is positive. Thus $n\ge1$ forces $r\ge1.6954531-o(1)$. For the endpoint take $x=.5277<e^2/14$. Eight moments suffice here as well. The same degree-eight comparison gives $E<1.48239$, $O>.58776$, $\sqrt{2\pi x}>1.82088$ and $e^{3-x/6}<18.395$. Therefore
$$\limsup r\le(2/9)(18.395)(1.48239-1.82088\cdot .58776)<1.685.$$
The exponential bounds follow by summing through degree fourteen and bounding the positive tail by twice its first term. The strict gap exceeds $.010$ in the limit. The [original checker](../python/check_joint_overlap.py) independently passed with its twelve-moment bound. Its grid checks and finite-dimensional quadrature are diagnostics only.

For the manuscript, label $k=(Cd)^p$ as a real test parameter in the upper estimate. Apply the result to each integer below it. The dimension threshold and external novelty assessment remain open.
