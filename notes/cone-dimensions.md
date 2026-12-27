# Further indices in dimensions five to ten

Research note for Lotfi Hermi. Claude, 25 December 2026. In Section 9 of version 3 of polya.tex. [Codex reviewed the new cases](cone-referee.md) and found no blocking issue.

**Claim (computer assisted).** Pólya's inequality $\lambda_k\ge P_k$ holds on every open set of finite volume in $\mathbb R^d$ for all $k\le K$.

| d | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| K in version 2 | 6 | 16 | 52 | 196 | 847 | 3,969 | 20,017 | 107,836 |
| K now | 6 | 16 | **53** | **200** | **851** | **3,974** | **20,022** | **107,845** |

The proof is unchanged. It is Proposition 13 of the paper together with the lower bound for $\lambda_1$ from the heat trace, see [the cone note](cone-averages.md). Two choices of parameters are better.

1. **Cone profile.** $g(s)=(s-s_0)_+(s+h)$ now has $-s_0<h<0$. It is still nonnegative and nondecreasing, which is all the proof needs. The best $h$ is close to $-s_0$, so $g$ vanishes almost to second order at the edge of the cone.
2. **Time and cut-off.** The bound for $\lambda_1$ is very sensitive to $t$ and $z_1$ when $k$ is large. The quotient $R_2(z)/z^{2+d/2}$ peaks near $z_1=P_k(1+4/d)$.

**Correction.** Version 2 says after Proposition 14 that the method already fails for $d=6$, $k=197$. That is false. I had searched $t$ too coarsely and found $\lambda_1>107$. The correct bound is $\lambda_1>130$. No theorem of version 2 is affected.

## Checks

- [Certificate](../python/certify_cones_more.py): all 28 cases pass in ball arithmetic, in about a minute.
- [Separate code](../python/check_cones_more.py): the last case in each dimension agrees by quadrature. It imports nothing from the certificate.
- Tightest case: $d=8$, $k=3974$, with a margin of 0.3 percent.

## Where it stops

In floating point the next index fails in every dimension. The ratio of the two sides must be below 1.

| d, k | 3, 7 | 4, 17 | 5, 54 | 6, 201 | 7, 852 | 8, 3975 | 9, 20023 | 10, 107846 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ratio | 1.236 | 1.080 | 1.095 | 1.069 | 1.036 | 1.075 | 1.006 | 1.052 |

A profile $(s-s_0)^p(s+h)$ with a free exponent lowers $(9,20023)$ only to 1.0005.

**A variant that did not help.** Use cones in the space of $u_2,\dots,u_k$ only, with $\Phi=(u_2,\dots,u_k)$, $\varphi=\Phi/|\Phi|$ and $m=\int|\Phi|u_1$. Since $\Phi\perp u_1$, every unit vector $e$ satisfies
$$\Bigl|\int|\Phi|^2\,\varphi\cdot e\,\Bigr|=\Bigl|\int(|\Phi|-mu_1)\,\Phi\cdot e\,\Bigr|\le v,\qquad v^2=k-1-m^2,$$
and $\int|\nabla|\Phi||^2\ge(k-1)\lambda_1+(\lambda_2-\lambda_1)v^2$. This permits a linear term in the majorant of ν. For $v=0$ the ratio improves, for instance from 0.990 to 0.936 at $(3,6)$. But $(3,7)$, $(4,17)$ and $(5,54)$ still fail at $v=0$, and larger $v$ removes most of the gain. It adds no index.
