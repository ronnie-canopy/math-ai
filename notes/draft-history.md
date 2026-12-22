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
