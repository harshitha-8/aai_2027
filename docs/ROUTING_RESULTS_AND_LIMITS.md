# What now fills Table 2 and Figure 3

Executed November 16, 2026 under `ROUTING_EXPERIMENT_PROTOCOL.md`. This note supersedes the earlier statement that no controller has been implemented. It does not supersede the unresolved local lint and specialist requirements.

The source release has 300 manual whole-boll mask-training annotations. Excluding source-image IDs occurring in the earlier inspected validation set leaves 227 images from 133 IDs. A fixed SHA256 rule yields 131 train / 56 development / 40 test images and 78 / 33 / 22 source-image IDs. The downloader checks duplicate image hashes; no source parent crosses a split. Physical plants/sites may still be dependent. The source-parent exclusion list, data manifest, source annotation hash and split counts are saved in results/public_routing_v1/.

F0 is the unchanged 128×128 RGB threshold rule. F1 is a 32-tree supervised random-forest pixel classifier trained only on the 131 training images (134,144 uniformly sampled pixels). Its ten local colour/context/position features, depth/leaf settings and fixed decision threshold are recorded in code/protocol. Separate scaled ridge regressors fit F0/F1 absolute-area errors on the 56 development images. Test references do not fit the forest, scalers, regressors, thresholds, or policy parameters.

The error router performs finite-batch assignment using preview features and predicted costs. It accepts Q cases and refines at most K; a fixed 0.001 area-unit penalty can leave refinement capacity unused. This differs from a per-image reject threshold: review/compute capacity determines batch assignments. It is neither a calibrated uncertainty interval nor an online deployment guarantee.

At the main point, all four budget policies accept 30 of 40 inputs and refine ten. The fast-only and refine-all policies return all 40 estimates. Table values are read from policy_summary.csv; source rows are generated, not invented. Complete inference is independently rerun three times per policy after warm-up, loading RGB images and doing only the refinement actually selected. No masks are loaded by the timed inference function. Mean batch time per input includes decoding, preview, required diagnostics, routing, native forest inference and record creation. Cached predictions evaluate curves but never replace timed refinement.

The measured 75%-coverage error router gives 3.7419 pp area MAE and 31.4505 ms/input. Fixed-seed random gives 4.5087 pp; disagreement 5.4302; clipping 7.9392. The router's MAE bootstrap interval is [2.5282, 5.4904]. A paired resample of common source-parent IDs gives a random-minus-router difference 0.7668 pp, 95% interval [−0.6290, 1.8140]. It includes zero; do not claim a confirmed improvement or global superiority. The main point reduction from random is 17.0%, below the earlier provisional 20% research target; it must not be described as passing that target.

At 50% coverage, disagreement performs slightly better (2.7271 pp versus 2.8039). At 25%, the error router uses only five refinements; other policies use ten. The graph honestly reports an at-most-ten refinement budget, not identical work at every point. Native refinement at full coverage lowers area MAE from 7.7021 to 6.4676 pp but lowers mask IoU from 0.2704 to 0.1777. The area metric can improve while spatial segmentation worsens. Neither area-error reduction nor a plausible count is a validated boll detection/counting result.

Timing differences between budget policies depend on both diagnostics and the particular images selected for forest processing. The 31.45 ms result is not a portable latency guarantee. The hardware record identifies a macOS ARM host; exact CPU model was not available from sandboxed system metadata. One CPU worker/thread configuration and the software version are recorded. Energy, memory scaling, p95 interactive latency and cold-start behaviour were not measured.

Table 1 remains the completed acquisition-folder benchmark; its metadata corruption entries are intentionally inapplicable. Table 2 and Figure 3 now show real public whole-boll outcomes. Their labels do not become local exposed-lint ground truth. The architecture was updated to show the native RF refiner and batch quotas, while marking local lint accuracy and specialist utility as outstanding.

## What has not been filled with fabricated evidence

- No manual local lint masks or physical treatment/plot identities have been invented.
- No deferred case is assumed successfully corrected by a specialist.
- No specialist ratings, user time savings, harvest recommendations, field deployment or cross-UAV accuracy are asserted.
- The paper's result intervals and comparison failures remain visible.
- The known 50-image diagnostic subset was not reused for fitting/evaluating the new public experiment's source-parent groups.

The earlier provisional gates do not become passed because a results table is populated. Local lint accuracy is still unmeasured. The public 17% point reduction does not meet a proposed 20% comparative target. A runtime ratio versus full-coverage refine-all is not a matched-coverage operational gate. Specialist task gates remain unrun.

## Reproducibility artifacts

`results/public_routing_v1/`: manifest.csv, provenance.json, dev/test measurements, test policy actions/estimates, policy summaries, risk–coverage points, bootstrap comparison, timed-pass records, and the trained model bundle. All raw images/masks remain local; the public downloader and attribution allow reconstruction. The model bundle was produced by this repository's own training code.

Software tests cover finite-budget action selection, action-value allocation, a zero-refinement budget, coverage/cap invariants, and undefined risk when no cases are accepted. They do not certify agricultural validity. A separate verification compares every table value to the CSV and checks that no training/development parent or image hash appears in the test split.
