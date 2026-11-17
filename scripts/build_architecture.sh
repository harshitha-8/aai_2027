#!/bin/sh
set -eu
repo_dir=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
arch_tmp=$(mktemp -d /private/tmp/agriai-architecture.XXXXXX)
cd "$repo_dir/figures_src"
pdflatex -interaction=nonstopmode -halt-on-error -output-directory="$arch_tmp" verification_architecture_paper.tex > "$arch_tmp/build.txt"
cp "$arch_tmp/verification_architecture_paper.pdf" ../manuscript/figures/verification_pipeline.pdf
pdftoppm -scale-to 1800 -png -singlefile ../manuscript/figures/verification_pipeline.pdf ../manuscript/figures/verification_pipeline
pdftocairo -svg ../manuscript/figures/verification_pipeline.pdf ../manuscript/figures/verification_pipeline.svg
printf '%s\n' 'Built PlotNeuralNet-based TikZ architecture with evaluated public 500x500 input.'
