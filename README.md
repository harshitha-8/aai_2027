> **Latest interval/scope revision (November 17):** six pages, four figures, three tables and 18 references. Audit crop/table floats cut; public-data Figure 1 rebuilt; Figure 2 uses risk–coverage and six cached paired differences; public examples remain unchanged. See [INTERVAL_AND_SCOPE_REVIEW.md](docs/INTERVAL_AND_SCOPE_REVIEW.md). Random uses policy-specific accepted cases; unavailable full-coverage times are dashes. No 227-image routing cross-validation is claimed, and no unverified proceedings metadata were invented. Older status notes below are historical.

> **Latest citation/layout revision (November 17):** six pages and 18 references. Relevant Beyond Green/Ros-AI citations added with verified source/status limits; AgriQFS CID and author-confirmed shared UAV collection disclosed. Figure 4 caption explains near-empty RF, Figure 1 actual public-data assets verified, Table 3 follows its heading, and a non-funding dataset acknowledgment is included. See [SELF_CITATION_AND_LAYOUT_REVIEW.md](docs/SELF_CITATION_AND_LAYOUT_REVIEW.md). Printed author fields remain for manual completion. Earlier notes below are historical.

> **Final scientific review (November 17):** latest supplied assessment checked against the current six-page manuscript. See [FINAL_SCIENTIFIC_ASSESSMENT.md](docs/FINAL_SCIENTIFIC_ASSESSMENT.md) for corrected presentation issues, answers supported by existing records, and remaining empirical gaps. The author reconfirmed keeping the three professor placeholders printed. This pass changes no manuscript sentences, figures or reported results.

> **Final targeted figure revision (November 17):** six pages, five figures, four tables, Algorithm 1 and 16 references. Routing plot uses the explicitly requested 8-point Helvetica (documented exception to 9-point kit guidance). New acquisition strip is Figure 2; routing is Figure 3; public examples, retained unchanged at the author's instruction, are Figure 4. See [FINAL_FIGURE_REVIEW.md](docs/FINAL_FIGURE_REVIEW.md). All three professor placeholders remain for manual completion. Earlier status notes below are historical.

> **Current revision (November 17):** six pages, four figures, four tables, Algorithm 1 and 16 cited references. Title: *Accept, Refine, or Defer: Area Priors and Deferral in Cotton-Boll Verification*. The three professor fields in `manuscript/main.tex` are placeholders requested by the author; complete them before submission. See [the presentation review response](docs/PRESENTATION_REVIEW_RESPONSE.md) for all latest changes. Repository remains private; reviewer ZIP is separate; no unconfirmed funding is included. Earlier dated status notes below describe historical versions.

> **Current completion revision:** Six pages, four figures, four tables, Algorithm 1 and 20 references. [Latest response](docs/COMPLETION_REVIEW_RESPONSE.md). New deferral audit: accepted/deferred mean foreground 6.13%/17.09%; deferred images contain 48.17% of summed test foreground. Area priors are central to the thesis. Reviewer reproduction ZIP is provided and its cached replay tested; repository visibility is unchanged. Earlier status notes below are historical.

> **Latest scientific revision:** The paper is now five pages within the six-page limit, with two figures, four tables and 20 references. [Point-by-point response](docs/LATEST_REVIEW_RESPONSE.md). Added development-only area calibration and constant priors, five randomized-order timing blocks, and per-image RF cost profiles. Removed the unannotated gallery and embedding map; corrected table captions and replaced the architecture input with the evaluated public 500×500 data. New simple baselines weaken the case that learned refinement is needed. Older status sections below are historical.

# Accept, Refine, or Defer: Budgeted Verification of Cotton-Area Measurements

Current progress: November 17, 2026. The six-page professor-review paper is [`output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf`](output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf). It has 26 cited sources and uses the supplied AAAI 2027 style. The manuscript is AI-assisted and requires author review; it is not certified human-generated or an accepted submission.

**The pending routing table and risk–coverage panel are now replaced with executed public whole-boll experiments.** The local UAV exposed-lint target still has no independent masks, and specialist usefulness has not been tested. Do not relabel the public whole-boll annotations as lint ground truth.

Read the [point-by-point review response](docs/REVIEW_RESPONSE.md), [citation audit](docs/CITATION_AUDIT.md), and [full reproducibility details](docs/REPRODUCIBILITY.md). Added development headroom/cost profiles and two frozen-model controls are post-hoc; the constant-R control gives a competitive lower-compute trade-off. Local lint validation and specialist outcomes remain open.

See [final review](docs/FINAL_REVIEW.md) and the [response to newly supplied prior-paper reviews](docs/PRIOR_REVIEWS_RESPONSE.md). Current Figure 4 is the full RGB/membership/Fast/RF layout; its shared/teal/orange memberships are checked from exact pixels. All active figure labels meet nominal 9 pt at final width; references use standard 10 pt text. Architecture, measured plots and UAV comparisons are distributed across pages 2, 4 and 5. This is an AI-assisted author-review artifact with explicit evidence limits.

## What is complete

- Table 1: completed 1,346-image acquisition-folder diagnostics; metadata-only controls also score 100%. Em dashes are inapplicable image-corruption inputs for metadata controls, not missing measurements.
- Table 2: eight measured policies (two review-triggered post-hoc controls) on a held-out public polygon-labelled whole-boll test set.
- Figure 2: development refinement benefits and actual test risk–coverage points at 25%, 50%, 75% and 100% coverage, with parent-bootstrap intervals for the error router.
- Figure 3: six own-dataset pre/post-defoliation folder cases selected by lowest disagreement, largest RF area reduction, and highest clipping; no reference masks or local accuracy claim. Larger RGB/Fast/RF gallery under manuscript/figures/local_uav_case_gallery.*.
- Trained random-forest pixel refiner and two development-fitted error regressors, saved in `results/public_routing_v1/public_models.joblib` (about 3.2 MB).
- Complete source, data acquisition scripts, splits, manifests, hashes, measurements, timings, numerical curves and software checks.

## Executed public routing experiment

Source: Adke et al., [Figshare 19665096.v1](https://doi.org/10.6084/m9.figshare.19665096.v1), CC BY 4.0. The protocol was recorded before extracting the new images or measuring their model outcomes. Every source-image parent present in the previously inspected 50-image validation subset was excluded. The remaining 227 images split by deterministic source-parent hashes into 131 training / 56 development / 40 test images (78 / 33 / 22 source-image groups). These groups do not certify independent plants/sites.

| Policy | Accepted-case area MAE (pp) | Auto (%) | Refined (%) | CPU ms/input |
|---|---:|---:|---:|---:|
| Fast only | 7.70 | 100 | 0 | 2.36 |
| RF refine all | 6.47 | 100 | 100 | 135.01 |
| Random, fixed seed | 4.51 | 75 | 25 | 33.84 |
| Clipping rule | 7.94 | 75 | 25 | 40.84 |
| Disagreement | 5.43 | 75 | 25 | 42.89 |
| Fast-error priority (post-hoc) | 4.99 | 75 | 25 | 34.63 |
| Constant-R joint (post-hoc) | 4.11 | 75 | 2.5 | 8.53 |
| Error router | 3.74 | 75 | 25 | 31.45 |

The four budget policies have the same action allowances; their accepted/refined images may differ. Full-coverage references are not matched-coverage competitors. CPU time is measured on complete warmed inference passes, not cached predictions, and is the median of three pass means. It excludes specialist labour and file export. Budgets constrain processing calls, not an identical millisecond allowance.

The router's 17.0% point reduction versus the fixed-seed random policy is exploratory. The paired parent-bootstrap difference is 0.77 pp, 95% interval [−0.63, 1.81], including zero. The router is not best at every coverage. Native RF refinement improves area error but worsens mask IoU (0.270 fast versus 0.178 refine-all); accepted-case router IoU is 0.228. These results must not be presented as validated segmentation, boll counts, yield, harvest advice or field deployment.

Read [`docs/ROUTING_RESULTS_AND_LIMITS.md`](docs/ROUTING_RESULTS_AND_LIMITS.md) and the pre-execution [`docs/ROUTING_EXPERIMENT_PROTOCOL.md`](docs/ROUTING_EXPERIMENT_PROTOCOL.md).

## Downloads and editing

The latest architecture matches the requested five-stage diagram, with consistent solid flow arrows, a blue dashed native-RGB bypass, and a real PlotNeuralNet nine-plane feature block. See [Overleaf editing instructions](docs/ARCHITECTURE_OVERLEAF.md). Standalone wrapper and drawing are in `figures_src/`; the MIT license is retained.


- [Overleaf source ZIP](releases/AgriAI2027_Overleaf_Source.zip): manuscript dependencies only, main.tex at the root, pdfLaTeX/BibTeX; far below 50 MB.
- Editable figures: vector PDF, SVG and PNG under `manuscript/figures/`; active PlotNeuralNet-based architecture TikZ source under `figures_src/`.
- [`docs/FIGURE_REDESIGN.md`](docs/FIGURE_REDESIGN.md): original artwork and provenance. The five-stage PlotNeuralNet-based architecture and Figure 4 use own local pre/post-defoliation UAV crops. Public development failure examples remain in the repository; numerical benchmark results are unchanged.
- [`docs/TITLE_OPTIONS.md`](docs/TITLE_OPTIONS.md): historical title alternatives; the revised title above is current.

The older editable-figure ZIP and historical planning notes describe earlier versions. The active manuscript, scripts and CSVs are authoritative. Raw private/public dataset images and masks, exact GPS inputs, reviews and download caches stay outside Git and Overleaf. Small illustrative thumbnails are embedded in the architecture figure and have source provenance.

## Reproduce

For routing only, install `experiments/routing_requirements.txt` (no Torch/transformer download is needed). The older image-probe dependencies remain in `experiments/requirements.txt` and `experiments/optional_ml_requirements.txt`; the completed run uses scikit-learn 1.9.1, one CPU worker/thread configuration and fixed seed 20261116.

```sh
# Original small public diagnostic subset, needed for its exclusion manifest.
python scripts/fetch_figshare_cotton_validation.py --out /Volumes/T9/AgriAI2027_external_data/figshare_cotton_v1
# New public images, excluding every previously inspected validation parent.
python scripts/fetch_public_routing_data.py --out /Volumes/T9/AgriAI2027_external_data/public_routing_v1 --previous /Volumes/T9/AgriAI2027_external_data/figshare_cotton_v1/manifest.csv
python experiments/test_public_routing.py
python experiments/run_public_routing.py --manifest /Volumes/T9/AgriAI2027_external_data/public_routing_v1/manifest.csv --out results/public_routing_v1_recomputed
```

The original experiment results remain under `results/public_routing_v1/`; use a new output folder when reproducing, because latency varies by machine. The range downloader obtains about 29.7 MB rather than the entire 591 MB source ZIP. No raw public dataset images or masks are redistributed; only small attributed development-image derivatives illustrate the figures. Cite the dataset and original Sensors paper when using it; rasterized masks are derivatives of the released manual polygons.

Build the paper with PDFLaTeX/BibTeX and the packages required by the author kit:

```sh
python scripts/update_routing_table.py
python scripts/make_review_figures.py
python experiments/local_uav_case_analysis.py
python scripts/make_local_uav_figure.py
python scripts/prepare_architecture_assets.py
sh scripts/build_architecture.sh
sh manuscript/build.sh
python scripts/verify_package.py
python scripts/make_overleaf_zip.py
```

On the current machine, the working TeX binaries are under `/private/tmp/agriai-tex/TinyTeX/bin/universal-darwin`; prepend that directory to PATH if needed. The private raw UAV collection remains `/Volumes/T9/ICML`. Its benchmark can be reproduced with the preserved `shortcut_benchmark.py` and `fit_robust_probe.py`, using the included manifests/cache; those experiments predict folder labels, not mask accuracy.

## Still required for the intended field application

Independent local exposed-lint masks, physical plot/flight grouping, matched-target external transfer, specialist-backed error tolerances, and actual specialist task outcomes. The planned 48-crop local annotation set and two-specialist triage study remain unrun. Public whole-boll measurements cannot fill those gaps. No deployment gate or conference acceptance criterion is declared passed.

Primary workshop theme: Applications and Real-World Deployment of AI, specifically reliability/benchmarking. Secondary theme: Decision Intelligence and Scalable AI Models. The [workshop call](https://agriai-workshop.github.io/aaai2027/) requires six pages including references and single-blind authorship. A repository push is not a conference submission; no external submission has been made.

## Included acquisition feature map

[Decision and interpretation](docs/FEATURE_VISUALIZATION_DECISION.md): real PCA/t-SNE visualizations of 1,346 saved frozen DINOv2 embeddings, with source-folder and stage colouring plus sensitivity checks. PNG/SVG outputs are under `output/exploration/`; coordinates and parameters under `results/feature_visualization/`. The highlighted-stage map is now Figure 2 on page 3 of the six-page paper, rendered from saved coordinates by `scripts/make_feature_map_figure.py`. Both panels share coordinates and distinguish acquisition folders; it is not measurement validation or a transfer result. Architecture, measured plots and full UAV comparisons remain on pages 2, 4 and 5.

## Comparative scientific review and new ablations

[Review against four supplied papers and the AGX discussion](docs/COMPARATIVE_SCIENTIFIC_REVIEW.md) explains source coverage, narrative changes and remaining evidence gaps. The six-page paper now includes a five-fold source-parent-grouped development feature ablation (Table 3) and a 1,000-seed post-hoc random-routing sensitivity check. Original final models, test estimates, policy table and timing measurements are unchanged. Area-only error regression outperformed the full diagnostic vector for the fast estimator on grouped development folds; this is reported rather than hidden. The test random-assignment quantile range is not a confidence interval or 1,000 independent test sets.

Regenerate with `python experiments/comparative_review_sensitivity.py`; outputs are under `results/comparative_review/`. Full attached papers and the recording transcript are local review inputs and are not redistributed in Git/Overleaf.

## Current test-only figure

[Figure revision and verified full-coverage result](docs/TEST_FIGURE_REVISION.md): dense test risk–coverage and Table 2 error–compute plots replace the development ECDF. Rebuild numeric curves/timings with `python experiments/dense_test_routing.py`, and render with `python scripts/make_dense_test_figure.py` (svglib/reportlab; Helvetica font). Figure text is vector outlines. Historical descriptions of a stacked single-column plot are superseded.
