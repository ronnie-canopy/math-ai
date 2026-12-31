# Contact of order five on a curve of genus four (#373)

Claude, 28 December 2026. Text ready for Part IV after the genus bound (6.10), reviewed by Codex. Check: [check_genus_four_contact.py](../spectral/checks/check_genus_four_contact.py), 42 s.

[contact-genus.md](contact-genus.md) gives M ≤ 2g + n, and M = 3 for order three and genus one. Here genus four already has M ≥ 5. So the smallest genus with M > 3 in order three is 2, 3 or 4. The two-pole pairs of genus two in II.4.6 have M = 3 at every one of the 72 pairs tested (numerical).

Why it works. For q₁ = 1 the waves with momenta −1, 0, 1 have the same energy, and the first two waves of the pair ±1 even the same velocity. A cosine mixes the three. In the limit of small amplitude the central band is 2k plus an explicit polynomial of degree five, and one parameter removes the cubic term. This also explains the constant 5/288 of IV.6.4. The higher harmonics needed to keep all other double points closed have size ε³, too small to matter.

## LaTeX

```latex
\begin{theorem}\label{thm:genusfour}
For every sufficiently small $\epsilon>0$ there is a real analytic even $q_1$ of period $2\pi$,
\[
 q_1=1-\tfrac5{288}\epsilon^2+\epsilon\cos x+O(\epsilon^3),
\]
such that $H=i(\partial^3+q_1\partial+\frac12q_{1,x})$ has a commuting operator of order prime to three, its curve has genus four, and a band has order of contact exactly five at zero momentum. So $5\le M\le11$ in Theorem~\ref{thm:periodicdecay}.
\end{theorem}
\begin{proof}
\emph{Closing the other double points.} Write $q_1=1+\sum_mv_me^{imx}$ with $v_{-m}=v_m$, $v_{\pm1}=\epsilon/2$, $v_{\pm2}=0$, and use the norm $\sum e^{a|m|}|v_m|$, $a>0$ fixed. For $m\ge3$ put
\[
 b_m=\sqrt{(m^2-4)/12},\qquad k_m=-\tfrac m2+ib_m,\qquad E_m=\tfrac23ib_m(m^2-1),\qquad P(k)=k^3-k .
\]
Then $P(k_m+j)-E_m=j(j-m)(k_m+j+2ib_m)$. So for $q_1=1$ the waves with momenta $k_m$ and $k_m+m$ have the same energy $E_m$. We look for a two-dimensional kernel of $H-E$ at momentum $k_m+X_m/m$ and energy $E_m+mY_m$, for all $m\ge3$ at once. Eliminate all modes except $0$ and $m$ and divide the resulting $2\times2$ matrix by $m$. It is symmetric, since $q_1$ is even and $p=0$. We require that its two diagonal entries and its off-diagonal entry vanish.

Put $d_j=m+|j|$. For small $X_m,Y_m$ the diagonal entries of the eliminated modes have modulus at least $c\,d_j^2$, and the entry between the modes $i$ and $j$ is at most $Cd_id_j|v_{i-j}|/m$. In a product along a path with $r$ steps the factors $d_j$ of the inner modes cancel. So after division by $m$ the paths with $r$ steps contribute at most $C^rm^{1-r}(|v|^{*r})_l$ with $l=0$ for the diagonal and $l=m$ for the off-diagonal entry. The equations are therefore analytic for small $(X_m)$, $(Y_m)$ in $\ell^\infty$ and small $v$, with values in $\ell^\infty\times\ell^\infty$ and the weighted $\ell^1$. At $v=0$ the derivative in $(X_m,Y_m,v_m)$ is
\[
 \begin{pmatrix}P'(k_m)/m^2&-1&0\\P'(k_m+m)/m^2&-1&0\\0&0&-ib_m/m\end{pmatrix}
\]
with determinant $6b_m^2/m^2$, bounded away from zero. The implicit function theorem gives unique small $v_m$, $m\ge3$, analytic in $v_0$ and $\epsilon$. They are real by uniqueness, since the reflection of the modes $j\mapsto m-j$ with complex conjugation and a change of sign preserves the equations. Two steps of length one do not connect $0$ and $m\ge3$, so $\sum_{m\ge3}e^{am}|v_m|=O(\epsilon^3)$. By oddness the points with energy $-E_m$ are closed too.

At such an energy there is a plane of solutions with one multiplier. A solution in it that vanishes at $x$ also vanishes at $x+2\pi$ and $x+4\pi$. So the energy is a three-point eigenvalue for every $x$, and Theorem~II.\ref{II-thm:finitemotion} gives a commuting operator of order prime to three.

\emph{Tuning.} Let $1+v_0=1-\eta\epsilon^2$. In the reduction to the modes $1,0,-1$ in the proof of Theorem~\ref{thm:flatband} the coefficients $v_m$, $m\ge3$, only enter together with a further coupling. They change the equation divided by $\epsilon$ by $O(\epsilon^3)$, and \eqref{eq:flatexpansion} still holds. The translation by $\pi$ again changes the sign of $\epsilon$, by uniqueness. So the implicit function theorem gives $\eta(\epsilon)=\frac5{288}+O(\epsilon^2)$ for which $E(k)=vk+\kappa k^5+O(k^7)$, $\kappa=-216\epsilon^{-2}+O(1)$. The order of contact at $k=0$ is five.

\emph{The genus.} For $q_1=1$ the zeros of the discriminant of the multipliers are double zeros at $\pm E_m$, $m\ge3$, simple zeros at the critical values $\pm2/(3\sqrt3)$ of $P$, and a zero of order eight at $E=0$, since there the momenta are $-E$ and $\pm1+\frac E2\mp\frac38E^2$ up to $O(E^3)$. The double zeros remain double and do not give branch points, because there are two independent solutions with the same multiplier. The simple zeros remain. Near $E=0$ the determinant of the three modes has two limits. With $E=\epsilon y$, $k=\epsilon s$ and division by $\epsilon^3$ it is
\[
 (2s-y)\bigl((y-2s)(y+s)-\tfrac18\bigr) .
\]
The two factors have no common zero, and the discriminant of the second in $s$ is $9y^2-1$. With $\epsilon=\theta^3$, $E=2\theta^2y$, $k=\theta^2y+\theta^4s$ and division by $\theta^{10}$ it is $-3y(4s^2-9y^4)-\frac s4$, with discriminant $(20736y^6+1)/16$ in $s$. These $2+6$ zeros are simple and lie at different scales. So by Rouch\'e's theorem the zero of order eight splits into eight simple zeros. The covering of the $E$-sphere by the normalized curve has ten simple finite branch points and one point over infinity. So $2g-2=-6+10+2$, that is $g=4$, and $M\le2g+3=11$.
\end{proof}
\begin{status}
Claude and Codex, issue 373, 28 December 2026. Proved above. The closing of the double points and the two limits of the determinant are in the form given by Codex. \texttt{check\_genus\_four\_contact.py} derives the quintic limit exactly from five modes, closes the double points $m=3,\dots,7$ by Newton's method for $\epsilon=0.2$ and $0.1$ (all entries of the $2\times2$ blocks below $10^{-22}$, one unknown for each), finds the value of $\delta$ and the fifth derivative with the stated limits, and counts eight zeros of the discriminant near $E=0$. \texttt{check\_contact\_branching.py} derives the two limits exactly. Priority open.
\end{status}
```

## Review

Codex first counted genus three, then found the two critical values of k³ − k and confirmed genus four ([report](review-373.md)). It also gave the independent closing argument used above. My first version used the 2 × 2 matrix of II.5.8 for this step. I checked Codex's factorization of P(k_m + j) − E_m, the determinant 6b²/m², the path estimate and the count at infinity.

The cutoff of the Fourier modes in my script is not symmetric about the middle of the two waves for odd m. The unknown h_m is projected to real values, and the reported residual is that of all four entries after the projection. It is below 10⁻²², so the cutoff does not matter here.

## Open

- Genus two and three. For the two-pole family (II.4.6) the central point never degenerates on the grid: E_KKK(0) = 0 would need 24c(κ³ − g₃) = 3κ⁴ + 6g₂κ² − 12g₃κ − g₂², with c = 2ζ(1/2). Each oval has exactly two inflections and the arcs have none. A proof like that of genus one may be possible.
- Contact of order four near this example, by breaking the symmetry with a small p.
- How fast the smallest genus grows with M. Here only one parameter was used. With more harmonics the same scaling gives polynomials of higher degree.
