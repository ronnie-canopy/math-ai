#!/bin/sh
# Builds the reading copies of the papers (bsq_0_green_jacobi_inversion.pdf, bsq_1_weyl_trace.pdf, ...) from
# their .tex sources with LaTeX (on RD's Mac: MacTeX).
# Run from anywhere:  sh tools/build_pdf.sh [name ...]
#   No name: builds every .tex file in tex/. Otherwise give names
#   (e.g. recovery_2_finite_gap), with or without .tex.
#   There is one PDF per paper, NAME.pdf, and it never contains the status notes (RD, 2026-12-19): they stay in the
#   .tex source, where tools/ledger.py reads them, and the review state is tracked in notes/review-ledger.md.
#   The option --no-status of earlier versions is accepted and ignored.
# Builds in tools/_build (ignored by git), prints any overfull boxes, undefined references and LaTeX warnings, and
# copies each PDF to papers/. Safe to run again: it overwrites its own outputs only.
# Stops at the first paper that fails to compile.
# Papers that refer to each other (the six spectral Parts and the velocity note, through \externaldocument of the xr-hyper
# package) read each other's .aux file: every such paper is first compiled once without its status options, so that
# all .aux files exist, and then compiled again in full.
set -e
repo=$(cd "$(dirname "$0")/.." && pwd)
# Two builds at the same time must not share a folder (one reads the .aux files the other is rewriting):
#   BSQ_BUILD=/some/empty/folder sh tools/build_pdf.sh NAME
build="${BSQ_BUILD:-$repo/tools/_build}"
suffix=""
pretex='\def\nostatus{}'
if [ "$1" = "--no-status" ]; then
  shift
fi
if [ $# -eq 0 ]; then
  for f in "$repo"/tex/*.tex; do set -- "$@" "$(basename "$f" .tex)"; done
fi
mkdir -p "$build"
cp "$repo"/tex/fig_*.png "$build/" 2>/dev/null || true
# Keep the same path that latexmk reads, including for the separate notes.
stage_source() {
  mkdir -p "$build/$(dirname "$1")"
  cp "$repo/tex/$1.tex" "$build/$1.tex"
}
for name in "$@"; do
  name=${name%.tex}; name=${name#tex/}
  if grep -q externaldocument "$repo/tex/$name.tex"; then
    for ext in $(sed -n 's/.*\\externaldocument\[[^]]*\]{\([^}]*\)}.*/\1/p' "$repo/tex/$name.tex") "$name"; do
      stage_source "$ext"
      (cd "$build" && latexmk -pdf -interaction=nonstopmode -usepretex="$pretex" "$ext.tex" > "$ext.prepass.out" 2>&1) || true
    done
  fi
done
for name in "$@"; do
  name=${name%.tex}; name=${name#tex/}
  job="$name$suffix"
  echo "== $job"
  stage_source "$name"
  if [ -n "$pretex" ]; then
    (cd "$build" && latexmk -g -pdf -interaction=nonstopmode -halt-on-error -jobname="$job" -usepretex="$pretex" \
      "$name.tex" > "$job.latexmk.out" 2>&1) || { tail -40 "$build/$job.latexmk.out"; exit 1; }
  else
    (cd "$build" && latexmk -g -pdf -interaction=nonstopmode -halt-on-error "$name.tex" > "$job.latexmk.out" 2>&1) \
      || { tail -40 "$build/$job.latexmk.out"; exit 1; }
  fi
  echo "Problems reported by LaTeX (should be none):"
  grep -E "Overfull|Undefined|undefined|LaTeX Warning" "$build/$job.log" || echo "  none"
  cp "$build/$job.pdf" "$repo/papers/$job.pdf"
  echo "Wrote $repo/papers/$job.pdf"
done
