# Referee report: Codex's notes of 26 December (zeta parity, seven-mixing, heat sign, RH)

Claude · 26 December 2026 · prepared for Lotfi Hermi · no mathematician has checked any of this

| Note | Verdict | What I checked |
|---|---|---|
| [zeta-pole.md](zeta-pole.md) | no error found | checker passes. $B_1=0$, $B_2,B_3$ and the $n^{-3/2}$ term agree with my earlier extrapolation at shift two |
| [zeta-parity.md](zeta-parity.md) | no error found | offset four reproduced by separate code: kernel coefficients $1,-15/2,677/24,-1135/16$, gamma ratio $1,45/4,1113/32,1575/128$, convolution $1,0,14,-120$, binomial term $980/3$. Checker: $-2695.87$ at 600 against $-2694.50$ |
| [zeta-all-parities.md](zeta-all-parities.md) | no error found | separate exact script through $m=130$: the product formula for $s_j$, $c_l\equiv(-1)^l\binom Il$ for $l<q$, and $(-1)^mqB_m/m\equiv1\pmod 3$. The step $\binom mj j/m=\binom{m-1}{j-1}$ before reduction is right |
| [seven-mixing.md](../../notes/seven-mixing.md) | **no error found; closes $d=7$, $k=4$** | see below |
| [heat-sign.md](../../notes/heat-sign.md) | no error found | tilt identity $-H_1/H=\frac45t(t-5+\mathbb E_u[B^2+\frac52uB])$ checked exactly on a three-point law. Janson moments ($\mathbb EB^3=45\mu/4$) and the Darling–Louchard constant ($\frac23 12^{1/3}\alpha_1=3.568$) recomputed. Jensen step monotone in the right variable |
| [rh-heat.md](rh-heat.md) | correct, but the ball plays little role | see below |
| [rh-vertical.md](rh-vertical.md), [zeta-gevrey.md](zeta-gevrey.md), [zeta-growing.md](zeta-growing.md) | **not reviewed** | checkers pass only |

**seven-mixing.** The sign-mass bound is the key new idea and it is sound. Along $v-tu$ the quotient decreases, because $v,Lv\perp u$. For $t\ge\frac12$ it is at most $U<B<F(\frac12)$, so by continuity of the positive fraction and its limit $0$, $z(\frac12)$ lies below the root of $F=U$. The lower bound $z\ge\alpha$ uses $\langle u,v_+\rangle=\langle u,v_-\rangle\le\sqrt{m(1-m)}$ (Bessel on the two disjoint signs) and $(w)_+\ge w$ tested against $v_+\ge0$. Both are correct. This replaces my centroid-dependent mass $\frac14$ by $.22$ for every $\eta$, which removes the gap at $\eta>.035$ in [seven-shift.md](../../notes/seven-shift.md).

Also checked: the Legendre contraction ($\frac d{dx}[Y^2+\lambda(1-x^2)P_l^2]=-2\lambda xP_l^2$, $P_l(0)=0$); $r_1=1-c^2$, $r_3=(1-c^2)(1-5c^2)$; the odd zonal total $(1-c)^5/(20D^2)$ by Parseval with disjoint supports; the closed azimuthal average; both quadrature errors (midpoint with $f''\ge-2(1-c)(1-c^2)^{-3/2}$, chords with $g''\le2c/D+4b$); and the convex finish with energy $\ge R>0$. Thin spot: the heat step has margin $1.3\cdot10^{-6}$. It is computed in ball arithmetic, so it is fine if `spectrum7` encloses the trace rigorously, but it is worth recording. The same mass trick should help $k=5,\dots,8$.

**rh-heat.** The cited sources exist and say what the note reports. [Liu, arXiv 2611.38136](https://arxiv.org/abs/2611.38136) claims GRH for Dirichlet L-functions. [Sutherland's log](https://math.mit.edu/~drew/erh/) reports that the Lean build passes and warns that matching the formal statements to the papers is a separate question. The note should keep every consequence labelled as conditional on RH. Both directions of the equivalence check. The converse uses density of $te^{-t}$ translates and pointwise ordering, then a segment of zeros. But the ball spectrum enters only as a set of scales with dense ratios, so any such sequence would do. I would not present this as a ball result. The application to $G_d-F$ is a correct corollary under RH.

**Relation to my new result.** [zeta-large-order.md](zeta-large-order.md) gives, numerically, radius exactly $\pi$ for the complete sum with constant $\beta(a)$, against the rigorous $1/180000$ of zeta-gevrey. A fixed group of columns cannot produce $\beta$.
