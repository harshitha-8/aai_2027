> Latest presentation status: see PRESENTATION_REVIEW_RESPONSE.md (six pages, 16 references, native-resolution Figure 3, professor placeholders). This document records the preceding revision.

> **Current final completion:** Six pages, four figures, four tables, Algorithm 1 and 20 references. See COMPLETION_REVIEW_RESPONSE.md. Added reference-backed scatter/cases, prior/calibration curves, deferral composition and reviewer reproduction bundle; earlier five-page/two-figure descriptions below are historical.

# Response to the latest scientific and format review

## Current deliverable

The revised manuscript is five pages, within the six-page maximum, with two figures, four tables and 20 cited references. It centres the public whole-boll verification experiment. The local acquisition audit is one paragraph plus Table 1; the embedding map and unannotated local mask gallery are removed. Table captions are below tables. Supplied style/BST files are unchanged. Older documents describe historical versions; this response and the active manuscript supersede those descriptions.

## 1. Lucky random baseline and uncertainty

The abstract now compares 3.74 pp routing MAE with the 1,000-assignment median 7.33 pp and immediately states that this is variability conditional on one test batch. The main results give the central assignment range [5.45, 9.30]. Table 2 retains the original single-seed 4.51 result as a clearly identified reproducibility reference. Its paired random-minus-router bootstrap interval [−0.63, 1.81] refers to that one assignment, not the random distribution. The router's own interval [2.53, 5.49] concerns parent resampling of fixed selected predictions. These are different estimands; the central assignment range is not converted into a claim of population-level superiority or extra independent test images.

## 2. Audit connection and same-day labels

The abstract's earlier causal-sounding inference from metadata predictability to invalid area measurement has been removed. The compressed audit supplies motivation only: the data permit an alternative explanation of label accuracy; it does not establish which cues image models used. Image-level labels also provide no pixel-area reference, a separate measurement-validity issue. All UAV images carry September 29, 2025 dates; pre/post are explicitly supplied folder categories, without verified matched temporal plots or treatment changes. No chronological/treatment interpretation is inferred. Quantitative area results use the public whole-boll dataset only; this is not cross-dataset transfer validation.

## 3. Area calibration and reference priors

Executed post-hoc baselines using only the existing 56 development references. An OLS model with intercept fits true area on a0, and clips predictions to [0,1]. No test-driven hyperparameter search is used. Mean/median priors use development references only. Reference mean foreground is 6.352621% on development and 8.869920% on test.

| Estimator | Full 40 MAE (pp) | Same router-accepted 30 MAE (pp) |
|---|---:|---:|
| Development mean | 5.884033 | 3.992397 |
| Development median | 6.010780 | 3.524960 |
| Calibrated Fast OLS | 5.519897 | 3.881837 |
| Raw Fast | 7.702080 | 6.028233 |
| RF all | 6.467640 | 4.754120 |
| Error router | 5.158503 | 3.741914 |

OLS intercept is 0.0540418754 and slope 0.1087386457. The median prior's lower same-case point error is reported prominently; its paired difference interval [−1.23, 0.79] includes zero. Calibrated-minus-full-router difference is 0.3614 pp, interval [−0.64, 1.17]. Same-30 comparisons inherit the frozen router's accepted set; they are retrospective estimator controls, not independently learned acceptance policies. These findings weaken the need for refinement routing rather than being used to claim a new success. Original forest/ridge weights and split manifest remain unchanged.

## 4. Weak base estimators

Mean IoUs 0.270 and 0.178 remain explicit, alongside area error and calibrated/prior baselines. The paper no longer presents gains over weak raw estimators as evidence of robust segmentation or deployment. Raw Fast's signed bias is +0.171523 pp despite MAE 7.702080; aggregate over-segmentation is not established because opposite errors cancel. Calibration's shrinkage is therefore not described as proof of systematic over-segmentation. Strong modern segmentation baselines and independent collections have not been added; this empirical limitation remains unresolved and is acknowledged in the conclusion.

## 5. Timing ordering

Re-ran the eight Table 2 policies with frozen models, one warm-up per policy, then five randomized-order blocks on the same 40 inputs. Main table and compute panel use these new medians; the panel adds timing IQRs. Full per-pass values, order and quartiles are saved. Timings include decoding, each policy's required diagnostics, selected RF computation and output records. Original timing sessions remain preserved but are superseded for Table 2.

| Policy | Median ms/input | IQR |
|---|---:|---|
| Fast only | 2.33 | 2.32–2.34 |
| RF all | 136.04 | 134.66–136.87 |
| Original random route | 34.25 | 33.57–34.93 |
| Clipping | 40.28 | 40.24–40.58 |
| Disagreement | 42.75 | 42.51–42.83 |
| Fast-error priority | 35.53 | 35.23–35.74 |
| Constant-R | 8.50 | 8.48–8.51 |
| Error router | 31.29 | 31.17–31.57 |

Separate three-pass randomized per-image RF-only profiles charge 26.42 ms per all-input for the router-selected images, 31.23 for random, 38.01 for clipping, and 38.82 for disagreement. This supports input-dependent selected-set cost as part of the ordering. These separate microprofiles are not an exact decomposition of complete runs and do not prove tree-path execution is the sole cause. The text makes no general claim that extra diagnostics reduce runtime. The older full-coverage fresh-timing experiment is distinct from the revised 75%-coverage timing blocks.

## 6. Sample size

The evaluation is still 40 images from 22 source parents, not 40 independent fields. Repeated assignments and timing passes do not enlarge that test sample. Source-parent bootstrapping, grouped development folds and explicit post-hoc scope remain. No new physical field identities, specialist outcomes or independent-site evidence were invented. This concern is bounded, not empirically eliminated.

## 7. Tone, flow and novelty

The introduction now defines one decision problem and three contributions. The audit is motivation, not a second validation claim. Unannotated figures and tangential references are removed. Internal-process phrasing such as “review-triggered” is removed; scientifically relevant post-hoc status is retained. Findings now explain what the constant and calibrated alternatives imply before discussing deployment limits. The abstract explicitly states the limited evidence that learned refinement routing is needed.

## Table 3 7.70 coincidence

Recomputed from stored OOF records and original test measurements:

- Development OOF fast-error training-fold-mean MAE: **7.696389993383897 pp**.
- Test raw-fast measurement MAE: **7.702079589843749 pp**.
- Difference: approximately **0.00568959646 pp**.

Both round to 7.70 at two decimals, but they have different targets, samples and computations. This is not a pasted Table 2 value. Table 3's caption explicitly identifies error-prediction MAE.

## Presentation and author kit

- Removed old Figures 2 and 4 from the paper and Overleaf dependencies; historical exploration remains in the repository.
- Figure 1 now uses an actual 500×500 public test image (first cached test row) and predictions from the same frozen segmenter used in the evaluation. Its citation/provenance identify the public source. No 512×512 local UAV input is shown.
- Twenty relevant references retained, alphabetized by unchanged AAAI BST. Removed six less-central representation/LLM/counting-robustness/slicing/projection references. Requested editorial notes are absent; uncertain bibliographic details were not invented to replace them.
- All four table captions moved below their tables, as required by the supplied kit's Table Captions section. Earlier checks missed this requirement; corrected here.
- Kit's compliance list explicitly requires CID/Identity-H language-support fonts to be outlined/removed. Earlier checking understated that wording; corrected here. The remaining figure PDFs have outlined text or embedded Type 1 fonts. The compiled paper is checked for no CID/Identity-H/Type 3 fonts, no URI annotations and no bookmarks.
- The risk/compute plot uses distinct markers/line styles and direct labels; the architecture has text-labelled branches. Both remain interpretable in grayscale. Labels meet nominal nine-point guidance at final size.
- Five US Letter pages, unchanged margins/style, standard ten-point references. The freed space is not filled to reach six pages artificially.

## Reproduction

New code: experiments/area_calibration_review.py; experiments/repeated_timing_review.py; experiments/timing_selection_costs.py; experiments/paired_area_comparisons.py. Results: results/area_calibration_review/. Rebuild table rows with scripts/update_routing_table.py and figure with scripts/make_dense_test_figure.py. Architecture source: figures_src/verification_architecture_paper_picture.tex; public artwork provenance: manuscript/figures/assets/evaluated_public_provenance.json.

Formatting correctness does not establish acceptance, architectural novelty, independent field generalization or human-only authorship. The manuscript is AI-assisted and requires final author approval before submission.
