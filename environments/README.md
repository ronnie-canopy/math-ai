# Sage and Julia for Apple silicon

Moved here from the boussinesq repository on 27 December 2026. Run from the research-kit folder.

    julia --startup-file=no --project=environments/julia environments/verify_transfer.jl
    sh environments/sage.sh environments/verify_periods.py

Julia 1.13.5 has Nemo, Arblib, TaylorModels and IntervalArithmetic. The Julia script tests a constant cubic equation. Its direct series has a scalar tail bound. The TaylorModels comparison returns NG in the installed versions, so use it only as a numerical cross-check.

SageMath 10.10 tests a smooth trigonal quartic. Symmetry and positivity of the period matrix are consistency tests.

## Rebuild on another Mac

Install Julia and micromamba with Homebrew. The explicit Sage file lists 388 conda-forge packages with SHA-256 hashes.

    julia --startup-file=no --project=environments/julia -e 'using Pkg; Pkg.instantiate()'
    export MAMBA_ROOT_PREFIX="$HOME/.local/share/boussinesq-mamba"
    micromamba create -y -n sage -f environments/sage-osx-arm64.txt

If a pinned package is no longer available, resolve a fresh Sage environment from conda-forge and repeat both checks before replacing the file.
