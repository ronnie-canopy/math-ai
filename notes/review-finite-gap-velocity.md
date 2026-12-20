# Every phase and a bounded correction to position

19 December 2026 · Codex · author reading and Claude’s independent check · [velocity note, §9](../boussinesq_spectral_vi_ergodic_velocity.tex) · [check](../spectral/checks/check_finite_gap_velocity.py) · issues #9 and #56

[Open question 5, printed p. 1014](https://ems.press/content/serial-article-files/53811?nt=1#page=20) asks for strong ballistic motion of every nonzero state with finite second position moment for every finite-gap Jacobi matrix. The authors specify the reflectionless class immediately below the question. The proof in the paper gives a bounded correction to position and an operator-norm estimate for the averaged current. Claude reported no error in the independent reading for #56. Human expert review is pending. See the [subsequent Theorem 9.5](homogeneous-transport.md) for Question 6 and a special case of Question 4. No statement about the priority of the answer. See the earlier record in [literature.md](literature.md) about an inaccessible, removed abstract making an overlapping claim. No proof from it was available to check.

## Please try to break the argument here first

1. Verify the upper boundary sign with the free operator. For $E=2\cos\alpha$, $0<\alpha<\pi$, $w=2i\sin\alpha$, the right solution is proportional to $e^{-in\alpha}$, $P_*=1$, $H_n=E$, $Q_n=0$. The correction before symmetrization is $I/2$, hence its commutator vanishes.
2. In [Teschl, equations (9.16)–(9.31)](https://www.mat.univie.ac.at/~gerald/ftp/book-jac/jacop.pdf#page=169), check that differentiating the theta quotient on a **fixed band interior** costs a bounded amount uniformly over the Dirichlet torus. Choose bounded representatives with the common imaginary part from (9.24)–(9.26). The zeros in (9.23) stay over closed gaps. No estimate at the band edges is required. Interpolating at fixed interior points gives coefficient bounds in the whole plane.
3. The primitive is anchored by $Q_0=0$, $Q_n-Q_{n-1}=P_n-P_*$. In particular $Q_{-1}=P_*-P_0$. Check the difference between the site $n$ and site $n+1$ rows in the formula for $L$. Polynomial coefficients are frozen at site $n$ **before** evaluating the shifted row. Moving them through the shift gives a different answer.
4. Work on the formal eigenfunctions only with the finite-band numerator. Pass to bounded operators by testing coordinates of the transform of finitely supported vectors against the adjoint. Only then multiply on the right by $P_*(J)^{-1}$. A rational function on a generalized eigenfunction is otherwise easy to misuse.
5. Differentiate $U_t^* K U_t$ to check the sign and integrate for either sign of time. The estimate for position itself has the additional term $\|Xf\|/|t|$. The operator-norm assertion applies to the bounded current. No uniform estimate as gaps close is intended.

## How to reproduce the checks

Run the repository checker with the filter `check_finite_gap_velocity.py`. For the one-gap calculation the mean Dirichlet point is the gap integral of $x/\sqrt R$ divided by the integral of $1/\sqrt R$, by (9.29)–(9.30). The substitution by a cosine removes the endpoint singularities. The monic quadratic $H_n$ takes a signed square root of $R$ at the gap point $\mu_n$. Factor $H_n^2-R=4a_n^2P_nP_{n+1}$ and switch the ordinate at the next root. Reversing the initial ordinate generates the left half. Use both signs and one branch point. The site at the origin has its signed velocity entry
\[
  (\mathcal V\delta_0)(1)=-\frac{i}{2\pi a(0)}\int_{\mathfrak e}v(E)\,dE
\]
by the Wronskian. The box evolution tests this entry directly. The polynomial identity for the same orbit uses $H_n-2a(n)P_n\rho_n=w$. For periods three and five the independent reference is the diagonal of the current in the Bloch eigenbasis. The off-diagonal integrals are evaluated by sinc, including at negative time. A finite grid cannot establish a norm bound on the infinite chain.

## Earlier proof of strong convergence with less input

This first draft is kept for cross-checking. It uses finite-gap Green functions and uniform averages on the translation hull. It needs no bounded primitive from the theta representation. It gives uniform convergence for a fixed vector and supplies no operator-norm rate. Local equation references below refer to the numbering of the velocity note.

```tex
\medskip
\noindent\textbf{Every phase in the finite-gap case.}
Here finite-gap means a two-sided reflectionless Jacobi matrix with $a(n)>0$ and spectrum
$\mathfrak e=\bigcup_{j=0}^r[E_{2j},E_{2j+1}]$, $E_0<\cdots<E_{2r+1}$.
Write $\Omega$ for the closure of its translates in the uniform norm on the two coefficient sequences.
Use normalized Haar measure on this hull to define $k$.

\begin{theorem}\label{thm:finitegapvelocity}
For every $\omega\in\Omega$ there is a bounded self-adjoint operator $\mathcal V_\omega$ on $\ell^2(\Z)$
with trivial kernel, given in the representation of Proposition~\ref{prop:rep} by
$\operatorname{diag}(v,-v)$, $v=1/(\pi k')$ on the open bands. As $t\to\pm\infty$,
\[
 \frac1t\int_0^t U_s^* A U_s f\,ds\longrightarrow\mathcal V_\omega f
 \quad(f\in\ell^2(\Z)),\qquad
 \frac1t U_t^* X U_t f\longrightarrow\mathcal V_\omega f\quad(f\in D(X)).
\]
Both limits are in norm, uniformly in $\omega$ for each fixed $f$. In particular every nonzero
$f\in D(X)$ exhibits strong ballistic transport.
\end{theorem}

\begin{proof}
\emph{Band data.}
We use the finite-gap formulas of Teschl
\cite[(1.100), Theorem~8.10, (8.64)--(8.66), Theorem~8.17 and (9.28), (9.48)]{Te00}.
The coefficients are quasi-periodic with $\inf a>0$. Thus the hull is a compact abelian group
with the shift a translation by a generator (take the closure of the cyclic group of phases
and divide by the common stabilizer of the coefficients).
Put $R(z)=\prod_{j=0}^{2r+1}(z-E_j)$, $w=\sqrt R\sim z^{r+1}$ at infinity. With this sign of the root,
\[
 g_n(z)=G(n,n;z)=-P_n(z)/w(z),\qquad
 h_n(z)=2a(n)G(n,n+1;z)-1=-H_n(z)/w(z).
\]
Here $P_n$ is monic with one zero in each closed gap $[E_{2j-1},E_{2j}]$, $1\le j\le r$,
and $H_n$ is real monic of degree $r+1$. These identities pass from translates to the hull:
interpolate at fixed nonreal points, using norm continuity of the resolvent. The polynomial
coefficients at site $n$ are continuous functions of $T^n\omega$. All diagonal spectral
measures are absolutely continuous on the bands by inversion, with no mass elsewhere
(the endpoint singularities are at worst inverse square roots).

In what follows take upper boundary values on the band interiors. Then $g_n=i d_n$ with
$d_n=|P_n|/\sqrt{|R|}>0$, and $h_n$ is purely imaginary. The right and left Weyl ratios
at $n$ are respectively
\[
 \rho_n=\frac{1+h_n}{2a(n)g_n},\qquad
 \frac{h_n-1}{2a(n)g_n}=\overline{\rho_n}
\]
by the Green kernel and its Wronskian. On any compact interval $K$ inside one band,
$d_n,\rho_n$ and their reciprocals are bounded with all energy derivatives, uniformly in $n,\omega$:
the gap zeros stay away from $K$ and $|\operatorname{Im}\rho_n|=1/(2a(n)d_n)$.
Take $\varphi(0)=\sqrt{d_0}$ and $\varphi(n+1)=\rho_n\varphi(n)$. Then
$W(\overline\varphi,\varphi)=i$ at zero and hence everywhere, giving $|\varphi(n)|^2=d_n$.
The Green kernel now gives Proposition~\ref{prop:rep} for every phase on the open bands
with the Jacobi determinant $-i/a(0)$ as in Theorem~\ref{thm:jacobi}.

\emph{Growth of the energy derivative.}
Write $\dot{\ }=\partial_E$. Since $(J_\omega-E)\dot\varphi=\varphi$, the Wronskian identity gives
\[
 W_n(\dot\varphi,\overline\varphi)-W_{n-1}(\dot\varphi,\overline\varphi)=d_n,\qquad
 W_n(\dot\varphi,\overline\varphi)=-i\frac{\dot\varphi(n)}{\varphi(n)}+B_n,\quad
 B_n=a(n)d_n\dot\rho_n .
\]
Pairing instead with $\varphi$ gives the cancellation
$\sum_{j=L}^M\varphi(j)^2=[a(j)\varphi(j)^2\dot\rho_j]_{L-1}^M$.
For the velocity we use the first pairing. Put $S_0=0$, $S_n-S_{n-1}=d_n$ for all $n$.
Then
\begin{equation}\label{eq:fgderivative}
 \frac{\dot\varphi(n)}{\varphi(n)}
 = i S_n+D_n,\qquad
 D_n=\frac{\dot\varphi(0)}{\varphi(0)}+i(B_0-B_n).
\end{equation}
The $D_n$ are uniformly bounded on $K$ with all derivatives. In both directions
\[
 S_n=n m+\sum_{\ell=0}^{r-1} c_{\ell,n}(\omega)\,p_\ell(E),\qquad
 m=\int_\Omega d_0\,d\mu=\pi k',\qquad
 p_\ell(E)=E^\ell/\sqrt{|R(E)|},\qquad
 \sup_\omega |c_{\ell,n}(\omega)|=o(|n|).
\]
Indeed the sign of $P_n$ on the band is fixed, its leading coefficient cancels in $d_n-m$,
and the remaining coefficients have uniform forward and backward means. For a continuous
function on the hull this follows by approximating by characters and summing geometric
series, since only the trivial character is one on the generator. Averaging the diagonal
spectral measures identifies $m$. In particular $m$ is smooth and positive inside the bands.
The bound $v=1/m\le 2\|a\|_\infty$ follows already from $d_nd_{n+1}\ge 1/(4a(n)^2)$
by averaging $d_n+d_{n+1}$.

\emph{Packets.}
In the first channel put
\[
 F_t(q)(n)=\frac1{\sqrt{2\pi}}\int_K e^{-itE}\varphi(n,E) q(E)\,dE,
 \qquad q\in C_c^\infty(K^\circ).
\]
This is $U_t F_0(q)$ and has norm $\|q\|_2$. For a sufficiently large fixed $C_K$,
\[
 |F_t(q)(n)|\le C_q |n|^{-2}\qquad (|n|> C_K(1+|t|))
\]
uniformly on the hull. Indeed, write the integrand with amplitude $\sqrt{d_n}\,q$.
By \eqref{eq:fgderivative} its phase derivative is $S_n+\operatorname{Im}D_n-t$.
Since $d_j$ has a common positive lower bound on $K$, the absolute value is at least
$c_K |n|$ there, and the next two phase derivatives are $O_K(|n|)$. Two integrations
by parts give the bound. Thus $F_0(q)\in D(X)$ with uniformly bounded position norm.

Integrate by parts once on $F_t(vq)$, using $mv=1$. For $t\ne0$,
\[
 \frac nt F_t(q)(n)-F_t(vq)(n)
 =-\sum_{\ell=0}^{r-1}\frac{c_{\ell,n}}t F_t(p_\ell vq)(n)
 +\frac{i}{t}\bigl(F_t((vq)')(n)+F_t(D_n vq)(n)\bigr).
\]
On $|n|\le C_K(1+|t|)$ the maximum of $|c_{\ell,n}/t|$ tends uniformly to zero
by splitting off finitely many $n$. Each fixed packet has bounded norm. The last packet
depends on $n$, but each displayed coordinate is bounded before division by $t$, so
its contribution in norm is $O(|t|^{-1/2})$. Outside this interval the two terms on
the left tend to zero in norm by the tail bound applied to $q$ and $vq$.
This proves the position limit on first-channel packets. Conjugating and reversing time
gives the second channel with speed $-v$.

\emph{Uniform extension.}
By the bounded commutator identity in the proof of Theorem~\ref{thm:velocity},
the averaged current differs from $U_t^*XU_t/t$ on $D(X)$ by $-X/t$.
Thus the current limit holds uniformly on these phase-dependent packets.
Their initial values depend continuously in norm on $\omega$ by coordinate continuity
and the uniform tail bound. At each phase finite sums of such packets are dense
by Proposition~\ref{prop:rep}. Given a fixed vector and an error tolerance, a packet sum
approximating it at one phase still approximates it in a neighbourhood with twice the
tolerance. A finite subcover and the common norm bound $2\|a\|_\infty$ for the averaged
currents and the proposed limits prove uniform convergence for each fixed vector.
Adding $Xf/t$ gives the position assertion. Positivity of $v$ almost everywhere gives
the trivial kernel.
\end{proof}

```
