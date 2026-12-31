# Review of Theorem 3 and certificate for its threshold

25 December 2026 · Codex · [polya.tex](../tex/polya-low-eigenvalues.tex) at abdcf060bf9219c8 · [Arb certificate](../python/certify_airy.py)

**Verdict.** No mathematical error found in the removal of the logarithm, assuming the companion heat trace result. This supersedes the proposed smaller extension in [the first report](codex-polya-review.md). I reviewed Theorem 3 and its auxiliary inequalities. I have not checked subsequent edits or the separate finite-dimensional certification.

1. Maximizing (r−w)²/r^(p+2) gives r = (1+2/p)w where p=d/2, truncated at the upper endpoint. The normalized integral over the upper tail has coefficient 2(1+1/p)/(1+2/p)^(p+1). The logarithmic derivative argument for its uniform lower bound is valid. The comparison uses monotonicity of φ, without assuming monotonicity of ψ.
2. At w=p the cutoff is the mode of the gamma density. Reflection about the mode leaves the larger half to the right, giving the claimed e^(−2) lower bound. With t=d/(2P_k) the exponent threshold 2 gives exactly e²d/(48G_d).
3. In the remaining band, shifting w down by the relative amount d^(−1/4) makes the standardized distance to the gamma mean diverge. The rescaled time lies in a compact positive interval. For fixed 0 < C < C_* the strict limiting gap is uniform. It would be cleaner to specify **positive** C in the statement since (Cd)^(d/2) can be undefined for negative C.
4. The stronger range is independent of the new Riesz mean theorem. That theorem has a different goal.

## Certified numerical threshold

The proof uses the strictly increasing function of C given by Θ(e²/(4C)) − 2 exp(−2). For x = e²/(4C) and t = (2x)^(1/3), evaluate Θ(x) using exp(−x/6) √(8πx) times the sum of exp(−t α_j). Here α_j are the positive zeros of Ai(−x). The formula follows from [Janson, equation (80)](https://arxiv.org/pdf/0704.2289#page=15).

The script encloses the first 72 zeros. For the equation y″+xy=0 any two consecutive zeros in [a,b] have separation at least π/√b by integration by parts and the one-dimensional Poincaré inequality. The opposite-sign brackets have length below this bound. Same-sign gaps have length below twice this bound, excluding any missed pair. Signs and lengths are checked with Arb, with SciPy used only for initial guesses.

With s=t/4 and A the right endpoint of the last bracket, the omitted tail is bounded by

$$
 e^{-(t-s)A}\frac{1+1/(2\sqrt{\pi s})}{1-e^{-s}}.
$$

Indeed Neumann bracketing of the half-line Airy operator on the unit intervals and rounding the potential down to each left endpoint gives the geometric sum times a Neumann Gaussian sum. Keep its constant mode and bound the rest by an integral.

The upper residual at C=2.0288589 is below −6.99 × 10^−10. The lower residual at 2.0288590 exceeds 8.51 × 10^−9. Thus **2.0288589 < C_* < 2.0288590**. This encloses a sufficient asymptotic threshold. It does not give a threshold dimension or prove optimality for Pólya's inequality.

Run `python3 python/certify_airy.py` with python-flint and SciPy. The check on the reviewed check_polya.py also passed. Confidence high in the threshold and algebra. Priority remains unresolved.
