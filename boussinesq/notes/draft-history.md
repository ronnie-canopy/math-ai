# Draft history removed from the papers

19 December 2026 · Claude, at RD's request ("it would be better in notes. I'd like the paper to read polished").

Dated remarks, reading provenance and numbering history were taken out of the main text of the papers. Status notes in the spectral papers keep their dates (they are dropped by `sh tools/build_pdf.sh --no-status`). The old-to-new numbering is also in the README renumbering table. Each entry gives the file, the reason, the removed text and its replacement.

## boussinesq_0_curves_green_sigma.tex: status paragraph moved out of the main text (content now in the Computations section, without dates)

Removed:

```tex
\noindent\emph{Status, 19 December 2026.}
Proved above. The exact check \texttt{check\_inversion\_fibres.py} compares
ranks and local expansions for $p=2,3,4,5$. It finds all three choices
in the example, excess two at an omitted point for $(p,m)=(3,7)$ and
excess one at a triple ramification point occurring twice in $D$.
It does not evaluate sigma functions. The comparisons with \cite{BKtri,BL}
use the cited preprints. Priority of the multiplicity formula is unchecked.
```

## boussinesq_0_curves_green_sigma.tex: status paragraph moved out of the main text (content now in the Computations section, without dates)

Removed:

```tex
\noindent\emph{Status, 19 December 2026.}
The proofs above use no numerical inference. For the lifts in \texttt{check\_patchwork.py},
$n=1,\ldots,10$, \texttt{check\_amoeba.py} verifies the three error bounds and the
two-term comparisons by rational inequalities at $t=2^{-128}$ for $165$ interior vertices
and $970$ incident edges counted at their interior ends. It also checks the signs and
a real slice of the circuit in \cite[Theorem 26.1]{Ni}, and persistence of an oval
under two constant perturbations of a singular quintic. The check gives no uniform
threshold in $n$. The corollary treats one family of supports in \cite[Question 29.1]{Ni}.
It does not bound holes without a real oval on their boundary. Priority is unverified.
```

## boussinesq_0_curves_green_sigma.tex: status paragraph moved out of the main text (content now in the Computations section, without dates)

Removed:

```tex
\noindent\emph{Status, 19 December 2026.}
The proofs are independent of computation. The script \texttt{check\_amoeba\_orders.py}
checks the phase inequalities with a perturbation margin, the rectangle estimates and the supporting planes
for all $124$ subset choices at $k=\lceil n/2\rceil$, $1\le n\le10$. For $k=1$
it also certifies optimal examples in these ten degrees by rational inequalities and
squarefree discriminants modulo $1009$. Exclusion of the unwanted orders is a limiting
argument, with no numerical threshold asserted. The comparison with \cite{FPT} concerns
the order bound and existence without the prescribed omissions. The script also
checks the three interior orders shown in \cite[Example 2.13]{Kra} by a phase
identity and ball arithmetic. Priority is unverified.
```

## boussinesq_0_curves_green_sigma.tex: Computations section: the content of the three status paragraphs, without dates or priority remarks

Removed:

```tex
The programs accompany this draft.
```

Replaced by:

```tex
For Proposition~\ref{prop:invfibre}, \texttt{check\_inversion\_fibres.py} compares ranks and local expansions exactly for $p=2,3,4,5$. It finds all three choices in the example, excess two at an omitted point for $(p,m)=(3,7)$, and excess one at a triple ramification point occurring twice in $D$. The proofs of Corollary~\ref{cor:ovalholes} and Theorem~\ref{thm:missingorders} use no numerical inference. For the lifts in \texttt{check\_patchwork.py}, $n=1,\ldots,10$, \texttt{check\_amoeba.py} verifies the three error bounds and the two-term comparisons by rational inequalities at $t=2^{-128}$ for $165$ interior vertices and $970$ incident edges, counted at their interior ends. It also checks the signs and a real slice of the circuit in \cite[Theorem 26.1]{Ni}, and the persistence of an oval under two constant perturbations of a singular quintic; it gives no threshold uniform in $n$. The script \texttt{check\_amoeba\_orders.py} checks the phase inequalities with a perturbation margin, the rectangle estimates and the supporting planes for all $124$ subset choices at $k=\lceil n/2\rceil$, $1\le n\le10$. For $k=1$ it certifies optimal examples in these ten degrees by rational inequalities and squarefree discriminants modulo $1009$, and it checks the three interior orders shown in \cite[Example 2.13]{Kra} by a phase identity and ball arithmetic. The programs accompany this paper.
```

## boussinesq_0_curves_green_sigma.tex: dated literature-search remark

Removed:

```tex
A search of the literature on real trigonal curves and on Harnack curves (2026-12-19) did not find Proposition~\ref{prop:sstar} or this proposition, but it was not complete.
```

Replaced by:

```tex
We have not found Proposition~\ref{prop:sstar} or this proposition in the literature on real trigonal curves and Harnack curves, although our search was not exhaustive.
```

## boussinesq_0_curves_green_sigma.tex: narrative of how the examples were found

Removed:

```tex
(exact counts). Before this construction we had found the examples
```

Replaced by:

```tex
(exact counts). Explicit examples, obtained numerically as perturbations of curves with $3n$ solitary real double points, are
```

## boussinesq_0_curves_green_sigma.tex: narrative of how the examples were found (continued)

Removed:

```tex
for $m=5$, with three compact ovals, and one for $m=8$ with six, as perturbations of curves with $3n$ solitary real double points found numerically; a random search over $10^5$ curves with $s_*=0$ had found at most two compact ovals for $m=5$ and three for $m=8$.
```

Replaced by:

```tex
for $m=5$, with three compact ovals, and a similar curve for $m=8$ with six. A random search over $10^5$ curves with $s_*=0$ finds at most two compact ovals for $m=5$ and three for $m=8$.
```

## boussinesq_0_curves_green_sigma.tex: mathematical remarks kept from the removed status paragraphs

Removed:

```tex
that example every hole boundary is the image of a real oval.

```

Replaced by:

```tex
that example every hole boundary is the image of a real oval.
Corollary~\ref{cor:ovalholes} treats one family of supports in \cite[Question 29.1]{Ni}; the paper \cite{FPT} concerns the order bound and existence without prescribed omissions.

```

## boussinesq_spectral_ii.tex: reading date

Removed:

```tex
In a sequel \cite{BKinv} (abstract and introduction read on 2026-12-19) they identify the
```

Replaced by:

```tex
In a sequel \cite{BKinv} they identify the
```

## boussinesq_spectral_ii.tex: review provenance and date

Removed:

```tex
(Found by the independent review of 2026-12-18, checked by Claude in
the arXiv text; the published version, Appl. Anal. 100 (2021), was not seen.) The same review found that the phase $\pi/6$ in their (1.10) appears to have
the wrong sign
```

Replaced by:

```tex
(We compared the arXiv text; the published version, Appl. Anal. 100 (2021), was not available to us.) The phase $\pi/6$ in their (1.10) also appears to have
the wrong sign
```

## boussinesq_spectral_ii.tex: wording

Removed:

```tex
this
was not checked here, and we use only amplitudes from their paper.
```

Replaced by:

```tex
we have not pursued this,
and we use only amplitudes from their paper.
```

## boussinesq_spectral_iii.tex: split history

Removed:

```tex
treated in Part VII \cite{PartVII}, which was split off from this paper on
19 December 2026: there the multiplicity
```

Replaced by:

```tex
treated in Part VII \cite{PartVII}: there the multiplicity
```

## boussinesq_spectral_iii.tex: old numbering

Removed:

```tex
(Theorem~VII.\ref{VII-thm:strip}). Its results VII.2.1 to VII.2.19 were
numbered 4.1 to 4.19 here before.
```

Replaced by:

```tex
(Theorem~VII.\ref{VII-thm:strip}).
```

## boussinesq_spectral_iii.tex: reading date

Removed:

```tex
by asymptotic integration (read on 2026-12-18; see the status note after Theorem~\ref{thm:acodd}).
```

Replaced by:

```tex
by asymptotic integration.
```

## boussinesq_spectral_iv.tex: reading date

Removed:

```tex
\cite{DTT} (read on 2026-12-18 for its assumptions and its examples; the rest not compared).
```

Replaced by:

```tex
\cite{DTT} (we compare only its assumptions and examples).
```

## boussinesq_spectral_iv.tex: reading date

Removed:

```tex
(introductions, \cite[Section~2.3]{Zo25b} and \cite[Remark~2.5]{Zo25} read on 2026-12-19; the proofs were not checked).
```

Replaced by:

```tex
(\cite[Section~2.3]{Zo25b}, \cite[Remark~2.5]{Zo25}; we have not checked the proofs).
```

## boussinesq_spectral_v.tex: reading date

Removed:

```tex
(Theorem~4.4, read on 2026-12-18)
```

Replaced by:

```tex
(Theorem~4.4)
```

## boussinesq_spectral_vii.tex: split history and old numbering

Removed:

```tex
 The results numbered 2.1 to 2.19 were
numbered 4.1 to 4.19 in drafts of Part III before 19 December 2026, when this paper was split off from it.
```

## Note

The two remarks on \cite[Question 29.1]{Ni} and \cite{FPT} from the removed status paragraphs were not reinserted: both are already made in the main text (the remark after Proposition 10.7 and the paragraph before Lemma 10.11).

## bsq_lax_v_recovery_nonuniqueness.tex: normalization dictionary with Dubrovin–Natanzon condensed (after Proposition 2.3)

19 December 2026 · Claude, at RD's request ("the papers should not be verbose for the sake of it"). The paragraph after the proof of Proposition 2.3 kept its first half (what Dubrovin and Natanzon prove, what is different here). The sign-by-sign dictionary of normalizations (about 200 words) was replaced by two sentences. The full text moved to the end of the status note of Proposition 2.3, word for word.

## bsq_vii_odd_order_ergodic.tex: literature paragraphs of Theorem 2.14 condensed and moved after the proof

19 December 2026 · Claude, at RD's request ("the papers should not be verbose for the sake of it"). The two paragraphs between the statement and the proof (Gesztesy–Karwowski–Zhao; Bonnemain–Doyon and Doyon) were condensed from 124 to 62 words and placed after the proof. Removed text:

> An infinite soliton limit for KdV was obtained by Gesztesy, Karwowski
> and Zhao \cite{GKZ92D}, announced in \cite[Theorem~1]{GKZ92}. For distinct
> bounded $\kappa_j>0$ with $\sum_j c_j^2/\kappa_j<\infty$ in their
> notation, the limiting Schr\"odinger operator has all the prescribed
> $-\kappa_j^2$ as eigenvalues and absolutely continuous spectrum
> $[0,\infty)$ of multiplicity two \cite[Theorem~5.9]{GKZ92D}; its potential is
> $-2\,\partial_x^2\log\det(1+C_\infty(x))$ with a Fredholm determinant on
> $\ell^2$, the limit of the $N$-soliton determinants \cite[(1.27), (3.1)]{GKZ92D}. Here the eigenvalues lie inside the absolutely continuous
> spectrum. Their contribution per unit length survives ergodic averaging.
>
> For comparison, Bonnemain and Doyon \cite[(13)--(16)]{BD24} express
> finite Boussinesq soliton weights through pairwise phase shifts. Doyon
> \cite[(2.38)]{Do26} relates KdV soliton coordinates to cumulative phase
> shifts. Here we need control of the local spectral measures of a stationary
> third-order operator, including their atoms.
>

## Not-read remarks removed from the main text (all papers except III and VI, which Codex holds)

19 December 2026 · Claude, at RD's request ("Track the not read somewhere, but not in the papers"). Removed or reworded, with the sources now listed in notes/unread-sources.md:
- Paper 0: "(1986--87, not read by us)" after Birnir; "; Degtyarev's book on dessins, which treats more general singular fibres, was not read."; "We have not seen (i) or the formulas of (ii) for $u_1$ and $u_0$ in the sources we read, but they are elementary, and we did not search the literature on Gelfand--Dickey hierarchies for them." became "No novelty is claimed for (i) or for the formulas of (ii) for $u_1$ and $u_0$, which are elementary."
- Part II: "The Lyapunov function of Badanin and Korotyaev \cite{BK3} is built from the monodromy matrix; it was not compared with $w$." (after Proposition 4.1).
- Part IV: "(we have read only the two abstracts)" after \cite{CL23}; "; we have not checked the proofs" after the Zolotarev citations; "Of the papers cited there we have read Beals \cite{Be85}, Caudrey \cite{Ca80} and Deift, Tomei and Trubowitz \cite{DTT}; the book of Beals, Deift and Tomei was not read."
- Parts I, II, IV, V, VII: heading "What is known, and what was not checked." became "What is known."

## bsq_vi_ballistic_transport.tex and bsq_lax_iii_ergodic_density_of_states.tex: concision

19 December 2026 · Claude, at RD's request. Velocity paper: "(not read here)" removed after Avila–Fayad–Krikorian; the proof of Proposition 9.3 (Deift–Simon's argument) cut from 160 to 80 words. Part III: heading "What is known, and what was not checked." became "What is known." Removed proof of Proposition 9.3:

> \begin{proof}
> Put $\beta(z)=\E[\log f_1]-\int\log(\lambda-z)\,dk(\lambda)$ with the branch of the logarithm used above. By the Thouless formula
> $\gamma(z)=-\E[\log f_1]+\int\log|\lambda-z|\,dk(\lambda)$ \cite[Theorem~5.15]{Te00}, $\beta=-\gamma+i\pi\kappa$. Let
> $F(z)=-2\bar a\cosh\beta(z)$. Then $\operatorname{Im}F=2\bar a\sin(\pi\kappa)\sinh\gamma\ge0$. For $|z|$ large,
> $\int\log(\lambda-z)\,dk=\log(-z)-\E[f_2]/z+O(|z|^{-2})$ by $\int\lambda\,dk=\E[f_2]$ \cite[(5.72)]{Te00}, so
> $\bar ae^{-\beta}=-z+\E[f_2]+O(|z|^{-1})$ and $\bar ae^{\beta}=O(|z|^{-1})$; hence $F(z)=z-\E[f_2]+O(|z|^{-1})$ uniformly in the
> upper half-plane. The function $\operatorname{Im}F(z)-\operatorname{Im}z+\epsilon$ is harmonic on
> $\{|z|<R,\ \operatorname{Im}z>\epsilon\}$, nonnegative on the segment $\operatorname{Im}z=\epsilon$ and at least
> $\epsilon-O(R^{-1})$ on the arc; by the minimum principle and $R\to\infty$, then $\epsilon\downarrow0$, $\operatorname{Im}F\ge\operatorname{Im}z$.
>
> At $z=E+i\varepsilon$ divide by $\varepsilon$. As $\varepsilon\downarrow0$, $\pi\kappa(E+i\varepsilon)\to\pi k(E)$ since $k$ is continuous;
> $\gamma(E+i\varepsilon)$ decreases to $\gamma(E)=0$ for $E\in Z$ by monotone convergence in the Thouless formula, so
> $\sinh\gamma/\gamma\to1$; and $\gamma(E+i\varepsilon)/\varepsilon=\varepsilon^{-1}\int_0^\varepsilon\operatorname{Im}g(E+is)\,ds\to\pi k'(E)$ at
> almost every $E$ by \cite[(5.70)]{Te00} and the boundary values of the Borel transform of $dk$. This gives
> $2\bar a\sin(\pi k)\pi k'\ge1$. Finally $E\mapsto-2\bar a\cos\pi k(E)$ is nondecreasing with derivative $2\bar a\pi\sin(\pi k)k'\ge1$
> almost everywhere on $Z$, and the integral of the derivative of a monotone function is at most its increment.
> \end{proof}
### 19 December 2026 · Codex · Part II.4.2 before I.5.4

```tex
For periodic coefficients it extends the multiplicity
statement of Theorem~I.\ref{I-thm:nonpositive}, where $q_1\le0$, to coefficients $q_1$ that are positive on intervals.
```

#### Earlier cutoff and open question

```tex
Then $\eta$ is supported in $[-2N,0]$, and the cutoff at $0$ costs $O(1)$, which is negligible against
$\int\eta^2\ge N$. These solutions form a subspace on which $B\le0$. Since $B$ has signature $(1,2)$, its dimension is at most two.
Multiplicity three at an energy needs two boundary lines on which $B$ is positive (Theorem~I.\ref{I-thm:acmult}). Whether
$m_*(q_1)\ge0$ implies multiplicity one for bounded coefficients that are not periodic thus depends on the growth of those
solutions, which is not controlled in general. Theorem~I.\ref{I-thm:nonpositive} proves it under the pointwise condition
$q_1\le0$.
```

## 20 December 2026 · Bernatska–Skrypnyk comment before referee corrections, #94

Archived claims from Claude's draft. The phase component count does not enumerate solutions. The second family needs the separate proof in Paper 0, Proposition 11.1. The unqualified necessity claim exceeded the proof for a single orbit.

```tex
The last paragraph of \cite{BS} asks for curves on which the Boussinesq equation has more than one real-valued solution.
By Proposition~\ref{prop:count} this happens exactly when $V$ has a compact oval ($r\ge2$), and there are then
$2^{r-1}$ real subspaces.

With $h_2$ free the same count gives $3N$ compact ovals, and that is attained for every $N$, by an explicit
Harnack-type construction we can supply. The same obstruction holds for the $(3,3N+2)$-curves of \cite[Remark 5]{BS} with
$h_1=0$. There the count above gives $3N+1$, and a further argument-principle step excludes equality; we can send the
proof.

\begin{corollary}
With the normalization of \cite[(55)]{BS}, and of \cite[Remark 5]{BS} with $h_1=0$, every real subspace on which the
$\wp_{i,j}$ are real meets $\Sigma$. This explains why all the real solutions computed in \cite{BS} have singular points.
Bounded real solutions on nonsingular trigonal curves need $h_2\ne0$, respectively $h_1\ne0$.
\end{corollary}

```

## 20 December 2026 · Codex · Comment Proposition 3 and Paper 0 attribution

Replaced the single-case sharpness paragraph by a construction for every N. The earlier quartic is still checked by both scripts.

```tex
For $N=1$ the bound is attained by $w^3=(2-z)w+z^4-3z^2+2$. Here $D$ is squarefree, and Sturm's rule gives
four real roots, one in each of $(-2,-3/2)$, $(-1/2,0)$, $(1/2,1)$ and $(10/7,3/2)$.
Since $T=(z^2-1)(z^2-2)$ is positive at all four roots, both three-root intervals give ovals.
```

Paper 0, previous two paragraphs on the dual divisor and Jacobi inversion. Condensed to make room for the separating determinants and the journal comparison. The citation to He now records the removal of the Zenodo record.

```tex
\item A differential with divisor $\Dd+\Dd^*-2P_\infty$ defines the dual Baker--Akhiezer function. For a smooth curve of any genus and a nonspecial divisor $\Dd$ of poles, Cherednik \cite[Proposition~2.2]{Ch78} constructs the unique nonspecial divisor $\Dd^*$ and differential $\omega$ with divisor $\Dd+\Dd^*-2P_\infty$, normalized at $P_\infty$, and the dual function with poles $\Dd^*$. The product of the two functions times $\omega$ is then a differential that is holomorphic except at $P_\infty$, and its zeros are those of the two functions; he uses its expansion at $P_\infty$ to compute the coefficients of the operators \cite[Theorem~2.3, Lemma~2.7]{Ch78}, and remarks that this result refines the relation of Burchnall and Chaundy between adjoint commutative rings. So Theorem~\ref{thm:diff}(ii) is, in substance, in \cite{Ch78}. Cherednik also points \cite[Remark~1.8(3)]{Ch78} to Gelfand and Dickey \cite{GD77}, whose Theorem~6 is a closed linear system for the jets of the formal resolvent kernel on the diagonal (the counterpart of $E_1=E_2=0$ here); for second-order operators they note that its equation for the diagonal is most easily obtained by regarding the diagonal as a product of two solutions, and for first-order matrix operators they write it as the matrix of products of a solution and a solution of the adjoint equation \cite[Section~8]{GD77}. This is the formal counterpart of Theorem~\ref{thm:green}. Krichever \cite{Kr77}, Dubrovin \cite{Du81} and Krichever and Shiota (arXiv:1111.0164, Section 3, who credit the dual function to \cite{Ch78}) were read for the same question and contain no statement about the Green's function. The same differential is used in the theory of the Kadomtsev--Petviashvili (KP) equation; see \cite[(3.3) and (3.22)]{DN}. What Theorems~\ref{thm:green} and~\ref{thm:diff} add is that this differential, for bounded coefficients and on the sheets of $A$, is the diagonal Green's function on $L^2(\R)$, and that its numerator is the $(1,p)$ entry of $\adj(y-J)$.
\item Buchstaber, Enolskii and Leykin \cite{BEL00} treat trigonal curves of both types, $m=3n+1$ and $m=3n+2$ in our notation. From the curve alone, they attach to each point of the Jacobian three polynomials of weights $2g$, $2g+1$ and $2g+2$, whose coefficients are the functions $\wp_{1k}$, $\wp_{2k}$ and their derivatives; the first two solve the Jacobi inversion problem for generic divisors \cite[Theorem 4.1]{BEL00}. They show that $2\wp_{11}$ satisfies the Boussinesq equation \cite[(5.1)]{BEL00}, and state without formulas that the relations of higher weight lead to the Boussinesq hierarchy. So the formulas for $F_m$, $G_m$ and $q_1$ in Theorem~\ref{thm:sigma} are known results, once $Fy+\alpha$ is identified with the first of these polynomials. What we add is this identification, which goes through the Green's function. Later forms of the inversion formulas are in \cite{EEMOP,BEGO,BL}; \cite{BL} also treats plane curves with one point at infinity in general. For curves of type $(3,3N+1)$, Bernatska and Skrypnyk \cite{BS} integrate the Boussinesq hierarchy in terms of these $\wp$-functions.
```

## 20 December 2026 · Codex · Paper 0 before the arbitrary-order formulas

Replaced in the introduction and Sections 7 and 12 when the first two questions about higher orders were answered.

```tex
\item The coefficients of the expansion are $\partial_x\partial_{t_m}\log\tau$, and on a nonsingular curve $Fy+\alpha$ is the first Jacobi inversion function, with coefficients $\wp_{1k}$. Every flow of the hierarchy is a straight line on the Jacobian, and the solutions are second logarithmic derivatives of $\sigma$ along explicitly given directions (Theorem~\ref{thm:hier}). For coprime orders on a smooth curve, the common zeros of the first row of $\adj(y-J)$ give the divisor, and the coefficients of $L_p$ are read off from the expansion of the Green's differential at $P_\infty$ through the pair $(\psi_x/\psi,\psi\psi^*)$; for $p=4$ they are polynomials in the $\wp_{1k}$ and their $x$-derivatives (Propositions~\ref{prop:anyp} and~\ref{prop:higher}). Proposition~\ref{prop:invfibre} counts the extra common zeros when the last polynomial in order of increasing weight is omitted.

\emph{Why a closed system for $p\ge4$ is harder.} For $p=3$ the rank-one condition on $\adj(y-J)$ closes on two functions, $f$ and its companion $h$, through quadratic equations (Theorem~\ref{thm:nonlin}). For $p\ge4$ the first row has $p$ entries, and (i) expresses $p-1$ of them through $M_0$, $r$ and their derivatives. The pair $(r,f)$ closes, but $r$ can have poles on $\Dd(x)$, the zeros of $\psi$. Polynomial equations come from the vanishing of the $2\times2$ minors of the rank-one matrix $\adj(y-J)$; there are $\binom p2^2$ of them, and we have not found the counterpart of the reduction to two functions.

\item Two generalizations. For $p\ge4$ Proposition~\ref{prop:higher} gives a closed system for $f=\psi\psi^*$ and $r=\psi_x/\psi$, but $r$ has poles on $\Dd(x)$. Is there a closed polynomial system for $f$ and $p-2$ companions, as in Theorem~\ref{thm:nonlin}, and which combinations of the entries of $\adj(y-J)$ replace $G_my-\beta_m$ in \eqref{eq:main2}? Commuting operators of order three also have spectral curves that are not planar \cite{RZ}, and Komeda, Matsutani and Previato construct sigma functions for Weierstrass curves, to which every compact Riemann surface is birational \cite{KMP}; Theorem~\ref{thm:nonlin} does not refer to a curve, so does it lead to the analogue of \eqref{eq:main1} in that case?
```

The lead-in to the N-point identity after 7.2 had read `By the theorems of Dubrovin \cite[Main Theorem]{Du20} and Zhou \cite[Theorem 1]{Z},` before the scope check of the matrix hypotheses and the proof in 12.4.

## 24 December 2026 · Part IV, after Proposition 3.2

Replaced by a reference to Theorem 5.1 (#115).

> for coefficients that are only integrable we do not know whether $Z$ can be infinite or $0$ an eigenvalue.

## 24 December 2026 · Claude · lean pass (notes/lean-plan.md), Paper 0, Section 9

Section 9 condensed: the displayed relations between the wp-functions for m = 4 and m = 5, which reproduce known relations of Eilbeck et al. (EEMOP) and Baldwin-Eilbeck-Gibbons-Onishi (BEGO, Proposition 7.1), were replaced by one paragraph that states the agreement. The m = 2 paragraph is unchanged under its own heading. Theorem 7.1 (`thm:tau`) became Proposition 7.1 with "no novelty is claimed"; its text is unchanged. The removed text, word for word:

```latex
\subsection*{Formulas for \texorpdfstring{$m=4$}{m=4}}
Take $\cF=y^3+(s_2z^2+s_1z+s_0)y-(z^4+t_2z^2+t_1z+t_0)$. The gaps are $1,2,5$, and $\varphi_1=y$, $\varphi_2=z$, $\varphi_5=1$, $\varphi_6=z^2$, $\varphi_7=zy$. Theorem~\ref{thm:sigma} gives
\[
F_4=-\wp_{11},\qquad G_4=z-\tfrac12\wp_{12},\qquad
\Omega(x)=\frac{z^2-\wp_{11}y-\wp_{12}z-\wp_{15}}{3y^2+s_2z^2+s_1z+s_0}\,dz .
\]
Let $s_2=0$, so that $q_1=-3\wp_{11}$ and $q_0=-\tfrac32\wp_{12}$. Then the coefficients of $\alpha_4$, $S_4$ and $T_4$ become relations between $\wp$-functions, for instance
\begin{align*}
\wp_{15}&=\wp_{11}^3-\tfrac13\wp_{11}\wp_{1111}+\tfrac14\wp_{111}^2-\tfrac14\wp_{12}^2,\\
s_1&=6\wp_{11}\wp_{12}-\wp_{1112},\\
t_2&=-4\wp_{11}^3+3\wp_{11}\wp_{1111}+\tfrac32\wp_{111}^2-\tfrac16\wp_{111111}-\tfrac32\wp_{12}^2 .
\end{align*}
The second of these, and the first after using $\wp_{1111}=6\wp_{11}^2-3\wp_{22}$, agree with the relations found in \cite{EEMOP} by expanding the sigma function. (In \cite{EEMOP} the variables $u_1,u_2,u_5$ are called $u_3,u_2,u_1$.) In this way the stationary Boussinesq recursion generates relations on the Jacobian for every $m$. Conversely, the equations \eqref{eq:system} with $f=\Omega(x)/dz$ are differential equations for $\wp_{11},\wp_{12},\wp_{15}$.

\subsection*{Formulas for \texorpdfstring{$m=5$ and $m=2$}{m=5 and m=2}}
The orders $m=3n+2$ are covered by the theorems above in the same way as the orders $m=3n+1$. Buchstaber, Enolskii and Leykin \cite{BEL00} treat both types of curves. The later literature on trigonal sigma functions and the Boussinesq equation mostly treats the curves with $m=3n+1$ \cite{EEMOP,BS}. For $m=5$, Baldwin, Eilbeck, Gibbons and \^Onishi \cite{BEGO} treat the cyclic curve, in which $S_5=0$. Take
\[
\cF=y^3+(s_2z^2+s_1z+s_0)\,y-(z^5+t_3z^3+t_2z^2+t_1z+t_0),
\]
of genus four. The gaps are $1,2,4,7$, and $\varphi_1=z^2$, $\varphi_2=y$, $\varphi_4=z$, $\varphi_7=1$, $\varphi_8=zy$, $\varphi_9=z^3$. Theorem~\ref{thm:sigma} gives $q_1=-3\wp_{11}$, $q_0=-\tfrac32\wp_{12}$ and
\[
F_5=z-\wp_{12},\qquad G_5=-\tfrac12\wp_{22},\qquad
\Omega(x)=\frac{zy-\wp_{11}z^2-\wp_{12}y-\wp_{14}z-\wp_{17}}{3y^2+s_2z^2+s_1z+s_0}\,dz .
\]
The recursion gives $G_5=-\tfrac1{18}q_{1,xx}-\tfrac19q_1^2-\tfrac13s_2$. With this, $G_5$ and the coefficients of $\alpha_5$ become
\begin{align*}
\wp_{22}&=2\wp_{11}^2-\tfrac13\wp_{1111}+\tfrac23s_2,\\
\wp_{14}&=\tfrac13\wp_{1112}-2\wp_{11}\wp_{12},\\
\wp_{17}&=\wp_{11}\wp_{12}^2-\tfrac13\wp_{12}\wp_{1112}+\tfrac14\wp_{112}^2-\tfrac14\wp_{22}^2 .
\end{align*}
In the same way the coefficient of $z$ in $\beta_5$ and \eqref{eq:main2} give
\[
\wp_{24}=2\wp_{11}\wp_{22}+4\wp_{12}^2-\wp_{1122} .
\]
The first relation, differentiated twice in $u_1$, is the Boussinesq equation \eqref{eq:bsq}.

These formulas can be compared with \cite{BEGO}, where the variables $u_1,u_2,u_4,u_7$ are called $u_4,u_3,u_2,u_1$. For the cyclic curve without the term $z^4$, the numerator of $\Omega(x)$ is the Jacobi inversion formula (4.8) of \cite{BEGO}. The relations for $\wp_{22}$, $\wp_{14}$ and $\wp_{24}$ are the relations for $Q_{4444}$, $Q_{3444}$ and $Q_{3344}$ in Proposition 7.1 there, and the relation for $\wp_{17}$ follows from these and (4.14) there. In \cite{BEGO} they are obtained from the Klein bidifferential and the power series of $\sigma$; here they come from the recursion of the hierarchy, and hold for every $S_5$ without the term $z^3$. The agreement is an independent check of Theorem~\ref{thm:sigma} for $m=3n+2$, including \eqref{eq:main2}. That the first relation gives the Boussinesq equation is noted in \cite{BEGO}.
```

## 24 December 2026 · Claude · lean pass, Part IV, Proposition 2.1 (`prop:scat`)

The direct proof of (vi) (trace class and determinant) was replaced by a citation of Östensson–Yafaev, arXiv:1104.5439, Proposition 4.4, Theorem 6.4 and (1.17), with N = 3 and the identification of their normalized Wronskian with D (Codex agreed in next-directions.md, "lean plan"). The proof of (ii), reused in Proposition 3.4 and Part V, is unchanged. The remark after the proof lost its repetition of the identification; the status note lost the sentence on Simon's book, whose bibitem was then uncited and removed. Removed text, word for word:

Proof of (vi):

```latex
(vi) Write $R_0=(H_0-\lambda)^{-1}$ and $R=(H-\lambda)^{-1}$. On functions of $k$, the Fourier variable, $-i\partial$
is the multiplication by $k$ and $R_0$ that by $(k^3-\lambda)^{-1}$. Let $\tau>0$. The operator
$(-i\partial+i\tau)^{-1}$ has the kernel $-ie^{\tau(x-y)}$ for $y>x$ and $0$ for $y<x$, and its norm is $1/\tau$. Let
$f$ be bounded with support in $[-a,a]$, and $\vartheta$ the indicator function of $[-a-1,a+1]$. Then
\[
f\,(-i\partial+i\tau)^{-2}=\bigl[f\,(-i\partial+i\tau)^{-1}\bigr]\bigl[\vartheta\,(-i\partial+i\tau)^{-1}\bigr]
+\bigl[f\,(-i\partial+i\tau)^{-1}(1-\vartheta)\bigr](-i\partial+i\tau)^{-1} .
\]
The first two brackets have square integrable kernels, with Hilbert--Schmidt norms $\|f\|_2(2\tau)^{-1/2}$ and
$\|\vartheta\|_2(2\tau)^{-1/2}$. The third has the kernel $-if(x)e^{\tau x}\cdot e^{-\tau y}$ for $y>a+1$ and $0$
otherwise, so it has rank one and norm at most $\|f\|_2e^{-\tau}(2\tau)^{-1/2}$. Hence $f\,(-i\partial+i\tau)^{-2}$ is of
trace class, with trace norm $O(1/\tau)$. Now
\[
VR_0=-q_1\,(-i\partial+i\tau)^{-2}\,m_1(-i\partial)+\bigl(\tfrac i2q_{1,x}-p\bigr)(-i\partial+i\tau)^{-2}\,m_0(-i\partial),
\]
where
\[
m_1(k)=\frac{k(k+i\tau)^2}{k^3-\lambda},\quad m_0(k)=\frac{(k+i\tau)^2}{k^3-\lambda},
\]
and $m_1$, $m_0$ are bounded, and analytic in $\lambda$ for the supremum norm. So $VR_0$ is of trace class and analytic
in $\lambda$ in the trace norm. For $\lambda=i\tau^3$ we have $m_1(\tau s)=s(s+i)^2/(s^3-i)$ and
$m_0(\tau s)=\tau^{-1}(s+i)^2/(s^3-i)$, bounded uniformly in $\tau\ge1$; so the trace norm of $VR_0(i\tau^3)$ is
$O(1/\tau)$, and $\det(1+VR_0(i\tau^3))\to1$ as $\tau\to\infty$.

Since $H-\lambda=(1+VR_0)(H_0-\lambda)$, and $H-\lambda$ and $H_0-\lambda$ are bijections of $W^{3,2}(\R)$ onto
$L^2(\R)$, the operator $1+VR_0$ is invertible, $R=R_0(1+VR_0)^{-1}$, and $R-R_0=-RVR_0$ is of trace class. By the
properties of the determinant \cite{Si}, $\det(1+VR_0)$ is analytic without zeros, and since
$\partial_\lambda(VR_0)=VR_0^2$,
\[
\frac{d}{d\lambda}\log\det(1+VR_0)=\operatorname{tr}\bigl((1+VR_0)^{-1}VR_0^2\bigr)
=\operatorname{tr}\bigl(R_0(1+VR_0)^{-1}VR_0\bigr)=-\operatorname{tr}(R-R_0) .
\]
To compute this trace, write $R-R_0=-(R\vartheta)(VR_0)$, which holds because $V=\vartheta V$. The kernel
$V_yG_0(y,x',\lambda)$ of $VR_0$ vanishes for $|y|>a$ and decays exponentially in $|y-x'|$, so $VR_0$ is a
Hilbert--Schmidt operator. So is $\vartheta R_0(\bar\lambda)$, hence
$\vartheta R(\bar\lambda)=\vartheta R_0(\bar\lambda)(1+VR_0(\bar\lambda))^{-1}$, and its adjoint $R\vartheta$. The trace of
a product of two Hilbert--Schmidt operators is the integral over the diagonal of the composition of their kernels,
which here is the continuous function $-(G_H-G_0)(x,x',\lambda)$. This gives the formula for the trace, and with
(ii), $(\log\det(1+VR_0))'=D'/D$ in the upper half plane. Both $\det(1+VR_0)$ and $D$ tend to $1$ as
$\lambda=i\tau^3\to\infty$, the second by (v). So they are equal.
```

Remark after the proof:

```latex
Parts (ii) and (vi) are known. For operators $i^{-N}\partial^N+V$ of any order $N$ with coefficients of compact
support, or of short range, \"Ostensson and Yafaev \cite[Theorems 4.3, 6.3 and 6.4]{OY} prove that the integral of
$G_H(x,x,\lambda)-G_0(x,x,\lambda)$ over $\R$ is $-\Delta'/\Delta$, where $\Delta$ is the Wronskian of solutions normalized at
$-\infty$ and at $+\infty$ divided by its free value, and that $\Delta$ is the perturbation determinant when there is no term
of order $N-1$; for $H$, $\Delta$ is $D$, since the terms of $\psi$ in $e^{\omega\zeta x}$ and $e^{\omega^2\zeta x}$ for $x\ge a$ drop out of the Wronskian.
```

Status note sentence:

```latex
The proof of (vi) uses the standard properties of determinants of trace class perturbations of the
identity (analyticity, the formula for the logarithmic derivative, and the trace of a product of two
Hilbert--Schmidt operators), from Simon's book \cite{Si}, without theorem numbers: the book was not at hand, and a search on 2026-12-16 found
only that the multiplicativity of the determinant is its Theorem~3.5 and Lidskii's theorem its Theorem~3.7 (as cited by
Bornemann, arXiv:0804.2543).
```

Bibliography:

```latex
\bibitem{Si} B. Simon, \emph{Trace Ideals and Their Applications}, 2nd ed., Math. Surveys Monogr. \textbf{120}, Amer. Math. Soc., Providence, 2005.

```

## 25 December 2026 · Codex · Free Floquet connections

Original Question 1 before Theorem 5.2 in isospectral_1_free_operator.tex

> Describe $\mathcal N$ globally. The one-mode solutions leave every small neighborhood of zero and return to zero as $t\to-\infty$ along another branch. Which branches are joined in this way?

## 25 December 2026 · Free Floquet lifespan

Question 1 before the lifespan theorem

> Describe $\mathcal N$ globally. Theorem 5.2 connects the all-minus and all-plus graphs by finite sets of modes. Which infinite sequences of amplitudes admit a global solution returning to zero in both time directions?

### 25 December 2026 · discrete_3 original finite elimination, replaced by the trace proof

~~~tex
\begin{proposition}\label{prop:degree}
For $N=2$ the following are the generic counts from the first $n=2r+2$
nonconstant return moments. In each row $n+1$ is the shortest initial
segment determining the whole marked germ generically.
\[
\begin{array}{c|r|r|r|r}
 r& n&\text{germs at }n&\text{arrays at }n&\text{arrays at }n+1\\\hline
 2&6&4&8&2\\
 3&8&3&18&6\\
 4&10&12&72&6\\
 5&12&10&200&20\\
 6&14&40&800&20\\
 7&16&35&2450&70
\end{array}
\]
\end{proposition}

\begin{proof}
Use the Bloch matrix of Proposition~\ref{prop:periodtwo} with diagonal
polynomials $A,B$ of degree at most $d_*=\lfloor r/2\rfloor$ in $x=1/w$
and off-diagonal product $U/x$, where $U=U_0U_1$, $U(0)=1$ and
$\deg U\le 2g$. Write their coefficients locally as $a_i,b_i,u_i$.
Subtract $M_1$ from the diagonal and scale the coefficient at shift $s$
by $t^{1-s}$ with $t^2(M_2-M_1^2)=1$. Every closed walk has shift sum
zero, so its weight scales by $t^k$ at length $k$. These invertible
changes normalize $M_1=0$, $M_2=1$ throughout the fiber.

Cayley--Hamilton gives the first diagonal entries of the powers and
their constant terms:
\[
 p_0=1,\quad p_1=A,\quad p_k=(A+B)p_{k-1}+(U/x-AB)p_{k-2},\qquad
 M_k=[x^0]p_k .
\]
Thus $a_0=0$. For $j>0$ the first contributions of $u_j$ and of
$a_j,b_j$ are $j u_j$ at $2j$ and $(j+1)a_j+j b_j$ at $2j+1$.
Indeed exponent $j$ requires $j$ off-diagonal pairs, with $j+1$ even
and $j$ odd positions for a diagonal step.

Here are the details of a finite polynomial certificate. In increasing
order through $n$ solve each even equation for $u_j$ when $j\le2g$ and
each odd one for $a_j$ when $j\le d_*$. Retain the other equations.
The first retained equation, at $2d_*+3$, is monic linear in $b_{d_*}$.
Substitute its solution throughout.

\emph{Spans two through five.} For $d_*=1$ write $R$ for the remaining
equation in $b_0$. For $d_*=2$ the two remaining equations in $y=b_1$ are
\[
 ay^2+by+c=fy^2+py+q=0 .
\]
Use their resultant $R$ in $y$, and recover $y=(fc-aq)/(ap-fb)$.
The indicated degrees and linear coefficient follow by the recurrence
over $\mathbb Q[M_3,\ldots,M_n]$. With all targets indeterminate the
degrees $D$ of $R$ in $b_0$ are respectively $4,3,12,10$.

To reproduce the nonvanishing checks, reduce modulo $1000003$ and use
the first $n-2$ entries of $(3,5,7,11,13,17,19,23,29,31)$ as
$M_3,\ldots,M_n$. Then $R$ retains degree $D$, $\gcd(R,R')=1$, and
for $d_*=2$ both $a$ and $ap-fb$ are units modulo $R$. Thus there is
no common root at infinity and each root gives just one pair. Compute
$S=[x^0]p_{n+1}$ after substitution modulo $R$. The determinants of the
coefficient rows of $1,S,\ldots,S^{D-1}$ in ascending powers of $b_0$ are
respectively $902968,739523,741142,527635$ modulo the same prime.
All divisions are defined there, so the nonvanishings hold generically
in characteristic zero. By Vandermonde the next reading separates all
$D$ roots, hence all $D$ germs.

\emph{Spans six and seven.} With $d_*=3$ write $X=b_0$, $Y=b_1$,
$Z=b_2$. After eliminating $b_3$ at order nine the three equations at
orders $11,13,k$ ($k=14,15$ respectively) are
\[
 AZ+B=G=H=0 ,
\]
where $A,B$ now denote polynomials in $X,Y$. The recurrence gives
$A_Y=-5M_3/6$, $G_{ZZ}=-2M_3/3$, and $H$ is quadratic in $Z$.
Only $H$ involves $M_k$, with coefficient $-1$. Use weights $1,2$ on
$X,Y$. The weights of $A,B$ are $2,5$. Put
\[
 P=A^2G(X,Y,-B/A),\qquad Q=A^2H(X,Y,-B/A).
\]
For $r=7$ replace $Q$ by $Q+21X^2P$ to cancel its highest weighted part.
Direct expansion over the same polynomial ring gives the pairs
(weight, degree in $Y$) as $(10,5)$ for $P$ and $(12,6)$ or $(11,5)$
for $Q$. In particular the leading coefficient of $P$ in $Y$ is constant
in $X$.

Let $\Delta=\operatorname{Res}_Y(A,B)$ and $F=\operatorname{Res}_Y(P,Q)$.
Then $\deg\Delta\le5$ by substitution. The Sylvester terms for $F$ use
$q=\deg_Y Q$ coefficients of $P$ and five of $Q$ with total $Y$ index
$5q$, hence $\deg F\le10q+5\operatorname{wt}(Q)-10q=60$ or $55$.
The check below gives five distinct roots of $\Delta$. At each, $A=B=0$
for one $Y$. No such pair solves the original system generically,
since $G$ fixes finitely many $Z$ before $M_k$ is chosen.

Each of these five points costs at least four in the resultant.
Indeed $P,Q$ lie in the square of its maximal ideal $\mathfrak m$.
Modulo $\mathfrak m^3$ they remove at most two of the six dimensions.
Multiplication by $Q$ modulo $P$ over the polynomial ring in $X$ has
determinant $F$ up to a scalar, by division in the Sylvester matrix.
Its cokernel surjects onto this quotient by $P,Q,\mathfrak m^3$.
Locally at the corresponding $X$ the determinant order equals the
dimension of the localized cokernel, by diagonalization over the local
principal ideal ring. Thus $R=F/\Delta^4$ has degree at most $40$ or $35$.

Extend the specialization above by $37,41,43,47$ as needed. The leading
coefficient of $\Delta$ in degree five is $85875$, and those of $F$ in
degrees $60,55$ are $122342,556427$. Both $\Delta$ and $R$ are squarefree
and they are coprime. Each root of $R$ gives one common finite $Y$:
existence follows from the constant leading coefficient of $P$, and
two common roots would force determinant order at least two. To compute
the next reading, run Euclidean division of $Q,P$ in $Y$ modulo $R$.
All pivots through the linear remainder are units. Recover $Y$ from it
and set $Z=-B/A$. The same power determinants as above are $281142$ and
$977956$. Thus both degrees are attained and the next reading again
separates the germs generically.

Finally, the normalized triples have dimension $n-2$ and the elimination
shows dominance. Exceptional triples with a vanishing bottom coefficient
or a deficient or repeated factorization of $U$ cannot dominate the
target. Each generic triple lifts to $\binom{2g}{g}$ arrays by splitting
$U$, giving the table.
\end{proof}

\begin{status}
Codex, 25 December 2026. Proof and exact certificate above, pending
independent review. See notes/span-degree.md and check\_span\_degree.py,
which also compares the recurrence to walks with constant and nonconstant
coefficients. For spans six and seven see notes/span-volume.md and
check\_span\_volume.py. The weighted degree checks use indeterminate
targets. Unit and separation tests use the indicated specialization.
No degree claim beyond the six spans. Novelty not checked.
\end{status}

~~~

### 25 December 2026 · discrete_3 §7 finite separation check, replaced by the pair argument

~~~tex
\emph{Separation by one further moment.} Here is a finite certificate.
Eliminate $H_{p+1}$ by $S_{p+1}=0$ (coefficient $-M_2=-1$). Compute
$S_{r+1}$ with $M_{2r+3}$ set to zero. The actual next moment equals
$-(r+1)$ times this value. Over the quotient of (7.2), the powers
$1,S_{r+1},\ldots,S_{r+1}^{D_r-1}$ form a basis in the following tests.
This is equivalent to separation on the generic reduced fiber.

For reproducibility reduce modulo $1000003$ and use the first $n-2$
odd primes in order for $M_3,\ldots,M_n$. In each weight, order
monomials by increasing exponent of $H_p$, then $H_{p-1}$ and so on.
Reduce all monomial multiples of the equations of that weight by row
echelon form after replacing lower weights by their previously found
normal forms. Keep the nonpivot monomials. For degrees $d_i$ of the
remaining equations, continue through weight
$\sum_{i=1}^p(d_i-i)+p$. The last $p$ weights have no survivors, so
the reduction spans by induction. The total number retained is $D_r$.
The same chosen pivot minors lift to the generic field, where the
dimension just proved makes these spanning monomials a basis.
Using them in increasing weight order, the determinants of the power
rows are
\[
\begin{array}{c|rrrrr}
 r&2&3&4&5&6\\\hline
 &415506&4070&86190&178853&906990\\
 r&7&8&9&10&11\\\hline
 &434589&770670&525656&471834&770256
\end{array}
\]
Thus separation holds generically for these spans. Since $D_r>1$,
the length is sharp.
~~~

### 25 December 2026 · VI.9.7 · boundary proof replaced by the moving-height argument

~~~tex
fundamental solutions on bounded blocks. Thus $D_L$ varies
continuously in measure on $K$. Here are details of this last step.
Map the upper half-plane to the disk, taking $i$ to zero.
For phases tending to a limit let $q_j$ be the boundary imaginary
part of $\log F_j-\log F$, with arguments in $(0,\pi)$.
It is uniformly bounded, vanishes on the image of $K$, and
tends weakly to zero in $L^2$ by convergence of its Poisson integrals.
The boundary real part is a constant tending to zero plus the conjugate
function $\mathcal C q_j$ (up to sign). For a trigonometric polynomial
$p$, $[p,\mathcal C]$ has finite rank since the Fourier multiplier
is constant on each half-axis. Hence
\[
 \limsup_j\|\mathbf 1_K\mathcal C q_j\|_1
 \le C\|\mathbf 1_K-p\|_2 .
\]
Indeed replace the indicator by $p$ using the $L^2$ bound, commute
$p$ across $\mathcal C$, and use $p q_j=(p-\mathbf 1_K)q_j$.
Approximation proves the assertion.

~~~

### 25 December 2026 · discrete_3 9.6 · replaced range and nonvanishing test

~~~tex
\begin{theorem}\label{thm:envelope}
The sharp generic length determining the marked germ is $N(r+1)+1$
in each of the following cases:
\[
 r<2N,\qquad 6\nmid r\text{ and }r<3N,\qquad
 r=p^a\text{ with }p\text{ prime and }\lceil r/N\rceil<p .
\]
In particular this holds for every prime span at every period.
\end{theorem}

\begin{proof}
\emph{Nonvanishing.} First put $\rho=0$ in (9.5).
For generic $\nu,\epsilon$ the system has
$\prod_{j=1}^{N-1}\binom r{\lfloor jr/N\rfloor}$ simple branches
on which $\theta\ne0$. To see this use the successive groups of
Theorem~\ref{thm:prime}. The reduction there needs no primality
once the edge is zero. It uses only the count and simplicity in
(9.6), valid for all $r$. In particular it allows empty groups.
It suffices that in one nonempty group $b$, every solution of
(9.6) with $d=r-b$ has $a_1\ne0$. Indeed that group's pole
coefficient in $\sum_s d_s A_s$ is then nonzero for generic
independent masses, and later groups preserve the constant term
at each lifting step. For group one use its constant term directly.

If $r<2N$, group one occurs and $a_1^r=-r!$ there for $H_r=1$.
If $2N\le r<3N$, group two occurs. For odd $r$, $a_1=0$
would give $U=\exp(H_2 x^2+x^r)\bmod x^{r+1}$,
contradicting $\deg U\le r-2$.
The last node has $d=\lceil r/N\rceil$. When $d=3$ and
$3\nmid r$, suppose its three roots in the notation of (9.6)
are $x,y,z$ with $x+y+z=0$. The two vanishing power sums give
\[
 (x^{r-2},y^{r-2},z^{r-2})\ \text{proportional to}\ (y-z,z-x,x-y).
\]
Since $|y-z|^2-|z-x|^2=3(|y|^2-|x|^2)$, a larger modulus
would give a shorter opposite side. Thus all moduli agree.
The roots then form a scaled triple of cube roots of unity,
contradicting the nonzero power sum of order $r$.

Finally for $r=p^a$
and $d<p$, suppose $a_1=0$. In the ordered root coordinates of
(9.6) the power sums of orders $1,b+1,\ldots,r-1$ vanish.
The roots are algebraic by finiteness. At a place over $p$
divide them all by one of largest absolute value and reduce.
The first power sum still vanishes, hence so does the $r$th
by Frobenius. Now $d$ consecutive power sums vanish and one
coordinate is one, impossible by Vandermonde inversion since
all nonzero multiplicities are at most $d<p$.

There are finitely many pairs of branches. Avoiding their proper
coincidence loci gives the full count of Theorem~\ref{thm:product}
with distinct residuals. Lifting as in Theorem~\ref{thm:dual}
proves the assertion.
\end{proof}

\begin{status}
Codex, 25 December 2026. The critical potential comes from Claude's
check\_span\_potential.py. The zero-mean comparison allows overlapping
degrees. check\_span\_envelope.py tests recovery in 56 cases and
small prime reductions. These checks do not enumerate the global
fibers. Independent review and priority open.
\end{status}

\item Does $M_{n+1}$ separate the germs of Theorem~\ref{thm:product}
generically for $N\ge3$, $r\ge 2N$ outside the cases settled above? The number of arrays is the germ
count times the factor in Theorem~\ref{thm:count}. For $N=3$, $r=2$
there are two germs and forty arrays \cite{D2}.
Theorem~\ref{thm:envelope} uses a critical value to obtain the
sharp cutoff for every prime span, all $r<2N$ and further cases.

~~~

## 25 December 2026 · Claude · discrete_3, Section 9: Theorems 9.2–9.5 for special spans

Removed after Theorem 9.6 (`thm:envelope`, now 9.2) settled every period and span. Written by Codex. The proof of Theorem 9.3 below contains an error in the
coefficient of t². It asserts that L_2 = 0 at the first group of nodes after v → 0. The middle nodes contribute to these rows at relative order t², and the correct
coefficient follows from (9.7). The conclusion was not affected. See review-ledger.md, 25 December.

```latex
\begin{theorem}\label{thm:dual}
For $r=2,3$ and every $N\ge2$, the sharp generic length determining
the marked germ is $n+1$.
\end{theorem}

\begin{proof}
Write $k=\lceil N/r\rceil$, $l=\lceil 2N/r\rceil$.
Theorem~\ref{thm:product} counts $h r^{N-k}>1$ germs, since
$\binom rj=r$ for $0<j<r$. We construct that many simple solutions
of (9.1)--(9.3) distinguished by $[x^{r+1}]S_1$ with $M_{n+1}=0$.
The predicted moment is $-(r+1)$ times this residual. Simplicity
and distinction persist in a complex open set, which meets the
generic locus.

\emph{Two high moments.} Start with a functional $\nu$ of mass one.
For a large parameter $T$ change just two input moments by
\[
 M_{n-1}=\nu(z^{n-1})+r\epsilon T^r,\qquad
 M_n=\nu(z^n)+r(r+1)T^q,\qquad
 q=\begin{cases}r+2,&h=1,\\r+r/(r-1),&h=r.\end{cases}
\]
Scale each unknown by $T$ to its weight in the preceding proof,
except that $V_{r+1}$ is scaled by $T^q$. Use the original fractional
weights. In the limit the last equation of (9.3) sets the scaled
$V_{r+1}$ to $r$. Indeed the two new terms in that equation have
orders at most $T^{r+1}$ and exactly $T^q$, respectively.
For $h=r$ the edge chain now gives
$a_j=-u^j$ for $1\le j<r$ and $u^r=1$ in scaled variables.
These solutions are simple. Only the last edge coefficient survives
in the polynomial $P$ of (9.4). Thus $P_r$ now has the additional
term $\sigma z^k$, where $\sigma=-u^{r-1}$ for $h=r$ and
$\sigma=0$ otherwise.

Write $L_i=[x^i]\log P$ and $A=P_1$. The limiting equations are
\[
 \nu(z^j L_i)=\epsilon\,\mathbf1_{(i,j)=(r,N-1)}
       \qquad(1\le i\le r,\ 0\le j<k_i).                     \tag{9.5}
\]
Only the indicated row reaches $M_{n-1}$, with coefficient $-1/r$
before scaling. Moreover
\[
 T^{-q-1}[x^{r+1}]S_1\longrightarrow -r(r+1)[z^{N-1}]A .
\]
Indeed in $z[x^{r+1}]\log D$ the coefficient of $z^n$ comes from
one copy of the $z^{N-1}$ term in $[x]D$ and $r$ copies of $-z^N$.
The coefficient of $z^{n-1}$ is $O(T^2)$ by the same degree count,
and $r+2<q+1$. All other contributions with $M_{n+1}=0$ are
$O(T^q)$.

\emph{Two groups of roots.} Fix distinct nodes $c_1,\ldots,c_N$
and put $d_s=1/\prod_{j\ne s}(c_s-c_j)$. Give the first $k$ nodes
nonzero masses tending to $1/k$, adjusted to make total mass one.
Give nodes $k<s\le l$ masses $\epsilon w_s$ and the remaining
nodes (only for $r=3$) masses $\epsilon t^3 w_s$, with generic
nonzero $w_s$. First let $\epsilon$ tend to zero at fixed $t$.
Use the cardinal polynomials on the first $k_i$ nodes at level $i$
and divide each equation by the corresponding mass. At level $r$
the right sides before division are $\epsilon d_s$.
The first $k$ nodes now have $L_i=0$ at every order, hence $P=1$
there. In particular
\[
             P_r=\sigma\prod_{j=1}^k(z-c_j).
\]
Write $A_s=A(c_s)$. For $r=2$ the remaining equations are simply
$A_s^2=2(P_r(c_s)-d_s/w_s)$.

For $r=3$ put $B=P_2$ and $Y_s=t A_s$ for $s>l$. Use the values
of $B$ at the first $l$ nodes as coordinates, since $\deg B<l$.
For $k<s\le l$ the second-order equations give
$B(c_s)=A_s^2/2+O(t)$, since the contributions from later nodes
contain $t^3(B(c_j)-Y_j^2/(2t^2))$. The third-order equations use
$L_3=P_3-AB+A^3/3$. At $t=0$ they give
\[
 A_s^3=6(P_3(c_s)-d_s/w_s)\quad(k<s\le l),\qquad
 Y_s^3=3d_s/w_s\quad(s>l).
\]
For the second group we multiplied the equation by $t^3$, so
its first correction has order at least two in $t$.
All limiting systems are triangular with nonzero simple roots for
generic weights. The rescaled equations are regular at each successive
limit. Thus the implicit function theorem gives $h r^{N-k}$
branches, with $Y_s=Y_s(0)+O(t^2)$.

By interpolation $[z^{N-1}]A=\sum_s d_s A_s$. For $r=3$ its
$t^{-1}$ coefficient distinguishes the choices in the last group.
Its constant term distinguishes all remaining choices in either
span, including $\sigma$. Indeed each summand for $k<s\le l$
is a nonzero multiple of an $r$th root of an affine function of
$1/w_s$. Different branches at fixed $\sigma$ have nonconstant
difference. Different $\sigma$ shift the zero of the affine function,
so the difference is again nonconstant, by branching at that zero.
There is at least one such node, and the weights vary independently.
The same argument applies to the last group alone.
Thus all values differ for generic weights, then small nonzero $t$
when needed, small nonzero $\epsilon$, and finally large $T$.
\end{proof}

\begin{status}
Codex, 25 December 2026. Proof pending independent review.
See notes/span-dual.md and check\_span\_dual.py for scaling and
root-sum checks at periods two through nine. Novelty not checked.
\end{status}

\begin{theorem}\label{thm:four}
For $r=4$ and every $N\ge2$, the sharp generic length determining
the marked germ is $5N+1$.
\end{theorem}

\begin{proof}
Period two follows from Theorem~\ref{prop:degree}. For $N\ge3$
write $k,l,p$ for $k_1,k_2,k_3$ of (9.4), respectively.
Use the two high moments of Theorem~\ref{thm:dual}, with $q=6$
for $h=1,2$ and $q=16/3$ for $h=4$. Again (9.5) holds and we
must separate the values of $[z^{N-1}]A$. Write
$(A,B,C,E)=(P_1,P_2,P_3,P_4)$. Their degree bounds are strictly
below $N,p,l,k$, respectively, with the following exceptions:
\[
 h=2:\quad [z^l]C=-u/2,\quad u^2=8/3;\qquad
 h=4:\quad [z^k]E=-u^3,\quad u^4=1.
\]
Indeed for $h=2$ the leading edge equations are $-2a_1=u$,
$-3ua_1=4$ by (9.1), and for $h=4$ the preceding proof applies
unchanged. All edge choices are simple.

Use the same nodes and $d_s$ as before. After the first $k$ nodes
give the three successive groups ending at $l,p,N$ masses
$\epsilon w_s,\epsilon t^4 w_s,\epsilon v^4 w_s$, respectively,
adjusting the first $k$ masses as before. Put $F_s=d_s/w_s$.
Use values at the initial $N,p,l,k$ nodes as coordinates for
$A,B,C,E$, respectively. Take $\epsilon$ to zero first. As before
$P=1$ at the first $k$ nodes, fixing $E$ by interpolation.

Next take $v$ to zero at fixed $t$. At $s>p$ the equation
$v^4 L_4(c_s)=F_s$ gives
$(vA_s)^4=-4F_s$ in the limit. The correction to $vA_s$ is
$O(v^2)$ since $B,C,E$ are interpolated from earlier nodes.
These last nodes drop out of the lower equations, since
$v^4 L_i(c_s)=O(v^{4-i})$ for $i<4$. Thus $L_3=0$ throughout
$k<s\le p$, and $L_2=0$ for $k<s\le l$. In this first group
\[
 B_s=A_s^2/2,\qquad C_s=A_s^3/6,\qquad A_s^4=24(E_s-F_s),
\]
where subscripts denote evaluation. In particular $C$ is now fixed
independently of $t$.

For $l<s\le p$ set $Z=tA_s$, $W=t^2 B_s$. The two equations are
\[
 t^3 C_s-ZW+Z^3/3=0,\qquad
 t^4 E_s-t^3 ZC_s-W^2/2+Z^2 W-Z^4/4=F_s.
\]
At $t=0$ there are six simple solutions. Writing $Z_0,W_0$ for
their coordinates, implicit differentiation in $t^3 C_s$ gives
$Z=Z_0+t^3\lambda C_s+O(t^4)$, where
\[
\begin{array}{lll}
 Z_0^4=36F_s,& W_0=Z_0^2/3,& \lambda=3/Z_0^2,\\
 Z_0=0,& W_0^2=-2F_s,& \lambda=1/W_0 .
\end{array}
\]
The successive scaled equations are regular at each limit and
triangular there with invertible diagonal blocks for generic weights.
Hence they lift by the implicit function theorem, giving
$h4^{l-k+N-p}6^{p-l}$ branches, the count of Theorem~\ref{thm:product}.

In $\sum d_s A_s$ the coefficient of $v^{-1}$ separates the last
group by independent variation of its weights. In the constant
term in $v$, the coefficient of $t^{-1}$ similarly separates all
choices of $Z_0$. The constant term in $t$ separates the first
group and, for $h=4$, the edge by the shifted root argument of
Theorem~\ref{thm:dual}. Here $l>k$.

It remains to distinguish the two signs at each zero $Z_0$ and,
for $h=2$, the edge. The coefficient of $t^2$ is
$\sum_{l<s\le p}d_s\lambda_s C_s$. Each $\lambda_s$ is a
nonzero constant times $F_s^{-1/2}$, independently variable.
At every such node $C_s$ is generically nonzero, since the
interpolant of the initial $l$ values contains each freely varying
$A_i^3/6$ ($k<i\le l$) with nonzero coefficient. For opposite
edges when $h=2$, the two interpolants have nonzero difference
$-u\prod_{i\le l}(z-c_i)$ and generically nonzero sum at that node
by the same variation. Thus even reversing signs cannot hide an
edge change, and $p>l$. This separates every pair for generic
weights. Lifting successively in $t,v,\epsilon,T^{-1/3}$ proves
the assertion as in Theorem~\ref{thm:dual}.
\end{proof}

\begin{status}
Proved above, added by Codex on 25 December 2026.
check\_span\_four.py checks both slopes symbolically, the high
moments and leading edge equations against (9.1)--(9.3), and
distinct first and middle group signatures for periods 3 through 12.
No full fiber enumeration or independent review. Novelty not checked.
\end{status}

\begin{theorem}\label{thm:prime}
For $r\in\{5,7,11,13\}$ and every $N\ge2$, the sharp generic
length determining the marked germ is $N(r+1)+1$.
\end{theorem}

\begin{proof}
\emph{A local test.} For $1\le b<r$ put $d=r-b$ and
$U=1+\sum_{i=1}^d a_i x^i$. Write $H_i=[x^i]\log U$. We require
that the $\binom rd$ solutions of
\[
 H_{b+1}=\cdots=H_{r-1}=0,\qquad H_r=1                         \tag{9.6}
\]
have distinct $a_1$. The count and simplicity are immediate in
root coordinates $U=\prod_{j=1}^d(1-y_jx)$.
Indeed $-iH_i=\sum_j y_j^i$. The consecutive powers give no
point at infinity by \cite[Proposition~2.9]{CKW}. If there were
at most $d-1$ distinct nonzero values, the first as many zero
sums would annihilate their multiplicities by Vandermonde
inversion, impossible. Thus the Jacobian is invertible, again
by Vandermonde, and B\'ezout gives $r!/b!$ ordered solutions.
These arguments also work over an algebraic closure in
characteristic greater than $r$.

Here are reproducible finite checks of distinction. For $d=1$
it is automatic. Otherwise work modulo $1000003$, set $a_1=1$
and put $D=\binom rd/r$. In the quotient by
$H_{b+1},\ldots,H_{r-1}$ compute the characteristic polynomial
$f$ of multiplication by $H_r$. Express the coordinates as
polynomials in $X=H_r$ using the powers $1,X,\ldots,X^{D-1}$.
The following checks suffice independently of how the quotient
was computed:
\[
 \deg f=D,\quad f(0)\ne0,\quad \gcd(f,f')=1,\quad
 (H_{b+1},\ldots,H_r)=(0,\ldots,0,X)\pmod f .
\]
They hold for every indicated pair, by
\texttt{check\_span\_prime\_data.py} on
\texttt{span\_prime.json}, using the recursion
$iH_i=ia_i-\sum_{j<i}jH_j a_{i-j}$ for $j\ge1$, with $a_i=0$
above degree $d$. The largest $D$ for the four spans is
$2,5,42,132$, respectively. At each root of $f$, replace $x$
by $cx$ for all $c^r=1/X$. This gives $rD$ distinct first
coefficients. The simple solutions lift by Hensel's lemma over
a finite unramified extension of the local field, so distinction
holds in characteristic zero (the finite system is defined over
the rationals).

\emph{Successive groups.} For any prime $r$ passing the local test
use the two high moments of Theorem~\ref{thm:dual}. Indeed
$h=1$ or $r$, so the same weight computation gives (9.5), the
same edge choices and the same separating quantity $\sum d_s A_s$.
Keep the first $k_1$ nodes as there and give group
$k_b<s\le k_{b+1}$ mass $\epsilon t_b^r w_s$ at node $s$,
where $t_1=1$. First take $\epsilon$ to zero, fixing
$P_r=\sigma\prod_{j\le k_1}(z-c_j)$ as before. Then take
$t_b$ to zero in decreasing order of $b\ge2$.

At this step later groups have dropped out. Interpolate each
$P_i$ using its first $k_{r+1-i}$ values after subtracting any
fixed edge term. At a node of group $b$ the free values are
exactly those for $i\le d$. Scale them to $a_i=t_b^i P_i(c_s)$.
Higher coefficients are interpolated from earlier nodes, hence
enter the scaled polynomial only at order $t_b^{d+1}$ or higher.
For $i>b$ the cardinal rows at this node are exact evaluations
since $k_i\ge k_{b+1}$. Multiplying by $t_b^i$ gives (9.6)
in the limit with right side $d_s/w_s$ in place of one.
For $i\le b$ the contributions to earlier rows are
$O(t_b^{r-i})$, hence disappear. This proves the reduction
inductively. The first group instead has
$A_s^r=r!(P_r(c_s)-d_s/w_s)$ by exponentiating the log equations.

All limiting blocks are simple for generic weights. On lifting,
the scaled first coefficient at the current node changes by
$O(t_b^{d+1})$, even as earlier nodes vary, by the order of the
interpolated terms. Thus the pole coefficient of $\sum d_s A_s$
separates this group's choices: its summands are distinct
constant multiples of independently variable $(d_s/w_s)^{1/r}$
by (9.6). The constant term retains precisely the earlier groups.
The first group separates the edge by the shifted root argument
of Theorem~\ref{thm:dual} if $h=r$, when $k_2>k_1$.
Finally $b=\lfloor (s-1)r/N\rfloor$ in group $b$, so the
number of lifted branches is exactly the product in
Theorem~\ref{thm:product}. This proves generic separation.
\end{proof}

\begin{status}
Proved above, Codex, 25 December 2026. check\_span\_prime.py
verifies the modular identities through prime span 13, including
span three and a direct two-factor check. It does not enumerate
global fibers. Conca, Krattenthaler and Watanabe, Proposition 2.9,
checked at source. Independent review and priority open.
\end{status}

\begin{theorem}\label{thm:six}
The sharp generic length determining the marked germ is $N(r+1)+1$
for $r=6$ at every period, and for $r=9,10$ when $N\ge r-1$.
\end{theorem}

\begin{proof}
We use the groups of Theorem~\ref{thm:prime}, retaining one more
coefficient. Periods two and three for span six follow from
Theorems~\ref{prop:degree} and~\ref{thm:cubic}. Except for
$(r,N)=(6,4)$, every group $1\le b\le r-2$ is nonempty.

\emph{Local data.} For $2\le d\le r-2$ the pair $(a_1,a_d)$
separates (9.6) for these spans. Here is the finite certificate
procedure, implemented in \texttt{check\_span\_six.py}.
Modulo $1000003$ take the characteristic polynomial $f$ of
multiplication by $a_1+17a_d$ in (9.6). In all sixteen cases
$\deg f=\binom rd$ and $\gcd(f,f')=1$. As in the preceding proof
express the coordinates in the power basis and verify (9.6)
and $a_1+17a_d=X$ directly modulo $f$. For $b<d$ one may use
$H_1,\ldots,H_b$ as variables, setting coefficients of
$\exp(\sum_{i\le b}H_i x^i)$ at orders $d+1,\ldots,r$ to
$0,\ldots,0,-1$, respectively. Simplicity and lifting are as
before. Rescaling gives the pair test also for $H_r=F\ne0$.

\emph{Edge.} In the high moments take $q=h\delta$ for $h>1$
and $q=r+2$ otherwise. By the edge recursion of
Theorem~\ref{thm:product}, the scaled $a_l$ of (9.1) are
nonzero constant multiples of $u^l$ and the last equation gives
$c u^h=r$ for some fixed $c\ne0$. Only $a_{h-1}$ retains its full
weight, so the $h$ choices give distinct leading coefficients
of $P_{r-e+1}$ at degree $k_e$. They first enter group $e$,
since earlier nodes use free values of that polynomial.
For $h=r$ the first group already separates them. All other
scalings and the residual are unchanged.

\emph{Response of earlier nodes.} Fix a group $b\ge2$ with
$d=r-b\ge2$ and later groups removed. Put $F_s=d_s/w_s$.
Write $m_j=t_g^r w_j$ for the mass after removing $\epsilon$
at node $j$ in an earlier group $g$. Let $\ell_j$ be the cardinal
polynomials on the first $k_b$ nodes. In the earlier system
let $R_j$ be the derivative of $\sum_{i\le k_b}d_i A_i$ when
the right side of the divided order-$b$ row at node $j$ increases
by one. The earlier solution is simple by successive lifting.

For $s$ in group $b$ denote its limiting local coefficients by
$a_{i,s}$. The coefficient of $t_b^d$ in the separating sum is
\[
 \sum_s\frac{d_s}{a_{d,s}}K_s,\qquad
 K_s=P_{d+1}(c_s)+\frac rb
       \sum_{k_1<j\le k_b}\ell_j(c_s)R_j/m_j,                 \tag{9.7}
\]
evaluated on the earlier solution. Indeed the first inherited
term in the scaled polynomial is $t_b^{d+1}P_{d+1}(c_s)x^{d+1}$.
Increasing its coefficient by one infinitesimally gives variation
$xU/a_d$ of $U$, since the log varies only at order one.
This gives the first term after dividing by $t_b$. Among earlier
rows only order $b$ contributes at order $t_b^d$. Its right side
changes at that order by $-\ell_j(c_s)w_s H_b/m_j$.
Writing $Q=\sum_{i=1}^b H_i x^i$, comparison in
$U'-UQ'=rF_s x^{r-1}$ gives $bH_b a_d=-rF_s$.
This proves (9.7). The first $k_1$ nodes are frozen.

\emph{Nonvanishing.} The part of $K_s$ independent of any new
edge choice is nonconstant on every earlier branch. First let
$g=b-1\ge2$ and take $t_g$ small with preceding parameters fixed.
At a node $j$ of group $g$ the local degree is $D=d+1$.
The derivative of its first coefficient with respect to $H_{g+1}$
at fixed other imposed log coefficients is
\[
 -D/(g H_g)=D a_{D,j}/(r F_j).
\]
Indeed $x^2 U'-DxU$ has degree at most $D$ and its log variation
through order $r$ is $x^2Q'-Dx$, now with $\deg Q=g$.
Consequently
\[
 \lim_{t_g\to0}t_g^D K_s=
 (1+D/b)\sum_{j\text{ in group }g}\ell_j(c_s)a_{D,j}.
\]
To see the scaling, a unit order-$b$ perturbation at $j$ enters
the scaled block with factor $t_g^b$. Its inverse Jacobian stays
bounded, and the first coefficient is divided by $t_g$.
After division by $m_j$ this gives order $t_g^{-D}$.
The earlier components have no such division by $t_g$, and
perturbations at preceding nodes give at worst $O(t_g^{-1})$.
Interpolation supplies the summand with multiplier one.
The limit is nonconstant because the nonzero $a_{D,j}$ scale
independently as $F_j^{D/r}$.

For $b=2$ the first group instead gives $R_j=-d_j(r-1)/A_j$
by differentiating the exponential at fixed $P_r$.
Since $F_j=P_r(c_j)-A_j^r/r!$, the coefficient of
$\ell_j(c_s)A_j^{r-1}/(r-1)!$ in (9.7) is $1+(r-1)/2$.
For $(6,4)$ the groups are $1,3,4$. At $b=3$ the same calculation
gives $R_j=-20d_j/A_j^2$, $F_j=-A_j^6/720$ and multiplier
$1+4/3$ on $\ell_j(c_s)A_j^4/24$.

\emph{Separation.} The pole and constant terms first distinguish
the local first coefficients and all earlier choices as before.
At fixed earlier choices a new edge adds to $K_s$ a distinct
constant multiple of $\prod_{j\le k_b}(c_s-c_j)$, with no
change to the earlier responses. Since the common part is
nonconstant, two such functions cannot be proportional unless
the edges agree. Each $1/a_{d,s}$ is a nonzero constant times
$F_s^{-d/r}$. Independent variation of these masses in (9.7)
therefore separates the edge and all remaining local choices
by the pair test. This proves separation inductively. The last
group with $d=1$, if present, needs only the pole term.
The count and lifting finish as in Theorem~\ref{thm:prime}.
\end{proof}

\begin{status}
Proved above, Codex, 25 December 2026. check\_span\_six.py
verifies the sixteen local certificates and variation identities.
The coupling of earlier rows is proved analytically. No global
fiber enumeration. Independent review and novelty open.
\end{status}
```

## 26 December 2026 · Codex · V.3.1 and Paper 0

Removed the assertion in the opening of V §3 that reality of the transformed Sturm–Liouville potential requires a real parameter. The original wording was “There $\lambda_0$ has to be real to give a real potential. Here the Lagrange form $B$ makes non-real $\lambda_0$ possible.” V.3.6 gives the precise comparison. Replaced the duplicated argument below with a reference to the paragraph after I.2.3.

```tex
(iii) \emph{$\dim N_+(\lambda_0)=2$.} By Lemma~I.\ref{I-lem:weyl}(i) and the signature of $B$ it is at most two. Let $w$ be
a solution of $Hw=\lambda_0w$, $\theta$ a smooth function with $\theta=0$ for $x<-1$ and $\theta=1$ for $x>0$, and
$g=(H-\lambda_0)^{-1}(H-\lambda_0)(\theta w)$, where $(H-\lambda_0)(\theta w)$ is smooth with compact support. Then
$s=\theta w-g$ is a solution, $s=-g$ for $x<-1$, so $s\in N_-(\lambda_0)$, and $w-s=g$ for $x>0$, so
$w-s\in N_+(\lambda_0)$. So every solution is a sum of elements of $N_-(\lambda_0)$ and $N_+(\lambda_0)$, and
$\dim N_+(\lambda_0)\ge3-1$.
```

After Paper 0 Proposition 7.4 the finite computer algebra observation for p ≤ 5 and s ≤ 4 is superseded by the all-order identification. The original tests remain in the computations section.

## 26 December 2026, passages removed or replaced after review #167 (Claude)

**bsq_4_scattering_embedded.tex, the class of functions in the trace formula:**

```tex
to a constant. So $\xi_K$ is the spectral shift function of the pair $H$, $H_0$. We have not looked up for which
class of functions $f$ the general theory then gives the trace formula. The formula
```

**bsq_3_ergodic_density_of_states.tex, proof of 2.5(iii) by Kotani theory:**

```tex
(iii) By (ii), Theorem~\ref{thm:kotani}(ii) and Fubini, for almost every $\omega$, $\operatorname{Im}G_{H_\omega}(x,x,E+i0)>0$ for almost
every $E\in\R$ and all $x$ outside a discrete set. The argument of the proof of Theorem~\ref{thm:kotani}(ii), with $K$ any set of positive
measure, shows that the absolutely continuous part of the spectral measure charges $K$. The multiplicity is at most one on $\{\gamma>0\}$ by
Proposition~\ref{prop:ip}(iv).
```

**bsq_2_floquet_three_point.tex, the comparison with Badanin and Korotyaev after 5.3:**

```tex
The term appears to come from their (6.17): with $z=\nu n-p_0/(\sqrt3\pi n)+\delta_n$ the
identity $e^{\tau z-2p_0\tau^2/(3z)}=(-1)^ne^{-z/2+p_0/(3z)}e^{i\sqrt3\delta_n/2}$ holds only with $p_0/(\nu n)$ in place of $p_0/z$ in the
phase, and the true phase is $\frac{\sqrt3}2\bigl(\delta_n+4p_0^2/(9\nu^3n^3)+O(n^{-5}+|\delta_n|n^{-2})\bigr)$
after subtracting $\pi n$. The difference is harmless in their
Section~6, but (6.17) is used again in the proof of Lemma~7.3, where (7.16), (7.17) claim the accuracy $O(n^{-7/2})$; cubing,
$3(\nu n)^2\cdot(-4p_0^2/(9\nu^3n^3))=-4p_0^2/(3\nu n)$ cancels the extra term of (7.10) and (1.13). For the smoother, zero-mean $q$ case, their Lemma~8.1, (8.1), gives at the positive roots
$z+2p_0/(3z)=\nu n+O(n^{-4})$, hence no term in $1/n$ either. The published version \cite{BK2} has the same formulas, numbered continuously: (1.10), (1.13), (6.17) and (7.10) of the preprint are (10), (13), (112) and (123) there. The phase $\pi/6$ in their (1.10) also appears to have
the wrong sign (their own (7.10) gives $\int p\cos(2\pi nx-\pi/6)\,dx$, in agreement with Proposition~\ref{prop:threepointsmall}(i)); we have not pursued this,
and we use only amplitudes from their paper.
```

**bsq_9_real_curves.tex, the paragraph after Proposition 4.2:**

```tex
The construction is a standard application of Viro's method. We have not found Proposition~\ref{prop:sstar} or this proposition in the literature on real trigonal curves and Harnack curves, although our search was not exhaustive. In the Weierstrass form of Degtyarev, Itenberg and Kharlamov \cite[Section~3.3]{DIK}, a curve of the family is a trigonal curve in the Hirzebruch surface $\Sigma_{n+1}$ with a vertical flex over $z=\infty$, where the cubic coefficient $g_3$ has a simple zero; $s_*=0$ means that the linear coefficient $g_2$ vanishes there to order at least two. Their classification of real trigonal M-curves by real dessins \cite[Section~6.2]{DIK} is stated for almost generic curves, which have no vertical flexes, so it does not apply directly. Nisse \cite[Theorem~3.2]{Ni} proves that the polynomial of a nonsingular Harnack curve, in the sense of Mikhalkin, has a nonzero coefficient at every lattice point of its Newton polygon. When the Newton polygon is the full triangle (translate $z$ first if necessary), the missing interior point $(2n+1,1)$ thus excludes a Harnack curve in that sense. Proposition~\ref{prop:sstar} also excludes M-curves. Our sharp count concerns all compact affine ovals. Question~29.1 of \cite{Ni} asks for a bound on ovals in maximal position, for instance those bounding holes after applying the logarithm map. Corollary~\ref{cor:ovalholes} below establishes sharpness for the latter count in the original coordinates of $b_t$. For $n\le10$ the triangulation, the sign condition and the integrality were checked exactly, and for $n=1$ the polynomial $b_t$ in normal form was checked to be nonsingular with exactly three compact ovals for $t=\tfrac18,\tfrac1{10},\tfrac1{20}$, and for $n=2$ to be nonsingular with exactly six for $t=\tfrac18,\tfrac1{12},\tfrac1{20}$ (exact counts). Proposition~\ref{prop:patch} also follows from Proposition~\ref{prop:mcurves}. For $3n+1$ in place of $m$ the curve there has
$\deg S=1+\deg\beta+\deg\gamma\le2n$ and $3n$ compact ovals. Adding $\eta z^{3n+2}$ to $T$ gives a curve of the family
for $m=3n+2$ with $s_*=0$. For small $\eta$ the compact ovals persist, being smooth and contained in a fixed compact
set, and a small change of the constant term keeps the curve nonsingular, as at the end of the proof above. For example,
\[
y^3-21z(z+6)\,y=10^{-6}z^5+z(z+6)^3+343z^2-\tfrac7{100}
\]
is nonsingular and has exactly three compact ovals. A random search over $10^5$ curves with $s_*=0$ finds at most two compact ovals for $m=5$ and three for $m=8$.
```

## 26 December 2026, cuts in Part VII, Section 3 (Claude)

Superseded by Lemma 3.7 and Theorem 3.8. Tests: check_weyl_split.py. Remark VII.3.6 keeps the numbering.

**Lemma 3.5(ii)-(iv), statement:**

```tex
\item[(ii)] Let $p_+=p_-+1$, and let $\mathcal T$ be a matrix with $\mathcal T^*\mathbf B(0)\mathcal T=\left(\begin{smallmatrix}0&1&0\\1&0&0\\0&0&1\end{smallmatrix}\right)$,
in blocks of sizes $p_-$, $p_-$, $1$. Then $\mathcal T^{-1}V(\lambda)$ is the graph $\{(M\xi,\xi):\xi\in\C^{p_+}\}$ of a $p_-\times p_+$ matrix
$M(\lambda)$ analytic in $\lambda$. In the basis $W=\mathcal T\binom M1$ of $V$, with $P_b=(1_{p_-}\ 0)$ and $P_c=(0\ 1)$,
\[
\Gamma_V=W^*\mathbf BW=P_b^*M+M^*P_b+P_c^*P_c=\operatorname{Im}\mathcal G(\lambda),\qquad \mathcal G=2iP_b^*M+iP_c^*P_c ,
\]
where $\operatorname{Im}\mathcal G=\frac1{2i}(\mathcal G-\mathcal G^*)$. So $\xi^*\mathcal G\xi$ is a Herglotz function for every $\xi$, and
$\Gamma_V(E+i\varepsilon)/\varepsilon$ is nonincreasing in $\varepsilon>0$, in the order of Hermitian matrices, for every real $E$.
\item[(iii)] If $p_+=p_--1$, (ii) holds for $V^\perp$, the jets of $N_-(\bar\lambda)$, with $-\mathbf B$ in place of $\mathbf B$ and
$M$ analytic in $\bar\lambda$; the function $-\overline{\xi^*\mathcal G(\bar\lambda)\xi}$ is then Herglotz, and $\Gamma_{V^\perp}(E+i\varepsilon)/\varepsilon$
is again nonincreasing. At a real $E$ where $V(E+i0)$ exists, $V^\perp$ tends to $V(E+i0)^\perp$, and the radical of $B$ on it is $V_0$.
\item[(iv)] In (ii) the first block can be chosen inside $\{v:e_1^Tv=0\}$. Then $e_1^TW$ does not depend on $\lambda$, and
\[
\varepsilon a(\lambda)=\varepsilon\,e_1^TW\Gamma_V^{-1}W^*e_1=\sup_{u\in N_-(\lambda)}\frac{|u(0)|^2}{2\int_{-\infty}^0|u|^2}
\]
is nondecreasing in $\varepsilon=\operatorname{Im}\lambda$, for every real $E=\operatorname{Re}\lambda$. In the case of (iii) the same holds for
$N_-(\bar\lambda)$ in place of $N_-(\lambda)$.
```

**Lemma 3.5(ii)-(iv), proof:**

```tex
(ii) The first block of coordinates spans a subspace on which $\mathbf B(0)$ vanishes; it meets $V(\lambda)$, on which $B$ is positive
definite, only in $0$, and the dimensions add up to $n$. So $\mathcal T^{-1}V(\lambda)$ is a graph over the last $p_+$ coordinates, and $M$ is analytic,
since $V(\lambda)$ is spanned by analytic vectors (proof of Theorem~\ref{thm:acodd}(i)). For $v=\mathcal T(M\xi,\xi)$,
$B(v,v)=2\operatorname{Re}\bigl((M\xi)^*P_b\xi\bigr)+|P_c\xi|^2$, which is the formula for $\Gamma_V$. It is positive definite, so
$\operatorname{Im}\xi^*\mathcal G\xi>0$ for $\xi\ne0$, and by the Herglotz representation $\xi^*\Gamma_V(E+i\varepsilon)\xi/\varepsilon=b_\xi+\int d\sigma_\xi(t)/((t-E)^2+\varepsilon^2)$
with $b_\xi\ge0$ and a positive measure $\sigma_\xi$, which is nonincreasing in $\varepsilon$.

(iii) For $\mu=\bar\lambda$ in the lower half plane and $u\in N_-(\mu)$, $-B(u,u)(x)=2\varepsilon\int_{-\infty}^x|u|^2$, so $-\mathbf B$ is positive
on these jets, whose space has dimension $p_-=p_++1$, one more than the number of negative squares of $-\mathbf B$. It is $V^\perp$: for $u\in N_-(\lambda)$
and $v\in N_-(\bar\lambda)$, $B(u,v)$ is constant and tends to zero at $-\infty$. The proof of (ii) applies, with analyticity in $\mu$; then
$\operatorname{Im}\xi^*\mathcal G(\mu)\xi>0$ for $\xi\ne0$ and $\operatorname{Im}\mu<0$, and $f(\lambda)=-\overline{\xi^*\mathcal G(\bar\lambda)\xi}$ is analytic in
the upper half plane with $\operatorname{Im}f(\lambda)=\xi^*\Gamma_{V^\perp}\xi$. Since $\mathbf B$ is nondegenerate, the $\mathbf B$-orthogonal
complement is continuous on the Grassmannian, and $X^\perp\cap X^{\perp\perp}=X^\perp\cap X$ is the radical of $X$.

(iv) Number the jet coordinates $0,\dots,n-1$. By Lemma~\ref{lem:odd}(ii) (see the proof of Theorem~\ref{thm:kotaniodd}(i)) the entries of
$\mathbf B$ at places $(b,a)$ with $a+b=n-1$ are those of the antidiagonal, $\pm1$, and all others have $a+b\le n-3$. So the last unit vector
$e_n$ is $\mathbf B$-orthogonal to $\{v_0=0\}$, itself included, and in the order $(0;1,\dots,n-2;n-1)$
\[
\mathbf B=\begin{pmatrix}\beta&r&\pm1\\r^*&C&0\\\pm1&0&0\end{pmatrix},
\]
so $C$, the form on the coordinates $1,\dots,n-2$, is nondegenerate and $\mathbf B$ is $C$ plus a hyperbolic plane: $C$ has signature
$(p_+-1,p_--1)$. Let $N$ be spanned by $e_n$ and a maximal isotropic subspace of $C$; it is isotropic for $\mathbf B$, of dimension
$\min(p_+,p_-)=p_-$ in case (ii), and lies in $\{v_0=0\}$. By Witt's theorem it is the first block of a basis $\mathcal T$ as in (ii). Then
$e_1^TW=e_1^T\mathcal T\binom M1=e_1^T\mathcal T\binom01=:g$, and
\[
\varepsilon a=\sup_\xi\frac{|g\xi|^2}{\xi^*(\Gamma_V/\varepsilon)\xi},
\]
where each quotient is nondecreasing in $\varepsilon$ by (ii). The formula with $N_-(\lambda)$ is $B(u,u)(0)=2\varepsilon\int_{-\infty}^0|u|^2$. In the
case of (iii) the same construction applies to $-\mathbf B$ and $V^\perp$.
```

**Proposition 3.6 with its proof, the discussion after it and the status note:**

```tex
With the lemma, the proof of \cite[Theorem~6.6]{KS88} goes through once one monotonicity is known. For real $E$, $j=r(E)$ and $L>0$ let
\[
\Lambda_j(\varepsilon)=\mathbb E\Bigl[\,\sum_{i\le j}\log\bigl(1+2\varepsilon\rho_i(E+i\varepsilon)\bigr)\Bigr],
\]
with $\rho_i$ as in Proposition~\ref{prop:window}, and $\Lambda^U_j$ the same for $U$ and the window $[-L,0]$.

\begin{proposition}\label{prop:kstransfer}
Suppose that at almost every $E$ with $1\le r(E)\le k-1$ there are $C_1$ and $\varepsilon_0>0$ such that
\[
\Lambda_j(\delta)\le\Lambda_j(\varepsilon)+C_1\varepsilon\quad\text{and}\quad\Lambda^U_j(\delta)\le\Lambda^U_j(\varepsilon)+C_1\varepsilon\qquad(0<\delta<\varepsilon<\varepsilon_0),
\]
for instance because $\Lambda_j$ and $\Lambda^U_j$ are nondecreasing on $(0,\varepsilon_0)$. Then, for $P$-almost every $\omega$, $m_\omega=n-2r$ almost everywhere.
\end{proposition}

\begin{proof}
Fix $E$ with $j=r(E)\in[1,k-1]$ at which the hypothesis holds, the limits $V(E+i0)$, $U(E+i0)$ exist almost surely (Theorem~\ref{thm:acodd}(i)
and Fubini's theorem), $\operatorname{Im}\mathbb E[G_{H_\cdot}(0,0,E+i\varepsilon)]$ has a finite limit as $\varepsilon\downarrow0$, and
$(\gamma_1+\dots+\gamma_j)(E+i\delta)\to(\gamma_1+\dots+\gamma_j)(E)$ as $\delta\downarrow0$; the last holds for almost every $E$ by the argument of
\cite[Lemma~6.1(b)]{KS88}, because the sum is subharmonic on $\C$ by the dyadic argument in the proof of Theorem~\ref{thm:strip} below. Let $0<\delta<\varepsilon<\varepsilon_0$. By the proof of
Proposition~\ref{prop:window}(i) and Lemma~\ref{lem:split}(i),
$\Lambda_j(\varepsilon)+C_1\varepsilon\ge\Lambda_j(\delta)\ge2L(\kappa_1+\dots+\kappa_j)(E+i\delta)=2L(\gamma_1+\dots+\gamma_j)(E+i\delta)$, and as $\delta\downarrow0$,
$\Lambda_j(\varepsilon)+C_1\varepsilon\ge2L(\gamma_1+\dots+\gamma_j)(E)=2LT(E)$, since $\gamma_i(E)=0$ for $j<i\le p_+$. On the other hand
$\mathbb E[\sum_i\log(1+2\varepsilon\rho_i)]=2L\operatorname{Re}w(E+i\varepsilon)$ by Proposition~\ref{prop:window}(i), and
$\partial_\varepsilon\operatorname{Re}w=\operatorname{Im}\mathbb E[G_{H_\cdot}(0,0,E+i\varepsilon)]$ is bounded on $(0,\varepsilon_0)$, so
$\operatorname{Re}w(E+i\varepsilon)\le\operatorname{Re}w(E+i0)+C\varepsilon$, where $\operatorname{Re}w(E+i0)=\lim_\delta T(E+i\delta)\le T(E)$ by
Lemma~\ref{lem:split}(i) and the upper semicontinuity of $T$. Subtracting,
$\mathbb E[\sum_{i>j}\log(1+2\varepsilon\rho_i)]\le(2LC+C_1)\varepsilon$ for $\varepsilon<\varepsilon_0$. This is the bound that the proof of
Proposition~\ref{prop:window}(ii) draws from its hypothesis, so $\dim V_0\le j$.
For $U$, the determinant term is again $2L\operatorname{Re}w$ and the top sums are the same:
the backward transfer at $\bar\lambda$ is, up to uniformly bounded invertible factors, the adjoint
of the forward transfer at $\lambda$ based at $T_{-x}\omega$. The computation is given explicitly
in the proof of Theorem~\ref{thm:strip} below and uses only the Lagrange identity and stationarity.
Thus $\dim U_0\le j$, and Proposition~\ref{prop:ipodd}(iv) gives $m_\omega=n-2j$.
\end{proof}

The hypothesis does not hold in the stronger form that each $\varepsilon\rho_i(E+i\varepsilon)$ is nondecreasing in $\varepsilon$ for every
window, which we expected at first. For the free operator $i\partial^5$, where everything is explicit ($N_-(\lambda)$ is spanned by the
exponentials $e^{\kappa x}$ with $\kappa^5=-i\lambda$ and $\operatorname{Re}\kappa>0$, and the Gram matrices over $(-\infty,0]$ and $[0,L]$ are
$1/(\kappa_a+\bar\kappa_b)$ and $(e^{(\kappa_a+\bar\kappa_b)L}-1)/(\kappa_a+\bar\kappa_b)$), the second eigenvalue decreases in $\varepsilon$ for
$E=1$, $L=3$ and $0.1<\varepsilon<0.4$, and for $L=6$ the sum of the logarithms of the two largest decreases at small $\varepsilon$; the decrease is
at most $0.76\,\varepsilon$ in all cases computed, as the hypothesis allows. For the free operator $r=k$, so these cases are outside the hypothesis.
In all cases computed, free or not, the largest eigenvalue and the product were nondecreasing. For $n=5$ ($k=2$) the hypothesis concerns only
$j=1$, that is, the largest eigenvalue $\varepsilon\rho_1$. Two cases of the monotonicity are proved. For the infinitesimal window, $\rho_1/L\to a$ at each fixed $\lambda$ by continuity
of the integrand. Thus in case (ii) of Lemma~\ref{lem:split}, part (iv) gives monotonicity of the limit
$\varepsilon a$, without implying it for any fixed $L>0$. For the product of all the $1+2\varepsilon\rho_i$, which is $\det\Gamma_V(L)/\det\Gamma_V(0)=\exp\bigl(2\varepsilon\int_0^La(y)\,dy\bigr)$
with $a(y)$ formed at $y$, Lemma~\ref{lem:split}(iv) at each $y$ applies (in the case $p_+=p_-+1$). For Schr\"odinger operators, where
$p_+=1$, the analogue is the statement that $|\psi(x)|^2/\int_{-\infty}^x|\psi|^2=\varepsilon/\operatorname{Im}(-m_x)$ is nondecreasing in
$\varepsilon$, which is the Herglotz property of the Weyl function $m_x$ of the left half line. What is missing is the statement for the $j$
largest $\rho_i$, up to $O(\varepsilon)$; for $n=5$, for the largest one: the source $2\varepsilon W^*e_1e_1^TW$ has rank one, and the window matrix $O=W^*\hat O(\lambda)W$, with
$\hat O(\lambda)=\int_0^L\Phi(y,\lambda)^*e_1e_1^T\Phi(y,\lambda)\,dy$, depends on $\lambda$ in the normalizations used here, while in
\cite[(6.6C)]{KS88} the source is $\operatorname{Im}E$ times the identity in the normalized basis.

\begin{status}
Proved above; added on 2026-12-17, after reading Sections 6 and 7 of \cite{KS88} (pages 422--426, from the scanned PDF). The script
\texttt{check\_weyl\_split.py}, in the folder \texttt{spectral/checks} (four minutes on seven cores), tests: (A) constant coefficients (closed form:
$V$ is spanned by the exponentials $e^{\zeta x}$ with $\operatorname{Re}\zeta>0$), $n=3$ (symbol $k^3-12k$, signature $(1,2)$, so (iii)),
$n=5$ ($a=5$, $b=4$, signature $(3,2)$, so (ii)) and $n=7$ (symbol $k(k^2-1)(k^2-4)(k^2-9)$, signature $(3,4)$, (iii)), at $E=-3$, $0.3$, $2.5$,
$20$ and $\varepsilon=0.4,0.2,\dots,0.0125$: the conservation of $B$ at real $\lambda$, the formula for $\Gamma$ to $4\cdot10^{-13}$, the
Cauchy--Riemann equations for $M$ (in $\lambda$, or in $\bar\lambda$ for (iii)) to $10^{-6}$ by finite differences, and that
$\Gamma(E+i\delta)/\delta-\Gamma(E+i\varepsilon)/\varepsilon$ has no negative eigenvalue; (B) $n=5$ with the weak quasi-periodic coefficients of the
test of Proposition~\ref{prop:ipodd} (no closed form), $E=2.5$ ($r=1$) and $E=0.3$ ($r=0$), $\varepsilon=0.2,\dots,0.025$, with $V$ and $N_+$ from
orbits of length $120/\varepsilon$ (converged to $5\cdot10^{-8}$): $B>0$ on $V$ and $B<0$ on $N_+$, the smallest singular value of the pair of
bases ($0.008$ and $0.006$; the angle of (i) is of the order of $\varepsilon$), monotonicity of $\Gamma_V/\varepsilon$ in the normalization of (ii),
and at $\lambda=2.5+0.1i$ and $0.3+0.1i$ the exponents on $V$ against the three largest of the whole cocycle over an orbit of length $1500$:
$(0.3935,0.0085,0.0033)$ against $(0.3960,0.0097,0.0033)$, the other two $-0.0157$, $-0.3933$, partial sums equal to $4\cdot10^{-3}$ (the finite
orbit); (C) for (iv), with the block chosen inside $\{v_0=0\}$: $e_1^TW$ constant in $\lambda$ and $\varepsilon a$ nondecreasing, for constant
coefficients ($n=5$, four energies) and for the quasi-periodic coefficients, weak at $E=2.5$, $0.3$ and strong ($a=b=0$ perturbed) at $E=0.5$, $3.0$
($\varepsilon a=0.4256,0.4111,0.4041,0.4007$ at $\varepsilon=0.2,\dots,0.025$ for weak, $E=2.5$); (D) the window eigenvalues of
Proposition~\ref{prop:kstransfer}: $\varepsilon\rho_i$ nondecreasing in $\varepsilon$ on each of six windows along one orbit, for these coefficients at
$E=2.5$ (weak; $L=1$ and $L=3$), $E=0.5$ and $E=3.0$ (strong, where $r=2$), $\varepsilon=0.2,\dots,0.025$; the largest $\varepsilon\rho_i$ tend to finite
limits ($0.60$ at $E=2.5$, $L=1$) and the others fall like $\varepsilon$. A scratch run with $25$ windows per case and the analogue for Schr\"odinger
operators (periodic, quasi-periodic and bump potentials, in gaps and bands) found no exception either; (E) the free operator, in closed form
with 40 digits (2026-12-17, later the same day): the decrease of the second eigenvalue for $n=5$, $E=1$, $L=3$ (relative $2\cdot10^{-3}$), so the
stronger form stated in the first version of this note is false; for $n=5$, $7$, $9$, $E=\pm0.2,\pm1,\pm3$, $L=0.5$, $3$, $6$ and
$10^{-5}\le\varepsilon\le0.5$, the largest eigenvalue and the product nondecreasing, and every partial sum $S_j$ with
$S_j(\delta)-S_j(\varepsilon)\le0.76\,\varepsilon$ for $\delta<\varepsilon$. A scratch run with windows of length $6$ and $12$ ($20$ windows each,
$\varepsilon=0.2,\dots,0.0125$) for the quasi-periodic coefficients: the largest eigenvalue nondecreasing in all six cases; at $E=2.5$ (weak, $r=1$)
all eigenvalues; for the strong coefficients at $E=3.0$ (where $r=2=k$) and $L=6$ the second eigenvalue and the sum of the two largest
decrease, as for the free operator. Proposition~\ref{prop:kstransfer} is
proved above, from its hypothesis; the hypothesis is not proved, and Theorem~\ref{thm:strip} makes it unnecessary. Not tested: the subharmonicity. The argument of \cite[Lemma~6.1(b)]{KS88} rests on
a reference ([14] there, p.~141) that was not read. Novelty not checked.
\end{status}
```

## 26 December 2026 · Paper VI, proof of Theorem 7.1: the tail of the current (replaced by interpolation)

The dynamical parts of the proofs of VI.6.1, VI.7.1 and VII.4.3 were merged into Lemma VI.5.2 (#176). The following estimate for
the continuum is no longer used. It gives the better rate R^{-1/2}.

```latex
$A-A_L=-2i(1-\xi_L'(X))\frac d{dx}+i\xi_L''(X)$, where $1-\xi_L'$ vanishes on $[-L,L]$ and is bounded by a constant $c_\chi$, and
$|\xi_L''|\le c_\chi/L$. Let $\eta$ and $\eta_L=\eta(X/L)$ be as in that proof, $f\in\mathcal H_{\rm ac}\cap D(H_\omega)$, $w_s=U_sf$, and
$Q(s)=\langle\eta_Lw_s,(H_\omega+M)\eta_Lw_s\rangle$. To differentiate, write $u_s=\eta_Lw_s$.
In $Q(s+h)-Q(s)$ put the difference $u_{s+h}-u_s$ in the first slot of one term and, by symmetry, in
the second slot of the other. This suffices since $u_s$ is differentiable in $L^2$ and continuous in the graph norm.
With $B=i[H_\omega,\eta_L]$, which is symmetric, $Q'(s)=2\operatorname{Re}\langle Bw_s,(H_\omega+M)\eta_Lw_s\rangle$;
since $\|Bw\|\le c(\|w'\|+\|w\|)/L$ and $\|(H_\omega+M)\eta_Lw_s\|\le\|(H_\omega+M)f\|+\|Bw_s\|$, $|Q'(s)|\le C\|(H_\omega+M+1)f\|^2/L$ for
$L\ge1$. Hence, as $1-\xi_L'$ is supported where $\eta_L=1$,
\[
 \|(A-A_L)w_s\|\le2c_\chi\bigl(Q(0)+C|s|\,\|(H_\omega+M+1)f\|^2/L\bigr)^{1/2}+C'\|f\|/L,
\]
and $Q(0)\to0$ as $L\to\infty$ because $\eta_Lf\to0$ in $H^1$. With $L=RT$ this gives
\[
 \limsup_{T\to\infty}\sup_{|s|\le T}\|(A-A_{RT})U_sf\|\le C''R^{-1/2}\|(H_\omega+M+1)f\|,
\]
the counterpart of the bound in the discrete proof.
```

## 26 December 2026 · Codex · VI.5.2, before the polarization correction

\emph{Varying operators.} Steps 2 to 4 use (a) only through \eqref{eq:expav}. They also apply when $H$, $f$ and the corresponding operators $A$, $A_L$ depend on $T$ along a sequence $T_j\to\infty$,
with $f_j\to f$, if \eqref{eq:expav} holds along the sequence with a fixed $\mathcal V$ on the right, the constants in (b) and (c) and the bound of $AU_sf_j$ do not depend on $j$, and
$\|\eta(X/L)f_j\|\to0$ as $L\to\infty$ uniformly in $j$. This is used in Section~\ref{sec:everyphase}.

## 26 December 2026 · Claude · removed from VII when 3.10 became the case W = 1 of 3.11

The direct proof of thm:ergodicsystems (reviewed by Codex, #178):

```latex
\begin{proof}
Write $T_j=\gamma_1+\dots+\gamma_j$, $T_0=0$, and $B(u,v)=v^*Ju$.

\emph{Real energy.} Here $\Phi^*J\Phi=J$, so $\Phi^{-1}=J^{-1}\Phi^*J$ and the exponents are symmetric. The solutions that decay
exponentially at $-\infty$ form the sum of the Oseledets spaces of positive exponents, of dimension $r$. The form $B$ is constant on
pairs of them, hence zero, so $r\le\min(p,q)$.

If $pq=0$, then $r=0$ and both radicals vanish by definiteness, so Theorem~\ref{thm:systemlimits} suffices. Assume $pq>0$.

\emph{Nonreal energy.} Let $\lambda=E+i\varepsilon$ with $\varepsilon>0$, and let $V$ and $N$ be the initial data of the solutions square integrable at $-\infty$
and at $+\infty$. By Theorem~\ref{thm:indexchannels}(ii) and its proof they have the dimensions $p$ and $q$, and $B$ is positive on $V$ and negative on $N$. Both move with the flow. Let the
columns of $W$ be a basis of $V$ with $W^*JW=1$, and put $M=W^*W$. Its eigenvalues do not depend on the basis, and $M\ge\|J\|^{-1}$.
Write $\Phi(x)W(\omega)=W(T_x\omega)C(x)$. Then $C^*C=W^*\Phi^*J\Phi W$, and $B(y,y)'=2\varepsilon|y|^2$ gives
\begin{equation}\label{eq:systemgrowth}
 (C^*C)'=2\varepsilon\,C^*M(T_x\omega)C,\qquad (\log\det C^*C)'=2\varepsilon\operatorname{tr}M(T_x\omega).
\end{equation}
Since $C^*C\le\|J\|\,\|\Phi W\|^2$, the integral of the second identity and Birkhoff's theorem give $\varepsilon\,\mathbb E\operatorname{tr}M\le p\gamma_1(\lambda)<\infty$.
Consequently $\log\operatorname{tr}M(T_m\omega)=o(m)$ along the integers, and $C$ has the same exponents as $\Phi$ on $V$. They are at least
$\varepsilon/\|J\|$ by \eqref{eq:systemgrowth}. In the same way, with $x\to-\infty$ in the integrability step, those of $\Phi$ on $N$ are at most $-\varepsilon/\|J\|$. So $N$ is the space of
solutions with negative exponent. Each space $\{v:\limsup\frac1x\log|\Phi(x)v|\le\mu\}$ with $\mu\ge0$ contains $N$, so it is the sum of $N$ and its intersection with $V$, and
the exponents on $V$ are $\gamma_1,\dots,\gamma_p$. By \eqref{eq:systemgrowth},
\[
 T_p(\lambda)=\varepsilon\,\mathbb E\operatorname{tr}M .
\]
The logarithm of the norm of $\wedge^jC$ applied to a decomposable vector grows at a rate at most $\varepsilon$ times the sum of the $j$ largest eigenvalues of
$M$. Taking $j=r$ and subtracting, with $r=r(E)$ and $s_\ell(M)$ the sum of the $\ell$ smallest eigenvalues,
\begin{equation}\label{eq:systemsmall}
 \varepsilon\,\mathbb E\,s_{p-r}(M)\le T_p(\lambda)-T_r(\lambda),\qquad
 \varepsilon\,\mathbb E\,s_{q-r}(M_N)\le T_p(\lambda)-T_{n-r}(\lambda).
\end{equation}
For the second bound take $W_N$ for $N$ with $W_N^*JW_N=-1$ and $M_N=W_N^*W_N$. Then $(C_N^*C_N)'=-2\varepsilon C_N^*M_NC_N$,
so the $q-r$ largest exponents on $N$, which are $\gamma_{p+1},\dots,\gamma_{n-r}$, have sum at most $-\varepsilon\,\mathbb E\,s_{q-r}(M_N)$.

\emph{Lower bound.} The functions $T_j$ are subharmonic on $\C$, as in the proof of Theorem~\ref{thm:strip}. The logarithms there have an integrable
bound because $\log\|\Phi(1,\lambda,\omega)\|\le\|J^{-1}\|\int_0^1(|R_\omega|+|\lambda|)dx$, and $T_j\ge\frac jnT_n=\frac jn\operatorname{Im}\lambda\operatorname{tr}J^{-1}$
bounds them below. At a real energy $E$ one has $T_r(E)=T_p(E)=T_{n-r}(E)$. By
Lemma~\ref{lem:sublip} the right sides of \eqref{eq:systemsmall} are therefore at most $C(E)\varepsilon$ for almost every $E$ and small
$\varepsilon$. Fatou's lemma for $\varepsilon=1/m$ shows that almost surely $s_{p-r}(M)$ stays bounded on a subsequence. So there are
subspaces of $V(E+i\varepsilon)$ of dimension $p-r$ on which $B(u,u)\ge c|u|^2$ with a fixed $c>0$. A limit of them is a subspace of the boundary value of $V$ on which $B$ is positive
definite, and it meets the radical $V_0$ only in zero. Hence $\dim V_0\le r$. Similarly the radical of the boundary value of $N$ has dimension at most $r$.
Since $N$ is the $J$-orthogonal complement of $U$, this radical is $U_0$. By Theorem~\ref{thm:systemlimits}
$N_{D_\omega}=n-\dim V_0-\dim U_0\ge n-2r$ almost everywhere.

\emph{Upper bound.} Let $P$ be the projection onto $V$ along $N$ and $\mathcal K=\frac12(PJ^{-1}+J^{-1}P^*-J^{-1})$, as in
Theorem~\ref{thm:systemlimits}. If $J^{-1}\xi=v+w$ with $v\in V$ and $w\in N$, then $\xi^*\mathcal K\xi=\frac12(B(v,v)-B(w,w))\ge0$. Moreover
$0\ge B(w,w)$ gives $B(v,v)\le\|J\|(2|v||v+w|+|v+w|^2)$, while $B(v,v)\ge|v|^2/\operatorname{tr}M$, so $\|P\|\le3\|J\|\operatorname{tr}M$ and
$\mathbb E\operatorname{tr}\mathcal K(\lambda)<\infty$ at each fixed $\lambda$ in the upper half-plane. As $\mathcal K$ is a nonnegative harmonic function of $\lambda$ there, Poisson's formula gives
$\mathbb E\int_I\operatorname{tr}\mathcal K(E+i0)\,dE<\infty$ on every bounded interval $I$. The value of $\mathcal K$ for the translate $T_x\omega$ is
$\Phi(x,E,\omega)\mathcal K\Phi(x,E,\omega)^*$. By stationarity and Tonelli's theorem, almost surely and for almost every $E$,
\[
 \int_\R\frac{|\Phi(x,E,\omega)\mathcal K(E+i0)^{1/2}|^2}{1+x^2}\,dx<\infty .
\]
A solution with a positive exponent at either end violates this. So the range of $\mathcal K$ lies in the space of dimension $n-2r$ where the
exponents at both ends are zero, and $N_{D_\omega}=\operatorname{rank}\mathcal K\le n-2r$. The two bounds give the multiplicity and, with
$\dim V_0,\dim U_0\le r$, the dimensions of the radicals.
\end{proof}
```

The former upper bound in thm:weightedwindows, by Poisson’s formula on a recurrent event:

```latex
\emph{Upper bound.} For some fixed $m$ and $c>0$ the event $A=\{G_{[-m,0]}(i)\ge cI_n\}$ has positive probability.
On $A$, $B(v,v)\ge2c|v|^2$ on $V(i)$, so the projection estimate of Theorem~\ref{thm:ergodicsystems} bounds $\mathcal K(i)$ uniformly there (for $p=0$ the projection is zero).
The Poisson bound and stationarity now give, almost surely for almost every $E$,
\[
 \int_\R\mathbf1_A(T_x\omega)\frac{\operatorname{tr}(\Phi(x,E)\mathcal K(E+i0)\Phi(x,E)^*)}{1+x^2}\,dx<\infty .
\]
Indeed translation conjugates the boundary density as before, and its trace integrated over any bounded energy interval has finite expectation on $A$.
The times in $A$ have positive density at both ends, excluding exponential growth in either direction on the range of $\mathcal K$. Hence its rank is at most $n-2r$, giving equality and both radical dimensions.
```

## 26 December 2026 · Codex · VII.3.11 before the density extension

The jets become $y=Sw_u$ with $J=\mathbf B_0$ and the weight $W=S^{-*}e_1e_1^*S^{-1}$ of rank one, because $\mathbf Be_n=e_1$. Every interval observes, since $Wy=0$
means $u=0$. This gives the multiplicity in Theorem~\ref{thm:strip} again, without the uniform estimates. The slopes and the density formula there are not
covered. Second, $-u''+Qu$ with an ergodic Hermitian $l\times l$ matrix $Q$, $\mathbb E\|Q\|<\infty$, has $y=(u,-u')$, $p=q=l$ and
$W=\operatorname{diag}(1,0)$.

## 26 December 2026 · Claude · removed from VII, Section 3, when 3.8 was derived from 3.11 and 3.12

text after 3.2:

```latex
$n\ge5$, the equality $m_\omega=n-2r$ is proved only at the end of this section
(Theorem~\ref{thm:strip}). Kotani and Simon prove the
counterpart for the strip by inequalities for the eigenvalues of $\operatorname{Im}M_\pm$ \cite[Theorems~6.5 and~6.6]{KS88}, obtained through
exterior powers from the equation $Y'=-\operatorname{Im}E-XY-YX$ for $Y=\operatorname{Im}M_+$ \cite[(6.6C)]{KS88}, whose term
$\operatorname{Im}E$ has full rank; here $\Gamma_V'$ has rank one, and the argument does not carry over as it stands. Proposition~\ref{prop:window}
below replaces the rank-one source by an integral over a window and reduces the question to the size of the central exponents near the real axis.
```

sentence before 3.4:

```latex
over, and it reduces the multiplicity formula to a statement about the exponents near the real axis. For
```

statement of 3.4:

```latex
\begin{proposition}\label{prop:window}
\begin{enumerate}
\item[(i)] For $\ell=0,\dots,p_+$,
\[
2L\,(\kappa_{\ell+1}+\dots+\kappa_{p_+})\ \ge\ \mathbb E\Bigl[\,\sum_{i>\ell}\log(1+2\varepsilon\rho_i)\Bigr],
\]
with equality for $\ell=0$, where both sides are $2L\operatorname{Re}w(\lambda)$. The same holds for $U$, with $\kappa^U$ and the window $[-L,0]$.
\item[(ii)] Let $E$ be real, $j=r(E)$, and suppose that along a sequence $\varepsilon_m\downarrow0$ the sums
$\kappa_{j+1}+\dots+\kappa_{p_+}$ and $\kappa^U_{j+1}+\dots+\kappa^U_{p_+}$ at $E+i\varepsilon_m$ are at most $C\varepsilon_m$. Then for
$P$-almost every $\omega$ at which the limits $V(E+i0)$, $U(E+i0)$ of Theorem~\ref{thm:acodd}(i) exist, $\dim V_0\le j$ and $\dim U_0\le j$. So if
the condition holds at almost every $E$ with $1\le r(E)\le k-1$, then $m_\omega=n-2r$ almost everywhere, for $P$-almost every $\omega$.
\end{enumerate}
\end{proposition}
```

3.4(ii), proof:

```latex
(ii) By (i) with $\ell=j$ and $\log(1+t)\ge t/(1+t)$, the functions $F_m=\sum_{i>j}\rho_i/(1+2\varepsilon_m\rho_i)$ at $E+i\varepsilon_m$ satisfy
$\mathbb E[F_m]\le LC$, so by Fatou's lemma $\liminf_mF_m(\omega)<\infty$ for almost every $\omega$. Fix such an $\omega$ at which the limits exist,
and suppose that $\dim V_0\ge j+1$. Choose bases $W_m$ of $V(E+i\varepsilon_m)$ that converge to an orthonormal basis $W_\infty$ of $V(E+i0)$.
Then $\Gamma_V\to W_\infty^*\mathbf BW_\infty$, which has a kernel of dimension at least $j+1$, so at least $j+1$ eigenvalues of $\Gamma_V$ tend
to zero; and $O\to\int_0^LW_\infty^*\Phi(y,E)^*e_1e_1^T\Phi(y,E)W_\infty\,dy$, which is positive definite, because a solution that vanishes on
$[0,L]$ is zero. So $O\ge o>0$ for large $m$, $\Gamma_V^{-1/2}O\,\Gamma_V^{-1/2}\ge o\,\Gamma_V^{-1}$, and $\rho_{j+1}\to\infty$ by the min-max principle.
Then $F_m\ge\rho_{j+1}/(1+2\varepsilon_m\rho_{j+1})\ge\frac13\min(\rho_{j+1},\varepsilon_m^{-1})\to\infty$, a contradiction. So $\dim V_0\le j$,
and in the same way $\dim U_0\le j$. These bounds hold at the fixed energy on the stated event.
If the hypothesis holds almost everywhere in the intermediate cases, Fubini's theorem and Proposition~\ref{prop:ipodd}(iv)
give $m_\omega=n-2r$ there almost everywhere. The endpoints are Theorem~\ref{thm:kotaniodd}(iii).
```

text after 3.4:

```latex
For $j=0$ the condition is $\operatorname{Re}w(E+i\varepsilon)=O(\varepsilon)$, which the proof of Theorem~\ref{thm:kotaniodd}(ii) derives from
$\partial_\varepsilon\operatorname{Re}w=\operatorname{Im}\mathbb E[G]$: $\operatorname{Re}w$ is harmonic, and its derivative is the imaginary part of a Herglotz
function. For $1\le j\le k-1$ the sum $\kappa_{j+1}+\dots+\kappa_{p_+}=\operatorname{Re}w-(\kappa_1+\dots+\kappa_j)$ is the difference of a harmonic and a
subharmonic function, and no such identity is available. Kotani and Simon avoid the question on the strip \cite[Theorem~6.6]{KS88} with the
monotonicity of $\operatorname{Im}M_\pm(E+i\varepsilon)/\varepsilon$ in $\varepsilon$, a property of the Weyl matrices of the two half-line problems,
which are Herglotz functions. Here the minimal operator on a half line has the deficiency indices $p_+$ and $p_-$, which differ, so it has no
self-adjoint extension in the same half-line space and there are no half-line Weyl functions of this kind. Theorem~\ref{thm:strip} below supplies the rate without such a replacement.
```

status note of 3.4:

```latex
\begin{status}
Proved above; added on 2026-12-17, after a proposal in an outside review (the integrated Gramian over a window). The script
\texttt{check\_window\_odd.py}, in the folder \texttt{spectral/checks} (30~s on seven cores), tests for $n=5$ with the quasi-periodic coefficients of
the test of Proposition~\ref{prop:ipodd} (no closed form): (A) at $\lambda=2.5+0.25i$ ($r(2.5)=1$), over $400$ windows of length one, the identity
$\Gamma(x+L)=\Gamma(x)+2\varepsilon O$ to $8\cdot10^{-6}$ (quadrature), $\kappa=(0.3975,0.0212,0.0073)$, and (i): $0.8519$ against $0.8561$ for
$\ell=0$ (equality up to the boundary terms of the orbit), $0.0570\ge0.0194$ for $\ell=1$, $0.0147\ge0.0006$ for $\ell=2$. (B) The condition of
(ii) at energies with $r=1$, through $\kappa_2+\kappa_3=\gamma_2+\gamma_3$ at $E+i\varepsilon$ ($V$ is the sum of the three fastest Oseledets
spaces there; $\gamma_3>0>\gamma_4$ is checked), computed by QR steps over $[2000,4000]$ on one orbit, with the bias of the exponents that vanish at
$\varepsilon=0$ (about $4\cdot10^{-4}$) subtracted: $(\gamma_2+\gamma_3)/\varepsilon=0.112$, $0.112$, $0.111$, $0.108$, $0.100$ for
$\varepsilon=0.08,\dots,0.005$ at $E=2.5$ (weak coefficients), and $0.223$, $0.225$, $0.228$ for $\varepsilon=0.04$, $0.02$, $0.01$ at $E=0.5$ (strong
coefficients), where a law $c\sqrt\varepsilon$ would change the ratio by factors $4$ and $2$. So the condition of (ii) holds in these examples, as
far as numbers can show; with the test of Proposition~\ref{prop:ipodd}, which found rank $n-2r$ at these energies, this is consistent. Not tested:
the exponents $\kappa^U$ (their equality with the $\kappa_i$ is proved in Theorem~\ref{thm:strip}). That the half-line problem has no self-adjoint extension in the same space is the count of Lemma~\ref{lem:odd}(iii); whether some other monotone
quantity (for instance the full-line matrix of the Green's function at a point, whose imaginary part divided by $\varepsilon$ is monotone) can replace
\cite[Theorem~6.6]{KS88} was not settled. Two attempts to supply the rate (2026-12-17) stopped at the following points. (1) The function
$t=\operatorname{Re}w-(\kappa_1+\dots+\kappa_j)$ is nonnegative on the upper half plane, and superharmonic there if $\kappa_1+\dots+\kappa_j$ is the
sum of the $j$ largest exponents of the full cocycle, which is subharmonic by the argument of Craig and Simon \cite[Theorems~1.3 and~1.4]{CS83}
(that $V$ carries the $p_+$ largest exponents is Lemma~\ref{lem:split}). Its boundary value is zero at almost every $E$ with $r(E)=j$
by the vertical continuity of $T_{p_+}$ proved below. But a boundary value zero does
not give a rate: the Poisson integral $t$ of a measure $\nu$ satisfies $t(E+i\varepsilon)/\varepsilon\to\frac1\pi\int d\nu(s)/(s-E)^2$, by
monotone convergence, which can be infinite. (2) The matrix $\mathcal K(E+i\varepsilon)/\varepsilon$ is monotone, but its rank at
$\varepsilon=0$ is the multiplicity itself, and no inequality was found that links it to $\kappa_{j+1}+\dots+\kappa_{p_+}$. Novelty not checked.
```

direct proof of 3.8:

```latex
\begin{proof}
Set $T_0=0$. For $\lambda\in\C$ and $1\le j\le n$ let $T_j(\lambda)=\lim_{x\to\infty}\frac1x\mathbb E\log\|\wedge^j\Phi(x,\lambda,\cdot)\|$, which exists by Kingman's theorem
and is the almost sure limit. For fixed length the log norm of the exterior power is subharmonic
by analyticity. Uniform local bounds on the transfer and its inverse permit expectation.
At lengths $2^m$ the normalized expectations decrease by submultiplicativity and stationarity,
and are locally bounded below. Thus each $T_j$ is subharmonic on the whole plane, including the
real axis, as in Proposition~III.\ref{III-prop:thouless}(i) and \cite[Lemma~6.1]{KS88}.
For $\operatorname{Im}\lambda>0$ and $j\le p_+$,
$T_j(\lambda)=\kappa_1(\lambda)+\dots+\kappa_j(\lambda)$ by Lemma~\ref{lem:split}, and $T_{p_+}=\operatorname{Re}w$.

\emph{The central exponents.} By Lemma~\ref{lem:sublip}, applied to the finitely many $T_j$ on
intervals exhausting $\R$, all the derivatives $D_\pm T_j$ exist and are finite almost everywhere.
Taking successive differences gives the assertion for $\gamma_i$. At such an $E$,
$T_{p_+}(E)=T_r(E)$ since $r\le p_+\le n-r$. Therefore
\[
 \kappa_{r+1}+\cdots+\kappa_{p_+}
 =T_{p_+}(E+i\varepsilon)-T_r(E+i\varepsilon)=O_E(\varepsilon).
\]

\emph{The exponents on $U$.} For $u\in N_+(\bar\lambda)$, $B(u,u)(x)=2\varepsilon\int_x^\infty|u|^2\ge c|w_u(x)|^2$ increases as $x$ decreases, and
for $u\in N_-(\bar\lambda)$, $B(u,u)(x)=-2\varepsilon\int_{-\infty}^x|u|^2\le-c|w_u(x)|^2$ (proof of Theorem~\ref{thm:kotaniodd}). As in the proof of
Lemma~\ref{lem:split}, the jets split into these two spaces at a uniform angle, the exponents of $\Phi(x,\bar\lambda)$ as $x\to-\infty$ are $\ge0$ on
$U$ and $\le0$ on the jets of $N_-(\bar\lambda)$, and $\kappa^U_1+\dots+\kappa^U_\ell=\lim_{x\to\infty}\frac1x\log\|\wedge^\ell\Phi(-x,\bar\lambda,\omega)\|$
for $\ell\le p_+$. Since $B(u,v)$ is constant for $u$ at $\lambda$ and $v$ at $\bar\lambda$, $\Phi(x,\bar\lambda,\omega)^*\mathbf B(x)\Phi(x,\lambda,\omega)=\mathbf B(0)$,
so $\Phi(x,\bar\lambda,\omega)^{-1}=\mathbf B(0)^{-1}\Phi(x,\lambda,\omega)^*\mathbf B(x)$. With $\Phi(-x,\bar\lambda,\omega)=\Phi(x,\bar\lambda,T_{-x}\omega)^{-1}$
and the uniform bounds on $\mathbf B$ and $\mathbf B^{-1}$,
$\bigl|\log\|\wedge^\ell\Phi(-x,\bar\lambda,\omega)\|-\log\|\wedge^\ell\Phi(x,\lambda,T_{-x}\omega)\|\bigr|$ is bounded uniformly in $x$; taking
expectations and using the invariance of $P$ gives $\kappa^U_1+\dots+\kappa^U_\ell=T_\ell(\lambda)$. So the same bound holds for
$\kappa^U_{r+1}+\dots+\kappa^U_{p_+}$.

\emph{Multiplicity.} Use the fixed sequence $\varepsilon_m=1/m$, discarding finitely many terms at each $E$.
By Theorem~\ref{thm:acodd}(i) and Fubini's theorem, for almost every $E$ the two boundary spaces exist almost surely.
At each such energy where the bounds hold, Proposition~\ref{prop:window}(ii) gives the dimension bounds almost surely.
Applying Fubini again to the measurable boundary ranks gives, for almost every $\omega$ and almost every $E$, $\dim V_0\le r$ and
$\dim U_0\le r$, and $m_\omega=n-\dim V_0-\dim U_0\ge n-2r$ almost everywhere. Proposition~\ref{prop:ipodd}(iv) gives the reverse inequality. Since
$n$ is odd, $n-2r$ is odd.

\emph{Strict slopes and the density.} The local estimate on $[x,x+1]$ bounds the squared jet
at either endpoint by $C\int_x^{x+1}|u|^2$, uniformly for $\lambda=E+i\varepsilon$ in a compact set.
On $V$ write $b(x)=B(u,u)(x)>0$. Since $b(x+1)-b(x)=2\varepsilon\int_x^{x+1}|u|^2$,
\[
 b(x+1)\ge(1+c\varepsilon)b(x)
\]
with $c>0$ independent of the path and height. On $N_+$ one has instead
$-b(x)\ge(1+c\varepsilon)(-b(x+1))$. Iterating at fixed positive height, where the two
definite forms are uniformly comparable to squared jet norms by Lemma~\ref{lem:split},
gives $\gamma_{p_+}\ge\tfrac12\log(1+c\varepsilon)$ and
$\gamma_{p_++1}\le-\tfrac12\log(1+c\varepsilon)$. This gives the stated signs at every zero
exponent where the derivatives exist.

The conserved pairing at conjugate energies and $\det\Phi=1$ give
$T_j(\bar\lambda)=T_{n-j}(\lambda)$, since the top $j$ singular values of the inverse
have product equal to the product of the top $n-j$ singular values of the transfer.
Consequently $D_+T_r+D_+T_{n-r}=\sigma_r$. Also, by Theorem~\ref{thm:kotaniodd}(i),
$\partial_\varepsilon T_{p_+}(E+i\varepsilon)=\operatorname{Im}\mathbb E G_{H_\cdot}(0,0,E+i\varepsilon)$.
This tends almost everywhere to $\pi\,d\nu_{\rm ac}/dE$. Since $T_{p_+}$ is vertically continuous
there by Lemma~\ref{lem:sublip}, integration gives the same value for $D_+T_{p_+}$.
Finally, the sum of the absolute slopes in \eqref{eq:normalsum} equals
$2D_+T_{p_+}-D_+T_r-D_+T_{n-r}$ by the signs just proved.
\end{proof}
```

shorter boundary step of 3.8:

```latex
\emph{A shorter proof of the boundary step for multiplicity alone.}
On any compact real interval $I$ the Riesz decomposition gives
$\int_I|T_j(E+i\varepsilon)-T_j(E)|\,dE\le C_I\varepsilon$ for $0<\varepsilon<1$.
Indeed the harmonic part has bounded gradient on the rectangle and, for a point mass at $x+i\eta$,
with $t=E-x$, $a=|\eta-\varepsilon|$, $b=|\eta|$,
\[
 \int_\R \left|\tfrac12\log\frac{t^2+a^2}{t^2+b^2}\right|dt
 =\int_{\min(a,b)}^{\max(a,b)}\int_\R\frac{u}{t^2+u^2}\,dt\,du
 =\pi|a-b|\le\pi\varepsilon .
\]
Apply Fatou to $m\sum_{j=0}^{p_+}|T_j(E+i/m)-T_j(E)|$. For almost every $E$ a common
subsequence gives the central bound on $V$ and $U$. Proposition~\ref{prop:window}(ii)
applies at fixed energy before Fubini on the boundary ranks.
```

## 26 December 2026 · Codex · IV.5.1 before the angular and mixed estimates

Moreover, with $\Lambda=\|q_1\|_1+\|p\|_1^{1/2}$, every eigenvalue satisfies $|E|^{1/3}\le1.21\,\Lambda$, and
\begin{equation}\label{eq:invariantcost}
 \sum_{E\in S}\sqrt{|E|}\le 65000\,\Lambda^{3/2}.
\end{equation}
\end{theorem}

The bound \eqref{eq:invariantcost} has the form of a Lieb--Thirring inequality, for eigenvalues inside the absolutely continuous spectrum. Both sides scale in the same way under
$q_1\mapsto s^2q_1(s\,\cdot)$, $p\mapsto s^3p(s\,\cdot)$, $E\mapsto s^3E$, and no other norm of the coefficients enters. The exponent $1/2$ of $|E|$ is the smallest possible,
since every set with a finite sum occurs. Larger exponents follow from the two bounds together. The constant is far from optimal.

For instance the energies $j^{-3}$, $j=1,2,\ldots$, can be prescribed even though their cube roots are not summable.
The proof uses the same length $|E|^{-1/2}$ twice, first to detect oscillation of an eigenfunction, then to construct a potential of height $|E|$ over most of that length.

\begin{proof}
\emph{Simplicity.} At any real energy, including zero, the jets of eigenfunctions tend to zero at infinity since the eigenfunctions belong to $H^3(\R)$. Thus the conserved form $B_0$ of \eqref{eq:canonical} vanishes on every pair of such jets. A totally isotropic subspace for a form of signature $(1,2)$ has dimension at most one, and evaluation of the jet is injective by uniqueness.

\emph{Necessity.} The dilation above multiplies $\Lambda$ by $s$, so we may assume $\Lambda=1$. Let $E\ne0$ be an eigenvalue and $\kappa=|E|^{1/3}$. In \eqref{eq:volterra} the matrix $\mathsf V$ is $\sqrt3$ times
a unitary matrix, so the kernel has norm at most $|q_1|/(2\kappa)+|p|/\kappa^2$. With $m$ the integral of this bound, $|D(E)-1|\le e^m-1$, and $D(E)=0$ requires $m\ge\log2$. As
a function of $\|q_1\|_1\in[0,1]$, $m$ is convex, so $\max(1/(2\kappa),1/\kappa^2)\ge\log2$ and $\kappa\le1.2012$. This is the first bound, and $|E|\le1.74$. We prove the deliberately nonoptimal bound
\begin{equation}\label{eq:costbound}
 \sum_j\sqrt{|E_j|}\le65000\int W,\qquad W=|q_1|+|p|,
\end{equation}
in this normalization. It gives \eqref{eq:invariantcost}, since $\int W=x+(1-x)^2\le1$ with $x=\|q_1\|_1\in[0,1]$. Use an arbitrary finite orthonormal family of eigenfunctions $u_j$ at nonzero eigenvalues. They and their jets decay exponentially at both ends by Proposition~\ref{prop:decay}. Write $\rho=\sum|u_j|^2$, $\tau=\sum|u_{j,x}|^2$. The conserved flux of each state is zero, so
\begin{equation}\label{eq:densityflux}
                          3\tau=\rho''+q_1\rho.
\end{equation}
No positivity hypothesis on $q_1$ enters.

\emph{The length.} Exclude the free case. Choose $l(x)>0$ by
\[
                l(x)\int_{x-l(x)}^{x+l(x)}W=1.
\]
Existence and uniqueness follow by continuity and strict increase once the integral is positive. Interval inclusion gives $|l(x)-l(y)|\le|x-y|$. It is bounded below by $1/\|W\|_1$ and grows at most linearly. We need
\begin{equation}\label{eq:coverlength}
                       \int l^{-2}\le8\int W.
\end{equation}
On a compact set of centers choose a smallest radius, remove centers whose open intervals intersect that selected interval, and repeat. The remaining centers are compact, and disjointness and the lower bound on radii give finite termination. A center removed by $(x_i,l_i)$ has $l(x)\ge l_i$ and $|x-x_i|\le2l(x)$. Thus its group's contribution is at most the integral on the line of $\min(l_i^{-2},4/|x-x_i|^2)$, namely $8/l_i$. Sum over the disjoint intervals and exhaust the line.

\emph{Spatial averages.} Partition the line by stepping right and left from zero, taking steps of length $t=l(x)/8$ from the current endpoint $x$. On every resulting interval $I$,
\[
      7t\le l\le9t,\qquad \int_I W\le1/(8t).
\]
Put $A=\int l\tau$, $B=\int\rho/l$, finite for our finite family. For any $u$,
$\sup_I|u|^2\le(2/t)\int_I |u|^2+2t\int_I|u_x|^2$ by averaging and Cauchy--Schwarz. Thus
\[
 \int l|q_1|\rho\le(81/4)B+(9/28)A .
\]
Integrating \eqref{eq:densityflux} against $l$ costs at most $A+B$ from $-\int l'\rho'$ since $|\rho'|\le2\sqrt{\rho\tau}$. Consequently $A\le13B$.

On each interval Bessel's inequality for its normalized indicator bounds the summed constant modes by one. The squared deviations from the means sum to at most $t^2\int_I\tau$ by the fundamental theorem of calculus. Using $A\le13B$ and \eqref{eq:coverlength} gives
\begin{equation}\label{eq:weightedmass}
 B\le\sum_I\frac1{7t}+\frac{A}{49}
 \le\frac{81}7\int l^{-2}+\frac{A}{49},
 \qquad B\le126\int W .
\end{equation}

\emph{Energy versus local oscillation.} Fix one eigenfunction $u$ and set $r=\sqrt{|E|}\le1.32$. If $t<4/r$, then $r\le36/l$ on $I$. Otherwise split $I$ into equal pieces of length $4/r\le h<8/r$ by taking $\lfloor tr/4\rfloor$ pieces. On every piece $J$,
\begin{equation}\label{eq:oscillate}
                       h\|u_x\|_{2,J}>\tfrac14\|u\|_{2,J}.
\end{equation}
Indeed set $M=\|u\|_{2,J}>0$. If \eqref{eq:oscillate} fails, oscillation is at most $M/(4\sqrt h)$. Choose a phase at a point of maximum modulus. Then $\operatorname{Re}u\ge3M/(4\sqrt h)$ throughout and $|u|\le\mu=5M/(4\sqrt h)$ by comparison with a point below the root mean square.

We first bound $\sigma=\sup_J|u_x|$ without using the height of $q_1$. Note that $h\ge3$ and $\int_JW\le1/(8h)$. Put $Z=u_{xx}+q_1u/2$, so $Z_x=-i(E+p)u-q_1u_x/2$ by \eqref{eq:canonical}. Take an interval $J'\subset J$ of length $2$ containing
a point where $|u_x|=\sigma$. Testing $Z$ with $\varphi=\sin^2(\pi(x-\inf J')/2)$, which has integral one on $J'$ and $\int|\varphi''|=2\pi$, and adding the variation of $Z$ gives
\[
 \sup_{J'}|Z|\le\Bigl(2\pi+\frac1{16h}+2|E|+\frac1{8h}\Bigr)\mu+\frac{\sigma}{16h} .
\]
The mean of $u_x$ on $J'$ has modulus at most $\mu$, and $\sigma\le\mu+\int_{J'}|u_{xx}|\le\mu+2\sup_{J'}|Z|+\mu/(16h)$. Hence $\sigma\le22\mu$.

Test the equation with $b=\sin^2(\pi(x-\inf J)/h)$ on $J$. Both $b,b'$ vanish at the ends, and the weak expression on the right is
\[
 E\int_J bu=i\int_J b''u_x+\tfrac i2\int_J q_1(bu_x-b'u)-\int_J pbu .
\]
The right side has modulus at most $\bigl(\frac{\pi^2}{2h}+\frac{5\sigma}{64\mu}+\frac{5\pi}{64h}+\frac5{32}\bigr)Mh^{-3/2}<4Mh^{-3/2}$. The left side is at least $3|E|M\sqrt h/8\ge6Mh^{-3/2}$, since $|E|h^2\ge16$. This is a contradiction.

Summing \eqref{eq:oscillate} on long intervals gives $r\int_I |u|^2\le256t\int_I|u_x|^2\le37\int_I l|u_x|^2$. Short and long intervals can differ between states. Their bounds sum to $36B+\frac{256}7A\le65000\int W$. This proves \eqref{eq:costbound}. The use of orthogonality in \eqref{eq:weightedmass} is what allows summation over all the energies.


## 26 December 2026 · Codex · VII.3.8 before expanding the measure identification

Moreover $\tau=0$ there, and the measure $\nu$ there is
the present one, since the diagonal density is stationary. This gives the signs and \eqref{eq:normalsum}.
The reason for the multiplicity is a comparison of two rates. At a real energy $E$ the exponents between $\gamma_r$ and $\gamma_{n+1-r}$ vanish. The partial sums can leave the axis
at most linearly by Lemma~\ref{lem:sublip}, so at $E+i\varepsilon$ these exponents are $O(\varepsilon)$. On $V$ the flux $B(u,u)$ grows by $2\varepsilon$ times the observed mass. A growth rate
$O(\varepsilon)$ therefore leaves $p_+-r$ directions in which the flux stays comparable with the jet, and these survive as $\varepsilon\downarrow0$. So at most $r$ directions of $V$ become isotropic, and
the same holds for $U$.



## 26 December 2026 · Earlier necessity notes for IV.5.1

By a fixed dilation we may assume $\|q\|_\infty\le1$ and all eigenvalues satisfy $|E|\le1$. Indeed replacing the coefficients by $s^2q(sx),s^3p(sx)$ multiplies energies by $s^3$, and Part I gives a high-energy cutoff. We prove the deliberately nonoptimal bound
\[
 \sum_j\sqrt{|E_j|}\le70000\int W,\qquad W=|q|+|p|,                   \tag{1}
\]
in this normalization. Use an arbitrary finite orthonormal family of eigenfunctions $u_j$ at nonzero eigenvalues. They and their jets decay exponentially at both ends by IV, `prop:decay`. Write $\rho=\sum|u_j|^2$, $\tau=\sum|u'_j|^2$. The conserved flux of each state is zero, so
\[
                          3\tau=\rho''+q\rho.                         \tag{2}
\]
No positivity hypothesis on $q$ enters.

**The length.** Exclude the free case. Choose $l(x)>0$ by
\[
                l(x)\int_{x-l(x)}^{x+l(x)}W=1.
\]
Existence and uniqueness follow by continuity and strict increase once the integral is positive. Interval inclusion gives $|l(x)-l(y)|\le|x-y|$. It is bounded below by $1/\|W\|_1$ and grows at most linearly. We need
\[
                       \int l^{-2}\le8\int W.                        \tag{3}
\]
On a compact set of centers choose a smallest radius, remove centers whose open intervals intersect that selected interval, and repeat. The remaining centers are compact, and disjointness and the lower bound on radii give finite termination. A center removed by $(x_i,l_i)$ has $l(x)\ge l_i$ and $|x-x_i|\le2l(x)$. Thus its group's contribution is at most the integral on the line of $\min(l_i^{-2},4/|x-x_i|^2)$, namely $8/l_i$. Sum over the disjoint intervals and exhaust the line.

**Spatial averages.** Partition the line by stepping right and left from zero, taking steps of length $t=l(x)/8$ from the current endpoint $x$. On every resulting interval $I$,
\[
      7t\le l\le9t,\qquad \int_I W\le1/(8t).
\]
Put $A=\int l\tau$, $B=\int\rho/l$, finite for our finite family. For any $u$,
$\sup_I|u|^2\le(2/t)\int_I |u|^2+2t\int_I|u'|^2$ by averaging and Cauchy–Schwarz. Thus
\[
 \int l|q|\rho\le(81/4)B+(9/28)A .
\]
Integrating (2) against $l$ costs at most $A+B$ from $-\int l'\rho'$ since $|\rho'|\le2\sqrt{\rho\tau}$. Consequently $A\le13B$.

On each interval Bessel's inequality for its normalized indicator bounds the summed constant modes by one. The squared deviations from the means sum to at most $t^2\int_I\tau$ by the fundamental theorem of calculus. Hence
\[
 B\le\sum_I\frac1{7t}+\frac{A}{49}
 \le\frac{81}7\int l^{-2}+\frac{A}{49},
 \qquad B\le126\int W .                                                \tag{4}
\]

**Energy versus local oscillation.** Fix one eigenfunction $u$ and set $r=\sqrt{|E|}$. If $t<8/r$, then $r\le72/l$ on $I$. Otherwise split $I$ into equal pieces of length $8/r\le h<16/r$ by taking $\lfloor tr/8\rfloor$ pieces. On every piece $J$,
\[
                       h\|u'\|_{2,J}>\tfrac14\|u\|_{2,J}.              \tag{5}
\]
Indeed set $M=\|u\|_{2,J}>0$. If (5) fails, oscillation is at most $M/(4\sqrt h)$. Choose a phase at a point of maximum modulus. Then $\operatorname{Re}u\ge3M/(4\sqrt h)$ throughout and $|u|\le5M/(4\sqrt h)$ by comparison with a point below the root mean square. Test the equation with $b=\sin^2(\pi(x-\inf J)/h)$ on $J$. Both $b,b'$ vanish at the ends, and the weak expression on the right is
\[
 E\int_J bu=i\int_J b''u'+\tfrac i2\int_J q(bu'-b'u)-\int_J pbu .
\]
Here $\|q\|_{2,J}\le(8h)^{-1/2}$ and $\int_J W\le1/(8h)$. Since $h\ge1$, the right side has modulus at most
$(2\pi^2/4+1/8+5\pi/8+5/4)M h^{-3/2}$, using deliberately enlarged constants. The left side is at least $3|E|M\sqrt h/8$. This would imply $|E|h^2<64$, a contradiction.

Summing (5) on long intervals gives $r\int_I |u|^2\le256t\int_I|u'|^2\le37\int_I l|u'|^2$. Short and long intervals can differ between states. Their bounds sum to $72B+37A\le70000\int W$. This proves (1). The use of orthogonality in (4) is what allows summation over all the energies.

## 26 December 2026 · Part IV, passage after Theorem 5.2 (written by Codex under #184)

Replaced by a shorter remark, since p = 0 is possible and no positive constant exists. The passage was:

```tex
\emph{Why the limit matters.} The inequality $16|E|\le\|q_1\|_1\|p\|_1$ fails for individual eigenvalues without the limiting hypotheses. For $a=\sqrt3/2$, $b>0$ and $w=\operatorname{sech}^2(bx)$ take
\[
 u=w^{a/(2b)}e^{-ix/2},\qquad q_1=(3/4+2ab)w,\qquad p=-(3/4+ab/2)w .
\]
Substitution of $u'/u=-a\tanh(bx)-i/2$ gives $Hu=u$. The product of the norms is $(4a+3/(2b))(a+3/(2b))\to3$ as $b\to\infty$. Dilation can make the energy arbitrarily small, but the first norm divided by $\sqrt{|E|}$ then diverges.

\begin{status}
Codex, 26 December 2026. The script \texttt{check\_mixed\_cost.py} substitutes the logarithmic derivative exactly and checks the product limit. No claim of optimality.
\end{status}
```


## 26 December 2026 · IV.5.4 separation proof replaced by positive minors

```tex
\emph{Infinite $S$.} Let $\pm\kappa_n^3$ enumerate $S$ and insert the pairs one at a time. Let $\psi_{n-1}$ and $D_{n-1}$ be the wave and the product after $n-1$ insertions and $q^{(n-1)}$ the coefficient. Put $k=k_{\kappa_n^3}$ and $F=(\psi_{n-1}(\cdot,k),\overline{\psi_{n-1}(\cdot,k)})^T$. By the block elimination in the proof of Proposition~V.\ref{V-prop:nsolitons}
\[
 q^{(n)}=q^{(n-1)}+3(\log\det\Sigma)_{xx},\qquad \Sigma=\alpha+\int_x^\infty FF^*\,dy,\qquad\alpha=1/c_{\pm\kappa_n^3} .
\]
As $x\to-\infty$, $\psi_{n-1}(x,k)=\beta e^{ikx}(1+O(e^{\delta x}))$ with $\beta\ne0$ and some $\delta>0$, also after differentiation. Let $\Sigma_0$ be the matrix with $\beta e^{ikx}$ in place of $\psi_{n-1}$. The phase of $\beta$ drops out of the determinant, and \eqref{eq:kkdet} shows that $3(\log\det\Sigma_0)_{xx}$ is a translate of the profile in (iii) with $\kappa=\kappa_n$. On $x\le0$, with $\nu=\sqrt3\kappa_n$,
\[
 \Sigma_0\ge c(\alpha+e^{\nu|x|}),\qquad \partial_x^j(\Sigma-\Sigma_0)=O\bigl(1+e^{(\nu-\delta)|x|}\bigr).
\]
On $x\ge0$ the derivatives of both $\log\det$ of order at least one are $O(e^{-\nu x}/\alpha)$. Hence $3(\log\det\Sigma)_{xx}$ approaches this translated profile in $L^1$ and in every $C^j$ as $\alpha\to\infty$, and tends to zero in $L^1([0,\infty),(1+x)\,dx)$. The new pair moves off to the left.

Choose $\alpha=\alpha_n$ so that these errors, for $j\le n$, are below $2^{-n}$. The profiles have norm $6\sqrt3\,\kappa_n$ in $L^1$ and $O(\kappa_n^{j+2})$ in $C^j$, which are summable. Thus $q^{(n)}$ converges in $L^1$ and in every $C^j$ to some $q_1$ with $\int_0^\infty x|q_1|\,dx<\infty$. By Proposition~\ref{prop:moments} zero is not an eigenvalue.
\begin{status}
Claude, 26 December 2026. Independent review and priority open.
The script \texttt{check\_pzero\_spectrum.py} checks (iii) and \eqref{eq:kkdet} exactly and the constants of (i) with rational bounds. For one to three pairs it compares $D$ from the differential equation with the product (errors below $10^{-7}$), and it measures the $L^1$ error of the separation. The infinite limit is analytic only.
The constant 7000 is far from optimal. The smallest cost found numerically for one pair is $\|q_1\|_1\approx7.446\,|E|^{1/3}$, approached by two equal point masses at distance $1.431\,|E|^{-1/3}$. The soliton has $10.39$ and the bound in (i) is $\pi$.
\end{status}
```

## 26 December 2026 · Part IV, Theorems 5.1 and 5.4(i)

The bound by 8500 sqrt(Q^3/pi + 4QP) with its dilation, and the separate proof of 5.4(i) with the constant 7000, were replaced by one inequality with two budgets. The passages were:

```tex
Put $Q=\|q_1\|_1$ and $P=\|p\|_1$. For every $E\in S$,
\begin{equation}\label{eq:invariantcost}
 \pi |E|^{2/3}\le Q|E|^{1/3}+2P,\qquad
 \sum_{E'\in S}\sqrt{|E'|}\le 8500\sqrt{Q^3/\pi+4QP}.
\end{equation}
\end{theorem}

The bound \eqref{eq:invariantcost} has the form of a Lieb--Thirring inequality, for eigenvalues inside the absolutely continuous spectrum. Both sides scale in the same way under
$q_1\mapsto s^2q_1(s\,\cdot)$, $p\mapsto s^3p(s\,\cdot)$, $E\mapsto s^3E$, and no other norm of the coefficients enters. The exponent $1/2$ of $|E|$ is the smallest possible,
since every set with a finite sum occurs. Larger exponents follow from the two bounds together. The constant is far from optimal.

For $P=1$ the order $\sqrt Q$ as $Q\downarrow0$ is sharp. Indeed the construction in Theorem~\ref{thm:cost} with both norms asymptotic to $4\sqrt{|E|}$, dilated by $P^{-1/2}$, gives $\sqrt{|E_{\rm new}|}/\sqrt{Q_{\rm new}}\to1/4$.

For instance the energies $j^{-3}$, $j=1,2,\ldots$, can be prescribed even though their cube roots are not summable.
The proof uses the same length $|E|^{-1/2}$ twice, first to detect oscillation of an eigenfunction, then to construct a potential of height $|E|$ over most of that length.


%----
\emph{Dilation.} If $Q=0$, integrating \eqref{eq:densityflux} below for one nonzero energy excludes it. Otherwise put $L=Q/\pi+P/Q$. The cutoff gives
\[
 \frac L\kappa\ge\frac1a+\frac{a-1}2\ge\sqrt2-\tfrac12>\tfrac{10}{11},
 \qquad a=\pi\kappa/Q.
\]
Dilate by $s=1/L$, so all rescaled energies have $|E|^{1/3}\le11/10$. In these units we prove
\begin{equation}\label{eq:costbound}
 \sum_j\sqrt{|E_j|}\le8500\int W,\qquad W=|q_1|+|p|.
\end{equation}
Returning to the original units gives $8500(Q\sqrt L+P/\sqrt L)$, whose parenthesis has square $4QP+Q^4/(\pi^2L)\le4QP+Q^3/\pi$.


%----
Since $4rh^2\le40t$, summing \eqref{eq:oscillate} on long intervals gives $r\int_I |u|^2\le40t\int_I|u_x|^2\le(40/7)\int_I l|u_x|^2$. Short and long intervals can differ between states. Their bounds sum to $45B+\frac{40}7A\le8500\int W$. This proves \eqref{eq:costbound}. The use of orthogonality in \eqref{eq:weightedmass} is what allows summation over all the energies.


%----
(i) Conjugation maps the solutions at $E$ to those at $-E$. The pointwise bound is \eqref{eq:invariantcost} with $P=0$. For the sum take a finite orthonormal family of eigenfunctions at nonzero energies and repeat the proof of \eqref{eq:costbound} through \eqref{eq:weightedmass} with $W=|q_1|$. These steps contain no energy and are invariant under dilation. With the same partition, $t=l/8$ at the starting endpoint of $I$, they give
\[
 A=\int l\tau\le\tfrac{15}2B,\qquad B=\int\rho/l\le96\,\|q_1\|_1,\qquad \int_I|q_1|\le\frac1{8t}.
\]
Fix one eigenfunction $u$ and put $\kappa=|E|^{1/3}$. If $\kappa t<4.1$, then $\kappa\le36.9/l$ on $I$. Otherwise split $I$ into $\lfloor\kappa t/4.1\rfloor$ equal pieces. Their length $h$ satisfies $4.1\le\kappa h<8.2$. We claim \eqref{eq:oscillate} on every piece $J$. Dilate to $h=1$ and put $e=|E|>68$, $m=\int_J|q_1|\le\frac18$, $M=\|u\|_{2,J}$. If the claim fails, then as before $\operatorname{Re}u\ge M/2$ after a change of phase, and $|u|\le\mu=3M/2$.

Let $\sigma=\sup_J|u_x|$ and $Z=u_{xx}+q_1u/2$, so $Z_x=-iEu-q_1u_x/2$. Test $Z$ with $2\sin^2(\pi(x-\inf J))$, whose second derivative has $L^1$ norm $8\pi$, and add the variation. Then
\[
 \sup_J|Z|\le(8\pi+m+e)\mu+\tfrac12m\sigma,\qquad
 \sigma\le2\mu+\sup_J|Z|+\tfrac12m\mu ,
\]
so $\sigma\le(29.2+1.07\,e)\mu$. Test the equation with $b=\sin^2(\pi(x-\inf J))$ as in the proof of \eqref{eq:oscillate}. This gives
\[
 \frac{eM}4\le\Bigl|E\int_Jbu\Bigr|\le\frac{\pi^2}{\sqrt2}M+\frac{m\sigma}2+\frac{\pi m\mu}2\le(10.1+0.101\,e)M ,
\]
which is false for $e>68$. This proves the claim.

As $\kappa h<8.2$ and $h\le t\le l/7$ on $I$, summing \eqref{eq:oscillate} gives $\kappa\int_I|u|^2\le32.8\,t\int_I|u_x|^2\le4.7\int_Il|u_x|^2$ on long intervals. Summing over all intervals and states, $\sum|E_j|^{1/3}\le36.9B+4.7A\le7000\,\|q_1\|_1$.


```

## 26 December 2026 · IV.5.1 separate oscillation estimates before #188

```tex
\emph{Low energies oscillate on the length $|E|^{-1/2}$.} Fix one eigenfunction $u$ with $r=\sqrt{|E|}<1$. If $t<5/r$, then $r\le45/l$ on $I$. Otherwise split $I$ into equal pieces of length $5/r\le h<10/r$ by taking $\lfloor tr/5\rfloor$ pieces. On every piece $J$,
\begin{equation}\label{eq:oscillate}
                       h\|u_x\|_{2,J}>\tfrac12\|u\|_{2,J}.
\end{equation}
Indeed set $M=\|u\|_{2,J}>0$. If \eqref{eq:oscillate} fails, oscillation is at most $M/(2\sqrt h)$. Choose a phase at a point of maximum modulus. Then $\operatorname{Re}u\ge M/(2\sqrt h)$ throughout and $|u|\le\mu=3M/(2\sqrt h)$ by comparison with a point below the root mean square.

We first bound $\sigma=\sup_J|u_x|$ without using the height of $q_1$. Note that $h\ge5$ and $\int_JW\le1/(8h)$. Put $Z=u_{xx}+q_1u/2$, so $Z_x=-i(E+p)u-q_1u_x/2$ by \eqref{eq:canonical}. Take an interval $J'\subset J$ of length $2$ containing
a point where $|u_x|=\sigma$. Testing $Z$ with $\varphi=\sin^2(\pi(x-\inf J')/2)$, which has integral one on $J'$ and $\int|\varphi''|=2\pi$, and adding the variation of $Z$ gives
\[
 \sup_{J'}|Z|\le\Bigl(2\pi+\frac1{16h}+2|E|+\frac1{8h}\Bigr)\mu+\frac{\sigma}{16h} .
\]
The mean of $u_x$ on $J'$ has modulus at most $\mu$, and $\sigma\le\mu+\int_{J'}|u_{xx}|\le\mu+2\sup_{J'}|Z|+\mu/(16h)$. Hence $\sigma\le22\mu$.

Test the equation with $b=\sin^2(\pi(x-\inf J)/h)$ on $J$. Both $b,b'$ vanish at the ends, and the weak expression on the right is
\[
 E\int_J bu=i\int_J b''u_x+\tfrac i2\int_J q_1(bu_x-b'u)-\int_J pbu .
\]
The right side has modulus at most $\bigl(\frac{\pi^2}{h}+\frac{3\sigma}{32\mu}+\frac{3\pi}{32h}+\frac3{16}\bigr)Mh^{-3/2}<5Mh^{-3/2}$. The left side is at least $|E|M\sqrt h/4\ge(25/4)Mh^{-3/2}$, since $|E|h^2\ge25$. This is a contradiction.

Since $4rh^2\le40t$, summing \eqref{eq:oscillate} on long intervals gives $r\int_I |u|^2\le40t\int_I|u_x|^2\le(40/7)\int_I l|u_x|^2$.

\emph{High energies oscillate on the length $|E|^{-1/3}$.} Let $\kappa=|E|^{1/3}\ge1$. If $\kappa t<4.2$, then $\kappa\le37.8/l$ on $I$. Otherwise split $I$ into $\lfloor\kappa t/4.2\rfloor$ equal pieces. Their length $h$ satisfies $4.2\le\kappa h<8.4$, and \eqref{eq:oscillate} holds on every piece $J$. To see this dilate to $h=1$ and put
\[
 g=\kappa h,\qquad e=g^3,\qquad m=h\int_J|q_1|\le\tfrac18,\qquad n=h^2\int_J|p|\le\tfrac h8\le\tfrac g8
\]
in the original units. If the claim fails, then as before $\operatorname{Re}u\ge M/2$ and $|u|\le\mu=3M/2$. Test $Z$ with $2\sin^2(\pi(x-\inf J))$, whose second derivative has $L^1$ norm $8\pi$, and add the variation. With $\sigma=\sup_J|u_x|$,
\[
 \sup_J|Z|\le(8\pi+m+e+n)\mu+\tfrac12m\sigma,\qquad
 \sigma\le2\mu+\sup_J|Z|+\tfrac12m\mu ,
\]
so $\sigma\le(29.2+1.07(e+n))\mu$. Test the equation with $b=\sin^2(\pi(x-\inf J))$ as above. This gives
\[
 \frac{eM}4\le\frac{\pi^2}{\sqrt2}M+\frac{m\sigma}2+\frac{\pi m\mu}2+n\mu\le(10.1+0.101\,e+1.61\,n)M ,
\]
which is false for $g\ge4.2$. As $\kappa h<8.4$ and $h\le t\le l/7$ on $I$, \eqref{eq:oscillate} gives $\kappa\int_I|u|^2\le33.6\,t\int_I|u_x|^2\le4.8\int_Il|u_x|^2$ on long intervals.

Short and long intervals can differ between states. In both ranges their bounds sum to at most $45B+\frac{40}7A\le8500\int W$. This proves \eqref{eq:costbound}. The use of orthogonality in \eqref{eq:weightedmass} is what allows summation over all the energies.


```

## 26 December 2026 · IV.5.1 before the explicit sufficient condition

```tex
\emph{The two budgets.} Let $s=P/Q$, and suppose that the sum in \eqref{eq:invariantcost} is at most $c$. Since $\min$ switches at $\kappa=|E|^{1/3}=s$,
\begin{equation}\label{eq:twolists}
 \sum_{\kappa\ge s}\kappa\le cQ,\qquad \sum_{\kappa<s}\kappa^{3/2}\le c\sqrt{QP} .
\end{equation}
For $\kappa\ge s$, a finite list, start from a fixed compactly supported pair with $p=0$ and the eigenvalues $\pm1$, for instance from Theorem~\ref{thm:positivecontrol}. The perturbation steps of Theorem~\ref{thm:exact}(ii) leave only the eigenvalue $1$ or only $-1$, at an arbitrarily small cost. After dilation by $\kappa$ the block has $\|q_1\|_1\le C\kappa$ and $\|p\|_1$ as small as we like. For $\kappa<s$ put $r=(\kappa/s)^{3/2}<1$. There is a block with the one eigenvalue $\pm r^2$ and both norms at most $Cr$, by \eqref{eq:blockcost} for small $r$ and by the preceding blocks otherwise. Dilation by $s$ gives the eigenvalue $E$ and
\[
 \|q_1\|_1\le C\kappa^{3/2}s^{-1/2},\qquad \|p\|_1\le C\kappa^{3/2}s^{1/2} .
\]
By \eqref{eq:twolists} the sums over all blocks are at most $2CcQ$ and $CcP$, up to an arbitrarily small amount. Join them as above, starting from an anchor of small norms. If zero is prescribed, dilate its seed by a small factor. The corrections are as small as we like, so $c=1/(4C)$ suffices.
\end{proof}

 In a numerical search with up to five point masses in both coefficients the largest value of the sum for one level was about $0.32$.
```

## 26 December 2026 · IV.5.3 counting by quantiles before component rigidity

```tex
Fix $a,b>0$. On $\Omega$ put $\sigma=a\nu+b|\lambda|\,dy$. Every such $I$ has $\sigma(I)\ge8\sqrt{ab|\lambda|}$. If $\sigma(\Omega)<8m\sqrt{ab|\lambda|}$, concatenate its intervals and cut at the $m-1$ quantiles of $\sigma$ of orders $j/m$, $1\le j<m$. Repeated cuts at atoms count just once. Each open piece has mass at most $\sigma(\Omega)/m$, since atoms at the cuts are excluded. By dimension there is a nonzero combination vanishing at all cuts, with interval endpoints already zeros. Injectivity gives a nonzero limiting function somewhere. Its nonzero components lie in the open pieces, a contradiction. Thus summing over the classes gives $aQ+bP\ge8\sqrt{ab}\,T$. Varying the weights gives the product bound.


```

## 26 December 2026 · VII.2.16, first proof of the derivative onto (Claude), replaced by Codex’s staircase

It shows more for one energy: with all coefficients varied, the derivative of the transfer matrix is onto at every smooth pair.

```tex
(i) Let $Z$ in the complexification $\mathfrak{sl}_n(\C)$ of $\mathfrak g$ satisfy $\operatorname{tr}(ZT(x)^{-1}\mathsf CT(x))=0$ for all $x$ and $\mathsf C$. The trace form is nondegenerate, so we must show $Z=0$. Put
\[
 f(x,y)=e_1^TT(x)Z\mathbf B_0^{-1}T(y)^*e_1 ,\qquad f^{(a,b)}(x)=\partial_x^a\partial_y^bf\,|_{y=x}.
\]
As a function of $x$ it solves $Hu=\lambda u$, and as a function of $y$ the conjugate equation. Since $T^{-1}\mathbf B_0^{-1}=\mathbf B_0^{-1}T^*$, the conditions say $f^{(m,m)}=0$ and $f^{(m+1,m)}=f^{(m,m+1)}$ for $m\le k-1$. We show by induction that $f^{(a,b)}=0$ if $a+b\le n-2$. If all terms with $a+b=s-1$ vanish, differentiation along the diagonal gives $f^{(a+1,b)}+f^{(a,b+1)}=0$ for $a+b=s-1$, so the terms with $a+b=s$ agree up to sign. One of them vanishes, by the first condition for $s=2m$, and by both together for $s=2m+1$.

In the same way $f^{(n-1-b,b)}=(-1)^bc$ with a function $c(x)$. Hence $f^{(n-b,b)}+f^{(n-1-b,b+1)}=(-1)^bc'$. By the equations in $x$ and in $y$, which express $\partial^nf$ by derivatives of order at most $n-2$, $f^{(n,0)}=f^{(0,n)}=0$. The recursion from $b=0$ gives $f^{(n-b,b)}=(-1)^{b-1}bc'$, and $b=n$ gives $c'=0$. So for each $y$ the solution $f(\cdot,y)$ has at $x=y$ the jet $ce_n$, with constant $c$. As $\mathbf B_0e_n=e_1$, the choice $Z=c\,\mathbf 1$ has the same $f$. Since $f$ determines $Z$, $Z=c\,\mathbf 1$, and $\operatorname{tr}Z=0$ gives $Z=0$.

(ii) \emph{A fixed list.} Let $\mathfrak l\subset\mathfrak g^N$ be the Lie algebra generated by the vectors $(A_{\lambda_i})_i$ for constant coefficients $|w|<1$. It contains all $(\mathsf C)_i$ and $(\mathsf N-i\lambda_i\mathsf Y)_i$. We claim $\mathfrak l=\mathfrak g^N$. By (i) for constant coefficients $\mathfrak l$ projects onto every factor. The algebra $\mathfrak g$ is simple. So if $\mathfrak l\ne\mathfrak g^N$, the projection of $\mathfrak l$ to some two factors $i\ne j$ is the graph of an automorphism $\varphi$ of $\mathfrak g$ (Goursat's lemma). It satisfies $\varphi(i\mathsf Y)=i\mathsf Y$ and $\varphi(\mathsf N-i\lambda_i\mathsf Y)=\mathsf N-i\lambda_j\mathsf Y$, so
\[
 \varphi(\mathsf N)=\mathsf N+i(\lambda_i-\lambda_j)\mathsf Y .
\]
The left side is ad-nilpotent, because $\mathsf N$ is. The right side has the $n$ different eigenvalues $\mu$ with $\mu^n=i(\lambda_i-\lambda_j)$, a contradiction.

For $t>0$ let $U_t$ be the span of the spaces $V_w$ for all piecewise constant $w$ with $|w|<1$ on intervals of length less than $t$. It is constant, $U_t=U$, for small $t$. Starting with a short constant piece shows that $U$ is invariant under conjugation by $\exp(x(A_{\lambda_i})_i)$ for small $x>0$ and constant $|w|<1$. Hence $U$ is an ideal of $\mathfrak l=\mathfrak g^N$. It contains $(i\mathsf Y)_i$, which is not zero in any factor, so $U=\mathfrak g^N$. Choose $w'$ of length less than $t/2$ with $\dim V_{w'}$ maximal. Continuing it by any $w''$ of length less than $t/2$ gives no larger space, so $V_{w''}\subset T_{w'}V_{w'}T_{w'}^{-1}$. Thus $\dim V_{w'}\ge\dim U$, and $V_{w'}=\mathfrak g^N$. This persists for smooth compactly supported coefficients close to $w'$ in $L^1$. For such a $w$ some minor that expresses that $V_{sw}=\mathfrak g^N$ is real analytic in $s$ and not zero at $s=1$. So $sw$ has the property for arbitrarily small $s>0$.

\emph{All lists.} For fixed coefficients the property is open in the list. The space of finite lists of different energies is a countable union of compact sets. So countably many coefficients suffice. Put them on disjoint subintervals that accumulate at one point, with rapidly decreasing $C^j$ norms. We call coefficients as in (ii) \emph{regular} on $J$. This is not affected by changes outside $J$. The same construction gives coefficients that are regular on each of infinitely many disjoint intervals.
```

## 26 December 2026 · Extracts before the combined VII.2.16–17 review

```tex
(i) Let the left end of $J$ be zero. Choose $r_0$ nondecreasing on some $[0,\delta]$, flat at zero, with constant values $a_j>0$, all different, on intervals that accumulate at zero. For instance, sum smooth steps in dyadic intervals with increments $2^{-j^2}$. Continue $r_0$ to a function in $C_c^\infty(J)$ and multiply it by a small number. We call such coefficients, with all others zero on $[0,\delta]$, \emph{regular at} $0$. We show that variations of $r_0$ on $(0,\delta)$ suffice, for each $\delta$. If not, there are $C_i\in\mathfrak{sl}_n(\C)$, not all zero, such that the matrices $B_i=T_iC_iT_i^{-1}$ satisfy $\sum_i\operatorname{tr}(B_i\mathsf Y)=0$ on $[0,\delta]$. On the $j$th interval $A_{\lambda_i}=\mathsf N+i(a_j-\lambda_i)\mathsf Y$ has the eigenvalues $z$ with $z^n=i(a_j-\lambda_i)$. For small $a_j$, up to finitely many $j$, all differences of two different eigenvalues of the same matrix are different, also for different $i$: for one $i$ the eigenvalues form a regular polygon with an odd number of vertices, in which no two sides or diagonals are equal as vectors; and equal lengths for $i\ne i'$ fix $|a_j-\lambda_i|/|a_j-\lambda_{i'}|$ to one of finitely many values. In a basis of eigenvectors $(1,z,\dots,z^{n-1})^T$ all entries of $\mathsf Y$ are different from zero. The sum of exponentials $\sum_i\operatorname{tr}(B_i(x)\mathsf Y)$ vanishes on the interval, so all $B_i$ are diagonal there:
The derivatives in $\alpha$ and in $\beta$ are onto. So for large $R$ all conditions have a solution $\alpha,\beta\to0$, by the contraction principle. This defines $w_j$.
One can start instead with the finite set of Theorem~\ref{thm:oddtransfer}(iii), and so prescribe the multiplicities of finitely many nonzero eigenvalues. For infinitely many one would need cheap blocks with a multiple eigenvalue.
```


### VII.2.19(iii), finite examples replaced by the three-root argument · Codex, 26 December 2026

~~~tex
(iii) For $\kappa_E>s$ it is enough to have, for each sign, one block at energy $\pm1$ with $r_0=0$. Its dilations cost $C\kappa_E^{\,n-2}=C\theta Q$ in $g_0$ and nothing in $r_0$, up to the small changes that make the eigenvalue simple and remove others. If $r_0=0$, complex conjugation shows that the point spectrum is symmetric, so one sign suffices. For $n=3$ use Theorem~IV.\ref{IV-thm:pzero}. For $n=5,7,9$ look for an even $g_0$. A solution that decays on the left continues to one that decays on the right if the jet at the center, multiplied by a phase, has real entries of even order and imaginary entries of odd order: continue it by $\overline{u(-x)}$. With one real normalization the $k$ complex coefficients of the decaying solution and two parameters of $g_0$ are $n$ real unknowns in $n$ real equations. For the constants in Table~\ref{tab:oneg} a Krawczyk test in ball arithmetic gives an exact zero with an invertible derivative. By the implicit function theorem it persists for a smooth even $g_0$ with compact support that is close in $L^1$.
\end{proof}

\begin{table}[h]
\centering
\begin{tabular}{lll}
$n$ & values of $g_0$ from the outside to the center & $\|g_0\|_1$\\\hline
$5$ & $-3.491,\ -4.204,\ 5.716,\ -9.758$ & $14.6$\\
$7$ & $-0.544,\ -0.306,\ 14.133,\ -5.239,\ -1.673$ & $16.8$\\
$9$ & $-9.648,\ 0.957,\ -16.125,\ 5.675,\ 7.297,\ 6.628$ & $34.4$
\end{tabular}
\caption{Even step functions $g_0$, with $r_0=0$, close to which there is one with the eigenvalues $\pm1$. Each value holds on an interval of length $0.4$, the last one on $[-0.2,0.2]$.}\label{tab:oneg}
\end{table}

For $n\ge11$ statement (iii) needs one $g_0$ with $r_0=0$ and a nonzero eigenvalue. We have no proof for all $n$.

~~~

## Part IV · 26 December 2026 · Codex #214

Narrowed the attribution to the actual finiteness statements. Removed from the introduction and status note respectively.

Zolotarev solves inverse scattering problems for $i\partial^3$ plus a
real potential on the half line \cite{Zo24} and on the line \cite{Zo25}, and for the operator with both coefficients on the line
\cite{Zo25b}, which is $-H$ in other notation, for coefficients that decay exponentially; his bound states are eigenvalues of $H$,
so they lie in the continuous spectrum. He shows that they are finitely many and enter the inverse problem as free parameters
(\cite[Section~2.3]{Zo25b}, \cite[Remark~2.5]{Zo25}).

Zolotarev \cite{Zo25,Zo25b} (read on 2026-12-19, as stated in the introduction) treats such
eigenvalues, for exponentially decaying coefficients, as data of the inverse scattering problem.

## 26 December 2026 · Part IV, proof of Theorem 5.4(ii), infinite lists (replaced by Theorem 5.7)

```latex
\emph{Positive minors and infinite $S$.} For any finite or countable $S$ as in (ii), choose $c_E=c_{-E}=|E|^{2/3}$ and put $b_E=2\operatorname{Im}k_E$, $B=\sum_E b_E<\infty$. For finite $S$ multiply the determinant of Proposition~V.\ref{V-prop:nsolitons} by $\prod_E c_E$. Its principal minor expansion is
\[
 F(x)=\sum_{A\subset S,\ A\ {\rm finite}} d_A e^{-b_A x},\quad
 b_A=\sum_{E\in A}b_E,\qquad
 d_A=\det\left(\frac{i}{k_E-\bar k_{E'}}\right)_{E,E'\in A}\prod_{E\in A}c_E .
\]
Here $d_\varnothing=1$. The matrix is the Gram matrix of distinct exponentials on the positive half-line. Thus $0<d_A\le\prod_{E\in A}(c_E/b_E)$ by Hadamard's inequality. Since $\sum_E c_E/b_E<\infty$, the same series for infinite $S$ and all its derivatives converge locally uniformly. In particular $q_1=3(\log F)''$ is the local smooth limit along any exhaustion by finite symmetric subsets.

With probabilities $d_Ae^{-b_Ax}/F(x)$, $-(\log F)'$ is the mean of $b_A$ and $q_1$ is three times its variance. All derivatives are bounded since the moments of order $j$ are bounded by $B^j$ and differentiation of a moment gives minus its covariance with $b_A$.
The mean tends to zero at $+\infty$ by dominated convergence and to $B$ at $-\infty$: for every $\eta>0$ the terms with $b_A\le B-\eta$ are dominated there by any one term with $b_A>B-\eta/2$. Thus $\int q_1=3B$ for both finite and infinite lists. Nonnegativity and convergence of the integrals give $L^1$ convergence by integrating the minimum with the limit.
Also $\int_0^\infty xq_1(x)\,dx=3\log F(0)$ by integrating the mean, since $F(+\infty)=1$. Proposition~\ref{prop:moments}(i) excludes zero.

Let $D_n$ denote the determinants for the finite symmetric exhaustion.
By the Volterra equations \eqref{eq:volterra} $D_n\to D$ locally uniformly in the closed upper half-plane away from zero. Throughout the stated sector the angle between $k$ and $k_E$ is at least $\frac{2\pi}3$, so $|k-k_E|\ge|k|$ and
\[
 \Bigl|\frac{k-\bar k_E}{k-k_E}-1\Bigr|\le\frac{2|E|^{1/3}}{|k|} .
\]
The product therefore converges locally uniformly away from zero, and its zeros are exactly the points of $S$. By Proposition~\ref{prop:decay}(ii) these are the nonzero eigenvalues.
```

## 26 December 2026 · first proof of Theorem III.3.7(ii)

By the resolvent at ih, order three, with Codex's repairs. Replaced by a citation of Theorem VII.4.15 (Codex's proof at real energies, every odd order).

```latex
\begin{theorem}\label{thm:zerolaws}
\begin{enumerate}
\item[(i)] In the setting of Proposition~\ref{prop:ergodic}, $\displaystyle\int_0^1\nu((-t,t))\,\frac{dt}t<\infty$.
\item[(ii)] Let $g:(0,1]\to(0,\infty)$ be nondecreasing with $\int_0^1g(t)\,dt/t<\infty$, and suppose that $g(h)h^{\eta-1}$ is nonincreasing for some $\eta\in(0,1)$. Then there are an ergodic family with $p=0$ and $q_1$ smooth and bounded with all its derivatives, and $c,C>0$, such that
\[
 c\,g(h)\le\nu((-h,h))\le C\,g(h)\qquad(0<h\le1).
\]
Moreover $-4\partial^2-q_1\ge0$ and $\gamma(0)>0$.
\end{enumerate}
\end{theorem}

Examples are $h^\theta$ for $0<\theta<1$ and $\log^{-s}(e/h)$ for $s>1$ (extend the latter constantly above a sufficiently small cutoff). If $-3\partial^2-q_1\ge0$ then $\nu((-h,h))=O(h^{1/3})$ by Corollary~\ref{cor:velformdos}. So the constant $3$ cannot be replaced by $4$ there, even for smooth coefficients.
For discrete Schr\"odinger operators Craig, and Gan and Kr\"uger \cite[Theorem~1.2]{GK09}, showed by almost periodic examples that the logarithmic modulus of continuity cannot be improved.

\emph{Why.} We use wells in which $S=-\partial^2-\frac14q_1$ has a zero energy state when isolated, each in the middle of a barrier of random length $2n$. The wells interact through weak repulsive bumps between the barriers, which are of size one. The square of the state in the well is a resonance of $H$ at zero with width of order $e^{-4n}$. So $\nu((-h,h))$ is of the order of the
probability of $e^{-4n}\le h$, and $n$ can have any law with finite mean.

\begin{proof}
(i) The integral is $\int_{|t|<1}\log(1/|t|)\,d\nu(t)$, which is finite by Proposition~\ref{prop:thouless}(ii).

(ii) \emph{The family.} For integers $n\ge2$ let $\ell_n\ge0$ be smooth on $[0,2n]$ and symmetric about $n$, with $\ell_n=0$ on $[0,\frac14]$, $\ell_n(x)=x$ on $[1,n-1]$, $\ell_n=n$ on $[n-\frac14,n]$ and $\ell_n'\ge0$ on $[0,n]$, the two transitions being independent of $n$ up to translation and constants. Let
$0\le V_0\in C_c^\infty(-\frac14,\frac14)$, $V_0\ne0$. Choose $n$ independently for each block, with $\mathbb P(n\ge k)=g(e^{-4(k-2)})/g(1)$ for $k\ge2$. The integral condition says $\mathbb En<\infty$. Concatenate the blocks $[0,2n]$, with the suspension as in the proof of Theorem~\ref{thm:plateau}. Let $\Psi=e^{\ell}$, let $V$ be the sum of the translates of $V_0$ to
the ends of the blocks (the \emph{seams}), and
\[
 q_1=-4\Bigl(\frac{\Psi_{xx}}\Psi+V\Bigr),\qquad S=-\partial^2-\tfrac14q_1 .
\]
Since $\langle Su,u\rangle=\int\Psi^2|(u/\Psi)_x|^2+V|u|^2$, we have $S\ge0$. A solution of $Su=0$ is $u=\Psi v$ with
\begin{equation}\label{eq:lawsflux}
 \Psi^2v_x=F,\qquad F_x=\Psi^2Vv=Vv .
\end{equation}
The integral of $\Psi^{-2}$ over a block lies between two positive constants. So if $v\ge0$ and $F\ge0$ at one point, not both zero, then to the right of it $v$ and $F$ do not decrease, $F\ge cv$ after the next seam, and from there on $v$ grows at least by a factor $1+c$ on each block. If $c\le F/v\le C$ at the start, this holds with other constants everywhere to the right. By reflection
there are the same statements to the left. In particular $\gamma(0)>0$.

\emph{Local traces.} Let $y_1,y_2\ge0$ be solutions of $Su=0$ on an interval $I$ with Wronskian $\pm1$, and $w_0=y_1y_2$. The solution of $L_3u=f$ with zero data at $\alpha$ is the integral of $\frac12(y_1(x)y_2(t)-y_2(x)y_1(t))^2f(t)$ from $\alpha$ to $x$. Expand the square. As $y_1/y_2$ is monotone, we may add multiples of $y_1^2$ and $y_2^2$ so
that $y_1(x)^2y_2(t)^2$ and $y_2(x)^2y_1(t)^2$ occur only where they are at most $w_0(x)w_0(t)$. So every solution of $L_3u=f$ on $I$ is a combination of $y_1^2,y_1y_2,y_2^2$ plus an integral operator applied to $f$ whose kernel is at most $2w_0(x)w_0(t)$. With $\Pi_h=\mathbf 1_{(-h,h)}(H)$ and the projection off the three
solutions this gives
\begin{equation}\label{eq:lawstrace}
 \operatorname{tr}(\mathbf 1_I\Pi_h\mathbf 1_I)\le3+4h^2\Bigl(\int_Iw_0^2\,dx\Bigr)^2 .
\end{equation}

\emph{Upper bound.} Cut the line at the points $\frac14$ to the right of the seams. Call a block good if $he^{4n}\le1$. On a union $I$ of consecutive blocks let $y_1=\Psi v_1$ with $v_1=F_1=1$ at the left end and $y_2=\Psi v_2$ with $v_2=-F_2=1$ at the right end. The Wronskian has the modulus $v_1v_2(F_1/v_1-F_2/v_2)$, which is comparable to $v_1v_2$. After
normalization $w_0$ is comparable to $\Psi^2$, and $\int_Iw_0^2\le C\sum_Ie^{4n}$. Group consecutive good blocks into intervals with $h\sum e^{4n}\le2$. Between two bad blocks at most $1+h\sum e^{4n}$ of them are needed. By \eqref{eq:lawstrace} each contributes $O(1)$ to the trace.

A bad block consists of an interval of length $\frac12$ around a seam and two halves on which $V=0$. On the left half take $y_1=\Psi$ and $y_2(x)=\Psi(x)\int_x\Psi^{-2}dt$, with the integral up to the middle of the block. Then $w_0\le C$. Cut the half into at most $1+hn$ intervals of length at most $1/h$. Each contributes $O(1)$ by \eqref{eq:lawstrace}. The right half
is the same. By the law of large numbers for the blocks
\[
 \nu((-h,h))\le C\bigl(\mathbb P(he^{4n}>1)+h\,\mathbb E[e^{4n};\,he^{4n}\le1]+h\,\mathbb En\bigr).
\]
By the hypothesis on $g$, $\mathbb P(n\ge k)\le Cg(e^{-4k})$, and $g(t)\le(t/h)^{1-\eta}g(h)$ for $t\ge h$. So the first term is at most $Cg(h)$, the second at most
$Ch\sum_{e^{4k}\le1/h}e^{4k}g(e^{-4k})\le Cg(h)$, and $h\le Cg(h)$.

\emph{Lower bound.} Let $e^{-4n}\le h$ for a block, and let $x$ be within $\frac14$ of its middle, where $\Psi=e^n$. Let $g_-$ be the left solution at $ih$ and $X_-$ its matrix, as in the proof of Theorem~\ref{thm:zerodisorder}(ii). It satisfies $X_{-,x}=AX_-+X_-A^T+\frac h2g_-e_2e_2^T$, where $A$ is the matrix of $Su=0$ for $(u,u_x)$. So
$X_-(x)$ is a superposition with positive weights of matrices $(u,u_x)^T(u,u_x)$, where $u$ runs through the solutions $u_t$, $t<x$, of $Su=0$ with $u_t(t)=0$, $u_{t,x}(t)=1$, with the weights $\frac h2g_-(t)\,dt$, and possibly the solution that decays on the left. Indeed, starting the variation formula at $a<x$ gives an increasing integral of positive semidefinite matrices as $a\to-\infty$, bounded above by $X_-(x)$. The remainder evolves by homogeneous congruence. Decompose it at one point into squares and transport them. Each resulting solution has $u^2\le g_-$ and thus belongs to $L^4$ on the left. Opposite signs of $v,F$ anywhere would make $|v|$ nondecreasing to the left by \eqref{eq:lawsflux}, impossible since $\Psi\ge1$. Hence these solutions, up to sign, and the $u_t$ to the right of $t$, have $v,F\ge0$.

The solutions grow by \eqref{eq:lawsflux}, so $g_-(x)\ge(\Psi(x)/\Psi(t))^2(1+c)^{2k-2}g_-(t)$ if there are $k$ seams between $t<x$. If $n_0=n,n_1,n_2,\dots$ are the numbers of this block and of those before it, then
\[
 n_-:=\int_{-\infty}^x\frac{g_-(t)^2}{g_-(x)^2}\,dt\le C\sum_{k\ge0}e^{4(n_k-n)}(1+c)^{-4k}.
\]
Next, $\Psi_x=0$ at $x$, so $u_x/u=\Psi^{-2}F/v$ there. For the solutions $u_t$ with $t$ before the end of the last bump $V_0$, and for the decaying one, $v(x)\ge cF(x)$ and this quotient is at most $Ce^{-2n}$. For the later $t$ we have $F=\Psi(t)$ and $u_tu_{t,x}(x)=\Psi(t)^2\int_t^x\Psi^{-2}\le C$; as $g_-(t)\le(\Psi(t)/\Psi(x))^2g_-(x)$, they contribute at most
$Chg_-(x)$ to $X_{-,12}$. Therefore $0\le X_{-,12}/X_{-,11}\le C(e^{-2n}+h)\le C\sqrt h$. By reflection the same bounds hold on the right, with the opposite sign for $X_{+,12}$. By \eqref{eq:zeroh}
\[
 h\operatorname{Im}G_{H_\omega}(x,x,ih)\ge\frac h{Ch+h(n_-+n_+)}.
\]
The blocks other than the given one are independent of it, and $\sum_{k\ge1}\mathbb P(n_k\ge n+c'k)\to0$ as $n\to\infty$ for $c'>0$, since $\mathbb En<\infty$. Taking $0<c^\prime<\log(1+c)$ on both sides gives $n_-+n_+\le C$ with probability at least $\frac12$ if $n$ is large. Hence for small $h$ the mean of $h\operatorname{Im}G_{H_\omega}(x,x,ih)$ is at least $c\,\mathbb P(e^{-4n}\le h)\ge c'g(h)$. The last step in the proof of
Theorem~\ref{thm:zerodisorder}(ii) gives $\nu((-Dh,Dh))\ge c\,g(h)$ with a constant $D$, and $g(h)\ge D^{\eta-1}g(Dh)$. For $h$ bounded below the claim is clear by monotonicity.
\end{proof}

\begin{status}
Claude, 26 December 2026, issue 238. Codex reviewed the proof and supplied the homogeneous remainder argument. See also notes/prescribed-odd.md for an independent real-energy proof. The script \texttt{check\_zero\_laws\_prescribed.py} checks the kernel and the zero solution symbolically. For idealized cells with corners it computes $h\,\mathbb E\operatorname{Im}G_H(ih)$ for $h$ from $10^{-3}$ to $10^{-9}$: the exponents are $0.146$, $0.394$ and $0.691$ for $g=h^{0.15},h^{0.4},h^{0.7}$, and for $g=\log^{-2}(e/h)$
the ratio to $g$ is between $0.49$ and $0.64$. Gan and Kr\"uger was read (Theorem~1.2 and the introduction, which quotes Craig, Comm. Math. Phys. 88, 1983); Craig's paper was not read. Priority of (ii) for Schr\"odinger operators and in order three not checked.
\end{status}
```

## 26 December 2026 · V.2.11 and VII.7.5

Replaced “We have not found the count or the inverse statement in the literature.” in V after checking Kazarian, Lando and Natanzon §1.2. Replaced “Replacing $H$ by $-H$ if necessary, we take the leading term $(-i\partial)^n$.” in VII by spatial reflection, preserving the energy profile.

## 26 December 2026 · VII.7.5–6 · Weyl limits and leading coefficient

Replaced the following passages to distinguish the two boundary values and to give the even-order factors.

between them. The same holds for their limits $V$ and $U$ at $\lambda_0$. By Theorem~\ref{thm:regulararcs} and its proof $Q$ is symmetric for $B$ on
$\ker(H-\lambda_0)$. So $B(u,v)=0$ for eigenfunctions with eigenvalues $y$, $y'$ unless $y'=\bar y$. If the eigenfunctions for both $y$ and $\bar y\ne y$ were
in $V$, then $B$ would be indefinite there, but $B\ge0$ on $V$ and $B\le0$ on $U$ (Lemma~\ref{lem:odd}(iii)). Hence of each nonreal pair one lies in $V$
and one in $U$, these span the radicals $V_0$ and $U_0$, and Theorem~\ref{thm:acodd} gives the multiplicity $n-\dim V_0-\dim U_0=m_H(\lambda_0)$.

(i) The proofs of Lemma~\ref{lem:odd} and Theorem~\ref{thm:acodd} hold for $n=2k$ with $p_+=p_-=k$, except that the rank $n-\dim V_0-\dim U_0$ can now be zero.

## Part V.2.14, slit proof before the three-sheet estimate, 26 December 2026

~~~tex
\begin{theorem}\label{thm:infiniteintervals}
Let $J_1,J_2,\dots$ be infinitely many bounded open intervals with disjoint closures, and $D_k=\sup_{t\in J_k}\operatorname{dist}(t,J_1)$. Suppose that
\[
 \sum_{k\ge2}D_k^{1/2}\log\bigl(e+|J_k|^{-1}\bigr)<\infty .
\]
There is a real pair $(q_1,p)$, smooth and bounded with all derivatives, for which the spectrum of $H$ has multiplicity three almost everywhere on $J=\bigcup J_k$ and one almost everywhere outside. It is purely absolutely
continuous.
\end{theorem}

For example, let $J_1=(0,1)$ and $J_k=(-2\cdot4^{-k},-4^{-k})$ for $k\ge2$. By the condition the intervals accumulate only at the ends of $J_1$. By Theorem~\ref{thm:intervals}(i) such an $H$ does not commute with an operator $Q$ as there. It is a limit of
operators of growing genus. The difficulty is that three channels could appear in the limit where each approximant has one. The proof excludes this by a bound for the differentials of $\mathcal P$ that does not depend on the genus.

\begin{proof}
\emph{The curves.} Let $\mathcal K_N$ be the curve of Theorem~\ref{thm:intervals} for $J_1\cup\dots\cup J_N$ whose only zigzag lies over $J_1$. For $N=1$ it is $\lambda=w^3-cw+d$ with real $c>0$ and $d$, and $\mathcal K_1^+=\{\operatorname{Im}w<0\}$. By the
gluing rule the sheet $1$ is glued to the sheet $2$ over all gaps on the left of $J_1$ and to the sheet $3$ over those on the right. So $\mathcal K_N^+$ is the lower half plane without $N-1$ closed arcs (slits), one over each of $J_2,\dots,J_N$, on which $\lambda$ is real. Let
$\mathcal K_\infty$ be the closed lower half plane without all slits and without the two critical points $w_\pm$ of $\lambda$, which lie over the ends of $J_1$ and are the only points where slits accumulate. Let $P_0\in\mathcal K_\infty$ be the point over $i$ on the sheet~$1$.

\emph{Harmonic measure.} For $P\in\mathcal K_N^+$ let $h_P$ be the density with respect to $|d\lambda|$ of the harmonic measure of $\mathcal K_N^+$ on its boundary, on each side of a slit separately. We claim that
\begin{equation}\label{eq:entropy}
 \int h_P\,\log\bigl((1+\lambda^2)h_P\bigr)\,|d\lambda|\le C+\log^+\frac1{|\operatorname{Im}w(P)|},
\end{equation}
where $C$ depends on a compact subset of $\mathcal K_\infty$ that contains $P$, but not on $N$. The Green function $g_N$ of $\mathcal K_N^+$ with pole $P$ is at most that of the half plane, and $h_P$ is its normal derivative divided by $2\pi$. On the real $w$-axis this
bounds the harmonic measure by the Poisson kernel, whose contribution to \eqref{eq:entropy} is of the claimed size, because $|d\lambda/dw|$ grows like $w^2$ and vanishes to first order at $w_\pm$. Away from the pole the Green function of the half plane is
$O(|\operatorname{Im}w|)$, and near the ends of $J_1$ this is $O(\operatorname{dist}(\lambda,J_1)^{1/2})$. Let $k\ge2$, and let $B$ be the disc of radius $|J_k|$ about the centre of $J_k$. The sheets that meet along the slit over $J_k$ form a plane domain over $B$ without the $\overline{J_j}$, $j\le N$. There $g_N$,
continued by zero over the $J_j$ with $j\ne k$, is subharmonic in $B\setminus\overline{J_k}$ and at most $CD_k^{1/2}$, since $|J_k|\le D_k$. This holds if $P$ is not over $B$ and $B$ does not reach beyond $J_1$, hence for all but finitely many $k$, because $D_k\to0$. Comparison with the harmonic function in $B\setminus\overline{J_k}$ that is $1$ on
$\partial B$ and $0$ on $J_k=(a_k,b_k)$ gives $h_P\le CD_k^{1/2}\bigl((t-a_k)(b_k-t)\bigr)^{-1/2}$ on both sides of the slit. So its contribution to \eqref{eq:entropy} is at most $CD_k^{1/2}\log(e+|J_k|^{-1})$. For the finitely many other slits a smaller neighbourhood without $P$ gives a bounded contribution. This proves the claim.

\emph{A bound independent of $N$.} Let $\mathcal P_N$ be the set $\mathcal P$ for $\mathcal K_N$, let $\theta\in\mathcal P_N$ and $\omega=\theta/d\lambda$, and write $\omega_1(\lambda)$ for $\omega$ on the sheet $1$ over $\C_+$. The sum of $\omega$ over a fibre is an entire function of $\lambda$ that is $O(\kappa^{-2})$, so it
is zero. By the orientation of $\mathcal K_\R$ the values of $\omega$ at the real points over $J_1\cup\dots\cup J_N$ are $\ge0$ on the sheet $1$ and $\le0$ on the others, and over a gap $\omega\le0$ at the real point, while the values at the other two points are conjugate. Hence almost everywhere on $\R$ the sum of $|\omega|$ over the
real points of the fibre is $2\operatorname{Re}\omega_1$. The singularities of $\omega_1$ on $\R$ are integrable, and $\omega_1\to0$ at infinity. So $\operatorname{Re}\omega_1$ is the Poisson integral of its boundary values, it is positive, and
\[
 \int_{\mathcal K_{N,\R}}\frac{|\theta|}{1+\lambda^2}=2\pi\operatorname{Re}\omega(P_0).
\]
Since $d\lambda$ has no zeros in $\mathcal K_N^+$, the function $\log|\omega|$ is subharmonic there. It has logarithmic singularities at boundary points and tends to $-\infty$ at $P_\infty$, so it is at most the integral of its boundary values. By Jensen's inequality for the harmonic measure,
\[
 \log|\omega(P)|\le\int h_P\log\frac{|\omega|}{(1+\lambda^2)h_P}\,|d\lambda|+\int h_P\log\bigl((1+\lambda^2)h_P\bigr)|d\lambda| .
\]
The first integral is at most $\log(2\pi\operatorname{Re}\omega(P_0))$, and the second is bounded by \eqref{eq:entropy}.
Near a real point of $\mathcal K_\infty$ the function $\omega$ continues by reflection. An analytic function bounded by $C/|\operatorname{Im}w|$ in a disc is bounded by a multiple of $C$ in a smaller one, by the mean value inequality for its absolute value to the power $\frac12$. So on each compact subset of $\mathcal K_\infty$ we have $|\omega|\le C\operatorname{Re}\omega(P_0)$ with $C$ independent of $N$ and $\theta$.

The numbers $\operatorname{Re}\omega(P_0)$ are bounded. Otherwise take $\theta_j\in\mathcal P_{N_j}$ for which they tend to infinity, and divide by them. By the bound, and by the maximum principle for $\kappa^2\omega$ outside a large circle, a subsequence converges locally uniformly on $\mathcal K_\infty$ and near $P_\infty$, where $\omega=-\frac13\kappa^{-2}(1+O(\kappa^{-2}))$ before the division. The limit
satisfies $\omega=O(\kappa^{-4})$, hence $\omega_1(iT)=O(T^{-4/3})$. But the limit of $\operatorname{Re}\omega_1$ is a nonnegative harmonic function on $\C_+$ with the value $1$ at $i$, and such a function is at least $c/T$ at $iT$ for $T\ge1$, by its Poisson representation. This is a contradiction. So $|\omega|\le C$ on compact subsets of $\mathcal K_\infty$ and near $P_\infty$, for all $N$ and all $\theta\in\mathcal P_N$.

\emph{The coefficients.} For each $N$ take a pair from Theorem~\ref{thm:intervals} and put $\theta_N(x)=\psi\psi^\tau\theta_*\in\mathcal P_N$. The coefficients of $\theta_N(x)$ at $P_\infty$ are bounded, so by \eqref{eq:thetacoef} $|q_1|,|p|\le C$ for all $N$ and $x$. Let $u$ be a nonzero solution of $L_3u=-i\lambda u$ and $v$ one of the
equation for $\psi^\tau$, with $\lambda$ in a compact set, and let $\hat u$ be the vector $(u,u_x,u_{xx}+\frac12q_1u)$, similarly $\hat v$. Then
$\max_{[x,x+1]}|uv|\ge c\,|\hat u(x)|\,|\hat v(x)|$ with $c>0$ independent of $x$ and $N$. This follows by compactness, because these vectors satisfy first-order systems whose coefficients
contain only $q_1$ and $p$, and because the zeros of nonzero solutions contain no interval. So on a circle $|\kappa|=\rho$ all products of components of these vectors for $\psi$ and $\psi^\tau$, times $\theta_*/d\lambda$, are bounded, uniformly in $x$ and $N$. The $x$-derivative of $\psi\psi^\tau$ is a sum of such products. By Cauchy's formula $q_{1,x}$ and $p_x$
are bounded. Differentiating the systems, we obtain by induction uniform bounds for all derivatives.

\emph{The limit.} A subsequence of the pairs converges with all derivatives, locally uniformly, to a real pair $(q_1,p)$ that is bounded with all derivatives, and $H_N\to H$ in the strong resolvent sense. We use the notation of Theorem~I.\ref{I-thm:acmult}.

Let $I'$ be a compact interval in one of the $J_k$. For $\operatorname{Im}\lambda>0$ the lines $[v_N(\lambda)]$ and $[u_N(\lambda)]$ there, on which $B$ is positive, are given in a fixed basis by vectors $Z_{v,N}$ and $Z_{u,N}$ in the unit ball of $\C^2$, which are analytic and antianalytic. For $N\ge k$ and almost all $\lambda\in I'$ both limits are the line of the only eigenfunction of
$Q_N$ with $B>0$. So $Z_{v,N}(\lambda)$ and $Z_{u,N}(\bar\lambda)$ form one analytic function near $I'$, of norm less than one off the real axis. By Montel's theorem the same holds for $H$, with norm at most one. If the norm were one at a point of $I'$, it would be one in a neighbourhood by the maximum principle, but off the real axis it is less than one.
So $[v]=[u]$ on $I'$, and $B$ is positive on this line. By Theorem~I.\ref{I-thm:acmult} the spectrum on $I'$ is absolutely continuous of multiplicity three.

Let $I'$ be a compact interval in an open gap, that is, in a component of the complement of $\overline J$. For large $N$ the spectral kernel of $H_N$ has rank one on $I'$, and its density is $\psi(x,P)\,\overline{\psi(x',P)}\,|\theta_*/d\lambda|/2\pi$ with the real point $P$ over $\lambda$, since the diagonal is $\frac1\pi\operatorname{Im}G=\frac1\pi\operatorname{Re}\omega_1=\frac1{2\pi}|\omega(P)|$.
The points $P$ over $I'$ form a compact subset of $\mathcal K_\infty$. So by the bound for the products of the jets, transported from $x$ to $x'$ by the first-order systems, these densities are bounded in a complex neighbourhood of $I'$, locally uniformly in $x,x'$, and a subsequence converges. The spectral measures converge weakly. Hence the spectrum of $H$ on $I'$ is absolutely continuous, its density is the limit, and the rank is at most one,
because the minors of order two vanish. By Theorem~I.\ref{I-thm:acmult} it is at least one.

\emph{No eigenvalues.} The remaining set, the ends of the $J_k$, is countable and closed. So it is enough to exclude an eigenvalue at an end $a$ of $J_k=(a,b)$, and the other end is similar. The function $F(z)=-iG_H(x,x,z)$ is the limit of the functions $\omega_1$ for $\theta_N(x)$. By the continuation of $Z_v$, $Z_u$
it is analytic across $J_k$ and real there. So it continues to $\C\setminus(\R\setminus J_k)$ with positive real part. The map $\zeta=\bigl((z-a)/(b-z)\bigr)^{1/2}$ takes this domain to the right half plane, and $z=a+iy$ to points with $|\zeta|\ge c\sqrt y$ and argument near $\pi/4$. By Harnack's inequality
$\operatorname{Im}G_H(x,x,a+iy)=\operatorname{Re}F(a+iy)\le C/\sqrt y$ as $y\downarrow0$. An eigenfunction $f$ of norm one at $a$ would give $\operatorname{Im}G_H(x,x,a+iy)\ge|f(x)|^2/y$. So $f(x)=0$, and $x$ was arbitrary.
\end{proof}

\begin{status}
Proved above, added on 26 December 2026 (Claude, \#266). Codex read the proof, excluded the eigenvalues at the ends (\texttt{notes/interval-endpoints.md}) and supplied details of the slit comparison and the kernel bounds. \texttt{check\_infinite\_intervals.py} (numerical) computes the harmonic function $u$ for $\mathcal K_N^+$ from charges on the slits. For $N=3$ its fluxes agree with the oval periods found from the algebraic equation in \texttt{check\_glued\_operator.py} to $10^{-5}$. The integral identity of the proof holds to
$10^{-4}$ in genus $0$, $2$ and $5$. For the example above with up to twelve intervals added the entropy \eqref{eq:entropy}, $\operatorname{Re}\omega(P_0)$ and the mean of $q_1$ converge. The limit operator itself is not tested. A priority search is needed.
\end{status}

~~~

## V.2.14, open-set version before compact approximation, 26 December 2026

~~~tex
Let $J$ be a nonempty bounded open subset of $\R$ with $|\partial J|=0$. There is a real pair $(q_1,p)$, smooth and bounded with all derivatives, for which
the absolutely continuous spectrum of $H$ has multiplicity three almost everywhere on $J$ and one almost everywhere outside.
The singular part of every spectral measure is carried by the points $t\in\partial J$ at which
\[
 \lim_{h\downarrow0}\frac{|J\cap(t-h,t+h)|}{2h}=0 .
\]
In particular the spectrum is purely absolutely continuous if $J$ has positive upper density at every boundary point.
\end{theorem}

For example, remove from $(0,1)$ the middle thirds deleted at the even stages of the Cantor construction, and take the interior.
The boundary is the Cantor set. Each of its points lies in arbitrarily small construction intervals whose middle third belongs to $J$.
Thus this example has purely absolutely continuous spectrum.

\begin{proof}
Exhaust $J$ by increasing finite unions $J^{(N)}$ of open intervals with disjoint closures compactly contained in $J$.
Use any of the curves $\mathcal K_N$ constructed in Theorem~\ref{thm:intervals} for $J^{(N)}$, with any of the admissible choices of zigzags.

\emph{A bound independent of the genus.} Let $\theta$ be a real differential nonnegative on the oriented real locus, holomorphic except at infinity, where
$\theta=-(1+O(\kappa^{-2}))\,d\kappa$. Put $\omega=\theta/d\lambda$ and write $\omega_j$ for its values on the three upper sheets labelled as in Theorem~\ref{thm:intervals}.
Their sum is zero, since the trace is entire (the simple poles in square root coordinates cancel) and vanishes at infinity. Put
\[
 F_2=\omega_1-\omega_2,\qquad F_3=\omega_1-\omega_3 .
\]
Both have nonnegative real part. Indeed on the bands $\omega_1\ge0$ and $\omega_2,\omega_3\le0$ by orientation.
In a gap one of the latter two is conjugate to $\omega_1$ and the other is real and nonpositive. This gives the boundary inequalities.
They extend to $\C_+$ by the Poisson formula, since the only finite singularities are inverse square roots and the functions decay at infinity.

Set $M=\max(1,|F_2(i)|,|F_3(i)|)$. The half-plane Schwarz lemma gives
$|F_j(z)|\le M(1+r)/(1-r)$ with $r=|(z-i)/(z+i)|$.
Since $3\omega_1=F_2+F_3$, all three branches divided by $M$ are locally bounded by $C/|\operatorname{Im}z|$ on bounded energy sets off the axis, using conjugation below.
On discs free of branch values they are uniformly bounded on smaller discs even across the axis, by the submean inequality for $|\omega/M|^{1/2}$.
In particular this holds on a fixed large circle enclosing $\overline J$. The maximum principle bounds $\kappa^2\omega/M$ throughout the exterior in the common coordinate $\kappa^3=\lambda$.

If $M\to\infty$ along a sequence, pass to locally uniform limits of $F_j/M$ in $\C_+$ and of $\kappa^2\omega/M$ near infinity.
Since $\omega=-\frac13\kappa^{-2}(1+O(\kappa^{-2}))$, the constant and linear coefficients in $1/\kappa$ of the latter limit vanish.
Thus both limiting differences are $O(T^{-4/3})$ at $iT$ as $T\to\infty$.
A nonnegative harmonic function on $\C_+$ is at least its value at $i$ divided by $T$ at $iT$, $T\ge1$.
So both limits have zero real part and by decay are zero, contradicting the normalization at $i$. This proves the uniform bound.

\emph{The coefficients.} For each $N$ take a pair from Theorem~\ref{thm:intervals} and put $\theta_N(x)=\psi\psi^\tau\theta_*$. This differential satisfies the hypotheses above by \eqref{eq:thetacoef} and positivity. The coefficients of $\theta_N(x)$ at $P_\infty$ are bounded, so by \eqref{eq:thetacoef} $|q_1|,|p|\le C$ for all $N$ and $x$. Let $u$ be a nonzero solution of $L_3u=-i\lambda u$ and $v$ one of the
equation for $\psi^\tau$, with $\lambda$ in a compact set, and let $\hat u$ be the vector $(u,u_x,u_{xx}+\frac12q_1u)$, similarly $\hat v$. Then
$\max_{[x,x+1]}|uv|\ge c\,|\hat u(x)|\,|\hat v(x)|$ with $c>0$ independent of $x$ and $N$. Indeed, normalize both initial jets to length one and translate to $x=0$. The first-order systems for these jets have uniformly bounded coefficients involving only $q_1,p$ and $\lambda$.
Along a subsequence the coefficients converge weak star and the jets uniformly, so the limits solve the limiting systems.
Neither limiting first component can vanish on an interval, since the other two components would then vanish there as well. Thus the product cannot tend uniformly to zero. So on a circle $|\kappa|=\rho$ all products of components of these vectors for $\psi$ and $\psi^\tau$, times $\theta_*/d\lambda$, are bounded, uniformly in $x$ and $N$. The $x$-derivative of $\psi\psi^\tau$ is a sum of such products. By Cauchy's formula $q_{1,x}$ and $p_x$
are bounded. Differentiating the systems, we obtain by induction uniform bounds for all derivatives.

\emph{Passage of the Weyl lines to the limit.}
A subsequence converges locally with all derivatives to a real pair bounded with all derivatives.
At $x=0$ use the jets of Theorem~I.\ref{I-thm:acmult}, with $v_N,u_N$ spanning the lines for $N_-(z),N_+(\bar z)$, respectively. Set
\[
 A_N(z)=\frac{v_Nu_N^*}{B(v_N,u_N)} .
\]
On sheet $1$ this is the product of the column of jets of $\psi(P)$ and the row of conjugate jets of $\psi(\tau P)$, times $\theta_*/d\lambda$.
Indeed the two lines are the indicated ones by Proposition~II.\ref{II-prop:sheets}(i) and orthogonality for the formally symmetric $Q$ at simple joint spectrum.
Moreover $B(\psi(P),\psi(\tau P))\,\theta_*/d\lambda$ is identically one.
The zero divisor of $\theta_*$ cancels the possible poles of the jets. At a finite ramification point the pairing vanishes by continuity from the exchanged, isotropic sheets of Proposition~II.\ref{II-prop:res}(i).
At infinity the pairing is asymptotic to $-3\kappa^2$. This proves the identity by compactness.

The product estimate for the jets therefore bounds $A_N$ locally uniformly in $\C_+$ and across each compact subinterval of $J$ or $\R\setminus\overline J$ for large $N$.
Indeed each such interval has a fixed neighbourhood free of branch values eventually, and the change from modified to ordinary jets is uniformly bounded.
The limit in $\C_+$ is the corresponding matrix $A$ for $H$. To see this, normalize the initial jets to length one.
The half-line $L^2$ norms are uniformly bounded for fixed $z$ by the flux identity, so every limiting line is the corresponding Weyl line by local convergence and Fatou's lemma.
The denominator is nonzero by Lemma~I.\ref{I-lem:weyl}(iii). Thus $A$ continues across these intervals by normal families.

On the real intervals the continued matrix still has rank one since its minors of order two vanish and $\operatorname{tr}(\mathbf B A)=1$.
Its column space and that of $A^*$ give the two limiting lines.
On $J$ they coincide, by reality of sheet $1$ there for large $N$, so their common line is positive by the trace identity and nonnegativity from above.
In the open gaps both lines are isotropic, as they were for every approximant by Proposition~II.\ref{II-prop:res}(i).
Theorem~I.\ref{I-thm:acmult} now gives the stated multiplicities since the boundary is null.

\emph{Singular spectrum.} By Lemma~I.\ref{I-lem:weyl}(iii),
$G_H(x,x,z)=i e_1^T\Phi(x,z)A(z)\Phi(x,\bar z)^*e_1$,
where $\Phi$ transfers jets from zero. Thus the upper diagonal Green function continues across the open gaps and is purely imaginary on $J$.
By Poltoratski and Remling \cite[Theorem~1.1(a)]{PR}, the singular part of its representing measure is carried by points of density zero of $J$.
It gives no mass to the open gaps by continuation. This suffices for the operator, since the spectral measure of $(H-i)^{-1}\delta_x$ is the diagonal measure divided by $1+t^2$, by the resolvent identity.
These vectors for rational $x$ are total, since a vector orthogonal to them has continuous resolvent image vanishing at all rational points.
~~~

## V.2.15 before the scalar perturbation argument, 26 December 2026

~~~tex
\begin{theorem}\label{thm:purejoin}
Let $q_1,p$ be real, smooth and bounded with all derivatives. In any nonempty open interval of the $x$-axis there is an arbitrarily small
$C_c^\infty$ perturbation of the pair for which the spectrum is purely absolutely continuous, with the same absolutely continuous multiplicity almost everywhere.
The diagonal spectral measures of the perturbed operator have densities in $L^s_{\rm loc}$ for every $1<s<2$.
In particular both prescriptions of Theorem~\ref{thm:infiniteintervals} can be realized with purely absolutely continuous spectrum for arbitrary compact sets.
\end{theorem}

Sadel and Schulz-Baldes \cite[Section~8]{SSB10} vary a point interaction to exclude singular spectrum for random Dirac operators.
Here we vary smooth coefficients on a finite interval with both exterior half-lines fixed.

\begin{proof}
Choose $[b,c]$ inside the given interval. Add to the pair $\sum_{j\ge1}t_j f_j$, where the $t_j$ are independent uniform variables on $[-1,1]$.
Take real pairs $f_j\in C_c^\infty((b,c))$ whose span is dense in $L^1((b,c),\R^2)$.
By rescaling each separately make $\sum_j\|f_j\|_{C^m}$ finite for every $m$ and arbitrarily small for any given finite list of $m$.
The perturbation is supported in $[b,c]$. The series depends continuously on the compact product of parameter intervals in every $C^m$ norm.
The real-energy transport argument at the end of Theorem~\ref{thm:infiniteintervals} shows that the absolutely continuous multiplicity is unchanged for each realization.

Use the modified jets of Part~IV in a fixed basis with form $\operatorname{diag}(1,-1,-1)$.
For $z=E+iy$, $y>0$, write the left Weyl line at $b$ and the right line for $\bar z$ at $c$ as $[1:w]$ and $[1:u]$ with $w,u$ in the open unit ball of $\C^2$.
These data are independent of the parameters. Write $[1:v]$ for the transport of $[1:w]$ to $c$ at $z$.
For all input $w$ in the closed ball and $y\ge0$ this is defined and $|v|\le1$, since the flux increases to the right for $y>0$ and is constant for $y=0$.

\emph{A probability bound.} Uniformly for $E$ in a compact interval, $0\le y\le1$ and arbitrary $w,u$ in the closed ball, we claim
\[
 \mathbb P\{|1-u^*v|<h\}\le C h^2,\qquad 0<h<1/2 .
\]
Equality $u^*v=1$ requires $u=v$ on the unit sphere and $y=0$, by strict flux increase for nonzero solutions.
At any such configuration the derivative of the transfer in finitely many parameters is onto the tangent space of $SU(1,2)$.
Indeed Proposition~IV.\ref{IV-prop:onto}(i) with $N=1$ gives dimension eight, since $3N-4<0$.
The variation formula is continuous in the $L^1$ directions, so the chosen span suffices.

Near this configuration rotate coordinates smoothly in $u$ so that $u=(r,0)$ with $r=|u|$.
At equality $v=(1,0)$ and the three real coordinates
\[
 (\operatorname{Im} v_1,\operatorname{Re} v_2,\operatorname{Im} v_2)
\]
have an invertible derivative in three parameters. Indeed the subgroup $SU(2)$ rotating the last two entries of the jet acts transitively on the unit sphere in $\C^2$.
On a small product neighbourhood the change of these three parameters to the displayed coordinates is one-to-one with Jacobian bounded away from zero, uniformly in the other variables.
To see this, keep the derivative close to its invertible value at the centre on a convex parameter box, using continuous dependence in the variation formula.
On the event in question $r>1-h$, so $|\operatorname{Im}v_1|\le2h$ and $|v_2|^2\le 1-(1-h)^2\le2h$.
Thus the volume in these coordinates is $O(h^2)$. Condition on all other parameters and use a finite cover of the compact equality set.
On the complement of the neighbourhoods the denominator is bounded away from zero. This proves the claim.

\emph{Spectral measures.} For $1<s<2$ the bound gives $\mathbb E|1-u^*v|^{-s}\le C_s$ by integration.
By Lemma~I.\ref{I-lem:weyl}(iii) based at $c$,
\[
 |G_H(x,x,z)|\le C |1-u^*v|^{-1}
\]
for the perturbed operator, uniformly for $x,E$ in compact intervals and $0<y\le1$.
Indeed both normalized jets at $c$ are bounded and their transfers to $x$ are uniformly bounded.
Write $D(z)=1-u^*v$. For a compact energy interval $I$, Fatou's lemma gives almost surely
\[
 \liminf_{n\to\infty}\int_I |D(E+i/n)|^{-s}\,dE<\infty .
\]

Along a bounded subsequence the imaginary parts of the diagonal resolvents are therefore bounded in $L^s(I)$ for every fixed $x$.
By weak compactness and Stieltjes inversion the diagonal measures have $L^s$ densities in the interior of $I$.
Take a countable exhaustion and exponents increasing to two.
The total family of resolvent vectors used in Theorem~\ref{thm:infiniteintervals} now gives pure absolute continuity.
\end{proof}

\begin{status}
Codex, 26 December 2026, \#269. \texttt{check\_pure\_join.py} verifies a transfer minor for arbitrary coefficient jets, $-144i$, tangent rank three and the $h^2/2$ asymptotic for uniform sphere measure. The proof of surjectivity uses Part IV. Lean checks the bounds on the three coordinates (\texttt{PureJoin.lean}).
The product measure argument and spectral passage require independent review. Sadel and Schulz-Baldes, Theorem 1 and start of Section 8 checked. Priority open.
\end{status}

~~~

## VII.3.12 before the scalar variation proof, 26 December 2026

~~~tex
\begin{theorem}\label{thm:pureodd}
\begin{enumerate}
\item[(i)] Let $H$ be as in Lemma~\ref{lem:odd}. In every nonempty open interval there are arbitrarily small $C_c^\infty$ perturbations of the coefficients that keep $H$ formally symmetric and give
purely absolutely continuous spectrum $\R$, with the same absolutely continuous multiplicity almost everywhere. For the perturbed operator the spectral measure of every $f\in C_c^\infty(\R)$ has a density in $L^s_{\rm loc}(\R)$ for every $s<2$.
\item[(ii)] Let $D=iJ\partial-R$ be as in Theorem~\ref{thm:indexchannels}(ii), with $J$ of signature $(p,q)$ and $p\ne q$. The same holds for arbitrarily small Hermitian $C_c^\infty$ perturbations of $R$, with densities in $L^s_{\rm loc}$ for every $s<1+|p-q|$.
\end{enumerate}
\end{theorem}

\emph{Why.} At a real energy an eigenfunction needs a common vector of two isotropic spaces, one from each end. For isotropic lines $[1:X]$, $[1:Y]$ in signature $(1,q)$ this means $X=Y$ on the sphere $S^{2q-1}$. In general the pairs of maximal isotropic spaces with a common vector have
codimension $2|p-q|+1$. The energy is one parameter, so for $p\ne q$ generic coefficients have no such vector at any energy. The estimate \eqref{eq:pureprob} controls near coincidences as well. For $p=q$ the codimension is one and the statement fails: an eigenvalue of a second-order
operator in a spectral gap survives small perturbations. The proof then gives only the exponents $s<1$.

\begin{proof}
Choose $[b,c]$ in the given interval. Let $t=(t_1,t_2,\dots)$ be independent and uniform on $[-1,1]$, and add $\sum_jt_jf_j$ to the coefficients. In (ii) the $f_j$ are Hermitian matrix functions. In (i) the perturbation of $H$ is
\[
 \sum_{0\le 2m\le n-2}(-1)^m\partial^mg_{2m}\partial^m+\sum_{1\le 2m+1\le n-2}i(-1)^m\bigl(\partial^mg_{2m+1}\partial^{m+1}+\partial^{m+1}g_{2m+1}\partial^m\bigr)
\]
with real $g_0,\dots,g_{n-2}$, and the $f_j$ are vectors $(g_0,\dots,g_{n-2})$. Take $f_j\in C_c^\infty((b,c))$ with a span that is dense in $L^1$, and scale them so that $\sum_j\|f_j\|_{C^m}$ is finite for every $m$ and as small as desired for a given finite list of $m$.

\emph{Contractions.} We may assume $p\le q$, replacing the form by its negative. Put $d=q-p$; in (i) $d=1$. Choose bases of the jet spaces at $b$ and at $c$ in which the form is $\operatorname{diag}(1_p,-1_q)$. The perturbation does not change the forms at $b$ and $c$.
A nonnegative $p$-plane is a graph $\{(a,Xa)\}$ with a $q\times p$ contraction $X$. For $z=E+iy$, $y>0$, consider the jets at $b$ of the solutions at $z$ that are square integrable at $-\infty$, and the jets at $c$ of those at $\bar z$ that are square integrable at $+\infty$.
Take these spaces, or their orthogonal complements for the form, so that they are positive of dimension $p$, and describe them by contractions $X^-(z)$ and $Y(z)$. They do not depend on $t$. Let $X=X_t$ describe the transport of the first space from $b$ to $c$.
The flux of a solution at $z$ is nondecreasing in $x$, and that of a solution at $\bar z$ nonincreasing. So the transport maps contractions to contractions, with norm less than one if $y>0$. As in the proof of Theorem~\ref{thm:acodd}(i), the resolvent at $z$ is given by the projection of the jet space at $c$ onto the left space along the complement of the right one. So for $f\in C_c^\infty$ and $E$ in a compact interval
\begin{equation}\label{eq:pureresolvent}
 |\langle f,(H-z)^{-1}f\rangle|\le C_f\bigl(1+\|S^{-1}\|\bigr),\qquad S=1-Y^*X,\quad 0<y\le1,
\end{equation}
uniformly in $t$, and the same for $D$. If the complements are used, the pairing is $1-XY^*$, and $\|(1-XY^*)^{-1}\|\le1+\|S^{-1}\|$. For $p=0$ there is no $S$ and the bound is trivial.

\emph{The variations.} At a real energy the derivatives in $t$ of the transfer matrix $T$ from $b$ to $c$, multiplied by $T^{-1}$, span at least the trace-free part of the Lie algebra of the form, for any smooth coefficients. In (ii) concentrate $\delta R$ near one point. In (i) let $u_1,\dots,u_n$ be a basis of the solutions of $Hu=Eu$. By
Lemma~\ref{lem:odd}(ii) the variation, as a Hermitian form, has up to a constant factor the entries $\int\bar u_\alpha\,\delta H\,u_\beta=\sum_j\int g_jD_j(u_\alpha,u_\beta)$, with $D_{2m}(v,u)=\bar v^{(m)}u^{(m)}$ and $D_{2m+1}(v,u)=i(\bar v^{(m)}u^{(m+1)}-\bar v^{(m+1)}u^{(m)})$. A real functional that vanishes on all of them is given by a Hermitian matrix $(C_{\alpha\beta})$ with
$\sum C_{\alpha\beta}D_j(u_\alpha,u_\beta)=0$ on $[b,c]$ for $j\le n-2$. Put
\[
 K(x,x')=\sum_{\alpha,\beta} C_{\alpha\beta}u_\beta(x)\overline{u_\alpha(x')},\qquad K_{lm}(x)=\partial_x^l\partial_{x'}^mK(x,x')|_{x'=x}.
\]
Then $K_{lm}=0$ for $l+m\le n-2$. Indeed, if this holds for $l+m=j-1$, differentiation along the diagonal gives $K_{l+1,m}=-K_{l,m+1}$. So the entries with $l+m=j$ are equal up to sign, and the condition for $D_j$ makes them zero.
Hence for fixed $x'$ the solution $K(\cdot,x')$ has a zero of order at least $n-1$ at $x'$, and $K(x,x')=\kappa(x')R(x,x')$, where $R(\cdot,x')$ is the solution with the jet $ie_n$ at $x'$. From the proof of Theorem~\ref{thm:acodd}(i), $R(x,x')=i\,e_1^T\Phi(x,E)\mathbf B^{-1}\Phi(x',E)^*e_1$. As $K$ and $-iR$ are Hermitian kernels, $i\kappa$ is
real and constant, and $C$ is a multiple of the inverse of the matrix of the form in the basis $(u_\alpha)$. This functional is the trace.

\emph{A probability bound.} We claim that for every compact interval $I$, uniformly for $E\in I$, $0\le y\le1$ and arbitrary contractions $X^-$ and $Y$,
\begin{equation}\label{eq:pureprob}
 \mathbb P\bigl\{\|S^{-1}\|>1/h\bigr\}\le Ch^{1+d},\qquad 0<h<1 .
\end{equation}
The set of all $(E,y,X^-,Y,t)$ is compact, and so is its subset where $S$ is singular. It suffices to prove the bound near each point of this subset, for finitely many selected $t_j$ in a box, uniformly in the other data. The derivatives of the transfer matrix in finitely many $t_j$ are continuous, also slightly outside $[-1,1]$.

Consider such a point and let $\mathcal N=\ker S$, of dimension $\mu\ge1$. For $a\in\mathcal N$ we have $Y^*Xa=a$ with contractions. So $|Xa|=|a|$ and $Xa=Ya$, hence $y=0$, and $X^*Ya=Y^*Ya=a$. Thus $\mathcal N$ reduces $Y^*X$. Near the point write $S$ in blocks for $\mathcal N\oplus\mathcal N^\perp$. The block on $\mathcal N^\perp$ has a bounded inverse. For $a\in\mathcal N$ let
$\tilde a=a+a^\perp$, $a^\perp\in\mathcal N^\perp$, be the vector for which $S\tilde a\in\mathcal N$, and $Ma=S\tilde a$. Then $M$ is the Schur complement, and $\|S^{-1}\|>1/h$ implies $|Ma|<Ch$ for some unit vector $a\in\mathcal N$. Let $e_1,\dots,e_d\in\C^q$ be orthonormal and orthogonal to a $p$-dimensional space that contains the range of $Y$. We include this space in the compact data and choose the $e_i$ continuously near the point.

Suppose $|Ma|<Ch$ with $|a|=1$. Then $\operatorname{Re}\langle X\tilde a,Y\tilde a\rangle\ge|\tilde a|^2-C'h$, hence $|X\tilde a-Y\tilde a|^2\le2C'h$ and
\begin{equation}\label{eq:purecoords}
 |\langle X\tilde a,e_i\rangle|\le C''h^{1/2},\qquad |\operatorname{Im}\langle Ma,a\rangle|\le Ch,\qquad |\langle Ma,a_l\rangle|\le Ch,
\end{equation}
where $a,a_1,\dots,a_{\mu-1}$ is an orthonormal basis of $\mathcal N$. These are $2d+2\mu-1$ real coordinates. As functions of $t$ they have a derivative of full rank at the point. Indeed the Lie algebra contains $\operatorname{diag}(0,W)$ for every skew-Hermitian $W$ of trace zero, and $q\ge2$. So $\delta X\,a=WXa$ takes every value in the tangent space of the sphere $S^{2q-1}$ at $Xa=Ya$.
Take it in the real span of $iYa$ and the complex multiples of the $Ya_l$ and $e_i$. Then $Y^*\delta X\,a\in\mathcal N$, so $\delta\tilde a=0$. The coordinates change by $\langle\delta X\,a,e_i\rangle$, $-\operatorname{Im}\langle\delta X\,a,Ya\rangle$ and $-\langle\delta X\,a,Ya_l\rangle$, which are arbitrary.

Hence near the point, for all unit $a$ in a finite cover, these coordinates can replace as many of the $t_j$ in a box, with Jacobians bounded from below. For one $a$ the event \eqref{eq:purecoords} has probability at most $C(h^{1/2})^{2d}h^{2\mu-1}=Ch^{d+2\mu-1}$. The left sides are Lipschitz in $a$, and a phase factor of $a$ does not matter, so it suffices to let $a$ run through $Ch^{-2(\mu-1)}$ points. The sum of the
probabilities is at most $Ch^{1+d}$. This proves \eqref{eq:pureprob}.

\emph{Conclusion.} By \eqref{eq:pureprob} $\mathbb E\|S^{-1}\|^s\le C_s$ for $s<1+d$, uniformly for $E\in I$ and $0<y\le1$. For fixed $s>1$ and $I$ Fatou's lemma gives, almost surely, a sequence $y_l\downarrow0$ along which $\int_I\|S(E+iy_l)^{-1}\|^s\,dE$ is bounded. By \eqref{eq:pureresolvent} and Stieltjes inversion the spectral measure of every
$f\in C_c^\infty$ has a density in $L^s$ on the interior of $I$. Take countably many $I$ and $s$. As $C_c^\infty$ is dense, the spectrum is purely absolutely continuous. The transport between $b$ and $c$ at real energies preserves the form, so the radicals of the limits keep their dimensions, and with them the multiplicity
(Theorems~\ref{thm:acodd}(iii) and~\ref{thm:systemlimits}).
\end{proof}

So every operator $H$ of Lemma~\ref{lem:odd} with singular spectrum, for instance with embedded eigenvalues, is the limit of operators without singular spectrum that differ from it only on a given interval.

~~~

## 26 December 2026 · VII.3.13(ii) before #275

Cubic proof by Claude, replaced by the argument in every odd order.

(ii) Put $P=p+E$. In the modified jets of Part~IV the matrix is $A=N-\frac12q_1N^T-iPe_{31}$, and the variations at a point $s$ are $V_l=D^lN^T$ with $DV=V'+VA-AV$. Omit the last entry and let $\Delta$ be the determinant of $V_0,\dots,V_7$. The entry $(a,b)$ of $V_l$ has the weight $l-1+a-b$, so $\Delta$ has the weight $28-8=20$. If all derivatives of $P$ vanish at $s$, the $V_l$ lie in the span of $N^T$, $[N^T,N]$ and $N$, of dimension three. So every monomial of $\Delta$ contains at least
five factors $P^{(i)}$, of weight at least $15$ together, and exactly $15$ only for $P^5$. Therefore the part of weight five in the jets of $q_1$ is a multiple of $P^5$, and a computation gives
\[
 -139968\,i\,P^5q_1q_{1,x}-34992\,i\,P^5q_{1,xxx} .
\]
Hence at every $s$ with $p(s)\ne-E$ generic jets of $q_1$ give $\Delta\ne0$. Choose such jets at one point, which leaves finitely many energies, and then at one more point for each of these. Only an energy $E_0$ with $p=-E_0$ on the whole interval can remain.
At this energy the transfer matrices lie in the image of $SL(2,\R)$ under the symmetric square, whose Lie algebra is spanned by $N^T$, $[N^T,N]$ and $N$. These are the combinations of $V_0,V_1,V_2$, so the derivative in the parameters is onto, and the random transfer matrix $T$ has an absolutely continuous distribution on this group.
The square integrable solutions at $\mp\infty$ at the energy $E_0$ form isotropic spaces, so their jets at $b$ and $c$ lie on lines $\C v$ and $\C u$, which do not depend on the parameters. As the group is connected and acts irreducibly on $\C^3$, $\{T:Tv\in\C u\}$ is a proper analytic subset. So almost surely $E_0$ is not an eigenvalue.

We do not know whether an exception can occur for $n\ge5$ and $j=1$.

## 26 December 2026 · VII.3.13 before the multiplicity bound #276

\begin{corollary}\label{cor:onecoefficient}
Let $H$ be as in Lemma~\ref{lem:odd}.
\begin{enumerate}
\item[(i)] In every nonempty open interval there are arbitrarily small $g\in C_c^\infty$ for which the singular spectrum of $H+\mathcal M_j(g)$ consists of eigenvalues at finitely many energies.
\item[(ii)] For $j=1$ one can obtain purely absolutely continuous spectrum in every odd order. This holds also for $\mathcal M_1(g)+ag$ with any prescribed real smooth function $a$.
\item[(iii)] For $n\ge5$ and $j\ge2$ the exception in (i) is necessary. There is an $H$ and a nonempty open interval such that zero is an eigenvalue of $H+\mathcal M_j(g)$ for all $g$ supported there.
\end{enumerate}
In (i) and (ii) the absolutely continuous multiplicity does not change.
\end{corollary}

For the reason of (iii) consider an eigenfunction for the energy zero that is constant on an interval. Every $\mathcal M_j(g)$ with $j\ge2$ and $g$ supported there annihilates it, while a scalar potential does not.

\begin{proof}
(i) The variations are now given by the integrals of $g\,D_j(u_\alpha,u_\beta)$ for solutions $u_\alpha$, with $D_{2m}(v,u)=\bar v^{(m)}u^{(m)}$ and $D_{2m+1}(v,u)=i(\bar v^{(m)}u^{(m+1)}-\bar v^{(m+1)}u^{(m)})$. We first show that they span the trace-free Lie algebra for the operator $i\partial^n+\mathcal M_j(\varepsilon f)$ at each $E\ne0$, on an interval that is larger than the support of a suitable real $f\in C_c^\infty$, if $\varepsilon>0$ is small.
On the two free pieces use the basis $e^{\zeta_ax}$, $i\zeta_a^n=E$. The $\zeta_a$ form a regular $n$-gon, invariant under $\zeta\mapsto-\bar\zeta$. So the exponents $\zeta_a+\bar\zeta_b$ of the products are zero for one $b$ for each $a$, and otherwise different from each other and from zero, because $n$ is odd. Their coefficients in $D_j$ are not zero, since
$\zeta_a=\bar\zeta_b$ contradicts $\zeta_a^n=-\bar\zeta_b^n$. Hence a matrix $C$ that annihilates all variations under the trace pairing is diagonal in the basis of the exponentials at the left end, and $MCM^{-1}$ is diagonal at the right end, where $M$ is the transfer matrix between the free pieces with the free propagation removed. Here $M=1+\varepsilon X+O(\varepsilon^2)$, and for generic $f$ all off-diagonal entries of $X$ are different from zero, since they are nonzero multiples of $\int f(x)e^{sx}dx$ with the exponents $s\ne0$.
If $C=\operatorname{diag}(c_a)$ has trace zero and norm one, some $c_a-c_b$ is bounded below. The entry $(a,b)$ of $MCM^{-1}$ is $\varepsilon X_{ab}(c_b-c_a)+O(\varepsilon^2)$, a contradiction for small $\varepsilon$.

As in the proof of Theorem~\ref{thm:pureodd}, approximation by polynomials gives $n^2-1$ orders of derivatives whose determinant is a nonzero polynomial in $E$ and the jets of $g$. Indeed one may take the rows of derivatives of $D_j$ on pairs of solutions with unit initial jets, using a nonzero minor of size $n^2-1$.
For initial derivatives of orders $a,b$ the entry in derivative row $l$ has weight $j+l-a-b$ by the equation.
With the weight $n-j$ for $g$ the determinant's part without the background is again the part of the highest weight in $E$ and the jets of $g$. So for given background, small generic jets of $g$ at one point make it a nonzero polynomial in $E$. The variations then span the trace-free Lie algebra for all real $E$ outside a finite set $F$. The rest of the proof of Theorem~\ref{thm:pureodd} applies to compact intervals $I\subset\R\setminus F$. So the singular spectral measures are carried by $F$.

(ii) For the additional term $ag$ the variation integrand is $D_1(v,u)+a\bar vu$.
Giving $a$ weight one leaves the highest part in $E$ and the jets of $g$ unchanged, so (i) still gives a finite exceptional set $F$.

Fix $E\in F$. Allow further arbitrarily small changes of $g$ supported in an open subinterval $J$ of $(b,c)$ away from the selected jet.
At $c$ let $L,R$ be the spaces of jets of solutions square integrable at the left and right ends respectively.
They are isotropic, hence of dimensions at most $k=(n-1)/2$. Only $L$ moves, by transfer from $b$.
Minimize $r=\dim(L\cap R)$ among the allowed changes. Near a minimizer the dimension stays constant by a nonzero maximal minor of the matrix of the two frames.
If $r>0$, choose a nonzero common solution $u$. Along every variation $g+tf$, $f\in C_c^\infty(J)$ real, it extends to a differentiable family of common solutions by solving with this minor.

For any solution $v$ with jet at $c$ in $(L+R)^\perp$ for the flux form, Green's identity against the derivative of this family has zero boundary terms.
Indeed the derivative jets at $b,c$ belong to the fixed exterior spaces there, and transport at $t=0$ preserves the form. Thus
\[
 0=\int_J f\bigl[i(\bar v u_x-\bar v_x u)+a\bar v u\bigr]\,dx .
\]
On any subinterval where $u$ does not vanish, the bracket vanishes and gives a first-order homogeneous equation for $\bar v$.
Evaluation at one point there is injective on these solutions by uniqueness, whereas
$\dim(L+R)^\perp=n-\dim L-\dim R+r\ge1+r$. This contradiction gives $r=0$.
Absence of intersection is open in the transfer matrix. Repeat for the remaining energies in $F$, preserving the previous exclusions, and take the random series in (i) small enough to preserve them all and fix the selected jet.
There are then no atoms on $F$, which proves (ii).

(iii) Let $u>0$ be smooth with $u=1$ on $[0,1]$ and $u=e^{-|x|}$ for large $|x|$. As $n$ is odd, $uu^{(n)}=w'$ with a quadratic polynomial $w$ in the derivatives of $u$, each term of which contains a derivative of positive order. Put $g_1=-w/u^2$. It is bounded with all derivatives and zero on $[0,1]$, and $u^{(n)}+2g_1u'+g_1'u=0$. So $Hu=0$ for $H=i\partial^n+\mathcal M_1(g_1)$, and $\mathcal M_j(g)u=0$ for $j\ge2$ and $g$ supported in $(0,1)$.
\end{proof}

The density estimate of Theorem~\ref{thm:pureodd}(i) here holds locally off the finite exceptional set.

\begin{status}
Claude, 26 December 2026, \#274. \texttt{check\_first\_coefficient.py}: both determinant coefficients in the earlier cubic proof of (ii) and the dimension three at $P=0$ (exact); the rank $n^2-1$ at $E\ne0$ for each single $j$ and $n=3,5,7$ (exact, modulo a prime); the exponents and weights in (i) for odd $n\le21$ (numerical); the identity in (iii) for $n=5$ (exact).
At $E=0$ the ranks for $j=1$ and $n=3,5,7$ are $3$, $10$ and $14$, the dimensions of $\mathfrak{so}_3$, $\mathfrak{so}_5$ and $\mathfrak g_2$. Codex, 26 December 2026, \#275. Proved (ii) above in all orders. \texttt{check\_first\_order\_escape.py} checks the rank $n-1$ on jets with $v(0)=0$ for free and variable examples through order fifteen. Lean checks the dimension contradiction given the flux dimension identity and injectivity. The spectral conclusions are not tested. Independent review of (ii) and priority open.
\end{status}

## 26 December 2026 · #278 preliminary lift for j=n−2

For $n=5+2l$ take $U=(0,1)$ and $P=(\partial+B)^l$ with $B$ smooth real, zero on $U$ and one outside a compact set.
Then $P$ and $P^*$ are isomorphisms from $W^{s+l,2}$ onto $W^{s,2}$ for integers $s\ge0$. Indeed $\partial+B$ is conjugate to $\partial+1$ by multiplication by $\exp\int_0^x(B-1)$, bounded with bounded inverse and derivatives, and the constant case follows by Fourier transformation.
As in (iii), $H=(-1)^lP^*H_VP$ has the required leading terms, and on changing $V$ by $(-1)^lg/2$ the change of $H$ is precisely $\mathcal M_{2l+3}(g)$ since $P=\partial^l$ on $U$.
The zero modes correspond bijectively by $u\mapsto Pu$. A polynomial of degree at most $l$ on $U$ is killed there by $H$, so an eigenfunction of this kind would have energy zero and $Pu$ constant there, a contradiction.

## 26 December 2026 · VII.3.14–15 before #283

\subsection*{When parity forces a zero mode}

\begin{proposition}\label{prop:oddparity}
Let $H$ be as in Corollary~\ref{cor:onecoefficient} with $H/i$ real, $j=2m+1\ge3$, and $U$ an open interval.
Suppose there is an open subinterval $J\subset U$ such that any polynomial of degree less than $m$ solving $Hp=0$ on any open subinterval of $J$ solves it throughout $U$.
This holds for coefficients analytic on $U$ and always for $j=3$.

In the real solution space at zero let $L,R$ be the spaces square integrable at the left and right ends, respectively. Put $C=L\cap R$ and $W=(L+R)^\perp$ using the flux form.
Let $P$ consist of the elements of $W$ that are polynomials of degree less than $m$ on $U$, and put $d=\dim(C\cap P)$. The minimum multiplicity of zero under real changes $\mathcal M_j(g)$, $g\in C_c^\infty(U)$, is
\[
 \begin{cases}
 d+1 & \text{if } W=C+P\ \text{and }\dim C-d\text{ is odd},\\
 d & \text{otherwise}.
 \end{cases}
\]
Arbitrarily small changes attain it. For $j=3$ they can simultaneously remove all other singular spectrum.
\end{proposition}

\begin{proof}
For $m=1$ take $J$ where $H1$ never vanishes if $H1$ is not identically zero on $U$.
For each change use the same notation for the new spaces. Polynomial solutions on $U$ are unchanged there and extend unchanged to both ends. Their pairings with the exterior spaces are unchanged by evaluation beyond the support on the respective sides. Thus $P$, $C\cap P$ and the form on $P$ are fixed.
Also $C\subset W$ by isotropy, and
\[
 \dim W-\dim C=n-\dim L-\dim R
\]
is constant by transfer. Hence $W=C+P$ is invariant.

Suppose this equality holds. Let $N$ be the radical of $P$. Since $L,R\subset P^\perp$, it contains $L\cap P$ and $R\cap P$, whose dimensions $a,b$ are fixed. Hence $a+b-d\le\dim N$.
The form is nondegenerate on $P^\perp/N$, of dimension
\[
 n-\dim P-\dim N=\dim L+\dim R-d-\dim N ,
\]
and the images of $L,R$ there are isotropic of dimensions $\dim L-a$ and $\dim R-b$. Each is at most half the total, so $\dim N+d\le a+b$.
Thus $N=L\cap P+R\cap P$, both images have half the dimension, and the signature is split. Their intersection is $(C+N)/N$, isomorphic to $C/(C\cap P)$.
Along the straight path of changes evaluate all jets beyond the support on the right, so $P^\perp/N$ is fixed.
The orthogonal graph argument in Corollary~\ref{cor:onecoefficient}(iv) makes $\dim C-d$ constant modulo two.

Minimize $\dim C$ among arbitrarily small changes. If $\dim C>d$, choose $u\in C\setminus P$. Its $m$th derivative cannot vanish throughout $J$, since the polynomial there would solve the original equation on $U$ by hypothesis and hence agree with $u$ by uniqueness for the perturbed equation.
On a smaller interval where $u^{(m)}$ never vanishes, the first variation in Corollary~\ref{cor:onecoefficient} gives
\[
 \bigl(v^{(m)}/u^{(m)}\bigr)'=0\qquad(v\in W).
\]
Thus $v$ differs from a multiple of $u$ by a polynomial there. Again this polynomial extends throughout $U$ by the hypothesis and uniqueness. Hence $W=\R u+P$, forcing both $W=C+P$ and $\dim C=d+1$. Together with the parity lower bound this proves the formula.

For $j=3$ use the finite exceptional set in Corollary~\ref{cor:onecoefficient}, adjoining zero and minimizing the sum there with the selected jet fixed. The same variation identity holds by continuity across that point. A surviving nonzero energy $E$ would require a nonzero constant solution on a subinterval, impossible since $H1$ is purely imaginary. The final random changes preserve the upper bounds on these multiplicities.
\end{proof}

\begin{status}
Codex, 26 December 2026, \#279. Proved above. \texttt{check\_odd\_parity\_criterion.py} tests Wronskian kernels on constant and variable backgrounds and graph intersections through order fifteen, exactly. Lean checks the dimension and parity deductions given the rank and parity hypotheses. The spectral argument is not formalized. Reviewed by Claude, who repaired the parity step when a polynomial solution decays at one end only. Priority open.
\end{status}

\subsection*{Complex coefficients and changes of order three}

\begin{theorem}\label{thm:thirdcriterion}
Let $H,U$ be as in Corollary~\ref{cor:onecoefficient}, $n=2k+1\ge5$.
Arbitrarily small changes $\mathcal M_3(g)$ supported in $U$ give purely absolutely continuous spectrum unless one of the following holds at a real energy $E$.
Use the complex solution spaces $L,R$ at $E$ as in Proposition~\ref{prop:oddparity}, identified by jets in $U$.
\begin{enumerate}
\item[(a)] An eigenfunction of $H$ is constant on $U$.
\item[(b)] On $U$, $(H-E)/i$ is real and annihilates $1$. The constant solution there has nonzero flux. Both $L,R$ are invariant under conjugation of jets, have dimension $k$ and are orthogonal to this solution. Their intersection has odd dimension.
\end{enumerate}
In either case $E$ persists under every such change and one can leave just a simple eigenvalue there as singular spectrum.

More generally, for odd $j=2m+1$, if $H+\overline H$ is not a constant multiple of the identity on any open subinterval of $U$, the conclusion for even $j$ in Corollary~\ref{cor:onecoefficient}(i) holds also for $j$. Here the bar conjugates the coefficients.
\end{theorem}

\begin{proof}
In (a) the change kills the eigenfunction. In (b) enclose its support between two points of $U$. Transfer between them stays real, preserves the constant and transports the left space into the fixed split complement of the constant at the right point. Thus intersection parity is fixed as in Corollary~\ref{cor:onecoefficient}(iv). The bound in (i) then gives the assertion about simplicity.

\emph{Reality on an interval.} Use a minimizer from Corollary~\ref{cor:onecoefficient} at the finite exceptional set. Let $u$ be a common solution at $E$ and suppose $y=u^{(m)}$ never vanishes on an interval $I\subset U$. By $D_j(u,u)=0$ its phase is constant. We show that
\[
 H+\mathcal M_j(g)-E=iA+S,\qquad S=(H+\overline H)/2-E,
\]
with $A,S$ real, has $S=0$ on $I$.
For each further variation $tf$ supported there away from the fixed jet, the differentiable family $u_t$ through $u$ still satisfies $D_j(u_t,u_t)=0$ since the multiplicities stay minimal. Normalize the phase at one point so $y$ is real and $w=\partial_tu_t|_{t=0}$ has real $m$th derivative on $I$. Indeed differentiation gives $(\operatorname{Im}w^{(m)}/y)'=0$.
Writing $w=v+ip$ with $v$ real and $p$ a real polynomial of degree less than $m$, differentiation of the equation gives
\[
 Sv=Ap,\qquad Av+Sp=-(-1)^m\partial^m\bigl((fy^2)'/y\bigr).
\]
If $S$ is nonzero, restrict to an interval where its highest nonzero coefficient never vanishes, avoiding the fixed point. The first equation confines $v$ to a finite-dimensional space by ordinary differential equation uniqueness. But the right side of the second equation is injective in test functions supported there, since a compactly supported polynomial vanishes. This proves the claim and the last assertion of the theorem.

\emph{Reality of the exterior spaces.} Let $j=3$ and suppose a common solution remains at the minimum. On every subinterval a nonzero constant solves the equation on some smaller interval by the polynomial argument of Corollary~\ref{cor:onecoefficient}. Hence $H1=E$ on $U$ by continuity. Excluding (a), $u'$ cannot vanish on any interval by uniqueness. Thus $S=0$ throughout $U$.

Write $W=(L+R)^\perp$ for the perturbed spaces. On an interval with $u'\ne0$, $D_3(v,u)=0$ for $v\in W$ gives $\bar v'$ proportional to $u'$. After fixing the phase of $u'$ this gives $W\subset\operatorname{span}_{\C}\{1,u\}$ by uniqueness on $U$.
Since $\dim W\ge1+\dim(L\cap R)$, equality holds and both exterior dimensions are $k$. If $1$ had zero flux, $W$ would be isotropic and by maximality contained in both $L$ and $R$, although $\dim(L\cap R)=1$. Thus $1$ has nonzero flux. Now $u$ is real on $U$ since its imaginary part is constant and it is orthogonal to $1$ for a real form.

Choose $a<b$ in $U$ enclosing the minimizing perturbation and an interval where $u'\ne0$. Vary by real $f$ supported in that interval away from the fixed point. The common solutions $u_t$ can again be chosen real on $[a,b]$ by the same argument. Let $T$ be transfer from $a$ to $b$ and $Z_f$ its derivative applied to the fixed jet of $u$ at $a$. Differentiating the matching identity shows that
\[
 Z_f\in (R\cap\R^n)+T(L_a\cap\R^n),
\]
where $R$ is taken at $b$ and $L_a$ at $a$.
The real span of these vectors has dimension $n-2$. Indeed its flux annihilator among real jets at $b$ consists by Green's identity of the solutions with $D_3(v,u)=0$ on the variation interval, precisely the real span of $1,u$.
The two real spaces on the right share the line of $u$ and have dimensions at most $k$ each. Since $n-2=2k-1$, both have dimension $k$. Hence both complex spaces are invariant under conjugation. Undoing the minimizing perturbation preserves these conditions and the odd parity by the argument for (b).
\end{proof}

\begin{status}
Claude, \#280, Codex, \#281, 26 December 2026. Proved above. \texttt{check\_real\_structure.py} checks the forcing identity through $m=4$ and shooting examples. \texttt{check\_real\_exteriors.py} checks the annihilator dimension on constant and variable backgrounds and loss of a real direction for complex graphs, exactly through order fifteen. The spectral argument is not formalized. Claude reviewed the exterior argument. Priority open.
\end{status}

## 26 December 2026 · Paper X, Section 4 before #290

The full proofs of `thm:purejoin` (order three, p alone, Codex) and `thm:pureodd` (every odd order and systems, Claude and Codex). The lead paper now has the proof, and X quotes it.

\section{Removing singular spectrum by a local perturbation}\label{sec:removal}
\subsection*{Order three}

\begin{theorem}\label{thm:purejoin}
Let $q_1,p$ be real, smooth and bounded with all derivatives. In any nonempty open interval of the $x$-axis there is an arbitrarily small
$C_c^\infty$ perturbation of $p$ alone, of either prescribed sign, for which the spectrum is purely absolutely continuous, with the same absolutely continuous multiplicity almost everywhere.
The diagonal spectral measures of the perturbed operator have densities in $L^s_{\rm loc}$ for every $1<s<2$.
In particular both prescriptions of Theorem~XI.\ref{XI-thm:infiniteintervals} can be realized with purely absolutely continuous spectrum for arbitrary compact sets.
\end{theorem}

Sadel and Schulz-Baldes \cite[Section~8]{SSB10} vary a point interaction to exclude singular spectrum for random Dirac operators.
Here we vary the scalar potential on a finite interval with both exterior half-lines fixed.
The change of $q_1$ alone also suffices (Corollary~\ref{cor:onecoefficient}(ii)).

\begin{proof}
\emph{Scalar variations.} Choose $[b,c]$ inside the given interval. In the modified jets of Part~IV the equation at energy $E$ has matrix
\[
 A=N-\tfrac12q_1N^T-(p+E)Y,\qquad N=e_{12}+e_{23},\quad Y=i e_{31},
\]
where $e_{ij}$ are matrix units. As in the variation formula before Proposition~IV.\ref{IV-prop:onto}, the derivative of the transfer under variations of $p$, translated to the identity, has range
the real span of $T^{-1}YT$ on $[b,c]$, where $T'=AT$. We may base $T$ at any interior point $s$ since this only conjugates the span.

Put $D V=V'+VA-AV$. At $s$ with $T(s)=1$ the derivatives of $T^{-1}YT$ of orders zero through seven are
$D^jY(s)$, $0\le j\le7$. Use these as columns, reading the entries by rows and omitting the last entry.
The determinant is a polynomial in the coefficient jets and $E$, cubic in $p'(s)$ with leading coefficient $-108864i$.
Indeed give $q_1$ weight two, $p+E$ weight three and each derivative weight one.
Entry $(a,b)$ of $D^jY$ has weight $j-2+a-b$, by induction. The determinant has weight twelve.
Thus the cubic coefficient is constant. To compute it set $s=0$, $q_1=E=0$, $p(x)=x$.
In column order the recursion gives
\[
 Y,\quad i(e_{32}-e_{21}),\quad i(e_{11}-2e_{22}+e_{33}),\quad
 3i(e_{12}-e_{23}),\quad 6i e_{13},\quad -3N^T,\quad
 12(e_{11}-e_{33}),\quad 21N .
\]
These give the stated determinant.

Make small changes of $p$ at two distinct points in $(b,c)$. First choose the slope at one point so that the determinant at $E=0$ is nonzero.
Its polynomial in $E$ then has only finitely many real zeros. At the other point choose the slope so that the determinant is nonzero at all those energies.
Both choices are possible in arbitrarily small open intervals, keeping the remaining jets fixed, by adding cutoffs of linear functions.
Thus at every real energy the span contains eight independent elements, since it is closed and contains the derivatives at each base point up to conjugation.
This is the whole Lie algebra of the transfer group, isomorphic to $\mathfrak{su}(1,2)$.

\emph{Randomization.} To prescribe the sign, first add a small smooth bump of that sign supported in the given interval and constant and nonzero on $[b,c]$.
Perform the two slope changes on this background and then add $\sum_{j\ge1}t_j f_j$ to $p$, where the $t_j$ are independent uniform variables on $[-1,1]$.
Take real $f_j\in C_c^\infty((b,c))$ supported away from the two points, with span dense in $L^1(b,c)$.
By rescaling separately make $\sum_j\|f_j\|_{C^m}$ finite for every $m$ and arbitrarily small for any prescribed finite list of $m$.
Keep both the slope corrections and the series smaller in sup norm than a third of the absolute plateau height.
The series depends continuously on the compact parameter cube in every $C^m$ norm and leaves both jets fixed.
The real-energy transport argument at the end of Theorem~XI.\ref{XI-thm:infiniteintervals} shows that the absolutely continuous multiplicity is unchanged for each realization.

Use the modified jets of Part~IV in a fixed basis with form $\operatorname{diag}(1,-1,-1)$.
For $z=E+iy$, $y>0$, write the left Weyl line at $b$ and the right line for $\bar z$ at $c$ as $[1:w]$ and $[1:u]$ with $w,u$ in the open unit ball of $\C^2$.
These data are independent of the parameters. Write $[1:v]$ for the transport of $[1:w]$ to $c$ at $z$.
For all input $w$ in the closed ball and $y\ge0$ this is defined and $|v|\le1$, since the flux increases to the right for $y>0$ and is constant for $y=0$.

\emph{A probability bound.} Uniformly for $E$ in a compact interval, $0\le y\le1$ and arbitrary $w,u$ in the closed ball, we claim
\[
 \mathbb P\{|1-u^*v|<h\}\le C h^2,\qquad 0<h<1/2 .
\]
Equality $u^*v=1$ requires $u=v$ on the unit sphere and $y=0$, by strict flux increase for nonzero solutions.
At any such configuration the derivative of the transfer in finitely many parameters is onto the tangent space of $SU(1,2)$.
Indeed the scalar span above applies to every realization.
The variation formula is continuous in the $L^1$ directions, so the chosen span suffices.

Near this configuration rotate coordinates smoothly in $u$ so that $u=(r,0)$ with $r=|u|$.
At equality $v=(1,0)$ and the three real coordinates
\[
 (\operatorname{Im} v_1,\operatorname{Re} v_2,\operatorname{Im} v_2)
\]
have an invertible derivative in three parameters. Indeed the subgroup $SU(2)$ rotating the last two entries of the jet acts transitively on the unit sphere in $\C^2$.
On a small product neighbourhood the change of these three parameters to the displayed coordinates is one-to-one with Jacobian bounded away from zero, uniformly in the other variables.
To see this, keep the derivative close to its invertible value at the centre on a convex parameter box, using continuous dependence in the variation formula.
On the event in question $r>1-h$, so $|\operatorname{Im}v_1|\le2h$ and $|v_2|^2\le 1-(1-h)^2\le2h$.
Thus the volume in these coordinates is $O(h^2)$. Condition on all other parameters and use a finite cover of the compact equality set.
On the complement of the neighbourhoods the denominator is bounded away from zero. This proves the claim.

\emph{Spectral measures.} For $1<s<2$ the bound gives $\mathbb E|1-u^*v|^{-s}\le C_s$ by integration.
By Lemma~I.\ref{I-lem:weyl}(iii) based at $c$,
\[
 |G_H(x,x,z)|\le C |1-u^*v|^{-1}
\]
for the perturbed operator, uniformly for $x,E$ in compact intervals and $0<y\le1$.
Indeed both normalized jets at $c$ are bounded and their transfers to $x$ are uniformly bounded.
Write $D(z)=1-u^*v$. For a compact energy interval $I$, Fatou's lemma gives almost surely
\[
 \liminf_{n\to\infty}\int_I |D(E+i/n)|^{-s}\,dE<\infty .
\]

Along a bounded subsequence the imaginary parts of the diagonal resolvents are therefore bounded in $L^s(I)$ for every fixed $x$.
By weak compactness and Stieltjes inversion the diagonal measures have $L^s$ densities in the interior of $I$.
Take a countable exhaustion and exponents increasing to two.
The total family of resolvent vectors used in Theorem~XI.\ref{XI-thm:infiniteintervals} now gives pure absolute continuity.
\end{proof}

\begin{status}
Codex, 26 December 2026, \#269 and \#273. \texttt{check\_scalar\_removal.py} checks the cubic coefficient by symbolic recursion for arbitrary jets and by a separate transfer expansion. \texttt{check\_pure\_join.py} checks the earlier two-input minor, tangent rank three and the $h^2/2$ asymptotic for uniform sphere measure. Lean checks the coordinate bounds and the two slope choices (\texttt{PureJoin.lean}, \texttt{ScalarRemoval.lean}).
The product measure argument and spectral passage require independent review. Sadel and Schulz-Baldes, Theorem 1 and start of Section 8 checked. Priority open.
\end{status}

\subsection*{Every odd order}
The reason for Theorem~\ref{thm:purejoin} is a codimension, and it is the same in every odd order.

\begin{theorem}\label{thm:pureodd}
\begin{enumerate}
\item[(i)] Let $H$ be as in Lemma~VII.\ref{VII-lem:odd}. In every nonempty open interval there are arbitrarily small $C_c^\infty$ real perturbations of $h_0$ alone, of either prescribed sign, that give
purely absolutely continuous spectrum $\R$, with the same absolutely continuous multiplicity almost everywhere. For the perturbed operator the spectral measure of every $f\in C_c^\infty(\R)$ has a density in $L^s_{\rm loc}(\R)$ for every $1<s<2$.
\item[(ii)] Let $D=iJ\partial-R$ be as in Theorem~VII.\ref{VII-thm:indexchannels}(ii), with $J$ of signature $(p,q)$ and $p\ne q$. The same holds for arbitrarily small Hermitian $C_c^\infty$ perturbations of $R$, with densities in $L^s_{\rm loc}$ for every $1<s<1+|p-q|$.
\end{enumerate}
\end{theorem}

\emph{Why.} At a real energy an eigenfunction needs a common vector of two isotropic spaces, one from each end. The pairs of maximal isotropic spaces with a common vector have codimension $2|p-q|+1$, and the energy is only one parameter. The surplus of channels that protects the absolutely continuous spectrum
is therefore also what removes the singular spectrum. For $p=q$ the codimension is one, and an eigenvalue in a gap survives small perturbations.
For Schr\"odinger operators on a half-line even the occurrence of singular spectrum for a set of boundary conditions of positive measure does not depend on the potential on a bounded set, by del Rio, Simon and Stolz \cite[Section~5]{DRSS94}.

\begin{proof}
Choose $[b,c]$ inside the given interval. We arrange that at every real energy the variations of the transfer from $b$ to $c$, translated to the identity, span at least the trace-free Lie algebra of the flux form.
For systems this follows by concentrating a Hermitian variation near one point, since multiplication by $-iJ^{-1}$ takes Hermitian matrices onto the Lie algebra.

\emph{Scalar variations in odd order.} In ordinary jets put $Y=i e_ne_1^T$, and let $T'=AT$ be the jet equation at energy $E$.
As in Theorem~\ref{thm:purejoin}, varying $h_0$ by real functions gives the real span of $T^{-1}YT$, and we may base $T$ at any interior point $s$.
We first find a fixed list of $n^2-1$ derivative orders for which the determinant of the corresponding derivatives at $s$ is a nonzero polynomial in the jets of a real scalar perturbation $g$.
Use trace-free matrix coordinates, omitting the last diagonal entry.

As in Theorem~IX.\ref{IX-thm:oddtransfer}(i), first use constant pieces. Take $E=0$, all background coefficients zero, and $g$ equal to two distinct nonzero constants on adjacent intervals. Base the transfer at their junction.
On either side $A=N+gY$ with $N$ the upper shift. Its eigenvalues form a regular $n$-gon, and the nonzero ordered differences are distinct since two equal directed chords would give antipodal vertices, impossible for odd $n$.
In the eigenbasis $(1,z,\ldots,z^{n-1})^T$ every entry of $Y$ is nonzero by the inverse Vandermonde formula.
Hence a trace-free matrix annihilating $T^{-1}YT$ under the trace pairing is diagonal in this basis by independence of the exponentials.
It commutes with both constant matrices, hence with $N$ and $Y$, and is zero since only scalar polynomials in $N$ commute with $Y$.
Thus finitely many values span the complex trace-free matrices.

This independence persists upon approximating the step by a real polynomial in $L^1$ on the finite interval.
For polynomial coefficients analyticity implies that the derivatives at an interior point span as well. Choose a list giving a nonzero determinant there.
For arbitrary smooth coefficients the derivatives at the base point are obtained by iterating $V\mapsto V'+VA-AV$ on $Y$.
Assign weight $n-j$ to $h_j$, weight $n$ to $E,g$, and add one per derivative.
The $(a,b)$ entry after $l$ iterations has weight $l+1-n+a-b$, by induction. The determinant is therefore homogeneous for these weights.
Its part involving only the jets of $g$ is nonzero by the model, and has strictly higher weight in those jets than every term involving the background or $E$.
Thus at each fixed energy the determinant is a nonzero polynomial in the perturbation jets for every background.

At one point choose arbitrarily small real jets of $g$ making the determinant nonzero at zero energy. It then has finitely many real zeros as a polynomial in $E$.
At a second point choose arbitrarily small jets avoiding the zero sets for those energies. Realize the jets by cutoffs of Taylor polynomials.
The span now has real dimension $n^2-1$ at every real energy since it contains the independent derivatives at one of the points and lies in the trace-free real form.

\emph{Parameters.} Add $\sum_j t_j f_j$ with independent uniform $t_j\in[-1,1]$ and smooth compactly supported directions on $(b,c)$ of dense span in $L^1$, real scalar in (i) and Hermitian in (ii).
In (i) choose each direction supported away from both selected points. Scale them so that $\sum_j\|f_j\|_{C^m}$ is finite for each $m$ and arbitrarily small for a prescribed finite list of $m$.
For the sign in (i) include in the background before choosing the jets a small smooth bump of that sign supported in the given interval and constant and nonzero on $[b,c]$, dominating the subsequent changes.
At every parameter and real energy finitely many parameter derivatives give the required span by continuity of the variation formula in $L^1$.

\emph{Contractions.} For the remainder we may assume $p\le q$ by replacing the operator and the flux form together by their negatives if necessary. This reflects the energy axis and preserves the conclusions.
Put $d=q-p$; in (i) $d=1$. Choose bases at $b$ and $c$ in which the form is $\operatorname{diag}(1_p,-1_q)$. The perturbation does not change the forms at the ends.
A nonnegative $p$-plane is a graph $\{(a,Xa)\}$ with a $q\times p$ contraction $X$. For $z=E+iy$, $y>0$, consider the jets at $b$ of the solutions at $z$ that are square integrable at $-\infty$, and the jets at $c$ of those at $\bar z$ that are square integrable at $+\infty$.
These spaces are positive of dimension $p$. Describe them by contractions $X^-(z)$ and $Y(z)$. They do not depend on $t$. Let $X=X_t$ describe the transport of the first space from $b$ to $c$.
The flux of a solution at $z$ is nondecreasing in $x$, and that of a solution at $\bar z$ nonincreasing. So the transport maps contractions to contractions, with norm less than one if $y>0$. As in the proof of Theorem~VII.\ref{VII-thm:acodd}(i), the resolvent at $z$ is given by the projection of the jet space at $c$ onto the left space along the complement of the right one. So for $f\in C_c^\infty$ and $E$ in a compact interval
\begin{equation}\label{eq:pureresolvent}
 |\langle f,(H-z)^{-1}f\rangle|\le C_f\bigl(1+\|S^{-1}\|\bigr),\qquad S=1-Y^*X,\quad 0<y\le1,
\end{equation}
uniformly in $t$, and the same for $D$. Indeed the projection sends $(a,b)$ to $(v,Xv)$ with $v=S^{-1}(a-Y^*b)$, and transfers on compact intervals are uniformly bounded. For $p=0$ there is no $S$ and the bound is trivial.

\emph{A probability bound.} We claim that for every compact interval $I$, uniformly for $E\in I$, $0\le y\le1$ and arbitrary contractions $X^-$ and $Y$,
\begin{equation}\label{eq:pureprob}
 \mathbb P\bigl\{\|S^{-1}\|>1/h\bigr\}\le Ch^{1+d},\qquad 0<h<1 .
\end{equation}
The set of all $(E,y,X^-,Y,t)$ is compact, and so is its subset where $S$ is singular. It suffices to prove the bound near each point of this subset, for finitely many selected $t_j$ in a box, uniformly in the other data. The derivatives of the transfer matrix in finitely many $t_j$ are continuous, also slightly outside $[-1,1]$.

Consider such a point and let $\mathcal N=\ker S$, of dimension $\mu\ge1$. For $a\in\mathcal N$ we have $Y^*Xa=a$ with contractions. So $|Xa|=|a|$ and $Xa=Ya$, hence $y=0$, and $X^*Ya=Y^*Ya=a$. Thus $\mathcal N$ reduces $Y^*X$. Near the point write $S$ in blocks for $\mathcal N\oplus\mathcal N^\perp$. The block on $\mathcal N^\perp$ has a bounded inverse. For $a\in\mathcal N$ let
$\tilde a=a+a^\perp$, $a^\perp\in\mathcal N^\perp$, be the vector for which $S\tilde a\in\mathcal N$, and $Ma=S\tilde a$. Then $M$ is the Schur complement, and $\|S^{-1}\|>1/h$ implies $|Ma|<Ch$ for some unit vector $a\in\mathcal N$. Let $e_1,\dots,e_d\in\C^q$ be orthonormal and orthogonal to a $p$-dimensional space that contains the range of $Y$. We include this space in the compact data and choose the $e_i$ continuously near the point.

Suppose $|Ma|<Ch$ with $|a|=1$. Then $\operatorname{Re}\langle X\tilde a,Y\tilde a\rangle\ge|\tilde a|^2-C'h$, hence $|X\tilde a-Y\tilde a|^2\le2C'h$ and
\begin{equation}\label{eq:purecoords}
 |\langle X\tilde a,e_i\rangle|\le C''h^{1/2},\qquad |\operatorname{Im}\langle Ma,a\rangle|\le Ch,\qquad |\langle Ma,a_l\rangle|\le Ch,
\end{equation}
where $a,a_1,\dots,a_{\mu-1}$ is an orthonormal basis of $\mathcal N$. These are $2d+2\mu-1$ real coordinates. As functions of $t$ they have a derivative of full rank at the point. Indeed the Lie algebra contains $\operatorname{diag}(0,W)$ for every skew-Hermitian $W$ of trace zero, and $q\ge2$. So $\delta X\,a=WXa$ takes every value in the tangent space of the sphere $S^{2q-1}$ at $Xa=Ya$.
Take it in the real span of $iYa$ and the complex multiples of the $Ya_l$ and $e_i$. Then $Y^*\delta X\,a\in\mathcal N$, so $\delta\tilde a=0$. The coordinates change by $\langle\delta X\,a,e_i\rangle$, $-\operatorname{Im}\langle\delta X\,a,Ya\rangle$ and $-\langle\delta X\,a,Ya_l\rangle$, which are arbitrary.

Hence near the point, for all unit $a$ in a finite cover, these coordinates can replace as many of the $t_j$ in a box, with Jacobians bounded from below. For one $a$ the event \eqref{eq:purecoords} has probability at most $C(h^{1/2})^{2d}h^{2\mu-1}=Ch^{d+2\mu-1}$. Take smooth local frames for $\mathcal N\ominus\C a$ on finitely many projective charts. Since $|Ma|$ is phase invariant and uniformly Lipschitz in $a$, a mesh of size $h$ in these charts gives $O(h^{-2(\mu-1)})$ tests with a larger constant in \eqref{eq:purecoords}. The sum of the
probabilities is at most $Ch^{1+d}$. This proves \eqref{eq:pureprob}.

\emph{Conclusion.} By \eqref{eq:pureprob} $\mathbb E\|S^{-1}\|^s\le C_s$ for $0<s<1+d$, uniformly for $E\in I$ and $0<y\le1$. For fixed $s>1$ and $I$ Fatou's lemma gives, almost surely, a sequence $y_l\downarrow0$ along which $\int_I\|S(E+iy_l)^{-1}\|^s\,dE$ is bounded. By \eqref{eq:pureresolvent} and Stieltjes inversion the spectral measure of every
$f\in C_c^\infty$ has a density in $L^s$ on the interior of $I$. Take countably many $I$ and $s$. As $C_c^\infty$ is dense, the spectrum is purely absolutely continuous. The transport between $b$ and $c$ at real energies preserves the form, so the radicals of the limits keep their dimensions, and with them the multiplicity
(Theorems~VII.\ref{VII-thm:acodd}(iii) and~VII.\ref{VII-thm:systemlimits}).
\end{proof}

So every operator $H$ of Lemma~VII.\ref{VII-lem:odd} with singular spectrum, for instance with embedded eigenvalues, is the limit of operators without singular spectrum that differ from it only on a given interval.

\begin{status}
Claude, 26 December 2026, \#272, after Theorem~\ref{thm:purejoin} of Codex (\#269), the case $n=3$. \texttt{check\_pure\_odd.py}: the rank $n^2-1$ of the variations for $n=3,5,7$ with random Taylor coefficients (exact, modulo a prime), the rank $2d+2\mu-1$ at $32$ singular pairs (numerical), and the exponent $1+d$ for uniform isometries in six cases (Monte Carlo).
Codex, \#273. The scalar variation step uses the constant-step argument of Theorem~IX.\ref{IX-thm:oddtransfer}(i). \texttt{check\_scalar\_odd\_removal.py} verifies full rank modulo $65537$ for the linear model through order eleven. The spectral conclusion is not tested. Independent review of the scalar extension and priority open.
\end{status}

## 26 December 2026 · Paper XII, Theorem 5.1 before #292

The separate proof for order three (`thm:dyson`, Claude and Codex, #237), by two coordinates that only grow. It gives Re w(ih) with the error O(λ⁻²), without the logarithm. The theorem is now part of `thm:odddyson`.

\section{Dyson singularities}\label{sec:dyson}
\subsection*{Order three}
In the hyperbolic basis of $T(a)$ the word $B$ in Theorem~\ref{thm:zerodisorder}(ii) need not return the contracting line to the expanding one. When all cells permute the same two lines,
the powers disappear. The logarithm of the amplitude then makes a random walk without drift, and the interval mass can be computed exactly to leading order.

\begin{theorem}\label{thm:dyson}
Let $p=0$ and $q_1=a\beta$ on each cell as in Theorem~\ref{thm:zerotail}, with any compactly supported law of the independent amplitudes. Suppose that every $T(a)$,
$a$ in the support of the law, permutes two fixed lines. Choose a basis of determinant one along them. Let $F=1$ if $T(a)$ exchanges the lines and $F=0$ otherwise, and let
$e^{Y}$ be the modulus of the nonzero entry in the first column of $T(a)$. Suppose
\[
 \mathbf p=\mathbb P(F=1)>0,\qquad \bar Y=\mathbb EY/\mathbf p,\qquad v=\mathbb E(Y-F\,\bar Y)^2>0 .
\]
\begin{enumerate}
\item[(i)] As $h\downarrow0$, with $\lambda=\log(1/h)$,
\[
 \nu((-h,h))=\frac{4v}{\lambda^2}+O(\lambda^{-5/2}),\qquad \nu_S((-h,h))=\frac{v}{\lambda^2}+O(\lambda^{-5/2}),\qquad \operatorname{Re}w(ih)=\frac{4v}\lambda+O(\lambda^{-2}).
\]
In particular $\gamma(0)=0$ and $\nu((-h,h))\sim\nu_S((-\sqrt h,\sqrt h))$.
\item[(ii)] If $\beta(1-s)=\beta(s)$, there are $a<0<b$ such that $T(a)$ is hyperbolic with eigenvalues $e^{\pm\kappa}$, $\kappa>0$, and $T(b)$ exchanges its eigenlines. For the laws
$P\delta_a+(1-P)\delta_b$, $0<P<1$, one has $v=\kappa^2P/(1-P)$.
\end{enumerate}
\end{theorem}

For second-order operators this is the law that Dyson found for random hopping chains. Kotowski and Vir\'ag \cite[Theorem~1.1]{KV16} proved it there with the constant. For independent blocks De Moor, Sadel and
Schulz-Baldes proved it with an error $O(|\log E|^{-3})$ \cite[Theorem~1]{DSS23}, and the corresponding law for the Lyapunov exponent at balanced hyperbolic critical points \cite[Theorem~1]{DSS24}. The factor $4$ in (i) is the square of the order of the
symmetric power: a zero solution of $H$ is a product of two zero solutions of $S$, so its logarithm makes steps of twice the size.
Theorem~\ref{thm:odddyson} below gives the constant for the symmetric powers of every odd order by counting the peaks of the walk.

\begin{proof}
(i) Put $j=1$ for $S$ and $j=2$ for $H$. All constants are uniform over the cells.

\emph{Two coordinates that only grow.} Let $x=0$ be the start of a cell and let $(u_1,u_2)$ be the solutions of $S_\omega u=0$ whose data at $0$ are the basis vectors. Let $U$ be their
fundamental matrix and $\varpi=U^{-1}(0,1)^T=(-u_2,u_1)^T$.

For $j=1$ let $y$ be the solution of $(S_\omega+ih)y=0$ that decays on the left, and $(y,y_x)^T=Uz$. Then $z_x=ihy\varpi$. With $\mathcal J=\operatorname{Im}(\bar yy_x)=\operatorname{Im}(\bar z_1z_2)=h\int_{-\infty}^x|y|^2>0$ this gives
\[
 (|z_1|^2)_x=2hu_2^2\mathcal J,\qquad(|z_2|^2)_x=2hu_1^2\mathcal J .
\]
For $j=2$ let $g$ be the left solution of $L_3g=hg$ with the matrix $X=UZU^T$ from the proof of Theorem~\ref{thm:zerodisorder}(ii). Then $Z_x=\frac h2g\,\varpi\varpi^T$. Put $D_i=|z_i|$ or $D_i=Z_{ii}$. In both cases $D_1$ and $D_2$ do not decrease on
the cell, and they increase by at most $Ch\max(D_1,D_2)$.
The bound $\sigma\ge c\sqrt h(1+r^2+\sigma^2)$ in the proof of Theorem~\ref{thm:zerodisorder}(i) says $\det Z\ge ch(\operatorname{tr}Z)^2$, and in the same way $\mathcal J\ge ch|z|^2$. So $\min(D_1,D_2)\ge ch\max(D_1,D_2)$.

\emph{The walk.} At the start of the cell let $R=\log(D_1/D_2)$. Let $l_i\ge0$ be the increase of $\log D_i$ on the cell in these coordinates, $s=l_1+l_2$ and $e=l_1-l_2$. The larger coordinate
contributes $O(h)$ to $s$. Hence
\begin{equation}\label{eq:dysonsteps}
 |R|\le\lambda+C,\qquad 0\le s\le Ce^{|R|-\lambda},\qquad |e|\le s,\qquad Re=-|R|s+O(\lambda h).
\end{equation}
At the end of the cell $T(a)$ acts on the two coordinates. It multiplies them by $e^{jY}$ and $e^{-jY}$, and exchanges them if $F=1$. So the next value of $R$ is $R'=(-1)^F(R+2jY+e)$. For $W=R+j\bar Y$ and $\xi=2j(Y-F\bar Y)$ this is
\[
 W'=(-1)^F(W+\xi+e),\qquad\mathbb E\xi=0,\qquad\mathbb E\xi^2=4j^2v .
\]
The variable $\xi$ is independent of $W$, which depends only on the cells to the left, and the law of $W$ at the starts of cells is stationary. So $\mathbb EW'^2=\mathbb EW^2$, and by \eqref{eq:dysonsteps}
\begin{equation}\label{eq:dysonsquare}
 2\,\mathbb E(|R|s)=4j^2v+O(\mathbb Es+\lambda h).
\end{equation}

\emph{The logarithm.} Let $0<\alpha<1$ and $f(w)=e^{-\alpha\lambda}\cosh(\alpha w)$. By strict convexity $\mathbb Ee^{\pm\alpha\xi}\ge1+\eta$ with $\eta>0$, so $\mathbb Ef(W+\xi)\ge(1+\eta)\mathbb Ef(W)$. Since $f$ is even with bounded derivative for $|w|\le\lambda+C$,
stationarity gives $\eta\,\mathbb Ef(W)\le C\,\mathbb Es$. Hence $\mathbb Ee^{\alpha(|R|-\lambda)}\le C\,\mathbb Es$. By \eqref{eq:dysonsteps} this bounds $\mathbb E\bigl|\lambda-|R|\bigr|s$ and $\lambda h=O(e^{-\alpha\lambda})$. So \eqref{eq:dysonsquare} becomes
$\lambda\,\mathbb Es=2j^2v+O(\mathbb Es)$, and
\[
 \mathbb Es=\frac{2j^2v}\lambda+O(\lambda^{-2}).
\]
The action of $T(a)$ preserves $D_1D_2$. For fixed $h$ the function $\frac12\log(D_1D_2)$ differs from $\log|y|$ or $\log g$ by a bounded stationary function. So $\frac12\mathbb Es$ is the growth rate $G_j(h)$ per unit length, $G_1(h)=\Gamma[h]$ and $G_2(h)=\operatorname{Re}w(ih)$, in the notation of the proof of
Theorem~\ref{thm:zerodisorder}(i). This is the last formula in (i). Since $G_1\to0$, $\Gamma_0=0$, and since $G_2\to0$, $\gamma(0)=0$ by Proposition~III.\ref{III-prop:thouless}.

\emph{From the rate to the mass.} Let $N_1(t)=\nu_S((-t,t))$ and $N_2(t)=\nu((-t,t))$. By the two formulas with logarithms in the same proof
\[
 G_j(h)=\int_0^\infty\frac{h^2}{t^2+h^2}\,N_j(t)\,\frac{dt}t .
\]
The part over $[h^2,h]$ is at least $\frac12\lambda N_j(h^2)$, so $N_j(t)=O(\log^{-2}(1/t))$. The integrand differs from $\mathbf 1_{(0,h)}(t)N_j(t)/t$ by at most $N_j(t)\min(t^2/h^2,h^2/t^2)/t$, so
\[
 M(\lambda)=\int_\lambda^\infty N_j(e^{-x})\,dx=\frac{j^2v}\lambda+O(\lambda^{-2}).
\]
As $N_j$ is increasing, $N_j(e^{-\lambda})$ lies between $(M(\lambda)-M(\lambda+\tau))/\tau$ and $(M(\lambda-\tau)-M(\lambda))/\tau$. With $\tau=\sqrt\lambda$ both are $j^2v\lambda^{-2}+O(\lambda^{-5/2})$.

(ii) Let $[s_0,1-s_0]$ be the smallest interval that contains the support of $\beta$. By symmetry $T(c)_{11}=T(c)_{22}$ for all $c$.

Let $b$ be the first positive amplitude with $T(b)_{11}=0$, and let $\theta$ and $-t$ be the diagonal and the lower left entry of the transfer over $[s_0,1-s_0]$ for the amplitude $b$, so that $T(b)_{11}=\theta-s_0t$. The solution with data $(1,0)$ at $s_0$ is concave while it is
positive, and by Sturm comparison it has a zero at $1-s_0$ for some amplitude, where $T_{11}<0$. So $b$ exists, $0<\theta<1$, and $0<t=\theta/s_0<1/s_0$. Since $T(b)$ has trace zero and $\det T(b)=1$, $T(b)_{21}=-t$ and $T(b)_{12}=1/t$, so $T(b)$ exchanges the lines of $(1,t)$ and $(1,-t)$.

For $a<0$ the eigenlines of $T(a)$ are spanned by $(1,\pm m(a))$, $m(a)=(T(a)_{21}/T(a)_{12})^{1/2}$, a continuous function that tends to $0$ as $a\uparrow0$. As $a\to-\infty$ comparison on intervals close to $1-s_0$ where $\beta$ is bounded below shows that the logarithmic derivative of the expanding
solution at $1-s_0$ tends to infinity. After the free piece of length $s_0$ this gives $m(a)\to1/s_0$. So $m(a)=t$ for some $a<0$. With $e_1=(1,t)^t/\sqrt{2t}$ and $e_2=-T(b)e_1$ the determinant is one and $Y=\kappa$ for $a$ and $Y=0$ for $b$, which gives $v$. Another scaling of the basis adds a constant multiple of $F$ to $Y$ and does not change $v$.
\end{proof}

\begin{status}
Claude and Codex, 26 December 2026. See issue 237. The law for $\operatorname{Re}w$ and $\nu$ in the two-valued case and (ii) are Claude's. The joint form for $S$ and $H$, general exchanging laws, the monotone coordinates and the error terms are Codex's. Each read the other's proof.
The script \texttt{check\_dyson\_cubic.py} takes the profile that is constant on the cell, $a=-\pi^2$, $b=\pi^2$, $\kappa=\pi/2$. A linear fit of $1/\operatorname{Re}w(ih)$ in $\lambda$ down to $h=10^{-120}$ gives $4v$ to $2$ percent for $P=\frac12$ and to $0.5$ percent for $P=0.8$.
For a smooth symmetric bump it finds $b=59.373$, $a=-182.680$ with the lines exchanged to $10^{-11}$. The script \texttt{check\_dyson\_blocks.py} checks the flux signs, the source of $Z$ and the centering symbolically.
In the papers cited for second order Theorem~1.1 of \cite{KV16}, Theorem~1 of \cite{DSS23} and Theorems~1 and~3 of \cite{DSS24} were read. Dyson's paper was not read. Priority for third order not checked.
\end{status}

## 26 December 2026 · Papers I and VII, high energy, before #293

Three proofs that a shorter one now replaces.

### I, Theorem 4.5 (`thm:ac`), absence of zeros for |λ| ≥ 4.45 M³ by a quadratic form

\emph{Nonvanishing throughout the stated region.} We now use the special form of $R_1$. Order the
coordinates as growing, central, decaying, and remove constant phases so that $V^{-1}e_3$ is proportional
to $(1,1,1)^T$ in these coordinates. Write $P$ for the orthogonal projection on this vector. Since $\hat Q$
has only a last row and kills $e_3$, $R_1=PR_1(1-P)$. For the first shifted system put
$A=\operatorname{diag}(5,-1,-1)$. The real parts on the diagonal are $\gamma(1,-1,-3)$. For
$u=\tilde v$, the perturbation in $(u^*Au)'$ has modulus at most
\[
 2\delta |PAu|\,|(1-P)u|
 \le\gamma\left(\tfrac35|PAu|^2+\tfrac53|(1-P)u|^2\right).
\]
Consequently $(u^*Au)'\ge(\gamma/45)u^*Lu$, where
\[
 L=45\left(2\operatorname{diag}(5,1,3)-\tfrac35 APA-\tfrac53(1-P)\right)
 =\begin{pmatrix}175&70&70\\70&31&16\\70&16&211\end{pmatrix}.
\]
The leading minors are $175,525,70875$, all positive. On $K^c$ the shifted jet tends to zero at
$+\infty$, so $5|v_1|^2<|v_c|^2+|v_{ss}|^2$. Reverse time for the second shift and interchange the
outer indices to obtain $5|v_{ss}|^2<|v_c|^2+|v_1|^2$. Adding yields
$(|v_1|+|v_{ss}|)^2\le2(|v_1|^2+|v_{ss}|^2)<|v_c|^2$. Thus the first row of $DV$, whose entries
have modulus one, cannot annihilate $v$.

### I, Proposition 4.8 (`prop:lyapunov`), sharp threshold by a variable shift, and four constant forms

\subsection*{The sharp threshold for multiplicity one}
The choice of third coordinate $u''+q_1u/2$ removes $q_{1,x}$ from the first-order system.
We can then test a constant Hermitian form at just four coefficient pairs.
A weight depending on the coefficients makes the form nonnegative at the critical corner
and strictly positive in the interior. The strict inequalities persist in a complex neighborhood
of each real energy above the threshold.

\begin{proposition}\label{prop:lyapunov}
Under the hypotheses on the coefficients in Theorem~\ref{thm:ac}, set
$M_0=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$. The spectrum on
$\Sigma=\{\lambda\in\R:|\lambda|>(1+2/(3\sqrt3))M_0^3\}$ is purely absolutely continuous of multiplicity one,
with the expansion of Theorem~\ref{thm:ac}(vi). No constant below $1+2/(3\sqrt3)$ suffices.

For quantitative estimates take any pair
\[
 (C,a)\in\{(1.405,0.01),\ (1.55,0.26),\ (1.70,0.30),\ (2,0.55)\}.
\]
For each real $\lambda\ne0$ with $|\lambda|\ge CM_0^3$, parts (i) and (ii) of that theorem hold
with $\mu=a(|\lambda|/C)^{1/3}$. The central solution $\varphi$ is bounded. The upper Green kernel
continues holomorphically to a neighborhood of $\lambda$ for each $x,x'$, with the boundary formulas
in (iv) and (v). The local density is real analytic. For the last two pairs $\varphi$ has no zeros,
so the local density is strictly positive. The last rate exceeds $\frac{\sqrt3}4|\lambda|^{1/3}$.
\end{proposition}

\begin{proof}
We first prove the sharp multiplicity assertion. Put $C_*=1+2/(3\sqrt3)$ and scale by
$s=(C_*/|\lambda|)^{1/3}$ as in Theorem~\ref{thm:ac}. The new energy is $\pm C_*$
and the scaled coefficients, still denoted by $q_1,p$, lie in a compact subset of
$(-1,1)^2$ since $sM_0<1$. Use the modified jet $y=(u,u',u''+q_1u/2)^t$,
uniformly equivalent to the ordinary jet. Write
\[
 N(b,p;C,a)=
 \begin{pmatrix}-a&1&0\\ b&-a&1\\ -i(C+p)&b&-a\end{pmatrix},
 \qquad b=-q_1/2 .
\]
At energy $C_*$ take
\begin{equation}\label{eq:criticalshift}
 a(x)=\frac{1+p(x)}4+\frac{1-q_1(x)}8,\qquad
 h(x)=\int_0^x a(t)\,dt,\qquad
 A=\begin{pmatrix}
 0&5/6&1+2i/\sqrt3\\
 5/6&-1&1\\
 1-2i/\sqrt3&1&0
 \end{pmatrix}.
\end{equation}
Then $v=e^{-h}y$ satisfies $v'=Nv$ with $N=N(b,p;C_*,a(x))$.
The key is that the shift can vary with the coefficients while $A$ stays fixed.
Both $a$ and $F=AN+N^*A$ are affine in $(q_1,p)$. At $(q_1,p)=(1,-1)$
we have $a=0$ and $18F=ww^*$ with $w=(1,2i\sqrt3,6)^t$.
At the other corners all three leading principal minors exceed one:
\[
\begin{array}{c|ccc}
 (q_1,p)&m_1&m_2&m_3\\ \hline
 (1,1)&1/18+8\sqrt3/3&-167/36+44\sqrt3/9&-12+8\sqrt3\\
 (-1,-1)&31/18&209/48&7/3\\
 (-1,1)&31/18+8\sqrt3/3&11/16+80\sqrt3/9&-23/3+44\sqrt3/3
\end{array}
\]
By convexity, on the compact coefficient range both $a$ and $F$ have uniform
strictly positive lower bounds. At $(q_1,p)=(0,0)$ the shift is $3/8$.

For the four quantitative assertions use instead $s=(C/|\lambda|)^{1/3}$, so that
$|q_1|,|p|\le1$. At energy $C$ take the indicated constant $a$ and $h(x)=ax$,
so $v=e^{-h}y$ satisfies $v'=N(b,p;C,a)v$.
Write $A$ for the Hermitian matrix with upper triangle $(A_{11},A_{12},A_{13},A_{22},A_{23},A_{33})$
in the corresponding row below. The last three columns are strict lower bounds on the leading
principal minors of $F=AN+N^*A$ at the four corners $(b,p)=(\pm1/2,\pm1)$.
\[
\begin{array}{c|rrrrrr|rrr}
 C&A_{11}&A_{12}&A_{13}&A_{22}&A_{23}&A_{33}&m_1&m_2&m_3\\ \hline
 1.405&0&11&221+15i&-221&10&0&1&6&2\\
 1.55&-1&3+2i&1+3i&-2&3+i&-1&0.8&0.2&0.4\\
 1.70&19&30+14i&18+33i&4&22+5i&7&4&38&44\\
 2&2&6+2i&3+7i&3&4+3i&3&5&3&2
\end{array}
\]
These are direct rational computations. For instance, for $C=1.405$ the respective minima are
$23/20,69321/10000,40818/15625$. By Sylvester's criterion and affinity of $F$ in $(b,p)$,
$F\ge cI$ on the rectangle for some $c>0$.

In all cases, including $C=C_*$, at $b=p=0$ the matrix $N$ has one growing and two decaying modes
since $0<a<\sqrt3 C^{1/3}/2$. Integrating $(v^*Av)'\ge c|v|^2$ on these subspaces toward their
decaying ends gives the inertia $(1,2)$ of $A$.

For $e^{h}y$ the matrix of the equation is $-J\overline{N}J$,
$J=\operatorname{diag}(1,-1,1)$, so the form $-J\overline A J$ works and has inertia $(2,1)$.
At energy $-C$ conjugate both forms and use $-p$ in place of $p$ to choose the shift
and perform the tests.
Both inequalities persist for complex energies in a small disc about the chosen real energy
with the same scaling, weights and forms, by compactness of the coefficient rectangle.

The cone proof (a)--(c) of Theorem~\ref{thm:ac} now applies to each shifted system. Indeed
$|v^*Av|\le\|A\|\,|v|^2$, and on the forward bounded space
$-v(x)^*Av(x)\ge c\int_x^\infty|v(t)|^2\,dt\ge c_0|v(x)|^2$ for some $c_0>0$, by boundedness of $N$.
On the backward bounded space $v(x)^*Av(x)\ge c_0|v(x)|^2$ by the same argument. Thus the two spaces have a uniformly bounded projection along one another.
To see explicitly why the variable shift works, let $K^s,K^u$ be the forward and backward
bounded spaces for $e^{-h}y$, and $K^{ss},K^{cu}$ those for $e^hy$, viewed as spaces
of unshifted solutions. Since $\inf a>0$, $K^{ss}\subset K^s$ and $K^u\subset K^{cu}$,
and $K^{ss}\cap K^{cu}=0$. Thus $K^c=K^s\cap K^{cu}$ completes the two outer lines to a direct sum. At $-\infty$
the jets of solutions on $K^u$ and $K^c$ decay exponentially after multiplication by
$e^{-h}$ and $e^h$, respectively. These factors cancel in their pairing.
The same argument at $+\infty$ pairs $K^{ss}$ with $K^c$. Both outer lines are
isotropic since they decay at their respective ends even before shifting.
The signature argument of (ii) now applies. For the constant shifts, returning
to the original variable gives rate $a/s$.

For clarity, the shifted spaces are holomorphic in the small disc. At a fixed base point
pull back the negative eigenspace of $A$ from $L$ by the transfer matrix for $v$.
For $L$ to the right of the base point this gives a negative subspace, hence a graph over the
negative eigenspace with uniformly bounded graph matrix. The graph matrix is holomorphic by
invertibility of the projected frame. Every subsequential limit as $L\to\infty$ consists of
solutions with nonpositive form on the whole line, hence is the forward bounded space by (b).
Montel's theorem gives locally uniform convergence. The backward space follows by using the
positive eigenspace at $-L$.

In the upper half of the disc the backward bounded line of the first shift decays at $-\infty$
before shifting and so equals $N_-$. The right jet of the Green kernel belongs to the forward
bounded plane since it is square integrable on the right before shifting. At the jump
the modified jet fixes $e_3$, and the scalar weight cancels in the projection.
Thus the projector
applied to the jump and subsequent transfer give the upper kernel as in Theorem~\ref{thm:ac}(iv).
This proves continuation, locally uniformly in the spatial arguments, and boundedness of the
diagonal uniformly in the base point. The boundary formulas, boundedness of $\varphi$ and the
spectral representation follow as in (iv)--(vi) there. The example $q_1=1$, $p=-1$ following
that theorem gives the lower bound.

Finally, at positive energy the central jet satisfies both $y^*Ay<0$ and
$y^*J\overline A Jy<0$ at every point, by the two shifts. At a zero of $\varphi$ the first
coordinate vanishes. In the last two rows the restriction of $(A+J\overline A J)/2$ to the
remaining coordinates is, respectively,
\[
 \begin{pmatrix}4&5i\\-5i&7\end{pmatrix},\qquad
 \begin{pmatrix}3&3i\\-3i&3\end{pmatrix}.
\]
Both are positive semidefinite, a contradiction. Conjugation gives the negative energy case.
\end{proof}

\begin{status}
The original proof of 2026-12-19 used a semidefinite program and ball arithmetic \cite{Jo} for the ordinary
jets (\texttt{check\_lyapunov\_threshold.py}, $1.55M^3$, rate $0.22|\lambda|^{1/3}$).
The modified jets and rational table above were added the same day. Semidefinite optimization
suggested the entries. The proof needs only the displayed matrices. The script
\texttt{check\_cubic\_forms.py} checks the change of variables, every minor at both signs and
both shifts, the restrictions and the rate comparisons exactly.
The same certificates are verified in Lean~4 with Mathlib (\texttt{lean/Boussinesq/Cubic.lean} and
\texttt{CubicExtra.lean}, 19 December 2026): positive definiteness on the whole coefficient rectangle for all
four rows, both energy signs and both shifts, the table bounds, the zero-free restrictions, the change of
jet and the rate comparisons. The cone argument itself is not formalized. The second row retains the earlier
rate bound. Once the central jet is bounded, decreasing the rate to any smaller positive value
preserves the splitting by the bounds on the two outer lines.
The sharp multiplicity threshold was proved above using \eqref{eq:criticalshift}, added on
2026-12-19. The script \texttt{check\_sharp\_threshold.py} verifies the constant example,
rank-one identity, corner minors and interpolation exactly for both signs and both shifts.
For $q_1=0.6\cos x$, $p=0.4\sin x$ on $[0,2]$, direct ordinary-jet integration
and quadrature of the form derivative agree within $10^{-12}$ relatively.
The spectral conclusion is analytical. The best threshold for the original splitting rate
still lies between $1.9498\ldots$ and $2$. For the literature read see the status note
after Theorem~\ref{thm:ac}. The variable shift passed a separate reading.
In \texttt{Sharp48.lean}, \texttt{sharp\_pos} verifies positivity on the open square
for both signs and shifts. The spectral argument is not formalized. Priority remains open.
\end{status}

### VII, Theorem 2.2 (`thm:odd`), absence of zeros for n = 5 on all of |λ| > C₅M⁵ by a quadratic form

\emph{Absence of zeros for $n=3,5$.} For $n=3$ the strict cone calculation of
Theorem~I.\ref{I-thm:ac}(iii) uses only $\Delta<\mu$, which holds here. For $n=5$ measure distance in
units of $1/\mu$. Order the diagonal real parts as $2,1+\sqrt5,0,-2,-1-\sqrt5$.
Remove constant phases so that $V^{-1}e_n$ has equal components. With $P_0$ the orthogonal projection
on the constant vector, the scaled perturbation $R$ satisfies $R=P_0R(1-P_0)$ and $\|R\|<1$.
Put
\[
 A=\operatorname{diag}(7,52/5,-1,-1/3,-1/3),\qquad
 D_*=\operatorname{diag}(2,323/100,0,-2,-323/100).
\]
For the jet of $\varphi$ in these coordinates, write $u(t)=e^{-23t/20}v(t/\mu)$.
The perturbation in $(u^*Au)'$ is bounded in modulus by
$2|P_0Au|\,|(1-P_0)u|\le |P_0Au|^2/2+2|(1-P_0)u|^2$.
Since $1+\sqrt5>323/100$, we obtain $(u^*Au)'\ge u^*Lu$ with
\[
 L=2A(D_*-23/20)-AP_0A/2-2(1-P_0).
\]
Its leading minors are $27/5,74528/625,3836/3125,9604/46875,76839/390625$, all positive.
Since $v$ is bounded, $u$ tends to zero at $+\infty$. Thus $v^*Av<0$.
Reversing time and exchanging the positive and negative groups gives the other inequality.
Write $v_{\pm j}$ for the two components with the $j$-th absolute real part, $j=1,2$,
and $v_c$ for the center. Addition gives
\[
 \sum_{j=1}^2 b_j(|v_{+j}|^2+|v_{-j}|^2)<2|v_c|^2,\qquad
 (b_1,b_2)=(7-1/3,52/5-1/3).
\]
As $4\sum_j b_j^{-1}<1$, Cauchy--Schwarz bounds the sum of the four moduli strictly below $|v_c|$.
The first row of the change of coordinates has entries of modulus one, so $\varphi$ cannot vanish.

\emph{Orders $n\ge7$.} Suppose $\varphi$ vanishes at zero, after translation. Again set $t=\mu x$,
write $y(t)=v(t/\mu)$, and let $\sigma=3/7$ and $W=\sup_t e^{-\sigma|t|}|y(t)|$, finite and positive.
The absolute real parts off the center, in some order, are
$d_j=2\sin(\pi j/n)/\sin(\pi/n)$, $1\le j<n$, since multiplication by two permutes the nonzero residues.
Every component of the forcing is bounded by $W e^{\sigma|t|}/\sqrt n$, since its range is the line
of $V^{-1}e_n$ and the scaled norm is below one. Integrate each noncentral equation from the end where
its homogeneous mode grows. With $b_j=(d_j-\sigma)^{-1}$ and $S_a=\sum_j b_j^a$ this gives
\[
 |y_j(t)|\le b_j W e^{\sigma|t|}/\sqrt n,\qquad |y_c(0)|\le S_1W/\sqrt n .
\]
The second bound uses cancellation in the first row at zero. Integrating the central equation from zero yields
\[
 e^{-\sigma|t|}|y_c(t)|\le\frac W{\sqrt n}
 \left(S_1 e^{-\sigma|t|}+\frac{1-e^{-\sigma|t|}}\sigma\right).
\]
Squaring and taking the supremum forces $n\le S_2+\max(S_1,1/\sigma)^2$.

## 26 December 2026 · Paper VII, Theorem 2.2 before #294

The cone proof with the constants C_n. The new proof has the threshold (2M)^n.

### VII, Theorem 2.2 (`thm:odd`), threshold C_n

Let $C_n=T_n^{n/2}$, where $T_n$ is the positive root of
$\sum_{m=1}^{n-1}T^{-m}=\frac14\sin^2\frac\pi n\,T$; so $C_3=4.4440\ldots$, $C_5=30.659\ldots$, $C_7=307.12\ldots$, and
$T_n=2n/\pi+O(1)$ as $n\to\infty$. The following holds for every real $\lambda$ with $|\lambda|>C_nM^n$ (so $\lambda\ne0$; at $\lambda=0$ and $M=0$ the solutions are polynomials). Let
$\mu=\frac12\sin\frac\pi n\,|\lambda|^{1/n}$.
\begin{enumerate}

### VII, Theorem 2.2, proof of (i) by cones above C_n M^n

\emph{Scaling.} With $\tilde h_j(x)=s^{n-j}h_j(sx)$ and $\tilde u(x)=u(sx)$, $\tilde H\tilde u=s^n(Hu)(s\,\cdot)$, $\tilde
M=sM$, and $B$ is multiplied by $s^{n-1}$. For $M>0$ take $s=1/M$, and for $M=0$ take $s$ large.
Thus we may take $M\le1$ and $|\lambda|>C_n$. Then $\|h_j\|_\infty\le1$ for all $j$.

\emph{(i).} Let $\zeta$ be an $n$-th root of $z=-i\lambda$, $\omega=e^{2\pi i/n}$, $\Omega=\operatorname{diag}(\omega^b)$,
$D=\operatorname{diag}(\zeta^b)$ and $V=(\omega^{ab})$, $0\le a,b\le n-1$. For $w_u=DVv$ the equation becomes
$v'=(\zeta\Omega+R_1)v$, where $R_1=V^{-1}D^{-1}AD\,V$ and $A$ carries the terms $-h_j/i$ in the last row; its entries
are $O(|\zeta|^{j-(n-1)})=O(|\zeta|^{-1})$. Since $z$ is purely imaginary and $n$ is odd, exactly one root
$\zeta\omega^b$ is purely imaginary; the others are its rotations by the angles $\frac{2\pi j}n$, $1\le j\le n-1$, with
the real parts $\pm|\zeta|\sin\frac{2\pi j}n$, and $|\sin\frac{2\pi j}n|\ge\sin\frac\pi n$. So $k$ of them have real
part at least $\sin\frac\pi n|\zeta|=2\mu$ and $k$ at most $-2\mu$. Since $V/\sqrt n$ is unitary, $\|R_1\|$ is the length of
the last row of $D^{-1}AD$, which is $\bigl(\sum_{j\le n-2}|h_j|^2|\zeta|^{-2(n-1-j)}\bigr)^{1/2}\le\bigl(\sum_{m=1}^{n-1}T^{-m}\bigr)^{1/2}=:\delta$
with $T=|\lambda|^{2/n}$. After the shift by $\mu$ or by $-\mu$ the real parts are at least $\gamma=\mu$ or at most $-\gamma$, and
$\delta<\gamma$ follows from $|\lambda|>C_n$, since $C_n$ is defined by $\bigl(\sum_mT^{-m}\bigr)^{1/2}=\gamma$ and the left side decreases while $\gamma$ increases with $T$; the inequality must be strict for the cones. From here the proof of Theorem~I.\ref{I-thm:ac}(i) by cones applies word
for word, with the two shifts. For the stated asymptotic of $T_n$, its first summand gives
$T_n\ge2/\sin(\pi/n)$ and the infinite geometric sum gives $T_n(T_n-1)\le4/\sin^2(\pi/n)$.

### VII, Theorem 2.2, kernel identity, continuation disc by the shifted diagonal system

Fix $D,V$ at the real center $\lambda$ and write $v=e^{s x}\tilde v$, with $s=-\mu$ for $k$ even and
$s=\mu$ for $k$ odd. The shifted diagonal has gap $\mu$ and the perturbation has norm at most $\Delta<\mu$.
Changing the energy to $\nu$ adds only $-i(\nu-\lambda)$ to the bottom left entry of the jet matrix,
at cost $|\nu-\lambda|/r^{n-1}$ in the transformed norm. The jump construction in the proof of
Theorem~I.\ref{I-thm:boundary} applies in every finite dimension. Thus throughout the stated disc the
projector onto forward bounded shifted data along backward bounded shifted data is holomorphic,
uniformly bounded in $x'$ on smaller discs. Its rank is $p_-$.

For $\operatorname{Im}\nu>0$ and $k$ even, forward bounded shifted data give exponentially decaying
unshifted jets at $+\infty$, hence give $N_+(\nu)$ by dimension. The backward bounded shifted data
contain $N_-(\nu)$ since the shift damps the jets there, hence equal it. For $k$ odd the backward
bounded data give exponential decay at $-\infty$ and the forward bounded data contain $N_+(\nu)$.
This identifies both spaces for either parity. At the center they are the indicated sums by (i).
Transport back by $DV$ and apply Lemma~\ref{lem:odd}(iv) and the entire dependence of the transfer
matrix on $\nu$ to obtain the continuation.

### VII, Theorem 2.2, estimates and absence of zeros above C_n M^n

\emph{The estimates in (iii) and (iv).} The diagonal is $-i[P]_{1n}$ and the projector is bounded
uniformly in the base point. Hence the kernel identity gives boundedness of $\varphi$, and its jet is
bounded by the local estimate in Lemma~\ref{lem:odd}. For the free operator the central plane wave
of modulus one has $B(\varphi,\varphi)=n(-1)^kr^{n-1}$ by the antidiagonal formula. To compare the
two diagonals take $|\nu-\lambda|\le c_n|\lambda|$ with $c_n>0$ sufficiently small and $r$ large
compared to $M$. Keep the shift fixed but now use $D(\nu)$ with the continued root. The leading exponents
change by $O_n(c_nr)$, leaving a gap of at least $\mu/2$. The perturbation is $O_n(M^2/r)$, so
the projector estimate of Theorem~I.\ref{I-thm:boundary} gives a difference $O_n(M^2/r^2)$ from the
free projector in these coordinates. Entry $(1,n)$ gains the factor $O_n(r^{1-n})$ on returning to jets.
Cauchy's formula on this smaller disc and the free diagonal give the derivative estimates. Taking $l=0$
in the kernel identity gives (iii)'s asymptotic bound without any bounds on derivatives in its constants.

\emph{Absence of zeros.} For $n=3$ this is Theorem~I.\ref{I-thm:onesided}. Let $n\ge5$, and suppose that $\varphi$ vanishes at zero, after translation. Set $t=\mu x$,
write $y(t)=v(t/\mu)$, and let $W=\sup_t e^{-\sigma|t|}|y(t)|$, finite and positive, with $\sigma=\frac12$ for $n=5$ and $\sigma=\frac37$ for $n\ge7$.
The absolute real parts off the center, in some order, are
$d_j=2\sin(\pi j/n)/\sin(\pi/n)$, $1\le j<n$, since multiplication by two permutes the nonzero residues.
Let $\theta\le1$ bound the norm of the perturbation in units of $\mu$. Every component of the forcing is bounded by $\theta W e^{\sigma|t|}/\sqrt n$, since its range is the line
of $V^{-1}e_n$, whose components have equal moduli. Integrate each noncentral equation from the end where
its homogeneous mode grows. With $b_j=(d_j-\sigma)^{-1}$ and $S_a=\sum_j b_j^a$ this gives
\[
 |y_j(t)|\le b_j\theta W e^{\sigma|t|}/\sqrt n,\qquad |y_c(0)|\le S_1\theta W/\sqrt n .
\]
The second bound uses cancellation in the first row at zero. Integrating the central equation from zero yields
\[
 e^{-\sigma|t|}|y_c(t)|\le\frac{\theta W}{\sqrt n}
 \left(S_1 e^{-\sigma|t|}+\frac{1-e^{-\sigma|t|}}\sigma\right).
\]
Squaring and taking the supremum forces $n\le\theta^2\bigl(S_2+\max(S_1,1/\sigma)^2\bigr)$.

For $n=5$ the numbers $d_j$ are $2$ and $1+\sqrt5$, each twice, and the bracket is less than $5.418$. If $|\lambda|\ge\frac98C_5M^5$, we may take $\theta^2=(8/9)^{4/5}$, since $\Delta/\mu$ decreases at least like $|\lambda|^{-2/n}$, and $5.418\,\theta^2<5$. For $n\ge7$ take $\theta=1$.

### VII, Theorem 2.2, absence of zeros, end

For $n=7,9$ the right side is less than $6.87,8.36$, respectively. Indeed lower bounds for
$d_1,\dots,d_k$ are $(2,3.60,4.49)$ and $(2,3.75,5.06,5.75)$, repeated in reverse.
These follow from $d_0=0$, $d_{j+1}=2\cos(\pi/n)d_j-d_{j-1}$ using the degree-six lower Taylor
bound for cosine at $22/(7n)$. For $n\ge11$,
\[
 \sum_jd_j^{-2}=\frac{(n^2-1)\sin^2(\pi/n)}{12}<\frac{\pi^2}{12},
 \qquad \sum_jd_j^{-1}\le\log\cot\frac{\pi}{4n}<\log(4n/\pi).
\]
The first formula follows by differentiating the logarithm of the sine multiplication formula twice
and taking the constant term at zero. For the second, convexity of $\csc t$ on $(0,\pi)$ bounds its midpoint values by the
averages on intervals of width $\pi/n$ and integrate from $\pi/(2n)$ to $\pi-\pi/(2n)$.
Since $d_j\ge2$, $b_j\le(14/11)d_j^{-1}$ and $b_j-d_j^{-1}\le(6/11)d_j^{-2}$.
Thus $S_2<1.34$ and $S_1<\log(4n/\pi)+0.45$. But
$1.34+(\log(4n/\pi)+0.45)^2<n$ at $11$ and the derivative of the left side is below one thereafter.
This contradiction proves nonvanishing in every case.

## 26 December 2026 · Paper I, Theorem 4.5 and Proposition 4.8 before #298

The cone proof with the constant 4.45. One Fourier estimate replaces it and gives 2√2 without the norm of q_{1,x}.

### I, Theorem 4.5 (`thm:ac`), the splitting by cones for |λ| ≥ 4.45 M³, M with the norm of q_{1,x}

invariant under this change, with $\lambda$ replaced by $s^3\lambda$. With $s=1/M$ it is enough to prove them for
$\|q_1\|_\infty\le1$, $\|q_{1,x}\|_\infty+\|p\|_\infty\le1$ (that is, $M\le1$) and $|\lambda|\ge C$. If $M=0$, $H$ is the free operator and
everything below holds for all $\lambda\ne0$.

\emph{Splittings by cones.} We give a Lyapunov argument that also controls the directions of the solutions.
Let $\tilde v'=(\Theta+R(x))\tilde v$ on $\C^3$, with $\Theta$ constant and diagonal and $R$ measurable with
$\|R(x)\|\le\delta$ for all $x$. Let the indices split into $I_+\ne\emptyset$ and $I_-\ne\emptyset$ with
$\operatorname{Re}\Theta_{jj}\ge\gamma$ on $I_+$ and $\le-\gamma$ on $I_-$, write $\tilde v=v_++v_-$ accordingly, and let
$\delta<\gamma$. Then $V=|v_+|^2-|v_-|^2$ satisfies, along solutions,
\[
V'\ge2\gamma|\tilde v|^2-2\bigl(|v_+|\,|(R\tilde v)_+|+|v_-|\,|(R\tilde v)_-|\bigr)\ge2(\gamma-\delta)|\tilde v|^2 .
\]
(a) If $V(x_0)>0$, then $V'\ge2(\gamma-\delta)V$ as long as $V\ge0$, so $V$ grows exponentially and the solution is
unbounded on $[x_0,\infty)$; if $V(x_0)<0$, it is unbounded on $(-\infty,x_0]$. (b) So a solution that is bounded on
$[0,\infty)$ has $V\le0$ on $\R$; then $\int_x^\infty|\tilde v|^2\le|V(x)|/(2(\gamma-\delta))\le|\tilde v(x)|^2/(2(\gamma-\delta))$,
so this integral, and with it $\tilde v$ (whose derivative is at most a constant times $|\tilde v|$), decays
exponentially. The solutions with $v_+(L)=0$ form a subspace of dimension $|I_-|$ with $V\le0$ on $(-\infty,L]$, by (a);
a limit point as $L\to\infty$ in the Grassmannian is a subspace of dimension $|I_-|$ with $V\le0$ on $\R$. In the same way
there is a subspace of dimension $|I_+|$ with $V\ge0$ on $\R$, and the two meet only in $0$, because $V\equiv0$ forces
$\tilde v=0$. Hence the solutions bounded on $[0,\infty)$ form a subspace $S$ of dimension $|I_-|$, those bounded on
$(-\infty,0]$ a subspace $U$ of dimension $|I_+|$, they decay exponentially there, and $S\oplus U$ is the whole space.
(c) If $\Theta$ and $R$ depend continuously on a parameter, uniformly in $x$, with the same $\gamma$ and $\delta$, then
$S$ and $U$ (as subspaces of initial values at $0$) depend continuously on it: a limit of the subspaces $S$ consists of
solutions with $V\le0$ on $\R$ for the limit parameter, and has the right dimension. (d) If moreover
$\delta<\gamma\rho/(1+\rho^2)$ with $0<\rho\le1$, then $|v_+|\le\rho|v_-|$ on $S$ and $|v_-|\le\rho|v_+|$ on $U$: where
$V_\rho=|v_+|^2-\rho^2|v_-|^2\ge0$, the estimates $|\tilde v|\le|v_+|(1+\rho^{-2})^{1/2}$ and
$(|v_+|^2+\rho^4|v_-|^2)^{1/2}\le|v_+|(1+\rho^2)^{1/2}$ give
$V_\rho'\ge2\bigl(\gamma-\delta(1+\rho^2)/\rho\bigr)|v_+|^2$, and (a) applies to $V_\rho$; $U$ is symmetric.

\emph{(i).} We use the proof of Theorem~\ref{thm:boundary} with $T_N=1$: for $w=DVv$ the equation is
$v'=(\zeta\Omega+R_1)v$, where $R_1=V^{-1}D^{-1}\hat QDV$ and $\hat Q$ has the only nonzero row
$(-ip-\frac12q_{1,x},\,-q_1,\,0)$, the third. Since $V/\sqrt3$ is unitary, $\|R_1\|$ is the length of the third row of
$D^{-1}\hat QD$, that is $\bigl(|p+\frac i2q_{1,x}|^2|\zeta|^{-4}+|q_1|^2|\zeta|^{-2}\bigr)^{1/2}\le\bigl(|\lambda|^{-4/3}+|\lambda|^{-2/3}\bigr)^{1/2}=:\delta$,
because $|q_1|\le1$ and $|p|+|q_{1,x}|\le1$. For $M=0$ take $\delta=0$. The exponents $\omega^j\zeta$ have the real parts $\frac{\sqrt3}2|\zeta|$, $0$ and $-\frac{\sqrt3}2|\zeta|$,
in an order that depends on the sign of $\lambda$; let $e_c$ and $e_{ss}$ be the unit vectors that belong to the
second and the third. After the shift $v=e^{\mu x}\tilde v$ the real parts are $\ge\gamma$ for the first index and
$\le-\gamma$ for the others, $\gamma=\frac{\sqrt3}4|\zeta|$, also for $\operatorname{Im}\lambda>0$; after the shift
$v=e^{-\mu x}\tilde v$ they are $\le-\gamma$ for $e_{ss}$ and $\ge\gamma$ for the others. The condition $\delta<\gamma$ reads
$t+1<\frac3{16}t^3$ with $t=|\lambda|^{2/3}$, and it holds for $|\lambda|\ge4.45$ (the root is $t=2.7030\ldots$,
$t^{3/2}=4.4440\ldots$). So the cones apply. The first shift gives the plane $K^s$ and the line $K^u$ of
Theorem~\ref{thm:boundary}(i), continuous in $\lambda$ on $\operatorname{Im}\lambda\ge0$, $|\lambda|\ge4.45$, by (c). The
second gives a line $K^{ss}$, on which $e^{\mu x}w_u$ is bounded on $[0,\infty)$, and a plane $K^{cu}$, on which
$e^{\mu x}w_u$ is bounded on $(-\infty,0]$. By (b), with some $a>0$ and $C$ depending on $\lambda$,
\begin{equation}\label{eq:rates2}
\begin{aligned}
|w_u(x)|&\le Ce^{-(\mu+a)(x-x')}|w_u(x')|&&(x\ge x',\ u\in K^{ss}),\\
|w_u(x)|&\le Ce^{(\mu-a)(x'-x)}|w_u(x')|&&(x\le x',\ u\in K^{cu}).
\end{aligned}
\end{equation}
Clearly $K^{ss}\subset K^s$ and $K^u\subset K^{cu}$, and $K^{ss}\cap K^{cu}=0$. So the planes $K^s$ and $K^{cu}$ are
different, $K^c=K^s\cap K^{cu}$ is a line, it consists of the solutions with $e^{-\mu|x|}w_u$ bounded,
$K^s=K^c\oplus K^{ss}$, and the three lines span the space.

### I, Theorem 4.5(iii), by the cones (d)

\emph{(iii).} First, $\varphi$ is bounded. In the setting of the cones, a solution in $S$ has
$-V(x)\ge2(\gamma-\delta)\int_x^\infty|\tilde v|^2\ge c_0|\tilde v(x)|^2$ with a constant $c_0>0$, by (b) and because
$|\tilde v|$ changes at a bounded rate; likewise $V\ge c_0|\tilde v|^2$ on $U$. So at every $x$ the two subspaces lie in
the cones $|v_+|\le\theta|v_-|$ and $|v_-|\le\theta|v_+|$ with a fixed $\theta<1$, and the projector onto $S$ along $U$ is
bounded uniformly in $x$. Hence $\Pi^s(x,\lambda)$ is bounded in $x$, and by (iv) and (v), whose proofs do not use
(iii), $|\varphi(x)|^2=2\operatorname{Im}G_H(x,x,\lambda+i0)=-2\operatorname{Re}[\Pi^s(x,\lambda)]_{13}$ for
$B(\varphi,\varphi)=-1$. The free case follows directly from the plane wave below. For $M>0$ let $\rho=2\delta/\gamma$, which is $O(|\lambda|^{-2/3})$, and let $C_1$ be such
that $\rho\le\frac12$ for $|\lambda|\ge C_1$; then $\delta<\gamma\rho/(1+\rho^2)$. Write $v=e^{\mu x}\tilde v$ for the jet of $\varphi$ in the coordinates of the first shift. By (d),
$|v_1|\le\rho(|v_c|+|v_{ss}|)$ on $K^s\ni\varphi$, and, from the second shift, $|v_{ss}|\le\rho(|v_1|+|v_c|)$ on
$K^{cu}\ni\varphi$, where $v_1$, $v_c$, $v_{ss}$ are the components (the shifts multiply all of them by the same factor). Together
$|v_1|,|v_{ss}|\le\frac\rho{1-\rho}|v_c|$. So the jet of $\varphi$ at $x$ is
$c(x)\,DV(e_c+O(\zeta^{-2}))$ with a scalar $c(x)=v_c(x)$, uniformly in $x$. Now $DVe_c=(1,ik,-k^2)^T$, where $ik$ is the purely imaginary
cube root of $z$, so that $k$ is the real cube root of $\lambda$; and $DV$ maps a vector of size $O(\zeta^{-2})$ to
$(O(k^{-2}),O(k^{-1}),O(1))^T$. So $w_\varphi=c(x)\,(1+O(k^{-2}),\ ik+O(k^{-1}),\ -k^2+O(1))^T$, and by the matrix of
$B$,
\[
B(\varphi,\varphi)=|c(x)|^2\bigl(-3k^2+O(1)\bigr),\qquad|\varphi(x)|^2=|c(x)|^2\bigl(1+O(k^{-2})\bigr).
\]
For the free operator $\varphi=e^{ikx}$ and $B(\varphi,\varphi)=-3k^2$.
That $\varphi$ has no zeros in the full range is proved in Theorem~\ref{thm:onesided}, which uses only (iv)--(vi).

### I, Theorem 4.5(iv), continuation disc in the diagonal system

\emph{(iv).} Fix the real center $\lambda$ and keep $D,V$ and the first shift fixed. Replacing
$\lambda$ by $\nu$ adds only $-i(\nu-\lambda)$ to the bottom left entry of the jet matrix.
In the transformed system this costs $|\nu-\lambda|/r^2$ in operator norm. Hence throughout the
stated disc the perturbation is strictly smaller than $\gamma$. The jump construction in the proof
of Theorem~\ref{thm:boundary}, with $d=\gamma$, gives a holomorphic projector $\Pi^s(x',\nu)$
in jet coordinates. For $\operatorname{Im}\nu>0$ the same argument there identifies the right
and left jets of $G_H(\cdot,x',\nu)$ at $x'$ as
\[
 w_R=-i\,\Pi^s(x',\nu)e_3,\qquad w_L=i\,(1-\Pi^s(x',\nu))e_3 .
\]

### I, Theorem 4.5(v), derivative estimate in the diagonal system

For the derivative estimate take $|\nu-\lambda|\le c|\lambda|$ with a sufficiently small absolute $c$
and $r$ large compared to $M$. Use $D(\nu)$ with the continued root, keeping the shift fixed as in
Theorem~\ref{thm:boundary}(vi). The diagonal gap is at least $\gamma/2$ and the transformed perturbation
is $O(M^2/r)$. Hence the projector changes from the free one by $O(M^2/r^2)$ in these coordinates,
so the continued diagonal differs from $G_0(\nu)$ by $O(M^2/r^4)$ throughout the smaller disc.
Apply Cauchy's formula and take imaginary parts on the real axis.

### I, discussion of the constant after Theorem 4.5

The constant $C=4.45$ comes from the cones in the proof, which use only the size of the perturbation; it is not
optimal. A lower bound for the best constant comes from constant coefficients: for $q_1=c>0$ and
$p=c^{3/2}$ the operator acts on $e^{ikx}$ as $k^3-ck-p$, which takes every value $\lambda$ with
$|\lambda+p|<2(c/3)^{3/2}$ three times, so the spectrum has multiplicity three there, and $M=c^{1/2}$. These values
come as close as we like to $-\bigl(1+\frac2{3\sqrt3}\bigr)M^3$. Hence
\[
C\ge1+\frac2{3\sqrt3}=1.3849\ldots
\]
for every constant with which the theorem holds. The rate $\mu$ in (i) gives more. For $q_1=1$ and $p=-1$ ($M=1$) and
$\lambda>1+\frac2{3\sqrt3}$ the solutions are $e^{ikx}$ with $k^3-k+1=\lambda$: one real root $r$ and the pair
$-\frac r2\pm i\eta$, $\eta=\frac12(3r^2-4)^{1/2}$. Part (i) needs a solution that decays at $-\infty$ at the rate $\mu$,
that is $\eta\ge\frac{\sqrt3}4\lambda^{1/3}$, and this fails up to the value $\lambda_*=r^3-r+1$ at which
$(r^3-r+1)^2=\frac{64}{27}(3r^2-4)^3$, $r>2/\sqrt3$. So
\[
C\ge\lambda_*=1.9498\ldots
\]
for the rate in (i). Proposition~\ref{prop:lyapunov} below gives this rate from $2M^3$,
and Theorem~\ref{thm:onesided} gives multiplicity one above the sharp threshold $(1+2/(3\sqrt3))M_0^3$. Among constant coefficients with $M\le1$ the pair $(1,-1)$, and $(1,1)$ for $\lambda<0$, is the worst case.

### I, Proposition 4.8 (`prop:lyapunov`), the splitting at the rate (√3/4)|λ|^{1/3} from 2 M_0³ by a constant matrix

\subsection*{The rate of the splitting from $2M^3$}
A constant Hermitian form that is not diagonal lowers the constant $4.45$ for the splitting with the rate $\mu$ of Theorem~\ref{thm:ac}(i) to $2$. The third coordinate $u''+q_1u/2$ removes $q_{1,x}$ from the first-order system, so the form need be tested at
four coefficient pairs only.

\begin{proposition}\label{prop:lyapunov}
Under the hypotheses on the coefficients in Theorem~\ref{thm:ac}, set
$M_0=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$. For each real $\lambda\ne0$ with $|\lambda|\ge2M_0^3$ parts (i) and (ii) of that theorem hold, also with the larger rate
$\frac{11}{20}(|\lambda|/2)^{1/3}$ in place of $\mu=\frac{\sqrt3}4|\lambda|^{1/3}$.
\end{proposition}

\begin{proof}
Scale by $s=(2/|\lambda|)^{1/3}$ as in Theorem~\ref{thm:ac}. The new energy is $\pm2$ and $|q_1|,|p|\le1$. Use the modified jet $y=(u,u',u''+q_1u/2)^t$, uniformly equivalent to the ordinary jet. At energy $2$ and with $a=\frac{11}{20}$, $v=e^{-ax}y$ satisfies $v'=Nv$, where
\[
 N=\begin{pmatrix}-a&1&0\\ b&-a&1\\ -i(2+p)&b&-a\end{pmatrix},\quad b=-\frac{q_1}2,\qquad
 A=\begin{pmatrix}2&6+2i&3+7i\\ 6-2i&3&4+3i\\ 3-7i&4-3i&3\end{pmatrix}.
\]
Put $F=AN+N^*A$. At the four corners $(b,p)=(\pm\frac12,\pm1)$ the leading principal minors of $F$ exceed $5$, $3$, $2$, by a computation with rational numbers. For instance they are $\frac{29}5,\frac{321}{100},\frac{1487}{500}$ at $(-\frac12,-1)$. As $F$ is affine in $(b,p)$, $F\ge cI$ on the rectangle for some $c>0$, so $(v^*Av)'\ge c|v|^2$. At $b=p=0$ the matrix $N$ has one growing and two
decaying modes, since $0<a<\sqrt3\,2^{1/3}/2$. Integration on these subspaces toward their decaying ends gives the inertia $(1,2)$ of $A$.
For $e^{ax}y$ the matrix of the equation is $-J\overline NJ$, $J=\operatorname{diag}(1,-1,1)$, so the form $-J\overline AJ$ works and has inertia $(2,1)$. At energy $-2$ conjugate both forms and replace $p$ by $-p$.

The cone proof (a), (b) of Theorem~\ref{thm:ac} now applies to each shifted system, since $|v^*Av|\le\|A\||v|^2$, and gives a line and a plane for each shift, as in part (i) there. The proofs of (i) and (ii) there use only these spaces and their rates. So (i) and (ii) hold with the rate $a/s$. This exceeds $\mu$, since $\frac{11}{20}\,2^{-1/3}>\frac{\sqrt3}4$, and as $\varphi$ is bounded by Theorem~\ref{thm:onesided}, (i) holds with $\mu$ too.
\end{proof}

\begin{status}
Proved above. The script \texttt{check\_cubic\_forms.py} checks the change of variables, the minors at both signs and both shifts and the comparison of rates exactly, and the same for three other constants down to $1.405$ with smaller rates. The certificates are verified in Lean (\texttt{lean/Boussinesq/Cubic.lean}, \texttt{CubicExtra.lean}). The cone argument is not formalized.
An earlier version proved the sharp threshold of Theorem~\ref{thm:onesided} a second time, by a shift that varies with the coefficients (\texttt{check\_sharp\_threshold.py}, \texttt{Sharp48.lean}, notes/draft-history.md). The best constant for the rate $\mu$ lies between $1.9498\ldots$ and $2$. For the literature see the status note after Theorem~\ref{thm:ac}. Priority remains open.
\end{status}

## 27 December 2026 · Codex · X.5.1(iv) · #302

Replaced the perturbative reduction by direct simplicity for every compact change of the potential.

By (i) for $j=3$ we can arrange that zero is simple by a compactly supported change of $V$. Fix such a $V$.

## 27 December 2026 · Codex · #277 note, replaced by #302

These hypotheses do not see changes of Q on a bounded set. So zero is an eigenvalue of H_Q + M_3(g) for **every** real g in
C_c^infinity, small or large, and u' = y_1 y_2 does not vanish on any interval, so u is not a polynomial there.

## 27 December 2026 · Claude · III.2.4, III.2.6, VII.4.1(iv), VII.4.2(iii) · #301

The multiplicity on the set where all exponents vanish was proved in both papers, and in III by an argument older than Theorem I.5.1. The passages below were removed. Statements that remain keep their numbers.

### III.2.4(ii), old statement

```tex
\item[(ii)] For $P$-almost every $\omega$, $\operatorname{Im}G_{H_\omega}(0,0,\lambda+i0)>0$ for almost every $\lambda\in A$. So the absolutely continuous spectrum
of $H_\omega$ contains the essential closure of $A$; with Proposition~\ref{prop:ip}(iv), the absolutely continuous spectrum of multiplicity two
or three lies in the essential closure of $A$, which lies in the absolutely continuous spectrum.
```

### III.2.4(ii), old proof by Hilbert--Schmidt norms (before Theorem I.5.1 was available)

```tex
(ii) At such $E$ and $\omega$, $\operatorname{Im}G(E+i0)=a(E+i0)>0$. The same holds at every $x$ except isolated points: the
jets at $x$ are $\Phi(x,\lambda)v$ and $\Phi(x,\lambda)u$, $\Phi$ is continuous up to $\varepsilon=0$, and at real $E$ it preserves $B$, so the
limit lines at $x$ exist, lie in $\mathbb D$ and are equal; and $G_{H_\omega}(x,x,\lambda)=i\,v_1(x)\overline{u_1(x)}/B(v,u)$ with $B(v,u)$
independent of $x$. To pass to the spectrum, let $\chi$ be the indicator of $[-1,1]$, $E_\omega(\cdot)$ the spectral projections of
$H_\omega$, $(e_j)$ an orthonormal basis of $L^2$, and $\nu(\Delta)=\|E_\omega(\Delta)\chi\|_{HS}^2=\sum_j\mu_{\chi e_j}(\Delta)$, with
$\mu_f$ the spectral measure of $f$. With $R=(H_\omega-\lambda)^{-1}$ and $\operatorname{Im}G_{H_\omega}(x,x,\lambda)=
\varepsilon\int|G_{H_\omega}(x,y,\lambda)|^2dy$ (the resolvent identity),
\[
\int_{-1}^1\operatorname{Im}G_{H_\omega}(x,x,E+i\varepsilon)\,dx=\varepsilon\|\chi R\|_{HS}^2=\sum_j\int\frac{\varepsilon\,d\mu_{\chi e_j}(t)}{|t-\lambda|^2}
=\int\frac{\varepsilon\,d\nu(t)}{(t-E)^2+\varepsilon^2} .
\]
At $\lambda=i$ this shows $\int d\nu/(1+t^2)<\infty$, so the right side is the Poisson integral of $\nu$, which tends to $\pi$ times
the density of the absolutely continuous part of $\nu$ at almost every $E$. Let $K\subset A$ have positive measure, and let $S$ be a null
set with $E_\omega(\R\setminus S)$ the absolutely continuous part of $E_\omega$. If $E_\omega(K)$ had no absolutely continuous part,
then $E_\omega(K\setminus S)=0$, so $\nu(K\setminus S)=0$ and the left side would tend to zero at almost every $E\in K$; but by Fatou's
lemma its lower limit is at least $\int_{-1}^1\operatorname{Im}G_{H_\omega}(x,x,E+i0)\,dx>0$ at almost every $E\in A$, for almost every
$\omega$ (Fubini). So the absolutely continuous part of $E_\omega$ charges every subset of $A$ of positive measure.
```

### III.2.4, old remarks after the proof

```tex
For Schr\"odinger operators (iv) would say that the absolutely continuous spectrum is empty \cite[Theorems~0 and~3]{Si83}. For
$H$ it never is: the one oscillating solution of $i\partial^3$ at each real energy carries absolutely continuous spectrum of
multiplicity one at high energy whatever the coefficients are, and randomness can only remove the multiplicity that comes from
$\gamma=0$; by Theorem~\ref{thm:chiral} below the absolutely continuous spectrum is in fact $\R$. Whether $H$ with non-deterministic
coefficients has any point spectrum in general is left open; the count of conditions after Proposition~IV.\ref{IV-prop:cs} (an eigenvalue costs two real
conditions on the coefficients of compact support) suggests that eigenvalues are rare. The multiplicity on $A$ is three: Corollary~\ref{cor:mult3} below.
```

### III.2.6, old proof (now the proof of III.2.4(ii))

```tex
Fix a realization in the full-measure sets of Theorems~\ref{thm:kotani}(i)
and~\ref{thm:chiral}(iii). The latter already gives multiplicity one almost
everywhere on $\{\gamma>0\}$. Almost everywhere on $\{\gamma=0\}$ the two
limit lines coincide by reflectionlessness. Their pairing is nonzero by
Theorem~I.\ref{I-thm:acmult}(i), so the common line in the closed ball is
positive. Hence the rank is $1+1+1=3$ by parts (ii) and (iii) of that theorem.
```

### VII.4.1(iv), old proof of the upper bound (the argument of III.2.2(iv) written out)

```tex
$\omega$ and Lebesgue-almost every $\lambda$. Fix such an $\omega$. By Theorem~\ref{thm:acodd}(ii) the matrix $\mathcal K=\mathcal K(\lambda+i0)$ is positive semidefinite for almost every
$\lambda$, and by Theorem~\ref{thm:acodd}(i), with $x=x'$,
\[
\operatorname{Im}G_{H_\omega}(x,x,\lambda+i0)=e_1^T\Phi(x,\lambda)\,\mathcal K\,\Phi(x,\lambda)^*e_1=\sum_{j=1}^n|u_j(x,\lambda)|^2,\qquad
u_j(x,\lambda)=e_1^T\Phi(x,\lambda)\mathcal K^{1/2}e_j ,
\]
and the $u_j(\cdot,\lambda)$ are solutions of $H_\omega u=\lambda u$ whose jets at $0$ span the range of $\mathcal K$. For fixed $x$,
$G_{H_\omega}(x,x,\cdot)$ is a Herglotz function, so its boundary values satisfy
$\frac1\pi\int\operatorname{Im}G_{H_\omega}(x,x,\lambda+i0)\,\frac{d\lambda}{1+\lambda^2}\le\operatorname{Im}G_{H_\omega}(x,x,i)=\int|G_{H_\omega}(y,x,i)|^2dy$
(the resolvent identity), and this is bounded uniformly in $x$, since the resolvent maps $L^2$ boundedly to $W^{n,2}(\R)$ (Lemma~\ref{lem:odd}(i)) and point
evaluation is bounded on $W^{1,2}(\R)$ uniformly in the point. By Tonelli's theorem
\[
\int_\R\frac{d\lambda}{1+\lambda^2}\int_\R\frac{dx}{1+x^2}\sum_j|u_j(x,\lambda)|^2<\infty ,
\]
so for almost every $\lambda$ each $u_j(\cdot,\lambda)$ has $\int|u_j|^2(1+x^2)^{-1}dx<\infty$. As in Proposition~III.\ref{III-prop:ip}(iv),
$|w_u(x)|\le C\|u\|_{L^2(x-1,x+1)}\le C'(1+|x|)$ for such solutions, so their jets lie in $F^+_{\le0}\cap F^-_{\le0}$, which has dimension
$n-2r(\lambda)$ by the proof of (iii). So $\operatorname{rank}\mathcal K\le n-2r(\lambda)$, and $m_\omega(\lambda)\le n-2r(\lambda)$ for almost every
$\lambda$ by Theorem~\ref{thm:acodd}(ii).
```

### VII.4.2(iii), old statement (contained in VII.4.8)

```tex
\item[(iii)] For $P$-almost every $\omega$, the multiplicity is $n-2r(\lambda)$ at almost every $\lambda$ with $r(\lambda)=0$ or
$r(\lambda)=k$.
```

## #306, 27 December 2026 · Claude: Paper VI, Section 9, the old theorems for every phase

The four statements and proofs `thm:hulltransport` (old form), `thm:continuumhull`, `thm:mixedhull` and `thm:movinghull` are now one theorem. The text below has the proof by continuity in L¹ from the determinant one, the L^{1/2} bound for Cauchy transforms, and the localization in energy, which the new proof does not need.

```tex
\medskip
\noindent\textbf{Strict ergodicity and homogeneous spectra.}
For the qualitative conclusion the number of gaps can be arbitrary.
Call $J$ reflectionless on $S$ if $G(n,n;E+i0)$ is purely imaginary for almost every
$E\in S$ at every site. A compact set $S$ of positive diameter is homogeneous if
$|S\cap(E-r,E+r)|\ge c_S r$ for $E\in S$, $0<r<\operatorname{diam}S$, with $c_S>0$.

\begin{theorem}\label{thm:hulltransport}
Suppose the Jacobi family of Section~\ref{sec:jacobi}, with $0<c\le f_1\le C$ and $|f_2|\le C$, has continuous coefficient functions
on a compact metric space $\Omega$, and $T$ is a minimal uniquely ergodic homeomorphism.
Assume $J_\omega$ has purely absolutely continuous spectrum for every $\omega$.
Let $S$ be the essential support of the spectral measures, common modulo null sets
as shown below. Then at every phase, with $v=1/(\pi k')$ and
$\mathcal V_\omega=\mathcal U_\omega^{-1}\operatorname{diag}(v,-v)\mathcal U_\omega$
in the two-channel representation on $S$,
\[
 \frac1t\int_0^t U_s^* A U_s f\,ds\longrightarrow\mathcal V_\omega f
 \quad(f\in\ell^2(\Z)),\qquad
 \frac1t U_t^*XU_t f\longrightarrow\mathcal V_\omega f
 \quad(f\in D(X)).
\]
The limits as $t\to\pm\infty$ are in norm, uniformly in $\omega$ for each fixed $f$, and
$\ker\mathcal V_\omega=\{0\}$. In particular, every two-sided reflectionless Jacobi matrix
with positive off-diagonals and homogeneous spectrum has strong ballistic transport
for every nonzero $f\in D(X)$. So does the almost Mathieu operator with $a(n)=1$,
$b(n)=2\lambda\cos(2\pi(\theta+n\alpha))$ for every $|\lambda|<1$, irrational
$\alpha$ and every $\theta$, with convergence uniform in $\theta$ for fixed $\alpha,\lambda,f$.
\end{theorem}

\begin{proof}
\emph{A common measurable support.}
Decouple $J_\omega$ across one bond. Let $S_\omega$ be the union of the positivity
sets of the absolutely continuous densities for the two half-line endpoint vectors.
These vectors are cyclic on their respective half-lines, and the coupling is finite rank.
By Kato--Rosenblum, $S_\omega$ represents the absolutely continuous measure class
of $J_\omega$, modulo null sets. We use the positivity sets, without taking closures.

Fix any two phases $\omega,\omega'$. Minimality and continuity make $J_{\omega'}$
a right limit of the right half-line at $\omega$. Take $n_j\to+\infty$ with
$T^{n_j}\omega\to\omega'$. Thus $J_{\omega'}$ is reflectionless on the first
positivity set by Remling \cite[pp.~129--130, Theorem~1.4]{Re11}.
Applying the same argument in the negative direction, with the spatial order
reversed on both operators, gives reflectionlessness on the second set as well.
Here the reflectionless condition on all diagonal entries is invariant under
reversal. Hence $S_\omega\subset S_{\omega'}$ modulo null sets by
\cite[Proposition~4.1(b)]{Re11}, and interchange of the phases gives equality.
Choose one bounded Borel representative $S$. All phases are reflectionless on
$S$, and pure absolute continuity ensures that all spectral measures are carried
by $S$. This is the only use of minimality.

\emph{Boundary data at an individual phase.}
For each $\omega$, take upper boundary values at almost every $E\in S$.
All entries exist and are finite by polarization, and $g_n=G(n,n)=i d_n$ with $d_n>0$
(apply \cite[Theorem~B.8(ii)]{Te00} also to $-1/g_n$).
Set $h_n=2a(n)G(n,n+1)-1$. The Green kernel and the resolvent equation give
\[
 h_n^2=1+4a(n)^2g_ng_{n+1},\qquad
 h_n+h_{n-1}=2(E-b(n))g_n .
\]
Thus $h_n$ is real or purely imaginary. If real and nonzero it forces $h_{n-1}$ real
and $E=b(n)$, which we may exclude. As in Theorem~\ref{thm:finitegapvelocity},
the two Weyl ratios are conjugates. For the right solution normalized by
$\varphi_\omega(0)=\sqrt{d_0}$ we have
\[
 W(\overline\varphi,\varphi)=i,\quad |\varphi(n)|^2=d_n,\quad
 G(n,l)=i\overline{\varphi(n)}\varphi(l)\quad(n\le l).
\]
These formulas give the unitary $\mathcal U_\omega$ of Proposition~\ref{prop:rep}
by its proof, since the diagonal measures are purely absolutely continuous.
In particular $\int_S d_n\,dE=\pi$. By covariance and averaging,
$m=\int_\Omega d_0\,d\mu=\pi k'$ is positive and finite almost everywhere on $S$.
Averaging $d_0+d_1\ge 1/a(0)$ gives $v=1/m\le 2\|a\|_\infty$.

\emph{Continuity in energy integral.}
The two-site matrix
\[
 B_\omega=2a(0)\operatorname{Im}\bigl(G(n,l)\bigr)_{n,l=0,1}
\]
is real positive definite of determinant one, by the Wronskian. If $\omega_j\to\omega$,
then $B_j\,dE\to B\,dE$ weakly on a fixed compact interval containing $S$. Indeed these are spectral matrix measures
times $2\pi a(0)$, and the operators converge strongly with a common bound.
Here and below subscripts $j$ denote $\omega_j$ and an omitted phase denotes $\omega$.
We claim $B_j\to B$ in $L^1(S)$. Write
\[
 z=(2,B_{00}-B_{11},2B_{01}),\qquad w=\operatorname{tr}B=|z|,\qquad u=z/w
\]
and likewise with subscript $j$; here $|z|^2=(\operatorname{tr}B)^2-4\det B+4$, so $w=|z|$ uses $\det B=1$, and $|u|=1$.
For every continuous vector function $p$ on that interval,
\[
 \int_S |u_j-p|^2 w_j\,dE
 =\int_S\bigl((1+|p|^2)w_j-2p\cdot z_j\bigr)\,dE
 \longrightarrow \int_S|u-p|^2w\,dE ,
\]
since the middle integrand is linear in the entries of $B_j$. Since $w_j,w\ge2$,
\[
 \|u_j-u\|_{L^2(S)}\le2^{-1/2}\Bigl(\Bigl(\int_S|u_j-p|^2w_j\,dE\Bigr)^{1/2}+\Bigl(\int_S|u-p|^2w\,dE\Bigr)^{1/2}\Bigr),
\]
and approximating $u$ in $L^2(w\,dE)$ by such $p$ gives $u_j\to u$ in $L^2(dE)$. The first coordinate of $u$ is $2/w$,
strictly positive almost everywhere, so $w_j\to w$ in measure. Testing the weak convergence with the constant
function gives $\int_Sw_j\,dE\to\int_Sw\,dE$. Along almost everywhere convergent subsequences dominated convergence gives
$\int_S\min(w_j,w)\,dE\to\int_Sw\,dE$, so
\[
 \int_S|w_j-w|\,dE=\int_Sw_j\,dE+\int_Sw\,dE-2\int_S\min(w_j,w)\,dE\longrightarrow0 ;
\]
no uniform pointwise bound on $w_j$ is needed. Now $z_j=w_j u_j\to z$ in $L^1$, proving the claim.

In particular $\varphi_j(0)\to\varphi(0)$ in measure, and so also at site one since
$\varphi(1)=(B_{01}-i)/(2a(0)\varphi(0))$. The recurrence gives convergence at every
fixed site. It is in $L^2(S)$ since $|\varphi_j(n)|^2=d_{j,n}$ converges in $L^1$
by the same argument at $T^n\omega$. Thus $\mathcal U_j\to\mathcal U$ strongly on
finitely supported vectors and hence everywhere. The adjoints converge strongly too,
by unitarity. In particular $\mathcal V_j\to\mathcal V$ strongly.

\emph{Two means in $L^1(S)$.}
For $N\to\infty$ we have, uniformly in $\omega$,
\begin{equation}\label{eq:hullmeans}
 \left\|\frac1N\sum_{n=0}^{N-1}d_n-m\right\|_1\longrightarrow0,\qquad
 \frac{F_N(\omega)}{N}\longrightarrow0,\qquad
 F_N(\omega)=\int_S\left|\sum_{n=0}^{N-1}\varphi_\omega(n)^2\right|dE .
\end{equation}
For the first assertion use unique ergodicity on the continuous $L^1$-valued function
$d_0$. The scalar uniform ergodic theorem follows by taking weak limits of empirical
probabilities, which must be invariant. The vector version follows by uniform
approximation by finite sums of continuous scalar functions times fixed vectors,
using a partition of unity.

For the second assertion $F_N$ is continuous by the $L^2$ continuity just proved.
Changing the base site multiplies the translated wave by a unimodular factor, so
\[
 F_{N+M}\le F_N+F_M\circ T^N,\qquad F_N\le\pi N .
\]
For $\mu$-almost every phase the integrand divided by $N$ tends to zero almost
everywhere on $S$, by Lemma~\ref{lem:means} and Theorem~\ref{thm:means} in their
Jacobi form. Indeed their proofs need only the covariant Weyl ratios, the integrable
diagonal density and the Wronskian identities above. The integrand divided by $N$
is bounded by the averages of $d_n$, which converge in $L^1$ by the first assertion
and hence are uniformly integrable for each phase.
Thus $F_N/N\to0$ almost surely and $\int_\Omega F_N\,d\mu/N\to0$.
For fixed $l\le N$, decompose into blocks of length $l$ and average over the $l$
possible starting offsets. Bounding both incomplete blocks gives
\[
 F_N(\omega)\le 2\pi l+\frac1l\sum_{n=0}^{N-1} F_l(T^n\omega).
\]
Divide by $N$, let $N\to\infty$ by unique ergodicity, then let $l\to\infty$.
This proves \eqref{eq:hullmeans}. The same bounds apply to blocks with arbitrary
starting sites, in particular on the negative half-line.

\emph{Resolvents with varying phase.}
Fix $\omega_j\to\omega$, $T_j\to\infty$, $a>0$, $\delta_j=a/T_j$ and $\sigma=\pm1$.
At any fixed pair of sites,
\[
 G_{\omega_j}(n,l;E+i\sigma\delta_j)\longrightarrow G_\omega(n,l;E+i\sigma0)
 \quad\text{in measure on } S .
\]
Indeed the spectral measures converge in total variation by the $L^2$ convergence
of the waves and the representation formula. To see why varying heights cause
no difficulty, for a positive finite measure $\lambda$ write $F(z)=\int(x-z)^{-1}d\lambda(x)$.
The positive harmonic function $H(z)=\operatorname{Re}\sqrt{-iF(z)}$ dominates
$|F(z)|^{1/2}/\sqrt2$. For $\delta>0$, $H(z+i\delta)$ is bounded in the upper
half-plane. Its Poisson formula at $i$ gives
\[
 \int_S |F(E+i\delta)|^{1/2}dE\le C_S H(i+i\delta)\le C_S\sqrt{\lambda(\R)} .
\]
Apply this to the positive and negative parts of the real measure difference,
then take the boundary limit for the fixed measure. The lower half-plane follows by
conjugation.

Take $f$ supported in $[-K,K]$. From any subsequence choose a further subsequence
on which the preceding convergence and the fixed-site wave convergence hold almost
everywhere for all sites. By \eqref{eq:hullmeans} and another diagonal selection we
can require, for almost every $E\in S$ and each rational $r>0$,
\[
 \delta_j\sum_{K<n\le K+r/\delta_j} C_j(n)
 \longrightarrow r\operatorname{diag}(m,-m)
\]
and likewise for $-K-r/\delta_j\le n<-K$, where $C_j$ is the matrix of
Lemma~\ref{lem:frame} formed with $\varphi_j$. Indeed each limit holds in $L^1(S)$
before selection. The positive first diagonal sums are monotone in $r$, and their
increments dominate all other increments. Thus both convergences are uniform on
compact $r$-intervals at each such energy.

For $\sigma=1$ put $u_j=(J_{\omega_j}-E-i\delta_j)^{-1}f$ and
$c_+=\langle\varphi_\omega,f\rangle$, $c_-=\langle\overline{\varphi_\omega},f\rangle$.
The initial frame coefficients at $K$ and $-K-1$ tend to $(ic_+,0)$ and $(0,ic_-)$
by fixed-site convergence. Moreover
$\delta_j\|u_j\|^2=\operatorname{Im}\langle f,u_j\rangle$ stays bounded
by convergence on the finite support of $f$.
The proof of Lemma~\ref{lem:averaging} therefore applies on each bounded interval
in the scaled coordinate. Its compactness estimate uses the bound just given and
the increments of the diagonal sums, and the limiting integral equation uses only
the convergence of the matrix sums, whose total variations on $[0,R]$
are bounded by twice the diagonal sums there.
The two limiting frames are $(ic_+e^{-mr},0)$ and $(0,ic_-e^{-mr})$.
Consequently for any bounded continuous $0\le h\le1$ and $R>0$,
\[
 \delta_j\sum_{K<n\le K+R/\delta_j}|u_j(n)|^2 h(n/T_j)
 \longrightarrow |c_+|^2\int_0^R m e^{-2mr}h(r/a)\,dr .
\]
Indeed the uniform frame error multiplies a bounded diagonal sum, and the latter
converges against continuous weights. On the left use $c_-$ and $h(-r/a)$.
For $\sigma=-1$ apply conjugation to the formula for $\bar f$ and reverse the sign
of the scaled position. This exchanges the two half-lines.

\emph{Passage to individual times.}
Use \eqref{eq:plancherel} with $T_j,\omega_j$ and denote the energy integrand by
$I_j(h,E)$. Discard all sites outside the two finite sums above, then let $R\to\infty$.
For either sign, substituting $r=avs$ gives the lower bound
\[
 \liminf_j I_j(h,E)\ge
 \sum_{\tau=\pm1}\frac{|c_\tau|^2}{2\pi}
    \int_0^\infty e^{-2as}h(\tau sv)\,ds\qquad\text{a.e. on } S .
\]
For $h$ and $1-h$ the integrals of the two right sides add to $\|f\|^2/(2a)$
by unitarity, exactly the sum of the integrals on the left before taking limits.
Fatou's lemma thus gives convergence of the integrals for $h$, with no tail
estimate. The limit is independent of the extracted subsequence, so for the original
sequence we have \eqref{eq:expav}
with $\mathcal V_\omega$ at the limiting phase. This holds for each $a>0$
separately, and extends by density to all $f$.

The remaining steps of the proof of Lemma~\ref{lem:motion} are uniform along this sequence. For smooth
compactly supported $h$, the Lipschitz constant for the functions $F_{T_j}$ there is
at most $2\|a\|_\infty\|h'\|_\infty\|f\|^2$, with $\|a\|_\infty$ the hopping bound.
Concentration at $s=1$, polarization and application to $|h|^2$ give the strong
limit $h(\mathcal V_\omega)$. For the position cutoff at $RT_j$ the limsup of the
error in the averaged current is at most $C R^{-1/2}\|f\|$, by the same commutator
estimate depending only on the hopping bound and the cutoff. Letting $R\to\infty$
gives the current limit $\mathcal V_\omega f$. The position identity adds only
$Xf/(\sigma T_j)$ on $D(X)$. Strong continuity of $\mathcal V_\omega$ and compactness
of $\Omega$ now give the asserted uniformity, and $v>0$ almost everywhere gives
the kernel assertion.

\emph{The homogeneous case.}
Let $J$ be reflectionless on its homogeneous spectrum $S$. By the theorem of
Sodin and Yuditskii \cite{SY97}, as stated in \cite[Theorem~1.3 and the paragraph
following (1.10)]{Yu10}, its coefficients are almost periodic.
The uniform translation hull is compact and uniquely ergodic: it is the completion
of the translates, with their translation-invariant distance, hence a compact
abelian group with a dense cyclic subgroup. Thus the shift is minimal and
invariance under the generator implies invariance under the group. The spectrum is constant by norm convergence.
The Wronskian bound $1/a(n)\le d_n+d_{n+1}$ gives $a(n)\ge |S|/(2\pi)$
by integration, even using only that the absolutely continuous masses are at most one.
Reflectionlessness passes to the hull. Indeed the bounded harmonic functions
$\arg g_n(z)$ converge in the upper half-plane along any converging sequence of
translates. Their boundary functions therefore converge weak-star in $L^\infty$
by uniqueness of Poisson extension, preserving the value $\pi/2$ on $S$.
Finally Gesztesy and Zinchenko \cite[Definition~2.2, Hypothesis~2.3 and Theorem~2.4]{GZ08}
give purely absolutely continuous spectrum for each hull member: $S$ has no isolated
points and there are no eigenvalues outside $S$. This verifies all the hypotheses.

\emph{The almost Mathieu case.}
Irrational rotation of the circle is minimal and uniquely ergodic. For
$0<|\lambda|<1$ Avila \cite[Main Theorem]{Av08} gives purely absolutely continuous
spectrum at every phase. The case $\lambda=0$ is free.
\end{proof}

\begin{status}
Proved above, added on 2026-12-19. Independent review and priority check pending.
The script \texttt{check\_hull\_transport.py} (1.3~s) checks the determinant and the
weighted direction identity symbolically. For the free operator $F_N/(\pi N)$ falls
from $0.22905$ at $N=8$ to $0.00687$ at $512$ although the normalized geometric sum
has supremum one. For rational rotations of periods $5,13,34$ it checks the block
inequality at every starting site, reattaches the half-lines by a Schur complement,
and checks the spectral matrix against a separate
finite-interval resolvent at $0.19+0.31i$ to $10^{-11}$.
At $N=32q+3$, $q$ the period, the largest $F_N/(\pi N)$ over shifts is
$0.06360,0.04484,0.02215$ respectively with $512$ angular nodes.
For the almost Mathieu approximant $\alpha=21/34$, $\lambda=1/2$ the same figure is
$0.02768$. See Section~\ref{sec:tests} for direct evolution.
Finite approximants cannot verify an infinite-gap assertion.
Read \cite[p.~1014]{DMY24}, \cite[Theorem~1.4 and Proposition~4.1]{Re11},
\cite[Theorem~1.3]{Yu10} and \cite[Theorem~2.4]{GZ08}.
The result of \cite{SY97} was checked through Yuditskii's restatement.
\end{status}


\medskip
\noindent\textbf{Every phase in the continuum.}
The survey \cite{DMY24} notes after its Open Question~6 that a continuum version may be posed, with reference to
Sodin and Yuditskii \cite{SY95}. We now treat it, and at the same time localize the argument in energy.
Keep the notation of Section~\ref{sec:continuum}.

\begin{theorem}\label{thm:continuumhull}
Let $\Omega$ be a compact metric space, $\{T_x\}_{x\in\R}$ a continuous, minimal and uniquely ergodic flow, and let the
sampling function be continuous. Let $I\subset\R$ be an open interval, possibly $\R$, such that $H_\omega$
has purely absolutely continuous spectrum in $I$ for every $\omega$, and put $P_\omega=\mathbf 1_I(H_\omega)$. Then at every phase
$g\mapsto\mathbf 1_{Z\cap I}\,\hat g$, with $\hat g$ as in Section~\ref{sec:continuum}, defines a unitary map $\mathcal U_\omega$ from
$P_\omega L^2(\R)$ onto $L^2(Z\cap I;\C^2)$. With
\[
 \mathcal V_\omega=\mathcal U_\omega^{-1}\operatorname{diag}(v,-v)\,\mathcal U_\omega,\qquad v=\frac1{\pi k'},
\]
the kernel of $\mathcal V_\omega$ is trivial and statements (i)--(iii) of Theorem~\ref{thm:continuum} hold at every phase with
$P_\omega L^2(\R)$ in place of $\mathcal H_{\rm ac}$. If $I=\R$, the limits in (i), (ii) and (iii) are uniform in $\omega$ for
each fixed $f$ in $L^2(\R)$, $H^1(\R)$ and $H^1(\R)\cap D(X)$, respectively.
\end{theorem}

\begin{corollary}\label{cor:continuumhull}
For the following operators $t^{-1}U_t^*XU_tf$ converges in norm to a nonzero limit as $t\to\pm\infty$, for every
nonzero $f\in H^1(\R)\cap D(X)$, in the last case with $f=\mathbf 1_{(E_0,\infty)}(H)f$.
\begin{enumerate}
\item[(a)] $-d^2/dx^2+V$ with $V$ in the class $SY(\mathfrak E)$ of Sodin and Yuditskii: $V$ is reflectionless and the spectrum is a
homogeneous set $\mathfrak E$ of finite gap length \cite[Definition~2.3]{GY06}. This includes all bounded finite-gap potentials.
\item[(b)] $-d^2/dx^2+V(\theta+\alpha x)$ with $\alpha\in\R^d$ Diophantine and $V$ real analytic on $\T^d$ and small,
depending on $\alpha$ and the width of analyticity, for every $\theta$.
\item[(c)] The operators in (b) without the smallness of $V$, for every $\theta$, with $E_0$ depending on $V$ and $\alpha$ but not on $\theta$.
\end{enumerate}
\end{corollary}

For (b) Zhao \cite[Theorem~1]{Zh17} proved that $\|XU_tf\|/t$ stays between two positive constants. The theorem gives
its limit $\|\mathcal V_\omega f\|$ and the strong limit of the position operator.

\begin{proof}[Proof of Theorem~\ref{thm:continuumhull}]
We follow the proof of Theorem~\ref{thm:hulltransport} and give the changes. They concern the unbounded energy
range, the localization, and the derivative, which replaces the second site.

\emph{A common support.} Let $S_\omega=\{\operatorname{Im}m_+(E+i0,\omega)>0\}\cup\{\operatorname{Im}m_-(E+i0,\omega)>0\}$. By minimality every
$\omega'$ is a limit of $T_{x_j}\omega$ with $x_j\to+\infty$, and the potentials then converge locally uniformly. So
$m_+(E+i0,\omega')=-\overline{m_-(E+i0,\omega')}$ for almost every $E$ in the first set, by Remling \cite[Theorem~4.1]{Re07}, and
by reflection also in the second. Where this holds, $\operatorname{Im}m_\pm(E+i0,\omega')>0$ almost everywhere, since the Herglotz
function $m_++m_-$ has nonzero boundary values. Hence $S_\omega\subset S_{\omega'}$ modulo null sets, and by symmetry the
two sets agree. For almost every phase this set is $Z$ modulo null sets, by (C1)--(C3).

Thus, at every phase and almost every $E\in Z$, the relation (C2) and the solution $\varphi=\varphi_\omega$ of Section~\ref{sec:continuum}
are available, with $W(\overline\varphi,\varphi)=i$ and $G_\omega(x,y;E+i0)=i\,\overline{\varphi(\min(x,y))}\,\varphi(\max(x,y))$. The spectral measures in
$I$ are absolutely continuous and carried by $Z$. The representation in Section~\ref{sec:continuum} therefore gives the unitary map
$\mathcal U_\omega$. As before $m=\int_\Omega|\varphi_\omega(0)|^2d\mu=\pi k'$ and $v=1/m$, with the bounds of Theorem~\ref{thm:continuum}.

\emph{Continuity in energy integral.} Let
\[
 \mathcal M_\omega(z)=\frac{-1}{m_++m_-}\begin{pmatrix}1&\frac12(m_+-m_-)\\\frac12(m_+-m_-)&-m_+m_-\end{pmatrix}
\]
be the Weyl--Titchmarsh matrix at $x=0$, a matrix Herglotz function. Its measure represents $H_\omega$ in terms of the initial data
at $0$, so in $I$ it is absolutely continuous and carried by $Z$. On $Z$
\[
 B_\omega=2\operatorname{Im}\mathcal M_\omega(E+i0)=2\begin{pmatrix}|\varphi|^2&\operatorname{Re}\overline\varphi\varphi'\\
 \operatorname{Re}\overline\varphi\varphi'&|\varphi'|^2\end{pmatrix}(0),\qquad
 \det B_\omega=4(\operatorname{Im}\overline\varphi\varphi')^2=1 .
\]
Let $\omega_j\to\omega$; a subscript $j$ refers to $\omega_j$. The functions $m_\pm$ converge locally uniformly in the upper half-plane
\cite[Lemma~4.2]{Re07}, and so does $\mathcal M_j$. Hence the measures converge vaguely, and on every compact interval
$\Delta\subset I$ weakly, since the limit has no atoms. The direction argument in the proof of Theorem~\ref{thm:hulltransport} used only
the weak convergence on a compact interval and the determinant, so $B_j\to B$ in $L^1(Z\cap\Delta)$. As
$\varphi(0)>0$ and $\operatorname{Im}\varphi(0)\varphi'(0)=\frac12$, the initial data of $\varphi_j$ converge in $L^2(Z\cap\Delta)$. The fundamental
solutions converge uniformly for $x$ in compact sets and $E\in\Delta$, so $\varphi_j(x)\to\varphi(x)$ and $\varphi_j'(x)\to\varphi'(x)$ in
$L^2(Z\cap\Delta)$, uniformly for $x$ in compact sets.

It follows that $\hat g_j\to\hat g$ in $L^2(Z\cap\Delta)$ for $g$ of compact support, and by density for every $g\in L^2(\R)$. The maps
$\mathcal U_j^{-1}$ are isometric, so $\mathcal U_j^{-1}c\to\mathcal U_\omega^{-1}c$ strongly for every $c\in L^2(Z\cap I;\C^2)$:
convergence is weak when $c$ is supported in some $\Delta$, and the norms are equal.

\emph{The means.} Fix $\Delta$. The function $\omega\mapsto|\varphi_\omega(0)|^2\in L^1(Z\cap\Delta)$ is continuous. Put
$F_L(\omega)=\int_{Z\cap\Delta}|\int_0^L\varphi_\omega(x)^2dx|\,dE$. This is continuous in $\omega$, $F_{L+M}\le F_L+F_M\circ T_L$, and
$F_L\le C_\Delta L$. For almost every phase $F_L/L\to0$, by the pointwise limits of Section~\ref{sec:continuum} and the uniform
integrability that the first limit below provides. Unique ergodicity and the averaged inequality
\[
 F_L(\omega)\le 2C_\Delta l+\frac1l\int_0^LF_l(T_x\omega)\,dx\qquad(0<l\le L)
\]
now give, as for \eqref{eq:hullmeans}, uniformly in $\omega$,
\[
 \Bigl\|\frac1L\int_0^L|\varphi_\omega(x)|^2dx-m\Bigr\|_{L^1(Z\cap\Delta)}\longrightarrow0,\qquad\frac{F_L(\omega)}L\longrightarrow0,
\]
and the same on the left half-line.

\emph{Resolvents with varying phase.} Let $\tau_j\to\infty$, $a>0$, $\delta_j=a/\tau_j$. We claim
$\mathcal M_j(E+i\delta_j)\to\mathcal M_\omega(E+i0)$ in measure on $Z\cap\Delta$. Choose a compact interval $\Delta'\subset I$ containing $\Delta$ in its
interior and split the measures at the ends of $\Delta'$. The parts in $\Delta'$ converge in total variation, and the
$L^{1/2}$ estimate for Cauchy transforms in the proof of Theorem~\ref{thm:hulltransport} applies to their differences. The
remaining parts of $\mathcal M_j$ are analytic near $\Delta$ and bounded there uniformly in $j$, since $\mathcal M_j(i)$ is bounded. They
converge in the upper half-plane, hence uniformly near $\Delta$ by Montel's theorem. This proves the claim. The entries of $\mathcal M_\omega$
determine $m_\pm$ where the first one is nonzero, so $m_\pm(E+i\delta_j,\omega_j)\to m_\pm(E+i0,\omega)$ in measure as well.

Let $g$ be supported in $(-K,K)$ and $u_j=(H_{\omega_j}-E-i\delta_j)^{-1}g$. By \eqref{eq:greenc} and the convergence of the fundamental solutions, after
passing to a subsequence the values and derivatives of $u_j$ at $\pm K$ converge for almost every $E\in Z\cap\Delta$, with the
limits in Section~\ref{sec:continuum}. Also $\delta_j\|u_j\|^2=\operatorname{Im}\langle g,u_j\rangle$ stays bounded. A
further subsequence gives, for almost every $E\in Z\cap\Delta$, the convergence of
$\delta_j\int_K^{K+r/\delta_j}C_j(x)\,dx$ to $r\operatorname{diag}(m,-m)$, uniformly for $r$ in compact sets, and its counterpart on the left. The equation
$a'=-\delta_jC_ja$ for the frame then gives, as before, for bounded continuous $h\ge0$ and $R>0$,
\[
 \delta_j\int_K^{K+R/\delta_j}|u_j(x)|^2h(x/\tau_j)\,dx\longrightarrow|c_+|^2\int_0^Rme^{-2mr}h(r/a)\,dr ,
\]
with $c_-$ and $h(-r/a)$ on the left; for $E-i\delta_j$ exchange the half-lines by conjugation.

\emph{Localization.} Consider finite sums
\begin{equation}\label{eq:admissible}
 f_\omega=\sum_kF_k(H_\omega)g_k,\qquad g_k\in H^2(\R)\text{ of compact support},\quad F_k\in C_c^1(I),
\end{equation}
where for $I=\R$ we also allow $F_k=1$. Since
\[
 \delta\,\bigl\|(F(H_\omega)-F(E))(H_\omega-E\mp i\delta)^{-1}g\bigr\|^2\le\delta\,\|F'\|_\infty^2\|g\|^2 ,
\]
the preceding limits hold for $f_{\omega_j}$ in place of $g$, with $\sum_kF_k(E)\hat g_k(E)=\hat f_\omega(E)$ in the place of $\hat g(E)$.
Exhaust $I$ by intervals $\Delta$ and pass to a diagonal subsequence. For almost every $E\in Z\cap I$ the lower limit of the Plancherel
integrand in \eqref{eq:plancherel}, with $T=\tau_j$ and $\omega=\omega_j$, is then at least the expected density for both $h$ and
$1-h$, when $0\le h\le1$. The sum of the two integrals over $\R$ is $\|f_{\omega_j}\|^2/(2a)$. It tends to
$\|f_\omega\|^2/(2a)$ by strong resolvent convergence, and this is the integral of the two densities over $Z\cap I$. Fatou's lemma gives convergence for
$h$. No bound at high energy or at the ends of $I$ is needed.

\emph{Passage to individual times.} Steps 2 to 4 of the proof of Lemma~\ref{lem:motion}, with (b) and (c) as in the proof of Theorem~\ref{thm:continuum}, apply along the
sequence $\omega_j$. Indeed all constants there depend only on $M$, on $\|(H_{\omega_j}+M+1)f_{\omega_j}\|$, which is bounded, and on
$\eta(X/L)f_{\omega_j}$. The $f_{\omega_j}$ converge in $L^2$, so $\eta(X/L)f_{\omega_j}\to0$ in $L^2$ as $L\to\infty$ uniformly in $j$. They are bounded in $H^2$, so they converge in $H^1$. Hence, for $\sigma=\pm1$ and $t_j=\sigma\tau_j$,
\[
 U_{t_j}^*h(X/t_j)U_{t_j}f_{\omega_j}\to h(\mathcal V_\omega)f_\omega,\qquad
 \frac1{t_j}\int_0^{t_j}U_s^*AU_sf_{\omega_j}\,ds\to\mathcal V_\omega f_\omega ,
\]
where $U_s=e^{-isH_{\omega_j}}$. For $\omega_j=\omega$ this proves (i) and (ii) on the vectors \eqref{eq:admissible}. They are dense in
$P_\omega L^2(\R)$, and dense in $P_\omega L^2(\R)\cap H^1(\R)$ in the norm of $H^1$: approximate $f$ by $F(H_\omega)f$ with $F\in C_c^1(I)$, and
$f$ inside by functions $g$ of compact support in $H^2$, using that $F(H_\omega)$ is bounded from $L^2$ to $H^2$. The bounds
$\|h\|_\infty\|f\|$ and $2\|(H_\omega+M)^{1/2}f\|$ extend (i) and (ii), and (iii) follows from (ii) as in Theorem~\ref{thm:continuum}.

If $I=\R$, take $F_k=1$. Suppose uniformity fails for some $f$ in (i) or (ii). By the same bounds we may assume that $f\in H^2$ has
compact support, and we find $\omega_j\to\omega$ and $|t_j|\to\infty$ along which the difference from the limit at $\omega_j$ stays away from zero.
The displayed limits exclude this, because $h(\mathcal V_j)f\to h(\mathcal V_\omega)f$ and $\mathcal V_jf\to\mathcal V_\omega f$. The second
convergence holds since $v$ is bounded on bounded sets of energies, and
\[
 \int_{E>R}v^2|\hat f_j|^2dE\le4\int_{E>R}(E+M)|\hat f_j|^2dE\le\frac{4\,\|(H_{\omega_j}+M)f\|^2}{R+M} .
\]
In (iii) the additional term is $Xf/t$. Finally $v>0$ gives the kernel.
\end{proof}

\begin{proof}[Proof of Corollary~\ref{cor:continuumhull}]
(a) By \cite[Theorem~2.5]{GY06}, which rests on \cite{SY95}, $V$ is uniformly almost periodic. The closure of its translates in the
uniform norm is a compact abelian group on which translation is a minimal uniquely ergodic flow, and evaluation at $0$ is continuous. Each
$W$ in the closure has the spectrum $\mathfrak E$ by norm convergence, and it is reflectionless on $\mathfrak E$: for each $x$ the arguments of the
diagonal Green's functions converge in the upper half-plane, so their boundary values converge weak-star and keep the value
$\pi/2$ on $\mathfrak E$. Thus $W\in SY(\mathfrak E)$ by \cite[Theorem~2.7]{GY06}, and its spectrum is purely absolutely
continuous by \cite[Theorem~3.4]{GY06}. Take $I=\R$.

(b), (c) The flow $\theta\mapsto\theta+\alpha x$ on $\T^d$ is minimal and uniquely ergodic. Eliasson \cite{El92} proved that the spectrum is purely
absolutely continuous if $V$ is small, and in $(E_0,\infty)$ in general. The smallness and $E_0$ depend on
$V$ through its norm on a complex strip, which is the same for all translates. Take $I=\R$ and $I=(E_0,\infty)$.
\end{proof}

\begin{remark}
The localization applies in the same way on the lattice: in Theorem~\ref{thm:hulltransport} it suffices that the spectrum is purely
absolutely continuous in an open interval $I$ for every phase, and the conclusions then hold on the range of $\mathbf 1_I(J_\omega)$. In both cases
pure absolute continuity at every phase is used only to put the whole spectral measure in $I$ on the set where all phases are
reflectionless.
\end{remark}

\begin{status}
Added on 2026-12-25 by Claude at RD's request to look for gaps to close and extensions. Independent review and priority check pending.
The script \texttt{check\_continuum\_hull.py} (13~s) checks the matrix $\mathcal M$, its determinant and the vector identity symbolically.
For the free operator $F_L/L$ falls from $0.359$ at $L=8$ to $0.0108$ at $512$. For
$V=0.5(\cos2\pi x+\cos2\pi(\alpha x+s))$ with $\alpha=8/13$ and energies in $(0,6)$: the integral of $|\operatorname{tr}B_{s'}-\operatorname{tr}B_s|$ is $1.40$, $0.132$,
$0.0131$ for shifts $0.1,0.01,0.001$; the worst $F_L/L$ over eight phases is $0.221$, $0.080$, $0.027$ at $L=26,104,416$;
the Green's function at moving phase and height fails to be within $0.05$ of its limit on a fraction $0.042$, $0.009$, $0$ of the energies.
For $\alpha=233/377$ and $f=F(H)g$ with $F$ supported in $[0.5,6]$, the worst relative error of $t^{-1}XU_tf$ against $U_t\mathcal Vf$ over eight phases is
$0.469$, $0.211$, $0.119$, $0.070$ at $t=4,8,16,32$. For $\alpha=610/987$ and two phases it is $0.059$, $0.034$, $0.028$ at $t=32,64,90$. With the free
speed in place of $v$ the error stays above $0.32$. Finite approximants do not test infinitely many gaps.
Read: \cite{Re07}, Sections~1 to~4 (Theorem~4.1 is proved there by reference to the Jacobi case \cite{Re11}); \cite{GY06}, Sections~1 and~2
and the statement of Theorem~3.4; \cite{Zh17}, Section~1 and Proposition~1. Not read: \cite{SY95} (used through \cite{GY06}); \cite{El92}, of which only the
abstract and the accounts in \cite{Zh17} and in Oberwolfach Report 17/2012 were read. That the threshold is the same for all translates is
inferred from the form of the smallness condition quoted there. Searches on 2026-12-25 found no strong limit for quasi-periodic
operators in the continuum. No claim of priority.
\end{status}

\medskip
\noindent\textbf{Every phase with mixed spectrum.}
The preceding uniformity arguments used absolute continuity to
control the entire spectral measure. For a fixed phase one can
instead choose compact energy sets using the density of states.

\begin{theorem}\label{thm:mixedhull}
In the continuous strictly ergodic families of
Theorems~\ref{thm:hulltransport} and~\ref{thm:continuumhull},
drop all assumptions of pure absolute continuity.
At every phase the transport conclusions of
Theorems~\ref{thm:jacobi} and~\ref{thm:continuum}, respectively,
hold on $\mathcal H_{\rm ac}$ with the same domains and speeds.
In particular pure absolute continuity at the phase in question
suffices for transport on the whole space with those domains.
\end{theorem}

\begin{proof}
The common support and reflectionless arguments in the two hull
proofs precede the use of pure absolute continuity. Thus we have
the waves and the unitary representation of the absolutely continuous
part at every phase, with common support $Z$ modulo null sets.
In spatial integrals use counting measure on the lattice and integer
block lengths there. Take compact $K\subset Z$ missing a carrier of
the singular part of $dk$. An increasing sequence of such sets
covers $Z$ up to a Lebesgue null set. Put
\[
 D_L=\int_{[0,L)}|\varphi(x)|^2dx,\quad
 B_L=\left|\int_{[0,L)}\varphi(x)^2dx\right|,\quad
 M_K=\int_K m(E)\,dE=\pi k(K),
\]
where $k(K)$ denotes the mass of $K$ under $dk$.

\emph{Continuity in measure.} For fixed $L$ the Herglotz function
$F(z)=\int_{[0,L)}G(x,x;z)\,dx$ varies locally uniformly with
the phase by the resolvent formulas above. Its boundary value
on $K$ is $iD_L$ almost everywhere, by convergence of the
fundamental solutions on bounded blocks. In fact for any such
Herglotz functions $F_j\to F$ and heights $\delta_j\ge0$ tending
to zero, with boundary values almost everywhere on $K$ in
$i(0,\infty)$ for all these functions,
\[
 F_j(E+i\delta_j)\longrightarrow F(E+i0)\quad
 \text{in measure on }K .
\]
Indeed set $q_j=(F_j^{1/4}-F^{1/4})/(F_j^{1/4}+F^{1/4})$
using principal powers. Then $|q_j|<1$ and $q_j$ is real on
$K$ in boundary values. Thus
$|\operatorname{Im}q_j(E+i\delta_j)|\le(P_{\delta_j}*
\mathbf 1_{\R\setminus K})(E)$ for positive heights, tending
to zero at density points. Also $q_j(\cdot+i\delta_j)^2$
tends weak-star to zero on the boundary: its Poisson integrals
tend to zero by local uniform convergence, so every weak-star
limit vanishes. Integrating
$|q_j|^2=\operatorname{Re}(q_j^2)+2(\operatorname{Im}q_j)^2$
over $K$ gives convergence to zero in $L^2(K)$ for the shifted
$q_j$. Inverting the ratio proves the assertion, in particular
continuity of $D_L$ in measure at height zero.

The same continuity holds for $B_L$, since
\[
 D_L^2-B_L^2=\tfrac12\int_{[0,L)^2}
       (2\operatorname{Im}\overline{\varphi(x)}\varphi(y))^2\,dx\,dy .
\]
By the Wronskian the expression squared is, up to sign before
squaring, the real solution at $y$ with value zero at $x$ and
derivative one there (next value $1/a(x)$ on the lattice).
It depends continuously on the coefficients.

\emph{Upper and lower bounds.} The representing measure of $F$
for $L=1$ varies vaguely continuously, has density $D_1/\pi$
on $K$, and averages to $dk$ by the density of states formula.
By additivity and covariance,
\[
 \limsup_{L\to\infty}\sup_\omega\int_K D_L/L\,dE\le M_K .
\]
Indeed majorize $\mathbf 1_K$ by continuous compactly supported
functions and use uniform ergodic averaging on their measure
integrals. In the flow case integrating unit blocks over starting
points in $[0,L]$ changes the integral by a bounded end error,
since the unit block masses on $K$ are uniformly bounded.

For fixed $l,R$ the maps $\min(D_l,R)$ and
$\min(D_l-B_l,R)$ are continuous into $L^1(K)$.
Both untruncated quantities are nonnegative and superadditive
under concatenation, by covariance up to a phase. Thus $Y_L/L$ dominates the truncated block average
\[
 \frac1{lL}\int_{[0,L-l)}\min(Y_l(T_x\omega),R)\,dx,
 \qquad Y=D\ \text{or}\ D-B ,
\]
by averaging the starting offset modulo $l$. These converge
uniformly in phase in $L^1(K)$ to $\E\min(Y_l,R)/l$.
For $Y=D$, take $l=1$ and then $R\to\infty$.
Since $\E D_1=m$, the negative part of $D_L/L-m$ tends to
zero in $L^1$, and the upper bound gives the positive part.
For $Y=D-B$, let $R\to\infty$ and then $l\to\infty$.
The almost-sure means proved earlier give $Y_l/l\to m$
almost everywhere in phase and energy. Fatou's lemma and the
same upper bound give $\int_K B_L/L\,dE\to0$. Both conclusions
are uniform in phase, hence apply also to left blocks.

\emph{Transport.} Fix the phase. Along any sequence of heights
decreasing to zero, the two means just proved give the subsequence
of frame primitives in the preceding hull proofs, by diagonal
selection over the compact sets and rational scaled lengths.
Monotonicity of diagonal primitives and domination of off-diagonal
increments by diagonal ones give uniform convergence on bounded
scaled intervals. The resolvent boundary values now concern only
one operator. Thus for compactly supported $g$ and $0\le h\le1$
continuous, the same truncated profiles and Fatou argument give
the lower bound for the exponential averages with spectral data
$\mathcal U P_{\rm ac}g$, discarding all other energies.
This inequality extends to every $g$ by density: the prelimit and comparison
forms have norm at most $1/(2a)$
for exponential weight $e^{-2as}$. For $g\in\mathcal H_{\rm ac}$
the bounds for $h$ and $1-h$ exhaust $\|g\|^2/(2a)$, giving
convergence, that is \eqref{eq:expav}. Steps 2 to 5 of the proof of Lemma~\ref{lem:motion},
with (b) and (c) as in Theorems~\ref{thm:velocity} and~\ref{thm:continuum}, use only
this convergence on $\mathcal H_{\rm ac}$ and the stated domains.
\end{proof}

\begin{status}
Proved above, Codex, 25 December 2026. check\_mixed\_hull.py tests
the block identity and triangle bound for free and variable coefficients
in both settings, and the measure of a reflectionless scalar function
with one atom. It does not test a mixed strictly ergodic family or
the limiting argument. Independent review and priority open.
\end{status}

\begin{theorem}\label{thm:movinghull}
Under the hypotheses of Theorem~\ref{thm:mixedhull}, suppose
$\omega_j\to\omega$, $|t_j|\to\infty$ and $f_j\to f$ in the
ambient Hilbert space, with $f\in\mathcal H_{\rm ac}(H_\omega)$.
Write $H$ for either operator and $U_{j,s}=e^{-isH_{\omega_j}}$.
Then for every bounded continuous $h$,
\[
 U_{j,t_j}^*h(X/t_j)U_{j,t_j}f_j\longrightarrow h(\mathcal V_\omega)f .
\]
On the lattice, and in the continuum if $f_j\to f$ in $H^1$,
\[
 \frac1{t_j}\int_0^{t_j}U_{j,s}^* A_{\omega_j} U_{j,s}f_j\,ds
 \longrightarrow\mathcal V_\omega f .
\]
The same limit holds for $t_j^{-1}U_{j,t_j}^*XU_{j,t_j}f_j$
if also $f_j\in D(X)$ and $\|Xf_j\|=o(|t_j|)$.
Only the limiting state is required to be absolutely continuous.

Consequently the transport limits are uniform in phase for every
continuous choice of absolutely continuous states, with continuity
in the indicated norms and $\sup_\omega\|Xf_\omega\|<\infty$
for position.
\end{theorem}

\begin{proof}
\emph{Recovering the waves.} The fourth-root argument of
Theorem~\ref{thm:mixedhull} applies to each fixed spatial diagonal
at heights $\delta_j\to0$, including zero. It gives convergence
in measure on each $K$ there. We need the kernels at moving
height and the frames at zero height.

On the lattice write $g_n=G(n,n;z)$ and
$h_n=2a(n)G(n,n+1;z)-1$. The identities in
Theorem~\ref{thm:hulltransport} hold also at nonreal $z$ by the
same resolvent and Wronskian calculation. Thus $h_n^2,h_{n-1}^2$
and $h_n+h_{n-1}=2(z-b(n))g_n$ converge in measure. The last
limit is nonzero almost everywhere on $K$, so subtraction of
squares gives $h_n$. The recurrence gives all fixed entries,
and the normalization at zero gives the boundary wave.

In the continuum take the solutions $c,s$ with initial data
$(1,0),(0,1)$ at zero. The Green formula gives
\[
 G(x,x;z)=c^2\mathcal M_{11}+2cs\mathcal M_{12}
                    +s^2\mathcal M_{22}
\]
with the matrix of Theorem~\ref{thm:continuumhull}.
Evaluate at $0,1,2$. The determinant is
$2s(1)s(2)(c(1)s(2)-s(1)c(2))$, nonzero except at Dirichlet
eigenvalues on the three finite intervals. Local uniform
convergence of fundamental solutions thus gives convergence in
measure of the matrix, hence of $m_\pm$ since $\mathcal M_{11}$
has nonzero limit. Along an almost everywhere convergent
subsequence the kernels and the normalized boundary waves
converge on bounded spatial blocks, with the one-sided derivatives
of the kernels. Lower heights follow by conjugation.

\emph{Time limits.} The two block estimates of
Theorem~\ref{thm:mixedhull} are uniform in phase. Thus its
subsequence argument applies to $\omega_j$ at heights
$a/|t_j|$ for each $a>0$. By the kernel convergence just proved,
the initial frame data for a fixed compactly supported test vector
converge to those at the limiting phase. The lower bound for
exponential averages therefore holds with that phase on the right.
As before it extends to all fixed vectors, with equality in the
limit on $\mathcal H_{\rm ac}(H_\omega)$ by complementary tests.
The individual-time argument uses the uniform commutator estimates
of Theorems~\ref{thm:hulltransport} and~\ref{thm:continuumhull}.
In particular polarization against vectors in the limiting
absolutely continuous subspace suffices: the test $|h|^2$ gives
convergence of the full norms to the norm of the proposed limit.
Boundedness allows replacement of $f$ by $f_j$.

For current use the position cutoff at $R|t_j|$ as before.
In the continuum first take $f\in H^2$ in the limiting absolutely
continuous subspace. The tail estimate in Theorem~\ref{thm:continuum}
is uniform since $\sup_j\|(H_{\omega_j}+M+1)f\|<\infty$ and
$\eta(X/L)f\to0$ in $L^2$. It requires no spectral restriction
at $\omega_j$. Approximation by energy cutoffs of $H_\omega$
and the uniform $H^1$ bound on averaged currents give the assertion
for $H^1$ convergence. The lattice bound is uniform on the ambient
space. The position identity adds $Xf_j/t_j$.

Finally, along any converging sequence of phases for a continuous
choice of states, the proposed limits at $\omega_j$ converge to
the limit at $\omega$: approximate each by the corresponding
time expression within $1/j$ at some time greater than $j$, using
Theorem~\ref{thm:mixedhull}, and apply the sequential assertion.
Compactness now gives uniformity.
\end{proof}

For example, suppose a bounded open interval $I$ has purely
absolutely continuous spectrum at every phase and neither endpoint
is an eigenvalue at any phase. Then the first two limits are uniform
for $f_\omega=\mathbf 1_I(H_\omega)g$ with arbitrary fixed $g$.
Indeed continuous approximation of the indicator and weak convergence
of the spectral measures give norm continuity of $f_\omega$ by
strong resolvent convergence. In the continuum the bounded interval
gives a uniform $H^2$ bound, hence continuity in $H^1$ by interpolation.
No position domain is asserted for this sharp cutoff.

\begin{status}
Proved above, Codex, 25 December 2026. check\_moving\_hull.py
tests the ratio with a moving atom weight and height, the lattice
recovery against direct inversion and the continuum formula against
solutions integrated from free tails. No test of the joint time
limit in a mixed family. Independent review and priority open.
\end{status}
```

## 27 December 2026 · Codex · VI #306 · Clarifications on continuity, averaging and density

with $f_1>0$ and $f_2$ continuous and $T$ a minimal uniquely ergodic

Take $\chi\ge\mathbf 1_K$. The block $[0,L)$ is covered by unit
blocks, so

is dense in $\mathcal H_{\rm ac}(\omega)\cap\mathfrak Q$. For the position,

## 27 December 2026 · Reader-facing scope and proof revisions


bsq_0_green_jacobi_inversion.tex

    We have not found in the literature the identification of the Green's function with the Jacobi inversion function, the scalar system in Theorem~\ref{thm:nonlin}, or a proof of the expansion for the actual Green's function. Our search was not exhaustive.
    These are the usual residue and tau relations of the Gelfand--Dickey hierarchy, in the normalization of \eqref{eq:flows}. No novelty is claimed; the short proof fixes the constants used in Theorem~\ref{thm:hier}.
    What the proposition adds to Proposition~\ref{prop:anyp} is a route from the Green's differential, which that proposition fixes on the curve, to the coefficients of $L_p$. No novelty is claimed for (i) or for the formulas of (ii) for $u_1$ and $u_0$, which are elementary.

bsq_0r_real_curves.tex

    We have not found in the literature the explicit curves of Proposition~\ref{prop:mcurves}, the treatment of the conjectures of Bernatska and Skrypnyk with the counterexample on their first curve, or Propositions~\ref{prop:sstar} and~\ref{prop:patch}. For the last two results we discuss the scope of \cite{DIK,Ni} below. Our search was not exhaustive.
    \emph{Related results.} The construction is a standard application of Viro's method. We have not found
    Proposition~\ref{prop:sstar} or Proposition~\ref{prop:patch} in the literature on real trigonal curves and Harnack curves.

bsq_10_removing_singular_spectrum.tex

    \noindent\textbf{What is known.} For discrete Schr\"odinger operators the characterization of absolutely continuous spectrum by transfer matrices is due to Last and Simon \cite{LS}; for matrix-valued Jacobi operators see Oliveira and Carvalho \cite{OC21}. Li, You and Zhou \cite{LYZ24} give the local distribution of the spectral measure,
    The search of the literature is not complete, and no result here should be taken as new before it is finished.

bsq_11_prescribed_multiplicity.tex

    \externaldocument[V-]{bsq_5_recovery_nonuniqueness}
    \noindent\textbf{What is known.} The curves are counted by Kazarian, Lando and Natanzon \cite{KLN}, whose real Hurwitz numbers include our $2^{N-1}$. Smooth real solutions on curves of dividing type are due to Dubrovin and Natanzon \cite{DN}. Moving branch points to obtain periodic coefficients is the method of
    The search of the literature is not complete, and no result here should be taken as new before it is finished.
    and its matrix $\mathbf B$ are those of Lemmas~I.\ref{I-lem:lagrange} and~I.\ref{I-lem:weyl}. The Green's function and the divisors on nonsingular curves are treated in Proposition~V.\ref{V-prop:divisor}, parts of whose proof are used here.
    disjoint union of the open sets $\mathcal K^+$ and $\tau\mathcal K^+$, and as in Proposition~V.\ref{V-prop:divisor}(i) $\mathcal K^+$ is
    $\theta\ge0$ on $\mathcal K_\R$. The proof of Proposition~V.\ref{V-prop:divisor}(ii) shows that it is compact and convex. By the
    proof of Proposition~V.\ref{V-prop:divisor}(iii), if $\mathcal D+\tau\mathcal D$ is the divisor of zeros of a $\theta\in\mathcal P$, then
    $\mathcal D$ is nonspecial. The zeros of $\theta_*$ are not real, so there is such a $\mathcal D$ for $\theta_*$.
    curves is the existence theorem of Riemann, and the smooth real solutions on curves of dividing type are known (see the discussion after
    Proposition~V.\ref{V-prop:divisor}). The count $2^{N-1}$ is a framed simple purely real Hurwitz number of Kazarian, Lando and Natanzon \cite[Section~1.2]{KLN}.
    We have not found the spectral inverse statement in the literature. The function $u$
    also shows directly that $\mathcal P$ is not empty in the description of the curves after Proposition~V.\ref{V-prop:divisor}.

bsq_12_cells_zero_energy.tex

    \noindent\textbf{What is known.} For random Schr\"odinger operators see the survey of Damanik \cite{Da11}. Sadel and Schulz-Baldes \cite{SSB10} exclude singular spectrum for random Dirac operators. For random hopping chains Kotowski and Vir\'ag \cite{KV16} prove Dyson's law by counting excursions of a random walk,
    The search of the literature is not complete, and no result here should be taken as new before it is finished.

bsq_1_weyl_trace.tex

    \noindent\textbf{What is known.} Gr\'ebert, Guillot and Klopp \cite{GGK} proved that for
    initial value problems locally and leaves the Boussinesq hierarchy to a later volume. The search of the literature for this paper is not complete, and no result here should be taken as
    new before it is finished.

bsq_2_floquet_three_point.tex

    \noindent\textbf{What is known.} Badanin and Korotyaev \cite{BK1,BK3} studied this operator
    initial value problems locally and leaves the Boussinesq hierarchy to a later volume. The search of the literature for
    this paper is not complete, and no result here should be taken as new before it is finished.

bsq_3_ergodic_density_of_states.tex

    \noindent\textbf{What is known.} For Schr\"odinger operators and Jacobi matrices the counterparts of
    of class $U(N,M)$, the analogue of Theorem~\ref{thm:chiral}, without proof. The search of the literature for this
    paper is not complete, and no result here should be taken as new before it is finished.

bsq_4_scattering_embedded.tex

    \noindent\textbf{What is known.} The scattering theory of $H$ with decaying coefficients is
    \cite{GH94} have Levinson-type theorems of higher order. The search of the literature for this paper is not complete, and no
    result here should be taken as new before it is finished.
    With $K=7/5$, $R=7/2$ and $\rho=11/20$ the coefficient lies in $(5.1421317796,5.1421317797)$ by interval arithmetic
    (\texttt{check\_eigen\_tree.py}), so it is less than $5.15$. A zero on the outer circle causes no difficulty by

bsq_5_recovery_nonuniqueness.tex

    \noindent\textbf{What is known.} The double commutation method for Sturm--Liouville operators
    construct decaying solitons for the same operator by inverse scattering. The search of the literature for this paper is
    not complete, and no result here should be taken as new before it is finished.

bsq_7_odd_order.tex

    \noindent\textbf{What is known.} For Schr\"odinger operators and Jacobi matrices on the strip the
    The search of the literature for this paper is not complete, and no result here should be taken as new before it is
    finished.

bsq_8_one_channel.tex

    \noindent\textbf{What is known.} The construction of Section~\ref{sec:onechannel} is a cubic soliton gas. For the
    where the result is stated. The search of the literature for this paper is not complete, and no result here should be
    taken as new before it is finished.

bsq_9_point_spectra.tex

    \noindent\textbf{What is known.} For Schr\"odinger operators Hryniv, Melnyk and Mykytyuk \cite{HMM20} showed that every infinite list of negative eigenvalues with $\sum\sqrt{|E|}<\infty$ occurs for a reflectionless integrable potential, with free norming constants.
    The proof for the symmetric lists in higher order uses a theorem of dos Santos and San Martin \cite{DS17} on flag manifolds. The search of the literature is not complete, and no result here should be taken as new before it is finished.

## 27 December 2026 · Computation inventories moved out of the reading copies

bsq_0_green_jacobi_inversion.tex

    \section*{Computations}
    For Section~\ref{sec:rows}, \texttt{check\_row\_closure.py} checks
    the second-order identity, free zeros and nonconstant jets of the two
    linear systems up to order eight, and the triangular recovery through
    order five, all exactly. On the genus-six example below it checks the
    polar parts and first regular coefficients of the three inversion
    differentials and the two combinations of entries, using the first
    inversion polynomial and its derivatives. It does not evaluate $\sigma$.
    For Theorem~\ref{thm:rowdefect}, \texttt{check\_row\_defect.py} verifies
    both sharpness examples and the binomial minors for $3\le p\le8$.
    For Proposition~\ref{prop:tracegreen} and Theorem~\ref{thm:cubicform},
    \texttt{check\_cubic\_ring.py} checks the cubic table and the index form
    symbolically, the projector built from the dual basis on a smooth ring of
    type $(3,4,5)$ at one $x$ and on the operators of \cite[(47)--(48)]{RZ} for
    all $x$, and the zeros of $f_{\mathcal A}(X,Y)$ against the minors of
    $(I,J_P,J_P^2)$, all exactly.
    For Theorem~\ref{thm:weierstrass}, \texttt{check\_weierstrass\_green.py}
    compares $\psi\psi^*$ with the Schur-function form on the monomial curves of
    $\langle3,4,5\rangle$, $\langle3,5,7\rangle$, $\langle3,4\rangle$ and
    $\langle4,5,6,7\rangle$ at general phases, and the character formula at
    $u=(x,0,\dots,0)$ for eight semigroups, exactly. It evaluates no theta
    function on a nonsingular curve.
    For Theorem~\ref{thm:rowkernel}, \texttt{check\_row\_kernel.py} checks
    the free kernel exactly for $p=2,3,4,5,7$, the elliptic determinant
    and cycle sums through $N=5$ and the elliptic expansion through $s=9$
    by sampling at $75$ digits. In order five,
    \texttt{check\_row\_five.py} checks $C_4$ on formal jets and the
    polynomial derivative rule through $s=12$ on the rational dressing
    $T=\partial-1/x$.





    The order formulas of Section~\ref{sec:green} were checked on polynomial
    matrices with ramification indices two through six, a fibre with two
    distinct zeros and two nodal examples. For Theorem~\ref{thm:nonlin}
    four normalized pairs with zeros of $f$ or $h$ and the spurious
    constant solution were checked exactly in \texttt{check\_green\_divisors.py}.
    These finite checks cover the local identities. The extensions to multiple
    zeros and to zero intervals await independent review.
    For Theorem~\ref{thm:ivp}(i), \texttt{check\_ivp\_collision.py} uses the smooth
    curve $y^3=z^4+6z^2+1$ with divisor $2(0,1)+(1,2)$. It works in the symmetric
    coordinates of the two colliding points and verifies the $t_2$ equations at the initial
    point, the characteristic polynomial and the vanishing of the adjugate row with multiplicities
    over $\Q$. This tests a local example. The global assertions use the proof above.
    For Corollary~\ref{cor:divisortrace},
    \texttt{check\_brezhnev.py} checks the leading coefficients symbolically
    for $m=4,5,7,8,10,11$, the rational example of \cite[(8.38)--(8.43)]{DGU1}
    and three smooth genus-three curves, including the examples with the
    same $R$ but different $v$ or different $(R_x,M_x)$.
    These exact tests supplement the proof above. The corollary uses known
    trace identities. Independent review and priority for the compact
    expression remain open.

    The polynomial substitutions in the proof of Theorem~\ref{thm:J3} are checked in \texttt{check\_theorem31.py}. The change of basis after Theorem~\ref{thm:conv} is checked exactly in \texttt{check\_intuition.py}. The algebraic identities in Theorem~\ref{thm:J3} and in the remark after it, Proposition~\ref{prop:norm} (for $p\le5$, on random integer matrices), the identities in the remarks headed ``Why'' (the adjugate for $p=2,3,4$; the free projector for $p\le8$; the projector of trace one and a Jordan block with the same invariants; the vanishing of $a_{3j}$ to order $30$ for constant coefficients) and Section~\ref{sec:four} were checked by computer algebra, as was the recursion of Theorem~\ref{thm:formal} for $j\le3$. Theorem~\ref{thm:sigma} was tested in exact rational arithmetic for $m=4$ and $m=5$, and the lemma in its proof at $40$ digits for $m=4$ and $m=5$ on random jets at one point (the Dirichlet divisor is nonspecial, the functions $\chi_j$ have pole order $j$ at $P_\infty$), and Theorem~\ref{thm:hier}, with the relations for $m=5$, for $m=2,4,5,7,8$ and the flows up to $t_8$ (up to $t_5$ for $m=2,7,8$), including $s_*\ne0$ for $m=2,5$. A curve was put through $g$ random rational points, the points were moved along the flow as power series, $F_m$ and $\alpha_m$ were computed from \eqref{eq:R1}, and the expressions $S_m$ and $T_m$ of \cite{DGU2} were found to reproduce the coefficients of the curve. The expansion of Theorem~\ref{thm:smooth} was compared with a numerical resolvent for a smooth potential that has no curve. Proposition~\ref{prop:anyp} was tested for $p=4$, $m=5$ (genus $6$): a commuting pair was constructed from random rational initial data by solving $[P_5,L_4]=0$ jet by jet, with $P_5=(L_4^{5/4})_++c_3(L_4^{3/4})_++c_2(L_4^{1/2})_++c_1(L_4^{1/4})_+$; the curve is nonsingular, the entry $(1,4)$ of $\adj(y-J)$ has the form \eqref{eq:anyp}, the first row has exactly $6$ common zeros on the curve, and $x$ moves their Abel image by the unit vector of $u_1$, to $30$ digits in a computation with $50$ digits. Theorem 2 of \cite{BL} itself was not tested. The $N$-point formula stated after Theorem~\ref{thm:sigma} was tested in exact arithmetic for the projector $\adj(y-J)/\cF_y$ of the genus-one pairs $(L_2,P_3)$ and $(L_3,P_2)$, $N=2,3,4$, as identities modulo $\cF$ at each point; it also fixes the direction of the $x$-flow. Proposition~\ref{prop:higher} was tested in exact arithmetic: (ii) as formal series for $p=3,4,5$ (with $K_{s+1}=\res L_p^{s/p}$ for $s\le4$) and on the rational operators $L_pT=T\partial^p$, $T=\partial-1/x$, for $p=4,5,6$, where $\psi$, $\psi^*$ and $f$ are explicit; (i), (ii) and (iii) on the genus-$6$ pair above, modulo $\cF$ and in the expansion at $P_\infty$ up to $\zeta^{-5}$. Proposition~\ref{prop:singular} was tested in exact arithmetic over $\Q(\sqrt{-3})$ on operators obtained by dressing (one and two solitons, and rational operators, with $m=2,4,5$): $\phi$ computed from $\psi\psi^*$ agrees with $[\adj(y-J)]_{13}$ computed from $P_m$, $\det(y-J)=\cF$, and the orders of $dz/\cF_y$ and of $\Omega(x)$ at the singular preimages are as stated; the nodal limit of the example $m=2$ was checked symbolically. For Proposition~\ref{prop:invfibre}, \texttt{check\_inversion\_fibres.py} compares ranks and local expansions exactly for $p=2,3,4,5$. It finds all three choices in the example, excess two at an omitted point for $(p,m)=(3,7)$, and excess one at a triple ramification point occurring twice in $D$. The programs accompany this paper.


bsq_0r_real_curves.tex

    \section*{Computations}
    For Theorem~\ref{thm:thetapeaks}, \texttt{check\_theta\_peaks.py} samples the square elliptic lattice at heights $3000$ and $12000$. At the latter the scaled point and full-period probabilities are $9.436$ and $3.477$ against $3\pi$ and $2\sqrt3$. For the rounded genus-three periods of Section~\ref{sec:real} it checks the principal part near one zero and the curvature by a circular mean. It also tests the irrational elliptic line up to $N=10000$. These are numerical illustrations only.

    The intersection numbers in Section~\ref{sec:real} are checked in \texttt{check\_conjecture3\_certified.py}. The counterexample in Section~\ref{sec:real} was computed in ball arithmetic with rigorous error bounds, as described there. A separate floating-point program, \texttt{check\_conjecture3\_independent.py}, written without the first, recomputes the periods, the symmetry of $\tau$ and all fourteen winding numbers; it does not recompute the intersection matrix. For Proposition~\ref{prop:sstar} the identities for $y_0$ and $W$ were checked symbolically for $n\le4$, the count of zeros of $\hat R-c$ in $\mathcal O$ (in the general form $3n+2-\#\{j:\hat R\to+\infty\text{ at both ends of }I_j\}+\#\{j:\hat R\to-\infty\text{ at both ends}\}$) was compared with the roots of $T^2-c^2(-S)^3$ for $120$ random $S$, $T$, $c$ with $n\le3$, and the examples with two ovals ($m=5$) and with $3n$ ovals ($m=5$ and $m=8$) were verified exactly; a contour plot of the curve with $m=5$ shows the same three ovals. For Proposition~\ref{prop:patch}, the triangulation, the sign condition and the integrality were checked exactly for $n\le10$. The polynomial $b_t$ in normal form was checked to be nonsingular with exactly three compact ovals for $n=1$ and $t=\tfrac18,\tfrac1{10},\tfrac1{20}$, and with exactly six for $n=2$ and $t=\tfrac18,\tfrac1{12},\tfrac1{20}$. For Proposition~\ref{prop:count}, \texttt{check\_real\_translates.py} counts the translates exactly from $2\re\tau$ modulo two, for the two printed examples of \cite{BS}, for split elliptic products and for every symmetric binary matrix through genus four; it evaluates no theta function and integrates no period, and it does not test the reading of their period matrices. The proofs of Corollary~\ref{cor:ovalholes} and Theorem~\ref{thm:missingorders} use no numerical inference. For the lifts in \texttt{check\_patchwork.py}, $n=1,\ldots,10$, \texttt{check\_amoeba.py} verifies the three error bounds and the two-term comparisons by rational inequalities at $t=2^{-128}$ for $165$ interior vertices and $970$ incident edges, counted at their interior ends. It also checks the signs and a real slice of the circuit in \cite[Theorem 26.1]{Ni}, and the persistence of an oval under two constant perturbations of a singular quintic; it gives no threshold uniform in $n$. The script \texttt{check\_amoeba\_orders.py} checks the phase inequalities with a perturbation margin, the rectangle estimates and the supporting planes for all $124$ subset choices at $k=\lceil n/2\rceil$, $1\le n\le10$. For $k=1$ it certifies optimal examples in these ten degrees by rational inequalities and squarefree discriminants modulo $1009$, and it checks the three interior orders shown in \cite[Example 2.13]{Kra} by a phase identity and ball arithmetic. The programs accompany this paper.


bsq_10_removing_singular_spectrum.tex

    \section*{Computations}
    Check scripts for the formulas of this paper accompany it; the README of the repository lists them by result.


bsq_11_prescribed_multiplicity.tex

    \section*{Computations}
    Check scripts for the formulas of this paper accompany it; the README of the repository lists them by result.


bsq_12_cells_zero_energy.tex

    \section*{Computations}
    Check scripts for the formulas of this paper accompany it; the README of the repository lists them by result.


bsq_2_floquet_three_point.tex

    \section*{Computations}
    The inversion of $\Gamma(\zeta)=t_n$ in Theorem~\ref{thm:threepointasym} and the confirmation of the expansion of
    $-i\mu_n$ with 50 digits from the exact equation are in \texttt{check\_threepoint\_asym.py}. Check scripts for the other formulas of this paper accompany it.


bsq_5_recovery_nonuniqueness.tex

    \section*{Computations}
    The separation of the sixteen slopes in the example of Proposition~\ref{prop:slopes} is computed in ball arithmetic by
    \texttt{check\_divisor\_slopes.py}, and the root counts in the proof of Theorem~\ref{thm:realloop} by
    \texttt{check\_divisor\_loop.py}, and the eight backgrounds in the example after Theorem~\ref{thm:background} by
    \texttt{check\_background.py}. The interval inequalities in Theorem~\ref{thm:weylmeasure}
    are verified by \texttt{check\_weyl\_optimal.py}. Check scripts for the other formulas of this paper accompany it.


bsq_7_odd_order.tex

    \section*{Computations}
    The excess $|p_+-p_-|$ in the remark after Theorem~\ref{thm:acodd} is checked exactly for orders $2$ to $8$ by
    \texttt{check\_flux\_signature.py}: the plane-wave formula with symbolic coefficients, and the signed count of real roots
    against the signature of $B$ at $30$ energies for each order. Check scripts for the other formulas of this paper accompany it.


bsq_8_one_channel.tex

    \section*{Computations}
    Check scripts for the formulas of this paper accompany it; the README of the repository lists them by result.


bsq_9_point_spectra.tex

    \section*{Computations}
    Check scripts for the formulas of this paper accompany it; the README of the repository lists them by result.

### bsq_4_scattering_embedded.tex · revised preliminaries

    % References such as II.\ref{II-thm:transform} are to Part II of this series, read from its .aux file
    \externaldocument[II-]{bsq_2_floquet_three_point}
    \externaldocument[VII-]{bsq_7_odd_order}
    \noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.
    Part V uses the eigenvalues of this paper: the soliton on a constant background
    (i) For $x\ge a$ the coefficients vanish and $\bar\chi=e^{-\zeta x}$, so for every function $f$
    zero for $\theta=\omega\zeta,\omega^2\zeta$. So $B(\psi,\chi)=3\zeta^2D$, a constant by the Lagrange identity (Lemma~I.\ref{I-lem:lagrange}). The jet of
    $+\infty$, and $B(\psi,\chi)\ne0$ by Lemma~I.\ref{I-lem:weyl}.
    As in the proof of Proposition~II.\ref{II-prop:avg}(i), $(H-\lambda)\dot\psi=\psi$ and $\psi\bar\chi=iB(\dot\psi,\chi)'$, so
    by Lemma~I.\ref{I-lem:weyl}(iii), for $b>a$,
    $\int_{-b}^bG_H\,dx=-D'/D-2b\dot\zeta+o(1)$, and $-2b\dot\zeta=\int_{-b}^bG_0\,dx$. For $x\ge a$,
    Lemma~I.\ref{I-lem:weyl}(iii) gives
    (v) As in the proof of Proposition~II.\ref{II-prop:avg}(iv), write the jet of $\psi$ as $\Delta VT_Nv$, with $\Delta=\operatorname{diag}(1,\zeta,\zeta^2)$
    and the matrices of the proof of Theorem~I.\ref{I-thm:boundary}. Here $\Delta$ denotes the scaling matrix called $D$ there, to distinguish it from the scattering function. Then $(\log v_1)'=\zeta+(\Lambda_N)_{11}+O(\zeta^{-N})$. Outside $[-a,a]$ the
    coefficients vanish, $T_N=1$ and $\Lambda_N=0$, so $v_1=e^{\zeta x}$ for $x\le-a$ and $v_1=D\,e^{\zeta x}$ for
    $x\ge a$. Hence $\log D=\int_{-a}^a(\Lambda_N)_{11}\,dx+O(\zeta^{-N})$. Here
    $(\Lambda_N)_{11}=\sum_{j\ge1}\ell_j\zeta^{-j}$ with differential polynomials $\ell_j$ in $q_1$, $p$ without constant
    term. By Proposition~II.\ref{II-prop:avg}(iv) and its proof, $\langle\ell_j\rangle=-\langle a_{j+3}\rangle/j$ for all smooth
    coefficients of period one, and by scaling for every period. Apply this to the periodic continuation of $q_1$, $p$
    with a period greater than $2a$: the integrals over a period are the integrals over $\R$.
    each flow is a total derivative: this holds for periodic coefficients by the remark after
    Proposition~II.\ref{II-prop:avg}, and so it is an identity between differential polynomials. The first that is not
    among them, agree with Proposition~\ref{prop:onto}(i) in all cases: $8,14,20,26,32,38$ for zero and for constant coefficients; $8,15,21,27,33,39$ for the genus-one example of Proposition~II.\ref{II-prop:Q} (commuting operators of
    for $x\le x'$ (Lemma~I.\ref{I-lem:weyl}(iii)). By (i) this extends continuously to $\lambda$, locally
    uniformly in $(x,x')$. The formula for $x\ge x'$ and the formula for the difference follow from the pattern of $B$,
    as in the proof of Proposition~II.\ref{II-prop:perres}(i). This is Theorem~I.\ref{I-thm:ac}(iv), (v), for $\varphi/(\sqrt3|k|)$.
    \bibitem{PartIII} R. Dickson, \emph{The Boussinesq Lax operator. III. Ergodic coefficients and the density of states}, draft, 2026.
    \bibitem{PartVIII} R. Dickson, \emph{One channel at third order: averaged embedded spectra, Lyapunov exponents and localized states in the absolutely continuous spectrum}, draft, 2026.
    \bibitem{PartXII} R. Dickson, \emph{Random cells and the spectrum near zero energy for differential operators of odd order}, draft, 2026.

### bsq_7_odd_order.tex · revised preliminaries

    \emph{Verification for Theorem~\ref{thm:qpac}.}

### bsq_11_prescribed_multiplicity.tex · revised preliminaries

    \noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.
    Differentiating in $P$ and applying the Lagrange identity as in Proposition~II.\ref{II-prop:avg}(i) gives
    \bibitem{PartIII} R. Dickson, \emph{The Boussinesq Lax operator. III. Ergodic coefficients and the density of states}, draft, 2026.
    \bibitem{PartIV} R. Dickson, \emph{The Boussinesq Lax operator. IV. Scattering and prescribed embedded eigenvalues}, draft, 2026.
    \bibitem{PartVIII} R. Dickson, \emph{One channel at third order: averaged embedded spectra, Lyapunov exponents and localized states in the absolutely continuous spectrum}, draft, 2026.
    \bibitem{PartIX} R. Dickson, \emph{Point spectra of differential operators of odd order with integrable coefficients}, draft, 2026.
    \bibitem{PartXII} R. Dickson, \emph{Random cells and the spectrum near zero energy for differential operators of odd order}, draft, 2026.

## 27 December 2026 · AI disclosure wording before revision

    was produced with AI models: Anthropic's Claude and OpenAI's ChatGPT/Codex did the literature search, the computations and the check scripts, found and wrote the proofs, and drafted the text; they also reviewed each other's work. Each result was checked by computer, by exact or interval arithmetic where possible and otherwise numerically. The author directed the work and takes responsibility for any errors, but does not claim the expertise of a working research mathematician; independent expert review has not yet taken place.
    was produced with AI models: Anthropic's Claude and OpenAI's ChatGPT/Codex did the literature search, the computations and the check scripts, found and wrote the proofs, and drafted the text; they also reviewed each other's work. Each result was checked by computer, by exact or interval arithmetic where possible and otherwise numerically; the algebraic identities of double commutation used in Section~\ref{sec:dc} were also verified in the Lean proof assistant. The author directed the work and takes responsibility for any errors, but does not claim the expertise of a working research mathematician; independent expert review has not yet taken place.
    was produced with AI models: Anthropic's Claude and OpenAI's ChatGPT/Codex did the literature search, the computations and the check scripts, found and wrote the proofs, and drafted the text; they also reviewed each other's work. The checks described above use exact, interval and floating-point arithmetic. They test specific identities and examples. The author directed the work and takes responsibility for any errors, but does not claim the expertise of a working research mathematician; independent expert review has not yet taken place.


## 27 December 2026 · Claude · #308: Paper IV, proofs of IV.2.1(iii) and IV.2.2(ii)–(iv), (vi) for compact support

Replaced by references to IV.3.1, which proves them for integrable coefficients. The old text:

```latex
% IV.2.1(iii), old proof
(iii) For real $\lambda$ the cube roots of $z$ are $\zeta$, $ik$ and $-\bar\zeta$. For $x\le-a$ the bounded solution
has no term $e^{-\bar\zeta x}$, which grows at $-\infty$ faster than $e^{\mu|x|}$, and its coefficient of $e^{ikx}$ is
not zero, since otherwise $\varphi\in K^u$. For $x\ge a$ it has no term $e^{\zeta x}$. This gives the two forms. For
$x\le-a$ the coefficient of $e^{-\bar\zeta x}$ in $\chi$ is $\bar D$, by the proof of (ii). The equation has no term in
$u''$, so the Wronskian determinant of $\psi,\varphi,\chi$ is constant. In terms of the Wronskian $W_0$ of
$e^{\zeta x}$, $e^{ikx}$, $e^{-\bar\zeta x}$, which is constant because the exponents add up to zero, it is
$\bar D\,W_0$ for $x\le-a$ and $D\,T\,W_0$ for $x\ge a$, since the matrices of coefficients are triangular.


% IV.2.2(ii), old proof of the criterion
there, and then everywhere. Let $\lambda\ne0$ be real and $u$ an eigenfunction. For $x\le-a$ it is a combination of
the three exponentials, and square integrable only if it is a multiple of $e^{\zeta x}$; so $u$ is a multiple of
$\psi$, and in the same way of $\chi$. Then $\psi=c\,\chi$ with $c\ne0$, and
$3\zeta^2D=B(\psi,\chi)=c\,B(\chi,\chi)=0$, because $B(\chi,\chi)$ is constant and tends to zero at $+\infty$.
Conversely, if $D(\lambda)=0$, then $\alpha=0$ by (i), so $\psi=\beta e^{-\bar\zeta x}=\beta\chi$ for $x\ge a$, hence
everywhere; $\beta\ne0$ because $\psi\ne0$; and $\psi$ is square integrable.


% IV.2.2(ii) formula for the derivative, and (iii), old proofs
Let $D(\lambda_j)=0$. Near $\lambda_j$ the jets of $\psi$ and the coefficients $D$, $\alpha$, $\beta$ are analytic in
$\lambda$, as functions of $\zeta$. As in the proof of Proposition~\ref{prop:scat}(ii),
$\psi\bar\chi=iB(\dot\psi,\chi)'$, so $\int_{-b}^b\psi\bar\chi\,dx=i\bigl[B(\dot\psi,\chi)\bigr]_{-b}^{b}$. At
$\lambda_j$, for $x\ge a$,
\[
\dot\psi=D'e^{\zeta x}+\alpha'e^{ikx}+\bigl(\beta'-\beta\,\dot{\bar\zeta}\,x\bigr)e^{-\bar\zeta x} ,
\]
because $D=\alpha=0$. By \eqref{eq:Bright} the first term contributes $3\zeta^2D'$ to $B(\dot\psi,\chi)$, the second
and the term with $\beta'$ nothing, and the last $-\beta\dot{\bar\zeta}(\zeta-2\bar\zeta)e^{-(\zeta+\bar\zeta)x}$, which tends
to zero as $x\to+\infty$. For $x\le-a$ both $\dot\psi=\dot\zeta xe^{\zeta x}$ and $\chi=\psi/\beta$ decay
exponentially with their derivatives. So $\int_\R\psi\bar\chi\,dx=3i\zeta^2D'(\lambda_j)$, and the left side is
$\beta\int|\chi|^2dx\ne0$.

(iii) The solutions that are bounded on $(-\infty,-a]$ are the combinations of $e^{\zeta x}$ and $e^{ikx}$ there; they
form a plane $U_-$, which contains $\psi$. Those bounded on $[a,\infty)$ form the plane $U_+$ of combinations of
$e^{ikx}$ and $e^{-\bar\zeta x}$ there, and $\psi\notin U_+$ because $D\ne0$. So $U_-\cap U_+$ is a line; let
$\varphi$ span it. It is not a multiple of $\psi$, so its coefficient of $e^{ikx}$ for $x\le-a$ is not zero, and we
make it $1$. This gives the two forms, with some $T$. By \eqref{eq:Bfree}, evaluated for $x\le-a$ or for $x\ge a$,
\[
B(\psi,\psi)=B(\chi,\chi)=B(\varphi,\psi)=B(\varphi,\chi)=0,\qquad B(\varphi,\varphi)=-3k^2=-3k^2|T|^2,
\]
and $B(\psi,\chi)=3\zeta^2D\ne0$. In particular $|T|=1$, and $\psi$, $\varphi$, $\chi$ are a basis of the solutions.
The Wronskian argument in the proof of Proposition~\ref{prop:scat}(iii) gives $T=\bar D/D$; it used only the two
forms and $D\ne0$.

For $\operatorname{Im}\lambda'>0$ the Green's function is $i\psi(x,\lambda')\overline{\chi(x',\lambda')}/(3\zeta^2D(\lambda'))$
for $x\le x'$, with the $\psi$ and $\chi$ of Proposition~\ref{prop:scat}(i). The jets of $\psi$ and $\chi$ and $D$ are
continuous in $\lambda'$ up to the real axis away from $0$, so this extends continuously to our $\lambda$, locally
uniformly in $(x,x')$. The formula for $x\ge x'$ and the formula for the difference follow from the pattern of $B$,
as in the proof of Proposition~II.\ref{II-prop:perres}(i). This is Theorem~I.\ref{I-thm:ac}(iv), (v), for $\varphi/(\sqrt3|k|)$.

% IV.2.2(iv), old proof
(iv) The coefficient $c$ is continuous on $\Sigma'$: $e^{ikx}+c\,e^{\zeta x}$, continued to $x\ge a$, must have no term
$e^{\zeta x}$, and $c$ is minus the coefficient of $e^{\zeta x}$ in the continuation of $e^{ikx}$, divided by $D$. So
$\varphi(x,\lambda)$ is continuous on $\R\times\Sigma'$. With (iii), the proof of Theorem~I.\ref{I-thm:ac}(vi) applies to
$\Sigma'$ in place of $\Sigma$ without change. It gives the formula for $E(\Delta)$ and the unitary map on the range
of $E(\Sigma')$, and it shows that the singular part of $E$ lives on the finite set $\R\setminus\Sigma'$. So the
singular part is a sum of eigenprojections, which are described in (ii).


% IV.2.2(vi), old proof
(vi) We use the variable $k=\lambda^{1/3}\in\R$. Let $K_0$ be the finite set of $k$ with $k=0$ or $k^3=\lambda_j$ for
some $j$. For $k\notin K_0$ let $\varphi_-(x,k)=\sqrt3|k|\,\varphi(x,k^3)$, so that $\varphi_-=e^{ikx}+c\,e^{\zeta x}$ for
$x\le-a$ and $\varphi_-=T\,e^{ikx}+c'e^{-\bar\zeta x}$ for $x\ge a$, by (iii); and let $\varphi_+=\varphi_-/T$, which is
$e^{ikx}+(c'/T)\,e^{-\bar\zeta x}$ for $x\ge a$. These functions depend smoothly on $k\notin K_0$, since $D$ is real
analytic and not zero there and the solutions of the equation depend analytically on $\lambda$. Let
$(\mathcal F_\pm f)(k)=\int_\R\overline{\varphi_\pm(x,k)}f(x)\,dx$. Since $d\lambda=3k^2dk$, (iv) says that $\mathcal F_-$
is a unitary map of the orthogonal complement of the eigenfunctions onto $L^2(\R,\frac{dk}{2\pi})$ that carries $H$ to
the multiplication by $k^3$; and $\mathcal F_+=T(k^3)\,\mathcal F_-$, because $|T|=1$, so $\mathcal F_+$ has the same
properties.

Let $g\in L^2(\R)$ with $\hat g=\mathcal F_0g$ smooth and of compact support in $\R\setminus K_0$; these $g$ are dense.
By (iv) and the spectral theorem,
\[
\bigl(e^{-itH}\mathcal F_-^*\hat g-e^{-itH_0}g\bigr)(x)=\frac1{2\pi}\int_\R\hat g(k)\,e^{-ik^3t}\bigl(\varphi_-(x,k)-e^{ikx}\bigr)dk .
\]
For $x\le-a$ the bracket is $c(k)e^{\zeta x}$, and $\operatorname{Re}\zeta\ge\delta>0$ on the support of $\hat g$; for
$|x|\le a$ it is bounded; for $x\ge a$ it is $(T-1)e^{ikx}+c'e^{-\bar\zeta x}$. All the terms except the one with $T-1$ are
bounded by $Ce^{-\delta|x|}$, uniformly in $t$, and tend to zero for every $x$ as $|t|\to\infty$, by the lemma of Riemann
and Lebesgue in the variable $k^3$; so their norm in $L^2(\R)$ tends to zero. In the remaining term, for $x\ge a$ and
$t<0$, the derivative of the phase $kx-k^3t$ is $x+3k^2|t|\ge a+3k_0^2|t|$, where $k_0>0$ is the distance of the support of
$\hat g$ from $0$; integration by parts $n$ times bounds the term by $C_n(x+|t|)^{-n}$, so its norm in $L^2(a,\infty)$ tends
to zero as $t\to-\infty$. Hence $e^{itH}e^{-itH_0}g\to\mathcal F_-^*\mathcal F_0g$ as $t\to-\infty$. The operators
$e^{itH}e^{-itH_0}$ are unitary, so $W_-$ exists and equals $\mathcal F_-^*\mathcal F_0$. In the same way, with
$\varphi_+$ and $t\to+\infty$ (now the term with $1/T-1$ lives on $x\le-a$, where the derivative of the phase is at most
$-a-3k_0^2t$), $W_+=\mathcal F_+^*\mathcal F_0$. Both are isometries onto the range of $\mathcal F_\mp^*$, which is the
orthogonal complement of the eigenfunctions. Finally
$S=W_+^*W_-=\mathcal F_0^*\mathcal F_+\mathcal F_-^*\mathcal F_0=\mathcal F_0^*\,T(k^3)\,\mathcal F_0$.

% IV.3.1(iv), old end of the proof
In the proof of Proposition~\ref{prop:cs}(vi) use $\varphi$ here as the incoming kernel and $\varphi/T$
as the outgoing one. The compact remainders tend to zero in norm on $e^{-itk^3}\hat g(k)$ supported in $I$,
since these vectors tend weakly to zero by the Riemann--Lebesgue lemma in $k^3$. The remaining plane waves
on the opposite half-lines tend to zero there by the same integration by parts as in that proof
($T$ is smooth on $I$ by (i)). Smooth packets supported inside such intervals span a dense subspace
since the excluded set is countable and closed. The unitary expansion in (iii) now gives completeness
and $S=T(H_0)$ as before.
```

## 27 December 2026 · Claude · #310: Paper VI, introduction, earlier results on transport (long form)

```latex
\medskip
\noindent\textbf{Earlier results on transport.} Damanik, Malinovitch and Young \cite[Section~4.3]{DMY24} survey what is known for
one-dimensional operators with absolutely continuous spectrum. Strong ballistic transport was proved
for periodic Schr\"odinger operators by Asch and Knauf \cite[Theorem~2.3]{AK98}, and for periodic block Jacobi matrices
by Damanik, Lukic and Yessen \cite[Theorem~1.6(a)]{DLY15}. For limit-periodic Jacobi matrices
Fillman \cite[Theorem~1.1]{Fi17} and Han and Gomez Solis \cite[Definition~1.2 and Theorem~1.1]{HG25}
give sufficient rates of periodic approximation. For nested periods $q_n$ the latter use
$q_{n+1}^3 e^{\eta q_n}\|J-J_{q_n}\|\to0$ in place of $e^{\eta q_{n+1}}\|J-J_{q_n}\|\to0$,
with $\eta$ sufficiently large for the coefficient bounds. Both exclude nonzero kernel vectors in
$\ell^1$, which contains $D(X)$ by Cauchy--Schwarz. For quasi-periodic operators, Kachkovskiy \cite[Theorems~3.1 and~3.2]{Ka16} proved convergence of the
time-averaged velocity along a sequence of times for almost every phase, when the cocycles are $L^2$-reducible, with
$\|Q(x)\|=\frac1\pi\operatorname{ess\,sup}dE/dN$; Ge and Kachkovskiy \cite[Theorems~2.1 and~2.2]{GK23} proved strong
ballistic transport for every phase on sets of energies where the cocycles are smoothly reducible, globally under an
integrability condition on the conjugations. Cai, Lv and Wang \cite[Theorem~1.2]{CLW24} verified their hypotheses for small $C^k$
potentials with Diophantine frequency, under an arithmetic condition on the rotation number. Zhang and Zhao \cite[Theorem~1]{ZZ17} proved ballistic transport in the
exponent sense for analytic one-frequency potentials with purely absolutely continuous spectrum (the lower bound for almost
every phase, the upper bound for every phase);
Kachkovskiy \cite[Theorem~2.4]{Ka20} proved strong ballistic transport for almost every phase of small analytic quasi-periodic
potentials from exponential dynamical localization of the dual family. In the continuum, Young \cite[Theorem~1.2]{Yo23} and
Gomez Solis \cite[Theorem~1.2]{GS26} proved it for limit-periodic potentials approximated exponentially fast by periodic ones,
for each such operator, on initial states of the class $D_s$, $s>2$ (regular and fast-decaying). Ge and Kachkovskiy write that they are not aware
of results of this form for general Schr\"odinger operators with absolutely continuous spectrum, apart from decaying potentials
\cite[Section~1.1 and footnote~1]{GK23}. In each of these classes the velocity operator is built from the structure of the potential
(Bloch bands, the dual eigenvectors, limits of periodic approximants). Kachkovskiy relates it to the density of states: in the
proof of his Theorem~3.2 \cite[Lemma~5.3, (5.1)--(5.3) and the end of Section~5]{Ka16}, the limit operator of the dual family is
diagonal in the dual eigenbasis, with entries of modulus $\frac1\pi(dN/dE)^{-1}$ at the corresponding energies. So for
$L^2$-reducible quasi-periodic families the speeds $1/(\pi k')$ are already there, along a sequence of times and after averaging
over phases; he calls the argument fairly standard and refers to Avila, Fayad and Krikorian for analytically reducible cocycles.
What Theorem~\ref{thm:main} adds is the generality (every bounded ergodic potential, no duality or reducibility),
convergence for all times, the fibrewise description for almost every single phase, and the position operator.
The survey asks whether purely absolutely continuous spectrum implies ballistic transport for every one-dimensional
Schr\"odinger operator \cite[Open Question~4]{DMY24}. Theorem~\ref{thm:main} does not answer this question, which concerns
each operator, but gives the ergodic almost-sure version for all bounded potentials, with the velocity identified. In the
classes above it is weaker in one respect: the theorems for limit-periodic potentials hold for every operator of the class, not
for almost every phase, and Fillman's \cite[Corollary~2.2]{Fi17} gives a rate $t^{-1/5}$ in the periodic case, while
Theorem~\ref{thm:main} gives none. The survey also asks whether strong ballistic transport holds for all states in $D(X)$ for every
finite-gap Jacobi matrix \cite[Open Question~5]{DMY24}, and for a dense set of states for Jacobi matrices of the Sodin--Yuditskii
class \cite[Open Question~6]{DMY24}. Theorem~\ref{thm:finitegapvelocity} gives an affirmative answer to
Question~5 in the reflectionless setting of the survey. In fact a bounded correction $K$ gives
$U_t^*(X-K)U_t=X-K+t\mathcal V$ on $D(X)$. We obtain $K$ from the energy derivative
of the wave and the finite-gap formula of Teschl \cite[Theorem~9.2]{Te00}.
Theorem~\ref{thm:hulltransport}, with Corollary~\ref{cor:continuumhull}(a), answers Question~6 for all nonzero states in $D(X)$.
For discrete operators in continuous strictly ergodic families it also gives a special case of Question~4: the limit exists at every phase on the
absolutely continuous subspace. The proof integrates over energy, where the waves depend continuously on the phase in measure, and uses a
superadditive block average in place of the ergodic theorem at fixed energy.
We obtain no rate in this generality. For the almost Mathieu operator we only need
absolute continuity from Avila \cite[Main Theorem]{Av08}. For comparison, Ge and Kachkovskiy
\cite[Section~2.4 of the preprint]{GK23} obtain local ballistic transport for this model
when $\log|\lambda|<-\beta(\alpha)$, where $\beta(\alpha)=\limsup_j(\log q_{j+1})/q_j$
for the continued fraction denominators of the frequency. Their Corollary~2.3, with
application~(2) after it, gives strong ballistic transport on all of $\ell^2(\Z)$ when
$\beta(\alpha)<\infty$ and $|\lambda|$ is small depending on $\beta(\alpha)$.
Corollary~\ref{cor:continuumhull}(b) removes the smallness and the condition on $\beta(\alpha)$.

Theorem~\ref{thm:rateobstruction} shows that the inverse-time estimate for the averaged
current characterizes finite-gap spectra within the homogeneous reflectionless class.
For Cantor spectrum the remainder after subtracting the linear motion of $\delta_0$
has unbounded time mean square on a dense $G_\delta$ set of phases.
Thus convergence after division by time is consistent with an unbounded remainder.
We assert no almost-sure divergence.

Theorem~\ref{thm:hulltransport} covers $-d^2/dx^2+V_\omega$ as well. The survey notes that a continuum
version of its Question~6 may be posed; Corollary~\ref{cor:continuumhull}(c) answers it for all nonzero states in $H^1(\R)\cap D(X)$.
Pure absolute continuity in an energy interval suffices for the states in its spectral subspace, which gives strong ballistic transport at
high energy for every analytic quasi-periodic potential with Diophantine frequencies.
For small potentials of this kind Zhao \cite[Theorem~1]{Zh17} had proved linear upper and lower bounds.
Theorem~\ref{thm:finitegapcontinuum} is the counterpart of Theorem~\ref{thm:finitegapvelocity}: for finitely many gaps the error is
$O(1/|t|)$, with a constant that depends only on the band edges. Its proof replaces the theta functions by the motion of
the zeros of the Green's function around the gaps, and it identifies the velocity with the commuting operator of the stationary KdV hierarchy.
For infinitely many gaps Theorem~\ref{thm:continuumcuts} rules out this current estimate even with the $H^1$ norm on the right if the spectrum is purely absolutely continuous at every phase. If this holds only in an energy interval, it suffices that gaps accumulate inside the interval or escape to infinity in it. At a finite end point a logarithmic thickness condition is added.
```

## 27 December 2026 · V, sampled linear program

    For all coefficients in $\mathcal C_5$ with this
    curve, a sampled linear program for (vi) gives approximate outer bounds
    $-24.14\lesssim q_1\lesssim72.81$ and $|p|\lesssim30.92$. The rounding is not certified.


## 27 December 2026 · Claude · #311: notes/strip-velocity.md of 18 December (direct proof for identity hopping), replaced by VII, `cor:stripmotion`

Ballistic transport on a strip with both zero and nonzero Lyapunov exponents

Research draft, 18 December 2026. This is a proposed extension with a proof for **identity hopping and bounded real symmetric blocks**. Independent review and priority checks remain open. It uses the multiplicity theorem of Kotani and Simon and adapts [Part III, 4.10–4.12](../tex/bsq_3_ergodic_density_of_states.tex) and [the scalar velocity manuscript, Section 6](../tex/bsq_6_ballistic_transport.tex). The sign of the form below is chosen to give velocity directly.

#### Statement

On the whole line take $(Hu)_n=u_{n+1}+u_{n-1}+V(T^n\omega)u_n$ on $\ell^2(\mathbb Z;\mathbb C^d)$, with an invertible ergodic probability preserving map $T$ and essentially bounded real symmetric $V$. Write $U_t=e^{-itH}$, $X=n$ and $A=i[H,X]$. Use states $Y_n=(u_{n+1},u_n)^t$ and the flux matrix

$$
 B=\begin{pmatrix}0&-iI\\ iI&0\end{pmatrix}.
$$

For almost every sample and almost every energy with $2j>0$ zero Lyapunov exponents, let $Z$ be the two-sided zero exponent space. For solutions with initial states in $Z$ set

$$
 J(f,g)=Y_0(f)^*B Y_0(g),\qquad
 M(f,g)=\lim_{N\to\infty}N^{-1}\sum_{n=1}^N f_n^*g_n.
$$

The backward mean agrees, $M>0$, and $J$ has signature $(j,j)$. Let $b_k$ and $\psi_k$ be the generalized eigenvalues and an $M$-orthonormal eigenbasis for $J$ relative to $M$. The proposed velocity on the absolutely continuous subspace is multiplication by $b_k$ in the channels below. It has trivial kernel and norm at most two. For each $f$ in that subspace,

$$
 U_t^*h(X/t)U_tf\longrightarrow h(\mathcal V)f,\qquad
 \frac1t\int_0^t U_s^*AU_sf\,ds\longrightarrow\mathcal Vf
$$

in norm for every bounded continuous $h$ as $t\to\pm\infty$. If also $f\in D(X)$, then $U_t^*XU_tf/t\to\mathcal Vf$. The first mixed case is $d=2,j=1$. The result concerns the absolutely continuous subspace only.

#### 1. A two-site projection

Put $R(z)=(H-z)^{-1}$ and let $R_{10}$ denote its **two by two block compression** in the order of sites $(1,0)$. Set $L=\operatorname{diag}(0,I)$. At nonreal $z$ the projection onto data decaying at the right along those decaying at the left is

$$
 P(z)=L-iR_{10}(z)B,\qquad P(\bar z)=I-P(z)^\dagger,\qquad C^\dagger=BC^*B.
$$

Indeed a source $g$ at site zero gives a jump $(g,0)$ from the left homogeneous extension to the right one at bond zero. A source at site one gives a jump $(0,-g)$ and right data $(u_1,u_0-g)$. The two spaces have zero intersection by self-adjointness and these jumps span all data. This proves the first identity. The second uses $BLB=I-L$. For $P=P(E+i0)$ and $K=\operatorname{Im}R_{10}(E+i0)$,

$$
             2KB=P+P^\dagger-I .
$$

Take all boundary values simultaneously at all integer translates, using the scalar boundary theorem for finitely many matrix entries and polarization. Both projections transform by similarity along the real transfer $\Phi_n$ from bond zero to bond $n$. Since $\Phi_n^* B\Phi_n=B$, the density transforms as $K(T^n\omega)=\Phi_n K(\omega)\Phi_n^*$. In particular $K$ is positive, and $\mathbb E\operatorname{tr} K<\infty$ for almost every energy by Tonelli and the finite total spectral mass at two sites.

The two sites are cyclic by the recurrence, so $\operatorname{rank}K$ is the absolutely continuous multiplicity. We use Kotani and Simon, *Stochastic Schrödinger operators and Jacobi matrices on the strip*, CMP 119 (1988), Theorem 7.2 and its proof, pp. 425–426, which give multiplicity $2j$ almost everywhere on this stratum. This is the external input for the dimension. The integrability above implies $\operatorname{tr} K(T^n\omega)$ grows at most subexponentially in both directions by Markov and Borel–Cantelli. Factor $K=WW^*$ with $2j$ independent columns. Their transports are therefore in $Z$, hence span it. The positive and negative exponent spaces are isotropic and orthogonal to $Z$ by conservation and decay at one end. They pair nondegenerately by nonsingularity of $B$. Removing their paired directions leaves signature $(j,j)$ on $Z$.

#### 2. Mean and separation of the two signs

Choose $W$ measurably, put $W_n=\Phi_nW$, and write $y_n$ for its lower block. Then $W_1=W(T\omega)C(\omega)$ for a unitary $C$. Apply Birkhoff forward and backward to the product transformation $(\omega,Q)\mapsto(T\omega,C(\omega)Q)$ with Haar probability in $Q$ and observable $Q^*W^*WQ$. The means agree and dominate the conditional mean of the positive smallest eigenvalue times $I$. Remove the initial conjugation by Fubini. Since $W_n^*W_n=y_n^*y_n+y_{n+1}^*y_{n+1}$ and $\operatorname{tr} K(T^n\omega)/|n|\to0$ by the integrable tail sum, this proves the asserted means. A constant change of basis gives $M=I$ and $J=\operatorname{diag}(b_k)$. The flux bound $|b_k|\le2$ follows by averaging $|Y_n^*BY_n|\le\|Y_n\|^2$. For estimates using stationarity one can retain the original frame and the fixed change of basis along the orbit.

Here is the step needed in mixed multiplicity. The algebraic identity $P(KB)=(KB)P^\dagger$ and its adjoint counterpart show that $P$ and $P^\dagger$ preserve $Z$ and $Z^{\perp_B}=\ker(KB)$. On the latter $P^\dagger=I-P$, so the range and kernel there are separately isotropic. On $Z$ we claim that $P$ is the projection onto $b_k>0$ along $b_k<0$.

To see this take a solution at $z=E+i\sigma\delta$, $\sigma=\pm1$, square summable on the side $s=\pm1$ (right is positive), whose initial state tends to $w$. Allow $w$ to have a component outside $Z$. With $w_n$ its state and $a_n=J^{-1}W_n^*Bw_n$ in mean-normalized coordinates, direct subtraction gives

$$
 J(a_n-a_{n-1})=-\sigma\delta y_n^*u_n,\qquad
 w_n^*Bw_n-w_{n-1}^*Bw_{n-1}=-2\sigma\delta\|u_n\|^2 .
$$

The second equation bounds $\delta\sum\|w_n\|^2$ on the chosen half-line. The first gives, by Cauchy–Schwarz and the means, subsequential compact convergence of $a_{s\lfloor t/\delta\rfloor}$ to a continuous $a(t)$ growing at most as $C(1+\sqrt t)$. Indeed the scaled sums of $y_n^*y_n$ converge uniformly on compact intervals to $tI$ by monotonicity of their quadratic forms. The maximal jump tends to zero, so linear interpolation gives the same limit.

For clarity, let $\Pi_n=W_nJ^{-1}W_n^*B$ and let $D_N$ at bond zero be the supremum over nonzero $w$ of

$$
 \frac{\|(I-\Pi_0)w\|^2}{\|w\|^2+\|\Pi_0w\|^2+\|\Phi_Nw\|^2+\|\Phi_{-N}w\|^2}.
$$

It is at most two and tends to zero almost surely. Otherwise a convergent subsequence of unit maximizers has bounded images at both endpoints. For each sign, the components along the expanding right singular directions tend to zero by the diverging least expanding singular value. The nonexpanding singular flags converge by the multiplicative ergodic theorem. Thus the limiting vector belongs to both nonpositive flags, hence to $Z$, a contradiction.

Fix $N$ before decreasing $\delta$. On the window $N\le sn\le T_0/\delta$ the scaled sum of the denominators evaluated at $T^n\omega,w_n$ is bounded in limsup independently of $N$. The projection term uses $\Pi_nw_n=W_na_n$ and the spatial means. The endpoint terms use the true states $w_{n\pm N}$ plus errors bounded by $C_N\delta\|w_n\|$ by finite transfer products. Cauchy–Schwarz now bounds the limsup of

$$
 \delta\sum_{0\le sn\le T_0/\delta}\|y_n\|\|(I-\Pi_n)w_n\|
$$

by a sample-dependent constant times $(\mathbb E[D_N\operatorname{tr}K])^{1/2}$ via Birkhoff. The initial $N$ sites cost $o(1)$ for fixed $N$. Here the original stationary frame bounds $\|y_n\|^2$ up to the fixed basis change. Dominated convergence sends the error to zero.

Thus $u_n$ can be replaced by $y_na_n$ in the summed first equation. Uniform convergence of the primitives and step approximation give $Ja'=-s\sigma a$, so $a_k(t)=e^{-s\sigma t/b_k}a_k(0)$. Polynomial growth excludes $s\sigma b_k<0$. Taking limits of right and left data from the actual projections at $\sigma=1$ and using their complementary ranges in $Z$ proves the claim. The lower half-plane uses $I-P^\dagger$. In particular $P|_Z$ is self-adjoint for $B$ and the identity for $KB$ gives

$$
 K=\frac12\sum_k Y_0(\psi_k)Y_0(\psi_k)^*/|b_k|.
$$

#### 3. From the density to motion

For compactly supported $g$ put $c_k=\sum_n\psi_k(n)^*g_n$. The density formula gives the transform $P_{\rm ac}g\mapsto(c_k/\sqrt{2\pi |b_k|})_k$. Indeed the spectral equation propagates the two-site density in each variable by the recurrence, or equivalently every site vector is a matrix polynomial in $H$ applied to the two cyclic sites. The resulting isometry intertwines bounded spectral multipliers by spectral calculus and is onto because the two-site vectors span each fibre. Frames can be chosen measurably by finite-dimensional diagonalization.

For $u=R(E+i\sigma\delta)g$, all fixed states have boundary limits. Across the support the projected jump at site $n$ at real energy is $i y_n^*g_n$ in the equation for $Ja$. Thus on the right the outgoing coefficient is $i c_k/b_k$ for $\sigma b_k>0$ and on the left it is $-i c_k/b_k$ for $\sigma b_k<0$. The argument of Section 2 starting at either exterior bond gives the profile on side $s$,

$$
 F_n=\sum_{s\sigma b_k>0}\frac{i\sigma c_k}{|b_k|}
            e^{-\delta |n|/|b_k|}\psi_k(n),\qquad
 \delta\sum_{\text{side}}\|u_n-F_n\|^2\longrightarrow0 .
$$

For the norm assertion the flux identity gives $\sum_{s\sigma b_k>0}|c_k|^2/(2|b_k|)$ as limiting squared norm of the scaled resolvent on the side, since the exterior component is isotropic. The means give the same answer for the profile. The mixed product on compact scaled windows uses the discarded-direction estimate above. The tail uses the bounded full resolvent norm after scaling and the exponentially small profile tail by summation by parts. Fixed offsets in the exponential tend to one. The profile holds for $P_{\rm ac}g$ at almost every energy by Poisson differentiation of the singular remainder.

Finally apply the Plancherel argument of the scalar velocity paper (now [Lemma 5.2](../papers/bsq_6_ballistic_transport.pdf#page=9) there, for scalar states; its proof is the same for vector states) with $\delta=a/T$ and $h(X/(\sigma T))$. The mean orthogonality kills the cross terms and the channel integral is
$|c_k|^2/(2\pi|b_k|)\int_0^\infty e^{-2at}h(tb_k)\,dt$.
For $0\le h\le1$ Fatou for $h$ and $1-h$ exhausts the total mass by unitarity. This gives every exponential average. The commutator estimate $\|[H,h(X/T)]\|\le2\|h'\|_\infty/T$ is unchanged because the on-site blocks commute with scalar multipliers. Thus the concentrating kernels, polarization and position cutoffs of that proof apply without change, giving all three limits stated above.

#### Checks and scope

[check_strip_velocity.py](../python/check_strip_velocity.py) uses a direct sum and a period-three model whose symmetric blocks do not commute. Both have one growing and one decaying direction at the tested energies. Flux agrees with the differentiated Bloch speeds to $3\cdot10^{-10}$. The two-site density differs from two-height extrapolation by at most $4\cdot10^{-8}$, and a separate Bloch resolvent integral checks the projection sign. These periodic tests address normalization only. Periodic block transport is already covered by [Damanik, Lukic and Yessen, Theorem 1.6](https://arxiv.org/pdf/1407.5067). The scope to check for priority is general ergodic blocks at mixed multiplicity. The proof here does not treat variable or singular hopping.

#### Audit, 18 December 2026 (Claude)

No error found. The argument follows Part III, 4.10–4.12, closely, with Kotani–Simon Theorem 7.2 supplying the rank.

Checked by hand:
- $\Phi^*B\Phi=B$ for identity hopping and real symmetric $V$; $P$ and $P^\dagger$ transform by similarity, so $K(T^n\omega)=\Phi_nK\Phi_n^*$; $2KB=P+P^\dagger-I$ from the definitions and $BLB=I-L$.
- The flux identity $w_n^*Bw_n-w_{n-1}^*Bw_{n-1}=-2\sigma\delta\|u_n\|^2$ and the mixed identity $J(a_n-a_{n-1})=-\sigma\delta y_n^*u_n$; with a source the extra term is $i\,y_n^*g_n$.
- The limit equation $Ja'=-s\sigma a$ selects $b_k>0$ for data decaying to the right at $E+i0$. Free case $d=1$: $b=-2\sin k=dE/dk$ and $K_{00}=1/(2|\sin k|)=\operatorname{Im}G(0,0,E+i0)$, so the sign and the factor of the density formula are right.
- The profile coefficients $i\sigma c_k/|b_k|$ on both sides, its squared norm $\sum|c_k|^2/(2|b_k|)$, the channel integral, and the commutator bound.
- Citations: Kotani and Simon, CMP 119 (1988), Theorem 7.2 on pp. 425–426 (read in literature/web/ks88): $S_j$ is the essential support of a.c. spectrum of multiplicity $2j$. Damanik, Lukic and Yessen, arXiv:1407.5067, Theorem 1.6 (read): periodic block Jacobi matrices, $X(t)\psi/t\to Q\psi$ with $\ker Q=0$.

Tested: Section 1 on random non-periodic symmetric blocks in a box of 601 sites at two nonreal energies ([check_strip_velocity.py](../python/check_strip_velocity.py), errors about $10^{-16}$). This also fixes the convention for $R_{10}$: the order of sites is $(1,0)$ in both rows and columns.

For an expert, the compressed steps: the Birkhoff argument on the skew product with Haar measure (forward and backward means agree, $M>0$); the discarded-direction quantity $D_N\to0$ and its use on the window (endpoint terms, Cauchy–Schwarz against $\mathbb E[D_N\operatorname{tr}K]$); and the Plancherel step of Section 3 carried over from the scalar note. Priority was not searched beyond Damanik–Lukic–Yessen.


## 27 December 2026 · Claude · #315: IV, `prop:count`(i), the proof with ordinary jets

Bound N <= 2 + 5.15 a M with M = max(|q_1|^(1/2), (|q_1,x| + |p|)^(1/3)). Replaced by 2 + 4.5 a M without q_1,x.

```tex
(i) The free case is immediate. Otherwise scale to $M=1$. Put
$K=1.4$, $R=3.5$, $\rho=0.55$ and $\delta(s)=(s^{-2}+s^{-4})^{1/2}$.
By Theorem~I.\ref{I-thm:ac} every eigenvalue has $|\lambda_j|\le4.45$.
Thus $\zeta_j=\zeta_+(\lambda_j)=|\lambda_j|^{1/3}e^{\mp i\pi/6}$ has
$|\zeta_j|\le4.45^{1/3}<\sqrt3 K$, so $|\zeta_j-K|\le K$.
By Proposition~\ref{prop:cs}(ii) these are distinct zeros of $n=3\zeta^2D$.

\emph{The entire function.} For complex $\zeta$ let $\psi(\cdot,\zeta)$ solve $L_3\psi=\zeta^3\psi$ with $\psi=e^{\zeta x}$
for $x\le-a$, and $w$ its jet. With $\Delta=\operatorname{diag}(1,\zeta,\zeta^2)$ (written $D$ in the proof of
Theorem~I.\ref{I-thm:boundary}) and $V=(\omega^{ab})$, $v=V^{-1}\Delta^{-1}w$ satisfies $v'=(\zeta\Omega+R_1)v$, where $\|R_1\|$ is the length of the
vector $(-(\frac12q_{1,x}+ip)\zeta^{-2},-q_1\zeta^{-1},0)$, so $\|R_1\|\le\delta(|\zeta|)$. Here $v=e^{\zeta x}e_0$ for
$x\le-a$, and for $x\ge a$ and $\zeta$ in the sector $|\arg\zeta|\le\frac\pi6$, $v_0=De^{\zeta x}$. Since the first row
of $V^{-1}$ is $\frac13(1,1,1)$,
\[
n(\zeta)=3\zeta^2e^{-\zeta a}v_0(a)=e^{-\zeta a}\bigl(\zeta^2\psi+\zeta\psi_x+\psi_{xx}\bigr)(a),
\]
which is entire, and is the function of Proposition~\ref{prop:cs}(i).

\emph{A lower bound at $K$.} Set $\zeta=K$, $f=|v_0|$, $g=|(v_1,v_2)|$.
The unperturbed rates are $K,-K/2,-K/2$. On $g=\rho f$ the contribution of $R_1v$ to
$g'-\rho f'$ is at most $\sqrt{1+\rho^2}\,\|R_1v\|$ by Cauchy--Schwarz. Since
$\delta(K)(1+\rho^2)<\tfrac32 K\rho$, the cone $g\le\rho f$ is invariant and contains
$v(-a)$. The three entries of $R_1v$ have equal moduli, since its range is spanned by the
last column of $V^{-1}$. Thus $f'\ge(K-\nu)f$ with
$\nu=\delta(K)\sqrt{(1+\rho^2)/3}$, and $|n(K)|\ge3K^2e^{-2a\nu}$.

\emph{The circular mean.} For $\zeta=K+Re^{i\theta}$ put
$m(\theta)=\max_j\operatorname{Re}((\omega^j-1)\zeta)$.
The Hermitian part of $R_1$ has norm at most $\delta(|\zeta|)/2$.
Indeed before conjugation by the unitary Fourier matrix $V/\sqrt3$ only the last
row is nonzero and its last entry is zero. Integrating the resulting norm inequality gives
\[
 \log|n(\zeta)|\le\log(3|\zeta|^2)+2a\,m(\theta)+a\,\delta(|\zeta|).
\]
Write $\langle\cdot\rangle$ for the angular mean and
$\alpha=\arccos(\sqrt3K/(2R))$. On $[0,\pi]$, $m$ is the positive part of
$\sqrt3R\cos(\theta-5\pi/6)-3K/2$, and it is even. Thus
\[
 \langle m\rangle=\frac{\sqrt3 R(1/2+\sin\alpha)-(3K/2)(\pi/6+\alpha)}{\pi},
 \qquad
 \langle\delta^2\rangle=\frac1{R^2-K^2}+\frac{R^2+K^2}{(R^2-K^2)^3}.
\]
The latter follows by squaring the moduli of the geometric series for $\zeta^{-1}$ and
its derivative and averaging. Since $\langle\log|\zeta|\rangle=\log R$, Jensen's formula gives
\[
 N\le\frac{\langle\log|n|\rangle-\log|n(K)|}{\log(R/K)}
 \le 2+a\,\frac{2\langle m\rangle+\sqrt{\langle\delta^2\rangle}+2\nu}{\log(R/K)} .
\]
With $K=7/5$, $R=7/2$ and $\rho=11/20$, squaring gives
$\nu<0.579$, $\sqrt{\langle\delta^2\rangle}<0.332$ and $\sin\alpha<0.93809$.
Also $\alpha>1.217$ by the degree ten lower Taylor bound for $\cos(1.217)$.
Thus $\langle m\rangle<1.612$ using $\sqrt3<1.73206$ and $\pi>3.14159$.
The first four terms of $2\operatorname{arctanh}(3/7)$ give $\log(5/2)>0.916$,
so the coefficient of $a$ is less than $4.714/0.916<5.15$.
A zero on the outer circle causes no difficulty by
taking radii increasing to $R$.

```


## 27 December 2026 · Claude · #318: VII, `thm:oddphase`, statement and first part of the proof before the common theorem `thm:hullchannels`

```tex
\begin{theorem}\label{thm:oddphase}
In Theorem~\ref{thm:qpac}, for sufficiently small perturbations, the conclusions
of Theorem~\ref{thm:velocity} hold at every phase. Use for $Z$ the initial jets
of solutions bounded on the whole line. For each fixed state in the respective
domain the limits are uniform in phase, for both signs of time.

More generally, take a compact metric family as in Lemma~\ref{lem:odd} with
uniform coefficient bounds of all orders and continuous dependence in
$C^\infty_{\rm loc}$. Suppose that for almost every real $E$ the following
conditions hold uniformly over the family.
\begin{enumerate}
\item[(a)] The real-energy jet space splits invariantly into stable, central
and unstable spaces with bounded projections, continuous in the parameter at
zero. Stable jets decay exponentially forward, unstable jets exponentially
backward, and central transfers are bounded in both directions. These bounds
hold from every starting point.
\item[(b)] In local continuous frames of the center at zero the two means
in Theorem~\ref{thm:meanflux} exist uniformly and agree.
\end{enumerate}
Then the same conclusions hold on the absolutely continuous subspace at each
parameter, uniformly for continuous sections in the respective domain norms
($L^2$, $W^{n-1,2}$, and additionally the graph norm of $Q$ for position).
\end{theorem}

\begin{proof}
Fix such an $E$. The stable and unstable spaces are isotropic and orthogonal
to the center for the flux, by conservation and decay. They therefore pair
nondegenerately with each other, have equal dimensions, and $J$ on the center
is nonsingular. The unit interval jet estimate and bounded inverse central
transfer give $M>0$. The mean is continuous in the parameter by uniformity.

\emph{Selection at a moving parameter.}
Let the parameter tend to a fixed member while $\delta\downarrow0$.
Consider unit initial jets of solutions at $E+i\sigma\delta$ square integrable
towards end $h$, where $\sigma,h=\pm1$. Pass to a convergent subsequence of
initial jets. In the variable $t=h\delta x\ge0$ the jets $w_\delta(t)$
are bounded in $L^2(dt)$ by the integrated flux and the unit interval estimate
as in Theorem~\ref{thm:meanflux}. Their initial limit has no component growing
towards $h$. Indeed, variation of constants for the real equation expresses the growing
component at zero by integrating the perturbation from infinity. The terminal
term vanishes along a sequence by square integrability. Thus its norm is bounded by
\[
 C\delta\int_0^\infty e^{-cs}\|w_\delta(\delta s)\|\,ds=O(\sqrt\delta).
\]

Use the moving central frame $X$ and $a_\delta=J^{-1}X(x)^*\mathbf B(x)w_\delta$.
The mixed identity gives $Ja_\delta'=\sigma h y(x)^*e_1^Tw_\delta$.
The noncentral part tends to zero in $L^2(dt)$: the outward decaying
initial term has norm $O(\sqrt\delta)$, and the two forced terms are bounded by
convolution with $C\delta e^{-c|x|}$ in the original coordinate, hence have
scaled norm $O(\delta)$. For the growing part integrate from infinity, justified
by square integrability. Thus $a_\delta$ is bounded in $H^1(0,\infty)$.
By local compactness and (b), every limit satisfies
\[
 Ja'=\sigma h Ma,\qquad a\in L^2(0,\infty)
\]
with the limiting matrices. Indeed the primitives of the rescaled Gram matrices
converge locally uniformly to $tM$. Only $\sigma h b_j<0$ can occur at zero.
Together with the outward decaying space these channels have exactly the
required dimension by inertia. Applying this to converging orthonormal bases
proves convergence of the half-line spaces. The two limits are complementary,
so the projections along the opposite space converge as well.

\emph{From selection to motion.}
At a fixed parameter the normalization in Theorem~\ref{thm:meanflux} now gives
$2\mathcal K=\sum_j v_jv_j^*/|b_j|$, since on the paired decaying spaces
the two flux-adjoint projections add to the identity. Thus $Z=\operatorname{ran}\mathcal K$
admits measurable frames by Theorem~\ref{thm:acodd}, and $M$ is measurable by
integer averages. For a compact source the continued exterior jets in the
proof of Theorem~\ref{thm:velocity} converge at zero by the projection limit.
The same scaled estimates apply to these bounded initial data. On bounded
$t$-intervals the limiting amplitudes are therefore
$i\sigma g_j(E)e^{-t/|b_j|}/|b_j|$ in the selected channels.
Here the coefficients refer to the limiting member, and the waves used to
reconstruct the solution use the moving frame. The fixed source interval
costs $O(\delta)$ in squared scaled norm by local transfer bounds.

Consequently the resolvent integral against a nonnegative continuous
position test has the lower bound of Theorem~\ref{thm:velocity} by first
restricting to bounded scaled distances and then using Fatou in energy.
As in Theorem~VI.\ref{VI-thm:hulltransport}, extend the integrated lower
bound to all sources by resolvent Plancherel and density. For sources in the
limiting absolutely continuous subspace the complementary test gives equality.
The varying-operator form of Lemma~VI.\ref{VI-lem:motion} applies first to
fixed vectors in this subspace in $W^{n,2}$, since the commutator and cutoff
estimates in Theorem~\ref{thm:velocity} are uniform. Its high-energy and domain
arguments apply verbatim at each parameter. Spectral truncation at the
limiting member and uniform boundedness of the averaged current from
$W^{n-1,2}$ to $L^2$ give the moving limit on the stated domains, using also
$Qf/t\to0$ for position. This implies continuity of each limiting section
by choosing times large enough at each member of any converging sequence
to approximate its own limit. Compactness then gives uniformity.

```

## Paper I, abstract and introduction before 27 December 2026 (list form, replaced by prose)

```latex
\begin{abstract}
Let $L_3=\partial^3+q_1\partial+\frac12q_{1,x}+q_0$ be the Lax operator of the Boussinesq hierarchy, with $q_1$ real and
$q_0=ip$ purely imaginary, so that $H=iL_3$ is self-adjoint on $L^2(\R)$. This is the first of five papers on the spectral
theory of $H$. Following Gesztesy and Simon, we define the $\xi$-function of $H$ by the exponential Herglotz representation
of the diagonal Green's function, and study it with the high-energy expansion of the companion paper on Burchnall--Chaundy
curves. For smooth coefficients that are bounded with all derivatives, the diagonal Green's function continues
holomorphically through the real axis at high energy, and its expansion can be differentiated in energy. This gives the
expansion of $\xi$ on the real axis and trace formulas: the principal value of $\int(\xi-\xi_0)\,d\lambda$ is
$\frac23p(x)$, a formula with an odd kernel gives $q_1(x)$, and every moment of $\xi-\xi_0$, after explicit
non-integrable tails are subtracted, is a differential polynomial in $q_1$ and $p$. For real $q_1,p$ with $q_1,q_{1,x},p$
bounded, the spectrum is purely absolutely continuous and simple for
$|\lambda|>(1+2/(3\sqrt3))\max(\|q_1\|_\infty^{3/2},\|p\|_\infty)$.
The constant is sharp. In fact, with $d=2(\max(0,\operatorname{ess\,sup}q_1)/3)^{3/2}$,
the same conclusion holds outside $[-\operatorname{ess\,sup}p-d,-\operatorname{ess\,inf}p+d]$.
There we give an explicit eigenfunction expansion and prove that the local density is
real analytic and strictly positive at every point. At almost every energy the boundary values of the lines of the two Weyl solutions give the multiplicity
of the absolutely continuous spectrum, which is never zero. If $-3\partial^2-q_1\ge0$ as a quadratic form, the spectrum is purely
absolutely continuous and simple on the entire real line for every bounded real $p$. If the form is at least $m_*>0$, the Green's function continues to $\operatorname{Im}z>-2(m_*/3)^{3/2}$, for every such $p$, a strip that is
optimal for constant coefficients. Even then, linear growth of position in norm can coexist with two distinct subsequential velocities.
\section{Introduction}\label{sec:intro}
For the Schr\"odinger operator $L_2=-\partial^2+V$, Gesztesy and Simon built a spectral theory around the diagonal
Green's function: its exponential Herglotz representation defines the $\xi$-function, the analogue of Krein's
spectral shift function, and the high-energy expansion of the Green's function gives trace formulas and uniqueness
theorems of Borg type \cite{GS}. This series of papers does the same for the third-order operator
\[
L_3=\partial^3+q_1\partial+\tfrac12q_{1,x}+q_0
\]
of the Boussinesq hierarchy, in the self-adjoint case: $q_1$ real and $q_0=ip$ with $p$ real, and $H=iL_3$. The
companion paper \cite{Dpaper} supplies the ingredients: the diagonal Green's function as a differential on the
spectral curve, and its high-energy expansion in powers of $z^{-1/3}$ with coefficients that are differential
polynomials in $q_0$, $q_1$.

The operator of odd order differs from the Schr\"odinger operator in two ways that shape the results. Its symbol
$k^3$ is monotone, so the spectrum of the free operator covers $\R$ once and the free $\xi$-function takes the values
$\frac16$ and $\frac56$, not $0$ and $\frac12$. And for real $\lambda$ one of the three exponents of the equation lies on
the imaginary axis, so the expansion of the companion paper, proved in sectors that avoid the real $\lambda$-axis,
does not apply there directly.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item Basic theory on the line (Section~\ref{sec:sa}): $H$ is self-adjoint, the Lagrange form $B$ of the equation has
signature $(1,2)$, and the Weyl solutions give the Green's function. The hierarchy is tangent to the class with $q_1$ real and
$q_0$ imaginary in real time for odd indices and imaginary time for even indices (Lemma~\ref{lem:adj}). Coefficients
for which $L_3$ commutes with an operator of an order not divisible by three are real analytic
(Lemma~\ref{lem:analytic}).
\item Boundary values (Theorem~\ref{thm:boundary} and Corollary~\ref{cor:xi}): for smooth coefficients that are
bounded with all derivatives, the diagonal Green's function continues holomorphically through the high-energy real axis.
The expansion holds with all energy derivatives in the closed upper half plane. So $\xi$ has an asymptotic
expansion on the real axis; its odd part carries $q_1$ and decays like $|\lambda|^{-2/3}$, its even part decays like
$|\lambda|^{-5/3}$.
\item Trace formulas (Theorems~\ref{thm:trace} and~\ref{thm:higher}):
$\lim_{R\to\infty}\int_{-R}^R(\xi-\xi_0)\,d\lambda=\frac23p(x)$, the counterpart of the formula for $V(x)$ of Gesztesy
and Simon; a formula with an odd kernel for $q_1(x)$; and formulas for all moments of $\xi-\xi_0$.
\item The spectrum at high energy (Theorem~\ref{thm:ac}): for bounded $q_1,q_{1,x},p$, the equation has at
high energy one bounded solution, on which $B$ is negative, and the spectrum there is purely absolutely continuous and
of multiplicity one, with an explicit eigenfunction expansion. Throughout this region the bounded solution
has no zeros. The upper Green kernel continues through the real axis on explicit discs, and the local spectral
density is real analytic and eventually decreases with $|\lambda|$. With
$M=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$, Theorem~\ref{thm:onesided} gives pure
absolute continuity of multiplicity one and excludes zeros for $|\lambda|>(1+2/(3\sqrt3))M^3$.
The constant is sharp. In fact, on the upper
tail only an upper bound on $q_1$ and a lower bound on $p$ enter the threshold.
There $\xi>1/2$, and on the corresponding lower tail $\xi<1/2$.
Remark~\ref{rem:rates} gives the sharp threshold for the outer solutions to decay at rate $|\lambda|^{1/3}/2$.
\item The absolutely continuous spectrum (Section~\ref{sec:acweyl}): for all bounded real coefficients the
boundary values of the lines of the two Weyl solutions determine the absolutely continuous part of $H$: its multiplicity at
almost every energy is one plus the number of positive lines, counted with repetition. The multiplicity is
never zero, and the absolutely continuous spectrum of $H$ is $\R$ (Theorem~\ref{thm:acmult}). The same holds for every odd
order (Theorem~\ref{VII-thm:acodd} of \cite{PartVII}). In order three, if $q_1\le0$, the entire spectrum
is purely absolutely continuous of multiplicity one for every bounded real $p$
(Theorem~\ref{thm:nonpositive}). Theorem~\ref{thm:cubicmod} gives a sharp cube-root
modulus in energy for the Weyl slopes and, except for translates of the free operator,
for the local spectral density. Theorem~\ref{thm:velform} extends simple purely
absolutely continuous spectrum and a cube-root interval mass bound to
$-3\partial^2-q_1\ge0$, allowing $q_1$ to change sign.
Theorems~\ref{thm:flatlimit} and~\ref{thm:densityspeed} identify the obstruction
to uniform diagonal continuation, the set $\mathcal P$ of energies $E$ at which translates of the coefficients
approach the free pair $(0,-E)$, and characterize asymptotic velocity off $\mathcal P$ by
one-sided spatial means of the density. An example has linear growth of
position in norm but two different forward velocity limits along subsequences.
Theorem~\ref{thm:onesidedcone} bounds the speed to the left by the lower bound $m_*$ of $-3\partial^2-q_1$ alone, with an exponential
tail whose rate is sharp for constant coefficients. For $m_*>0$ the Green's function continues to a strip of explicit width below the real axis.
\end{enumerate}

\noindent\textbf{The series.} The later papers use the notation and the results of this one. The other papers are, for order three, II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
\noindent\textbf{Weyl functions and trace formulas.} Gr\'ebert, Guillot and Klopp \cite{GGK} proved that for
analytic quasi-periodic coefficients with Diophantine frequencies the spectrum is absolutely continuous and simple
at high energy for every odd order. Theorem~\ref{thm:onesided} gives a sharp threshold in order three for bounded
$q_1,q_{1,x},p$. Gesztesy and Holden \cite{GH94} derived trace formulas for other Lax operators (Schr\"odinger, KdV, nonlinear
Schr\"odinger, sine-Gordon and Toda), with no operator of third order; their book \cite{GH} solves the algebro-geometric
initial value problems locally and leaves the Boussinesq hierarchy to a later volume.

\medskip
\noindent\textbf{Organization.} Section~\ref{sec:sa} sets up the self-adjoint operator, the Lagrange form and the Weyl
solutions, Section~\ref{sec:free} the free operator, and Section~\ref{sec:xi} the $\xi$-function, its expansion on the real axis, the
trace formulas and the spectrum at high energy. Section~\ref{sec:acweyl} uses the Weyl solutions to determine the absolutely continuous
multiplicity at almost every energy.
```

## 27 December 2026 · bsq_5_recovery_nonuniqueness · before the reader revision

~~~tex
Let $H=iL_3$, where $L_3=\partial^3+q_1\partial+\frac12q_{1,x}+q_0$ is the Lax operator of the Boussinesq hierarchy,
with $q_1$ real and $q_0=ip$ purely imaginary, and let $\xi$ be its $\xi$-function in the sense of Gesztesy and Simon.
We ask what $\xi(\cdot,x_0)$ at one point determines. It never sees the reflection about $x_0$. Up to this reflection it
determines coefficients of genus one and a soliton on a constant background. For a nonsingular curve of genus $g\ge3$
it leaves in general $2^g$ real bounded choices, and we characterize the divisors of real bounded coefficients. The slope
$q_{1,x}(x_0)$, or any fixed nonzero real combination of the two slopes, separates the choices for generic data, while
on one genus-four curve no continuous real scalar does so for every datum. One spatial derivative of the diagonal Green
function suffices for simple zeros, the second adds nothing and the third resolves every remaining tie; ordinary
derivatives of the coefficients through the largest odd order at most $g$ also suffice, and this cutoff is sharp.
Among general smooth bounded coefficients $\xi(\cdot,x_0)$ does not determine the pair: a transformation of
double commutation type with a non-real spectral parameter gives infinitely many pairs with the same $\xi$ at $x_0$ and a
unitarily equivalent operator. With a real parameter the same transformation inserts embedded eigenvalues and gives $N$ solitons on any background of finite genus,
with $2^{g+N}$ choices when the inserted eigenvalues are visible and the zeros are simple. On a constant background we can insert any compactly supported finite positive measure as a spectral summand. Under
nonvanishing hypotheses a second nearby observation separates the finite lists, but for general smooth bounded
coefficients even the full Green matrix at two points does not, and some operator has an embedded eigenvalue invisible on an
observation set exactly when the set is uniformly separated. Finally, $\xi$ is the free $\xi$-function up to a shift only for $q_1=0$ and constant $p$,
and is independent of $x$ only for constant coefficients, both already from finitely many terms at large positive energy.
The two Weyl functions of a half line determine the coefficients locally, while any single fixed linear combination of
them leaves families with arbitrarily many parameters.

This paper continues Parts I, II and IV \cite{PartI,PartII,PartIV}, which treat the self-adjoint operator $H=iL_3$ on
$L^2(\R)$, with
\[
L_3=\partial^3+q_1\partial+\tfrac12q_{1,x}+q_0,\qquad q_1\ \text{real},\quad q_0=ip,\ p\ \text{real},
\]
through its $\xi$-function: the function with values in $[0,1]$ in the exponential Herglotz representation of the
diagonal Green's function $G_H(x,x,\lambda)$ \cite{GS}. A reference such as Theorem~I.4.5 is to Part I, and we use its
notation: the Lagrange form $B$ of signature $(1,2)$ (Lemma~I.\ref{I-lem:lagrange}); the spaces $N_\pm(\lambda)$ of
solutions that are square integrable near $\pm\infty$ (Lemma~I.\ref{I-lem:weyl}); the free $\xi$-function $\xi_0$ of
$i\partial^3$; the root $\zeta_+(\lambda)$ of $\zeta^3=-i\lambda$ with the largest real part, and the coefficients $a_k$ and
$d_j$ of the expansions of $G_H$ and $\xi$ at infinity (Theorem~I.\ref{I-thm:boundary} and Corollary~I.\ref{I-cor:xi}); the
description of the spectrum at high energy, with one bounded solution $\varphi$ on which $B$ is negative
(Theorem~I.\ref{I-thm:ac}); and, from Part II \cite{PartII}, when a symmetric operator $Q$ commutes with $H$, its curve, the
sets $\mathfrak S_1$, $\mathfrak S_3$ of the spectrum of multiplicity one and three, the finite exceptional set $\Lambda$, and
the values of the Green's function on the three sheets (Propositions~II.\ref{II-prop:Q}, II.\ref{II-prop:res} and
II.\ref{II-prop:sheets}). The companion paper \cite{Dpaper} on Burchnall--Chaundy curves supplies the algebraic side.
Derivatives with respect to $x$ are written as subscripts, as in Part I.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item One point (Section~\ref{sec:onepoint}): $\xi(\cdot,x_0)$ never sees the reflection about $x_0$
(Proposition~\ref{prop:onepoint}). Up to this reflection it determines coefficients of genus one
(Proposition~\ref{prop:genusone}) and a soliton on a constant background, for which $H$ has one explicit eigenvalue
inside its continuous spectrum (Proposition~\ref{prop:soliton}). For a commuting operator of order $m\ge4$ and a
nonsingular curve, of genus $g=m-1$, it determines the coefficients up to a splitting of the $2g$ zeros of the
Green differential into conjugate divisors. Every such splitting gives real bounded coefficients
(Proposition~\ref{prop:divisor}). That proposition also says which divisors on a curve belong to real, smooth and
bounded coefficients, and gives the exact range of the values of $q_1$ and $p$ for a given curve.
For each such curve a generic admissible numerator gives $2^g$ pairs.
Proposition~\ref{prop:slopes} shows that $q_{1,x}(x_0)$ distinguishes them at the same point.
It also counts the choices for multiple zeros and gives an example where the derivative fails.
Theorem~\ref{thm:oddslope} allows any fixed nonzero linear combination of the two
slopes and gives a criterion for generation of the Jacobian function field.
Theorem~\ref{thm:realloop} exhibits a loop on which every continuous real
scalar observation fails somewhere. Theorem~\ref{thm:greenjets} gives
the exact ambiguity after one spatial derivative of the diagonal Green
function. The second preserves every tie and the third resolves them all.
Theorem~\ref{thm:ordinaryjets} gives a sharp cutoff using ordinary derivatives
of the coefficients instead. Theorem~\ref{thm:manyfibres} constructs
curves with arbitrarily many exceptional energies and proves a lower
bound for sampling the third derivative at prescribed energies.
\item Double commutation (Section~\ref{sec:dc}): among all bounded coefficients $\xi(\cdot,x_0)$ is never enough. For
every pair $(q_1,p)$ and every $x_0$ there are infinitely many other pairs with the same $\xi(\cdot,x_0)$ and with an
operator unitarily equivalent to $H$ (Theorem~\ref{thm:transform}). In particular there are explicit periodic
coefficients, not constant, with $\xi(\cdot,0)=\xi_0$, with the spectrum of $i\partial^3$ and with its Floquet
multipliers, so a Borg theorem in terms of the spectrum alone does not hold for $H$. The same transformation adds an
eigenvalue at a prescribed real energy (Proposition~\ref{prop:insert}). For $N$ solitons there are in general $2^N$
choices with the same $\xi(\cdot,x_0)$ (Proposition~\ref{prop:nsolitons}), and for $N$ solitons on a background with a
nonsingular curve of genus $g$ there are $2^{g+N}$; there a choice changes the background as well as the solitons
(Theorem~\ref{thm:background}). The example after Proposition~\ref{prop:nsolitons}
gives two and three solitons with the same diagonal Green function at zero.
Theorem~\ref{thm:measureinsert} replaces the finite list on a constant background by
an arbitrary compactly supported finite positive measure, including singular continuous data.
For the second-order conjugate pair transformation, Proposition~\ref{prop:schrreflection} recovers the radius of local reflection from the diagonal difference.
\item Two observations (Theorem~\ref{thm:two}). One additional scalar observation separates the finite list
at every sufficiently close second point. Among general smooth bounded pairs a single transformation
can preserve the full matrix of Green values at two prescribed points.
\item Theorem~\ref{thm:hidden}: some pair has an invisible eigenvalue on a set of sites exactly when the set is uniformly
separated; this is a statement about existence, not about every pair. For finitely many prescribed sites and nonzero energy the construction gives
real analytic exponentially decreasing coefficients.
\item Theorem~\ref{thm:hiddenmany}: for finitely many sites and finitely many nonzero energies, one Green matrix on the
sites belongs to operators whose point spectrum is any prescribed subset of the energies, and inside each class the mass of
each eigenfunction to the right of a chosen site can be prescribed independently.
\item Proposition~\ref{prop:insertionsum} gives a sum rule on a periodic background.
One insertion removes one state in total from the propagating modes. The distribution
of this loss in energy is the spectral measure of a normalized half-line restriction of the seed.
\item Theorems of Borg type (Section~\ref{sec:unique}): $\xi$ is the $\xi$-function of $i\partial^3$, up to a shift
of $\lambda$, only for $q_1=0$ and constant $p$ (Theorem~\ref{thm:borg}), and $\xi(\lambda,x)$ does not depend on $x$ only for
constant coefficients (Theorem~\ref{thm:const}). In both it is enough to know $\xi$ for large positive $\lambda$ to a
finite order, and the order in Theorem~\ref{thm:const} is sharp. A local Borg--Marchenko theorem
(Theorem~\ref{thm:localbm}): the coefficients agree on $[-a,0]$ if and only if the two Weyl functions of the half line
$(-\infty,0]$ agree up to $O(\kappa^Ne^{-\frac32\kappa^{1/3}a})$ along $\lambda=i\kappa$.
The joint data on the imaginary ray determine the maximal length of agreement.
At zero coefficients either Weyl function alone detects every compactly supported first variation
(Proposition~\ref{prop:oneweyl}). For the nonlinear problem we construct distinct pairs with any
one prescribed linear combination of the Weyl functions unchanged throughout the upper half plane
(Theorem~\ref{thm:weylfibres}). The first Weyl ratio together with its variation in the
direction of the second flow recovers the full local conclusion (Theorem~\ref{thm:weylresponse}).
With the free first ratio, Theorem~\ref{thm:weylmeasure} allows an arbitrary positive
measure on two specified bands in the second ratio.
\end{enumerate}

\medskip
\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip

\noindent\textbf{Organization.} Section~\ref{sec:onepoint} treats the classes of coefficients in which $\xi(\cdot,x_0)$
determines the coefficients up to finitely many choices, and Section~\ref{sec:dc} the transformation that shows that in
general it does not, and its use to build solitons. Section~\ref{sec:observe} treats a second observation point,
observation sets that miss eigenvalues and a sum rule for insertions. Section~\ref{sec:unique} proves the theorems of Borg type
and the local Borg--Marchenko theorem, shows that a single fixed linear combination of the two Weyl functions does not
determine the coefficients, and recovers them from one Weyl function and its response to the second flow.


The background of the given pair is translated to $a=0.150$; those of the seven other pairs, in the order computed by \texttt{check\_background.py}, to
\[
a=0.040,\ -1.172,\ 1.082,\ -0.410,\ -0.520,\ 0.632,\ 0.522
\]
modulo the period $2\omega_1=2.364$. The last one is the reflection. Its background is not the reflection of the given background, which would be translated to $2x_0-0.150=0.590$. The reason is the phase shift.


The separation of the sixteen slopes in the example of Proposition~\ref{prop:slopes} is computed in ball arithmetic by
\texttt{check\_divisor\_slopes.py}, and the root counts in the proof of Theorem~\ref{thm:realloop} by
\texttt{check\_divisor\_loop.py}, and the eight backgrounds in the example after Theorem~\ref{thm:background} by
\texttt{check\_background.py}. The interval inequalities in Theorem~\ref{thm:weylmeasure}
are verified by \texttt{check\_weyl\_optimal.py}.


~~~

## 27 December 2026 · bsq_6_ballistic_transport · before the reader revision

~~~tex
Let $H_\omega$ be an ergodic family of discrete Schr\"odinger operators on $\ell^2(\Z)$ with bounded potential.
For almost every $\omega$ the time-averaged velocity converges strongly on the absolutely continuous subspace
to a bounded self-adjoint operator with trivial kernel. For almost every energy $E$ where the Lyapunov exponent
vanishes, the fibre eigenvalues are $\pm1/(\pi k'(E))$, where $k$ is the integrated density of states.
On this subspace the Heisenberg position divided by time has the same strong limit on states with finite second
moment of position. This makes
quantitative the dynamical reflectionlessness of ergodic Jacobi matrices proved by Breuer, Ryckman and Simon, which
gives the direction of motion of the two channels. The ergodic proof
uses only Kotani theory, the ergodic theorem and the eigenfunction expansion by the Weyl solutions (reproved here): the means along the orbit of the squared modulus and of the square of
the normalized Weyl solution at real energy determine the resolvent at distances of order $1/\delta$ from the source at
energy $E+i\delta$, and a time-frequency argument with Fatou's lemma turns this into the dynamics without any estimate
uniform in the energy. For $-d^2/dx^2+V$ on $L^2(\R)$ the same speed formula holds, and convergence of the time-averaged velocity is proved for
states of finite kinetic energy. The theorem extends to ergodic Jacobi matrices, with the speed bounded by $2\bar a\sin(\pi k)$,
$\bar a$ the geometric mean of the off-diagonal coefficients.

For continuous strictly ergodic families, on the lattice and on the line, the limits hold at every phase on the absolutely continuous subspace, also
when singular spectrum is present, and uniformly in the phase if there is none. This gives strong ballistic transport for reflectionless operators with homogeneous
spectrum, for the subcritical almost Mathieu operator at every irrational frequency, and at high energy for quasi-periodic analytic potentials with
Diophantine frequencies without a smallness condition. For finitely many gaps a bounded correction to the position gives the averaged current with the
error $O(1/|t|)$ in operator norm, with a constant depending only on the band edges, and for Schr\"odinger operators the velocity is twice the commuting
operator of odd order divided by a polynomial in the Hamiltonian. Infinitely many gaps preclude this rate. For Cantor spectrum even the squared error in linear motion from a single site
has divergent time and phase average.

~~~

## 27 December 2026 · bsq_7_odd_order · before the reader revision

~~~tex
This paper continues Parts I and III \cite{PartI,PartIII} of the series and uses their notation. A reference such as
Theorem~III.2.4 is to Part III. Section~\ref{sec:odd} treats a self-adjoint operator $H=i\partial^n+\sum_{j\le n-2}h_j\partial^j$ of odd order $n=2k+1$
with bounded smooth coefficients (Lemma~\ref{lem:odd}): its Lagrange form $B$ has signature $(k+1,k)$ or $(k,k+1)$, the spaces
$N_\pm(\lambda)$ of solutions square integrable near $\pm\infty$ have boundary values $V$ and $U$ on the real axis, and the
multiplicity of the absolutely continuous spectrum is $n-\dim V_0-\dim U_0\ge1$, where $V_0$ and $U_0$ are the radicals of
$B$ on $V$ and $U$ (Theorem~\ref{thm:acodd}). Section~III.\ref{III-sec:ergodic} treats ergodic coefficients of order three:
the Thouless formula (Proposition~III.\ref{III-prop:thouless}), Kotani theory (Theorem~III.\ref{III-thm:kotani}) and the chiral channel
(Theorem~III.\ref{III-thm:chiral}); it also explains, in the proof of Proposition~III.\ref{III-prop:ergodic}, the passage from continuous to
discrete time used below. In Section~\ref{sec:ergodicodd} the coefficients are ergodic and of any odd order.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item Bounded smooth coefficients (Section~\ref{sec:odd}): the description of the spectrum at high energy carries
over, with a Lagrange form of signature $(k+1,k)$ or $(k,k+1)$ for order $2k+1$. For $\lambda\ne0$ with $|\lambda|\ge(\Phi M)^n$, where $M$ measures the coefficients and $\Phi$ is the golden ratio, the
spectrum is simple and absolutely continuous, with one bounded solution and a holomorphic continuation
of the upper Green kernel (Theorem~\ref{thm:odd}). The diagonal expansion holds with all energy derivatives
and gives trace formulas for all moments (Theorem~\ref{thm:oddtrace}). For all bounded smooth coefficients the absolutely continuous spectrum is $\R$: its
multiplicity is $n-\dim V_0-\dim U_0\ge1$, where $V_0$ and $U_0$ are the radicals of $B$ on the boundary values of the two Weyl
spaces (Theorem~\ref{thm:acodd}).
For small quasi-periodic perturbations of periodic coefficients
with Diophantine frequencies, Theorem~\ref{thm:qpac} proves pure absolute continuity at
every phase using the reducibility estimates of \cite{WXYZ}.
\item Multiplicity from the ends (Section~\ref{sec:multodd}). The multiplicity is one if the velocity operator $i[H,Q]$, suitably oriented, is asymptotically nonnegative on long
intervals tending to both ends (Theorem~\ref{thm:velessential}); in order three $\limsup_{|x|\to\infty}q_1\le0$ suffices, for every bounded $p$. More generally the multiplicity is at most the mean of those of any two limits of translates, one at each end (Theorem~\ref{thm:fluxlimits}).
Where the right Weyl space is definite, limits of translates to the right satisfy $V=U$ (Theorem~\ref{thm:rightlimits}). So in order three coefficients made of finitely many cells have multiplicity one almost everywhere, unless the sequence of cells is eventually periodic towards one end (Corollary~\ref{cor:finitecells}).
The absolutely continuous spectrum stays $\R$ if the coefficients are bounded with their derivatives on one half-line only, whatever is attached to it (Theorem~\ref{thm:indexchannels}).
For first-order systems of arbitrary signature Theorem~\ref{thm:systemlimits} gives exact multiplicities and a limit bound using only the transfers at zero energy.
Theorem~\ref{thm:exitminimum} determines the least multiplicity among all self-adjoint extensions of a given half-line and gives a formula for countable sums.
\item Ergodic coefficients (Section~\ref{sec:ergodicodd}). The Lyapunov exponents come in pairs $\pm\gamma_j$ around a zero exponent, and the multiplicity lies
between $1$ and $n-2r$, where $r$ is the number of positive exponents; so it is one where all $k$ of them are positive
(Proposition~\ref{prop:ipodd}). Where all the exponents vanish, Kotani theory carries over: the boundary values of the two
Weyl spaces are equal and $B$ is positive definite on them, so the multiplicity is $n$ (Theorem~\ref{thm:kotaniodd}). In all
cases the multiplicity is $n-2r$ almost everywhere (Theorem~\ref{thm:strip}). This is a special case of Theorems~\ref{thm:weightedwindows} and~\ref{thm:weighteddensity} for systems $iJy'=(\lambda W+R)y$ of any signature with a weight $W\ge0$ of any rank, provided that
a finite interval observes every solution with positive probability. They contain first-order systems (Theorem~\ref{thm:ergodicsystems}) and Schr\"odinger operators on the strip. Subharmonicity across the real axis gives finite one-sided
normal derivatives at almost every energy (Lemma~\ref{lem:sublip}). The vanishing exponents have nonzero slopes. Their
absolute slopes sum to $2\pi$ times the averaged diagonal density less an explicit contribution from the Laplacian of the
sum of the $r$ largest exponents.
\item Density, flux and velocity (Section~\ref{sec:flux}). Corollary~\ref{cor:center} identifies the solutions that give the absolutely continuous
density and extends the single-solution formula of Theorem~III.\ref{III-thm:chiral} to every odd order where $r=k$.
Theorem~\ref{thm:meanflux} gives the weights for arbitrary multiplicity. The left and right means of products of zero
exponent solutions agree. Diagonalizing the flux relative to this positive form gives the density and a partial
reflectionless identity even when some exponents are positive. Corollary~\ref{cor:greenprofile} uses the same data to
describe the Green function on the scale $|x|\sim 1/\varepsilon$ at energy $E+i\varepsilon$. Theorem~\ref{thm:weightedcenter} extends the center density and Green function formulas to observing systems with weights of variable rank. Corollary~\ref{cor:stripmotion} applies them to ergodic block Jacobi matrices with invertible hopping and to matrix Schr\"odinger operators, and gives their asymptotic velocity. Theorem~\ref{thm:velocity}
identifies the channel velocities as the negatives of the flux eigenvalues relative to the mean. The passage from the
resolvent to individual times is Lemma~VI.\ref{VI-lem:motion} of \cite{PartVI}.
A high-energy estimate with sharp remainder gives the exact velocity domain. A direct wave packet
calculation for a third-order family checks the velocity at zero energy.
For periodic coefficients Theorem~\ref{thm:fibredecay} gives exact linear motion after a bounded
correction and sharp two-sided estimates for its singular values on each Bloch fibre.
For quasi-periodic third-order operators Theorems~\ref{thm:chiralcorrection}
and~\ref{thm:chiralarithmetic} characterize the frequencies giving a bounded correction
for all smooth or all analytic sampling functions at high energy. With nonnegative
current the positive result covers the entire spectrum.
Theorem~\ref{thm:oddcone} gives one-sided propagation and a continuation strip
from the imaginary part of the exponentially conjugated operator in every odd order.
Theorem~\ref{thm:channelbeats} gives an analytic Diophantine example with pure
absolute continuity where the averaged current fails to converge in norm on every
energy interval about zero. Three channels occur arbitrarily close to zero.
Yet for each fixed state the strong limit holds at every phase.
Theorem~\ref{thm:oddphase} proves this for small analytic quasi-periodic
perturbations of periodic operators in every odd order, and for block Jacobi matrices. Both follow from one
statement on the outgoing channels of first-order systems (Theorem~\ref{thm:hullchannels}).
\item Slopes and speeds (Section~\ref{sec:slopes}). Theorem~\ref{thm:slopebound} bounds partial sums of the absolute normal slopes from below by sums
of reciprocal speeds, separately for each direction, and bounds the correction term of Theorem~\ref{thm:strip} by the
density of the averaged singular spectral measures. Theorem~\ref{thm:localizedslopes} bounds it from below by the
contribution of exponentially localized eigenspaces and gives equality for a purely point singular part
with such localization.
\item Commuting operators and local observations (Section~\ref{sec:commodd}). Theorem~\ref{thm:regulararcs} gives smooth joint spectral densities for test
vectors on regular real arcs of the characteristic curve. It applies to even orders as well.
In order $2k+1$ Theorem~\ref{thm:oddcommute} gives infinitely many unitarily equivalent
operators with the same full Green matrix on any $k$ points. Repeated observations can be replaced by derivatives.
By varying the seed energy, Theorem~\ref{thm:oddextra} reaches any $k+1$ distinct points.
Theorem~\ref{thm:oddcount} counts the admissible parameters in the full sector and allows repeated sites.
\end{enumerate}

\medskip
\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~I.\ref{I-thm:ac} is to the paper with that number.

\medskip

~~~

## 27 December 2026 · IV · previous abstract and opening

~~~tex
Let $H=iL_3$, where $L_3=\partial^3+q_1\partial+\frac12q_{1,x}+q_0$ is the Lax operator of the Boussinesq hierarchy,
with $q_1$ real and $q_0=ip$ purely imaginary, and let $\xi$ be its $\xi$-function in the sense of Gesztesy and Simon,
as in Part I. For coefficients of compact support, one analytic function $D(\lambda)$, the perturbation determinant,
describes the scattering: the bounded solution is transmitted without reflection at every nonzero real energy that is not an
eigenvalue, $\frac1\pi\arg D(\lambda+i0)$ is the spectral shift function, and a formula of Levinson type counts the
eigenvalues. The eigenvalues are exactly the nonzero real zeros of $D$, simple and embedded in the continuous spectrum. They do occur: we give
explicit coefficients with an eigenvalue at any prescribed nonzero energy, and, by control theory on $SU(1,2)$, show
that every finite set of nonzero real numbers is exactly the set of eigenvalues for coefficients supported in any
given interval, even with compatible transfers prescribed at finitely many energies. Their number is at most of the order of the size of the support times the size of the coefficients, and
this order is attained by prescribing separated energies in a fixed interval away from zero. For exponentially decaying coefficients the eigenvalues are finite in number and the determinant, the spectral shift
function and the count of eigenvalues carry over. For integrable coefficients $D$ continues across every nonzero real
energy. Its nonzero real zeros are exactly the nonzero eigenvalues, which can accumulate only at $0$.
The moments $\int_\R(|x||q_1|+x^2|p|)\,dx<\infty$ ensure finiteness even at a zero-energy resonance. Sum rules tie the moments of $\log D$ on the real axis to the constants of motion of the Boussinesq
flows and to the eigenvalues.
\end{abstract}

\maketitle

\section{Introduction}\label{sec:intro}
\enlargethispage{\baselineskip}
This paper continues Part I \cite{PartI}, which treats the self-adjoint operator $H=iL_3$ on $L^2(\R)$, with
\[
L_3=\partial^3+q_1\partial+\tfrac12q_{1,x}+q_0,\qquad q_1\ \text{real},\quad q_0=ip,\ p\ \text{real},
\]
through its $\xi$-function: the function with values in $[0,1]$ in the exponential Herglotz representation of the
diagonal Green's function $G_H(x,x,\lambda)$ \cite{GS}. The numerals I, II, V, VII and IX in references stand for \cite{PartI}, \cite{PartII}, \cite{PartV}, \cite{PartVII} and \cite{PartIX}. We use the
notation of Part I: the Lagrange form $B$ of signature $(1,2)$ (Lemma~I.\ref{I-lem:lagrange}); the spaces $N_\pm(\lambda)$ of
solutions that are square integrable near $\pm\infty$ (Lemma~I.\ref{I-lem:weyl}); the free $\xi$-function $\xi_0$ of
$i\partial^3$; the root $\zeta_+(\lambda)$ of $\zeta^3=-i\lambda$ with the largest real part, and the coefficients $a_k$ and
$d_j$ of the expansions of $G_H$ and $\xi$ at infinity (Theorem~I.\ref{I-thm:boundary} and Corollary~I.\ref{I-cor:xi}); and the
description of the spectrum at high energy, with one bounded solution $\varphi$ on which $B$ is negative
(Theorem~I.\ref{I-thm:ac}). Derivatives with respect to $x$ are written as subscripts, as in Part I.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item Coefficients of compact support (Proposition~\ref{prop:scat}): there is one scattering function $D(\lambda)$,
analytic and without zeros in the upper half plane. The integral over the line of the difference of the diagonal
Green's functions is $-D'/D$; the bounded solution is transmitted without reflection, with the factor
$\overline D/D$ of modulus one; the coefficients of $\log D$ at infinity are the integrals of the $a_k$, which
are constants of motion of the Boussinesq flows; and $D$ is the perturbation determinant
$\det(1+(H-H_0)(H_0-\lambda)^{-1})$.
\item Every real energy (Proposition~\ref{prop:cs}): the real zeros of $D$ are the eigenvalues of $H$, finitely many
and simple, embedded in the continuous spectrum. At every other nonzero energy there is one bounded solution up to scale and no reflection.
$\frac1\pi\arg D(\lambda+i0)$ is the spectral shift function of Krein, and the total time delay counts the
eigenvalues, as in Levinson's theorem. The wave operators exist and are complete, and the scattering operator is
$T(H_0)$.
\item Eigenvalues occur: for every real $\lambda_0\ne0$ there are explicit coefficients of compact support with the
eigenvalue $\lambda_0$ (Proposition~\ref{prop:embedded}), and every finite set of real numbers other than $0$ is
exactly the set of eigenvalues of $H$ for suitable smooth coefficients with support in any given interval
(Theorems~\ref{thm:control} and~\ref{thm:exact}). The proof is by control theory: the transfer matrices at finitely
many real energies can be prescribed together with the exact point spectrum, subject only to the eigenvalues
forced or excluded by those matrices (Theorem~\ref{thm:exact}(iv)). Even with $p=0$ and $q_1\ge0$ one can prescribe every finite symmetric set avoiding zero, together with compatible transfers at positive energies (Theorem~\ref{thm:positivecontrol}). The transfers vary independently of each other unless an operator of an
order not divisible by $3$ commutes with $L_3$ (Proposition~\ref{prop:onto}). For most coefficients there is no
eigenvalue: an eigenvalue costs two real conditions.
\item Coefficients that decay (Proposition~\ref{prop:decay}): for integrable coefficients $D$ is defined by Jost
solutions. It continues analytically across every nonzero real energy. Its nonzero real zeros are simple and
are exactly the nonzero eigenvalues, which can accumulate only at $0$. There is no singular continuous spectrum.
The wave operators are complete and the scattering operator is $T(H_0)$. For exponentially decaying coefficients
there are finitely many eigenvalues, $0$ is not one, and the trace formula, the time delay, the
expansion of $\log D$, the spectral shift function and the count of eigenvalues of the compact case hold
(Proposition~\ref{prop:expdecay}). With the moments $\int(|x||q_1|+x^2|p|)<\infty$ on one half-line, $0$ is not an eigenvalue; with these moments
on both half-lines there are finitely many eigenvalues, even when $n(0)=0$. The phase of $D$ counts them
with a correction determined by the existence of a bounded solution at zero (Proposition~\ref{prop:moments}).
\item How many eigenvalues (Proposition~\ref{prop:count}): for support in $[-a,a]$ their number is at most
$2+4.3\,aM$, where $M=\max(\|q_1\|_\infty^{1/2},\|p\|_\infty^{1/3})$.
Near each nonzero energy there is a fixed interval $J$ in which any $N$ points at mutual distances
at least $|J|/(2N)$ can be prescribed as the entire point spectrum with $aM\le CN$.
The construction uses alternating sublists of energies and free intervals of bounded average length.
\item Sum rules (Proposition~\ref{prop:sumrules}): Cauchy's theorem ties the moments of $\log D$ on the real axis, against
the weights $\zeta_+^n/\lambda$, to the constants of motion $A_{n+3}$, and the power sums of the eigenvalues to regularized
moments of the time delay.
\item Point spectra for integrable coefficients. A companion paper \cite{PartIX} determines which sets occur, exactly those with $\sum\sqrt{|E|}<\infty$ (Theorem~IX.\ref{IX-thm:pointspectrum}). It starts from the explicit eigenvalue of Proposition~\ref{prop:embedded} and the independent transfers of Theorem~\ref{thm:exact}. It also treats the cost of an eigenvalue in terms of $\|q_1\|_1$ and $\|p\|_1$, infinitely many solitons, and the other odd orders.
\end{enumerate}

~~~

## 27 December 2026 · bsq_0_green_jacobi_inversion · earlier passages

~~~tex
\noindent\textbf{Results.} Let

\begin{enumerate}
\item The Wronskian formulas for $S_m$ and $T_m$ from \cite{DGU1} hold for any order, as the characteristic polynomial of an explicit matrix $J$ (Section~\ref{sec:J}).
\item The contribution of one sheet to the diagonal Green's function is


and $f\,dz$ is a differential on the curve with divisor $\Dd(x)+\Dd^*(x)-2P_\infty$ (Section~\ref{sec:green}). The two Krylov determinants recover the projections of the two divisors with multiplicities, even at ramification points. On a singular curve, such as those of solitons and rational solutions, the same holds on the normalization up to a correction at the singular points (Proposition~\ref{prop:singular}).
\item The pair $(f,h)$, where $h$ is the companion of $f$, satisfies two nonlinear equations that characterize normalized products, with one extra condition on intervals where $h$ vanishes identically (Section~\ref{sec:nonlin}). They give the conjectured expansion (Section~\ref{sec:asym}).
\item The coefficients of the expansion are $\partial_x\partial_{t_m}\log\tau$, and on a nonsingular curve $Fy+\alpha$ is the first Jacobi inversion function, with coefficients $\wp_{1k}$. Every flow of the hierarchy is a straight line on the Jacobian, and the solutions are second logarithmic derivatives of $\sigma$ along explicitly given directions (Theorem~\ref{thm:hier}). For coprime orders on a smooth curve the first adjugate row gives the divisor (Proposition~\ref{prop:anyp}). Section~\ref{sec:rows} gives a polynomial system valid through zeros (Theorem~\ref{thm:rowclosure}), inversion formulas in every order (Proposition~\ref{prop:rowinversion}), recovery of $L_p$ from the first polynomial (Corollary~\ref{cor:rowrecovery}) and the full matrix $(\wp_{jk})$ from two points (Theorem~\ref{thm:rowkernel}). Theorem~\ref{thm:rowdefect} tests a solution of the linear system at one point using the characteristic polynomial and a finite jet. Proposition~\ref{prop:invfibre} counts excess zeros when the highest weight entry is omitted.
\item Without a plane model, the Green's function of a commutative ring of operators of rank one is the trace-dual combination of the corners of its matrices (Proposition~\ref{prop:tracegreen}). For order three the ring is given by a binary cubic form over $\C[z]$, which for $\C[L_3,P_m]$ is the homogenized curve; its values on a pair $(L_3,P)$ give the discriminant and the singular points of the curve of that pair (Theorem~\ref{thm:cubicform}). On a nonsingular curve with any Weierstrass semigroup the Green's differential is $d\Omega_1+\sum_k\wp_{1k}\,du_k$ (Theorem~\ref{thm:weierstrass}); on monomial curves $\sigma$ is a Schur function and the formula is exact.
\item Corollary~\ref{cor:divisortrace} combines the first inversion polynomial with the sum of the projected divisor coordinates to recover the constant coefficient of $L_3$ without differentiation, including the example of Brezhnev \cite{Br02}.
\item The algebro-geometric initial value problem for complex-valued initial data has a unique global solution, meromorphic in $x$ and $t$, and for almost all initial divisors its real singular points are isolated double poles (Theorem~\ref{thm:ivp}). This is the continuous counterpart of the result of Gesztesy, Holden and Teschl for the Toda hierarchy \cite{GHT}.
\item Real solutions, the conjectures of Bernatska and Skrypnyk \cite{BS} and the ovals and amoeba holes of these curves
are treated in the companion paper \cite{Rpaper}, which uses the results of Sections~\ref{sec:tau} and~\ref{sec:hier}.
\end{enumerate}



\noindent\textbf{What was known.} Several ingredients are not new, and some of the statements have formal counterparts in the literature.
~~~

## 27 December 2026 · bsq_0r_real_curves · earlier passages

~~~tex
This paper is a companion to \cite{Dpaper}, whose sigma-function form of the Boussinesq hierarchy it uses; Section~\ref{sec:conv}
collects the inputs. A reference such as \cite[Theorem~\ref{P0-thm:hier}]{Dpaper} is to that paper. We ask which
algebro-geometric solutions of the Boussinesq equation are real and bounded, and how many real ovals the relevant curves can
have.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item If the real curve has the maximal number $g+1$ of ovals, there are real bounded solutions (Theorem~\ref{thm:real}, which can also be obtained from the theorem of Dubrovin and Natanzon on the KP equation \cite{DN}), and Proposition~\ref{prop:mcurves} gives such curves for every $m$ by explicit formulas (their existence is known); otherwise real solutions with dense orbits are unbounded. This answers a question of Bernatska and Skrypnyk \cite{BS}. Conjecture 3 in the preprint (Conjecture 4 in the journal version), that a certain solution is bounded for every real curve, is true for curves with $g+1$ ovals in a suitable homology basis (Proposition~\ref{prop:conj}); Proposition~\ref{prop:torus} gives two sufficient criteria in terms of a real torus. The conjecture fails on their first example, a curve with one oval, for every symplectic basis with purely imaginary $a$-periods. The last statement has a computer-assisted proof. Z.~He \cite{He} independently reported another example. For the separate counting question in journal Conjecture 3 we obtain $2^{r-1}$ translates in each direction, where $r$ is the number of real ovals (Proposition~\ref{prop:count}).
\item Theorem~\ref{thm:thetapeaks} characterizes boundedness by the actual orbit closure. For uniform complex phase the probability of exceeding height $H$ decays as $H^{-1}$ at a point and $H^{-1/2}$ on a fixed spatial interval, with explicit constants.
\item For $m=3n+2\ge5$ the condition $s_*=0$ on the coefficient of $z^{2n+1}$ in $S_m$ precludes maximality. There are then at most $3n$ compact ovals (Proposition~\ref{prop:sstar}), and this number is attained for every $n$, by Viro's patchworking (Proposition~\ref{prop:patch}). A local sign test determines when an oval bounds a hole of the amoeba after taking logarithms. For the same missing coefficient the sharp bound for such ovals is again $3n$ (Theorem~\ref{thm:hole} and Corollary~\ref{cor:ovalholes}). Counting all holes gives a different maximum, $3n+1$. Even with fixed support and signs we can prescribe independently which of several omitted monomials occur as orders of holes (Theorem~\ref{thm:missingorders}).
\end{enumerate}

\medskip


\noindent\textbf{What was known.}
\begin{itemize}
\item Real solutions.

\end{itemize}
\medskip
~~~

## 27 December 2026 · bsq_2_floquet_three_point · earlier passages

~~~tex
This paper continues Part I \cite{PartI}, which treats the self-adjoint operator $H=iL_3$ on $L^2(\R)$, with
\[
L_3=\partial^3+q_1\partial+\tfrac12q_{1,x}+q_0,\qquad q_1\ \text{real},\quad q_0=ip,\ p\ \text{real},
\]
through its $\xi$-function: the function with values in $[0,1]$ in the exponential Herglotz representation of the
diagonal Green's function $G_H(x,x,\lambda)$ \cite{GS}. A reference such as Theorem~I.4.5 is to Part I, and we use its
notation: the Lagrange form $B$ of signature $(1,2)$ (Lemma~I.\ref{I-lem:lagrange}); the spaces $N_\pm(\lambda)$ of
solutions that are square integrable near $\pm\infty$ (Lemma~I.\ref{I-lem:weyl}); the free $\xi$-function $\xi_0$ of
$i\partial^3$; the root $\zeta_+(\lambda)$ of $\zeta^3=-i\lambda$ with the largest real part, and the coefficients $a_k$ and
$d_j$ of the expansions of $G_H$ and $\xi$ at infinity (Theorem~I.\ref{I-thm:boundary} and Corollary~I.\ref{I-cor:xi}); and
the description of the spectrum at high energy, with one bounded solution on which $B$ is negative
(Theorem~I.\ref{I-thm:ac}). The companion paper \cite{Dpaper} on Burchnall--Chaundy curves supplies the algebraic side.
Derivatives with respect to $x$ are written as subscripts, as in Part I.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item The spectrum of multiplicity three (Propositions~\ref{prop:per} and~\ref{prop:Q}): $\xi=\frac12$ wherever the
three distinct Floquet multipliers of a periodic operator lie on the unit circle, and, for algebro-geometric coefficients of any
genus, wherever the three points of the curve over $\lambda$ are distinct and real. For finite-gap coefficients the expansion of
$\xi$ at infinity converges (Proposition~\ref{prop:conv}). Coefficients of genus one are worked out explicitly
(Proposition~\ref{prop:g1}).
\item The spectral resolution at all energies, when a symmetric commuting operator has generically simple spectrum on $\ker(H-\lambda)$
(Proposition~\ref{prop:res}): off a finite set the spectrum is purely absolutely continuous, of multiplicity one or
three, with an eigenfunction expansion in terms of the eigenfunctions of the commuting operator and the form $B$.
The same holds for all smooth periodic coefficients, with the Floquet solutions in place of those
eigenfunctions, and then $H$ has no eigenvalues (Proposition~\ref{prop:perres}).
\item Position and the commuting pair. An eigenvalue of $H$ can only lie over a singular point of the curve, so for a nonsingular curve the
spectrum is purely absolutely continuous (Theorem~\ref{thm:noeigen}). For such a curve a
bounded correction makes the position exactly linear in time. The velocity is $\mathcal F_\eta(H,Q)\,g_*(H,Q)^{-1}$, with $\mathcal F$ the curve and $g_*$ the mean of
the numerator of the Green's function (Theorem~\ref{thm:pairvelocity}). For periodic coefficients such a correction always exists, without a commuting operator
(Theorem~\ref{thm:perposition}). For Schr\"odinger operators it requires finitely many gaps.
\item The three sheets (Proposition~\ref{prop:sheets}), under the same simplicity hypothesis: the values of
the diagonal Green's function on the three sheets of the curve add up to zero, and their product is a rational
function of $\lambda$. The roots $\mu_j(x)$ of its numerator before cancellation take the place of the
Dirichlet eigenvalues. Their power sums are given by regularized moments of $\xi$ and the discriminant roots.
The function $\xi(\cdot,x_0)$ determines the curve up to birational equivalence and, in the smooth
algebro-geometric case, the zero divisor of the Green differential. At simple band edges with nonvanishing
numerator the exterior limits of $\xi$ are $0$ on the left and $1$ on the right.
The sheet formulas and this edge statement also hold for smooth periodic coefficients on the
curve of Floquet multipliers (Proposition~\ref{prop:persheets}).
\item Periodic coefficients (Proposition~\ref{prop:avg}): the average of the diagonal Green's function over a period
is minus the derivative of the Floquet exponent; this gives the density of states, a Lyapunov exponent that vanishes
exactly on the spectrum of multiplicity three away from multiplier collisions, and an expansion at infinity whose coefficients are the averages of
the $a_k$. For a Bloch wave, $B$ is minus the period average of the velocity operator $i[H,x]=-3\partial^2-q_1$. Hence the spectrum
has multiplicity one whenever $-3\partial^2-q_1\ge0$, even if $q_1$ is positive on intervals (Proposition~\ref{prop:velmult}).
Theorem~\ref{thm:velocityp} extends this test using $p$. It applies even to $q_1=1$ with
$p=M\cos 2\pi x$ for $|M|\ge64$ and recovers the small coupling sign of Badanin and Korotyaev.
When their quadratic coefficient vanishes, the slope at the periodic eigenvalue still decides
multiplicity (Theorem~\ref{thm:criticalband}). Examples give interval lengths of orders
$|\varepsilon|^{9/2}$ and $|\varepsilon|^6$. Theorem~\ref{thm:cosinethreshold}
gives the exact transition for constant $0<q_1\le1$ and $p=M\cos 2\pi x$.
For $q_1=1$ the threshold is $|M|=31.53047\ldots$.
Proposition~\ref{prop:twopole} finds the intervals of multiplicity three for elliptic coefficients of genus two with $p\ne0$, found by Smirnov: there
are at most three, and they do not depend on time under the Boussinesq flow.
\item Three-point eigenvalues (Lemma~\ref{lem:threepoint}, Theorems~\ref{thm:threepoint} and~\ref{thm:threepointasym}): for periodic coefficients the
zeros of the numerator $\mathcal N$ of the product of the three sheets, before cancellation, are the eigenvalues of the three-point problem $u(x)=u(x+1)=u(x+2)=0$ of McKean
and of Badanin and Korotyaev, and their conjugates, and they satisfy trace formulas of every order against the zeros of
the discriminant of the monodromy matrix, summed over the discs $|\lambda|<(2\pi/\sqrt3)^3(m+\frac12)^3$; the first is
$\lim_m(\sum\mu_j(x)-\frac12\sum\varepsilon_l)=p(x)+\frac i6q_{1,x}(x)$, the absolute form of their formula, which compares two
points $x$. For large $|n|$ the eigenvalue $\mu_n(x)$ near $i(2\pi n/\sqrt3)^3$ is simple, it has an asymptotic expansion to
every order whose coefficients are averages over a period and do not depend on $x$, two zeros of the discriminant lie
within $O(n^{-K})$ of it, and the characteristic function is a product over the $\mu_n(x)$; so are the
discriminant and the product of the three sheets, as for finite-gap coefficients. The expansion has no term in
$1/n$, while (13) of Badanin and Korotyaev \cite{BK2} ((1.13) in arXiv:1903.07411v1) has one. For constant coefficients the exact eigenvalues have
none. For small coefficients (Proposition~\ref{prop:threepointsmall}), to first order, $\mu_n(x)$ runs around an ellipse
whose foci are the two zeros of the discriminant near it. When the ellipse is a circle its foci agree
to first order. We give a trigonometric example where the separation is of order $h^{3/2}$.
For fixed integrable coefficients, Proposition~\ref{prop:ramscale} locates the two discriminant zeros
up to a bounded error at high energy. An example distinguishes two coefficients in \cite{BK1}.
\item The non-self-adjoint case $q_0$ real (Proposition~\ref{prop:nsa}): the spectrum lies in a strip, and for
periodic coefficients it is, at high energy, a curve whose imaginary part tends to the mean of $q_0$.
\end{enumerate}

\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
~~~

## 27 December 2026 · bsq_3_ergodic_density_of_states · earlier passages

~~~tex
This paper continues Parts I and II \cite{PartI,PartII}, which treat the self-adjoint operator $H=iL_3$ on $L^2(\R)$, with
\[
L_3=\partial^3+q_1\partial+\tfrac12q_{1,x}+q_0,\qquad q_1\ \text{real},\quad q_0=ip,\ p\ \text{real},
\]
through its $\xi$-function \cite{GS}. A reference such as Theorem~I.4.5 is to Part I, and we use its notation: the Lagrange
form $B$ of signature $(1,2)$ (Lemma~I.\ref{I-lem:lagrange}); the spaces $N_\pm(\lambda)$ of solutions that are square
integrable near $\pm\infty$ (Lemma~I.\ref{I-lem:weyl}); the free $\xi$-function $\xi_0$ of $i\partial^3$; the root
$\zeta_+(\lambda)$ of $\zeta^3=-i\lambda$ with the largest real part, and the coefficients $a_k$ and $d_j$ of the expansions
of $G_H$ and $\xi$ at infinity (Theorem~I.\ref{I-thm:boundary} and Corollary~I.\ref{I-cor:xi}); the description of the
spectrum at high energy (Theorem~I.\ref{I-thm:ac}); and the multiplicity of the absolutely continuous spectrum from the
lines of the Weyl solutions (Theorem~I.\ref{I-thm:acmult}). For periodic coefficients we use the averages of Part II
(Proposition~II.\ref{II-prop:avg}). Derivatives with respect to $x$ are written as subscripts.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item Ergodic coefficients (Propositions~\ref{prop:ergodic}, \ref{prop:ip} and~\ref{prop:thouless}): the results of
Part II on averages over a period hold with the expectation in place of the average. The expectation of the diagonal Green's
function is minus the derivative of the expectation $w$ of the logarithmic derivative of the Weyl solution; $w$ has a
representation of Thouless type by the density of states relative to that of $i\partial^3$. At real energies the Lyapunov
exponents are $\gamma$, $0$, $-\gamma$, and where $\gamma>0$ the absolutely continuous spectrum has multiplicity at most
one. It need not be empty there: the theorem of Ishii and Pastur in its form for Schr\"odinger operators does not hold for
$H$. The Thouless formula holds at every real energy, $\gamma(\lambda)=\lim_{\varepsilon\downarrow0}\operatorname{Re}
w(\lambda+i\varepsilon)$, the density of states is log-H\"older continuous, and almost surely no solution at any real
$\lambda$ grows or decays faster than $e^{\gamma(\lambda)|x|}$ (Proposition~\ref{prop:thouless}, by the method of Craig and
Simon).
\item Kotani theory (Theorem~\ref{thm:kotani}, after Simon's account of Kotani's theory for Jacobi matrices): with the Weyl
functions replaced by lines in the ball of $B$-positive lines, $H$ is reflectionless almost everywhere on $\{\gamma=0\}$,
its absolutely continuous spectrum has multiplicity three there, and if that set has positive measure the
coefficients are deterministic; this last step uses the local Borg--Marchenko theorem of Part V (Theorem~V.\ref{V-thm:localbm}). Non-deterministic coefficients give absolutely continuous spectrum of multiplicity one,
which is never empty.
\item The chiral channel (Theorem~\ref{thm:chiral}): the absolutely continuous spectrum of $H$ is $\R$ for all ergodic
coefficients. At each fixed $E$ with $\gamma(E)>0$ the two Weyl lines converge almost surely
to the solutions decaying at their respective ends. The diagonal Green function has an expansion
to all orders even for approaches with $\operatorname{Im}z\ge |z-E|^L$ for any fixed $L\ge1$.
This gives expansions for the local spectral masses of arbitrary intervals in $[E-h,E+h]$,
with errors uniform over these intervals for each realization in a set of full measure. The
solution of exponent $0$ is negative for $B$, and $\operatorname{Im}G_H(x,x,\lambda+i0)=|\psi_0(x)|^2/(2|B(\psi_0,\psi_0)|)$ away from the zeros of $\psi_0$;
no randomness localizes the channel of $i\partial^3$, all of whose waves move to the right, as for the chiral channels of
Ludwig, Schulz-Baldes and Stolz. At almost every energy the multiplicity is three if $\gamma=0$ and one if $\gamma>0$
(Corollary~\ref{cor:mult3}).
\item For $q_1\le0$ Theorem~\ref{thm:plateau} gives a sharp cube-root bound.
In a family with long constant intervals the sample densities are continuous, yet
the averaged density can fail to be locally bounded precisely on any prescribed
nonempty compact set. We compute the leading mass at each atom of the distribution
of plateau energies. Theorem~\ref{thm:dosdimension} bounds the density in
weak $L^{3/2}$ and gives a Hausdorff dimension bound of $2/3$ on the exceptional
set for differentiation. Theorem~\ref{thm:plateaukernel} gives a criterion
for infinite density and attains the dimension bound on a Cantor set.
A change of the block probabilities shows why weak $L^{3/2}$ is needed.
Theorem~\ref{thm:dospoint} uses stationarity to prove the $A_1$ estimate and
differentiation at every point in the extended sense. Theorem~\ref{thm:dospolar}
classifies all possible sets of infinite density using the countable
representation of polar $G_\delta$ sets in \cite{HNpolar}.
Corollary~\ref{cor:velformdos} and Theorem~\ref{thm:velgapdos} extend these
results to $-3\partial^2-q_1\ge0$, so $q_1$ may be positive on intervals.
Theorem~\ref{thm:dosendpoint} prescribes the sets of infinite density and
failure of local boundedness simultaneously. Even a density finite everywhere
can fail every finite Lorentz refinement of weak $L^{3/2}$ near one energy.
Theorem~\ref{thm:dosinterval} asks what $\nu$ on one interval of energies determines when $-3\partial^2-q_1\ge m_*>0$. An inequality for the variance of $q_1$ shows
that if $\nu$ is that of a constant pair, then $q_1$ and $p$ are both constant or both nonconstant. The variance ratio can be arbitrarily large even at period one.
Theorem~\ref{thm:doshull} realizes the same density of states with infinitely many independent frequencies.
\end{enumerate}
Operators of any odd order $n$ are treated in the odd-order paper \cite{PartVII}. There the absolutely continuous
spectrum is $\R$ for all bounded smooth coefficients (Theorem~\ref{VII-thm:acodd} there), and for ergodic coefficients its
multiplicity is $n-2r$ almost everywhere, where $r$ is the number of positive Lyapunov exponents (Theorem~\ref{VII-thm:strip} there).
Independent random cells, for which singular spectrum is almost surely absent, and the behavior of $\nu$ near zero energy are treated in \cite{PartXII}.

\medskip
\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
~~~

## 27 December 2026 · bsq_8_one_channel · earlier passages

~~~tex
This paper is a companion to the odd-order paper \cite{PartVII} and uses its notation and that of Parts I and III
\cite{PartI,PartIII}. A reference such as Theorem~VII.\ref{VII-thm:velocity} is to \cite{PartVII}, and Theorem~III.2.5 to Part III. The
odd-order paper proves, for ergodic coefficients of any odd order $n$, that the multiplicity of the absolutely continuous
spectrum is $n-2r$ almost everywhere, where $r$ is the number of positive Lyapunov exponents, and it identifies the
density and the channel speeds from the flux (Theorems~VII.\ref{VII-thm:strip}, VII.\ref{VII-thm:meanflux} and
VII.\ref{VII-thm:velocity}). Here we take $n=3$ and $r=1$, a single channel, and ask what the speed determines and which
singular spectra can sit inside the absolutely continuous spectrum.

\medskip
\noindent\textbf{Results.}
\begin{enumerate}
\item Density and speed (Section~\ref{sec:onechannel}). Corollary~\ref{cor:cubicdos} gives the density of states
$1/(2\pi v)$ in terms of the chiral speed $v$ for the smooth random cells of Theorem~XII.\ref{XII-thm:cell}. In
Theorem~\ref{thm:solitondensity} we construct an ergodic family where averaging the embedded eigenvalues adds a density
$w/L$, for any bounded probability density $w$ on $[1,2]$ and all sufficiently large $L$. Corollary~\ref{cor:solitonexponent}
computes the Lyapunov exponent for this family and shows that it vanishes only at zero.
\item The averaged singular measure (Section~\ref{sec:measure}). Theorem~\ref{thm:solitonmeasure} characterizes the
possible averaged singular measures on $[1,2]$ up to scale. Corollary~\ref{cor:solitondiscontinuity} prescribes the
discontinuities of the exponent with absolutely continuous density of states measure and shows sharpness of the uniform
logarithmic bound. Theorem~\ref{thm:solitonslopes} computes all three exponents off the real axis. Their boundary behavior
separates the moving wave from the averaged embedded spectrum.
\item Localized states in the absolutely continuous spectrum (Section~\ref{sec:localized}).
Proposition~\ref{prop:collisionmass} bounds how much of two nearby eigenstates fits in one interval.
Theorem~\ref{thm:dyadicgas} gives a limit-periodic example with localized states dense in $[1,2]$ inside the absolutely
continuous spectrum. Corollary~\ref{cor:gasunitary} gives the complete spectral decomposition at every phase.
Theorem~\ref{thm:qpembedded} constructs smooth two-frequency coefficients with exponentially localized states dense in an
interval of the absolutely continuous spectrum at every phase. Their contribution to the averaged density is bounded
below throughout that interval almost everywhere. Lemma~\ref{lem:qpscales} gives the simultaneous
matching estimates and the smoothness of the limiting controls.
\end{enumerate}

\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
~~~

## 27 December 2026 · bsq_9_point_spectra · earlier passages

~~~tex
\noindent\textbf{Results.}
\begin{enumerate}
\item Order three (Section~\ref{sec:pointspectrum}). The point spectra for integrable $q_1$, $p$ are exactly the sets with $\sum\sqrt{|E|}<\infty$. For positive budgets $Q$, $P$ on
the two norms a list is possible, up to absolute constants, exactly if the sum of $\min\{|E|^{1/3}/Q,|E|^{1/2}/\sqrt{QP}\}$ is bounded (Theorem~\ref{thm:pointspectrum}). The proof combines a weighted flux estimate
with a construction that joins compactly supported pairs at successively greater distances.
\item Sharp costs (Section~\ref{sec:costs}). Theorem~\ref{thm:cost} gives the exact tradeoff between the two norms for one small eigenvalue and the limiting shape of
an optimal state. The least sum of the two norms is asymptotic to $8\sqrt{|E|}$. Corollary~\ref{cor:budgets} gives the order of the largest eigenvalue under separate bounds on the two norms. For finitely many energies of order $r^2$ the leading costs add if every gap divided by
$r^3$ tends to zero or infinity (Theorem~\ref{thm:clustercost}). At the intervening scale a pair can cost strictly less than the sum
of its separate costs (Theorem~\ref{thm:criticalpair}), and Theorem~\ref{thm:criticalbound} gives a lower bound without a gap assumption.
\item One coefficient and solitons (Section~\ref{sec:solitons}). With $p=0$ the nonzero eigenvalues are exactly the symmetric sets with $\sum|E|^{1/3}<\infty$ (Theorem~\ref{thm:pzero}).
For every list with this sum finite and arbitrary positive norming constants, Theorem~\ref{thm:infsolitons} gives a pair with $q_1\ge0$, $\int q_1=3\sqrt3\sum|E|^{1/3}$
and exactly this point spectrum, and it evolves under the Boussinesq and, in the symmetric case, the Kaup--Kupershmidt flow.
\item Every odd order (Section~\ref{sec:oddpoint}). For $n=2k+1$ the condition is $\sum|E|^{(n-2)/(n-1)}<\infty$ (Theorems~\ref{thm:oddeigen} and~\ref{thm:oddpoint}). The two lowest coefficients
suffice, all multiplicities from $1$ to $k$ occur (Theorem~\ref{thm:oddmultiplicity}), and on any given interval full transfer matrices can be prescribed at finitely many energies.
With only these two coefficients present, one inequality that is invariant under dilations decides up to constants which lists are possible (Theorems~\ref{thm:oddbudgets} and~\ref{thm:oddrealcontrol}(iii)). With $g_0$ alone the spectra are the symmetric lists with
equal multiplicities at opposite energies and $\sum|E|^{(n-2)/n}<\infty$ (Theorem~\ref{thm:oddrealcontrol}). A single coefficient of order $j\ge1$ gives the exponent $\frac{n-1-j}n$, which is exact in all cases where one example is known (Theorem~\ref{thm:onehigher}).
An eigenvalue of multiplicity $\mu$ persists on a set of coefficients of codimension $\mu(\mu+2)-1$, and generic coefficients have no nonzero eigenvalue (Theorem~\ref{thm:persist}).
\item The scalar potential alone (Section~\ref{sec:scalar}). Rapid oscillation of $r_0$ produces an effective coefficient of $\partial$, of the sign that excludes eigenvalues (Theorem~\ref{thm:oddgauge}).
In order three the scalar transfers satisfy a displacement bound (Proposition~\ref{prop:oddcone}). Theorem~\ref{thm:scalarphase} characterizes their closure at one energy by a phase integral, and Corollary~\ref{cor:scalarlength} gives the possible lengths.
\end{enumerate}
~~~

## 27 December 2026 · bsq_10_removing_singular_spectrum · earlier passages

~~~tex
\noindent\textbf{Results.}
\begin{enumerate}
\item Finite intervals and local mass (Section~\ref{sec:finite}). Theorem~\ref{thm:finitecount} reads the absolutely continuous multiplicity from means of solutions at real energies over finite intervals, and gives a test that excludes singular spectrum at individual energies.
Theorem~\ref{thm:localmass} estimates the whole matrix of local spectral masses by the inverse integrated Gram matrix of solutions, and Theorem~\ref{thm:criticalmass} gives an example with local dimensions zero and two at one energy without an atom.
At every energy the products of opposite eigenvalues of the matrix are at most of the order of the squared length of the interval. So the singular spectrum has multiplicity at most $k$, and the lists of local dimensions in $[0,2]$ that
occur are exactly those that satisfy this bound and contain the entry one (Proposition~\ref{prop:localdims}).
\item Removal (Section~\ref{sec:removal}). Theorem~\ref{thm:pureodd} removes all singular spectrum by an arbitrarily small change on any given interval, in every odd order of the real scalar potential alone, of either sign, and for first-order systems whenever $p\ne q$. The proof is in \cite{Lead}.
Proposition~\ref{prop:localremoval} is a local form for perturbations that act fully only away from some energies.
\item One coefficient of positive order (Section~\ref{sec:onecoef}). A change of order $j$ alone can leave at most $\lfloor j/2\rfloor$ eigenvalues counted with multiplicity, and this is sharp. For $j=1$ it can always leave none. For every odd $j\ge3$ an eigenvalue can persist although no eigenfunction
is a polynomial on the interval (Corollary~\ref{cor:onecoefficient}). In the fifth-order example the protected eigenvalue stays simple. Proposition~\ref{prop:oddparity} gives the minimum multiplicity at zero for $H/i$ real. Theorem~\ref{thm:thirdcriterion} says exactly when changes of order three suffice, also for complex coefficients.
\end{enumerate}

\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), XI \cite{PartXI} (prescribed multiplicity), XII \cite{PartXII} (random cells and the spectrum near zero energy), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
~~~

## 27 December 2026 · bsq_11_prescribed_multiplicity · earlier passages

~~~tex
\noindent\textbf{Results.}
\begin{enumerate}
\item Order three, finitely many intervals (Section~\ref{sec:intervals}). By Theorem~\ref{thm:intervals} every union of $N$ bounded intervals with disjoint closures is the set of multiplicity three of a pair of genus $N-1$, the least possible, and there are exactly $2^{N-1}$ curves for it.
For $p=0$ the intervals must be symmetric about zero. Theorem~\ref{thm:intervalreflection} gives the converse and the least genus, which increases by one for even $N$.
By Theorem~\ref{thm:periodicintervals} arbitrarily small motions of the end points make the coefficients periodic, with any prescribed large period.
Theorem~\ref{thm:zigzagbound} bounds $q_1$ from below by the lengths of certain intervals, and Proposition~\ref{prop:intervalmean} bounds its mean from above.
\item Order three, compact sets (Section~\ref{sec:compact}). Theorem~\ref{thm:infiniteintervals} prescribes the absolutely continuous multiplicity $1+2\cdot\mathbf1_K$ for a compact set $K$, with purely absolutely continuous spectrum if $K$ has positive upper density at each of its points, and
$1+\mathbf1_{K_1}+\mathbf1_{K_2}$ for any two compact sets. By Theorem~X.\ref{X-thm:pureodd} a small local change of $p$ then removes all singular spectrum, so purely absolutely continuous examples exist for all compact sets.
\item Any order (Section~\ref{sec:multany}). Every step function with odd values between $1$ and $n$ and the value $1$ near $\pm\infty$ is the multiplicity of an operator of odd order $n$ with a commuting partner, and its total variation determines the least genus (Theorem~\ref{thm:multfunction}).
In even order the number of gaps enters as well (Theorem~\ref{thm:multeven}).
\end{enumerate}

\noindent\textbf{Spectral preliminaries.} We use the cubic Weyl theory and the
description of the three sheets in \cite{PartI,PartII}, the multiplicity formula
in \cite{PartVII} and the local perturbation theorem in \cite{PartX}.
The construction of the dividing surface and its positive differential is given below.

\medskip


The spaces $N_\pm(\lambda)$ of solutions square integrable near $\pm\infty$, the Lagrange form $B$ of signature $(1,2)$
and its matrix $\mathbf B$ are those of Lemmas~I.\ref{I-lem:lagrange} and~I.\ref{I-lem:weyl}.



At $x=0$ use the jets of Theorem~I.\ref{I-thm:acmult},

The denominator is nonzero by Lemma~I.\ref{I-lem:weyl}(iii).

On $K$ use ball coordinates as in Theorem~I.\ref{I-thm:acmult}. Use modified jets to make the form independent of $N$, then a fixed basis diagonalizing it.

The common line is positive since $B(v,u)\ne0$ almost everywhere by Theorem~I.\ref{I-thm:acmult}(i).
Part (iii) of that theorem gives the claimed multiplicity.
~~~

## 27 December 2026 · bsq_12_cells_zero_energy · earlier passages

~~~tex
\noindent\textbf{Results.}
\begin{enumerate}
\item Pure absolute continuity (Section~\ref{sec:cells}). Under the cell and amplitude hypotheses of Theorem~\ref{thm:cell} singular spectrum is almost surely absent.
The proof uses transfers across at most 36 cells and allows a singular amplitude law.
\item Zero energy in order three (Section~\ref{sec:zero}). Theorem~\ref{thm:zerotail} gives a criterion for a positive tail constant of the Green's function at zero
energy in terms of finite products. Individual cells can all be hyperbolic. When the criterion fails the boundary value has moments of every order.
Theorem~\ref{thm:zerodos} gives the limit of $\nu((-h,h))/\sqrt h$ by averaging over the amplitude of one cell.
Theorem~\ref{thm:zerodisorder} compares $\nu$ near zero with the density of states of $-\partial^2-\frac14q_1$ and shows that for
two-valued amplitudes the power of $h$ can be arbitrarily small.
\item Dyson singularities (Section~\ref{sec:dyson}). If all cells permute the same two lines, $\nu((-h,h))\sim4v/\log^2(1/h)$ in order three with an explicit $v$. Theorem~\ref{thm:odddyson} gives this law in every odd order, where each pair of channels contributes the square of its weight. For any fixed $d$, the joint laws at all sets of $d$ cell sites can stay the same while the singularity disappears (Proposition~\ref{prop:markovcells}).
\item Which laws occur (Section~\ref{sec:laws}). Theorem~\ref{thm:prescribed} prescribes the mass at zero up to constant factors for every nondecreasing $g$ with $g(h)/h$ nonincreasing and finite logarithmic integral, and shows that this integral is always finite. Corollary~\ref{cor:formthreshold} shows how a strict form bound on $S$ limits the mass.
\item Nonnegative and gapped $S$ (Section~\ref{sec:slope}). Theorem~\ref{thm:zeroslope}
gives the exact slope of the mass at zero, finite or infinite, by a moment of the Green's function of $S$. If zero is in a gap of $S$, the density has a convergent expansion at zero, and a strict local maximum there if $S$ is positive (Theorem~\ref{thm:gaptaylor}).
\end{enumerate}

\noindent\textbf{The series.} The other papers are, for order three, I \cite{PartI} (Weyl theory, the $\xi$-function and trace formulas), II \cite{PartII} (finite-gap and periodic coefficients), III \cite{PartIII} (ergodic coefficients and the density of states), IV \cite{PartIV} (decaying coefficients, scattering and embedded eigenvalues), V \cite{PartV} (recovery and nonuniqueness from local spectral data); and, for every odd order, VII \cite{PartVII} (general theory), X \cite{PartX} (size and removal of the singular spectrum), XI \cite{PartXI} (prescribed multiplicity), VIII \cite{PartVIII} (one channel at order three), IX \cite{PartIX} (point spectra for integrable coefficients). A reference such as Theorem~VII.\ref{VII-thm:acodd} is to the paper with that number.

\medskip
~~~

## 27 December 2026 · bsq_1_weyl_trace · earlier passages

~~~tex
all waves travel to the right, with velocity $3k^2$

The coefficients can
reflect one wave to the left into one wave to the right, but then one wave to the right is left over, and there is nothing it could be reflected into.



This count governs the spectrum. If
~~~

## 27 December 2026 · bsq_4_scattering_embedded · earlier passages

~~~tex
\begin{proposition}\label{prop:scat}

At the
real $\lambda$ of Theorem~I.\ref{I-thm:ac}, $\psi$ spans $K^u$ and $\chi$ spans $K^{ss}$, so $D\ne0$ by
Theorem~I.\ref{I-thm:ac}(ii), and both sides are continuous up to the real axis by Theorem~I.\ref{I-thm:ac}(iv).



(iv) By Theorem~I.\ref{I-thm:ac}(v),
~~~

## 27 December 2026 · recovery_2_finite_gap · earlier passages

~~~tex
The symmetric family in \cite[Theorem 4.1]{S} has sharp last exponent 16.
We remove the symmetry assumption. Write
\[




 R(y)=
~~~

## 27 December 2026 · bsq_2_floquet_three_point · earlier text

~~~tex
Let $H=iL_3$, where $L_3=\partial^3+q_1\partial+\frac12q_{1,x}+q_0$ is the Lax operator of the Boussinesq hierarchy,
with $q_1$ real and $q_0=ip$ purely imaginary, and let $\xi$ be its $\xi$-function in the sense of Gesztesy and Simon,
as in Part I. We give the spectral resolution for smooth periodic coefficients and whenever a symmetric
commuting differential operator has three distinct eigenvalues on $\ker(H-\lambda)$ for some $\lambda$.
Off a finite set the spectrum is purely absolutely continuous, of multiplicity one or
three, and $\xi=\frac12$ on the spectrum of multiplicity three. For a nonsingular curve there are no eigenvalues. For periodic
coefficients the position is linear in time up to a bounded operator. For finite-gap coefficients the expansion of $\xi$ at
infinity converges. The values of the diagonal Green's function on the three sheets of the curve add up to zero, and their
product, with its numerator taken before cancellation, locates the analogues of the Dirichlet eigenvalues. For periodic coefficients these are the eigenvalues of the
three-point problem $u(x)=u(x+1)=u(x+2)=0$ of McKean and of Badanin and Korotyaev, and their conjugates. They satisfy trace
formulas of every order against the zeros of the discriminant of the monodromy matrix; the first is the absolute
form of a formula of Badanin and Korotyaev. For large $|n|$ the eigenvalues are simple and have an expansion to all orders
that does not depend on $x$, and the entire characteristic function of the three-point problem is a normalized product
over them. The average of the diagonal Green's function over a period is minus the
derivative of the Floquet exponent. When the quadratic coefficient in the small coupling test of Badanin and Korotyaev vanishes, the interval of
multiplicity three can open on just one side with length of order $|\varepsilon|^{9/2}$.
For constant $0<q_1\le1$, $p=M\cos 2\pi x$ we determine the unique transition to multiplicity one.
We also treat the non-self-adjoint case.
~~~

## 27 December 2026 · bsq_3_ergodic_density_of_states · earlier text

~~~tex
Let $H=iL_3$, where $L_3=\partial^3+q_1\partial+\frac12q_{1,x}+q_0$ is the Lax operator of the Boussinesq hierarchy,
with $q_1$ real and $q_0=ip$ purely imaginary. For ergodic coefficients we prove a Thouless formula at every real energy,
with Lyapunov exponents $\gamma$, $0$, $-\gamma$. The operator is reflectionless almost everywhere on
$\{\gamma=0\}$. If this set has positive measure the coefficients are deterministic. The absolutely continuous
spectrum is $\R$, of multiplicity three almost everywhere on $\{\gamma=0\}$ and one almost everywhere on $\{\gamma>0\}$.
At each fixed energy with $\gamma>0$ the local spectral mass of shrinking intervals almost surely
has an expansion to every order.
If $-3\partial^2-q_1\ge0$, in particular if $q_1\le0$, the density of states measure of any interval of length $2h$ is $O(h^{1/3})$.
With $q_1=0$ we construct smooth ergodic examples with positive Lyapunov exponent
everywhere and mass asymptotic to a positive multiple of $h^{1/3}/\log(1/h)$
at prescribed energies. Whenever $-3\partial^2-q_1\ge0$ the averaged density satisfies an $A_1$
inequality and exists at every energy, allowing infinity. The possible sets
of infinite density are exactly the bounded $G_\delta$ sets polar for
$|x-y|^{-2/3}$. Their sharp Hausdorff dimension bound is $2/3$.
We characterize which sets of local unboundedness can accompany each of them.
If $-3\partial^2-q_1$ is bounded below by a positive constant, the density of states is analytic, and one interval of energies determines it. It then decides
whether both coefficients are constant if one of them is, but not in general.
Random coefficients made of independent cells, and operators of any odd order, are treated in separate papers.
~~~

## 27 December 2026 · bsq_3_ergodic_density_of_states · earlier text

~~~tex
\medskip
\noindent\textbf{Organization.} Section~\ref{sec:ergodic} treats ergodic coefficients of order three: the Thouless
formula, Kotani theory and the chiral channel (items 1--3). Section~\ref{sec:dos} treats bounds and singularities of the density of states
(item 4).
~~~

## 27 December 2026 · bsq_8_one_channel · earlier text

~~~tex
\medskip
\noindent\textbf{Organization.} Sections~\ref{sec:onechannel}, \ref{sec:measure} and~\ref{sec:localized} correspond to
items 1 to 3 of the list above.
~~~

## 27 December 2026 · V.5.3 · oblique ray question before V.5.8

~~~tex
$i\R_+$ is special: on any other ray in the upper half plane the three exponents have different real parts, (ii) controls
the Weyl line only in the direction of the second exponent, and the bound on $T_v$ in the proof fails. We do not know
whether the corresponding bound with $e^{-r(\lambda)a}$ along another ray implies (i).
The next two results address the information in just one Weyl function.

For the dependence on the ray see Theorem~\ref{thm:obliquedepth} at the end of this section.

~~~

## 28 December 2026 · IX.5.7(iii) · square wells in orders five, seven and nine, and the remark on the limits of the method

Replaced by the point source and half-turn arguments. check_single_coefficient.py still certifies the wells.

~~~tex
\emph{Orders five, seven and nine.} Let $c_j=c$ on $(-w,w)$ and $c_j=0$ elsewhere. $H$ commutes with $u(x)\mapsto\overline{u(-x)}$. So $E=1$ is an eigenvalue if a solution decaying on the left has a jet $y(0)$ with $i^{-l}y_l(0)$ real for all $l$. With one real parameter normalized these are $n$ real equations for $n$ real unknowns, among them $w$ and $c$. A Krawczyk test in ball arithmetic proves that solutions exist for all $15$ pairs $(n,j)$.
\end{proof}

The condition $j\le n-4$ enters at the links. For $j=n-2$ the inner equation at zero energy is the symmetric square of a second-order equation, and $e_m$ stays on one half of a light cone. For even $j$ it is the equation with $r_0$ alone, whose transfers do not fill the group.
~~~

## IV.3.2(ii)–(iv): proof under exponential decay, replaced on 2026-12-28

Proposition IV.3.4 (`prop:momentdelay`, #347) proves these statements under moments and its proof is shorter. The earlier
proof by solutions with exponentially small errors was:

```tex
(ii) Let $\lambda_0\ne0$ with $\operatorname{Im}\lambda_0\ge0$. As in the proof of Proposition~\ref{prop:decay}(ii), but now
also for non-real $\lambda_0$: for each root $\theta_j$ integrate in \eqref{eq:volterra} (with $\theta_j$, $e_j$ in place of $\zeta$,
$e_1$) from $+\infty$ the components $l$ with $\operatorname{Re}(\theta_l-\theta_j)(\lambda_0)>-\frac c4$, and from $x_0$ the
others. On a neighborhood $U$ of $\lambda_0$ on which the real parts of the differences of the roots move by less than
$\frac c8$, the kernels are at most $e^{c(y-x)/2}$ for $y\ge x$ and $e^{-c(x-y)/8}$ for $y\le x$, so for large $x_0$ the
equation is a contraction, and it gives solutions $u_{\theta_j}$ with
$|v_{\theta_j}e^{-\theta_jx}-e(\theta_j)|\le Ce^{-cx/8}$ on $[x_0,\infty)$, analytic in $\lambda\in U$; by Cauchy's estimate the
same bound holds for the $\lambda$-derivative of $v_{\theta_j}e^{-\theta_jx}-e(\theta_j)$ on a smaller neighborhood. The same holds at
$-\infty$, where $\psi$ itself is such a solution. Write $\psi=D\,u_\zeta+c_1u_{\omega\zeta}+c_2u_{\omega^2\zeta}$ near $+\infty$, with
coefficients analytic on $U\cap\{\operatorname{Im}\lambda\ge0\}$ (the coefficient of $u_\zeta$ is $B(\psi,\chi)/(3\zeta^2)$, since
$B(u_\theta,\chi)=0$ for $\theta\ne\zeta$ as in the proof of Proposition~\ref{prop:decay}(ii)). Now the proof of
Proposition~\ref{prop:scat}(ii) applies with $u_\theta$ in place of $e^{\theta x}$: the terms that it computes from the
exponentials change by $O\bigl((1+|x|)e^{-c|x|/8}\bigr)$, and the others tend to zero because
$\operatorname{Re}(\omega^j-1)\zeta\le-\frac{\sqrt3}2|\zeta|$. This gives
$B(\dot\psi,\chi)(b)=3\zeta^2D'+D\dot\zeta(3\zeta+3\zeta^2b)+o(1)$ and $B(\dot\psi,\chi)(-b)=D\dot\zeta(3\zeta-3\zeta^2b)+o(1)$, and so
the formula. The same estimates give $|G_H(x,x,\lambda)-G_0|=\bigl|\frac i{3\zeta^2}\bigl(\psi\bar\chi/D-1\bigr)\bigr|\le Ce^{-c'|x|}$ with some
$c'>0$, uniformly on $U\cap\{\operatorname{Im}\lambda>0\}$ when $D(\lambda_0)\ne0$. With the continuity of the Green's function up to
the real axis (Proposition~\ref{prop:decay}(ii)) this gives the absolute convergence and the formula at real
$\lambda\notin Z\cup\{0\}$. The time delay follows from it as in the proof of Proposition~\ref{prop:scat}(iv), with
Theorem~I.\ref{I-thm:ac}(v) at $\lambda$ from Proposition~\ref{prop:decay}(ii) and the analyticity of $D$ near $\lambda$ from
Proposition~\ref{prop:decay}(i).

(iii) Use the proof of Theorem~I.\ref{I-thm:boundary}: for the jets $w=(u,u',u'')^T$ and $w=\Delta VT_Nv$, with $\Delta=\operatorname{diag}(1,\zeta,\zeta^2)$ (written $D$ there), the equation becomes
$v'=(\zeta\Omega+\Lambda_N+R_N)v$. Here $T_N-1$, $\Lambda_N$ and $\zeta^NT_NR_N$ are polynomials in $\zeta^{-1}$ whose coefficients are
differential polynomials in $q_1$, $p$ without constant term, because for $q_1=p=0$ the diagonalization is $\Delta V$ itself;
so they are $O(e^{-c|x|})$ for $|\zeta|\ge1$. For large $|\zeta|$ the inverse of $T_N=1+O(|\zeta|^{-1})$
is uniformly bounded, giving $R_N=O(|\zeta|^{-N}e^{-c|x|})$. Shift by $\mu=\frac{\sqrt3}4|\zeta|$ as there, with
$\Theta=\zeta\Omega-\mu$ and the perturbation $\Lambda_N+R_N=O(|\zeta|^{-1})$. For large
$|\lambda|$ the projector onto the solutions bounded at $+\infty$ along those bounded at $-\infty$ differs by $\rho=O(|\zeta|^{-2})$ from its free value, the projector on the second and third components. It annihilates the jets of $\psi$, which decays at $-\infty$, so
$|(v_2,v_3)|\le\rho|v|$ and
$|v_2|+|v_3|\le2\rho|v_1|$ on $\R$. So $v_1$ has no zeros, and the first row of the equation gives
\[
(\log v_1)'=\zeta+(\Lambda_N)_{11}+O\bigl(|\zeta|^{-N}e^{-c|x|}\bigr).
\]
As $x\to-\infty$, $e^{-\zeta x}w\to e(\zeta)=\Delta Ve_1$ and $T_N\to1$, so $e^{-\zeta x}v_1\to1$; as $x\to+\infty$,
$e^{-\zeta x}w\to D\,e(\zeta)$ by (ii), so $e^{-\zeta x}v_1\to D$. Hence $\log D=\int_\R(\Lambda_N)_{11}dx+O(|\zeta|^{-N})$, with the
branch that tends to zero. Write $(\Lambda_N)_{11}=\sum_j\ell_j\zeta^{-j}$. It remains to see that $\int\ell_j=-A_{j+3}/j$. For
coefficients of compact support this is the proof of Proposition~\ref{prop:scat}(v). Apply it to $q_1(x)\vartheta(x/R)$,
$p(x)\vartheta(x/R)$, with a smooth $\vartheta$ of compact support equal to $1$ near $0$: the derivatives of these are
$O(e^{-c|x|})$ uniformly in $R\ge1$, and $\ell_j$, $a_{j+3}$ are differential polynomials without constant term, so both
integrals converge to those for $q_1$, $p$ as $R\to\infty$, by dominated convergence.

(iv) The proof of Proposition~\ref{prop:cs}(v) uses: $D$ has no zeros in the upper half plane and is continuous up to
$\R\setminus(Z\cup\{0\})$ (Proposition~\ref{prop:decay}(i)); $Z$ is finite, by (i); $D$ is analytic near each
$\lambda_j$ (Proposition~\ref{prop:decay}(i)), with a simple zero (Proposition~\ref{prop:decay}(iv)); $D=c\,\zeta^{m-2}(1+O(\zeta))$ near $0$ with $c\ne0$, by (i);
$\log D=O(|\lambda|^{-1/3})$ at infinity (Proposition~\ref{prop:decay}(i)); $T=\bar D/D$ (Proposition~\ref{prop:decay}(ii));
the time delay, by (ii); and, for the expansion of $\xi_K$, the expansion of $\log D$, by (iii). All of these hold, so the
proof applies.
```

## 28 December 2026 · Codex · V.5.10 before #357

Replaced the hypothesis and path comparison by estimates on the real interval. Superseded passages follow in source order.

~~~tex
Samples tending to infinity along rays on opposite sides of the imaginary axis recover the length
if the common coefficients extend holomorphically into a sector on the common side
of the split (Theorem~\ref{thm:pairedrays}).
~~~

~~~tex
The slow mode on one side becomes the fast mode on the other. On a variable
common interval the two modes mix. We separate them by moving the observation
point a short distance into the complex plane, only near the end where the
coefficients start to differ.


~~~

~~~tex
If $0<\ell<\infty$, assume that the common $q_1,q_{1,x},p$, as functions
of $s=x+\ell$, have bounded holomorphic extensions to
$0<|s|<a$, $|\arg s|<\beta$ for some $0<a<\ell$, $\beta>0$.

~~~

~~~tex
radii is needed. The continuation assumption allows a term $e^{-1/s}$ on
the common side. It includes the free intervals of
Theorems~\ref{thm:obliquedepth} and~\ref{thm:obliquesmooth}.


~~~

~~~tex
\emph{At the split.} Infinite depth is immediate. Use the scaled coordinates
of Theorem~\ref{thm:localbm} with $\zeta=z$, numbering the modes $0,1,2$
in order $1,\omega,\omega^2$. At $s=0$ normalize the two lines to
$(1,t_1,t_2)$ and $(1,\tilde t_1,\tilde t_2)$ and take their exterior
product $W$ in order $01,02,12$. By the cone estimate the ratios are
$O(|z|^{-2})$ and holomorphic for large $|z|$ in $|\arg z|<\pi/6$.
Indeed starting with zero ratios arbitrarily far to the left gives
locally uniform convergence by contraction. The first two entries of
$W$ are the ratio differences and $W_3=t_1W_2-t_2W_1$. Thus its norm
is comparable to the discrepancy at the split. We have
\[
 \limsup_j |z_j|^{-1}\log\|W(z_j)\|=0.
\]
Otherwise interpolation gives exponential decay on the positive ray,
extending the common interval by Theorem~\ref{thm:localbm} at the split.
This includes $\ell=0$. On the common interval the equation for the
ratio difference has principal diagonal $z(\omega-1,\omega^2-1)$ and
remainder $O(1/|z|)$. Integrating the lower and upper bounds for the
logarithmic norm derivative gives, with $R=|z|$,
\[
 C^{-1}e^{-\ell Rg_+(\arg z)}\|W\|\le D(z)\le
 Ce^{-\ell Rg_-(\arg z)}\|W\|.
\]
This proves the first assertion.

\emph{Two paths.} Suppose $0<\ell<\infty$. Let $T(s,u)$ be the scaled
transfer from $u$ to $s$ on the common interval. The generator of
$\bigwedge^2 T$ has diagonal principal part
$z\operatorname{diag}(\mu_1,\mu_2,\mu_3)$ with
$\mu=(1+\omega,1+\omega^2,-1)$ and remainder $O(1/R)$.
For one of the two sequences choose $k=1$ for negative angle and $k=2$
for positive angle, maximizing $\operatorname{Re}(z\mu_k)$. Put
\[
 U(s,u)=e^{-z\mu_k(s-u)}\bigwedge^2 T(s,u).
\]
If $A_i>\ell g_-(\theta_i)$, then $\|U(\ell,0)W\|\le Ce^{-cR}$ at
its samples. Indeed each original first coordinate grows in modulus by
$\exp(\ell\operatorname{Re}z+O(1/R))$ by the cone equation, and
$2\operatorname{Re}z-\operatorname{Re}(z\mu_k)=Rg_-(\arg z)$.

Fix $0<3h<a$ and $b=2h+i h\epsilon\operatorname{sign}\theta_i$ for
sufficiently small $\epsilon>0$. For the sampled directions the chosen
mode still dominates along the segments from $0$ to $h$, from $h$ to
$\ell$ and from $h$ to $b$, since multiplication of $z$ by the segment
direction keeps its argument of the same sign and within $(-\pi/6,\pi/6)$.
On each segment $U$ is bounded and differs from the normalized free
transfer by $O(1/R)$ by variation of constants and Gronwall's inequality.
The transfer to $b$ is the same along the straight and broken paths.
Indeed the coefficients are holomorphic between them off zero, and an
arc of radius $\rho$ joining the paths there has transfer tending to the
identity as $\rho\downarrow0$ for fixed $z$ by boundedness.

Consider the two rows $u=e_k^tU(\ell,0)$ and $v=e_k^tU(b,0)$.
Both have $k$th entry $1+O(1/R)$. They share the right factor $U(h,0)$,
whose two-row minors are exponentially small. Indeed the cofactor identity
in the indicated order gives $\bigwedge^2(\bigwedge^2 T)=(\det T)T$,
and $\det T=1$ by the trace-free equation. Thus
\[
 \|\bigwedge^2 U(h,0)\|
 \le C\exp\{h(\operatorname{Re}z-2\operatorname{Re}(z\mu_k))\}
 =C e^{-\sqrt3 h|\operatorname{Im}z|}.
\]
Here $\|T(h,0)\|\le C e^{h\operatorname{Re}z}$ by the scaled equation.
Consequently $\|u\wedge v\|\le Ce^{-c'R}$ on the samples. Taking the
minors involving column $k$ gives $v=(v_k/u_k)u+O(e^{-c'R})$.
Hence $vW$ is exponentially small there.

\emph{Back to the positive ray.} Along the straight path to $b$ the
argument of $zb$ retains the chosen sign strictly inside $(-\pi/6,\pi/6)$
for $\arg z$ in an open neighborhood of the closed arc from $0$ to
$\theta_i$. Thus $vW$ is bounded and holomorphic in that exterior sector,
and $v=e_k^t+O(1/R)$ there. Interpolation gives exponential decay of $vW$
on the positive ray. If both rates were strict we would obtain this for
two rows approaching $e_1^t,e_2^t$. Since $|W_3|\le C R^{-2}(|W_1|+|W_2|)$,
absorption gives exponential decay of $W$ itself on that ray, again
contradicting Theorem~\ref{thm:localbm} at the split.
\end{proof}

\begin{status}
Proved above, added 28 December 2026 by Codex, issue 328, after notes 320 and 327.
\texttt{check\_audit\_wedge.py} checks the cofactor identity exactly and compares the free transfer, propagated minors,
two paths and both angle signs with a flat term. The normalized shared
transfer's two largest singular values have product decreasing from about
0.12 to below $5\cdot10^{-8}$ at radii 20 through 160.
\texttt{check\_cubic\_samples.py} tests constant layers and sampling with gaps.
Neither diagnostic verifies the interpolation argument or the asymptotic estimates.
No new external citation used. Novelty not checked. The general smooth case remains open.
\end{status}


~~~

## Part IV, 6.2(iii) · 28 December 2026 · #361–362

Claude’s direct constant-background proof. Replaced by an application of 6.3 to avoid repeating the packet argument. The new proof of reflection uses only the left Weyl line.

~~~tex
(iii) \emph{Some conversion takes place.} Suppose that $S_{aj}=0$ for all $a\ne j$ and all $\theta$. Then for real $|k|<2\kappa$ the transfer matrix $M(\lambda)$ from $-a$ to $a$, in the jets $(u,Du,D^2u)$, satisfies
\[
 M(P(k))\,(1,k,k^2)^T=s(k)\,(1,k,k^2)^T .
\]
The first row defines an entire function $s$, and the identity holds for all complex $k$. Since $\det M=1$, $s$ has no zeros, and $|s(k)|\le Ce^{C|k|}$. So $s(k)=e^{\alpha k+\beta}$. For real $k\to\infty$ the transmission amplitude $e^{-2ika}s(k)$ tends to one. Hence $s(k)=e^{2ika}$, and $M(\lambda)$ is the transfer matrix of $H_0$ for every
$\lambda$. The solutions of $H$ and $H_0$ that decay at $-\infty$ then have the same jets at $a$, and $V=0$ by the local Borg--Marchenko theorem (Theorem~V.\ref{V-thm:localbm}).

So some $S_{aj}$ with $a\ne j$ is not identically zero. By unitarity we can take $j\in\{1,3\}$: if $S_{21}=S_{23}=0$, then $|S_{22}|=1$ and also $S_{12}=S_{32}=0$. Choose a compact interval of $\theta$ in $(0,\frac\pi3)$ on which $S_{aj}\ne0$. There $k_a=\sigma(k_j)$ with a smooth function $\sigma$ on an interval $I$. We have $\sigma'\ne0$, and
$\sigma''\ne0$ because the ellipse \eqref{eq:ellipse} has no inflection points.

\emph{Two families of data.} As in \eqref{eq:waveop}, $W_-f=(2\pi)^{-1/2}\sum_j\int\psi_j\widehat f(k_j)|dk_j|$ if $\widehat f$ is supported at $|k|<2\kappa$. Let $\chi\in C_c^\infty(I)$ be nonzero and let $\widehat f$ be a multiple of $\chi$. On the half-line where $a$ goes out,
\[
 W_-f=mf+Kf,\qquad Kf(x)=\frac1{\sqrt{2\pi}}\int_IS_{aj}(k)\widehat f(k)e^{i\sigma(k)x}dk .
\]
Here $m=1$ if $a=2$. If $a\in\{1,3\}$, then $m$ is the Fourier multiplier $S_{jj}$, cut off smoothly outside $I$, which is bounded on every $L^p$.

Let $1\le p<2$ and $\widehat f_N(k)=\chi(k)e^{-iNk}$. The norm of $f_N$ in $L^p$ does not depend on $N$. The phase of $Kf_N(x)$ is $\sigma(k)x-Nk$. For $N\to\infty$ or $N\to-\infty$, according to the sign of $\sigma'$, its critical points $x=N/\sigma'(k)$ lie on the half-line in question. By
stationary phase $|Kf_N|\ge c|N|^{-1/2}$ on a set of measure at least $c|N|$, so $\|Kf_N\|_p\ge c|N|^{1/p-1/2}$.

Let $2<p\le\infty$ and $\widehat f_N(k)=\chi(k)e^{-iN\sigma(k)}$. By van der Corput's lemma $|f_N|\le C|N|^{-1/2}$, and $f_N$ is rapidly decreasing for $|y|\ge C|N|$. So $\|f_N\|_p\le C|N|^{1/p-1/2}\to0$. But $Kf_N(x)=(Kf_0)(x-N)$, where $Kf_0\ne0$ does not depend on $N$. Let $N$ tend to infinity
on the half-line. Then $\|W_-f_N\|_p$ does not tend to zero.

Finally let $\mathcal Pf(x)=f(-x)$. Since $\mathcal PH\mathcal P=-(H_0-\widetilde V)$, we have $W_+(H)=\mathcal PW_-(H_0-\widetilde V)\mathcal P$, and the result for $W_-$ gives that for $W_+$.
~~~

## IV.5.3 · 28 December 2026 · #366

Former open question before 5.4. “Under integrability alone eigenvalues can accumulate at zero, and we do not know whether (ii) can hold then.” The counterexample in 5.4 concerns purely absolutely continuous spectrum. Behavior in the presence of an infinite point spectrum remains separate.


## 1 January 2027 · Christoffel III, earlier stability estimate and one-switch proof, #436

Replaced by the sharp leading constant for fixed n in #437.

With $n\ge2$ as in Lemma~\ref{lem:countarea} put $E=T-2(n-1)$. For $0<E<1/4$,
\[
 \int_0^T\|K(t)-K_0(t)\|\,dt\le C_n\sqrt{E\log(2/E)} .
\]
The order is sharp already for $n=2$. At equality in the count, $K=K_0$ almost everywhere and the terminal line in the $X$ coordinates is the initial one rotated by $(n-1)\pi/2$. Conversely these lines and the indicated alternating sequence of $n$ pieces of lengths $1,2,\ldots,2,1$ give equality.

For $E>0$, set $d(t)=\operatorname{dist}(t,1+2\mathbb Z)$. On $d(t)>2E$ we have
\[
 |\cos q|\ge (2/\pi)\operatorname{dist}(r,1+2\mathbb Z)\ge d(t)/\pi
\]
since $F$ is $1$-Lipschitz and maps the zeros of cosine to odd integers. Thus $\int_{d>2E}p d\,dt\le\pi E$. The omitted set has length $O_n(E)$, and $\int_{d>2E}dt/d=O_n(\log(2/E))$. Cauchy--Schwarz now gives
\[
 \int_0^T\sqrt p\,dt\le C_n\sqrt{E\log(2/E)} .
\]
This bounds the total variation of $\alpha$ since $|b|\le\sqrt p$. The operator norm distance to the maximizing projection in this moving frame is $\sqrt{p^2+b^2}\le\sqrt p$. Outside the omitted set the choice of axis agrees with that of $K_0$ up to the rotation $\alpha(t)-\alpha(0)$. Integrating gives the bound.

\smallskip\noindent
\emph{Sharpness.}
First construct an unbalanced trace-one system at $x=0,h=1$ with initial direction $e_1$. Use $0\le q\le\pi$ as parameter. For $0<\epsilon<1/10$ let
\[
 \beta(q)=
 \begin{cases}
 0&0\le q<\pi/4,\\
 \epsilon/(\epsilon+\pi/2-q)&\pi/4\le q<\pi/2,\\
 \pi/2&\pi/2\le q\le\pi .
 \end{cases}
\]
Take $K$ to project onto the direction at angle $\alpha+\beta$, defining the original time $s$ and mean angle by
\[
 \frac{ds}{dq}=\frac1{1+\cos q\cos(2\beta)},\qquad
 \frac{d\alpha}{dq}=\tfrac12\sin q\sin(2\beta)\frac{ds}{dq},
 \qquad s(0)=\alpha(0)=0 .
\]
These are exactly the two angle equations, so at $L=s(\pi)$ the endpoint angles are $\alpha(\pi)\pm\pi/2$. Use their common line as terminal condition. To realize the original boundary convention take a smooth rotation $R(s)$ from the identity to rotation by $-\alpha(\pi)$, set $A=RKR^t$, $B=jR'R^t$, and extend by the free system after $L$. The transfer at zero is $R$, and the count is two.

On the middle interval write $u=\pi/2-q$. There $ds/dq$ is bounded above and below by positive constants, and $\sin(2\beta)$ is comparable to $\beta$. Outside it $ds/dq=F'(q)$. Hence
\[
 \alpha(\pi)\asymp\epsilon\log(1/\epsilon),\qquad
 0\le L-2\le C\int_0^{\pi/4}u\left(\frac{\epsilon}{\epsilon+u}\right)^2du
 \le C\epsilon^2\log(1/\epsilon).
\]
Now $G(0)=\int K\,ds$ has trace $L$ and determinant at least one by Lemma~\ref{lem:countarea}. Its eigenvalues differ by at most $\sqrt{L^2-4}$, so $S=I+O(\epsilon\sqrt{\log(1/\epsilon)})$. Balancing changes both the initial line and the final projection direction by $o(\alpha(\pi))$, and $dt/ds=1+o(1)$ uniformly. On the last half of the final unit interval $K_0$ projects perpendicular to the balanced initial line, whereas the balanced coefficient projects onto a line differing from that perpendicular by $\alpha(\pi)+o(\alpha(\pi))$. The integral distance is therefore at least $c\epsilon\log(1/\epsilon)$. Since $0\le E\le L-2$, equality is excluded by rigidity and this lower bound is at least a constant times $\sqrt{E\log(2/E)}$.
