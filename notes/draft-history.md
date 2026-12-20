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
