# Ballistic transport on strips

The result is now a corollary in Part VII (`cor:stripmotion`, after the center solutions for weights that can vanish), for complex invertible hopping and for matrix Schrödinger operators on the line. A step of a block Jacobi matrix is a first-order system with a weight of rank d, so the proof is a page. The checks are [check_strip_motion.py](../spectral/checks/check_strip_motion.py) and, for the first version, [check_strip_velocity.py](../spectral/checks/check_strip_velocity.py). The motion for quasi-periodic blocks is tested in [check_strip_aperiodic.py](../spectral/checks/check_strip_aperiodic.py).

The first proof (18 December 2026, identity hopping and real symmetric blocks) is in [draft-history.md](draft-history.md), at the end.

Every phase: `thm:oddphase`(iii) in Part VII, for invertible hopping and small quasi-periodic blocks among others. The resolvent asymptotics behind it are tested in [check_hull_channels.py](../spectral/checks/check_hull_channels.py). Codex's [block transport note](block-transport.md) (#312) proves it when stable, central and unstable solutions split uniformly at almost every energy, also with side orbitals, where the full hopping is singular.

Open: every phase without a uniform splitting (the argument of VI.9.2 uses scalar Herglotz functions; for blocks one needs convergence in measure of the boundary values of matrix Herglotz functions where some exponents are positive). Hopping of varying rank. Quantum graphs, where the reduction to blocks depends nonlinearly on the energy.
