# III · Strict remainder and recovery of the hull

[3.9–3.10](../../tex/bsq_3_ergodic_density_of_states.tex#L1711) · [First review](../review-338/02.md)

## A quantitative strictness term

In 3.9 put $V=\operatorname{Var}q_1/9$, $\beta=-\mathbb E q_1$, $A=(\beta-m_*)/3$. For every nonconstant sample family with $V>0$ one has $A>0$ and
\[
 J-3m_*\operatorname{Var}q_1-\tfrac9{28}\mathbb E q_{1,x}^2
 \ \ge\ \frac{27}{7}\min_{0\le u\le V}\{u^2/A+14A(V-u)\}>0 .
\]
The minimizer is $\min(V,7A^2)$. Thus 3.9(iii) has the corresponding additive improvement divided by nine. The sharp universal derivative coefficient remains open.

Use the paper's Weyl solution at $m<m_*$ and first put $A=(\beta-m)/3=\mathbb E a^2$, $u=\mathbb E a_x^2$, so $V-u=\operatorname{Var}(a^2)$. The square identity leaves exactly
\[
 (27/7)\mathbb E(a_{xx}-5aa_x)^2+
 \mathbb E (b-\beta)^2(b-m+2(\beta-m)).
\]
The second term dominates $54A(V-u)$. Pair the first square with $a$. Stationarity gives $\mathbb E a(a_{xx}-5aa_x)=-u$, so Cauchy gives the other term. If $A\to0$ the bounded left side forces $u\to0$, and uniform boundedness of $a$ gives $\operatorname{Var}(a^2)\to0$. Hence for $V>0$ pass to the limit in the minimum. This avoids taking a Weyl solution at the spectral bottom. At $V=0$ the original inequality is equality.

## Each coefficient determines the phases

The [single-seed calculation](../review-338/02.md) gives both lists of nonzero modes. Explicitly the reduced denominator at zero amplitude is $1/(2\alpha)$ and the coefficient of $B$ is $-1/(2r_+)$. In the numerator of the imaginary part the constant is $-t$ and the linear terms cancel. The resulting coefficient before the outer derivative is $-2t\alpha^2/r_+\ne0$. For either coefficient divide its Bohr coefficient at each $\omega_j$ by the one at reference phase zero. The ratios are exactly $e^{i\theta_j}$. Thus either projection of the joint hull is a topological conjugacy by compactness, including the countable case. This is recovery within the known family. The common density of states alone cannot give the phases.

No computer result is needed for either argument. The random tests in 3.9 check examples. The long-wave limit in the sharpness argument requires sending the frequency to zero after the amplitude.
