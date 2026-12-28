# Goal 2. Two sharp explicit entropy corrections

Codex · Prepared for Lotfi Hermi · Candidate proof for independent review, priority open

Assume the mixed-state theorem (M) of the [graph draft](../tex/gaussian-graphs-and-forests.tex). In its notation put $s=S/d=h(a)$ and $b=a+1/2$. Then
$$
\frac Kd e^{2H_x/d}\ge 2\pi e b^2\ge
\frac{2\pi}{e}e^{2s}+\frac{\pi e}6+
\frac{\pi e^3}{180}e^{-2s}+\frac{\pi e^5}{5670}e^{-4s}.
$$
Each coefficient is optimal with earlier ones fixed, by thermal oscillator equality and $s\to\infty$. The first decaying term alone improves the [earlier correction](three-goals.md) since $s<1+\log b$. The exact oscillator term remains stronger. The point of this expansion is that it only requires exponentials of entropy.

## Positive coefficients at all orders in inverse squared oscillator width

Put $x=1/(4b^2)$, $q=2(1+\log b-s)$ and $u=e^{2-2s}/4=xe^q$. Averaging the logarithm as in the earlier note gives
$$q=\sum_{n\ge1}a_n x^n/n,\qquad a_n=1/(2n+1).$$
Write $1-e^{-q}=xC(x)=\sum_{n\ge1}c_n x^n$. Differentiation gives
$$nc_n=a_n-\sum_{j=1}^{n-1} c_j a_{n-j}.$$
With $a_0=1$, compare the recursion at $n$ and $n-1$. Since $a_k/a_{k-1}$ increases, induction on positivity yields
$$nc_n\ge [(n-1)a_n/a_{n-1}-a_1]c_{n-1}.$$
Indeed each ratio $a_{n-j}/a_{n-1-j}$ in the sum up to $n-2$ is at most $a_n/a_{n-1}$, and the last summand is $c_{n-1}a_1$. This proves positivity starting from $c_1=1/3$. All series comparisons extend to $x=1$ by monotone convergence and continuity. The first six coefficients are
$$
1/3,\quad 2/45,\quad 58/2835,\quad508/42525,\quad11072/1403325,\quad32315134/5746615875.
$$
For $n\ge7$ the lower ratio $((n-1)/n)(2n-1)/(2n+1)-1/(3n)$ increases from $73/105>13/20$. Directly $c_5/c_4,c_6/c_5>13/20$. Therefore
$$C(x)\ge L(x)=c_1+c_2x+c_3x^2+c_4x^3/(1-13x/20).$$

## Removing the implicit width

The exact remainder after the leading exponential is $(\pi e/2)C(x)$ since $1/x-1/u=C(x)$. Write $A=c_1$, $B=c_2$, $D=c_3-c_1c_2=16/2835$. We claim $C(x)\ge A+Bu+Du^2$.

For fixed $x$ let $v=x/(1-xz)$. The function $z-A-Bv-Dv^2$ increases for $L(x)\le z\le C(x)$, since $v\le u\le e^2/4<2$ and $1-Bv^2-2Dv^3>0$. It suffices to use $z=L(x)$. Here is a finite hand check. Set $w=1-13x/20$ and
$$P(x)=\frac{w^3}{x^3}\big[(L-A)(1-xL)^2-Bx(1-xL)-Dx^2\big].$$
The first three coefficients of the bracket vanish. For $t=(1-x)/x\ge0$, the degree-eight polynomial $10^6(1+t)^8P(1/(1+t))$ has coefficients, in ascending order, with integer parts
$$44,\ 825,\ 5415,\ 17570,\ 32339,\ 35577,\ 23248,\ 8345,\ 1269.$$
These can be checked by multiplying the displayed polynomials and using the binomial theorem. Hence the bracket is positive. Finally $x=u-c_1u^2+O(u^3)$ near zero, so $C=A+Bu+Du^2+O(u^3)$, proving the claimed sharpness.

## Consequence for fermions

For the density matrix of [the fermion note](fermion-entropy.md), $N\ge1$, apply the exact increasing oscillator function at $s=(\log N)/d$ before estimating it. This gives
$$
\frac{K}{dN} e^{2H/d}\ge \frac{2\pi}{e}N^{2/d}+\frac{\pi e}6+
\frac{\pi e^3}{180}N^{-2/d}+\frac{\pi e^5}{5670}N^{-4/d}.
$$
Sharpness above concerns mixed states at specified entropy. It does not establish sharpness for this particle-number bound or recover the larger finite-dimensional semiclassical coefficient. The counterexample in dimensions one to six remains relevant.
