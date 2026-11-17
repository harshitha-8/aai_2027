# Final scientific review against the supplied assessment

Reviewed November 17, 2026. Baseline manuscript: commit `a2eb555`. This document distinguishes corrected presentation issues from empirical limitations. The supplied scores and poster/oral recommendation are an assessment, not a workshop acceptance decision. This final pass does not change manuscript sentences, numerical results, figures, model weights or the confirmed printed author placeholders.

## Current status of each concern

| Concern | Status in the delivered paper |
| --- | --- |
| Small and narrow evidence | Still a limitation: one public collection, 40 test images from 22 filename-derived source groups. The abstract and conclusion do not claim general superiority of priors or routing. |
| Weak estimators | Still a limitation: a threshold and a 32-tree RF, with IoU 0.270/0.178. No modern-segmenter experiment is reported or implied. |
| No agricultural outcome | Still a limitation: whole-boll image-grid area is evaluated; yield, harvest timing, grower decisions, treatment response and agricultural utility are unmeasured. |
| UAV section disconnected from measurement evaluation | The section is explicitly Acquisition-Label Validity, a motivation audit with a distinct target/data role. It is not described as transfer validation. Its new RGB-only strip carries acquisition-folder labels, not verified treatment labels. |
| Unused Table 1 rows/column | Already corrected: only Original, four RGB + LR, frozen DINOv2 + LR, capture-time tree and GPS tree remain. All retained values are unchanged. |
| Cluttered routing compute panel | Already corrected in current Figure 3: only three direct labels, no leader lines, a single shared legend, timing IQRs, common encodings and zero detected text overlaps. The supplied assessment refers to the older numbering/layout. |
| Near-empty RF-help mask | Genuine appearance of the frozen model, not a rendering error. No example satisfies the requested replacement filters. The author expressly chose to retain the public-example figure unchanged. This is a reduction in absolute area error, not evidence of good localization. |
| Printed author placeholders | Retained by the author's explicit, repeated instruction. They remain a manual completion task before uploading; no professor identity or affiliation was inferred. |
| Private code | Repository remains private as instructed. The separate reproduction ZIP permits public cached checks when it is actually shared through an allowed route; neither a private URL nor an unshared ZIP provides reviewer access automatically. |

## Questions for the authors

### Does the prior result hold with a stronger segmenter?

Unknown. No such experiment has been run in this study. A stronger segmenter could change both the relative benefit of refinement and the usefulness of area priors. The current evidence supports a baseline-reporting requirement for this weak estimator pair, not a universal claim about modern segmenters. A stronger estimator or an independent annotated collection would add evidence; wording changes cannot substitute for that experiment.

### What if deferral is penalized by the foreground withheld?

That alternative routing objective has not been evaluated. The existing analysis reports its relevance: accepted images average 6.13% reference foreground versus 17.09% among deferred images, and the ten deferred grids contain 48.17% of summed reference foreground. These image-grid quantities are not measured agricultural utility.

A valid future test would specify a deferral cost and its weight using development data, freeze the policy, and report both accepted-case error and retained foreground on held-out parents. True test masks must not enter inference-time allocation; a cost that uses them is an explicitly labelled oracle analysis, not a deployable policy. No unmeasured benefit or penalized-policy score is added to this paper.

### Is Table 3's 7.70 separate from the test Fast-only 7.70?

Yes: they are distinct computations and unrounded values:

- Development grouped out-of-fold MAE for the training-fold-mean predictor of Fast absolute error: **7.696389993383897 pp**.
- Held-out test MAE of the Fast area measurement itself: **7.702079589843749 pp**.

Both round to 7.70. They use different targets and partitions; this is not a pasted table value. The distinction is recorded in `results/area_calibration_review/provenance.json` and independently recalculated by `reproduce_cached.py` in the reviewer ZIP. Filename grouping does not, by itself, prove that all underlying plants or sites are independent.

## Check of the central claim

The abstract correctly says paired uncertainty is insufficient to establish a difference from routing on the same accepted cases. The median-prior-minus-router difference is approximately −0.217 pp, with paired parent-bootstrap interval [−1.228, 0.791] pp. At full coverage, the development-mean-minus-router and calibrated-Fast-minus-router intervals also include zero. These results do not establish that priors consistently beat routing. They show why gains over random routing alone are insufficient evidence for selective refinement, and why prior comparisons and deferral composition should be reported.

## Final delivery checks

The source ZIP is compiled from a fresh extraction; the reviewer ZIP is replayed independently of the private repository. The package checks verify six pages, five figures, four tables, Algorithm 1, 16 resolved references, unchanged author-kit STY/BST files, Type 1 or outlined fonts, no Type 3/CID/Identity-H fonts, no unresolved figure/citation references, native image resolution and no changed reported performance values. Rendering is visually inspected. Current Figure 3's 8-point font is retained because the author explicitly requested it; this remains a documented exception to the kit's general 9-point guidance.

## Before upload

1. Replace the printed `ProfessorName`, `ProfessorAffiliation` and `ProfessorEmail` fields with approved author information.
2. Provide reviewer access to the reproduction ZIP through a permitted delivery route; repository privacy is unchanged.
3. Retain the limited scientific scope and the distinction between benchmark area error and agricultural outcomes. No oral-selection or acceptance guarantee is made.
