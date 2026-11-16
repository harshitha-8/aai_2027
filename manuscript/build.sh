#!/bin/sh
set -eu
cd "$(dirname "$0")"
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
# One more pass ensures cross-references converge in a fresh project.
pdflatex -interaction=nonstopmode -halt-on-error main.tex
mkdir -p ../output/pdf
cp main.pdf ../output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf
