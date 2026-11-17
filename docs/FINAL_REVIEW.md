> **Current final completion:** Six pages, four figures, four tables, Algorithm 1 and 20 references. See COMPLETION_REVIEW_RESPONSE.md. Added reference-backed scatter/cases, prior/calibration curves, deferral composition and reviewer reproduction bundle; earlier five-page/two-figure descriptions below are historical.

> **Current revision:** Five pages, two figures, four tables and 20 references. See [LATEST_REVIEW_RESPONSE.md](LATEST_REVIEW_RESPONSE.md) for calibration/area-prior baselines, revised repeated timings, public 500×500 architecture and corrected table/font requirements. Descriptions of the UAV gallery, embedding figure, old timing session or 26 references below are historical.

# Final author-review report — November 16, 2026

## Deliverable scope

Title: **Accept, Refine, or Defer: Budgeted Verification of Cotton-Area Measurements**.
Suggested workshop theme: Applications and Real-World Deployment of AI, specifically reliability analysis and benchmarking. This is a theme fit, not a claim of actual deployment or an official separate track decision.

The draft reports an exploratory public whole-boll verification experiment and a local acquisition audit. It does not claim validated UAV lint segmentation, accurate boll counts, cross-crop generalization, calibrated agricultural safety or demonstrated specialist utility. The prior ornamental-nursery reviews are mapped issue by issue in PRIOR_REVIEWS_RESPONSE.md. Every comment receives a response; missing evidence is identified, not fabricated.

## Scientific checks

- Public train/development/test are 131/56/40 images from 78/33/22 disjoint source-image groups; every previously inspected validation parent is excluded. Group identity does not establish independent plants/sites.
- Segmentation fits training labels; errors fit development labels; test outcomes evaluate frozen predictions. Review-triggered controls and qualitative selection are post-hoc and labelled as such.
- Realized call counts and coverage accompany MAE and timing. The zero defer loss excludes abstentions at fixed coverage; it does not assume perfect expert correction. Hard constraints concern counts, not latency or tolerated error.
- Simple policies, Fast-only and refine-all remain visible. Mixed results, paired uncertainty including zero, constant-R's cheaper trade-off, nonuniform coverage ordering and IoU failures remain reported.
- Local illustration labels come from pre/post-defoliation folders. The six cases are selected from 16/32 local centre crops. No local reference mask, local error, treatment effect or proven refinement harm is reported.
- The full RGB/membership/Fast/RF gallery replaces the compact figure. RF-only pixels are genuinely present: 2,206 pixels, 0.1403% of the six image grids. Grey denotes shared foreground. Colours are shared with the architecture palette; binary-mask white means foreground for that estimator.
- Recorded timing environment is macOS ARM64, one worker/thread; precise chip model is not recoverable from recorded metadata. No energy, UAV-transfer or human-time claims are made.

## Format, citations and figures

- Six US Letter pages including all figures, tables and references; author name, affiliation and email included for single-blind review.
- Supplied aaai2027.sty and aaai2027.bst remain byte-identical. No prohibited layout packages or manual compression tricks.
- Main text and captions retain 10 pt template formatting. Figure labels were rebuilt at final width and audited to meet nominal 9 pt (standard math subscripts excepted). References now use the standard 10 pt size; improved float placement keeps the full gallery and measured plots within six pages.
- Twenty-six cited bibliography records; all keys resolve and every entry is used. Four broad contextual references were removed (GNN yield, climate-transformer forecasting, WILDS, biodiversity DivShift) in favour of directly relevant cotton, agricultural-vision, selective-prediction and adaptive-inference context. Bibliography is alphabetic author–year via the provided BST.
- Figure captions use descriptive sentence-case names: Budgeted verification pipeline; Exploratory acquisition map; Public measurement verification; UAV mask comparisons. Colours, rates, pp units and masks are defined consistently.
- Citation metadata caveats remain documented: Agri-FM+ cites the explicitly identified CVF PDF edition because records disagree; Beyond Green is a poster, not an asserted archival proceedings paper; AgriQFS has verified DOI/publisher record, with its separate CID not independently confirmed. No missing fields are guessed.
- Empty result panels, P-only results and author-directed placeholder prose are absent. Crop-only artwork is not presented as an annotated benchmark.

See output/qa/ for the final font, source consistency, fresh-project compilation and rendered-page checks. Packaging contains only active paper dependencies, editable architecture sources, provenance and review/reproducibility notes; raw photographs, exact GPS tables and feature/model caches are excluded.

## Author decisions before submission

Review the PDF and confirm every author/affiliation/contact, original-publication overlap and ability to share selected crop derivatives. Determine whether the bounded exploratory contribution meets the intended submission strategy despite missing local annotations and stakeholder evidence. Follow any subsequent organizer-specific instructions; the current workshop website has submission/camera-ready details still TBA and specifies six pages including references.

The manuscript is AI-assisted. It cannot truthfully be certified as 100% human-generated. Formatting/compilation success does not certify acceptance, oral selection, novelty over all literature, agronomic correctness or deployment readiness. No conference submission has been made.

## Current presentation revision

Architecture is queued alongside the conceptual overview and renders on page 2. The public measurement plots are a single-column figure beside the results on page 4. The full UAV gallery is on page 5 with references following in normal reading order. References use standard 10 pt text and natural entry spacing; no balancing package, manual page/column break, margin change, spacing override or style edit was introduced. The final column may end earlier under the template’s natural flow.

The measured plot contains an empirical step distribution and four actual risk–coverage operating points per policy, with no fitted smoothing. In-panel count summaries, panel letters and sample-size headings were removed. Development/test sizes and the 22 source-image groups remain in the caption; 44 increased-error cases, nine decreased-error cases and three ties remain in the results. The prose was edited for clarity and academic flow, not to evade authorship detectors. AI assistance remains disclosed.

## Included acquisition map (current revision)

At the author's request, Figure 2 on page 3 adds a two-panel t-SNE visualization of all 1,346 unique original-image frozen DINOv2 embeddings. Both panels use the saved perplexity-30 coordinates; directory labels affect colouring only. The methods report L2 normalization, PCA to 50 components, perplexity and seed; detailed fitting settings, folder key and sensitivity outputs are in FEATURE_VISUALIZATION_DECISION.md. The original t-SNE paper is cited, bringing the bibliography to 26 used entries. Caption and text explicitly exclude measurement accuracy, verified treatment effects and transfer conclusions. The 7-inch export retains 9.2-point labels; four active figure PDFs pass the final-size font audit. No masks, scores or routing outcomes were changed.

Final layout: architecture page 2, acquisition map page 3, measured plots page 4, full local mask gallery page 5, references across pages 5–6 in standard 10-point type. Redundant prose was tightened to fit six pages; no template dimensions, style bytes or spacing commands were changed.

## Comparative revision — November 17, 2026 (current)

The abstract, introduction, evidence transitions and conclusion now define a single analyst-facing verification problem. See COMPARATIVE_SCIENTIFIC_REVIEW.md for the four-paper comparison and discussion-transcript scope. Added Table 3 reports a five-fold source-parent-grouped development ablation: area-only/full-vector fast-error prediction MAE 3.70/4.80 pp; refined error is 3.46/3.25 versus 3.26 for a fold-mean baseline. This limits the case for richer diagnostics. A 1,000-seed random-assignment sensitivity has median 7.33 pp and central 95% assignment range [5.45, 9.30], explicitly conditional on this test batch. Original policy measurements, model weights and paired bootstrap uncertainty are unchanged. Both additions are post-hoc and do not resolve missing local reference masks or specialist outcomes.

All four figures remain at their checked sizes. The paper has six pages, three tables and 26 cited references. Template styles and fonts remain unchanged. The full comparative review and numerical analysis notes are separate from the six-page paper.

## Current test-only plot revision

See TEST_FIGURE_REVISION.md. Figure 3 is now a double-column, test-only risk–coverage/error–compute figure with all 40 accepted counts, 1,000 random assignments, a fixed-action parent-bootstrap router band, simple controls and unattainable oracle. The old stacked development ECDF / four-point test plot descriptions are historical. Full-coverage routing gives 5.16 pp with ten RF calls; constant-R and fast-error priority coincide there. Fresh full-coverage timing is 40.48 versus 135.40 ms/input for RF-all, about 30%, distinct from Table 2. Helvetica text is outlined at 9.2 pt.
