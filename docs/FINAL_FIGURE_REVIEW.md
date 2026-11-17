# Final targeted figure review — November 17, 2026

This revision implements the author's final figure instructions without changing reported measurement or timing values. All other paper sentences are unchanged except the explicitly requested audit-section references, Table 1/caption, routing-figure caption and seed/oracle detail moved into the body. The author block, bibliography and public-example/scatter/architecture files remain unchanged. The source-level scope guard is in `output/qa/scoped_figure_revision.json`.

## Routing figure (previous Figure 2, now Figure 3)

- Exactly 7.0 × 2.2 inches; equal panel heights and 0–12 pp axes with ticks 0, 4, 8, 12. Right y-label omitted.
- Router, Random, Median prior and Calibrated Fast use identical colour, shape and fill across panels. One single-row shared legend; no separate legends.
- Left curves use 1.0-point lines; grouped controls use 0.6-point light-grey lines. Markers appear at 25%, 50%, 75% and 100% coverage only. Cached curves, uncertainty bands, full-coverage ticks and the 75% guide remain.
- Right common policies have no free labels or leaders. Only Fast only, RF all and Clipping are directly labelled immediately to the right of their markers. Other controls use small light-grey circles matching their legend entry.
- A thin grey empirical cumulative-minimum step line shows the lowest plotted MAE at or below each measured time. This is descriptive across differing coverage; it is not a matched-coverage dominance claim.
- Timing IQRs retained. Filled right-panel markers indicate 75% coverage; hollow markers indicate full coverage.
- Top/right spines removed, outward ticks, normal (a)/(b) tags, outlined Helvetica.
- **Font-size exception:** the author explicitly requested 8-point text. It is used in this figure; the author kit's general guidance is 9 points. Other figure labels remain at their previous sizes, including 9.2 points in the new crop strip. Do not describe the 8-point chart as satisfying a 9-point minimum.
- Programmatic check: 31 visible text boxes, 30 plotted markers, legend markers and visible axes checked; **zero text/text, text/marker or text/axis overlaps**. The report is `results/dense_test_routing/figure_specification.json`.
- The caption compiles to three lines. Random-seed and oracle scope are in the body. The figure was shown in chat before replacing the active file.

## Public examples (previous Figure 3, now Figure 4)

The requested new eligible sets are empty among the ten frozen refined test cases:

- RF helps: measured benefit > 0, near-black fraction < 5%, and RF foreground ≥ 0.5%: **0 cases**.
- RF harms: measured harm and near-black fraction < 5%: **0 cases**.

Near-black is defined as maximum RGB channel below 5/255 on the released 500 × 500 image. See `results/final_figure_review/figure3_eligibility.csv`. The author explicitly answered **“Retain Figure 3 unchanged.”** Its PDF, SVG and PNG are byte-for-byte unchanged, and its caption/selection rule remain unchanged. No pre/post-defoliation labels have been added. There are no replacement image IDs or invented qualifying examples.

Retained examples, for reference:

| Case | Image ID | Reference area (%) | Fast error (pp) | RF error (pp) |
| --- | --- | ---: | ---: | ---: |
| RF helps | boll_037_007.jpg | 1.0992 | 19.085126171875 | 1.0824 |
| RF harms | boll_072_029.jpg | 4.9444 | 2.545718359375 | 3.6796 |

## New acquisition strip (Figure 2)

The shown candidate was inserted only after previewing it in chat. Four RGB-only native centre crops are displayed in one row, labelled Pre folder, Pre folder, Post folder, Post folder. There are no masks, numbers or treatment-state labels in the image.

The image is 3.3125 × 1.1 inches. Each 512 × 512 crop is embedded at approximately 703 dpi, above 300 dpi. The exact caption supplied by the author is used. Both pre folders and the first two post folders in lexicographic order are used; the lower median full-image mean-brightness photograph is selected independently within each folder, ties resolved by relative filename. The full native RGB-channel mean is used rather than a display-thumbnail approximation. Folder names, source SHA256 hashes, crop boxes and the fixed rule are recorded in `docs/UAV_ACQUISITION_STRIP.md`; selection records are in `results/private_uav_strip/`.

Adding this strip keeps the compiled paper at **six pages**, so it is included. LaTeX automatically renumbers the later figures: routing = Figure 3; retained public examples = Figure 4; retained reference scatter = Figure 5.

## Text, Table 1 and author placeholders

The section is now **Acquisition-Label Validity**. Only its references in the Introduction and Conclusion have been updated. Table 1 has the Original column and four requested rows: 4 RGB features + LR, Frozen DINOv2 + LR, Capture-time tree and GPS tree. The retained values remain 100.00; the caption is updated. All remaining tables, experiment prose and bibliography entries are unchanged.

The author placeholders are unchanged: `ProfessorName`, `ProfessorAffiliation`, `ProfessorEmail`. These must be completed manually before upload. Repository remains private; unconfirmed funding remains omitted.

## Delivery verification

The final source ZIP is compiled from a fresh extraction with pdfLaTeX and BibTeX. The compiled paper is six US-letter pages, with five figures, four tables, Algorithm 1 and 16 resolved citations. All figure inputs resolve. The final PDF uses embedded Type 1 fonts and outlined figure lettering, with no Type 3, CID or Identity-H fonts. Native crop resolution and unchanged cached predictions/timings are verified. The separate public reviewer reproduction ZIP remains available; it does not grant access to the private UAV dataset or automatically create a conference supplement.
