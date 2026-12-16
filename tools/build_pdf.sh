#!/bin/sh
# Builds the reading copies of the papers (boussinesq_curves_green_sigma.pdf, boussinesq_spectral_theory.pdf) from
# their .tex sources with LaTeX (on RD's Mac: MacTeX).
# Run from anywhere:  sh tools/build_pdf.sh [name ...]
#   No argument: builds every .tex file in the repository root. Otherwise builds the papers named (without .tex).
# Builds in tools/_build (ignored by git), prints any overfull boxes, undefined references and LaTeX warnings, and
# copies each PDF to the repository root. Safe to run again: it overwrites its own outputs only.
# Stops at the first paper that fails to compile.
set -e
repo=$(cd "$(dirname "$0")/.." && pwd)
build="$repo/tools/_build"
if [ $# -eq 0 ]; then
  for f in "$repo"/*.tex; do set -- "$@" "$(basename "$f" .tex)"; done
fi
mkdir -p "$build"
cp "$repo"/fig_*.png "$build/" 2>/dev/null || true
for name in "$@"; do
  name=${name%.tex}
  echo "== $name"
  cp "$repo/$name.tex" "$build/"
  (cd "$build" && latexmk -pdf -interaction=nonstopmode -halt-on-error "$name.tex" > "$name.latexmk.out" 2>&1) \
    || { tail -40 "$build/$name.latexmk.out"; exit 1; }
  echo "Problems reported by LaTeX (should be none):"
  grep -E "Overfull|Undefined|undefined|LaTeX Warning" "$build/$name.log" || echo "  none"
  cp "$build/$name.pdf" "$repo/$name.pdf"
  echo "Wrote $repo/$name.pdf"
done
