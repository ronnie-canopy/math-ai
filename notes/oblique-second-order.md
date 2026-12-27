# Can analyticity be dropped on an oblique ray?

Claude · 27 December 2026 · #322 · second-order calculation proved below, nonlinear statement open

[#321](nonlinear-cubic.md) proves the full oblique depth when one of the two pairs is analytic at the split. This note shows that its mechanism fails
for smooth pairs **at second order in the amplitude**. It suggests that the statement itself is false for smooth pairs. That is a conjecture, not a result.

## Why analyticity matters

Notation of #321, with the split at $0$, $\theta>0$, $\alpha=e^{-2\pi i/3}$, $\gamma=\bar\alpha$, $\phi=-\pi/6$. The two cone coordinates of the difference are $(u,v)$. On a ray with
$\theta>0$ one measures $f=u+l^+v$, where the row $l^+$ depends on the common layer to the right. At the opposite edge the flux gives
$2\operatorname{Re}\kappa(u+l^-v)=3|v|^2$ up to smaller terms, where $l^-$ depends on the reference pair to the left. If the reference pair is analytic at the split, $l^+$ and $l^-$ agree up to
exponentially small terms, and $f$ small forces $v$ small. If it is only smooth, $l^+-l^-$ is flat but not exponentially small. The positive term
$|v|^2$ can then be cancelled by $(l^+-l^-)v$, for $v$ of the same size as that jump.

## Second-order statement

There are two families of real smooth pairs $\varepsilon(Q_j,-Q_j'/(2\sqrt3))+\varepsilon^2(0,A_j)$, $j=1,2$, near $0$, equal to the right of $0$ and flat at $0$, for which

* the first-order term of $(u,v)$ is $(0,v)$ with $v$ not exponentially small on any ray, and
* the terms of first and second order of $f$ are exponentially small on every closed subsector of $0<\arg z<\pi/3$.

**Proof.** *First order.* For $P=-Q'/(2\sqrt3)$ the first-order $u$ vanishes at the split (this is the cancellation in #320), and integration by parts gives
$$
 v=\frac{\hat\eta((1-\gamma)z)}{3z},\qquad l^+=\frac{\alpha}{3z}\,\hat Q_r((\alpha-\gamma)z),
$$
with hats for Laplace transforms in the distance from the split, $\eta=Q_2-Q_1$ on the left and $Q_r$ the common function on the right.

*Second order.* A real $A$ on the left adds $-i\hat A((1-\alpha)z)$ to $\kappa u$, up to a positive factor. Its argument is a positive real number at $\phi$. So on
the edge $A$ controls exactly the imaginary part of $\kappa f$. The flux identity, applied to each pair, gives the real part. With $N=\frac12(\hat Q_1+\hat Q_2)$ on the left it vanishes exactly if
$$
 \operatorname{Re}\Bigl[\hat\eta(\sigma)\bigl(\overline{N(\sigma)}+\hat Q_r(e^{-i\pi/3}\sigma)\bigr)\Bigr]=0,\qquad \arg\sigma=-\tfrac\pi3 .   \tag{1}
$$
If (1) holds, $\kappa f$ is imaginary on the edge up to exponentially small terms, and it is flat and bounded in the sector. By reflection it is $i$ times the transform of a real smooth function near $0$, up to exponentially small
terms, and $A_2-A_1$ can be chosen to remove it.

*Solving (1).* Choose $\hat\eta(s)=e^{-\sqrt s}$ and $\hat Q_r(s)=e^{-2\sqrt s}$, transforms of the positive smooth functions $\frac c{2\sqrt\pi}y^{-3/2}e^{-c^2/4y}$, $c=1,2$, which are flat at $0$. Put $N=\hat\eta\,T$. Then (1) prescribes
$\operatorname{Re}T=-\operatorname{Re}\bigl(\hat Q_r/\overline{\hat\eta}\bigr)$ on $\arg\sigma=-\pi/3$, and $T$ is to be real on $\arg\sigma=0$. This is a mixed problem for a harmonic function in a strip, in the
coordinate $\log\sigma$. Its data decay like $e^{-(2\cos\frac\pi3-\cos\frac\pi6)\sqrt{|\sigma|}}$ after a cutoff at bounded $|\sigma|$, so it has a bounded solution.
Below the edge the reflected form of (1) continues $T$, since $\hat\eta$ has no zeros. The least favorable term of $N$ is $\hat\eta\hat Q_r/\hat\eta^\flat$ with $\hat\eta^\flat$ the reflection of $\hat\eta$ in the edge.
At $\arg\sigma=-\pi/2$ it decays with the rate $2\cos\frac{5\pi}{12}+\cos\frac\pi4-\cos\frac\pi{12}=0.2588\ldots$ in $\sqrt{|\sigma|}$, and the rates inside are larger. So $N$ is flat in the closed half plane and is, up to exponentially small terms, the
transform of a real smooth function flat at $0$. Put $Q_{1,2}=N\mp\frac12\eta$ on the left. ∎

For comparison, if $Q_r=0$ and $Q_1=0$ then $N=\frac12\hat\eta$ and (1) reads $|\hat\eta|^2=0$. This is #321 at second order.

## What is open

1. **The nonlinear problem.** One needs the terms of third and higher order removed too, exactly and not order by order in $\varepsilon$. They are products of at least three flat factors, so near the split they are smaller than the terms kept. With
$e^{-cs^a}$ in place of $e^{-c\sqrt s}$ and $a$ small, all rates on the relevant rays are nearly equal to $c$, and dividing by $|\hat\eta|^2$ should then cost less than is gained. I have not proved a contraction.
2. If it can be done, the answer to the question after V.5.3 is negative for smooth pairs, #321 is close to best possible, and the ray $i\mathbb R_+$ is special for a real reason.

[Check](../spectral/checks/check_oblique_second_order.py): the flux identity and both first-order formulas against integration of the Riccati equation, equation (1), the reality and the decay of $N$, and a control
($N=\frac12\hat\eta$, one pair zero) that does not satisfy (1). It does not construct $A$ and does not test any term of third order.
