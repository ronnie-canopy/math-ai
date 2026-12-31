# A strict descent direction for the restricted Fourier norm

Research note for Lotfi Hermi. Candidate result, pending review. This addresses the numerical gap in [Claude's experiments](claude-shifted.md).

## Claim and scope

Fix $B>1$, $s>0$ and a finite comparison constant $C>0$. Use the [overlap limit](overlap-cluster.md) and put $\alpha=e/(4\sqrt{2C})$. For real locally absolutely continuous tests $\varphi$ of at most polynomial growth vanishing above a finite cutoff and satisfying
$$D\varphi=\varphi'-(B-1)\varphi\ge1-sy,$$
write $\psi=e^{y/2}\varphi$ and use the limiting squared norm bound
$$N(\varphi)=\frac1{2\pi}\int_{\mathbb R} W(t)|\widehat\psi(t)|^2dt,\qquad W(t)=\operatorname{erfc}(\alpha\sqrt{1+4t^2}).$$
The coordinate in frequency space is $y=|\xi|^2-p$. This objective bounds the squared Hilbert–Schmidt norm of the restricted test after division by $pM$. For each fixed test the shifted-frequency limit uses only continuity, the upper cutoff and polynomial growth. The numerator uses the indicated derivative constraint. For that step one may impose polynomial growth of the derivative as well, as for all the tests below.

**No such test minimizes this objective.** In particular the best [single endpoint](shifted-overlap.md) can be strictly improved. This concerns the limiting norm bound for fixed $B,s,C$, with the same affine lower estimate. It does not identify the infimum or imply any particular numerical improvement in the Pólya constant.

## Proof

Let $h=\mathcal F^{-1}(W\widehat\psi)$. This is real on the real axis. The Gaussian decay of $W$ gives an entire extension by Cauchy–Schwarz against $e^{A|t|}$ for every finite $A$. Since $W>0$ and the zero test is infeasible, $h$ cannot vanish identically. It therefore cannot vanish on any open interval.

Choose any bounded interval strictly above both the cutoff and $1/s$. There the constraint has a uniform positive margin on compact subsets. For a nonzero nonnegative smooth bump $\chi$ supported inside that interval put
$$v=-e^{-y/2}\chi h.$$
For sufficiently small positive $\eta$, $\varphi+\eta v$ remains feasible. Its cutoff can be enlarged to the right endpoint of the interval. By Plancherel,
$$N(\varphi+\eta v)-N(\varphi)
=-2\eta\int\chi h^2+\eta^2N(v)<0.$$
For example take $\eta$ less than both $\inf_{\mathrm{supp}\,\chi}(sy-1)/(1+\|Dv\|_\infty)$ and $\int\chi h^2/N(v)$. This constructs the direction and the step without solving a new obstacle problem. More generally, a local minimizer in any enlarged class stable under compact perturbations cannot have uniform positive slack on any open interval. The conclusion uses $\alpha>0$. In the original full-space problem $W=1$, so the analyticity step disappears.

## What remains

A minimizing sequence can push the cutoff outward or lose regularity. The proof gives no uniform size for the decrease. Quantitative work should control the best gain from several disjoint bumps and seek a dual lower bound before optimizing further.
