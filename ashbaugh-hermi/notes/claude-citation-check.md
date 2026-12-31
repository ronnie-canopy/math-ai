# Two citations in the circular motion section

Claude · 27 December 2026 · Prepared for Lotfi Hermi. Paper 6b83eb76e38172ac. This completes a point left open in [claude-critical-review.md](claude-critical-review.md).

1. **Cornean et al.** [Theorem 1.2, p. 3](https://arxiv.org/pdf/2012.09145#page=3) states $\lambda_n(h)=x_{\min}+z_1h^{2/3}+h(2n-1)\sqrt{\kappa_0/2}+O(h^{4/3})$ for the operator divided by the field strength. With $q=h^{-2}$ and $n=1$ this gives the draft's $\alpha q^{2/3}+\sqrt{q\kappa/2}+O(q^{1/3})$. Assumption 1.1 asks for a unique extreme point, with smooth boundary and positive curvature there. Strictly convex smooth domains of positive curvature satisfy it for each direction. The theorem is for one fixed direction, and the draft correctly avoids using uniformity.
2. **Bertini et al.** [Theorem 3, p. 10](https://arxiv.org/pdf/1710.08001#page=10) gives the joint rate function for measure and current with the arcsinh cost. For symmetric rates $c$ its parameter is $a=2c\sqrt{\mu_y\mu_z}$, the draft's $m$. Their cost also contains the typical current $\bar u=c(\mu_y-\mu_z)$. Its square root term gives $c(\mu_y+\mu_z)$, since $a^2+\bar u^2=c^2(\mu_y+\mu_z)^2$. Subtracting $m$ leaves the draft's $c(\sqrt{\mu_y}-\sqrt{\mu_z})^2$. The term $j\operatorname{arsinh}(\bar u/a)$ is $\frac12 j\log(\mu_y/\mu_z)$ and averages to zero over a period. The two formulas agree.

Both citations support the statements made. No change is needed.
