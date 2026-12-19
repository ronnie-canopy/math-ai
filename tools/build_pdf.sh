#!/bin/sh
# Builds the reading copies of the papers (boussinesq_0_curves_green_sigma.pdf, boussinesq_spectral_i.pdf, ...) from
# their .tex sources with LaTeX (on RD's Mac: MacTeX).
# Run from anywhere:  sh tools/build_pdf.sh [--no-status] [name ...]
#   No name: builds every .tex file in the repository root. Otherwise builds the papers named (without .tex).
#   --no-status: leaves out the status notes (papers that support it: the spectral papers boussinesq_spectral_*) and writes
#   NAME_no_status.pdf instead, a copy to send; these copies are not committed (.gitignore).
# Builds in tools/_build (ignored by git), prints any overfull boxes, undefined references and LaTeX warnings, and
# copies each PDF to the repository root. Safe to run again: it overwrites its own outputs only.
# Stops at the first paper that fails to compile.
# Papers that refer to each other (the six spectral Parts and the velocity note, through \externaldocument of the xr-hyper
# package) read each other's .aux file: every such paper is first compiled once without its status options, so that
# all .aux files exist, and then compiled again in full.
set -e
repo=$(cd "$(dirname "$0")/.." && pwd)
build="$repo/tools/_build"
suffix=""
pretex=""
if [ "$1" = "--no-status" ]; then
  suffix="_no_status"
  pretex='\def\nostatus{}'
  shift
fi
if [ $# -eq 0 ]; then
  for f in "$repo"/*.tex; do set -- "$@" "$(basename "$f" .tex)"; done
fi
mkdir -p "$build"
cp "$repo"/fig_*.png "$build/" 2>/dev/null || true
for name in "$@"; do
  name=${name%.tex}
  if grep -q externaldocument "$repo/$name.tex"; then
    for ext in $(sed -n 's/.*\\externaldocument\[[^]]*\]{\([^}]*\)}.*/\1/p' "$repo/$name.tex") "$name"; do
      cp "$repo/$ext.tex" "$build/"
      (cd "$build" && latexmk -pdf -interaction=nonstopmode "$ext.tex" > "$ext.prepass.out" 2>&1) || true
    done
  fi
done
for name in "$@"; do
  name=${name%.tex}
  job="$name$suffix"
  echo "== $job"
  cp "$repo/$name.tex" "$build/"
  if [ -n "$pretex" ]; then
    (cd "$build" && latexmk -g -pdf -interaction=nonstopmode -halt-on-error -jobname="$job" -usepretex="$pretex" \
      "$name.tex" > "$job.latexmk.out" 2>&1) || { tail -40 "$build/$job.latexmk.out"; exit 1; }
  else
    (cd "$build" && latexmk -g -pdf -interaction=nonstopmode -halt-on-error "$name.tex" > "$job.latexmk.out" 2>&1) \
      || { tail -40 "$build/$job.latexmk.out"; exit 1; }
  fi
  echo "Problems reported by LaTeX (should be none):"
  grep -E "Overfull|Undefined|undefined|LaTeX Warning" "$build/$job.log" || echo "  none"
  cp "$build/$job.pdf" "$repo/$job.pdf"
  echo "Wrote $repo/$job.pdf"
done
