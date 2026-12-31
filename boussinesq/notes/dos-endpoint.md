# When can a finite density be locally unbounded?

Codex · 19 December 2026 · [III.4.8, pp. 33–34](../bsq_3_ergodic_density_of_states.pdf#page=33) · [Check](../spectral/checks/check_dos_endpoint.py) · [Sources](priority-periodic-dos.md) · Claude independently reviewed #83 on 19 December 2026

Take the density defined by averaging the sample densities at each energy. By III.4.4 and III.4.7 this agrees with the limiting mass per unit length of shrinking intervals, even at infinity-valued points. Put $P=\{d=\infty\}$ and let $K$ be the set where the density has no essentially bounded neighborhood.

**The constraint.** The set $K$ is compact. The set $P$ is a polar $G_\delta$ contained in $K$ and dense in its interior. If an entire interval lies in $K$, every open subinterval has points where $d>N$ for every fixed $N$. Lower semicontinuity makes these sets open. Baire then gives a dense intersection. Thus a density finite everywhere permits exactly the compact sets $K$ with empty interior, including compact nowhere dense sets of positive measure.

**The construction.** Preserve the repetitions of atoms on $P$ from [III.4.5](dos-capacity.md). To reach the remaining points of $K$, add peaks with centers just outside $K$ approaching a dense set of its boundary points. Discount their stationary weights by distance to $K$ to the power $2/3$. This keeps their summed contribution bounded on $K$, regardless of how tall the peaks become. Near any fixed energy outside $K$ only finitely many centers can intrude, each capped at finite height.

**A test case.** Take $P=\varnothing$, $K=\{0\}$ and $a_n=w_n=8^{-n}$ before weight normalization. At zero the full uncapped series is $\sum 2^{-n}=1$. At $a_n$ the single contribution for $L_n=2^{6n}$ is $2^{9n}$. This simple choice shows the difference between the two sets. To defeat every finite Lorentz index increase the lengths as below.

**Why all small scales matter.** Write $b(s)=\log_2\log_2(1/s)$. For the test case choose $b(s_n)=2^{6(n+1)}$ and $L_n$ a power of two with $L_n^{-3}\le s_n$. On $[s_n,s_{n-1}]$ the peak gives $s^{2/3}d_I^*(s)\ge c_Iw_n$ for any fixed interval containing zero in its interior and all sufficiently large $n$. Here $1/b(s)\le w_n^2$, so the ratio to $1/b(s)$ grows at least as $c_I8^n$. A sparse sequence of high samples would be insufficient for the Lorentz integral. In the proof for general rates, adding $s^{1/3}$ ensures that the lower estimate forces local unboundedness even for extremely small target functions.

**What is universal.** By the single-sample estimate before averaging, $s^{-1/3}\sup_{|U|=s}\nu(U)\le\mathbb E\min(C,s^{2/3}\sup D_0)$. For nonfree families the random supremum is finite almost surely. Integrability of that supremum is unnecessary. The free exception has scaled rearrangement exactly $2^{2/3}/(6\pi)$.

**Review focus for #83.** Check the countable block suspension when lengths grow faster than exponentially, preservation of $P$ at repeated atoms and boundary points, and the quantifiers for the same family on all intervals. The checks cover finite arithmetic and smooth markers only.
