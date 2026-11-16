> Current architecture update: the active figure now follows the requested five-stage PlotNeuralNet-based layout with own UAV images, consistent colours and conditional dashed RF path. See ARCHITECTURE_OVERLEAF.md. Earlier no-PlotNeuralNet design descriptions below are historical; numerical results are unchanged.

# Current six-case diagnostic gallery

Figure 3 now shows three diagnostic cases per supplied defoliation stage: lowest intensity disagreement, largest RF predicted-area reduction, and highest preview clipping. Stage names were checked against original folder names. The optional larger gallery shows RGB / membership / Fast / RF for all six selected cases. No refinement-harm or local-error claim is made without reference masks. See latest REPRODUCIBILITY.md section for exact rules and candidate counts. Earlier figure designs below are historical.

# Own UAV images: current active figures

Figures 1 and 3 now use own local pre/post-labelled UAV crop derivatives. The architecture is original TikZ without a PlotNeuralNet package. Figure 3 shows predictions and mask set differences, not ground-truth errors. All public quantitative results remain unchanged and separately cited. See current provenance JSON files and the latest sections of REVIEW_RESPONSE.md / REPRODUCIBILITY.md. Historical designs below are retained for context.

# Current revision (November 16, 2026)

The active manuscript uses the PlotNeuralNet/TikZ architecture, development-benefit/test-risk panels, and public development failure plate. See REVIEW_RESPONSE.md and REPRODUCIBILITY.md. Source: figures_src/verification_architecture.tex (Box.sty MIT license retained). Public image derivatives are CC BY 4.0, Adke et al. 2022. Historical notes below describe earlier designs.

> Latest update: the public whole-boll routing experiment is now executed. See `ROUTING_RESULTS_AND_LIMITS.md`. This earlier plan/audit remains applicable to its stated scope; local lint and specialist requirements are not satisfied by the public results.

# Scientific figure redesign — November 16, 2026

## Figure 1: paired mean-dot comparison

The bar chart is replaced by a paired mean-dot display spanning all four completed test conditions: original RGB, intensity ×0.8, intensity ×1.2, and grayscale. Filled circles denote the probe trained on original views; open diamonds denote training-view augmentation. Connecting segments show the direction and size of the change. The right column gives augmentation minus original training in percentage points.

Values come directly from `results/robust_probe_summary.csv`, protocol `leave_folder_pair`. The grayscale change is +32.2969 percentage points, displayed as +32.30. The original RGB, darker and brighter changes are −1.0013, −1.0137 and −0.9706 percentage points. The x-axis is a labelled point scale with ticks at 50, 75 and 100, not a truncated bar-area encoding. The display uses means of eight dependent folder holdouts, without invented confidence intervals. The target remains supplied folder labels, not independent cotton-area accuracy.

## Figure 2: image-grounded modular architecture

The original vector drawing has four stages: image region, low-cost preview and diagnostics, action-specific error prediction plus costs, and trust/refine/defer. A separate dashed lower band contains development-only supervision and held-out evaluation. This prevents reference annotations from appearing to be an inference input.

Two actual native-crop examples are displayed as 128-pixel thumbnails: a pre-labelled source and a post-labelled source. They are different frames, not a paired treatment experiment. Labels are supplied folder labels. Their source hashes and crop coordinates are recorded in `manuscript/figures/assets/provenance.json`. No exact GPS data or full-resolution dataset images are included. These low-resolution excerpts are figure illustrations, not a training dataset.

The displayed preview mask is computed using the manuscript's fixed RGB thresholds. It is an algorithm output, not a manual mask. Native-resolution refinement is only executed after selection. The controller and independent outcomes remain pending; the diagram does not invent measured routing behaviour, calibrated uncertainty, learned attention, feature pyramids, or a new backbone.

## Reference-paper assessment and attribution

The MDPI article was retrieved as an open-access PDF and its architecture section/Figure 5 inspected. Its diagram separates backbone, feature pyramid, prediction heads and annotation-related components. Its method uses annotated cotton data. We use the visual convention of named stages, explicit representations and separated development/inference roles; we do not reproduce its artwork or adopt its method by redrawing it.

The ScienceDirect publisher page blocked direct access. The authors' laboratory publication page supplied the abstract and bibliographic record. That paper uses RT-DETR and video tracking to handle repeated observations. This supports the distinction between instance tracking/counting and the present unpaired-image measurement-verification problem; its inaccessible full text was not treated as read. Both papers are cited in the related-work paragraph (28 references total).

- Bairi and Dulhare, 2024: https://www.mdpi.com/2673-4117/5/4/148 ; DOI 10.3390/eng5040148.
- Tan, Li and Sun, 2026: https://www.sciencedirect.com/science/article/pii/S0168169925013201 ; DOI 10.1016/j.compag.2025.111214.
- Author laboratory record and abstract: https://uflbsail.net/publications/journal-papers/?tgid=43 .

No SlideShare slide, paid-account material or third-party architecture artwork was downloaded or copied. The replacement artwork is original and editable.

## Files and regeneration

Each figure is supplied as vector PDF, editable SVG text/shapes, and 300-dpi PNG. Embedded image examples remain raster image elements inside the vector architecture. `scripts/make_figures.py` regenerates the figures using the included summary CSV and small asset images; it can reconstruct assets from the local annotation material when available. The original full-resolution cotton collection remains local.

The six-page paper and compact Overleaf ZIP have been rebuilt with the redesigned figures. The overall methods, empirical scope, title and pending-validation status are unchanged. Adding a more elaborate diagram does not establish scientific novelty or counting accuracy.
