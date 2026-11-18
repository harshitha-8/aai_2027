# Writing and figure review — 18 November 2026

This revision addresses the supplied writing comments and the attached review without refitting models or changing cached experimental results. The author placeholders remain printed at the author's explicit request. The three original numerical tables retain every cell.

## Prose

Paired slash expressions now name each estimator and its result. The three occurrences of “comprise” are removed. The acquisition paragraph now explains why the separate public masks are needed; the ablation paragraph ends with its specific Fast/RF findings. Repetitive closing sentences and the repeated “decision structure” description are removed.

The abstract names error-guided routing as the subject of the first result, restores the random-routing and deferral findings, and removes the dense sequence of boosted-refiner numbers. The boosted comparison is described as uncertain, rather than evidence of equivalence or “no better” performance.

The text adds the previously omitted 40-image HGB result: router 4.20 pp versus matched median 4.88 pp. It notes that class balancing gives foreground pixels greater weight and may contribute to area overestimation. No causal effect is claimed without a class-weight ablation.

At full coverage on the same 227 out-of-fold images, calibrated RF has 4.35 pp point MAE, the RF router 5.09 pp, the development median 4.76 pp, and the development mean 5.07 pp. Calibrated HGB has 4.63 pp. The paper identifies the lower errors as scalar area-calibration results, without inferring a routing gain or claiming a new paired significance test against the prior.

The availability statement now says the reviewer archive is “available on request”. The checked workshop page does not specify supplementary uploads and still lists the submission site as TBA. The packaged archive is for author-controlled sharing; no submission or message was sent.

## Repeated numbers checked

| Displayed value | First quantity, unrounded | Second quantity, unrounded |
| --- | --- | --- |
| 3.52 | Frozen matched-median MAE: 3.524960000000 | Pooled matched-median MAE: 3.517761403509 |
| 6.47 | Frozen RF refine-all MAE: 6.467640000000 | Frozen HGB full-router MAE: 6.466924921875 |
| 7.70 | Development OOF training-fold-mean error-forecast MAE: 7.696389993384 | Independent frozen-test Fast measurement MAE: 7.702079589844 |
| 6.35 | Development mean reference foreground: 6.352621428571% | Test MAE of the constant Fast-error forecast: 6.351729979074 pp |

The last row compares different quantities. The constant Fast-error forecast itself is **7.049624148996 pp**, not 6.35 pp. The revised text explicitly calls 6.35 an MAE. Full precision and source-field names are recorded in `research/writing_and_fold_review_2026_11_18/rounding_audit.json`.

The official CVF page was retrieved again successfully. Its BibTeX export confirms *Beyond Green*, CVPR Workshops 2026, **9777–9786**. The current proceedings reference already has those fields and remains unchanged; the response hash and export are saved in the review directory.

## Figure 2

Panel (a) keeps the frozen risk–coverage data, line encodings and operating-point values. Panel (b) now shows saved RF-router and matched-median MAEs for the five outer folds and the pooled 227-image result. Filled circles identify the router; open circles identify the matched median. Fold sizes are printed, and the pooled paired difference is −0.92 pp with interval [−1.86, −0.15]. The timing column and its dashes are removed.

Both panels retain 9.2 pt Helvetica source labels to meet the author kit at final width. The overall height is 2.5 inches so the rows and pooled annotation remain readable. Programmatic text/text, text/marker, text/axis and boundary checks report no overlaps. The preview was shown before replacement. Only cached point estimates and the existing paired interval are used.

## Figure 3

The frozen 40-image split has no RF-help or RF-harm case satisfying the requested filters. The selection therefore uses all 227 RF out-of-fold cases for all three roles. No local UAV images are used.

All cases have fewer than 5% near-black pixels, defined as a native pixel's maximum RGB channel below 5 on the 0–255 scale. The RF-help case additionally has RF foreground of at least 0.5%. Accept uses the upper median-ranked Fast absolute error among direct-accept cases after filtering. RF helps maximizes positive Fast-minus-RF error among refined cases; RF harms maximizes negative Fast-minus-RF error. Ties use image name. Native grids and denominators are unchanged. The accepted case's RF mask is an offline counterfactual.

| Role | Public image | Outer fold | Reference area (%) | Fast error (pp) | RF error (pp) | RF area (%) | Near-black (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Accept | boll_112_004.jpg | 2 | 5.2604 | 3.887109 | 3.560000 | 1.7004 | 1.3796 |
| RF helps | boll_080_008.jpg | 2 | 6.5160 | 85.714225 | 5.152400 | 1.3636 | 0.0052 |
| RF harms | boll_045_025.jpg | 1 | 7.7460 | 1.929350 | 5.736400 | 2.0096 | 0.3376 |

Fresh inference from each saved outer-fold RF model reproduces the cached areas, and the released mask areas and image hashes match. The caption states the fallback pool and selection rules; the obsolete near-empty-mask sentence is removed. These are diagnostic examples, not estimates of failure frequency. The preview was shown before replacement.

## Final checks and author action

The PDF must remain six US-letter pages, with unchanged author-kit style files, 19 resolving references, embedded Type 1 or outlined graphics, and no Type 3/CID fonts. Build, font, caption and clean-ZIP checks are recorded with the delivered revision. All 160 pre-revision result-file hashes are checked unchanged.

Complete `[Professor name]`, `[Professor affiliation]` and `[Professor email]` manually before uploading. They were deliberately retained. The manuscript remains limited to one public dataset and two classical refiners; no new field validation, agricultural outcome or oral-selection prediction is claimed.
