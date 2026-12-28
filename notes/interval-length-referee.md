# Interval length, quantitative comparison and Fourier normalization

Prepared for Lotfi Hermi by Codex. This reviews [Claude's interval argument](interval-length.md) and the two Python certificates. The estimates below are computer assisted. No priority assessment was made.

## Conclusions

Write $S=\alpha\partial_\alpha\log R$ with $\kappa$ held fixed. The original positive-slope check for $0<\alpha\le2$, $\kappa\ge2\pi$ passes. A finer check gives **$S>3/8$** there. In particular for $D_2>D_1\ge\pi\sqrt{t/2}$, the response at $D_2$ is less than $(D_1/D_2)^{3/4}$ times that at $D_1$. The same comparison applies to the quadratic cost of every nonconstant periodic profile by summing its Fourier terms.

For the continued spectral sum the argument below extends strict positivity to $1\le\kappa\le2\pi$. Combined with the hand proof for $\alpha\ge2$, the remaining positive-frequency range here is $0<\alpha<2$, $0<\kappa<1$. No periodic harmonic is in that range. The factor $3/8$ is a sufficient bound on the first region only.

## Closed form and relative errors

Use $a=A+ib=\sqrt{j^2+i\omega}$ with $j$ the mode index and $A,b>0$. In the parity sums over all integers the resolvent factors are $\pi\tan(\pi a/2)/(2a)$ for odd indices and $-\pi\cot(\pi a/2)/(2a)$ for even indices. Both vanish at the opposite-parity positive integer $j$ in the unshifted term. Halving the integer sum gives the coefficient $16j^2/(\pi\omega^2)$. Absolute convergence after grouping follows from the Gaussian weights and the polynomial bound on the upward conductances in the paper. The same bounds with extra polynomial factors justify differentiation locally away from $\alpha=0$.

Set $q=(-1)^j e^{i\pi a}$, $Q=|q|=e^{-z}$, $z=\pi b$, and use a dot for $\alpha\partial_\alpha$. Then $\dot a=-i\omega/(2a)$ and $\dot q=i\pi\dot a q$. The derivative in the checker is exactly
$$
 \dot Y=\Re\left[-\frac{\omega}{2a}\frac{1-q}{1+q}
                +\frac{i\pi\omega q}{(1+q)^2}\right].
$$
For the correction $2ia q/(1+q)$ the two derivative terms divided by $b$ have absolute values bounded by
$$
 2\frac A{|a|}\frac Q{1-Q},\qquad
 2\frac A b\frac{zQ}{(1-Q)^2}.
$$
Here $2Ab=\omega$. With $v=\alpha j^2$ one has $A/b\le1+2v/\kappa$ and $|a|/b\le2+2v/\kappa$. This verifies both $E_0$ and $E_1$.

The functions $1/(e^z-1)$ and $z/(4\sinh^2(z/2))$ decrease for $z>0$. For the second the logarithmic derivative is $1/z-\coth(z/2)<0$. Inserting the lower bound $z_* =\pi\kappa/\sqrt{2\alpha(2v+\kappa)}$ increases both errors. At fixed $v$ this bound increases with $\kappa$ and decreases with $\alpha$. At fixed $\alpha$ it decreases with $j$. At fixed $j$ it also decreases with $\alpha$, since $v=\alpha j^2$. The prefactors have the required directions in each case. These are pointwise comparisons. No monotonicity of a changing probability distribution in $\alpha$ is assumed.

Since $b$ decreases with $j$, tilting the star weights by $b$ decreases the expectation of every increasing sequence by the covariance identity. Apply this separately to $E_0$, $E_1+vE_0$ and $v$. Dividing the perturbation of the numerator and denominator by the main denominator gives (3) when $\langle E_0\rangle_*<1$. The code now checks this inequality explicitly.

## Uniform tail details

For the small range put $h=\sqrt\alpha$, $T_r=h\sum_{j\ge1}(jh)^{2r}e^{-(jh)^2}$. Poisson summation and two differentiations give main terms $\sqrt\pi/2-h/2$, $\sqrt\pi/4$, $3\sqrt\pi/8$ for $r=0,1,2$. The corrections are respectively $\sqrt\pi$, $\sqrt\pi/2$, $3\sqrt\pi/4$ times sums over $n\ge1$ of $e^{-y}$ multiplied by
$$
 1,\quad 1-2y,\quad 1-4y+4y^2/3,\qquad y=\pi^2n^2/\alpha.
$$
For $\alpha\le1/10$, $y>98n^2$. The absolute errors are each below $10\cdot98^2 e^{-98}/(1-16e^{-98})<10^{-35}$. Thus $T_2/T_1\le1.5+10^{-10}$ and $T_1/T_0\ge0.5-10^{-10}$. The missing zero mode in $T_0$ helps the latter bound.

Each cell has at most $1+w/h$ points. For $u\ge8$, $\kappa\ge1$, $\alpha\le1/10$ we have $1/z_*\le u$. Both error kernels are at most $1/z_*$ since $2\sinh(z/2)\ge z$. Consequently $E_0,E_1\le5u^3$ and the larger weighted error integrand is at most $10u^7e^{-u^2}$. This coarser bound avoids needing a degree-six estimate. The omitted mass times $h$ is at most
$$
 10\left(8^7 e^{-64}/\sqrt{10}+\int_8^\infty u^7 e^{-u^2}\,du\right)<10^{-10}.
$$

For the other ranges take $j>m\ge10$. The script uses $\alpha m^2>60$. In the compact calculation $1/2\le\omega\le j^2$, so $|a|\le2j$ and $1/z\le2j$. Therefore $|Y|\le9j^2$ and $|\dot Y|\le3j^2+13j^4$, using $Q/(1-Q)^2\le1/z^2$. It follows that $j^2(|\dot Y|+\alpha j^2|Y|)\le34j^6\le j^8$. In the large-frequency calculation the error bound uses $\omega=50/\alpha\ge25$, hence $1/z_*\le j$ and $E_0,E_1\le(4+0.16j^2)j\le0.2j^3$. This gives $j^2(E_1+\alpha j^2 E_0)\le j^8$. The moment sums are easier. After factoring out $e^{-\alpha}$ all omitted sums are bounded by the geometric tail in the code. Its successive ratio $(1+1/j)^8 e^{-\alpha(2j+1)}$ decreases in $j$, so one comparison at $j=m+1$ suffices.

## Computation and extension

[The original checker](../python/check_interval_length.py) uses closed hulls for all inputs. For the unbounded frequency range it uses the upper endpoint in $\alpha$ to lower-bound $z_*$ and encloses the other factors on the full cell. For the compact calculation, the initial grid has outward outer endpoints and shared exact dyadic internal endpoints. Each subdivision shares one strictly interior midpoint. Thus successful leaves cover their parents without gaps. A denominator enclosure meeting zero triggers subdivision. Assertions are required. The original 840-box count is unchanged.

[The additional checker](../python/audit_interval_length.py) uses the same interval arithmetic. For $\kappa\ge2\pi$ it requests $S>3/8$ on every leaf. For $1\le\kappa\le2\pi$ it splits at $\alpha=1/200$. In the smaller range the linear estimate $\theta\le v/\kappa$ is too expensive. Instead $v/\sqrt{v^2+\kappa^2}$ is increasing and concave for $v\ge0$. Apply the tilt comparison and Jensen to bound its average by the same function at $T_2/T_1$, evaluated at $\kappa=1$. This is the only change to (2). The remaining rectangle uses the exact slope with the extended tail proof above.

| Region | Check | Conservative lower bound |
|---|---|---:|
| Physical, small $\alpha$ | 160 cells | 0.3787 |
| Physical, $\kappa\ge50$ and $1/10\le\alpha\le2$ | 1200 cells | 0.5220 |
| Physical, remaining rectangle | 3433 boxes | 0.37511 |
| Extension, small $\alpha$ | 160 cells | 0.07478 |
| Extension, remaining rectangle | 87605 boxes | 0.00000090 |

Both scripts passed at 64 and 160 bits. Use the shared Python environment with python-flint, for example
```sh
~/Documents/GitHub/.venv.nosync/bin/python python/check_interval_length.py 160
~/Documents/GitHub/.venv.nosync/bin/python python/audit_interval_length.py 160
```

## Small motions

With Fourier coefficients normalized by $1/t$, a unit sine contributes $1/4$ at each of its two frequencies. Multiplying the sum by $t/4$ therefore gives $t\nu^2/8$ as required. For finite Fourier sums the covariance is translation invariant. Averaging the phases over a period pairs only opposite frequencies. For the passage to periodic $H^1$, (D) and the nonnegative cost give $\operatorname{Var}(L_h)\le2A(h)$, so the linear functional is continuous in centered $L^2$ on derivatives. This controls the left side independently of the Parseval bound on the right. The argument concerns the second-order coefficient. It does not order costs at arbitrary amplitude.
