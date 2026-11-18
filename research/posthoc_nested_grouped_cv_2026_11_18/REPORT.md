# Post-hoc nested grouped evaluation — 18 November 2026

**Separate results for author review. The manuscript, bibliography, frozen results, figures, PDF and existing Overleaf/reviewer ZIPs have not been edited.**

## Finding and change from the frozen 40-image experiment

On 227 out-of-fold images, the router has an accepted-case area MAE of **4.44 pp**, compared with **3.52 pp** for the inner-development median on the same 171 accepted images. Median minus router is **−0.92 pp**, with a paired source-parent bootstrap interval of **[−1.86, −0.15] pp**. The corresponding frozen 40-image point difference was −0.22 pp with an interval including zero. This new conditional interval favours the median prior; the earlier statement that the two could not be distinguished no longer describes the pooled post-hoc result. It does not establish that a prior outperforms routing on other datasets or stronger estimators.

The router also beats fixed-seed random routing here: **6.01 − 4.44 = 1.57 pp**, with paired interval **[0.79, 2.46] pp**. The frozen 40-image random-minus-router interval included zero. At full coverage, selective refinement retains a lower error than refining every image: router **5.09 pp**, RF all **5.60 pp**, difference **0.52 pp [0.10, 0.88]**. This difference is smaller than the frozen 1.31 pp.

The median prior does **not** beat the router in every fold: at nominal 75% coverage fold 1 favours the router (3.12 versus 3.76 pp); the other four fold point estimates favour the median. The router varies from **3.12 to 7.02 pp** across folds. The result supports checking area priors and deferral composition, rather than a universal claim that routing or priors are superior.

## Protocol and provenance

- All 227 eligible images and 133 filename source-parent groups were evaluated out of fold exactly once. The 44 previously inspected validation parents remain excluded; overlap is zero. No additional dataset was introduced.

- Parent bucket `b = int(SHA256("agriai-routing-v1:" + parent), 16) % 100`. Outer fold `f` uses `(b + 20*f) % 100`: train below 60, development 60–79, outer test 80–99. These are five cyclic **parent-hash-bin folds**, not balanced GroupKFold. Fold 0 is exactly the frozen split. Each outer complement has one fixed inner train/development split; no hyperparameter search or final refit on development occurs.

- The 32-tree pixel forest is trained only on inner-training masks (1,024 uniform pixels/image, depth 12, minimum leaf 10, square-root features, seed 20261116). Two scaled ridge regressors with alpha 1 learn absolute estimator errors only on inner development. Preview threshold, nine diagnostics, refinement penalty and assignment solver are unchanged. Development mean/median and OLS area calibration use inner development only.

- Outer predictions and actions were saved before opening that fold’s test masks for scoring. All 227 released mask files were separately checked against rasterized source polygons and matched exactly. The target remains whole-boll polygon-union image area, including released padding, rather than lint area, boll count or an agricultural outcome.

- Per-fold budgets are `Q = ceil(0.75*n_test)` automated outputs and at most `K = floor(0.25*n_test)` refinements. Pooled values sum accepted-case errors across folds and divide by total accepted images; they are not unweighted fold averages. Priors at 75% reuse router acceptance; heuristic/random policies use their own accepted images.

- Pointwise percentile intervals use 2,000 common source-parent bootstrap resamples with seed 20261116. The pooled analysis resamples all 133 out-of-fold parents; each fold resamples its test parents. Predictions and actions stay fixed; there is no refitting, re-routing or multiplicity correction. These conditional intervals omit training variability and the dependence induced by overlapping training sets. Filename groups are not verified independent plants, fields or sites.

- This protocol was saved before new fitting at **2026-11-18T12:58:55.617843+00:00**. Dataset, exclusion, code and original tracked-file hashes are archived. The collection and frozen split had already been inspected, so this is a post-hoc internal robustness analysis, not a new prospective or external validation.

### Fold sizes

| Outer fold | Train images / parents | Development images / parents | Test images / parents |
| --- | --- | --- | --- |
| 0 | 131 / 78 | 56 / 33 | 40 / 22 |
| 1 | 121 / 72 | 50 / 28 | 56 / 33 |
| 2 | 144 / 82 | 33 / 23 | 50 / 28 |
| 3 | 146 / 83 | 48 / 27 | 33 / 23 |
| 4 | 139 / 84 | 40 / 22 | 48 / 27 |

## Pooled policy results

Errors are percentage points of image area. Intervals below are conditional source-parent bootstrap intervals. Actual pooled nominal-75% coverage is **171/227 = 75.33%**. Router refinement is **52/227 = 22.91%**; full-coverage router refinement is **56/227 = 24.67%**. No new inference-latency claim is made. Original timings must not be paired with these new pooled MAEs.

### Nominal 75% coverage

| Policy | MAE (pp) | 95% interval (pp) | Accepted | Refined |
| --- | --- | --- | --- | --- |
| Calibrated Fast (OLS) | 4.168 | [3.723, 4.653] | 171 | 0 |
| Clipping | 7.182 | [5.133, 9.648] | 171 | 56 |
| Constant-R | 4.203 | [3.578, 4.862] | 171 | 23 |
| Development mean | 4.265 | [3.862, 4.699] | 171 | 0 |
| Development median | 3.518 | [3.042, 4.026] | 171 | 0 |
| Disagreement | 5.005 | [4.050, 6.050] | 171 | 56 |
| Router | 4.438 | [3.618, 5.474] | 171 | 52 |
| Fast-error priority | 4.548 | [3.929, 5.172] | 171 | 56 |
| Random (seed 20261116) | 6.009 | [4.897, 7.256] | 171 | 56 |

### Full coverage

| Policy | MAE (pp) | 95% interval (pp) | Accepted | Refined |
| --- | --- | --- | --- | --- |
| Calibrated Fast (OLS) | 4.930 | [4.343, 5.553] | 227 | 0 |
| Clipping | 7.542 | [5.602, 9.765] | 227 | 56 |
| Constant-R | 5.212 | [4.172, 6.392] | 227 | 56 |
| Development mean | 5.068 | [4.507, 5.681] | 227 | 0 |
| Development median | 4.763 | [4.084, 5.497] | 227 | 0 |
| Disagreement | 4.935 | [4.195, 5.762] | 227 | 56 |
| Router | 5.086 | [4.287, 5.991] | 227 | 56 |
| Fast only | 8.568 | [6.343, 11.002] | 227 | 0 |
| Fast-error priority | 5.212 | [4.172, 6.392] | 227 | 56 |
| Random (seed 20261116) | 7.553 | [5.886, 9.548] | 227 | 56 |
| RF all | 5.604 | [4.806, 6.441] | 227 | 227 |

## Paired differences from the router

Positive values favour the router; negative values favour the comparator. Every 75% prior comparison uses exactly the router’s accepted images. Random and other routing rules have the same target coverage and capacity, but their own accepted sets. Full-coverage comparisons use all images.

### Nominal 75% coverage

| Comparator minus router | Difference (pp) | Paired 95% interval (pp) |
| --- | --- | --- |
| Calibrated Fast (OLS) | -0.269 | [-1.248, +0.563] |
| Clipping | +2.744 | [+0.554, +5.173] |
| Constant-R | -0.235 | [-1.201, +0.365] |
| Development mean | -0.173 | [-1.234, +0.722] |
| Development median | -0.920 | [-1.859, -0.145] |
| Disagreement | +0.567 | [+0.015, +1.087] |
| Fast-error priority | +0.110 | [-0.854, +0.773] |
| Random (seed 20261116) | +1.571 | [+0.793, +2.457] |

### Full coverage

| Comparator minus router | Difference (pp) | Paired 95% interval (pp) |
| --- | --- | --- |
| Calibrated Fast (OLS) | -0.155 | [-1.081, +0.613] |
| Clipping | +2.457 | [+0.666, +4.615] |
| Constant-R | +0.126 | [-0.451, +0.978] |
| Development mean | -0.018 | [-0.939, +0.789] |
| Development median | -0.322 | [-1.250, +0.438] |
| Disagreement | -0.150 | [-0.485, +0.154] |
| Fast only | +3.483 | [+1.483, +5.791] |
| Fast-error priority | +0.126 | [-0.451, +0.978] |
| Random (seed 20261116) | +2.467 | [+1.124, +4.166] |
| RF all | +0.518 | [+0.105, +0.881] |

## Every fold

All policy point estimates are given below. Every per-fold policy interval and paired comparator interval is in the two accompanying CSV files at full precision.

### Nominal 75% coverage: per-fold MAE (pp)

| Policy | Fold 0 | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Pooled |
| --- | --- | --- | --- | --- | --- | --- |
| Calibrated Fast (OLS) | 3.882 | 4.766 | 4.211 | 3.777 | 3.938 | 4.168 |
| Clipping | 7.939 | 6.373 | 10.028 | 5.285 | 5.806 | 7.182 |
| Constant-R | 4.115 | 2.893 | 6.034 | 4.923 | 3.373 | 4.203 |
| Development mean | 3.992 | 4.715 | 3.926 | 4.182 | 4.381 | 4.265 |
| Development median | 3.525 | 3.757 | 3.878 | 3.851 | 2.621 | 3.518 |
| Disagreement | 5.430 | 3.128 | 7.915 | 3.997 | 4.467 | 5.005 |
| Router | 3.742 | 3.122 | 7.017 | 5.084 | 3.382 | 4.438 |
| Fast-error priority | 4.990 | 2.883 | 5.948 | 5.315 | 4.111 | 4.548 |
| Random (seed 20261116) | 4.509 | 3.635 | 8.997 | 6.947 | 6.222 | 6.009 |

### Full coverage: per-fold MAE (pp)

| Policy | Fold 0 | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Pooled |
| --- | --- | --- | --- | --- | --- | --- |
| Calibrated Fast (OLS) | 5.520 | 5.292 | 5.185 | 3.898 | 4.461 | 4.930 |
| Clipping | 6.874 | 7.025 | 11.012 | 4.496 | 7.183 | 7.542 |
| Constant-R | 5.159 | 3.314 | 8.601 | 4.586 | 4.370 | 5.212 |
| Development mean | 5.884 | 5.254 | 4.954 | 3.986 | 5.035 | 5.068 |
| Development median | 6.011 | 4.602 | 4.920 | 3.714 | 4.469 | 4.763 |
| Disagreement | 5.464 | 3.261 | 7.071 | 5.105 | 4.106 | 4.935 |
| Router | 5.159 | 3.169 | 7.469 | 4.733 | 5.021 | 5.086 |
| Fast only | 7.702 | 7.050 | 12.560 | 7.344 | 7.747 | 8.568 |
| Fast-error priority | 5.159 | 3.314 | 8.601 | 4.586 | 4.370 | 5.212 |
| Random (seed 20261116) | 7.077 | 4.980 | 11.758 | 6.358 | 7.392 | 7.553 |
| RF all | 6.468 | 3.895 | 7.558 | 5.180 | 5.131 | 5.604 |

### Key per-fold paired intervals

| Fold | Median minus router (pp, 95%) | Random minus router (pp, 95%) |
| --- | --- | --- |
| 0 | -0.217 [-1.231, +0.715] | +0.767 [-0.629, +1.814] |
| 1 | +0.635 [-0.259, +1.580] | +0.513 [-0.394, +1.723] |
| 2 | -3.138 [-7.197, -0.554] | +1.980 [+0.193, +4.413] |
| 3 | -1.233 [-2.267, -0.153] | +1.863 [-0.357, +5.403] |
| 4 | -0.761 [-1.523, -0.040] | +2.840 [+1.253, +5.009] |

## Random-assignment distribution

The pooled 1,000-seed median random MAE is **7.629 pp**, with 2.5–97.5% assignment range **[6.470, 8.752] pp**. This describes allocation randomness conditional on fitted models; it is not a bootstrap confidence interval. The frozen seed 20261116 gives **6.009 pp**, again especially favourable to random (below all 1,000 seed-0–999 draws). No one of these 1,000 pooled draws beats the router. Each seed is reset in each outer batch, matching the per-batch RNG convention; pooled fold assignments therefore share a seed.

| Scope | Random median MAE | 2.5–97.5% assignment range | Fixed seed MAE |
| --- | --- | --- | --- |
| pooled | 7.629 | [6.470, 8.752] | 6.009 |
| fold_0 | 7.328 | [5.445, 9.298] | 4.509 |
| fold_1 | 6.063 | [3.528, 8.510] | 3.635 |
| fold_2 | 10.995 | [7.744, 14.238] | 8.997 |
| fold_3 | 6.715 | [4.523, 8.874] | 6.947 |
| fold_4 | 6.830 | [4.570, 9.122] | 6.222 |

## Foreground composition and estimator quality

The 56 deferred images average **12.926%** reference foreground, compared with **5.929%** for the 171 accepted images. Deferral withholds **41.656%** of the total reference foreground while withholding 24.67% of images. Deferred mean foreground is higher in every fold, although fold 3 differs only slightly. This preserves the original composition finding (17.09% versus 6.13%, and 48.17% withheld foreground on the original 40-image split). It does not measure a grower’s loss from deferral.

| Scope | Accepted | Refined | Accepted mean foreground (%) | Deferred mean foreground (%) | Foreground withheld (%) |
| --- | --- | --- | --- | --- | --- |
| pooled | 171 | 52 | 5.929 | 12.926 | 41.656 |
| fold_0 | 30 | 10 | 6.130 | 17.090 | 48.168 |
| fold_1 | 42 | 13 | 4.614 | 11.570 | 45.532 |
| fold_2 | 38 | 12 | 6.965 | 12.335 | 35.868 |
| fold_3 | 25 | 7 | 7.125 | 7.651 | 25.573 |
| fold_4 | 36 | 10 | 5.372 | 15.146 | 48.451 |

Pooled mean/median reference area is **7.655% / 5.806%**. Mean IoU is **0.219** for Fast and **0.171** for RF. RF reduces absolute area error on **56** images, increases it on **165**, and ties on **6**. Mean refinement benefit is **2.965 pp**, median **-0.564 pp**. These are outer-test out-of-fold diagnostics, not the frozen 56-image development headroom result. The weak-estimator concern remains. No modern segmenter, second dataset, agronomist evaluation or harvest/yield outcome was added.

## Verification and deliverables

- Fold 0 reproduced all frozen Fast/RF measurements, nine preview features, references, error predictions, all six original-policy action arrays and 3.741914440104167 pp router MAE (maximum numerical measurement difference below 1e−12).

- A separate cached replay reconstructs actions and controls from inner-development records and checks every pooled/per-fold MAE, all paired intervals and all 6,000 scope-by-seed random results. It requires no images or model deserialization.

- All 277 existing tracked files were SHA-256 checked and remained byte-identical. A final preservation check also covers the existing external Overleaf ZIP. No paper text, citation, figure or frozen reported number was changed.

- The supplied CVF page was retrieved successfully. Its publisher BibTeX lists *Beyond Green* in CVPR Workshops 2026, pp. 9777–9786; the exact export is saved under `research/cvf_beyond_green_2026_11_18/`. The paper bibliography remains unchanged pending your review.

Files: `policy_metrics_pooled_and_per_fold.csv`, `paired_comparisons_pooled_and_per_fold.csv`, `out_of_fold_measurements.csv`, `policy_predictions.csv`, `fold_plan.csv`, `random_assignment_1000_seeds.csv`, `diagnostics.json`, per-fold caches/models, protocol, hashes and replay script. All result files are new and explicitly post-hoc.

**Next decision:** review these numbers before any manuscript revision. The appropriate new claim is a stronger internal caution about priors and selection composition, with clear fold sensitivity; this evaluation does not supply broader crop/site evidence or establish oral-presentation suitability.
