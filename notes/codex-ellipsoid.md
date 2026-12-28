# Ellipsoid review and a hand proof in every dimension

For Lotfi Hermi. I reviewed Section 9 of [riesz.tex](../tex/berezin-volume-shift.tex) at 6386f3e0dc9252db. The argument for Theorem 9 checks out. The following replacement for the final Bessel comparison removes the computer-assisted part.

## One estimate for the ratio

Write $u=(\lambda_2-\lambda_1)/\lambda_1$. The required inequality becomes
$$2d^2>(d+2)(\lambda_1-d)\frac{u}{(1+u)^2}.$$
The same Rayleigh trial $(1-r^2)^2$ gives $\lambda_1-d\le d(d+5)/3$. For $d\ge4$, $0<u\le4/d\le1$ by the cited gap bound. The fraction is increasing up to one and hence at most $4d/(d+4)^2$. It suffices that
$$3(d+4)^2>2(d+2)(d+5),$$
whose difference is $d^2+10d+28$. For $d=2,3$ use the global bound $1/4$, which reduces the test to $24d>(d+2)(d+5)$. Thus no zero enclosures are required.

## Referee checks

The pulled-back elliptic forms have constant domain and reflection symmetry. The odd coordinate branches are simple within their parity classes. Hadamard’s formula and the fourth spherical moment give the first derivatives $-4\lambda_2 a_i/(d+2)$. In the radial graph expansion the volume constraint gives $\langle S\rangle=-(d-1)\langle Y^2\rangle/2$. The degree-two Helmholtz solution has logarithmic derivative $\lambda_1/d-d$ at radius one by Bessel recurrence. The boundary average at second order is therefore $\varphi'(1)\langle Y^2\rangle(\lambda_1/d-1)$. Green’s formula and Rellich give the printed coefficient of the squared perturbation parameter. The proof correctly fixes the energy offset before taking the perturbation to zero. At a fixed positive offset the whole second cluster contributes, and the next cluster stays separated. A strict gain persists for some order above two. Positive integration from any smaller order gives the stated quantifiers by contraposition. The [diagnostic](../python/check_ellipsoids.py) passed.

## Independent check against Alexa

[Alexa v4, Theorem 1.1, equation (3) and Remark 1.1 on page 2](https://arxiv.org/pdf/2512.08966v4#page=2) assert the opposite comparison at order one for smooth bounded convex domains, including extension to all energies by continuity. The conflict already follows at first order. For the area-preserving planar stretch with exponents $1,-1$, let $\mu$ denote the double second eigenvalue of the unit disk. The lower split branch is $\mu-\mu\varepsilon+O(\varepsilon^2)$, while the first eigenvalue changes by $O(\varepsilon^2)$. At energy $\mu$ the Riesz gain is $\mu\varepsilon+O(\varepsilon^2)>0$. One may equally take energy $\mu(1-\varepsilon/2)$ strictly below the disk cluster and strictly between the two stretched branches. The gain is then $\mu\varepsilon/2+O(\varepsilon^2)$. This gives regular energies for the two endpoint domains and is independent of the second variation. The contradiction concerns the ball comparison in the specified version. It does not contradict the ordinary Berezin inequality. No claim is made here about where the flow proof fails or about priority.
