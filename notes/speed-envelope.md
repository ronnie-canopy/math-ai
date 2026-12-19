# A sharp speed bound from the distribution of a single potential value

Research draft, 18 December 2026. Independent proof and priority checks remain open. The static inequality below uses only Section 3 of [the velocity manuscript](../boussinesq_spectral_vi_ergodic_velocity.tex). Its interpretation as a bound on transport uses Theorem 1.1. This distinction permits a separate check of the inequality.

## Claim

Take a bounded real stationary ergodic discrete Schrödinger potential with hopping one. At almost every energy $E$ with zero Lyapunov exponent, put

$$
a=\mathbb E|E-V_0|,\qquad m=\pi k'(E),\qquad v=1/m.
$$

Then

$$
v\le B(a)=
\begin{cases}
\sqrt{4-a^2},&0\le a\le\sqrt2,\\
2/a,& a\ge\sqrt2 .
\end{cases}
$$

In particular, if $d=\inf_s\mathbb E|s-V_0|$ then $v\le B(d)$. The speed stays uniformly below two for every fixed nonconstant potential law, since $d$ is attained at a median and is positive in this case. The bound can be combined with $2\sin(\pi k(E))$ from Deift and Simon, *Almost periodic Schrödinger operators III*, Theorem 1.4, by taking the smaller of the two.

## Proof and equality conditions

Fix an energy at which Lemma 3.1 and the mean identity hold almost surely at every site. Let $\varphi$ have unit current, $g_n=|\varphi_n|^2$, $g=g_0$, and let $V_n$ denote the potential at site $n$. The $g_n$ are stationary with expectation $m$. The current gives $2\operatorname{Im}(\bar\varphi_n\varphi_{n+1})=-1$, so $1/g\le4g_1$. Thus $t=\mathbb E(1/g)$ is finite and $t\ge1/m=v$ by Jensen.

The sum of the two neighbors is $(E-V_0)\varphi_0$. Their difference $D=\varphi_1-\varphi_{-1}$ satisfies $\operatorname{Im}(\bar\varphi_0 D)=-1$. Apply the parallelogram identity and take expectations to obtain

$$
4m = \mathbb E[(E-V_0)^2g]+t+
      \mathbb E[(\operatorname{Re}(\bar\varphi_0D))^2/g].
$$

Completing the square gives the exact remainder

$$
4m-t-\frac{a^2}{t}=
\mathbb E\left[\frac{(\operatorname{Re}(\bar\varphi_0D))^2}{g}\right]
+\mathbb E\left[\frac{(|E-V_0|g-a/t)^2}{g}\right].
$$

In particular $a^2\le t(4m-t)$. The maximum over $t\ge v$ occurs at $t=2m$ if $v\le\sqrt2$, and at $t=v$ otherwise. Thus $av\le2$ always, and $a^2\le4-v^2$ when $v\ge\sqrt2$. For $a\le\sqrt2$ and $v<\sqrt2$ the first branch follows immediately. This proves the bound.

**Rigidity.** At equality both remainders vanish at every site almost surely by stationarity of the Weyl data up to a common phase. Put $h_n=2\operatorname{Re}(\bar\varphi_n\varphi_{n+1})$. The first remainder gives $h_n=h_{n-1}$, hence $h_n=h$ along each orbit. The recurrence and current give

$$
 (E-V_n)g_n=h,\qquad 4g_ng_{n+1}=1+h^2 .
$$

Thus $g_{n+2}=g_n$ and $V_{n+2}=V_n$. For $a\le\sqrt2$, equality requires $t=v$ and equality in Jensen, so $g_n=m$ almost surely and the potential is constant by ergodicity. For $a>\sqrt2$, equality requires $t=2m=a$. The second remainder gives $|h|=1$, whence $(E-V_0)(E-V_1)=2$. This includes the sign condition that both factors have the same sign.

## Optimal square-root stability on both branches

Write $L=2+2\|V_0\|_\infty$, $r_n=(h_n-h_{n-1})/2$, $b=\min(1,a/v)$ and

$$
D_*=\frac4v-2ba-(1-b^2)v,\qquad
Q_n=\frac{r_n^2+(|E-V_n|g_n-b)^2+(1-b^2)(1-vg_n)^2}{g_n}.
$$

Then $D_*=\mathbb E Q_0$ by expansion, using $vm=1$ and the parallelogram identity above. In particular $D_*=0$ exactly at equality in the proposed bound. We obtain the stronger estimate

$$
\|V_2-V_0\|_{L^2(\Omega)}\le(4+66L)\sqrt{L D_*}.
$$

**Proof.** At energies under consideration $|E-V_n|\le L$ by the operator norm bound and $v\le2$. The vector $(b,\sqrt{1-b^2})$ has norm one. Comparing with $(|E-V_n|g_n,\sqrt{1-b^2}\,vg_n)$ gives $1\le\sqrt{g_n Q_n}+Lg_n$ by the triangle inequality. Consequently $Q_n\le1$ forces $g_n\ge1/(4L)$. Moreover $h_n=(E-V_n)g_n+r_n$, so $h_n^2\le2+4g_nQ_n$ by the first two squares. The current identity therefore gives $g_{n+1}\le 3/(4g_n)+Q_n\le4L$ whenever $Q_n\le1$.

Set $F(x)=x/(1+x^2)$. The recurrence and current give

$$
E-V_0=4g_1 F(h_0)-r_0/g_0,\qquad
E-V_2=4g_1 F(h_1)+r_2/g_2 .
$$

When $Q_0,Q_2\le1$, use $|F'|\le1$, $|h_1-h_0|=2|r_1|$, and the bounds just proved. Then

$$
 |V_2-V_0|\le 2\sqrt L(\sqrt{Q_0}+\sqrt{Q_2})+64L^{3/2}\sqrt{Q_1}.
$$

On the complementary event use $|V_2-V_0|\le L$. Adding $L(\sqrt{Q_0}+\sqrt{Q_2})$ to the right gives a bound valid everywhere. Take the $L^2$ norm and use stationarity and $L\ge2$ to obtain the result. The constant is deliberately loose.

**Optimal power.** At $E=0$ let $\epsilon>0$ be small. In period three with potential $(-\epsilon,0,\epsilon)$ we have $v=6/(3+\epsilon^2)$, $a=2\epsilon/3$, hence $D_*=(10/9)\epsilon^2+O(\epsilon^4)$. In period six take the negatives of $(1+\epsilon,2,1,2,1,2)$. At zero the trace and its energy derivative are $-2\epsilon$ and $-9-\epsilon$. Thus $v=12\sqrt{1-\epsilon^2}/(9+\epsilon)$ and $a=(9+\epsilon)/6$, giving $D_*=(3/2)\epsilon^2+O(\epsilon^3)$. In both cases $\|V_2-V_0\|_2$ is a positive constant times $\epsilon$, and the potentials are uniformly bounded. This rules out any exponent larger than one half on either branch, even in $L^1$. Each strict violation of a proposed stronger uniform estimate persists in an open interval by continuity of the Bloch speed. The conclusion therefore also applies to inequalities stated almost everywhere.

## Sharpness and comparison

For a periodic potential of period $p$ with transfer trace $\Delta(E)$ inside a band, differentiate $\Delta(E)=2\cos(p\theta)$ to obtain $v=p\sqrt{4-\Delta^2}/|\Delta'|$. Use the continuous Bloch speed there so individual energies in the examples are unambiguous.

* A constant potential gives $v=\sqrt{4-a^2}$ for $a<2$ and realizes the first branch.
* For any $a>\sqrt2$ take the two values $-a\pm\sqrt{a^2-2}$ with uniform measure on the two translates. At $E=0$ their mean absolute distance is $a$. The trace $(E-V_0)(E-V_1)-2$ vanishes and its derivative is $2a$, giving $v=2/a$. By continuity a strict reduction at any $a>\sqrt2$ by a continuous candidate bound would fail on an interval for this model.
* For the period-three sequence $(-1,0,1)$ the trace is $E^3-4E$. The spectrum is symmetric by staggering and reflection, so $k(0)=1/2$. At zero the speed is $3/2$, the proposed bound is $\sqrt{32}/3$, and the Deift–Simon bound is $2$. The strict improvement persists in a neighborhood. In other regions the Deift–Simon estimate can be smaller, for example for a constant potential with $\sqrt2<a<2$.

[The check](../spectral/checks/check_speed_envelope.py) verifies the three discriminants symbolically and compares the inequality with 51,419 interior Bloch values for periods one through nine. The largest ratio was 1 to displayed precision. The test computes the speed from differentiated transfer matrices. It separately uses a unit-current Bloch eigenvector to check the exact remainder and the two-step estimate.

## Literature and limitations

[Shamis and Sodin, equations (1.8)–(1.9)](https://arxiv.org/pdf/1007.5033#page=5) give a differential inequality in terms of the integrated density of states and hopping. For unit hopping the resulting speed comparison is the Deift–Simon bound above. The present bound uses the distribution of the diagonal potential. A search under Jacobi density inequalities, rotation numbers and bandwidth did not establish priority. The estimate gives mean-square control of a two-site change. It does not give a uniform approximation of a realization by one periodic sequence.
