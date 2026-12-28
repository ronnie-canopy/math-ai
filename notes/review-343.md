# Paper III · The gradient coefficient is not sharp · #343

[Theorem 3.9(i,iii)](../bsq_3_ergodic_density_of_states.tex#L1711) · [Exact algebra](../spectral/checks/check_gradient_gain.py)

Let $C_*$ be the best coefficient of $\mathbb E q_{1,x}^2$ when the coefficient of $m_*\operatorname{Var}q_1$ is fixed at three. Then
\[
 \boxed{\quad \frac{611}{1728}\le C_*\le
 \frac{5896128114465701116089}{14520441524732128000000}<0.407 .\quad}
\]
In particular $9/28$ can be increased to $611/1728=0.35358\ldots$ for either sign of $m_*$. In (iii) this raises $1/28$ to $611/15552$. The upper bound concerns (i) alone. The example need not have the density of states of a constant pair. The exact optimum remains open.

## Proof of the improved lower bound

Use the same stationary Riccati solution as the paper at $m<m_*$, and write
\[
 v=a_x,\quad X=v_x,\quad Y=av,\quad A=\mathbb E a^2,\quad
 h=A-a^2,\quad F=-ah,\quad R=X-5Y,\quad P=h^2(a^2+2A).
\]
The two identities in the paper, with the discarded terms retained, give
\[
 \frac{J-3m\operatorname{Var}q_1}{27}
 =\frac3{28}\mathbb E(X+2Y)^2+\mathbb E(R^2/7+P),
 \qquad q_{1,x}=-3(X+2Y).
\]
The useful extra identity is
\[
 2\mathbb E Y^2=\mathbb E(hv^2-RF).
\]
Indeed $\mathbb E YF=0$ by stationarity and $\mathbb E XF=-\mathbb E(3a^2-A)v^2$.

With $w_+=\max(w,0)$ and $w_-=\max(-w,0)$, use
\[
 hv^2\le 4h_+^3-4h_+^2 v+\tfrac32 v_+^3+\tfrac1{16}v_-^3.
\]
For $h\le0$ this is immediate. For $h>0$ divide by $h^3$ and put $t=|v|/h$. On the negative branch the slack is $4+t(t-8)^2/16$. On the positive branch it is $3t^3/2-t^2-4t+4$. Writing $u=t-1$, the latter is $1/2-3u/2+2u^2+3tu^2/2>0$.

The linear term has zero expectation since its coefficient depends only on $a$. Also $-RF\le R^2/8+2F^2$ and $4h_+^3+2F^2\le2P$. Differentiating $a v_\pm^2$ in the mean gives
\[
 \mathbb E v_+^3=-2\mathbb E[XY\mathbf1_{v>0}],\qquad
 \mathbb E v_-^3=2\mathbb E[XY\mathbf1_{v<0}].
\]
These functions are continuously differentiable through $v=0$. Substitution and division by two give
\[
 \mathbb E(R^2/7+P)\ge
 \mathbb E\left[\tfrac{9}{112}(X-5Y)^2+Y^2+c(v)XY\right],
 \quad c(v)=\begin{cases}3/2&v>0,\\-1/16&v\le0.\end{cases}
\]
The two quadratic forms on the right dominate
$(C/3-3/28)(X+2Y)^2$ with $C=63/124$ and $611/1728$ respectively. To verify, put $b=(1,2)^t$ and
\[
 M_c=\begin{pmatrix}9/112&-45/112+c/2\\-45/112+c/2&337/112\end{pmatrix}.
\]
Both are positive definite and the minimum on $b^tz=1$ is $1/(b^tM_c^{-1}b)$. Take the smaller coefficient and multiply by 27. Only $m$ on the left depends on the auxiliary level, so passage to $m_*$ is immediate. The paper's long-wave example still shows that three cannot be increased.

## Upper bound from a periodic test

Take $a=-\sum_{j=1}^{30} b_j\sin(jx)/1000$ with
\[
 (b_j)=(1549,424,469,305,245,185,145,113,88,69,54,43,34,27,21,
 17,13,10,8,6,5,4,3,3,2,2,1,1,1,1)
\]
and $q_1=-3(a_x+a^2)$, with uniform random translation and $p=0$. This is a smooth ergodic example. The operator $-3\partial^2-q_1=3(\partial-a)^*(\partial-a)$ has bottom zero by cutting off the positive periodic solution $\exp(\int_0^x a)$. Subtracting any positive constant from $q_1$ raises the bottom by that constant and leaves $J-3m_*\operatorname{Var}q_1$ unchanged, so the same upper bound holds with strictly positive bottom.

For a reproducible finite calculation, put $p_0=0$, $p_{\pm j}=\pm b_j/2000$, zero elsewhere. The Fourier coefficients of $q_1$ are $q_j=3(jp_j+\sum_l p_l p_{j-l})$. The upper fraction is exactly
\[
 \tfrac34-\frac{\sum_{i,j} q_i q_j q_{-i-j}-q_0^3}{\sum_j j^2 q_j^2}.
\]
The list was found by numerical exploration. Only finite rational arithmetic is used to check the example. The proof of the lower bound uses no numerical input. The [earlier remainder](review-341/III.md) can separately be retained by taking the better of the two bounds. Adding both improvements would require another argument.
