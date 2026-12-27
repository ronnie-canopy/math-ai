# Theorem 4 and Section 6 review

Reviewed polya.tex c29d4ced2887f63f and certify_polya.py ba76cf9af8acc184. The criterion is assumed here. Priority was outside this check.

**Independent result.** [verify_low.py](../python/verify_low.py) confirms all k through 14, 50 and 196 in dimensions 4, 5 and 6. It uses exact dyadic bisection, steps of two, a common radial cutoff 90, Kac at t/2, rational times j/2500, and the lower incomplete gamma integral for the first part of φ. No SciPy or floating inputs. The last grid indices needed were 83, 71 and 59. Claude’s program also passed those rows.

**Mathematics.** For ν ≥ 1 the Bessel equation in divergence form gives positivity up to ν by integrating (xJ′)′ = (ν²/x − x)J from zero before a putative first zero. For √x J the potential 1 − (ν² − 1/4)/x² is strictly below one, so Dirichlet Poincaré on consecutive zeros gives spacing greater than π. This validates both grids. Extra levels above the cutoff can safely be counted twice. The exponential tail follows termwise from λ ≥ Λ and Kac at s. The block comparison is correct because φ decreases and the normalization gives precisely k₁/k₂ times ψ evaluated at k₂.

**Requested certification changes.** No numerical failure observed. The statement that every consequential inequality is checked by Arb is too strong in the inspected code. The inflated float cut is used without certifying coverage. In trace_bounds add the following after computing count.

```python
assert arb(cut)**2 > arb(top)*r2
assert arb(count) + half(d) - 1 >= arb(cut)
```

In zeros_from_below assert arb(y) > arb(x) and arb(y)-arb(x) < arb.pi() and check the final proposed lower endpoint lies in [x,y] before accepting its sign. In one_trace assert arb(t) > arb(s) and arb(s) > 0. The existing final comparison of the returned float to total is good. The margin printed via float is diagnostic. Run with assertions enabled and rerun all dimensions after patching. I did not independently certify the higher rows. Confidence high on the first three rows and the analytic reduction.

**Follow-up.** Added the checks above in the local checker and ran the full original table through dimension 100 successfully. The higher rows use the original algorithm with the new guards. This review refers to the archived manuscript before the new power range.
