# Poltoratski, Korotyaev and Yurko in the Boussinesq project

24 December 2026 · Codex · #119 · Selected primary sources and two proposed deductions for review. The deductions below are project arguments. Priority is open.

## 1. Poltoratski and Part I — detecting the singular spectral line

[Poltoratski, Annals of Mathematics 199 (2024), 741–793](https://annals.math.princeton.edu/2024/199-2/p04) uses resonances and meromorphic inner functions for a Dirac scattering problem. The pointwise convergence theorem there cannot simply be applied to the cubic transfer. [Makarov and Poltoratski, Etudes II, §§2.7–2.9](https://arxiv.org/pdf/2509.10699#page=7) recover canonical Hamiltonians from reproducing kernels under Paley–Wiener hypotheses. [Makarov, Poltoratski and Zhang, §2](https://arxiv.org/pdf/2603.13586#page=8) give a broader account of the sampling assumptions. An important obstruction here is that the height parameter in cubic growth is of order $|E|^{1/3}$. A Paley–Wiener identification in the energy variable needs proof.

For the second-order precedent see [Simon, On a theorem of Kac and Gilbert, §5, Theorem 5.2](https://arxiv.org/pdf/math/0405110#page=5). For the whole-line Schrödinger operator with locally integrable real potential and both ends limit point, the proof compares the resolvent to the direct sum with a Dirichlet cut by a rank-one difference and invokes Theorem 4.2. The odd-order argument below uses flux compression and does not require that half-line decomposition.

The immediately useful idea is normalization by a scalar spectral measure. See [Jakšić and Last on Poltoratski's ratio theorem](https://doi.org/10.1016/j.jfa.2003.09.014). For our positive Poisson matrices elementary differentiation suffices. The full Cauchy-transform theorem would also recover the entries by taking ratios of the transforms of the finite measures restricted to a bounded window.

**Proposed statement.** Under Part I, thm:acmult, the singular spectral subspace, when nonzero, has multiplicity one. At almost every energy for its trace measure the two Weyl lines converge vertically to the same null line. Its orthogonal projector is the normalized singular jet density.

**Spectral representation.** Anchor ordinary jets at zero, $Tf=(f,f',f'')(0)$. For the spectral projection $P_J$ of a bounded window let $A=TP_J$ and $M(S)=AP_S A^*$ for $S\subset J$. The graph norm controls jet evaluation. These definitions agree on overlaps and $\int(1+t^2)^{-1}d\operatorname{tr}M(t)<\infty$ by boundedness of $T(H-i)^{-1}$. The three columns of $A^*$ are cyclic together on $J$. Indeed if $f=P_J f$ is orthogonal to every $P_S A^*c$, then $TH^n f=0$ for all $n\ge0$. The sequence of jets of $H^n f$ in the spatial variable satisfies the companion system with the spectral parameter replaced by the forward shift on this sequence. Give it norm $\sup_n R^{-n}|v_n|$, $R>1+\sup_J|t|$. Local uniform graph norm bounds on evaluations give a bounded sequence with uniformly vanishing weighted tail. The shift has norm at most $R$, so the integral equation and Gronwall force zero jets everywhere. Thus $f=0$. Mapping step functions $\mathbf1_S c$ to $P_S A^*c$ gives the spectral model with matrix measure $M$ and multiplicity $\operatorname{rank}(dM/d\tau)$ for $\tau=\operatorname{tr}M$.

**Boundary density.** Write $K=\mathcal K(E+iy)$ from Part I. At every positive height,
\[
 K=\int\frac{y\,dM(t)}{(t-E)^2+y^2}
   =\tfrac12\left(\frac{vu^*}{u^*Bv}+\frac{uv^*}{v^*Bu}-B^{-1}\right).
\]
For the first equality take the two variable jets of $\operatorname{Im}R=yRR^*$ at the anchor. The mixed jets through order two in each variable are continuous by norm continuity of jet evaluation composed with the resolvent. For the second take the limits from opposite sides of the kernel in I. The jump term contributes $-B^{-1}/2$ as in the [projection note](openai-math-methods.md). No boundary limit has been taken yet.

At $\tau_s$-almost every $E$ the symmetric derivative $\tau((E-y,E+y))/(2y)$ tends to infinity. Hence $\operatorname{tr}K\to\infty$, and $K/\operatorname{tr}K\to D=dM/d\tau(E)$. Indeed at a differentiation point for $D$ the variation of $M-D(E)\tau$ on every sufficiently small centered interval is bounded by $\epsilon$ times its $\tau$ mass. Layer cake for the decreasing Poisson kernel gives the same relative error locally. The part outside any fixed neighborhood is $O_E(y)$ by weighted integrability.

**Rank and lines.** On the Euclidean orthogonal complement of $v$ the form of $K$ is exactly $-B^{-1}/2$. Thus at most one eigenvalue can exceed $\|B^{-1}\|/2$ by the min–max principle. The positive trace-one limit $D$ has rank one. Along any convergent subsequence of the projective lines, the compression of $D$ to the orthogonal complement of the limiting $v$ is zero. Positivity identifies its range with that line. The same argument applies to $u$. Finally $\operatorname{tr}(BK)=-1/2$ gives $\operatorname{tr}(BD)=0$. This proves the claim and includes singular continuous measures. Coincidence of null lines at a particular energy alone is not a converse. [Exact check](../spectral/checks/check_singular_rank.py) covers the compression identity and a converging model only.

**Further question for VII.** In order $2m+1$ a corresponding imaginary jet matrix that is a uniformly bounded term plus the Hermitian part of a rank $m$ matrix would give singular multiplicity at most $m$. Verify the positive-height kernel and cyclicity in the precise coefficient class of VII before claiming this.

## 2. Korotyaev, Yurko and the two determinants of Part II

[Badanin and Korotyaev, Theorems 1.1–1.3](https://arxiv.org/pdf/2601.06683#page=6) use three-point eigenvalues and norming data to obtain an analytic bijection onto the image near zero. The real good-Boussinesq expression has a different reality convention from our selfadjoint one. See also [their three-point paper](https://arxiv.org/abs/1903.07411) and the existing constant-coefficient comparison in II. For IV, [Korotyaev, §§1 and 6.1](https://arxiv.org/pdf/1605.01842) studies Fredholm determinants and resonance counts. A count for fixed support and increasing spectral radius does not settle the small prescribed-energy cost with growing support. The no-eigenvalue assertion near his Theorem 1.1 is already discussed in IV. The sector interior and its real boundary must be distinguished.

[Yurko, Theorem 2, printed pp. 420–421](https://www.mathnet.ru/eng/sm1304) ([local copy, PDF pp. 8–9](../literature/requested_1219/yurko1992/yurko1992.pdf#page=8)) obtains half-line uniqueness from the full Weyl matrix. Equality cancels the meromorphic factors in the comparison matrix. An entire-function bound and Liouville then identify the fundamental systems. Compare the [book, Theorem 2.1.2 and §2.3.7](../literature/requested_1219/yurko_book/yurko2002.pdf). This leaves room for Part V's nonuniqueness with a single fixed linear combination of ratios. The even-order reduction in the book is not a cubic argument.

The closest match is [Bondarenko, Theorem 1.2 and Corollary 2.2](https://arxiv.org/pdf/2606.18757#page=2), using the Weyl–Yurko matrix. In her equation (1.1) substitute $p_{\rm B}=q_1/2$, $q_{\rm B}=p$, $\lambda_{\rm B}=-iE$. For our smooth real periodic coefficients her two spectral lists, counted with multiplicities, are the zeros in $E$ of
\[
               m_{13}(E,x),\qquad \mathfrak D(E,x)
\]
after the indicated rotation. The first is the solution with initial jet $e_3$ evaluated one period later. The second is precisely II's three-point determinant. The factorization $\mathcal N=\mathfrak D\mathfrak D^\#$ in II does not label the two factors. Do not replace the three-point list by the zeros of $\mathcal N$ without a splitting argument.

**A sufficient condition in the project's variables.** If $m_{13}$ has no real zero, both lists together determine the coefficients with the origin fixed. Indeed let $u$ have initial jet $e_3$ with $u(x+1)=0$. Integration of the flux gives
\[
       2\operatorname{Im} E\int_x^{x+1}|u|^2=-|u'(x+1)|^2 .
\]
Thus all the first-list values of $\lambda_{\rm B}$ have strictly negative real part in this case, sufficient for the separation hypothesis of Bondarenko's Theorem 1.2. This uses only the sufficient half-plane condition.

**A checkable coefficient bound.** The condition follows if $\int_x^{x+1}(q_1)_+\le16$. More generally on length $L$ require $L\int(q_1)_+\le16$. At a real zero the endpoint derivative also vanishes. The flux is identically zero. On a nonzero component of the solution write $u=f^2e^{i\theta}$. Then $4f''\ge-(q_1)_+ f$. Dirichlet Green comparison as in IV.5.3 gives $16\le |I|\int_I(q_1)_+$ on that component. Equality would require the positive mass to be supported at the midpoint, impossible for an integrable density. Hence the strict reverse bound is necessary for any such zero. This gives a sufficient uniqueness corollary for Part II without a smallness assumption on $p$.

**What fails at the threshold of separation?** A real zero is equivalent to transfer of $[e_3]$ to itself. In jet coordinates this gives $m_{13}=m_{23}=0$ and flux preservation gives $m_{12}=0$. Consequently $\mathfrak D$ has at least a double zero there, since both first-row off-diagonal entries of $M^2$ vanish as well. In contrast $m_{13}$ is simple there. Differentiating the solution in $E$ and pairing with the original one gives $\overline{u''(x+1)}\,\partial_E m_{13}=-i\int |u|^2$. The [critical pair](critical-gap.md) supplies an interval with two real zeros for constant coefficients, at the two interior energies $\pm20$ on length $2\pi/3$ with $q_1=21,p=0$.

**Open question.** At these common zeros, which extra data restore the inverse proof? Check the principal parts lost in the reconstruction of the Weyl–Yurko matrix before claiming that a derivative or a norming constant suffices. Failure of a sufficient hypothesis does not establish nonuniqueness.
