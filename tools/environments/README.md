# Optional math environments for Apple silicon

The Air has both environments. These commands run from the repository root.

    julia --startup-file=no --project=tools/environments/julia tools/verify_transfer.jl
    sh tools/sage_local.sh tools/verify_periods.py

Julia 1.13.5 uses the local package cache. The Julia script tests a constant cubic equation. The direct series has a scalar tail bound and checks the interval guarantee flag. The TaylorModels comparison returns NG in the installed versions and serves as a numerical cross-check only. SageMath 10.10 tests a smooth trigonal quartic. Symmetry and positivity of the computed period matrix are consistency tests. Paper 0R has a separate proof.

## Rebuild on a replacement Mac

Start with Julia and micromamba on PATH. Homebrew provides both. The explicit Sage file lists the 388 conda-forge artifacts used on the Air with SHA-256 hashes. Use a fresh target environment and an Apple silicon Mac.

    julia --startup-file=no --project=tools/environments/julia -e 'using Pkg; Pkg.instantiate()'
    export MAMBA_ROOT_PREFIX="$HOME/.local/share/boussinesq-mamba"
    micromamba create -y -n sage -f tools/environments/sage-osx-arm64.txt

Run the two checks above. No shell activation is needed. If a pinned artifact becomes unavailable, resolve a fresh Sage environment from conda-forge and repeat the checks before replacing the file. The existing mini contains no required state for these environments. After a reset verify the new SSH host key locally before using the remote machine.
