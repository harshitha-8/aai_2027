#!/bin/sh
set -eu
cd "$(dirname "$0")"
repo_dir=$(CDPATH= cd -- .. && pwd)
tex_engine=${PDFLATEX:-pdflatex}
bib_engine=${BIBTEX:-bibtex}
build_dir="$repo_dir/output/build_expanded"
mkdir -p "$build_dir"
"$tex_engine" -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" main.tex
(cd "$build_dir" && BIBINPUTS="$repo_dir/manuscript:" BSTINPUTS="$repo_dir/manuscript:" "$bib_engine" main)
"$tex_engine" -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" main.tex
"$tex_engine" -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" main.tex
"$tex_engine" -interaction=nonstopmode -halt-on-error -output-directory="$build_dir" main.tex
cp "$build_dir/main.pdf" main.pdf
cp "$build_dir/main.bbl" main.bbl
mkdir -p ../output/pdf
cp main.pdf ../output/pdf/AgriAI2027_Expanded_Evaluation_Draft.pdf
