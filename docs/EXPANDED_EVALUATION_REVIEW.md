> This records the expanded-evaluation stage. The latest prose and figure changes are in [WRITING_AND_FOLD_REVIEW.md](WRITING_AND_FOLD_REVIEW.md); its case selection and figure descriptions supersede the earlier presentation bullets below. Experimental results are unchanged.

# Expanded evaluation and manuscript review — 18 November 2026

The 227-image grouped evaluation and a fixed boosted-pixel-refiner check are complete. These are explicitly post-hoc internal analyses on the same public collection, not independent field evidence. No acceptance score or oral-selection prediction is supported.

## What was run

Five outer parent-hash-bin folds use the original SHA256 salt and rotated 60/20/20 train/development/test cutoffs. All 227 eligible images (133 source-parent IDs) occur in outer test exactly once; 44 previously inspected validation parents remain excluded. Fold 0 reproduces the original 131/56/40 partition. Routing, priors and calibration are fitted from the inner-development data of each fold. No hyperparameter search or test-based threshold selection occurred.

The refiner check uses scikit-learn HistGradientBoostingClassifier: 200 stages, rate 0.1, 31 leaves, leaf minimum 20, L2=1, balanced class weights from training pixels, early stopping off, probability threshold 0.5. The same 1,024 uniform pixels/image and seed are retained. Features are the original ten plus 3/21-window RGB means and grayscale standard deviations, intensity, saturation and absolute grayscale Laplacian (21 total). No working torch/torchvision training installation was present, so no neural/MPS result is claimed.

All five fits finished in under ten minutes total. Development masks chosen by fixed source-hash ranks 0, floor(n/2), n−1 were inspected. They are nondegenerate but show substantial false positives. The model is an alternative with higher mean IoU, not a modern segmentation benchmark or a generally superior area estimator. Its poor area outcomes are retained.

## Pooled results

| Refiner | Mean IoU | Router 75 MAE | Median same cases | Random 75 MAE | Router full MAE | Refine all MAE |
| --- | --- | --- | --- | --- | --- | --- |
| RF | 0.171 | 4.438 | 3.518 | 6.009 | 5.086 | 5.604 |
| HGB | 0.290 | 4.088 | 3.853 | 8.627 | 7.404 | 13.614 |

All MAEs are percentage points of image area. Nominal 75% coverage pools 171 accepted images (75.33%); each outer batch applies its own rounded capacities. RF routing uses 52 native calls, HGB 22, against a summed cap of 56. Priors reuse the corresponding router accepted set. Random seed 20261116 uses its own accepted set; its repeated-seed assignment distribution is available separately.

## Paired uncertainty

Positive comparator-minus-router differences favour routing. Intervals are pointwise 2,000-parent percentile bootstrap intervals conditional on fitted models and fixed actions, without refitting, re-routing or multiplicity correction. Pooled resampling treats filename source parents as the units; this omits model-training variability and dependencies from overlapping training sets.

| Refiner | Comparator | Difference (pp) | Paired 95% interval |
| --- | --- | --- | --- |
| RF | development_median_75 | -0.920 | [-1.859, -0.145] |
| RF | random_routing_75 | +1.571 | [+0.793, +2.457] |
| RF | refine_all_100 | +0.518 | [+0.105, +0.881] |
| RF | calibrated_fast_100 | -0.155 | [-1.081, +0.613] |
| HGB | development_median_75 | -0.235 | [-0.840, +0.353] |
| HGB | random_routing_75 | +4.539 | [+2.966, +6.317] |
| HGB | refine_all_100 | +6.210 | [+3.411, +8.969] |
| HGB | calibrated_fast_100 | -2.473 | [-4.405, -0.852] |

The RF median-minus-router interval now excludes zero, unlike the original 40-image comparison. With HGB it includes zero. Neither supports claiming a universal prior-versus-router ordering. A better mean mask IoU also fails to imply lower area MAE: class-balanced HGB predicts too much foreground. No second model was chosen to replace this unfavourable result.

## Per-fold central results

| Refiner | Fold | Inputs | Accepted | Refined | Router MAE | Median MAE | Random MAE |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF | 0 | 40 | 30 | 10 | 3.742 | 3.525 | 4.509 |
| RF | 1 | 56 | 42 | 13 | 3.122 | 3.757 | 3.635 |
| RF | 2 | 50 | 38 | 12 | 7.017 | 3.878 | 8.997 |
| RF | 3 | 33 | 25 | 7 | 5.084 | 3.851 | 6.947 |
| RF | 4 | 48 | 36 | 10 | 3.382 | 2.621 | 6.222 |
| HGB | 0 | 40 | 30 | 0 | 4.204 | 4.879 | 7.533 |
| HGB | 1 | 56 | 42 | 6 | 2.660 | 3.356 | 7.309 |
| HGB | 2 | 50 | 38 | 12 | 5.585 | 4.268 | 9.835 |
| HGB | 3 | 33 | 25 | 0 | 4.778 | 3.873 | 7.529 |
| HGB | 4 | 48 | 36 | 4 | 3.600 | 3.128 | 10.565 |

Complete per-fold/pooled values and paired intervals for all 20 policy/coverage settings are in `results/posthoc_*_2026_11_18/policy_metrics_pooled_and_per_fold.csv` and `paired_comparisons_pooled_and_per_fold.csv`. The 1,000-seed distributions are in `random_assignment_1000_seeds.csv`.

## Additional native-area calibration control

After viewing HGB fold-0 area overestimation, a separate post-hoc protocol was recorded for clipped OLS calibration from native predicted area to reference area. Each calibration uses its inner-development references only and changes neither masks nor routing. This control is distinct from the initial refiner specification and does not count as a tuned refiner.

| Refiner | Coverage | Calibrated-native MAE | Minus router (pp, paired 95%) |
| --- | --- | --- | --- |
| RF | 75 | 3.560 | -0.878 [-1.667, -0.154] |
| RF | 100 | 4.353 | -0.733 [-1.526, +0.031] |
| HGB | 75 | 3.882 | -0.207 [-0.897, +0.483] |
| HGB | 100 | 4.629 | -2.774 [-4.794, -1.129] |

## Manuscript changes and checks

- Added a clearly labelled post-hoc outer-evaluation subsection and Table 4 covering both the original split and all 227 out-of-fold cases, with IoU and routing/prior/refine-all MAEs. Updated the abstract and conclusion to reflect the mixed results.

- Preserved the original measured Table 1–3 cells and cached statistical outputs. The acquisition crop strip and identical-value table were already absent in the starting draft. Removed the redundant scalar-area scatter to make space.

- Retained the corrected public 500×500 RF architecture and real masks. The caption explicitly identifies the baseline RF configuration; the same allocation interface is used for HGB. Public qualitative examples remain unchanged, including the explicit near-empty-RF caveat. No pre/post-treatment labels were added to public images.

- Risk/paired figure uses the same frozen measurements with 9.2 pt source labels, outlined text and line/marker distinctions. The preview was shown before replacement. Programmatic text/text, text/marker, text/axis and boundary checks found no collisions.

- Used the publisher-exported CVF proceedings entry for Beyond Green (9777–9786). Added the verified Friedman gradient-boosting reference. The bibliography remains alphabetical under the supplied style.

- Preserved the professor placeholders exactly: `[Professor name]`, `[Professor affiliation]`, `[Professor email]`. Complete these manually as requested before submission. No funding or additional author details were invented.

- The repository remains private; a cached reviewer ZIP is supplied for author-controlled sharing. It has not been uploaded to a submission service.

Validation details, page/font/citation checks and ZIP-import replay are recorded under `output/qa/expanded_submission_verification.json` and `research/expanded_evaluation_paper_2026_11_18/`.

## What remains unresolved

The work now has broader internal evaluation and a second classical estimator. It still has one public proximal-image collection, no modern pretrained segmentation comparison, no independent field validation, no local UAV lint references and no measured grower decision outcome. The boosted refiner’s raw area error prevents claiming that the weak-estimator concern has been removed. These limitations are stated in the paper. The appropriate workshop fit is reliability analysis and performance benchmarking under Applications and Real-World Deployment of AI; no field deployment claim is made.
