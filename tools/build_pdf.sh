#!/bin/sh
# Builds the reading copy boussinesq_curves_green_sigma.pdf from the .tex source with LaTeX (on RD's Mac: MacTeX).
# Run from anywhere:  sh tools/build_pdf.sh [name]   (default: the first paper; name without .tex)
# Builds in tools/_build (ignored by git), prints any overfull boxes, undefined references and LaTeX warnings, and
# copies the PDF to the repository root. Safe to run again: it overwrites its own outputs only.
set -e
repo=$(cd "$(dirname "$0")/.." && pwd)
build="$repo/tools/_build"
name=${1:-boussinesq_curves_green_sigma}
mkdir -p "$build"
cp "$repo/$name.tex" "$build/"
cp "$repo"/fig_*.png "$build/" 2>/dev/null || true
cd "$build"
latexmk -pdf -interaction=nonstopmode -halt-on-error "$name.tex" > latexmk.out 2>&1 || { tail -40 latexmk.out; exit 1; }
echo "Problems reported by LaTeX (should be none):"
grep -E "Overfull|Undefined|undefined|LaTeX Warning" "$name.log" || echo "  none"
cp "$name.pdf" "$repo/$name.pdf"
echo "Wrote $repo/$name.pdf"
