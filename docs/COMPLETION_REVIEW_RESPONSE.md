> Latest presentation status: see PRESENTATION_REVIEW_RESPONSE.md (six pages, 16 references, native-resolution Figure 3, professor placeholders). This document records the preceding revision.

# Final completion review — November 17, 2026

The current manuscript has six pages, four figures, four tables, Algorithm 1 and 20 alphabetic references. This response supersedes earlier five-page/two-figure status notes. All added analyses are post-hoc; no forest/error-model refitting or new independent test data are claimed.

## Scientific thesis

The abstract and conclusion now state the empirical finding: a selective pipeline can look effective against random assignments while an area prior matches or improves its point MAE. The development mean gives 5.88 pp, below both raw estimators at full coverage; the development median gives 3.52 versus routing 3.74 on the same accepted images. These are sample point comparisons, not statistically established dominance. Their paired intervals include zero. The contribution is a requirement to report priors and deferral composition alongside routing risk; it is not a claim of a new strong segmentation architecture.

## Every requested addition

| Comment | Action and evidence |
|---|---|
| Reference/estimate scatter | Added single-column Figure 4 from all 40 test cases. X is reference area, Y predicted area; Fast open and RF filled; shapes distinguish accept/refine/defer. Equality line shown. It uses frozen predictions, not a newly fitted visual trend. |
| Public qualitative strip | Added Figure 3: actual RGB, released polygon-union reference, Fast and RF masks for three test cases. Error labels are computed from cached area fractions. Cases are selected post-hoc: median-ranked Fast error among accepted cases; largest measured help/harm among refined cases. RF on the accepted example is an offline counterfactual. |
| Complete optimization | Added the minimized sum of action costs with exact output-count and maximum-refinement constraints. Algorithm 1 specifies capacity slots, their costs, minimum-cost assignment and the strict predicted-benefit test before native RF. Unused refinement capacity returns Fast. |
| Who is deferred? | Added a dedicated paragraph: 30 accepted images have mean reference area 6.129973%; ten deferred images 17.089760%. Deferred images contain 48.167740% of summed reference foreground across the 40 equal-sized grids. These sums are image composition, not unique physical crop area or grower value. |
| Mean-prior versus full router interval | Added development-mean-minus-router difference 0.725531 pp, paired source-parent bootstrap 95% interval [−0.292653, 1.556458]. Fits/parameters stay fixed during resampling. |
| Baselines in both risk/compute panels | Added development-median prior and calibrated Fast at every output count, using the router's accepted set but zero RF inference. Selection costs are charged: full preview diagnostics, both error regressors, assignment, decoding and records. Five timing blocks give 4.5895 / 4.6161 ms/input at 75% coverage. The selector is inherited; these are not independently learned acceptance policies. |
| Figure labels/styles | Replaced tangled end labels with a compact two-row legend, expanded the right panel, moved Fast-only inside its axes, and used distinct markers/line patterns. Both new baseline points are labelled. All plot text is outlined Helvetica, 9.2 PDF points at final size. |
| Small/weak experiment | Retained one explicit limitations paragraph: one dataset, 40 images from 22 filename groups, weak estimators, missing local/field/expert evidence. Repeated routes/timings do not increase the sample. |
| Funding acknowledgment | No verified grant/funder wording was supplied. No acknowledgment or grant number was invented. An author may add approved wording before upload. |

## Arithmetic coincidences checked independently

1. Development mean reference foreground: **6.352621428571428%**.
2. Test MAE for predicting Fast's absolute error using its development-mean absolute error: **6.351729979073660 pp**.
3. Development OOF fold-mean Fast-error prediction MAE: **7.696389993383897 pp**.
4. Test raw-Fast measurement MAE: **7.702079589843749 pp**.

Both pairs round alike at two decimals, but concern different quantities. The standalone reviewer replay prints all four. Deferral counts and statistics are saved in results/area_calibration_review/deferral_audit.json; paired comparisons in paired_area_comparisons.json.

## Scientific/wording corrections

- The review quoted 31 ms for full-coverage routing, but 31.29 ms is the 75%-coverage timing in the current Table 2. The separate full-coverage timing experiment measured 40.48 ms versus 135.40 for RF-all. The paper does not attach the 75%-coverage time to the full-coverage result.
- The title already has an explicit line break after the colon; retained and visually checked. “Verification” is consistent in title, abstract, method and pipeline. Selective processing describes its action, not a separate task.
- Defined preview, native resolution and percentage points in the introduction, source parent in the dataset protocol, and constant-R at policy definition.
- Rewrote the question-opening abstract and weak ending around the area-prior finding. The conclusion states the same thesis and keeps limits in one paragraph.
- Removed edit-history wording (“original”, “revised timings”, “review-triggered”, retained-log discussion) from rendered prose. Meaningful post-hoc status remains explicit.
- Removed the dangling “Figure 2 instead reports…” sentence. Citations now attach to DINOv2/probes, stress tests, shortcut learning and leakage where those ideas are discussed, instead of a five-reference code-documentation pile.
- No claims of agricultural usefulness, safety, causal treatment change or independent-field generalization were added.

## Code access and practical submission step

The intended remote is https://github.com/harshitha-8/aai_2027.git, matching the user's specified repository. Privacy has not been changed. A public webpage fetch did not establish anonymous access; the manuscript does not assert the repository is reviewer-accessible.

Created releases/AgriAI2027_Reviewer_Reproduction.zip with public cached predictions/references, manifests, numerical scripts and frozen public-model records. It excludes private UAV photos, GPS and feature caches. It has a tested standalone entry point, reproduce_cached.py, that reproduces the central metrics, calibration parameters, deferral composition and rounding checks without the private repository or original image downloads. Image-based timing/figures additionally require the public image release, clearly stated in its README. Private-data audit replication remains unavailable from the public-only archive.

The author must actually attach/share the reviewer bundle where the submission system permits; packaging it is not conference submission. If supplemental uploads are unavailable, an approved reviewer-accessible code location is still needed. The Overleaf ZIP includes the reproduction bundle as a separate unused attachment so it is delivered together; a separate downloadable copy is also provided. No external upload to a conference was made.

## Format and visual checks

Four table captions remain below tables. Algorithm 1 uses the author kit's algorithm header convention. Figure labels meet nominal nine-point guidance, diagrams use embedded Type 1 fonts, plot text uses paths, and figures are interpretable without colour. Raw photographic crops retain their true RGB data. No CID, Identity-H or Type 3 fonts, hyperlink annotations or bookmarks are allowed in the final compiled PDF check. Style/BST bytes match the supplied kit. No margins, font sizes, spacing or page breaks were altered to force a page count.
