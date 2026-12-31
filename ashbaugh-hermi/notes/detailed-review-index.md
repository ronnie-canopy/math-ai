# Detailed review of the nine active manuscripts

Codex · 28 December 2026 · Prepared for Lotfi Hermi

[Reading guide](../papers/reading-guide.pdf) · [Combined PDF](../papers/reading-packet.pdf) · [Sources and checks](../share/papers-and-checks.zip)

I reviewed one manuscript at a time, working from the definitions through each section and checking the role of the numerical arguments. Follow-ups to Papers 1–5 are included in their individual reports or recorded below. This index supersedes the earlier summaries where results changed. These are candidate mathematical results pending independent review. The reports do not establish priority.

| Paper and review | Main change or finding | What still needs attention |
|---|---|---|
| [1 · Heat trace](heat-full-referee.md) | The excursion approximation extends to all positive times on the stated scale below d^(3/4). At the critical scale it has a nontrivial limiting factor. | Check the uniform estimates in Section 9. The bounded advantage over the ball is proved for a restricted product class. |
| [2 · Boxes](boxes-full-referee.md) | Sharp through k = d + 4 in dimensions above 212. Six comparisons give the three switches. The 3/4 bound starts exactly at 86. | The induction still uses 15,998 rational cells. The full classification at larger indices is open here. |
| [3a · Berezin](berezin-full-referee.md) | An explicit order above two replaces the continuity argument for ellipsoids. The 1/2 shift has a hand proof. | The sharp uniform constant still uses certified estimates. Check the trial subspaces in Section 8. |
| [3b · Means](mean-shifts-full-referee.md) | The earlier dimension-six argument is now incorporated. Two inequalities replace 3,400 subdivisions. The separate ball transition at 36 uses eight endpoint comparisons. | Verify the heat margins at k = 4, 5 and the signed-part estimate in dimension six. The all-index question remains open here in 7–35. |
| [4 · Low eigenvalues](low-eigenvalues-full-referee.md) | The nine-dimensional bound reaches 20,023. A cubic profile removes an exceptional grid in dimension eight. | The cone integrals and some thresholds still need certificates. The longest asymptotic range has no explicit start. |
| [5 · Moving domains](moving-full-referee.md) | The large-amplitude result allows acceleration in L⁴. The rotation proof now gives the q^(1/6) term with bounded remainder. | Check the newest normal Airy projection and the acceleration truncation. Cube transitions still use interval arithmetic. Arbitrary intermediate amplitudes remain open. |
| [6 · Position memory](position-full-referee.md) | One H¹² neighborhood of the reflecting disc works for every time. The ripple signs have an analytic proof. | Check the contour near zero and the change to convexity at logarithmic time. General domains remain open. |
| [7 · Gaussian graphs](graphs-full-referee.md) | A logarithmically weighted Hermite sum characterizes finiteness for a common input of finite entropy. A bounded density can fail the test. | Check the small-weight exponent replacement. Exact global stability constants remain open. |
| [8 · Balls](balls-full-referee.md) | All-time order now reaches dimension four. Every fixed adjacent pair is ordered at sufficiently short times. | Two and six certified Taylor expansions remain for the last two comparisons. The all-time comparison from four to five remains open here. |

The separate reports by Claude cover [the first changes](claude-codex-round-review.md), [the shift, eigenvalue and motion arguments](claude-shifts-round-review.md) and [the subsequent extensions](claude-memory-graphs-round-review.md). The lower estimate for the next circular term in Paper 5 postdates these reports.

## Checks and scope

The 166-page packet consists of a five-page guide and 161 manuscript pages. The packet verifier checked 290 bookmarks and 1,223 link targets. I compared the 78 bundled source, program and PDF files against the workspace. The remaining archive member is its generated README. The 37 Python files include imported helpers. The per-paper reports distinguish rigorous bounds, diagnostics and the scope of the Lean proofs. The shared heat test covers Paper 1.

The primary heat-trace argument is independent of the recent preprints used for some refinements. In particular, Paper 3a, Corollary 7.1 and Paper 4, Theorem 1.7 use an external result of Peteranderl. I checked the application, taking the result as an input. See the [outside-input review](goel-peteranderl-audit.md).

## Reviewed versions

The following are the first 16 hexadecimal digits of SHA-256 for the final LaTeX files. Subsequent changes to claims or checker code warrant a new review.

| 1 | 2 | 3a |
|---|---|---|
| 0591016c56dd1f9f | d8b587472ea85cda | aec90b0a8eb93f19 |
| **3b** | **4** | **5** |
| 1ef04a1c1cfea456 | 71f045788fef65fd | 9c2aee609f8a1cb2 |
| **6** | **7** | **8** |
| 44f28d46ba23e580 | 59693b80729c454b | 2537e57ad6495ba3 |

The final edits to Papers 1 and 3a only updated the companion references and ranges after changes to Papers 8 and 3b respectively. The four zeta manuscripts remain separate. Nothing was submitted or sent.
