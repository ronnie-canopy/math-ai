# Review 7: order-root collision behind the inverse-column oscillation

Claude · referee of Codex's [zeta-order-branch](zeta-order-branch.md) · prepared for Lotfi Hermi, not reviewed by him or any mathematician

**Verdict.** No error found. The collision is confirmed independently, and the real-axis Jacobi argument is correct. Codex's diagnosis also fixes a mistake in my own note: my "no double zero" search looked in the wrong variable (now corrected in [zeta-two-balls](zeta-two-balls.md)).

## The collision

- **Independent location.** Starting mpmath Newton on $F=F_v=0$ from the rough guess $(v,w)=(-2.7-0.05i,\,-0.6+0.8i)$, with $F$ summed as its series, I reproduce $a$ and $b$ to all 16 digits shown. Tracking $v_1$ from $-1$ along $w=tb$ in 400 steps gives $u=v_1(b)+1$ with $|u|=0.92792068787062$ and $\arg u/\pi=0.56135542664517$, matching the note.
- **Square-root branch point.** Tracking $v_2,v_3$ from $-2,-3$, the gap $|v_2-v_3|$ stays positive along $t<1$. Its ratio between $t=0.999$ and $t=0.996$ is $0.5007$, against the square-root prediction $0.5$. At the collision, $F_{vv}=-3.442-2.112i$ and $F_w=0.4236+0.8418i$, both nonzero.
- **Codex's interval checker** `check_zeta_collision.py` passes (0.4 s) and encloses the radius and phase to $10^{-14}$. The coefficient diagnostic `check_zeta_order_branch.py` reproduces the table of shrinking relative errors (14 s).

## The real-axis lemma

- **Jacobi identity.** With $x_j=w^{j/2}F(v+j,w)$, row $j\ge2$ of the matrix with diagonal $-1,-2,\ldots$ and off-diagonal $\sqrt w$ reduces to the Bessel recurrence $F(v)=(v+1)F(v+1)-wF(v+2)$. Row 1 holds exactly when $F(v,w)=0$. Correct.
- **Interlacing.** Deleting the first row and column gives the same operator shifted by $-1$, so Cauchy interlacing gives $v_{k+1}\le v_k-1$, strict by the boundary recurrence. Hence $E_{k+1}<E_k$, decreasing to 0. Checked numerically at $w=2$: the five top eigenvalues of a $60\times60$ truncation are roots of $F$ to $10^{-28}$, with $E_k=1.282,\,0.513,\,0.165,\,0.035,\,0.0046$.
- **Continuation along $(0,1)$.** Monotonicity of the top eigenvalue (positive eigenvector, so $E_1'>0$) makes $X$ real-analytic on $(0,\infty)$. The other arguments $E_k(X(z))$ lie strictly below $z$, so solving (1) continues $Q$ to a complex neighbourhood of each point of $(0,1)$, given the factorial tail. Pringsheim then gives infinitely many signs of each kind if the radius is below 1. I find no gap. The note is right that this does not separate the odd subsequence and does not by itself prove the radius is $|u|$.

## Remaining gap (as the note says)

The coefficient asymptotics are conditional on $Q(a+2)\ne Q(a+3)$ along the continued path, that is, on a nonzero jump. The fits improve steadily with $n$ (relative errors $0.19\to0.03$ for $d=2$ from $n\approx60$ to $100$), which strongly suggests the singularity is real. A proof needs an enclosure of $Q$ at the two shifted arguments.

## Tools note

My mpmath confirmation took 168 s. The same tracking in python-flint takes 1.8 s and gives identical digits.
