# Renumbering tables

Labels never change. Notes, reviews and handoff entries keep the numbers of their time; use the label, or the tables here, newest first.

**Part IV, Section 6, 1 January 2027 (#447).** RD approved the split. The results on decay and band contact are now a paper of their own, `dispersion_1_band_contact.tex` (cited as Dispersion). Part IV keeps IV.6.1 to IV.6.3. Three results were dropped because later theorems of the same section cover them, except for the exact interval counts of IV.6.15, which stay in [quartic-intervals.md](quartic-intervals.md). The old text is `boussinesq/tex/bsq_4_scattering_embedded.tex` at commit 4bf7ead.

| Before | Now | Label |
|---|---|---|
| IV.6.4 | Dispersion 2.2 | `thm:flatband` |
| IV.6.5 | Dispersion 2.3 | `prop:cubicsign` |
| IV.6.6 | Dispersion 2.1 | `thm:periodicdecay` |
| IV.6.7 | Dispersion 3.1 | `thm:noflatrate` |
| IV.6.8 | Dispersion 3.2 | `thm:uniformdispersion` |
| IV.6.9 | Dispersion 3.3 | `prop:contactsize` |
| IV.6.10 | Dispersion 4.1, and 4.2 for genus one | `thm:contactgenus` |
| IV.6.11 | dropped | `thm:genusfour` |
| IV.6.12 | Dispersion 2.4, cosine family | `thm:globalcontact` |
| IV.6.13 | Dispersion 4.2, genus one | `thm:leastcontact` |
| IV.6.14 | dropped | `thm:allquartic` |
| IV.6.15 | dropped | `cor:quarticintervals` |
| IV.6.16 | Dispersion 4.3 | `cor:quotientcontact` |
| IV.6.17 | Dispersion 5.1 | `thm:twopolecontact` |
| IV.6.18 | Dispersion 5.3 | `thm:rhombiccontact` |
| IV.6.19 | Dispersion 5.2 | `thm:maximalcontact` |
| IV.6.20 | Dispersion 5.4 | `cor:symmetricdata` |
| IV.6.21 | Dispersion 5.5 | `cor:seventhshape` |
| IV.6.22 | Dispersion 5.6 | `thm:seventhprofile` |
| IV.6.23 | Dispersion 5.7 | `cor:seventherror` |
| IV.6.24 | Dispersion 6.1 | `thm:realcurvedecay` |
| IV.6.25 | Dispersion 6.3 | `thm:eleven` |
| IV.6.26 | Dispersion 6.2 | `cor:contactovals` |
| IV.6.27 | Dispersion 7.1 | `thm:fulltwo` |
| IV.6.28 | Dispersion 7.2 | `thm:fullfour` |
| IV.6.29 | Dispersion 7.3 | `cor:fixedperiodsplit` |
| IV.6.30 | Dispersion 7.4 | `thm:slitcontact` |
| IV.6.31 | Dispersion 7.5 | `thm:slitperiods` |

**Paper VI, Section 9, 27 December 2026 (#306).** The four theorems for every phase are one theorem now, placed first. The old proofs are in notes/draft-history.md.

| Before | Now | Label |
|---|---|---|
| VI.9.1 | VI.9.6 | `thm:finitegapvelocity` |
| VI.9.2 | VI.9.1, applications in VI.9.5(a), (b) | `thm:hulltransport` |
| VI.9.3 | VI.9.8 | `thm:rateobstruction` |
| VI.9.4 | VI.9.1 | `thm:continuumhull`, dropped |
| VI.9.5(a), (b), (c) | VI.9.5(c), (d), (e) | `cor:continuumhull` |
| VI.9.6 (remark) | text after VI.9.1 | dropped |
| VI.9.7 | VI.9.1 | `thm:mixedhull`, dropped |
| VI.9.8 | VI.9.1(ii), (iii) | `thm:movinghull`, dropped |
| VI.9.9 | VI.9.7 | `thm:finitegapcontinuum` |
| VI.9.10 | VI.9.9 | `thm:continuumcuts` |
| new | VI.9.2, 9.3, 9.4 | `lem:herglotzlimit`, `lem:hullwaves`, `lem:hullmeans` |

**Paper XII, Section 5, 26 December 2026 (#292).** XII.5.1 was the case of order three of XII.5.2, with a second proof, now in notes/draft-history.md.

| Before | Now | Label |
|---|---|---|
| XII.5.1(i) | XII.5.1(i), (ii) | `thm:dyson`, dropped |
| XII.5.1(ii) | XII.5.1(iii) | `thm:odddyson` |
| XII.5.2 | XII.5.1(i) | `thm:odddyson` |
| XII.5.3 | XII.5.2 | `prop:markovcells` |

**Paper X, Section 4, 26 December 2026 (#290).** The two removal theorems are one theorem now, quoted from the lead paper. The old proofs are in notes/draft-history.md.

| Before | Now | Label |
|---|---|---|
| X.4.1 | X.4.1(i), n = 3 | `thm:purejoin`, dropped |
| X.4.2 | X.4.1 | `thm:pureodd` |
| new | X.4.2 | `prop:localremoval` |

**Split of 26 December 2026.** RD approved ("yes", "reorder and split the papers") after the question whether results that can be attributed to
others allow shorter papers. Part III, Part V and the odd-order paper VII had grown to 42, 68 and 93 pages, and three topics were spread over them.
Each topic now has its own paper with its own introduction and setting: Paper X, `bsq_10_removing_singular_spectrum.tex` (size and removal of the
singular spectrum), Paper XI, `bsq_11_prescribed_multiplicity.tex`, and Paper XII, `bsq_12_cells_zero_energy.tex` (random cells and the spectrum
near zero energy). III, V and VII have 27, 58 and 63 pages. Papers 0 to IX keep their numbers, since notes, reviews and the copies already sent refer to them. Statements and
proofs did not change, apart from cross references and one repetition: `thm:zerolaws` is now a corollary of `thm:prescribed`.

| Before | Now | Label |
|---|---|---|
| III.3.1 | XII.3.1 | `thm:cell` |
| III.3.2 | XII.4.1 | `thm:zerotail` |
| III.3.3 | XII.4.2 | `thm:zerodos` |
| III.3.4 | XII.4.3 | `rem:zerodos` |
| III.3.5 | XII.4.4 | `thm:zerodisorder` |
| III.3.6 | XII.5.1 | `thm:dyson` |
| III.3.7 | XII.6.2 | `thm:zerolaws` |
| III.4.1 | III.3.1 | `thm:plateau` |
| III.4.2 | III.3.2 | `thm:dosdimension` |
| III.4.3 | III.3.3 | `thm:plateaukernel` |
| III.4.4 | III.3.4 | `thm:dospoint` |
| III.4.5 | III.3.5 | `thm:dospolar` |
| III.4.6 | III.3.6 | `cor:velformdos` |
| III.4.7 | III.3.7 | `thm:velgapdos` |
| III.4.8 | III.3.8 | `thm:dosendpoint` |
| III.4.9 | III.3.9 | `thm:dosinterval` |
| III.4.10 | III.3.10 | `thm:doshull` |
| V.2.11 | XI.3.1 | `thm:intervals` |
| V.2.12 | XI.3.2 | `thm:intervalreflection` |
| V.2.13 | XI.3.3 | `thm:periodicintervals` |
| V.2.14 | XI.4.1 | `thm:infiniteintervals` |
| V.2.15 | X.4.1 | `thm:purejoin` |
| V.2.16 | XI.3.4 | `thm:zigzagbound` |
| V.2.17 | XI.4.2 | `prop:intervalmean` |
| VII.3.8 | X.3.1 | `thm:finitecount` |
| VII.3.9 | X.3.2 | `thm:localmass` |
| VII.3.10 | X.3.3 | `thm:criticalmass` |
| VII.3.11 | X.3.4 | `prop:localdims` |
| VII.3.12 | X.4.2 | `thm:pureodd` |
| VII.3.13 | X.5.1 | `cor:onecoefficient` |
| VII.3.14 | X.5.2 | `prop:oddparity` |
| VII.3.15 | X.5.3 | `thm:thirdcriterion` |
| VII.4.13 | XII.5.2 | `thm:odddyson` |
| VII.4.14 | XII.5.3 | `prop:markovcells` |
| VII.4.15 | XII.6.1 | `thm:prescribed` |
| VII.4.16 | XII.6.3 | `cor:formthreshold` |
| VII.4.17 | XII.7.1 | `thm:zeroslope` |
| VII.4.18 | XII.7.2 | `thm:gaptaylor` |
| VII.7.5 | XI.5.1 | `thm:multfunction` |
| VII.7.6 | XI.5.2 | `thm:multeven` |

**Restructure of 2026-12-19 (night).** At RD's request ("fix", after the flow review in
[notes/flow-review.md](flow-review.md)): Part I, Section 6 (theorems of Borg type, the local Borg-Marchenko theorem,
the Weyl fibres and the Weyl response) became Part V, Section 5, since some of its proofs use the double commutation of
Part V; Part III, Section 3 (operators of any odd order) became Section 2 of the odd-order paper (VII), whose title is now
"Self-adjoint differential operators of odd order: trace formulas, absolutely continuous spectrum and ergodic coefficients";
the ergodic remark after I.5.4 was folded into the proof of III.4.6. Sections were split in III (2 ergodic; 3 random cells
and zero energy; 4 density of states), VII (2 bounded smooth coefficients; 3 ergodic multiplicity; 4 density, flux and
velocity; 5 one channel at third order; 6 slopes and speeds), V (4 observation sets, hidden eigenvalues and a sum rule),
VI (9 every phase and rates; the numerical tests moved to the end as Section 10) and Paper 0 (Corollary 9.1 moved to
the end of Section 7; Section 11 ovals and amoeba holes). Script names in proofs moved to closing "Computations" sections.
The files were renamed so that each name has an Arabic number right after `bsq_` (RD: "the file name labelling mixes 0
with i, ii, etc", and "does lax need to be in the file names?"): `bsq_lax_i_weyl_trace` became `bsq_1_weyl_trace`,
and so on to `bsq_vii_odd_order_ergodic`, which became `bsq_7_odd_order`; the names are now `bsq_<number>_<topic>`. Labels did not change. Notes and reviews written before this keep the old numbers; the ledger
rows moved with their review cells. Old and new numbers (from the `.aux` files before and after):

| Old | New | Label |
|---|---|---|
| Corollary P0 9.1 | Corollary P0 7.6 | `cor:divisortrace` |
| Proposition P0 10.6 | Proposition P0 11.1 | `prop:sstar` |
| Proposition P0 10.7 | Proposition P0 11.2 | `prop:patch` |
| Proposition P0 10.8 | Proposition P0 10.6 | `prop:count` |
| Theorem P0 10.9 | Theorem P0 11.3 | `thm:hole` |
| Corollary P0 10.10 | Corollary P0 11.4 | `cor:ovalholes` |
| Lemma P0 10.11 | Lemma P0 11.5 | `lem:pentagon` |
| Theorem P0 10.12 | Theorem P0 11.6 | `thm:missingorders` |
| Section P0 11 | Section P0 12 | `sec:q` |
| Section I.6 | Section V.5 | `sec:unique` |
| Theorem I.6.1 | Theorem V.5.1 | `thm:borg` |
| Theorem I.6.2 | Theorem V.5.2 | `thm:const` |
| Theorem I.6.3 | Theorem V.5.3 | `thm:localbm` |
| Proposition I.6.4 | Proposition V.5.4 | `prop:oneweyl` |
| Theorem I.6.5 | Theorem V.5.5 | `thm:weylfibres` |
| Theorem I.6.6 | Theorem V.5.6 | `thm:weylresponse` |
| (14) of I | (17) of V | `eq:weylresponse` |
| Theorem III.2.7 | Theorem III.3.1 | `thm:cell` |
| Theorem III.2.8 | Theorem III.3.2 | `thm:zerotail` |
| Theorem III.2.9 | Theorem III.3.3 | `thm:zerodos` |
| Remark III.2.10 | Remark III.3.4 | `rem:zerodos` |
| Theorem III.2.11 | Theorem III.4.1 | `thm:plateau` |
| Theorem III.2.12 | Theorem III.4.2 | `thm:dosdimension` |
| Theorem III.2.13 | Theorem III.4.3 | `thm:plateaukernel` |
| Theorem III.2.14 | Theorem III.4.4 | `thm:dospoint` |
| Theorem III.2.15 | Theorem III.4.5 | `thm:dospolar` |
| Corollary III.2.16 | Corollary III.4.6 | `cor:velformdos` |
| Theorem III.2.17 | Theorem III.4.7 | `thm:velgapdos` |
| Theorem III.2.18 | Theorem III.4.8 | `thm:dosendpoint` |
| Section III.3 | Section VII.2 | `sec:odd` |
| Lemma III.3.1 | Lemma VII.2.1 | `lem:odd` |
| Theorem III.3.2 | Theorem VII.2.2 | `thm:odd` |
| Theorem III.3.3 | Theorem VII.2.3 | `thm:oddtrace` |
| Theorem III.3.4 | Theorem VII.2.4 | `thm:acodd` |
| Theorem III.3.5 | Theorem VII.2.5 | `thm:qpac` |
| (13) of III | (1) of VII | `eq:realcost` |
| Theorem V.3.5 | Theorem V.4.1 | `thm:two` |
| Theorem V.3.6 | Theorem V.4.2 | `thm:hidden` |
| Theorem V.3.7 | Theorem V.4.3 | `thm:hiddenmany` |
| Proposition V.3.9 | Proposition V.4.5 | `prop:insertionsum` |
| Section VI.7 | Section VI.10 | `sec:tests` |
| Section VI.8 | Section VI.7 | `sec:continuum` |
| Theorem VI.8.1 | Theorem VI.7.1 | `thm:continuum` |
| Section VI.9 | Section VI.8 | `sec:jacobi` |
| Theorem VI.9.1 | Theorem VI.8.1 | `thm:jacobi` |
| Remark VI.9.2 | Remark VI.8.2 | `rem:readings` |
| Proposition VI.9.3 | Proposition VI.8.3 | `prop:dsjacobi` |
| Theorem VI.9.4 | Theorem VI.9.1 | `thm:finitegapvelocity` |
| Theorem VI.9.5 | Theorem VI.9.2 | `thm:hulltransport` |
| Theorem VI.9.6 | Theorem VI.9.3 | `thm:rateobstruction` |
| (1) of VII | (2) of VII | `eq:normalsum` |
| (2) of VII | (3) of VII | `eq:gasmeasure` |
| Section VII.2 | Section VII.3 | `sec:ergodicodd` |
| Proposition VII.2.1 | Proposition VII.3.1 | `prop:ipodd` |
| Theorem VII.2.2 | Theorem VII.3.2 | `thm:kotaniodd` |
| Lemma VII.2.3 | Lemma VII.3.3 | `lem:rcs` |
| Proposition VII.2.4 | Proposition VII.3.4 | `prop:window` |
| Lemma VII.2.5 | Lemma VII.3.5 | `lem:split` |
| Proposition VII.2.6 | removed 26 December 2026, Remark VII.3.6 in its place | `prop:kstransfer` |
| Lemma VII.2.7 | Lemma VII.3.7 | `lem:sublip` |
| Theorem VII.2.8 | Theorem VII.3.8 | `thm:strip` |
| Corollary VII.2.9 | Corollary VII.3.9 | `cor:center` |
| Theorem VII.2.10 | Theorem VII.4.1 | `thm:meanflux` |
| Corollary VII.2.11 | Corollary VII.4.2 | `cor:greenprofile` |
| Theorem VII.2.12 | Theorem VII.4.3 | `thm:velocity` |
| Corollary VII.2.13 | Corollary VII.5.1 | `cor:cubicdos` |
| Theorem VII.2.14 | Theorem VII.5.2 | `thm:solitondensity` |
| Corollary VII.2.15 | Corollary VII.5.3 | `cor:solitonexponent` |
| Theorem VII.2.16 | Theorem VII.5.4 | `thm:solitonmeasure` |
| Corollary VII.2.17 | Corollary VII.5.5 | `cor:solitondiscontinuity` |
| Theorem VII.2.18 | Theorem VII.5.6 | `thm:solitonslopes` |
| Theorem VII.2.19 | Theorem VII.6.1 | `thm:slopebound` |
| Theorem VII.2.20 | Theorem VII.6.2 | `thm:localizedslopes` |
| (3) of VII | (4) of VII | `eq:solitonjump` |
| (4) of VII | (5) of VII | `eq:slopebound` |

**Split of 2026-12-19.** At RD's request ("split") Section 4 of Part III, ergodic coefficients of odd order (then 36 of
Part III's 76 pages), became Part VII, `bsq_7_odd_order.tex`, with one results section: III.4.k is now VII.2.k for
k = 1, ..., 19, with the same labels. Its equations (5) to (8) of Part III are now VII.(1) to VII.(4): eq:normalsum,
eq:gasmeasure, eq:solitonjump, eq:slopebound; (1) to (4) of Part III are unchanged. File VI stays the velocity note, which is not a Part. Notes, reviews and handoff entries
written before the split keep III.4.k; the README, CLAUDE.md, the check scripts and the review ledger's tables use VII.2.k.
The ledger rows moved with their review cells (tools/ledger.py keys rows by paper and label).

**Split of 25 December 2026.** At RD's request ("yes" to the proposed splits, after "these papers are probably getting
too long"), following Codex's [lean review](lean-review.md): Section 5 of the odd-order paper (one channel at third
order) became Paper VIII, `bsq_8_one_channel.tex`, and Sections 10–11 of Paper 0 (real curves and amoeba holes) became
Paper 0R, `bsq_0r_real_curves.tex`, whose Section 2 restates the conventions and the two theorems of Paper 0 it uses
(environment `citedtheorem`, so the ledger does not count them as new). Labels did not change; cross references go
through `\externaldocument` with prefixes VIII- and R- (P0- from Paper 0R). Ledger tags: VIII and P0R. Part V,
Part IV and a new paper for #136–141 were left for RD to decide. Notes and reviews written before this keep the old
numbers.

| Before | Now | Label |
|---|---|---|
| VII.5.1–5.3 | VIII.2.1–2.3 | `cor:cubicdos`, `thm:solitondensity`, `cor:solitonexponent` |
| VII.5.4–5.6 | VIII.3.1–3.3 | `thm:solitonmeasure`, `cor:solitondiscontinuity`, `thm:solitonslopes` |
| VII.5.7–5.10 | VIII.4.1–4.4 | `prop:collisionmass`, `thm:dyadicgas`, `cor:gasunitary`, `thm:qpembedded` |
| VII.6.1–6.2 | VII.5.1–5.2 | `thm:slopebound`, `thm:localizedslopes` |
| P0 10.1–10.7 | P0R 3.1–3.7 | `thm:real`, `prop:mcurves`, `thm:class`, `prop:conj`, `prop:torus`, `prop:count`, `thm:thetapeaks` |
| P0 11.1–11.6 | P0R 4.1–4.6 | `prop:sstar`, `prop:patch`, `thm:hole`, `cor:ovalholes`, `lem:pentagon`, `thm:missingorders` |
| P0 12.1–12.8 | P0 10.1–10.8 | `thm:rowclosure`, `prop:rowinversion`, `cor:rowrecovery`, `thm:rowkernel`, `thm:rowdefect`, `prop:tracegreen`, `thm:cubicform`, `thm:weierstrass` |
| P0 Section 13 (questions) | P0 Section 11; the real-curve question is Paper 0R, Section 5 | `sec:q`, `sec:qR` |

**Restructure of 26 December 2026.** At RD's request ("if you have concerns about the order of material and paper size and
content, feel free to act"). The point spectra for integrable coefficients were spread over Part IV and the odd-order paper,
which had grown to 52 and 82 pages. They are now Paper IX, `bsq_9_point_spectra.tex` (40 pages). Part IV has 33 pages and Paper VII has 64. Paper VII also
has a new order: multiplicity of the absolutely continuous spectrum has its own section, and commuting operators and
local observations moved to the end. Paper 0R is now the file `bsq_0r_real_curves.tex` (before, `bsq_9_real_curves`), so that
every file number is the number of its paper. Labels, statements and proofs did not change, apart from references and two
half sentences. Ledger rows moved with their review cells. The README, CLAUDE.md, the check
scripts and the ledger tables use the new numbers. Notes, reviews and handoff entries written before this keep the old ones.

| Before | Now | Label |
|---|---|---|
| IV.2.8 | IX.3.2 | `cor:budgets` |
| IV.5.1 | IX.2.1 | `thm:pointspectrum` |
| IV.5.2, 5.3, 5.5, 5.6 | IX.3.1, 3.3, 3.4, 3.5 | `thm:cost`, `thm:clustercost`, `thm:criticalpair`, `thm:criticalbound` |
| IV.5.4, 5.7 | IX.4.1, 4.2 | `thm:pzero`, `thm:infsolitons` |
| VII.2.6–2.9 | VII.7.1–7.4 | `thm:regulararcs`, `thm:oddcommute`, `thm:oddextra`, `thm:oddcount` |
| VII.2.10, 2.11 | VII.3.1, 3.2 | `thm:velessential`, `thm:fluxlimits` |
| VII.2.12–2.14 | VII.3.5–3.7 | `thm:indexchannels`, `thm:systemlimits`, `thm:exitminimum` |
| VII.2.15–2.20 | IX.5.1–5.6 | `thm:oddeigen`, `thm:oddtransfer`, `thm:oddpoint`, `thm:oddmultiplicity`, `thm:oddbudgets`, `thm:oddrealcontrol` |
| VII.2.21–2.24 | IX.6.1–6.4 | `thm:oddgauge`, `prop:oddcone`, `thm:scalarphase`, `cor:scalarlength` |
| VII.2.25, 2.26 | VII.3.3, 3.4 | `thm:rightlimits`, `cor:finitecells` |
| VII.3.k, 4.k, 5.k | VII.4.k, 5.k, 6.k | Sections `sec:ergodicodd`, `sec:flux`, `sec:slopes` |

**Titles and file names of 2026-12-19.** At RD's request the eight papers carry the titles proposed in
[notes/paper-titles.md](paper-titles.md): I to V are "The Boussinesq Lax operator. I." to "V."; paper 0, the
velocity paper (VI) and the odd-order paper (VII) have their own titles, and the text cites VII as "the odd-order paper"
or "a separate paper". The files were renamed to follow the titles (tools/rename_papers.py, which also rewrote the
references in tools, check docstrings and notes; notes/history.md and notes/draft-history.md keep the names of their time):

| Until 2026-12-19 | Now |
|---|---|
| boussinesq_0_curves_green_sigma | bsq_0_green_jacobi_inversion |
| boussinesq_spectral_i | bsq_1_weyl_trace |
| boussinesq_spectral_ii | bsq_2_floquet_three_point |
| boussinesq_spectral_iii | bsq_3_ergodic_density_of_states |
| boussinesq_spectral_iv | bsq_4_scattering_embedded |
| boussinesq_spectral_v | bsq_5_recovery_nonuniqueness |
| boussinesq_spectral_vi_ergodic_velocity | bsq_6_ballistic_transport |
| boussinesq_spectral_vii | bsq_7_odd_order |

LaTeX labels, `\externaldocument` prefixes (I- to VII-), result numbers and the ledger tags (P0, I to V, VII, VEL) did not
change.

**File names of 2026-12-18.** At RD's request the first paper and the velocity note were renamed so that the seven files
sort in reading order: `boussinesq_curves_green_sigma.tex` became `boussinesq_0_curves_green_sigma.tex` ("paper 0"; the
notes before 2026-12-18 call it "paper 1", and tools/deps.py now writes P0 for P1), and `ergodic_velocity.tex` became
`boussinesq_spectral_vi_ergodic_velocity.tex`. Results, labels and numbers did not change. Older notes and handoff
entries keep the old file names.

**Renumbering of 2026-12-17.** Notes and status notes written on 2026-12-16 and 2026-12-17 before the split use the
numbers of Parts I and II on the left. Equations: (1) to (7) of Part I keep their numbers, (8) is II.(1); (1) to (10) of
Part II are IV.(1) to IV.(10), (11) to (22) are V.(1) to V.(12). The first line of the docstring of every spectral
check names the new numbers; further down, older docstrings keep the numbers of their time.

| Old (2026-12-16) | New (2026-12-17) | Label |
|---|---|---|
| Section I.2 | Section I.2 | `sec:sa` |
| Lemma I.2.1 | Lemma I.2.1 | `lem:sa` |
| Lemma I.2.2 | Lemma I.2.2 | `lem:lagrange` |
| Lemma I.2.3 | Lemma I.2.3 | `lem:weyl` |
| Lemma I.2.4 | Lemma I.2.4 | `lem:adj` |
| Lemma I.2.5 | Lemma I.2.5 | `lem:analytic` |
| Theorem I.2.6 | Theorem I.5.1 | `thm:acmult` |
| Section I.4 | Section I.4 | `sec:xi` |
| Lemma I.4.1 | Lemma I.4.1 | `lem:exp` |
| Theorem I.4.2 | Theorem I.4.2 | `thm:boundary` |
| Corollary I.4.3 | Corollary I.4.3 | `cor:xi` |
| Theorem I.4.4 | Theorem I.4.4 | `thm:trace` |
| Theorem I.4.5 | Theorem I.4.5 | `thm:ac` |
| Theorem I.4.6 | Theorem I.4.7 | `thm:higher` |
| Section I.5 | Section II.2 | `sec:fg` |
| Proposition I.5.1 | Proposition II.2.2 | `prop:g1` |
| Proposition I.5.2 | Proposition II.2.1 | `prop:per` |
| Lemma I.5.3 | Lemma II.2.3 | `lem:Q` |
| Proposition I.5.4 | Proposition II.2.4 | `prop:Q` |
| Proposition I.5.5 | Proposition II.2.5 | `prop:conv` |
| Proposition I.5.6 | Proposition II.2.6 | `prop:res` |
| Proposition I.5.7 | Proposition II.4.1 | `prop:avg` |
| Proposition I.5.8 | Proposition II.3.1 | `prop:sheets` |
| Proposition I.5.9 | Proposition II.3.2 | `prop:persheets` |
| Proposition I.5.10 | Proposition II.3.3 | `prop:perres` |
| Proposition I.5.11 | Proposition III.2.1 | `prop:ergodic` |
| Proposition I.5.12 | Proposition III.2.2 | `prop:ip` |
| Proposition I.5.13 | Proposition III.2.3 | `prop:thouless` |
| Theorem I.5.14 | Theorem III.2.4 | `thm:kotani` |
| Theorem I.5.15 | Theorem III.2.5 | `thm:chiral` |
| Corollary I.5.16 | Corollary III.2.6 | `cor:mult3` |
| Lemma I.5.17 | Lemma II.5.1 | `lem:threepoint` |
| Theorem I.5.18 | Theorem II.5.2 | `thm:threepoint` |
| Section I.6 | Section I.6 | `sec:unique` |
| Lemma I.6.1 | Lemma I.4.6 | `lem:d8` |
| Theorem I.6.2 | Theorem I.6.1 | `thm:borg` |
| Theorem I.6.3 | Theorem I.6.2 | `thm:const` |
| Theorem I.6.4 | Theorem I.6.3 | `thm:localbm` |
| Proposition I.6.5 | Proposition I.6.4 | `prop:oneweyl` |
| Proposition I.7.1 | Proposition II.6.1 | `prop:nsa` |
| Section I.8 | Section III.3 | `sec:odd` |
| Lemma I.8.1 | Lemma III.3.1 | `lem:odd` |
| Theorem I.8.2 | Theorem III.3.2 | `thm:odd` |
| Theorem I.8.3 | Theorem III.3.3 | `thm:oddtrace` |
| Theorem I.8.4 | Theorem III.3.4 | `thm:acodd` |
| Proposition I.8.5 | Proposition VII.2.1 | `prop:ipodd` |
| Theorem I.8.6 | Theorem VII.2.2 | `thm:kotaniodd` |
| Lemma I.8.7 | Lemma VII.2.3 | `lem:rcs` |
| Section II.2 | Section IV.2 | `sec:cs` |
| Proposition II.2.1 | Proposition IV.2.1 | `prop:scat` |
| Proposition II.2.2 | Proposition IV.2.2 | `prop:cs` |
| Proposition II.2.3 | Proposition IV.2.3 | `prop:embedded` |
| Theorem II.2.4 | Theorem IV.2.4 | `thm:control` |
| Proposition II.2.5 | Proposition IV.2.5 | `prop:onto` |
| Theorem II.2.6 | Theorem IV.2.6 | `thm:exact` |
| Proposition II.2.7 | Proposition IV.3.1 | `prop:decay` |
| Proposition II.2.8 | Proposition IV.3.2 | `prop:expdecay` |
| Proposition II.2.9 | Proposition IV.4.1 | `prop:count` |
| Proposition II.2.10 | Proposition IV.4.2 | `prop:sumrules` |
| Section II.3 | Section V.2 | `sec:onepoint` |
| Proposition II.3.1 | Proposition V.2.1 | `prop:onepoint` |
| Proposition II.3.2 | Proposition V.2.2 | `prop:genusone` |
| Proposition II.3.3 | Proposition V.2.3 | `prop:divisor` |
| Proposition II.3.4 | Proposition V.2.4 | `prop:soliton` |
| Section II.4 | Section V.3 | `sec:dc` |
| Theorem II.4.1 | Theorem V.3.1 | `thm:transform` |
| Proposition II.4.2 | Proposition V.3.2 | `prop:insert` |
| Proposition II.4.3 | Proposition V.3.3 | `prop:nsolitons` |
| Theorem II.4.4 | Theorem V.3.4 | `thm:background` |

**Renumbering of 2026-12-16** (the single second paper into Parts I and II). The notes below, the older notes in
`CLAUDE.md` and older docstrings use the numbers of the single paper. Sections 1 to 4, 7 and 8 and Propositions 5.1 to
5.7 and 6.1 to 6.3 kept their numbers in Part I (compose with the table above). The others:

| Old | New | Label |
|---|---|---|
| Proposition 5.8 | Proposition II.2.1 | `prop:scat` |
| Proposition 5.9 | Proposition I.5.8 | `prop:sheets` |
| Proposition 5.10 | Proposition I.5.9 | `prop:persheets` |
| Proposition 5.11 | Proposition I.5.10 | `prop:perres` |
| Proposition 5.12 | Proposition II.2.2 | `prop:cs` |
| Proposition 5.13 | Proposition II.2.3 | `prop:embedded` |
| Theorem 5.14 | Theorem II.2.4 | `thm:control` |
| Proposition 5.15 | Proposition II.2.5 | `prop:onto` |
| Theorem 5.16 | Theorem II.2.6 | `thm:exact` |
| Proposition 6.4 | Proposition II.3.1 | `prop:onepoint` |
| Proposition 6.5 | Proposition II.3.2 | `prop:genusone` |
| Proposition 6.6 | Proposition II.3.3 | `prop:divisor` |
| Proposition 6.7 | Proposition II.3.4 | `prop:soliton` |
| Theorem 6.8 | Theorem II.4.1 | `thm:transform` |
| Proposition 6.9 | Proposition II.4.2 | `prop:insert` |
| Proposition 6.10 | Proposition II.4.3 | `prop:nsolitons` |
| Theorem 6.11 | Theorem II.4.4 | `thm:background` |
