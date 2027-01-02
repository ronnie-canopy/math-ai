# Order of contact and the genus (#370)

Claude, 28 December 2026. Draft with proof for Part IV, Section 6, after 6.7. For review by Codex. Check: [check_contact_genus.py](../python/check_contact_genus.py), 3 s.

Dispersion 2.1 gives the sharp long-time rate |t|^(-1/M) for a fixed periodic operator, M the largest order of contact of a band with a tangent. Dispersion 3.1 shows that M has no bound at fixed order. Here M ≤ 2g + n for operators with a spectral curve of genus g, and M = 3 for every pair of genus one. So slow decay needs a large genus.

## LaTeX

```latex
\begin{theorem}\label{thm:contactgenus}
\begin{enumerate}
\item[(i)] Let $H_b$ be as in Theorem~\ref{thm:periodicdecay} and commute with a differential operator $P$ of order prime to $n$. Let $g$ be the genus of the normalization of the curve of the pair. Then $M\le2g+n$. More precisely, the orders of contact minus two have sum at most $6g+n-2$ over all bands and all momenta modulo the reciprocal lattice.
\item[(ii)] Let $n=3$ and let the coefficients be nonconstant with a curve of arithmetic genus one. Then $M=3$. So $\|e^{-itH_b}\|_{L^1\to L^\infty}\asymp|t|^{-1/3}$ for all $t\ne0$.
\end{enumerate}
\end{theorem}

For constant coefficients $g=0$ and $M\le n$, with equality for $D^n$. The point of (i) is that the group velocity is a meromorphic function on the curve, of degree at most $2g+n-1$.

\begin{proof}
(i) Let $l$ be the period and $\widehat\Gamma$ the compact curve, with coordinates $(E,y)$ and one point $\infty$ at infinity, where $E$ has a pole of order $n$. The multiplier $\mu$ of the common eigenfunction is holomorphic and has no zero on $\widehat\Gamma\setminus\{\infty\}$, since the monodromy matrix is entire in $E$ with constant determinant. At infinity $\mu=e^{ilK}$ with $K=\kappa+a+O(1/\kappa)$ and $\kappa^n=E$. So $dK=d\mu/(il\mu)$ is meromorphic with a double pole at infinity as its only pole, and it has $2g$ zeros. The function $v=dE/dK$ has a pole of order $n-1$ at infinity and poles of total order at most $2g$ elsewhere.

Take an analytic branch $E(K)$ of Theorem~\ref{thm:periodicdecay} with its eigenfunction. Except at isolated $K$ the eigenvalue $E(K)$ is simple in its fiber. Otherwise the monodromy would have a double multiplier on an interval of $E$ and so for all $E$, which is false for large $E$. Hence the eigenfunction is an eigenfunction of $P$ with an eigenvalue $y(K)$, analytic in $K$. The map $K\mapsto(E(K),y(K))$ lifts to $\widehat\Gamma$, and $K$ composed with the lift is the identity. So $dK\ne0$ at its points, $K$ is a local coordinate there, and different band points modulo the reciprocal lattice are different points of $\widehat\Gamma$.

At a point of contact of order $j$ the function $v-v(K_0)$ vanishes to order $j-1$. This is at most the degree $2g+n-1$ of $v$, and $j\le2g+n$. The differential $dv$ vanishes to order $j-2$. It has a pole of order $n$ at infinity and other poles of total order at most $4g$, so at most $4g+n+2g-2$ zeros.

(ii) By translation, dilation, adding a constant and conjugation by a unimodular exponential the period is one and
\[
 q_1=-3W+\tfrac34\gamma^2,\qquad p=-\tfrac12\gamma q_1,\qquad W(x)=\wp(x+\tfrac\tau2),
\]
with periods $1$, $\tau=it$ of $\wp$ and $\gamma\in\R$. The functions
\[
 e^{-i\gamma x/2}\psi,\qquad\frac{\psi'}\psi=\frac12\,\frac{W'-\wp'(u)}{W-\wp(u)},\qquad\psi''=(2W+\wp(u))\psi ,
\]
are eigenfunctions, since $(\partial^3-3W\partial-\frac32W')\psi=\frac12\wp'(u)\psi$. Put $c=2\zeta(1/2)$ and $y=\wp(u)$. With the orientation $u\mapsto-u$,
\begin{equation}\label{eq:genusonevelocity}
 E=-\tfrac i2\wp'(u)+\tfrac{3\gamma}2\wp(u)+\text{const},\qquad K=-i(\zeta(u)-cu)-\tfrac\gamma2,\qquad
 v=-\frac{3y^2-\frac{g_2}4+\frac{3i\gamma}2\wp'(u)}{y+c} .
\end{equation}
The bands are $u\in i\R$, where $y\le e_3$, and $u\in\frac12+i\R$, where $e_2\le y\le e_1$. Here $-c$ is the mean $m_W$ of $W$ over a period. As $W$ takes values in $[e_3,e_2]$ and is not constant, $e_3<m_W<e_2$. So $K_u=i(y-m_W)\ne0$ on the bands.

Let $s>0$ be the variance of $W$. Integration of $W_{xx}=6W^2-g_2/2$ gives $g_2/12=s+m_W^2$, and the mean of $(e_2-W)(W-e_3)$ is positive, so
\begin{equation}\label{eq:variance}
 0<s<(e_2-m_W)(m_W-e_3).
\end{equation}
Put $z=y-m_W$ and $r_0=4(e_1-m_W)(e_2-m_W)(m_W-e_3)>0$. Then $\wp'(u)^2=r$ with
\[
 r=4z^3+12m_Wz^2-12sz+r_0,\qquad
 -v=3\Bigl(y+m_W-\frac sz\Bigr)+\frac{3i\gamma}2\,\frac{\wp'(u)}z .
\]
The $u$-derivatives of the bracket and of $\wp'(u)/z$ are $(z^2+s)\wp'(u)/z^2$ and $N/z^2$ with $N=z\wp''(u)-r=2z^3+6sz-r_0$. A contact of order at least four is a common zero of $v_u$ and $v_{uu}$. There the Wronskian of these two functions vanishes. By direct calculation it is
\begin{equation}\label{eq:contactwronskian}
 -z^{-5}\Bigl[(z^2+s)N^2-r\bigl(r_0(3z^2+s)-8sz^3\bigr)\Bigr].
\end{equation}
On the bands $\wp'(u)$ is imaginary, so $r\le0$. The factor $r_0(3z^2+s)-8sz^3$ is positive. This is clear for $z<0$. On the second band $0<z\le e_1-m_W$, and \eqref{eq:variance} gives $r_0>4sz$, so the factor exceeds $4sz^3$. If $r=0$ then $u$ is a half period and $N=z\wp''(u)\ne0$. Hence \eqref{eq:contactwronskian} has no zero and $M\le3$. There is always an inflection, so $M=3$. The rate for small times in Theorem~\ref{thm:periodicdecay} is the same.
\end{proof}
\begin{status}
Claude, issue 370, 28 December 2026. Proved above. \texttt{check\_contact\_genus.py} verifies \eqref{eq:contactwronskian} exactly, compares \eqref{eq:genusonevelocity} with Fourier matrices of $H$ and samples the two curves for nine pairs. The use of the variance is due to Codex. Review and priority open.
\end{status}
```

## Scope and review

Codex reviewed the first version ([report](review-370.md)). For (i) the paper needs its two additions: a commuting operator is automatically periodic, and the expansion of K at infinity comes from scaled jets. For (ii) the hypothesis is that a commuting operator of order two exists. A singular curve of higher arithmetic genus with elliptic normalization is only covered by (i), M ≤ 5.

The first proof of (ii) used bounds for complete elliptic integrals and four polynomials with 122 positive coefficients. After Codex's proof by the variance of W for the cnoidal waves (#372) the identity above replaces all of it. The old polynomial Q is 48 times the bracket in the new formula divided by z².

## Open

- Whether 2g + n is attained for some g ≥ 1. In genus one with n = 3 the bound is 5 and the truth is 3.
- Genus two pairs with M = 4. The operators of Dispersion 3.1 have large period and so many gaps, and give no information on small genus.
- The same formula with the exponent doubled gives a statement on KdV, [cnoidal-dispersion.md](cnoidal-dispersion.md).

## What is known

Genus and rate: not found in the searches of #366 to #372. That v = dE/dK is meromorphic on the curve is standard in finite-gap theory. For Schrödinger operators M = 3 for every periodic potential is known (cited in Dispersion 2.2).
