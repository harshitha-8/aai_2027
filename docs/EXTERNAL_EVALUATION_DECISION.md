> Latest update: the public whole-boll routing experiment is now executed. See `ROUTING_RESULTS_AND_LIMITS.md`. This earlier plan/audit remains applicable to its stated scope; local lint and specialist requirements are not satisfied by the public results.

# External evaluation: dataset decision and reviewer closure

November 16, 2026. This is a research decision and an executed screening diagnostic, not a promise of acceptance.

## Decision

**Use the public Figshare cotton subset as a small, reproducible whole-boll stress diagnostic. Do not call it direct validation of our exposed-lint measurement.** Keep exposed lint as the paper's primary target unless the authors deliberately redesign the task and its estimators. For primary external validation, require independently checked labels with that same definition. Public hosting, a positive correlation, or a larger image count is insufficient on its own.

The useful distinction is annotation-free training/inference versus annotation-free evaluation: public manual labels let us evaluate without creating every annotation ourselves. They still have to label the right quantity.

## Dataset audit

| Candidate | Verified content and size | Decision |
|---|---|---|
| Adke et al., Figshare 19665096.v1 | 50 official mask-validation JPEGs, manual boll polygons, CC BY 4.0; image payload about 4.57 MB compressed. Retrieved complete subset using 5.18 MB of bounded ZIP ranges instead of 590.88 MB archive. | Best small same-crop diagnostic found. Whole-boll silhouettes differ from exposed-lint masks; proximal images differ from UAV views. |
| Francesco/cotton-20xz5 on Hugging Face | Object-detection boxes and cotton/species categories; no pixel masks in inspected card schema. Licence field is generic `cc`. | Not a direct exposed-lint-area benchmark. Clarify annotation semantics and original licence before reuse. |
| Sony/Hokkaido_Agriculture_Image_Dataset | RGB agricultural images; grape instance segmentation and several crops with detection boxes; CC BY 4.0. | Useful for a later cross-crop method study with appropriate crop-specific estimators; not a cotton-lint validation set. |
| AVLL/PGP_v2 | Cotton core bundle about 10.08 GB; controlled-environment plant phenotyping with pseudo-RGB/segmentation products. | Too large and a different foreground target for today's deadline. |
| hen8001/cotton_crop_project_data | API lists only README and Git attributes. | No usable image benchmark in inspected release. |
| mariayulia/CottongPercent | CSV, not image-plus-mask dataset; minimal card. | Percentage in a name is not a verified image-area reference. |
| Su et al. cotton UAV before/after dataset | Closely related cotton extraction task, but published data-availability statement says available from corresponding author on request. | Scientifically relevant; not an immediate open download. No message sent to authors. |

The supplied Hugging Face browse page was inaccessible through the web reader, so public Hub API metadata and dataset cards were inspected instead. Agriculture keyword results include text QA, speech and tabular datasets that cannot evaluate pixel measurements. Ranking/trending status is not a selection criterion.

## What was actually downloaded and run

Local data: `/Volumes/T9/AgriAI2027_external_data/figshare_cotton_v1`.

- All 50 entries of the official polygon-mask validation JSON, without selecting by performance.
- Source JPEG checksums, source archive member names, annotation checksum and licence recorded.
- Polygons rasterized with Pillow integer-coordinate fill; all boll instances unioned into a binary mask.
- Fifty image tiles correspond to 44 source-image IDs parsed from filenames. These are minimum parent-image groups, not verified physical plants/sites.
- Existing RGB thresholds unchanged; no training, threshold tuning, controller fitting or expert evaluation.
- Preview estimator: 128×128 Lanczos image; area fraction measured on the preview mask. IoU/Dice use its nearest-neighbour projection onto the original image grid.
- Native estimator: same fixed rule on the original 500×500 image.

**Important semantic finding:** inspection of a released image and its polygons shows whole-boll outlines, including brown shells, rather than exposed white lint alone. Sky and background can also satisfy a white-pixel rule. Accordingly the following measurements concern agreement with this broader released reference, not direct exposed-lint accuracy.

| Frozen estimator | Equal-parent mean area error (percentage points) | Equal-parent mean IoU |
|---|---:|---:|
| Brightness only, native | 16.80 | 0.120 |
| Brightness + saturation, native | 9.60 | 0.197 |
| Fixed RGB rule, 128 preview | 7.05 | 0.175 |
| Same fixed RGB rule, native | 7.00 | 0.168 |

Do not describe 7.00 as 7% relative counting error: it is an absolute image-area difference in percentage points against whole-boll polygon unions. It is not boll-count error. Parent-averaged MAE and IoU can favour different estimators because they measure different failure modes.

Native processing lowers area error on 32 images, raises it on 16, and ties on two. Mean image-level gain is only 0.0326 percentage points; parent-weighted mean gain differs because parent groups contain different numbers of tiles. This does not establish a meaningful or statistically confirmed benefit. It demonstrates why refinement cannot be assumed helpful. The public subset is now an inspected exploratory set; do not tune on it and then report it as untouched confirmation.

Per-image outputs, grouped summaries, bootstrap intervals, release manifest and download provenance are in `results/public_cotton_stress_test/`. Bootstrap intervals resample filename-parent groups; they are not cross-farm guarantees. Raw third-party images and masks stay outside Git and Overleaf.

## Primary evaluation that would support the paper

1. **Freeze the target.** Define exposed lint pixels, ambiguous boundaries, occlusion, image support, and out-of-target objects. Do not convert instance boxes or whole-boll silhouettes into lint masks and present them as independent matched labels.
2. **Establish independent local references.** Complete the existing 48-crop feasibility annotation set, including the planned double-annotated subset and adjudication. Expand it if the learned controller cannot be evaluated stably. Recover physical plot/flight grouping where possible; parent hashes alone do not eliminate overlapping-frame leakage.
3. **Obtain a matched external test.** Either verify a public source with exposed-lint labels, or independently annotate a predeclared small external subset with the same lint definition. If using the Figshare images, additional lint labels are needed; its provided polygons cannot silently be relabelled as lint. Preserve independent parent groups and source/target annotation conventions.
4. **Freeze before transfer.** Fit scalers, predictors, routing and operating points only on development groups. Evaluate the frozen system on the external target. Report source and target MAE, IoU/Dice, out-of-tolerance rate, automated coverage, refinement, specialist-review load and end-to-end latency. A model tuned separately on each dataset is not zero-shot transfer.
5. **Compare useful alternatives.** Fast-only, refine-all, matched-budget random, fixed diagnostic threshold, disagreement-only and learned error routing. Match coverage, compute and review allowance. Include negative cases and harmful refinement. An oracle can be labelled as an unattainable reference, not deployed performance.
6. **Assess the uncertainty claim.** Test whether diagnostics predict actual held-out failures, not merely stage labels or transformation agreement. Show risk–coverage and failure detection; report denominators. Correlation or R² alone cannot establish acceptable absolute error or decision usefulness.

Do not invent a “cross-generalized acceptance rate.” Use explicitly defined source/target measurements and a transfer gap with uncertainty appropriate to independent groups. If there is no matched target ground truth, state that transfer accuracy remains unmeasured.

## What closes the supplied rejection concerns

| Review concern | Required evidence | Current status |
|---|---|---|
| No independent measurement accuracy | Target-matched cotton references and held-out errors | Local/external exposed-lint validation still pending; broader public stress diagnostic completed. |
| No useful end-user endpoint | Specialist chooses retain measurement, reprocess, or inspect | Endpoint defined; actual utility unmeasured. |
| No specialist study | Counterbalanced task results, timings, failures and usefulness from relevant specialists | Not run. Public-data evaluation cannot replace it. |
| Gates have no passing thresholds | Numerically frozen error/coverage/workload/cost limits with a specialist's rationale | Provisional numbers exist but are not agronomically justified or passed. |
| Only an obvious pre/post contrast | Measured benefit of selecting/refining/reviewing unreliable observations | Proposed controller remains unrun. |
| Limited prior cotton literature | Accurate task-specific comparisons and dataset provenance | Current related-work sources plus Adke et al. public-data evaluation precedent. |
| Deployed usefulness not demonstrated | Real task outcomes; later field workflow study for deployment claims | Remain a retrospective methods/feasibility study until that evidence exists. |

The earlier venue's deployment-track rules are not automatically Agri AI workshop requirements. Nevertheless, the evidence gaps are real. More public datasets cannot by themselves close the absent-user-study and unquantified-gate concerns.

## Numerical gates: how to make them defensible

The existing `docs/proposed_gates_NOT_RESULTS.csv` is a starting point, not an established agricultural standard. In particular, 0.5 percentage points at 1% true lint area permits 50% relative error. A cotton specialist must explain what measurement precision is useful for the proposed scouting task, and the professor must freeze the research comparison before final testing.

Report the chosen tolerance together with coverage, within-tolerance fraction, false acceptance and review load. The planned controller's relative MAE and latency targets are research comparisons against matched simple policies; they are not crop-management certification or conference acceptance thresholds. Record any deviations from the frozen protocol. Keep gates labelled untested until actual results exist.

## Fast next step

Use today's downloaded public subset and scripts for reproducibility/failure analysis. Prioritize target-matched annotations and an actual small specialist task over downloading a large generic dataset or adding a complex backbone. If those cannot be completed today, send the professor the six-page draft plus this evidence audit as a research proposal with executed diagnostics; do not label it a validated deployed system.

Reproduce the small download and diagnostic:

```sh
python scripts/fetch_figshare_cotton_validation.py --out /Volumes/T9/AgriAI2027_external_data/figshare_cotton_v1
python experiments/evaluate_public_cotton.py --manifest /Volumes/T9/AgriAI2027_external_data/figshare_cotton_v1/manifest.csv --out results/public_cotton_stress_test
```

Sources:

- Dataset release and licence: https://doi.org/10.6084/m9.figshare.19665096.v1
- Original cotton study: https://pmc.ncbi.nlm.nih.gov/articles/PMC9147286/ ; DOI 10.3390/s22103688.
- Hugging Face cotton detection card: https://huggingface.co/datasets/Francesco/cotton-20xz5
- Hokkaido dataset card: https://huggingface.co/datasets/Sony/Hokkaido_Agriculture_Image_Dataset
- PGP v2 release sizes: https://huggingface.co/datasets/AVLL/PGP_v2
- Related UAV study, data on request: https://www.mdpi.com/2073-4395/16/6/617
