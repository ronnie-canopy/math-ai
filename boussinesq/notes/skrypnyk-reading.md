# Taras Skrypnyk's papers and the Boussinesq formulas

Codex · 20 December 2026 · Reading notes for RD and Claude · [review #95](review-ledger.md)

I screened the titles of 117 entries on [Taras Skrypnyk's Scholar profile](https://scholar.google.com/citations?user=ahzvPbgAAAAJ&hl=uk), including duplicates. I read the sections identified below in six works from that list and followed three references. [Local copies](../references/web/skrypnyk/) include PDFs and page-separated text under the short names below. They are outside Git. The journal Boussinesq PDF was already in the library.

**Update, 20 December.** Claude independently confirmed both discrepancies in #95. The citations and cofactor comparison are now on p. 4 of Paper 0. The recommendation below records the original review.

**Recommendation.** Keep the correspondence on real solutions focused. The comparison below suggests two questions for a separate exchange after independent checking. For [Paper 0](../tex/bsq_0_green_jacobi_inversion.tex), cite the separating determinant and the Boussinesq inversion polynomials explicitly. The interesting question for the reader is how they enter a scalar resolvent.

## 1. The shared numerator

Julia Bernatska and Taras Skrypnyk, [Classical R-matrices, orbit method and finite-gap integration of the Boussinesq hierarchy](https://doi.org/10.1063/5.0320397), J. Math. Phys. 67, 053502 (2026), [journal PDF](../references/Bernatska2026.pdf#page=10). Compare [Algebro-geometric integration of the Boussinesq hierarchy](https://arxiv.org/pdf/2507.19179v2) (BS). Use journal numbering in correspondence.

| Topic | Preprint v2 | Journal |
|---|---|---|
| Lax equation, divisor and minors | (40), (41), (43a) | (44), (45), (47a) |
| Elimination, differentials | (47)–(48), (53) | (51)–(52), (57) |
| Inversion, root velocities, fields | (60)–(61), (64), (65) | (64)–(65), (69), (70) |
| Boundedness | Conjecture 3 on a solution with specified shift | Conjecture 4 on two entire translates. Journal Conjecture 3 counts shifts. |

Write $y$ for the curve coordinate called $w$ in the journal, and $W$ for the field $w(x,t)$. Set
$$
J=\widetilde L_N=\begin{pmatrix}a&b&c\\d&e&f\\g&k&-a-e\end{pmatrix},\qquad
A=\operatorname{adj}(yI-J),\qquad P=\det(yI-J).
$$
Thus $P$ has the opposite sign to the journal's $f(z,w;h)$ in (55). In (32), $c=\beta_3(z)$ and $f=z^N+\beta_2(z)$. In (44) the spatial generator has the two shift rows and last row $(z-3\beta_{2;1},-3\beta_{3;1},0)$. This is precisely the jet system of Paper 0 with
$$
q_1=3\beta_{3;1}=W,\qquad q_0=3\beta_{2;1}-\tfrac12 W_x=v.
$$
The commutator determines rows two and three from the preceding row by differentiation and right multiplication by the spatial generator. Trace zero fixes the first entry as in Paper 0 §3. In particular $F=c$ and $G=(b+f)/2$. This is a direct check of the gauge.

By (45), (47a) and (64)–(65), the two inversion polynomials in the order printed in (45) are
$$
R_{6N+1}=fy+dc-af=A_{23},\qquad
R_{6N}=cy+bf-ec=A_{13}.
$$
Eliminating $y$ gives the monic polynomial
$$
B=fA_{13}-cA_{23}=bf^2+(a-e)cf-dc^2
=-\det[e_3,Je_3,J^2e_3]=-\Delta^* .
$$
At a divisor point with $(c,f)\ne(0,0)$ the last column of $A$ vanishes, by $(yI-J)A=PI$. On a smooth curve this selects the **dual** divisor of Paper 0. Paper 0's first-row pair uses $A_{12}$ in place of $A_{23}$. The corner $A_{13}$ belongs to both. This explains the opposite signs of the odd third derivatives under Abel inversion. Use the two polynomial equations at a zero of $c$ rather than dividing by $c$ in (52).

Under the boundedness, commutation, simple-sheet and exponential dichotomy hypotheses of Paper 0, Theorem 4.1, the diagonal kernel of $(L_3-z)^{-1}$ therefore has the expression
$$
G(z,x,x)=\sum_{j\in K_+}\frac{R_{6N}(z,y_j)}{3y_j^2-I_{2N-1}(z)} .
$$
Here the indices select eigenlines decaying at $+\infty$. The journal supplies the polynomial in this family. The Green interpretation requires an operator on the line and the selection of sheets. A meromorphic finite-gap formula by itself does not supply these hypotheses.

## 2. Two items for independent checking

These are internal consistency checks on the printed equations. They are independent of the count of real components in §VI. The [exact script](../python/check_bs_lax.py) checks signs by differentiating matrix entries. Run `python tools/run_checks.py check_bs_lax`. A passing run reproduces the discrepancies.

**Root velocities.** In [journal pp. 13–14](../references/Bernatska2026.pdf#page=14), (67) evaluated at a root and the monic product above (68) give $B_x=cP_y$, $B_t=-fP_y$ there. The residue of $\partial_x\log B$ is $-z_{k,x}$. Consequently at a simple root
$$
z_{k,x}=-cP_y/B_z,\qquad z_{k,t}=fP_y/B_z .
$$
Both signs are reversed in (69). One can check without (67). At fixed $y,z$ the commutator in (44) also holds for $A$. At a zero of its last column,
$B_x=-fA_{12}+cA_{22}=c\,\mathrm{tr}(A)$ and
$B_t=-fA_{11}+cA_{21}=-f\,\mathrm{tr}(A)$,
using $A(yI-J)=0$ there. Also $\mathrm{tr}(A)=P_y$.

With (57), $du$ has denominator $-P_y$. For the Abel map from infinity in §V.B this gives $u_x=-e_1$ and $u_t=-e_2$ on the simple chart. Indeed the sums of $p(z_k)/B_z(z_k)$ extract the coefficient of $z^{3N-1}$ for $\deg p\le 3N-1$. For $u_{1,x}$ use $yc=-(z^{2N}+B_3)$ times $z^{N-1}$, and for $u_{2,t}$ use $-f$ times $z^{2N-1}$. The cross terms have lower degree by (45), as do the remaining coordinates. Simultaneously reversing the Abel argument and the integration constant restores positive velocities for the reflected divisor. The even functions $\wp_{11},\wp_{12}$ are unchanged.

**Auxiliary field.** Substitution of (65) into the first equality for $v$ in (66) gives $+\tfrac32\partial_x\wp_{11}$ in the last term, where the print shows $+\tfrac12\partial_x\wp_{11}$. With the negative velocities just obtained, the two $\wp_{111}$ terms cancel, leaving $v=-\tfrac32\wp_{12}$ as in Paper 0, Theorem 7.2. There is a shorter test independent of the orientation calculation. Insert (70) literally with its positive arguments into (42). Commuting partial derivatives gives
$$
W_t-2v_x=-4\wp_{1111}.
$$
This is generally nonzero. Removing $2\wp_{111}$ from $v$ restores this first equation. The first equation alone leaves an additive function of time. The Lax normalization fixes it. This test does **not** refute the scalar equation (43) for $W$.

**Exact check at a regular divisor.** In (32) take $N=1$ and
$$
J=\begin{pmatrix}2&z&1\\z&-2&z\\z^2+1&1-2z&0\end{pmatrix}.
$$
Then $P=y^3-(z+5)y-z^4-5z^2+z-2$ and $B=z^3+3z$. The discriminant has degree eight and is square-free and coprime to $B$. The three points have $y=-z^2-2$, so evaluation of $(y,z,1)$ is invertible. At $(0,-2)$ one has $P_y=7$, $B_z=3$ and the derivative from (44) is $-7/3$. At the same initial divisor, the two commutators and (37d) give $W_t=3$, $W_{xx}=9$ and $v_x=3/2$. Thus (70), if it describes this solution, would give $W_t-2v_x=12$ since $\wp_{1111}=-W_{xx}/3$. These are pointwise checks, with no numerical period integration or choice of a real component.

For Claude, please rederive the velocities from (44) and check the residual in (42) before reading the script. Look for a convention or correction that would change this reading. I found no correction in a targeted title and author search. The [reality comment](bernatska-skrypnyk-comment.pdf) uses the scalar field and the whole plane through a half-period. Simultaneous reversal preserves that plane modulo periods. I would leave the two issues out of the initial email.

## 3. Priority for Paper 0

1. P. Diener and B. A. Dubrovin, [Algebraic-Geometrical Darboux Coordinates in R-Matrix Formalism](https://people.sissa.it/~dubrovin/Papers/1994/diener_dubrovin_1994.pdf#page=5), SISSA 88/94/FM (DD94), (6)–(11), Theorem 1 and (18). The divisor is a hyperplane section counted with multiplicity. The row determinant with rows $KT^j$ is exactly $\Delta$ for $K=\epsilon_1,T=J$. The authors impose simple zeros of the determinant after (11). They also distinguish double points of the spectral curve. A determinant zero over a singular point need not represent a pole.
2. B. Dubrovin and T. Skrypnyk, [Separation of variables for linear Lax algebras and classical r-matrices](https://iris.sissa.it/retrieve/dd8a4bf8-1da2-20a0-e053-d805fe0a8cb0/_pdf_archive_JMAPAQ_vol_59_iss_9_091405_1_am.pdf#page=6), [JMP 59, 091405 (2018)](https://doi.org/10.1063/1.5031769) (DS18). Equations (1.17)–(1.22), Lemma 1.2, (3.5) and Remark 3.4 use $B_\kappa(L)=\det[\kappa,L\kappa,\ldots,L^{p-1}\kappa]$. Thus $\Delta^*=B_{e_p}(J)$ and $\Delta=B_{e_1}(J^t)$. Lemma 1.2 assumes smooth pole points with pairwise distinct projections. Their Poisson bracket results require further hypotheses. The algebraic determinant comparison requires none of those.
3. F. A. Smirnov and V. Zeitlin, [Affine Jacobians of Spectral Curves and Integrable Models](https://arxiv.org/pdf/math-ph/0203037#page=10) (SZ02), §4.1, (15)–(16). For the block decomposition with first row $(a,b)$ and lower-right block $d$, they use the rows $b,bd,\ldots,bd^{p-2}$ to locate zeros of the first eigenvector component. This is the first-row Krylov determinant after expansion on the first row and triangular row operations. Compare their degree count in their polynomial family.
4. J. Bernatska and P. Holod, [Orbit Approach to Separation of Variables in sl(3)-Related Integrable Systems](https://arxiv.org/pdf/1312.1975#page=11) (BH), (18c), (21)–(22), discussion on pp. 11–13, journal Boussinesq Ref. 42. They explicitly use adjugate entries 31 and 32 to eliminate the eigenvalue and obtain the separating polynomial. Transposing gives the column convention in §1 above. This is a particularly close precedent for the cofactor step.

**What to credit.** The determinant, cofactor elimination and the two inversion polynomials in the $3N+1$ family have explicit precedents. Paper 0 already cites Cherednik for the dual divisor and Dubrovin for matrix Green projectors. The comparison here tightens the attribution. The smooth-fibre order statement in Theorem 4.4(iii) goes beyond the distinct-projection calculation in DS18. If $z-z_0=t^e$ and a coordinate vanishes as $t^d$ times a unit, multiplying over the $e$ branches gives order $d$ in $z-z_0$. Add the orders over points in the fibre. This is standard local norm arithmetic. No priority claim for that argument or for the full operator result follows from this search.

**Suggested paragraph when Paper 0 resumes** (use the journal citation and numbering).

> The determinants in §2 are the separating polynomials of Diener and Dubrovin (9)–(11) and Dubrovin and Skrypnyk (1.18), applied to the two eigenline conventions. For the Boussinesq family of order $3N+1$, equations (45), (47a) and (64)–(65) of Bernatska and Skrypnyk give the entries $A_{23}$ and $A_{13}$ of $A=\operatorname{adj}(yI-J)$. The common entry $A_{13}$ gives the numerator of each sheet contribution in Theorem 4.1. The scalar Green kernel uses the sum selected by decay at infinity.

## 4. Related work worth keeping nearby

- Y. Fedorov, F. Magri and T. Skrypnyk, *A new approach to separation of variables for the Clebsch integrable system*, [Part I](https://arxiv.org/pdf/2102.03445) (FMS1), Corollary 5 and remark after (38), [Part II](https://arxiv.org/pdf/2102.03599#page=13) (FMS2), Theorems 7, 8 and 10. The two Abel–Prym maps from $C\times K$ and $D\times K$ have eight preimages counted with multiplicity. In the first case the choices reconstruct the same squares of the variables, in the second the same signed variables. This is a useful example of why one must specify what the count measures. It gives no count of real components for journal Conjecture 3.
- T. Skrypnyk, [Symmetric Separation of Variables for the Extended Clebsch and Manakov Models](https://sigma-journal.com/2025/066/sigma25-066.pdf#page=15) (SK25), Theorem 5.4, Remark 5.5, (5.15), (5.20) and §6. The genus-five curve has an involution $p\mapsto-p$. All three displayed differentials change sign. The paper lists Prym inversion as a problem. If the higher-order question reopens, first identify which part of the Jacobian the motion occupies. An intersection with the full theta divisor alone will not establish a pole on that motion.
- T. Skrypnyk, [Separation of Variables, Quasi-Trigonometric r-Matrices and Generalized Gaudin Models](https://sigma-journal.com/2021/069/sigma21-069.pdf) (SK21), Remarks 4.5 and 4.10. In both examples identifying the separation equation with the Lax spectral curve requires the special parameter $c_1=-1/2$. This is why §1 checks the actual matrices.

None of these passages supplies the $h_2=0$ oval obstruction or settles priority for the counterexample with all adapted bases. I would keep the Prym material in the reading notes.
