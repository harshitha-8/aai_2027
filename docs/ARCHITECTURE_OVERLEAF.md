> **Historical draft notes.** For the accepted poster, see the [current diagram and build instructions](../poster/README.md) and [numerical checks](../README.md#reproduce-the-numbers). Revision labels below refer to earlier manuscripts.

> Current active architecture: the three-panel public-data drawing in `figures_src/verification_architecture_paper.tex`, with one real 500×500 public test image, Return a0 in A, native RF output in R, and text-only abstention in D. Preview tiles are displayed at 342 dpi or higher. See INTERVAL_AND_SCOPE_REVIEW.md; earlier drawing descriptions below are historical.

> **Current final completion:** Six pages, four figures, four tables, Algorithm 1 and 20 references. See COMPLETION_REVIEW_RESPONSE.md. Added reference-backed scatter/cases, prior/calibration curves, deferral composition and reviewer reproduction bundle; earlier five-page/two-figure descriptions below are historical.

> **Current revision:** Five pages, two figures, four tables and 20 references. See [LATEST_REVIEW_RESPONSE.md](LATEST_REVIEW_RESPONSE.md) for calibration/area-prior baselines, revised repeated timings, public 500×500 architecture and corrected table/font requirements. Descriptions of the UAV gallery, embedding figure, old timing session or 26 references below are historical.

> Current export uses the paper-size wrapper verification_architecture_paper.tex and verification_architecture_paper_picture.tex, with nominal 9 pt labels at final inclusion width. The standalone ZIP renames these to main.tex / architecture.tex. The older detailed wrapper remains historical source. Methods retain details condensed from the drawing.

# Editable PlotNeuralNet-based architecture

The current figure follows the requested five-stage layout: input, fast measurement, diagnostics, error models, allocation. The three action panels describe direct readout (ACCEPT), selective refinement (REFINE), and measurement abstention (DEFER). These are display labels for the same implemented actions, not new methods.

## Standalone Overleaf project

Import `AgriAI2027_Architecture_TikZ.zip` as a new project, select `main.tex` as the main document, and compile with pdfLaTeX. The project contains:

- `main.tex`: standalone wrapper, colour palette, packages and asset directory.
- `architecture.tex`: editable TikZ nodes, labels, coordinates, arrows and PlotNeuralNet diagnostic block.
- `plotneuralnet/Box.sty` and `plotneuralnet/LICENSE`: actual PlotNeuralNet Box implementation and its MIT license.
- `assets/`: own pre/post-defoliation RGB crops, actual post-example preview/Fast/RF outputs, and source provenance.
- `architecture.pdf` and `preview.png`: compiled exports.

The main paper source ZIP instead stores the same wrapper as `figures_src/verification_architecture_paper.tex` and the drawing as `figures_src/verification_architecture_paper_picture.tex`. To edit there, temporarily select the wrapper as the Overleaf main document, compile, download its PDF, replace `figures/verification_pipeline.pdf`, and restore the paper's `main.tex` as the main document. This keeps TikZ/PGF out of the AAAI manuscript preamble; the paper includes the ready vector PDF with graphicx.

## Consistent drawing conventions

Colours are defined once in the wrapper: ink `243648`, teal `177D79`, amber `B46732`, blue `345A80`, border `CBD5DD`. ACCEPT is teal, REFINE amber, DEFER blue. Stage panels share the same border, fill, heading level and baseline. Solid arrows show preview/decision flow. The blue dashed bypass has one defined dash pattern: 4 pt on, 2 pt off. It connects the input to conditional native RF processing; it does not claim that file decoding/native-image access is deferred, because implemented timing includes image decoding before routing. The fork uses one allocation bus and three colour-matched terminal arrows.

The nine-plane block uses PlotNeuralNet's Box primitive for the nine diagnostics, not fictitious CNN layers. All actual algorithms remain the fixed RGB preview estimator, nine preview features, two scaled ridge error regressors, minimum-cost assignment and the 32-tree native RF pixel classifier. No model retraining or result changes accompany this figure edit.

## Own-image provenance and evidence scope

Pre-defoliation and post-defoliation are original source-folder labels. The displayed 512×512 crops are unpaired, not registered before/after observations of a confirmed treated plot. The post-defoliation-folder crop supplies the preview and candidate/refined masks in the drawing. Assets are real model outputs, not reference annotations. Learners were evaluated on the separate public whole-boll benchmark; local exposed-lint accuracy remains unmeasured. Exact source crop coordinates/hashes are in the asset provenance JSON.

## Attribution

Drawing composition and own-image integration are project-specific. The diagnostic feature-block code comes from [PlotNeuralNet](https://github.com/HarisIqbal88/PlotNeuralNet) by Haris Iqbal and contributors under its MIT license. Retain the supplied license when redistributing that code. This software attribution does not imply that the underlying cotton-verification method or local images came from that repository. No borrowed image appears in the figure.
