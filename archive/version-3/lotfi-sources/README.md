# Dirichlet eigenvalues and the heat trace

Review drafts prepared for Lotfi Hermi, 25 December 2026.
Start with papers/lotfi-review.pdf and papers/heat.pdf. Each paper is also supplied in LaTeX.
These AI-assisted drafts await external mathematical review and priority assessment.

## Reproducing the documents

From the extracted folder use Python 3 with a current TeX Live installation.

    python3 tools/build.py
    python3 tools/packet.py

The second command uses pypdf to build the bookmarked packet and check the PDF links.
The source archive contains the individual PDFs.

## Verification

Install the Python packages with the following command in a virtual environment.

    python3 -m pip install mpmath numpy scipy sympy python-flint pypdf

Run these scripts from the extracted folder with assertions enabled. The first checks
the scalar inequalities for Theorem 6 of the Pólya paper. The next four cover the
Airy threshold and the explicit ranges in Theorems 3 through 5.

    python3 python/certify_commutator.py
    python3 python/certify_airy.py
    python3 python/certify_polya.py
    python3 python/certify_power.py
    python3 python/certify_larger.py

The following numerical checks provide additional diagnostics.

    python3 python/check_heat.py
    python3 python/check_polya.py
    python3 python/check_riesz.py

The programs do not certify the analytic proofs. In particular Theorem 6 gives no
explicit starting dimension for the constant 15/4.
