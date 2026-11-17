> Latest presentation pass fixes uneven bibliography-entry spacing using standard 10 pt references and natural template flow. Figures are distributed across pages 2, 4 and 5. The measured plot is now a single-column figure with no in-panel count/sample-size headings; those facts remain in caption/prose. No detector-evasion or human-only-authorship claim is made.

> Current final revision: active Figure 3 is the fuller RGB/membership/Fast/RF gallery, with explicit overlap counts and nominal 9 pt labels at final size. Main paper has 25 relevant references. New prior-paper reviews are mapped in PRIOR_REVIEWS_RESPONSE.md; FINAL_REVIEW.md records remaining evidence gaps. Earlier counts/layout descriptions below are historical.

> Current architecture update: the active figure now follows the requested five-stage PlotNeuralNet-based layout with own UAV images, consistent colours and conditional dashed RF path. See ARCHITECTURE_OVERLEAF.md. Earlier no-PlotNeuralNet design descriptions below are historical; numerical results are unchanged.

# Response to the attached simulated review

Revision date: November 16, 2026. This is a response to the supplied simulated assessment, not a claim of conference review or acceptance. The review described an earlier proposal; the public routing experiment had subsequently been executed. New review-triggered analyses below reuse the frozen model and split and are explicitly post-hoc. No local lint annotations, human responses, or deployment results were invented.

## Overall evidence and positioning

- **Two studies / title–evidence mismatch:** Retitled *Accept, Refine, or Defer: Budgeted Verification of Cotton-Area Measurements*. The public polygon-mask experiment is the primary method evaluation; local UAV folder classification is motivation only. The title no longer implies validated UAV lint transfer. Abstract identifies the separate whole-boll target, train/development/test counts, measured outcomes, uncertainty, and localization failure.
- **Preserve scientific distinctions compactly:** Retained directory label versus crop state; area versus count/yield/treatment; consistency versus truth; negative refinement benefit; accepted-set error versus estimator improvement. Removed the long future-study narrative and peripheral augmentation figure.
- **Independent masks and simple policies:** Completed on the public Adke et al. collection, not on local lint. After excluding all previously inspected validation parents, segmentation training uses 131 images/78 parents, error fitting 56/33, and test 40/22. Six original policies and two new controls appear in Table 2. This resolves the absence of any independent pixel-reference experiment, but does not resolve missing local lint validation or cross-farm generalization.

## Acquisition table and reproducibility

- **Label validity:** Table 1 is explicitly acquisition-label predictability, not state/segmentation accuracy. Metadata controls establish that the target is predictable without cotton; they do not prove an image model's mechanism or leakage.
- **Labels:** Four handcrafted RGB features + logistic regression; frozen DINOv2 + logistic regression; concatenated RGB/DINOv2 + logistic regression; frozen encoder with augmented-view probe. LR is defined and encoder freezing explicit.
- **Aggregation:** Unweighted mean of eight split-level balanced accuracies. Not pooled predictions; not eight independent flights/fields. No conventional independent-fold standard error is asserted.
- **Folder accounting:** Both pre folders have 340 unique images. Four post folders contain 203, 97, 340, 26. Exact names and all eight pairings are in REPRODUCIBILITY.md and the machine-readable revision CSVs.
- **Duplicate assignment:** Lexicographically sorted raw paths retain first SHA256 occurrence, including that folder/label. There are 203 cross-folder duplicate hashes, all within the post label; zero cross-label conflicts. This was checked against the retained sample order. Spatial overlaps remain unresolved.
- **Metadata:** EXIF DateTime tag 306 converted to seconds after midnight; GPS decimal latitude/longitude with hemisphere correction. Separate depth-one controls, no metadata fusion with image probes.
- **Views and encoder:** Original, intensity ×0.8, intensity ×1.2, grayscale. Four views train the probe only; frozen backbone, C=0.25 versus C=1. Exploratory after colour-sensitivity inspection.

## Technical comments A–F

### A. Refinement benefit and oracle headroom

The implemented public refiner is now a supervised 32-tree native-grid random forest, not the earlier same-rule higher-resolution threshold proposal. New post-hoc development analysis finds 9 improvements, 44 harms, 3 ties among 56 images. Mean gain +2.32 pp conceals median −1.08 pp; 10th/90th percentiles are −4.44/+7.74 pp. Fast/refine-all development MAEs are 7.05/4.73 pp. An unattainable label-using oracle yields 3.06 pp at full coverage with at most 25% refinement. Figure 2 shows the complete empirical gain distribution. These checks were conducted after controller development and must not be described as a pre-training gate.

Predictability is evaluated by held-out absolute-error prediction MAE: fast/refined errors 2.76/3.31 pp versus 6.35/4.19 for constant development means. This is not probability calibration. The new routing controls below are more direct tests of practical value.

### B. Diagnostic and end-to-end cost

Original policies have measured full-inference timing, including decoding, required diagnostics, assignment and selected RF calls. New development profiles: fast 2.28, clipping 2.39, disagreement 3.79, full preview diagnostics 4.58, native RF 129.19 ms/input. DINOv2 is used only in the acquisition audit, never the routing controller. Profiles are post-hoc, not pre-controller diagnostic selection; no diagnostic was discarded using test results. Report warmed medians of three pass means with one worker/thread; exclude cold start, tail latency, energy and human labour claims.

### C. Hard budget versus penalties

The implemented assignment enforces exactly Q automated outputs and at most K refinement calls. At the main operating point these are 30 outputs and a cap of 10 RF calls for 40 inputs. The fixed λ=0.001 is an additional refinement penalty; it is not the mechanism guaranteeing those counts. The paper explicitly disclaims a hard elapsed-time budget. Counts under shift remain constrained for a fixed batch; error and latency do not have guarantees.

### D. Mean error versus failure probability

Primary objective is accepted-case mean absolute area error. Ridge outputs predict absolute errors. Removed operational tolerance-success implications; no failure probability, calibrated confidence, agronomic threshold, or safety guarantee is asserted.

### E. Abstention versus expert correction

Replaced user-facing TRUST with ACCEPT in title, equations and architecture. D means withhold/request inspection. Its zero bookkeeping loss excludes the withheld measurement under fixed Q and does not assume a perfect expert. Human performance remains unmeasured. Legacy code token T denotes ACCEPT; it does not change historical results.

### F. Annotation pilot scope and dependence

The 48 local centre crops and proposed 12 independently double-annotated cases are feasibility materials only, not measured ground truth and not inputs for training the public router. Centre-crop boundary bias is explicit. Physical local plots are missing; public source-image grouping is a minimum dependence control, not verified plant/site identity. Public train/development/test parents are disjoint; excluded validation parents do not reappear. No transformations inflate sample size. Statistical uncertainty and exploratory scope remain visible.

## Novelty and closest methods

- Added Mozannar and Sontag (ICML 2020) for learning to defer and Bolukbasi et al. (ICML 2017) for adaptive computation. No novelty claim for the accept/refine/defer triad or standard assignment/ridge/forest components.
- Narrow contribution: an executed cotton measurement-verification comparison of action-specific errors against simple rules and a single fast-error score, with resource use and counterexamples.
- **New fast-error-priority control:** Reuses the frozen fast-error predictor, defers highest predicted errors, then refines the largest remaining. MAE 4.99 pp, 75% coverage, 25% RF, 34.63 ms/input. Difference to joint router 1.25 pp, paired parent-bootstrap interval [0.43, 2.01]. Post-hoc; it changes allocation as well as error inputs, so cannot alone isolate refined-error prediction.
- **New same-solver constant-R control:** Replaces case-specific refined-error prediction with the development mean; otherwise the same assignment. MAE 4.11 pp, 75% coverage, only 2.5% RF, 8.53 ms/input. Joint routing attains 3.74 pp but uses 25% RF and 31.45 ms/input. This is a meaningful competing trade-off, not evidence of uniform dominance. Constant-R follows the same cap but not the same realized computation. Fast-error costs are rounded to 12 decimal places for deterministic numerical ties; this is documented, not model tuning.
- Original paired random-minus-router interval [−0.63, 1.81] includes zero. Disagreement is slightly better at 50% coverage. Refine-all reduces area MAE but harms mean IoU. All negative findings retained.

## Accepted-work comparisons

BloomBench and the apple-counting workshop paper are used as precedents for task-relevant evaluation and data-efficiency/benchmark scope, not as numerical competitors, an acceptance threshold, or evidence of guaranteed oral selection. No five-year AgriAI history is invented: the official site identifies 2026 as the first workshop and 2027 as the second. The linked 2026 program verifies their presentation sessions. Only selected public papers were inspected, not all manuscripts or private reviews.

## References and author kit

- Regenerated alphabetic author–year bibliography with the supplied unmodified AAAI 2027 BST. All 29 bibliography entries are cited; no undefined keys or unused entries.
- Agri-FM+ has conflicting landing-page, PDF and IEEE-deposited pagination. Cite the CVF-hosted PDF edition, printed 5520–5532, explicitly noting that edition. See CITATION_AUDIT.md; do not call the review's claimed landing-page correction independently confirmed.
- DINOv2 remains TMLR 2024 with all 26 named authors, not a manually entered “et al.” author. DOI/preprint year does not substitute for publication year.
- AgriQFS DOI and publisher record 3095168 added. A SPIE citation export was blocked, and its separate proceedings CID is not independently verified. The record ID is labelled as such, not misrepresented as the CID. This metadata gap remains open for author checking.
- Beyond Green cited as an accepted workshop poster, with archival proceedings status explicitly not asserted. Author repository supports acceptance; USDA abstract alone is not treated as a full proceedings record.
- Nursery chapter year/pages verified from Crossref, then removed because it is not central. ROS-AI and voice-drone self-citations also removed for scope. No fabricated DOI/page fields added.
- Capitalization, complete author fields, same-year suffixes and cross-references regenerated. Full audit distinguishes verified records from records preserved from earlier review.
- US Letter, two columns, author/affiliation/email retained for workshop single-blind review, six pages including references. Supplied STY and BST match byte-for-byte; no margin, line-spacing or layout-compression tricks. Final PDF rendered and inspected separately from structural checks.

## Figures and availability (latest follow-up)

- Removed the unused diagnostic chart from the active paper. Added actual refinement-benefit distribution/test risk–coverage and real development failure examples: low area-disagreement but wrong, harmful refinement, high clipping/overestimate. The third is labelled high clipping rather than asserting a specific background material. Selection rules and image provenance are recorded. The public area denominator is the full released grid, including padding, not physical field area.
- Replaced the architecture with an original image-based, editable TikZ figure using PlotNeuralNet's MIT-licensed Box primitive for a feature vector. It shows the actual RGB preview, threshold mask, ridge regressors, assignment, conditional native RF, and abstention. No invented convolutional architecture or copied result values. MIT source/license retained; public image derivatives attributed CC BY 4.0.
- No RESULTS PENDING panel or P-only table remains. Annotation/human plans live here and in planning notes, not as fabricated outcomes.
- A code-release sentence in the abstract is not required by the supplied kit or the published workshop rules checked November 16. Kit says not to put references in the abstract, and to check whether a conference requires its separate reproducibility checklist. Current workshop page does not specify that checklist. BloomBench puts a code URL in its introduction; the inspected accepted apple-counting abstract has no code-release promise. These are examples, not universal requirements. Added a short body availability paragraph: repository access planned after acceptance; original public dataset cited; local UAV imagery not redistributed. Repository privacy is not changed by this revision.

## Still unresolved before strong deployment claims

Local independent exposed-lint references; physical acquisition/plot mapping; actual specialist decisions/usefulness; agronomist-defined acceptance tolerance; cross-farm/season tests; more random seeds and larger independent test groups; precise SPIE CID from a primary export. None is silently marked complete. A stronger draft and complete response do not establish or guarantee acceptance, oral selection, or human-only authorship. The text and figures are AI-assisted and require author review.

## Latest author revision: own UAV illustrations

Figures 1 and 3 now use two actual 512×512 crops from the author's local pre/post-labelled folders. They are different source frames, not registered before/after views of a confirmed plot. Figure 1 is original TikZ artwork with original stacked-vector nodes; it no longer imports PlotNeuralNet code. The old MIT-licensed primitive remains only as historical source, with its license retained. The active Overleaf ZIP has no dependency on it.

Figure 3 reports actual fast-mask and frozen RF transfer predictions and their pixelwise differences. It has no Reference column, local area-error values, claim of correct segmentation, or inferred treatment effect. The two examples were already selected as illustration tiles before computing these outputs; they are not an accuracy sample. The RF remains trained on the separate public whole-boll target; it has not been trained or validated against local lint references. Local outputs therefore cannot replace the public reference-based evaluation. Numerical results in Table 2 and Figure 2 are unchanged and retain their source attribution. Public development failure illustrations remain in repository records rather than the active paper.

No citation to an external image source is required in the new figure captions because the displayed images are from the author's own collection. Citations to public data and relevant prior methods remain where those sources support the research. Full raw local photographs are excluded; selected crop derivatives are embedded in the figures and optional editable architecture assets. Caption wording, availability statement, provenance, six-page build and Overleaf dependency list were updated together.

## Latest diagnostic-case revision: explicit defoliation folder names

The pre/post terms were checked against original `pre_def` / `post_def` source directory names. They mean supplied pre-defoliation / post-defoliation folder labels. Neither photograph appearance nor a folder name independently verifies treatment state, and paired physical plots are still unknown. Figure labels now spell out defoliation; the manuscript identifies their folder provenance.

The 48 existing native 512×512 centre crops were evaluated once with the frozen fast estimator and public-trained RF: 16 pre-defoliation-folder cases and 32 post-defoliation-folder cases. Within each stage, select (1) lowest intensity disagreement among nontrivial fast masks, (2) largest signed fast-minus-RF predicted area, (3) highest preview clipped-pixel fraction. Exclude previously selected cases and break ties by source path. This yields six distinct illustrations. This selection is exploratory and does not turn the crops into an independent accuracy benchmark.

The active Figure 3 compactly shows RGB plus coloured prediction membership for each case; percentages distinguish Fast and RF predicted fractions. A larger optional gallery shows RGB, membership map, Fast binary mask and RF binary mask in the layout requested by the author. It is included under EXTRA_FIGURES in the source ZIP, not appended to the six-page paper. No Reference column, borrowed 17.02/22.77 error values, local errors, or “refinement harm” category was introduced. That last category was changed to the measurable **largest RF area reduction**; reducing a mask does not establish benefit or harm without reference annotation.

Example post-defoliation largest-reduction case: Fast 12.8845%, RF 1.0975%, predicted-area reduction 11.7870 pp. Highest clipping is 0.8057% in the selected pre-defoliation case and 2.5635% in the selected post-defoliation case; these are within-stage maxima, not calibrated sensor-failure classifications. Lowest intensity disagreements are 0.1038 pp and 2.2766 pp; “lowest” is relative to the corresponding candidate pool, not a universal low-risk threshold. Numerical public evaluation and the trained model remain unchanged.
