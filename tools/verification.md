# Verification scripts for the Boussinesq and spectral papers

This supplement separates finite certificates from tests of examples.
Run with Python 3.14 and assertions enabled. From the extracted directory run

    python3 -m venv .venv
    .venv/bin/python -m pip install -r requirements.txt
    .venv/bin/python verify_paper.py 2

Replace `2` with a paper identifier from the index below. Use `--help` to list choices.
The runner checks the full checksum manifest before running the selected scripts in separate processes.
It stops at the first failure. A successful run covers only the indexed checks for that paper.
To check the manifest and run individual examples manually, use

    shasum -a 256 -c SHA256SUMS
    (cd checks && ../.venv/bin/python check_conjecture3_certified.py)
    (cd spectral/checks && ../../.venv/bin/python check_weyl_optimal.py)

Run other files the same way from their own directories. Each runs in a fresh process.
A failed assertion or nonzero exit status invalidates the run. Do not use Python's -O option.
The checks require no network access once the packages are installed.

## What to verify

* **0R, real singularities.** The certified script constructs the cycles, encloses continuation and period integrals, checks conjugation on integral cycles and certifies six windings of minus one and eight shifted windings of absolute value one. Allow several minutes. The independent floating-point calculation is only a comparison.
* **II, cosine threshold.** The rational part of check_cosine_threshold.py encloses the threshold at unit coefficient. Floating-point band plots or samples cannot certify the threshold.
* **V, inverse data.** check_divisor_slopes.py encloses the slopes by ball arithmetic. check_divisor_loop.py checks polynomial root counts. check_weyl_optimal.py verifies the interval inequalities for the bandwidth in the half-line construction. check_background.py illustrates soliton separation by numerical integration.
* **IV, VI and VII.** For IV.4.1(i), check_eigen_count.py encloses the constants and tests finite examples. The construction in (ii) has separate examples in check_eigen_tree.py. The propagation scripts test specific examples. They do not justify any passage to infinite time or all phases.

The index lists entry points. Additional Python files supply their local imports. Package versions are the ones used when assembling the archive. No claim of identical floating-point output on other machines is made.

| Paper | Script |
|---|---|
