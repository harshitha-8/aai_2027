# Final presentation review response — November 17, 2026

This response supersedes the presentation status in earlier review notes. The current manuscript has six US-letter pages, four figures, four tables, Algorithm 1 and 16 cited references. The supplied AAAI 2027 STY/BST are unchanged. No new model, test prediction, routing action, timing or tabulated performance value was introduced in this revision.

## 1. One title and one measurement scope

The title is **Accept, Refine, or Defer: Area Priors and Deferral in Cotton-Boll Verification**. Figure 1 now says “COTTON-BOLL VERIFICATION,” and the method heading is “Budgeted Whole-Boll Verification.” The measured target remains the public whole-boll polygon union, including visible shells. Nothing in the revision establishes exposed-lint accuracy, boll-count accuracy, physical field area or agronomic utility.

## 2. Author and acknowledgment fields

The author explicitly requested placeholders rather than an inferred professor identity. `main.tex` has three editable commands near the beginning: `ProfessorName`, `ProfessorAffiliation` and `ProfessorEmail`. These are visibly marked and must be completed before upload. Superscripts follow the supplied author-kit example. Harshitha Manjunatha’s existing details remain. The repository stays private and unconfirmed funding is omitted, as the author instructed. No professor name, funding agency, grant or approval was invented.

## 3. Honest availability statement

The paper no longer claims that reviewers can reach supplementary logs or a reviewer bundle. It says code, split manifests, cached public predictions and timing records are planned for public release after acceptance, identifies the currently private repository, links the public dataset, and keeps local UAV images private. The separate reproduction ZIP remains available to the author. It has not been uploaded to a venue or made accessible to reviewers automatically. The official workshop page checked November 17 specifies a six-page paper and does not advertise a supplement route; the existence of the ZIP does not establish a permitted upload route. Workshop source: https://agriai-workshop.github.io/aaai2027/.

## 4. Abstract, introduction and audit

The abstract now concentrates on the router/random comparison (3.74/7.33 pp), the matched-case median prior (3.52 pp) and deferred/accepted reference area (17.09%/6.13%). Numerical detail about full-coverage comparisons stays in the results. The introduction explicitly asks whether routing gains persist against development-fitted priors on the same accepted cases. The orphan sentence “The task is measurement verification” is removed.

The audit is one paragraph: 1,346 unique images; two pre/four post acquisition folders; the shared September 29, 2025 date; eight folder-pair holdouts; RGB/DINOv2 probes and metadata-only controls. It does not interpret the folders as a verified temporal sequence or infer what causal feature the image models use. Four citations used only in the longer audit were removed, leaving 16 used entries and no orphan bibliography entries.

The previous stress-diagnostic narrative is replaced with a concise description of excluding previously inspected source parents. That exclusion and the adaptive origin of the dataset/method choice remain disclosed. “More decisively” and the redundant sentence about no new independent test groups are removed; the small test set and conditional uncertainty are still stated.

## 5. Figure 2: fixed evidence, clearer comparison

The figure is 7.0 × 2.3 inches. Cached curve and compute CSVs are unchanged. The five labelled risk series are Random, Router, Median prior, Calibrated Fast and Oracle; disagreement, fast-error priority and constant-R appear as thin grey controls with one legend entry. Main series have distinct markers and line styles, not just colours. The one-row legend is below both panels and clear of axis labels. The left axis spans 0–12 pp and the caption identifies clipping of the random-assignment band. Random assignment variability and conditional parent-bootstrap uncertainty are distinguished.

The compute panel retains all ten measurements and uses fixed manual label positions with straight leaders. Filled markers indicate three-quarter coverage; hollow markers indicate the unmatched full-coverage references. A text-box/marker/axes collision audit reports no collisions. The candidate was shown in chat before replacing the active manuscript figure. Helvetica text is outlined at 9.2 PDF points, meeting the kit’s stricter 9-point requirement rather than using the feedback’s proposed 8 points. Chart strokes are at least 0.75 points. No LaTeX `trim` or `clip` is used.

## 6. Figure 3: native tiles, separated cases, honest padding

Every RGB/reference/Fast/RF tile is embedded from a 500 × 500 raster with resampling disabled. `pdfimages -list` reports 500 × 500 for all 12 tiles and approximately 1,020 dpi at the final 7-inch figure width. This replaces the previous plot-export downsampling. Each group has a heading and thin rule; each tile has a grey border. Reference labels give foreground area (%); Fast and RF labels give absolute area error (pp).

One illustrative case changed, not any experimental result:

| Case | Image | Reference (%) | Fast error (pp) | RF error (pp) |
| --- | --- | ---: | ---: | ---: |
| Accept (unchanged) | boll_074_026.jpg | 8.7100 | 2.6858300781 | 4.4748 |
| Old RF helps | boll_025_009.jpg | 4.2320 | 33.1703437500 | 3.8240 |
| New RF helps | boll_037_007.jpg | 1.0992 | 19.0851261719 | 1.0824 |
| RF harms (unchanged) | boll_072_029.jpg | 4.9444 | 2.5457183594 | 3.6796 |

The new RF-help image is the next-ranked refinement-benefit case among the same frozen refined cases. The caption states the reproducible display criterion: greatest benefit among refined cases with under 5% near-black pixels (maximum RGB channel below 5/255). Its near-black release pixels occupy about 3%, versus about 37% for the replaced example. All refined cases in which RF harms the estimate contain some release padding; the largest-harm example is retained and its padding disclosed. No image was cropped, repaired, replaced with generated content or given a new area denominator. The caption specifies the post-hoc selection and the RF counterfactual for the accepted case. These public proximal examples have no pre/post-defoliation labels.

## 7. Figure 4: estimator-specific plots

Fast and RF now have separate square panels with shared 0–64% limits and square-root scales on both axes. Both show the equality line. The same 40 test images and frozen three-quarter-coverage actions are used. Circles indicate accept, squares refine and dark triangles defer; accepted/refined markers remain open. The legend is outside the panels. Helvetica labels are 9.2 points and outlined. RF for unrefined images remains an offline counterfactual.

## 8. Table 3 and rounding coincidences

The logs were checked again. Development out-of-fold fold-mean Fast-error prediction MAE is **7.696389993383897 pp**. Test raw-Fast measurement MAE is **7.702079589843749 pp**. Both round to 7.70 but are neither identical nor the same target/split. These are recorded in `results/area_calibration_review/provenance.json` and independently recomputed by the reviewer replay.

The older 6.35 coincidence also remains audited: development mean reference foreground is 6.352621428571428%, whereas test MAE of a constant development-mean Fast-error forecast is 6.35172997907366 pp. The units and quantities differ.

## Final checks and author step

- Fresh extraction of the Overleaf ZIP compiles with pdfLaTeX/BibTeX to six pages, matching the repository PDF text.
- All 16 bibliography entries are used and resolved. Table captions remain below tables.
- Author-kit files are byte-identical; no altered margins, forced page breaks or compressed body/reference fonts.
- Final PDF uses embedded Type 1 fonts; new figure text is outlined. No CID, Identity-H or Type 3 fonts, URI annotations or bookmarks.
- Native-image resolution, figure geometry, grayscale distinguishability and all six rendered pages are checked.
- Reviewer cached replay works from a separate extraction without access to the private repository.
- **Before submission:** fill the three professor fields. Reviewer access to the reproduction ZIP still needs an allowed delivery route; no automatic supplement access is claimed.

The revision addresses presentation and wording. It does not remove the empirical limits of one public dataset, 40 test images from 22 filename-derived parents, weak segmenters, adaptive research choices, or absent local masks/agronomist outcomes. Acceptance and oral selection remain the workshop’s decision.
