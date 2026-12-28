> **Historical draft notes.** For the accepted poster, see the [current diagram and build instructions](../poster/README.md) and [numerical checks](../README.md#reproduce-the-numbers). Revision labels below refer to earlier manuscripts.

> **Current final completion:** Six pages, four figures, four tables, Algorithm 1 and 20 references. See COMPLETION_REVIEW_RESPONSE.md. Added reference-backed scatter/cases, prior/calibration curves, deferral composition and reviewer reproduction bundle; earlier five-page/two-figure descriptions below are historical.

> **Current revision:** Five pages, two figures, four tables and 20 references. See [LATEST_REVIEW_RESPONSE.md](LATEST_REVIEW_RESPONSE.md) for calibration/area-prior baselines, revised repeated timings, public 500×500 architecture and corrected table/font requirements. Descriptions of the UAV gallery, embedding figure, old timing session or 26 references below are historical.

> Latest layout: standard 10 pt references; architecture on page 2, single-column measurement plots beside the results on page 4, full UAV gallery on page 5. The plot source width is 3.375 inches; the supplied template column is 3.3125 inches. Native 9.2 PDF-point labels render at about 9.03 PDF points and remain above the nominal 9 TeX-point minimum. Counts/sample sizes moved to prose/caption without changing measurements. Earlier 9 pt bibliography and wide plot descriptions below are historical.

> Current final build: six pages, 25 cited references, final-width figure fonts at least nominal 9 pt, 9 pt references as permitted by the author kit. Figure 3 uses the full gallery, not the historical compact layout. Active architecture source is verification_architecture_paper.tex plus its matching paper_picture file. See FINAL_REVIEW.md for current checks.

> Current architecture update: the active figure now follows the requested five-stage PlotNeuralNet-based layout with own UAV images, consistent colours and conditional dashed RF path. See ARCHITECTURE_OVERLEAF.md. Earlier no-PlotNeuralNet design descriptions below are historical; numerical results are unchanged.

# Reproducibility and scope

## Manuscript build

Import the delivered ZIP into Overleaf as a new project; main document `main.tex`, compiler pdfLaTeX, BibTeX automatic. The archive includes only active figure PDFs, official STY/BST, bibliography, source and review notes. The compiled paper is six US Letter pages including references. This folder's Markdown notes are not appended to the paper and must not be treated as a permitted separate submission supplement without organizer instructions.

The repository contains executable experiments and complete numerical CSVs. Public data remain at their original source; private images/GPS are excluded. No model-generated masks are used as manual ground truth. Text/figures are AI-assisted and require author review.

## Local acquisition audit

SHA256 deduplication sorts raw paths lexicographically, retaining the first occurrence and its folder/label. No duplicate hash crosses labels; 203 hashes occur across post folders. Counts below are retained unique counts, not independent physical plots. Same-day capture does not establish longitudinal treatment pairing.

| Folder | Label | Raw paths | Retained unique |
|---|---|---:|---:|
| 205_Post_Def_rgb | post | 203 | 203 |
| Part_one_pre_def_rgb | pre | 340 | 340 |
| Post_def_rgb_part1 | post | 300 | 97 |
| part 2_pre_def_rgb | pre | 340 | 340 |
| part3_post_def_rgb | post | 340 | 340 |
| part4_post_def_rgb | post | 26 | 26 |

The eight held-out pairs are the Cartesian product of the two pre folders and four post folders:

| Pre folder | Post folder | Train n | Test n |
|---|---|---:|---:|
| Part_one_pre_def_rgb | 205_Post_Def_rgb | 803 | 543 |
| Part_one_pre_def_rgb | Post_def_rgb_part1 | 909 | 437 |
| Part_one_pre_def_rgb | part3_post_def_rgb | 666 | 680 |
| Part_one_pre_def_rgb | part4_post_def_rgb | 980 | 366 |
| part 2_pre_def_rgb | 205_Post_Def_rgb | 803 | 543 |
| part 2_pre_def_rgb | Post_def_rgb_part1 | 909 | 437 |
| part 2_pre_def_rgb | part3_post_def_rgb | 666 | 680 |
| part 2_pre_def_rgb | part4_post_def_rgb | 980 | 366 |

Table 1 is the unweighted arithmetic mean of eight split-level balanced accuracies, not a pooled metric. Folds overlap heavily and are not independent fields/flights. The four stratified random-fold diagnostic results remain in repository CSVs but are not additional independent samples.

Four handcrafted RGB features: standard deviation of ExG=2G−R−B, log1p(mean(R/(B+1e−6))), mean blue, and fraction ExG>0. See preserved probe code for JPEG draft/feature resizing. DINOv2-small frozen class-token checkpoint `ed25f3a31f01632728cabb09d1542f84ab7b0056`; JPEG draft/256 RGB input precedes checkpoint processor. Each split fits its own StandardScaler and logistic regression, C=1, max_iter=2000. Four augmented training views are original, intensity ×0.8, intensity ×1.2 (clip and uint8), and replicated grayscale; C=0.25. Encoder is never fine-tuned. Augmentation is post-hoc exploratory.

Capture-time control is EXIF DateTime tag 306 converted to seconds after midnight; GPS uses decimal latitude/longitude from tags 2/4 with hemisphere tags 1/3. Controls are separate depth-one trees; image probes never receive metadata. Original raw private images are under `/Volumes/T9/ICML` on the author's machine; local dependence/plot identity is unresolved.

## Public whole-boll experiment

Adke et al., Sensors 22(10):3688 (2022), DOI 10.3390/s22103688; dataset https://doi.org/10.6084/m9.figshare.19665096.v1, CC BY 4.0. Mask source file 34923654. Whole-boll polygons include shells and cannot validate exposed lint. Area denominator is the entire released 500×500 image grid, including padding; this is not square-metre field area.

First inspected subset: official 50-image mask-validation set, 44 source-image parents. Exclude every one of those IDs before using the released 300 mask-training images. Remaining 227 images/133 source-image IDs: 131/78 train, 56/33 development, 40/22 test. SHA256 of `agriai-routing-v1:` + parent ID, modulo 100: <60 train, <80 development, otherwise test. Exact image hashes and parents are disjoint. Parents are filename source-image IDs, not verified plant/site IDs. Original experiment protocol was recorded before extracting new images/outcomes, but choices followed earlier diagnostic inspection: exploratory, not confirmatory.

Fast estimator: RGB threshold on 128×128 Lanczos preview, area=mean mask. Formula is in the paper/code; nearest-neighbour mask projection only for native-grid overlap evaluation. Refiner: RandomForestClassifier, 32 trees, depth 12, leaf minimum 10, sqrt features, seed 20261116, one worker. Uniform 1,024 pixel samples per train image, 134,144 total, no class reweighting. Ten float32 features: normalized RGB (3), 9×9 local RGB means (3), local grayscale std (1), normalized x/y (2), normalized excess green (1). Positive probability threshold 0.5.

Preview q: fast area; RGB means /255; ExG std /255; Laplacian variance of mean RGB /255; fraction max-channel≥250; threshold sensitivity (area cutoff150 minus cutoff170); intensity disagreement=max(abs(area at factor0.8 or1.2 − original area)). Ridge alpha=1 with fold-independent development-only scaler for each error target |a0−y|, |a1−y|; predictions clip to [0,1]. Nine q features, no DINOv2 in controller.

Batch assignment: exactly ceil(coverage*n) accepted measurements, at most floor(0.25*n) RF refinements; fixed λ=0.001 area fraction added to refinement cost. Refinement-capacity slots can return fast outputs if predicted benefit is insufficient. Defer means no accepted measurement/request inspection, not expert correction. Hard guarantees concern action counts, not milliseconds, mean error, or agronomic tolerance. Legacy action token T=ACCEPT, R=REFINE, D=DEFER.

Policy MAE uses accepted images only, equally weighted per image. Source-parent bootstrap: 2,000 resamples, seed20261116. Risk curves reuse frozen test measurements/actions; timing never substitutes cached predictions. End-to-end timing median of three warmed inference-pass means, full decode/needed diagnostics/assignment/selected RF/records included. One CPU worker/thread on macOS ARM; precise chip label unavailable in recorded environment. No GPU, cold-start, tail latency, energy or human-labour claims.

## Review-triggered exploratory analyses

`experiments/reviewer_requested_analysis.py`: frozen development benefit distribution, oracle, test error-prediction quality, fast-error-priority policy, development diagnostic timing. `experiments/reviewer_constant_refiner_ablation.py`: same assignment with constant refined error=development mean 0.04730671428571428. Fast-error predictions rounded to 12 decimals to stabilize degenerate assignment ties; no refitting or test-outcome tuning. Controls were chosen after test outcomes had been inspected. Their intervals are descriptive, not a preregistered confirmatory test. Compare actual RF rates and CPU time as well as caps.

`results/reviewer_revision/` contains all outputs. Development failure-case rules: greatest e0 among bottom-quartile intensity-disagreement; greatest e1−e0 among remaining cases; greatest positive fast bias among top-quartile clipping remaining cases. No selection of test illustrations. Quantile cutoffs follow pandas defaults. Figure source records list image IDs, hashes and true errors. The high-clipping label does not assert a background material or failure frequency.

## Figure editing

`figures_src/verification_architecture.tex` uses PlotNeuralNet Box.sty (MIT, license retained) to depict feature vectors, not CNN layers. Compile independently with pdfLaTeX from its directory, copy resulting PDF into `manuscript/figures/verification_pipeline.pdf`. Main paper loads precompiled PDF and no TikZ packages. `scripts/make_review_figures.py` regenerates measured figures. Public illustrative RGB/mask derivatives are from development images, CC BY 4.0 attributed to Adke et al.; no new manual annotation was made.

## Evidence not supplied

Local independent lint masks, physical plot map, specialist decisions, agricultural tolerance, cross-site/season validation and confirmed SPIE proceedings CID. Existing 48 local centre crops and proposed 12 double annotations are planning materials only. No oral-acceptance guarantee or human-only-authorship assertion accompanies this package.

## Current own-image figure revision

The active Figure 3 is generated by `scripts/make_local_uav_figure.py`, using annotation-manifest rows 8 (pre label) and 0 (post label) from the local feasibility crop collection. These were already used as illustrative thumbnails before this transfer computation. Both are 512×512 centre crops. Source paths, original hashes, crop coordinates, derived-file hashes, predicted fractions and model hash are recorded in `results/reviewer_revision/local_uav_figure_provenance.json`. No reference mask exists for either crop. Fast mask is computed at 128×128 and nearest-projected for display; frozen public-trained RF runs on the native 512×512 crop. Percentage labels are predicted area fractions, not reference errors, accuracy or counts. Difference colours are fast-only, RF-only and shared predicted pixels, not error labels.

The current architecture is independently authored TikZ, with no PlotNeuralNet package dependency. `scripts/prepare_architecture_assets.py` prepares the same own-image derivatives; `scripts/build_architecture.sh` compiles it. It illustrates both local stage labels, and uses the post-labelled tile for the preview and output masks. No local batch-policy action or error prediction is asserted for that illustration. Public numerical experiments, model and split remain frozen. The public failure plate described earlier remains available in the repository as a separate diagnostic figure, not the active Figure 3. New Overleaf source includes only active figures and own-image architecture assets. The old third-party-source credit applies only to historical public illustration files.

## Current six-case diagnostic gallery

Run `python experiments/local_uav_case_analysis.py` to compute reference-free diagnostics on the 48 previously prepared local crops, then `python scripts/make_local_uav_figure.py` to render the compact Figure 3 and larger optional gallery. Stage parsing requires `pre_def` or `post_def` in the original source path. Candidate counts are 16 pre and 32 post; these are centre-crop counts, not independent plots. All stage labels are supplied directory metadata. The architecture still uses the earlier illustrative two crops; the diagnostic gallery uses the six deterministically selected cases.

Selection is sequential within each stage: minimum intensity disagreement among fast fraction >0.001; maximum signed 100*(a0−a1); maximum percentage of preview pixels with max RGB>=250. Each subsequent category excludes already selected cases. Ties break by source path. Intensity disagreement I is 100*max(|a0(intensity0.8)−a0|,|a0(intensity1.2)−a0|), in pp. All masks use original estimators without morphological thickening; display uses nearest-neighbour projection for the fast mask. Fast/RF area percentages refer to their native estimate definitions; set differences are compared on the 512×512 display grid.

Saved outputs: `results/reviewer_revision/local_uav_case_diagnostics.csv` (48 cases), `local_uav_case_selection.json` (rules, stage provenance, six selected cases), `local_uav_figure_provenance.json` (model hash and candidate counts). Selected crop file hashes are checked before rendering; predictions are recomputed and required to match saved values. The larger gallery's local masks are unvalidated transfer outputs. No local error, ground-truth reference, proven benefit/harm, causal effect, sensor calibration or count accuracy is reported. The active Figure 3 uses six RGB/membership pairs; the optional gallery displays each RGB/membership/Fast/RF quartet at larger size. Main paper remains six pages including references.

## Included acquisition feature map

Figure 2 is rendered by `scripts/make_feature_map_figure.py` from `results/feature_visualization/coordinates.csv`; rendering does not refit t-SNE. Methods, source hashes, exact folder key, encoder revision and perplexity sensitivity are recorded in `results/feature_visualization/provenance.json` and `docs/FEATURE_VISUALIZATION_DECISION.md`. The paper export is 7 × 2.15 inches with 9.2 PDF-point text and fixed, shared coordinates. Source-label colours are not annotations of independent treatment state. This is a full-collection exploratory visualization, not predictive performance, matched temporal tracking, measured segmentation error or cross-field generalization.

## Comparative-review analyses — November 17, 2026

Run `experiments/comparative_review_sensitivity.py` with NumPy/pandas/scikit-learn in the existing environment. The JSON specification was saved before the new analysis was executed; it is post-hoc, not preregistration. Five-fold GroupKFold uses the 33 development source parents. Each fold refits StandardScaler and Ridge(alpha=1) using one or nine features, with error targets from the frozen public segmenter, or uses training-fold mean error. Predictions are clipped to [0,1]. Pooled OOF image-level MAE is reported; held-out parents never fit that fold's error model. This is not routing MAE. Per-image fold predictions are saved for all six variants/targets. The final test router and weights are unchanged.

Random routing repeats uniform permutations with seeds 0–999, fixed 30/40 accepted, 10/40 refined. Central 2.5%/97.5% assignment quantiles summarize these frozen test estimates, not sampling uncertainty. No masks or estimators are refit and no model is selected. Source/model/protocol SHA256 values and unrounded results are in `results/comparative_review/sensitivity_summary.json`. Numeric summaries and protocol are included in the Overleaf ZIP; full code and per-image analyses remain in the repository. The recording transcript and supplied PDF texts remain local review inputs.

## Current test-only plot revision

See TEST_FIGURE_REVISION.md. Figure 3 is now a double-column, test-only risk–coverage/error–compute figure with all 40 accepted counts, 1,000 random assignments, a fixed-action parent-bootstrap router band, simple controls and unattainable oracle. The old stacked development ECDF / four-point test plot descriptions are historical. Full-coverage routing gives 5.16 pp with ten RF calls; constant-R and fast-error priority coincide there. Fresh full-coverage timing is 40.48 versus 135.40 ms/input for RF-all, about 30%, distinct from Table 2. Helvetica text is outlined at 9.2 pt.
