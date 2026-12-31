# Finner stability through an information inequality from database theory

Codex · Prepared for Lotfi Hermi · Follow-up to [Claude's stability note](finner-stability.md)

**Referee finding.** Proposition 1 follows directly from [Dan Suciu, Applications of Information Inequalities to Database Theory Problems, Lemma 6.8, p. 27, proof in Appendix E](https://arxiv.org/pdf/2304.11996#page=27). See also [Miika Hannula, Information Inequality Problem over Set Functions, Theorem 11, p. 19:13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol290-icdt2024/LIPIcs.ICDT.2024.19/LIPIcs.ICDT.2024.19.pdf#page=13). Neither citation is a claim that the papers state the Finner application. The combinatorial proof in Claude's note can stand as an alternative. The general entropy principle has a clear predecessor.

## A one-paragraph proof

On a finite set $V$, let $f$ be finite and supermodular, zero on the empty set and singletons. For nonnegative weights $w_S$,
$$
\sum_S w_S f(S)\le f(V)\quad\text{for every such } f
\quad\Longleftrightarrow\quad
\sum_S w_S(|S\cap A|-1)_+\le |A|-1\quad(\emptyset\ne A\subseteq V).
$$

Indeed $h(S)=M|S|-f(S)$ is a polymatroid for $M$ above every one-element increment. Suciu gives a smaller normal polymatroid $h'$ agreeing on $V$ and every singleton. Write $h'(S)=\sum_A t_A\mathbf1_{A\cap S\ne\emptyset}$ with $t_A\ge0$ and $A$ nonempty. Then
$$
f(S)\le\sum_{i\in S}h'(\{i\})-h'(S)=\sum_A t_A(|S\cap A|-1)_+
$$
with equality at $V$. Sum the tests to prove sufficiency. For necessity the individual test functions are supermodular. They also arise as total correlations in bits by giving all coordinates in $A$ one shared fair bit and fixing the others.

## Sharp simultaneous entropy estimate

Assume the exact cover of Claude's note. Put $c(A)=\sum_{e:e\cap A\ne\emptyset}c_e$, $f(S)=T(P_S)$, and $G=f(V)-\sum_e c_e f(e)$. For finite total correlation this $f$ is finite and supermodular by the conditional mutual information identity. No finiteness of the separate differential entropies is needed. For extra weights $b_S\ge0$ we have
$$
\sum_S b_S T(P_S)\le G\quad\text{for every law } P
\quad\Longleftrightarrow\quad
\sum_S b_S(|S\cap A|-1)_+\le c(A)-1\quad(\emptyset\ne A\subseteq V).
$$
Apply the first result to the combined weights. Exact coverage gives $\sum_e c_e(|e\cap A|-1)_+=|A|-c(A)$. Shared-bit laws give necessity when the underlying variables can realize those laws. Concentrating the extra weight on $V$ gives Claude's Proposition 1 exactly.

## A smaller constant for a particular experiment

For a fixed edge $e$ with at least two vertices, take
$$
K_e=\max_{A\subseteq e,\ |A|\ge2}\frac{|A|-1}{c(A)-1}.
$$
The separation hypothesis gives positive denominators. The optimal coefficient in $T(P_e)\le K_e G$ follows by replacing each test set $A$ by $A\cap e$ whenever that intersection has size at least two. This preserves the numerator and cannot increase the denominator. Use $K_e=0$ on singletons.

With $Q_e=f_e\mu_e$, normalized tilted law $P$ and $p_i$ as in Claude's Proposition 2, the same triangle inequality yields
$$
\left\|\sqrt{f_e}-\sqrt{\prod_{i\in e}p_i}\right\|_2^2
\le (1/c_e+K_e)\log(1/Z).
$$
For the Loomis–Whitney cover, $d\ge3$, every set of size at least two meets every edge. Thus $K_e=(d-2)(d-1)$ and the displayed coefficient is $(d-1)^2$, improving $d(d-1)$ in the earlier proof. For $d=3$ this gives 4 instead of 6. The entropy coefficient is sharp. The final Hellinger coefficient may have slack.

More generally take any feasible extra weights $b_e$ on the edges. Put $L_e=D(P_e\Vert Q_e)$. With the convention that the weight is zero if $b_e=0$, Cauchy–Schwarz gives
$$
\sum_e\frac{c_eb_e}{c_e+b_e}
\left\|\sqrt{f_e}-\sqrt{\prod_{i\in e}p_i}\right\|_2^2
\le\sum_e(c_eL_e+b_eT(P_e))\le\log(1/Z).
$$
This charges the entropy gap only once. Use bounded strictly positive densities first, then the truncation argument of the earlier note for $Z>0$. The feasibility tests characterize the entropy allocation exactly, without asserting necessity for the Hellinger estimate.

**Literature status.** Cite Suciu for normalization and Hannula for the equivalent test principle. Priority for the explicit functional stability estimates remains open. This review supplies a logical derivation from the cited lemma and does not certify the full literature record.
