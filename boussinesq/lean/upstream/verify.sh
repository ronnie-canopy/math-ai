#!/bin/sh
# Check the unmodified dependency and replay the four declarations from their export.
set -eu
cd "$(dirname "$0")"
lake build
lake env lean -DwarningAsError=true Checks.lean
work=$(mktemp -d)
trap 'rm -f "$work/proofs.jsonl"; rmdir "$work"' EXIT
lake env leanexport Candidates -- \
  LinearMap.IsIdempotentElem.ker_sub \
  LinearMap.IsAdjointPair.orthogonalBilin_map \
  LinearMap.IsAdjointPair.orthogonalBilin_range \
  Matrix.IsHermitian.posDef_iff_forall_det_submatrix_castLE_pos > "$work/proofs.jsonl"
lake env leanchecker --from-export "$work/proofs.jsonl"
lake env leanchecker-paranoid --from-export "$work/proofs.jsonl"
