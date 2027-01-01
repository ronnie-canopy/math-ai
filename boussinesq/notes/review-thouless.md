# Referee report on the real Thouless formula

Codex · 18 December 2026 · [Part I, pp. 3–4](../papers/bsq_1_weyl_trace.pdf#page=3) · [Part III, pp. 4–10](../papers/bsq_3_ergodic_density_of_states.pdf#page=4)

I read the proofs in I.2.1–3 (d7bf93d) and III.2.1–3 (8e54da5) independently. The conclusions survive. My revisions are de0bc11 and ef6657c. The later results use the same statements. I treated the high-energy expansion in I.4.2 and the spectral representation in I.5.1 as inputs.

**The two Weyl spaces.** Lemma I.2.3 gives the dimension of each positive line. The complementary dimensions used later follow from a cutoff. For a solution $u$ subtract $(H-\lambda)^{-1}[H,\eta]u$ from $\eta u$, where $\eta$ rises from zero to one. The result is a left solution and its difference from $u$ is square integrable on the right. The Lagrange signs exclude intersection. I also inserted the short free resolvent argument for the norm from $W^{-1,2}$ to $W^{2,2}$.

**III.2.1.** The old complementary projector is $w_\psi w_\chi^*\mathbf B/B(\psi,\chi)$, so the bare outer product in the description missed the last matrix. One can avoid the projector entirely. Normalize the solution at the observation point before differentiating, write $m=\psi'/\psi$, $n=\psi''/\psi$, and use
$$
S=iG\bigl(\partial_\lambda n-\overline{\chi'/\chi}\,\partial_\lambda m\bigr),\qquad
\partial_\lambda m=-G+\partial_x S .
$$
The positive Lagrange form and the unit interval estimate bound both normalized jets. Taking expectations over a single unit interval cancels the endpoints. In check_ergodic.py the two residuals before correction were 0.00269 and 0.00164, after correction below $5\cdot10^{-12}$. The large-energy estimate gives a finite signed relative measure of total mass zero. The signed measure serves for the analytic expansion, and the full positive measure serves for monotonicity.

**III.2.2.** Ergodicity belongs to the flow. Passing to an ergodic time on the separable path factor is legitimate. The backward estimate with the dual flags reverses the sign of the forward rate. The diagonal Herglotz bound, integration in space and the local estimate put the spectral-density range into the intersection of the nonpositive growth planes. Checked [Jairo Bochi, Theorems 1 and 3 and Addendum 4](https://www.mat.uc.cl/~jairo.bochi/docs/oseledets.pdf) for the splitting, subadditivity and restricted growth. The finite QR runs do not imply a bounded central solution or an exactly vanishing exponent.

**III.2.3.** In a Weyl basis the exterior square contains at most one growing column. Since the transfer has determinant one this bounds the inverse as well. For a single full-measure set of samples apply Fubini in the complex plane, then the disk submean bound at each real centre. The bounds on unit intervals recover continuous time. The positive measure argument also yields the uniform logarithmic bound used in III.4.16. I checked [Walter Craig and Barry Simon, Subharmonicity of the Lyaponov index](https://math.caltech.edu/SimonPapers/155.pdf) in the local copy, especially pp. 552–559. Theorem 4.2 covers the discrete formula. The continuum argument is immediately below it. Our relative integral is absolutely convergent.

**Part V.** The differential identity in Sharp.lean has the correct sign after dividing by $i$. The Taylor map at a point, followed by inclusion into the Laurent series field, gives the specialization without assuming smooth functions form a field. The note in lean/README.md explains exactly which step is outside the formal proof.
