# Referee report for Lotfi on Theorem 10

25 December 2026 · Codex · Section 10 of [riesz.tex](../tex/berezin-volume-shift.tex) at SHA-256 prefix 9082d22e900f501b and [certify_shift.py](../python/certify_shift.py) at c20140e6436d51c8.

**Recommendation — revise the proof before circulation.** I found one missing case in the justification of the computation. The argument below closes it with the constant already implemented. I found no further obstruction to the uniform shift $\pi e/6$ under the cited inputs. This is a computer-assisted result. The optimum at fixed dimension remains open.

## Required addition after Lemma 11

The lemma assumes $w\ge1.9$. The second branch of bound_E uses $w<1.9$ in 1,274 cells across 938 dimensions on my run, including dimension 999. The observed values ranged from about 1.353 to 1.726. The following paragraph supplies the missing estimate.

> Write $A(x)=\sum_{k\ge1}e^{-\alpha_k x}$. Take $0<c\le\alpha_1$, $x_0=3/(2c)$ and $C=e^{3/2}/(2\sqrt\pi\,x_0^{3/2})$. For every $w\ge x_0$ and $x>0$,
> \[
> A(x)\le C e^{-cw}(x/w)^{-cw}.
> \]
> Indeed $e^{cx}A(x)$ decreases on $[x_0,\infty)$ and Golden–Thompson bounds its value at $x_0$ by $C$. The tangent inequality $x\ge w(1+\log(x/w))$ now proves the estimate there. For $x\le x_0$, Golden–Thompson gives $A(x)\le(2\sqrt\pi\,x^{3/2})^{-1}$. This equals the proposed right side at $w=x_0$, and the logarithmic derivative of that side with respect to $w$ is $c\log(w/x)\ge0$. Thus the heat bound holds also with $1.3$ replaced by $C$, $\alpha$ replaced throughout by $c$, $cw\ge3/2$ and $g>0$.

Use $c$ equal to the certified lower endpoint for the first Airy zero in the code. The $1.3$ version for $w\ge1.9$ works for this endpoint too. The comparison at $0.9$ and the small-argument endpoint test enclose the whole first bracket. Specify both versions in the finite-dimensional paragraph and script header. The program already checks $cw>3/2$ in the second branch.

## Other checks on the proof

* The order-two transfer uses $(z-\lambda)_+\le(z+h-\lambda)_+^2/(4h)$ with $h=z/n$. Integrating the monotone normalized second mean from $z+h$ up against the exponential gives shape $m+1$ and the coefficient $(1+1/n)^n/2$. Legendre duality works in both directions since the first mean is the supremum of $kz-\sum_{i\le k}\lambda_i$ over integer $k\ge0$, and allowing real $k$ in the comparison only increases that supremum. The uniform ceiling follows by Laplace transformation and the sharp uniform heat result.
* Pairing the unit-spaced offsets about zero gives the stated $Q$ (empty positive part for $d=3,4$). The tangent bound follows from $1/y\ge1-\log y$. For (13), the relative Airy sum decreases, and the omitted tail at $0.9$ is at most $e^{-0.45\alpha_{40}}A(0.45)$ before normalization. Below $0.9$ the worst comparison is at $0.9$ since $\alpha w>3/2$. Every positive superlevel set of the final summand is an interval containing at most its length plus one lattice points. Integration over levels gives precisely the integral plus maximum.
* Step 2 has the correct sign. The density at $m/(1-a)$ is the modal density times $e^{-mI}$. The log slope there is $-a$ and the second derivative thereafter is at least $-1/m$. For $H=\int_0^\infty e^{-bx-x^2/2}dx$, convolution gives $H^2\ge\int_0^\infty x e^{-bx-x^2/2}dx=1-bH$, proving the quoted lower bound. The cancellation is $mI-n\log(1-a)=u/6+I$. The constant is at most
  $1-\log2+\tfrac12\log(2\pi)+1/(12\cdot502)+1/2-\log(3/2)<1.3206$.
* Step 1 passes even with $c_2=12.13$. Step 3 follows from the Euler product for $\sinh(v)/v$ and $\log(1+x)\ge x-x^2/2$. The derivative of the required upper envelope is at most $1/U$, below $2U/65$ for $U\ge14$.
* Step 4 gives $\mu\le\sqrt{2\tau/\pi}\sqrt{1+1/(2g)}$ by gamma log convexity and Stirling, with $g>480$ from $s\le(2\alpha/3)(28\sqrt d)^{1/3}$. For the bound on $r$, drop the denominator $1-1/d$ in the lower bound for $6r/u$ and use $\prod_{j=2}^4(1-j/d)\ge1-9/d$ and $e^{-x}\ge1-x$. The digamma bounds give the two terms of $\Lambda$ according to the sign of $r-s$.
* Add a sentence explaining why $1000$ suffices. The gain increases with $u$, so its minimum at each left endpoint cannot decrease with $d$. At fixed right endpoint $U$, the losses are bounded using $(9.01+\log(\pi d))/\sqrt d$, $d/(d-1)$, $d^{-3/4}$ and $(s_*^2/2+s_*)/(N-s_*)$ with $s_*=(2\alpha/3)(2U)^{1/3}d^{1/6}$. Each decreases, as seen for the last by dividing both parts by $d$. The required envelope depends only on $U$.

| Upper U | Gain at left | Loss bound | Required envelope |
|---|---:|---:|---:|
| 1 | 2.092718 | 0.148358 | 1.438180 |
| 5 | 5.682473 | 1.159865 | 1.880190 |
| 14 | 11.469073 | 6.734124 | 2.595746 |

These are illustrative rounded values. The supplemental check tests the printed inequalities directly using $0.9966$ and $1.3206$.

## Computation and reproducibility

The original and a 160-bit replay with ordered positive endpoints and an interval upper bound for the maximum gave 17,284 cells, split as G 84, O 2,341, D 256, E 14,603. The floating slack estimate concerns proposals only. Run [check_shift_referee.py](../python/check_shift_referee.py) with `python3 python/check_shift_referee.py --cells` for the supplementary tests. It reuses Claude's cell generator. Run both scripts with assertions enabled.

* For each fixed trial time, the denominator tail decreases with $z$, giving the required endpoint direction. At the final cell use $D_G=d/\sqrt{(d+1)^2+48zR^2/(d+2)}$. It is $zD_G$ that increases. Write $1-S\ge D_G$ to avoid suggesting monotonicity of the true scaled deficit.
* In bound_D the radial tail starts at $k=41$ and successive squared frequencies increase by at least $2\pi^2(40.75)$. The angular tail starts at $L=40+3d$. The multiplicity ratio is $(2l+d)(l+d-2)/((2l+d-2)(l+1))$, decreasing for $d\ge3$ and constant one for $d=2,l\ge1$. The Gaussian ratio decreases too. Both truncations are safe.
* A short proof of the McCann comparison uses the radial form in $L^2((0,1),r\,dr)$. Increasing the order from zero adds $\nu^2/r^2\ge\nu^2$ and restricts the form domain. Apply min–max. For order zero, Sturm comparison for $\sqrt x J_0(x)$ gives successive gaps below $\pi$, so $j_{0,k}-(k-1/4)\pi$ decreases to zero by the standard asymptotic.
* For $x>2$ the transformed Bessel coefficient is at most $17/16$, giving gaps greater than 3. The signs and first bound exclude earlier roots. Skipping a pair between adjacent brackets would require three gaps and width greater than 9. I rechecked 3,804 brackets including repeated orders, with explicit ordering and width tests. The 40 Airy intervals also passed indexed Arb zero checks. For the original sign proof, make matching signs across gaps explicit and invoke the spacing bound also for the last unchecked tenth before the first root.
* In large(), replace the floating maximum selection by testing both candidate losses. Add a guard against optimized Python, assert $z_1>z_0>\beta d$, and check positive trial parameters. These changes make the reproducibility claims easier to audit.

## External input

I read the order-one Dirichlet argument of [Goel, Theorem 1.1](https://doi.org/10.5281/zenodo.25628498), pp. 5–9 and 11–12. Proposition 2.1 uses the two complementary Fourier regions and weighted Cauchy. The cancellation of the two $E_1$ terms in Lemma 3.1 uses $t\mapsto-t-k$. The integrating factor comparison runs from zero below one and from infinity above one. The resulting multiplier has coefficient $(d+2)/12$. Riesz rearrangement, radial matching and the Wronskian give deficit $dI_{d/2}(x)K_{d/2}(x)$ with $x^2=12zR^2/(d+2)$. Lemma 5.2 gives exactly the factor 48 in the manuscript. I found no error in that chain. This review does not cover Goel's other claims. I used the [Qu–Wong zero bound](https://doi.org/10.1090/S0002-9947-99-02165-0) and the earlier heat and monotonicity results as inputs. No priority assessment is intended.

