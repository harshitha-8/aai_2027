> Latest update: the public whole-boll routing experiment is now executed. See `ROUTING_RESULTS_AND_LIMITS.md`. This earlier plan/audit remains applicable to its stated scope; local lint and specialist requirements are not satisfied by the public results.

# Research decision after reviewing the nine supplied papers

Prepared November 16, 2026 for professor discussion. The existing six-page manuscript is unchanged. This memo proposes a stronger research direction; it does not report an implemented or validated new method.

## Recommendation in one sentence

**Study whether an inexpensive cotton-visibility measurement should be accepted, recomputed at higher resolution, or referred for human review, using independent visible-cotton labels to measure the error–compute–review trade-off.**

Working title: **When to Trust, Refine, or Defer: Budgeted Verification for UAV Cotton Monitoring**. This is a proposed study title, not evidence of an achieved result. “Trust” refers to an empirical measurement error tolerance, not certified agronomic safety.

Primary workshop theme: Applications and Real-World Deployment of AI, specifically reliability analysis and performance benchmarking. Secondary theme: Decision Intelligence and Scalable AI Models, through explicit resource allocation. These are listed themes, not separately specified review tracks. Current rules: https://agriai-workshop.github.io/aaai2027/ . Six pages include all figures, tables, and references; the deadline is November 20, 2026 AoE. No oral-selection formula is published.

## Why change the focus

The strongest useful lesson across the supplied work is to isolate a failure mechanism and evaluate the right outcome. The present classification score measures supplied folder labels, not cotton counts. A deployable monitoring pipeline needs to know when its visible-cotton estimate is wrong and whether an extra processing step can fix it. That creates an agricultural decision problem with measurable cost and failure, rather than adding a larger architecture to the same ambiguous target.

The new question is: **Does disagreement across views predict actual cotton-measurement error, and can a small controller outperform simple accept-all, refine-all, and confidence-threshold policies when processing and human-review budgets are matched?**

The mechanism to test is a possible gap between stability and correctness: several predictors or image views can agree because they share the same bias. This has not been established against human cotton labels in our current collection. It is a hypothesis, not a result.

## Evidence already available

- 1,549 image paths become 1,346 unique SHA256 images after removing 203 duplicate paths. The six folders contain 680 unique pre-labelled and 666 unique post-labelled images. All images have the same recorded capture date. A same-date collection can contain different treated plots, but does not establish a longitudinal before/after experiment.
- Frozen DINOv2, RGB, time-only, and GPS-only controls all obtain 100% mean balanced accuracy against supplied labels in the relevant existing protocols. Acquisition-only success exposes target–acquisition confounding. It does not identify the cues used internally by DINOv2.
- In eight paired folder holdouts, DINOv2 grayscale balanced accuracy is 63.22%; exploratory training-view augmentation raises it to 95.52%, with original-image accuracy falling to 99.00%. This is existing exploratory evidence, not an independent acquisition test or a cotton-accuracy measurement.
- A stage-blind white-region mask, annotation starter tiles, an evaluator for human masks, and frozen features already exist. No verified independent boll-count, yield, cotton-mask, or patch-to-original expert-label set was located in the earlier disk search. Generated counts and repeated copies are not independent labels.

Existing results: output/full_benchmark/summary.csv and robust_probe_summary.csv. Annotation starter: output/raw_pilot/annotation_manifest_TO_LABEL.csv. Existing evaluator: experiments/evaluate_masks.py. These files remain in the working project. None of the proposed controller outcomes below has been measured.

## Three feasible research directions

| Direction | Scientific contribution to test | Missing evidence | Decision |
|---|---|---|---|
| Budgeted visible-cotton verification | Whether additional computation is allocated to cases where it actually reduces error, and whether review suppresses unreliable automated reports at useful coverage | Independent masks, frozen evaluation, measured tool costs | Preferred empirical extension |
| Provenance-preserving agricultural report generation | Whether a system preserves numerical values, missing evidence, and source scope through conflicting tool results and intermediate summaries | Executable task suite and actual agent runs; semantic crop accuracy remains untested | Optional alternative when no masks can be obtained; describe as controlled reporting benchmark |
| Temporal identity recovery or continual multi-view inventory | Correct unique-boll counting across observations or retention across true acquisition sequences | Verified cross-frame boll IDs, registered imagery/video, count ground truth, real task chronology | Defer; current folders do not supply these prerequisites |

A full SwarmEvolve-style system is technically possible with compatible open-model internals and GPU resources, but it is not the credible first deliverable today. A small deterministic or learned controller is implementable using the current tools. Its scientific value must still be established by labels and end-to-end comparison.

## Method specification for the preferred direction

### Target and sampling unit

Start with the **fraction of native image pixels occupied by visible exposed cotton** on a fixed crop. Do not call it boll number, plant count, canopy-hidden cotton, lint yield, or harvest readiness. Glare, mulch, soil, and ambiguous boundaries must be explicitly handled in the annotation guide.

For the first pilot, use the existing 512 x 512 crops from unique parent frames. Annotate an exhaustive visible-cotton binary mask on each selected crop; do not annotate only model-proposed white regions. Include zero-cotton and difficult background crops. Use a random or coverage-based sample established before viewing the new labels, not only visually attractive examples. Existing centered crops support only a center-crop pilot, not an unbiased whole-frame/field estimate. Add a separate held-out crop sample if possible to reduce dependence on the explored pilot.

Target a 48-crop feasibility pilot, with a double-annotated subset of 12 crops as a planning budget. These are workload targets, not a power calculation, a sufficient benchmark size, or a claim of completed annotation. Record the number of parent frames and physical groups separately. Annotation turnaround must be measured, not promised. A larger independent test is preferable.

### Three executable actions

1. **Accept:** return the low-cost visible-fraction estimate for that same crop, with image hash, crop coordinates, method version, and validation status.
2. **Refine:** rerun a higher-resolution estimator on exactly the same crop support; observe its output, log its extra cost, and then return a measurement or request review. Refinement is allowed to make error worse; measure this.
3. **Defer:** withhold the automated estimate and place the crop in a human-review queue. Count its review workload explicitly. Do not score a deferred image as a zero-error automated prediction or assume a human always answers correctly.

The initial fast estimator can be the existing fixed RGB mask evaluated after downsampling. A full-resolution fixed mask is the first refine baseline. An independently trained lightweight RGB/pixel classifier is an additional comparator only after development masks exist. If compute and labels permit, a frozen DINO patch-feature segmentation head is optional. The old DINO class-token stage classifier does not output visible-cotton area and cannot be substituted for a segmentation/counting model. Do not combine its stage probability and a pixel fraction as if they estimate the same quantity.

### Controller and objective

Let y be the human mask's visible-pixel fraction and let a0 and a1 be the fast and refined estimates on the same crop. Define e0 = |a0-y| and e1 = |a1-y|. The actual value of refinement is e0-e1; it may be negative. Learn a small model of these errors from development data using preview-only diagnostics: blur, saturation/clipping, mask threshold sensitivity, low-cost transformation disagreement, and preview feature distance. Features available only after refinement cannot be used to decide whether to pay for refinement.

Start with a fixed diagnostic threshold and a small ridge/linear error model, not reinforcement learning or several language-model agents. Fit all scalers, thresholds, feature selection, and policy parameters inside development data. Do not tune them on final labels. At evaluation, compare empirical error–coverage curves and processing cost at matched review budgets rather than picking a favorable penalty after seeing the test result. No distribution-free risk guarantee is implied by the small pilot.

Absolute GPS or capture time must not directly supply a crop-state prediction. Use metadata for grouping and diagnostic strata. A rule that defers every unseen folder may appear cautious but provides no useful coverage; it must be compared to simpler policies. If context-support diagnostics are added, evaluate their incremental benefit and report the cases they reject.

### Grouping and leakage controls

Keep every derivative of a parent frame in one partition. When physical plot IDs or registered footprints exist, keep whole physical units together and buffer overlapping footprints. Do not infer spatial independence from exact-hash deduplication, image numbering, or folder names. EXIF centroids alone do not prove two views have disjoint ground footprints.

For a minimal six-folder pilot, one practical exploratory protocol is outer paired folder holdout, with policy fitting and threshold selection restricted to the remaining folders. The eight outer tests share training images and reuse test images; report dependent fold averages transparently. Inner development splitting must group parent frames. This does not establish cross-farm or independent-date generalization. If a separate labelled acquisition is found, make that the preferred final test and keep it untouched.

Because the entire existing collection already informed earlier model and view choices, any follow-up on those images remains a post-hoc extension. A newly annotated held-out subset improves outcome validation but does not erase prior visual/data inspection. State this explicitly.

### Required comparisons and measurements

- Fast-only and full-resolution-only estimators; the latter is the always-refine baseline.
- Fixed threshold router, random allocation with the same refine/review budgets, transformation-disagreement-only router, and the small combined error predictor.
- An oracle using test errors only as an unattainable reference curve, never as a deployable result. It must pay the same action costs and obey the same budgets.
- Crop-fraction absolute error in percentage points; IoU/Dice for estimators that output masks; all reported alongside crop counts and cotton/background strata.
- Accepted-case error and fraction exceeding a development-fixed tolerance, automated coverage, review rate, and refinement rate. At zero automated coverage, accepted-case risk is undefined, not zero.
- End-to-end wall-clock time including decode, resize, features, controller, refinement, and result assembly. Log hardware, thread count, warm-up/cache settings and repeated timings. Do not label desktop CPU throughput as edge-energy efficiency or commercial deployment.
- Actual error gain or harm from refinement, plus the fraction of refinements that were unnecessary. Evaluate the executed pipeline, not only how often a classifier imitates an action label.
- If there are enough credible independent groups, paired group-level intervals. With few/dependent groups, show raw group results and avoid decisive significance claims.

Predefine a research tolerance from development data or professor/domain input, then show sensitivity to it. A percentage-point error threshold is a research criterion until its operational meaning is validated. Identify which crops are stable but wrong only after comparing with independent masks; show those cases even if the proposed controller fails to catch them.

## Hypotheses that can be falsified

H1. Transformation or ensemble agreement alone does not adequately rank visible-cotton error in the labelled pilot. If it does rank error well, report that and stop claiming a failure of agreement.

H2. Higher resolution improves error on some crops but harms or adds needless cost on others. If uniform refinement is equally good at the same measured cost, the adaptive method has no demonstrated value.

H3. A small error-aware controller improves error at fixed automated coverage and processing budget relative to simple controls. If confidence-only or random routing is equivalent, the new controller is not established.

H4. A structured evidence report preserves the target quantity and missing-evidence status more faithfully than free-form summarization. This is a separate optional reporting experiment, not implied by H1-H3 and not a substitute for them.

## Novelty boundary after the literature check

None of selective prediction, active perception, image tiling, agent orchestration, or frozen DINO features is new by itself. Cotton detection/counting, multi-date boll-opening assessment, and video tracking are already established. The candidate contribution is an independently validated **error–compute–review study of cotton visibility**, isolating whether robustness diagnostics actually predict error and whether extra processing has positive value under acquisition confounding. Global originality cannot be certified from a targeted scan.

The new study must differ substantively from AgriQFS's published cotton classification and from Beyond Green's published annotation-free robustness metrics. Independent visible-cotton labels, error-predicted routing, and measured action value would provide a concrete distinction to test. Merely renaming the old framework, applying its consistency measures to cotton, or adding agents would not do so. ROS-AI and the nursery-language-model work already cover visual-output interpretation; a reporting layer alone needs a clearer new contribution.

## Current primary literature checked

- Cotton extraction before/after defoliation: Su et al., Agronomy (2026), https://doi.org/10.3390/agronomy16060617 . Uses multi-date imagery and field boll observations. A visibility trend alone is not new.
- Cotton boll-opening-rate monitoring: https://doi.org/10.1016/j.aiia.2026.02.002 . Publisher highlights report segmentation plus pixel-ratio/feature-based opening-rate modelling. Full publisher text was inaccessible; only the abstract/highlights informed this comparison.
- Cotton video tracking: NTrack and TexCot22, https://github.com/robotic-vision-lab/NTrack-A-Multiple-Object-Tracker and https://arxiv.org/abs/2312.10922 . Direct cotton-specific tracking precedent; it still requires video identities and a corresponding evaluation design.
- Occlusion-to-inventory correction: https://www.sciencedirect.com/science/article/pii/S0168169926008562 . The publisher-indexed abstract distinguishes visible opened bolls from yield-contributing counts. Full text was inaccessible; detailed methodological claims are not made here.
- OpenBoll-YOLO (2026): https://doi.org/10.3390/agronomy16141311 . The publisher abstract describes a lightweight YOLOv11-based open-boll detector for dense UAV imagery. A new YOLO variant alone would face direct cotton-specific competition.
- General tiling: SAHI, https://arxiv.org/abs/2202.06934 ; adaptive routing: ROI-Gated SAHI, https://arxiv.org/abs/2608.23923 . The latter preprint reports a mean slowdown for static gating in one evaluated setting, making matched end-to-end timing particularly relevant. Cropping and routing are not new inventions.
- Selective classification: https://proceedings.neurips.cc/paper/2017/hash/4a8423d5e91fda00bb7e46540e2b0cf1-Abstract.html . Risk–coverage evaluation has established foundations; do not claim a novel reject option.
- Agricultural tool-use agents: AgroTools, https://arxiv.org/abs/2605.22366 . This 2026 preprint already evaluates tool-augmented multimodal agricultural workflows. “An agricultural agent benchmark” alone is not a sufficient novelty claim.

This is a targeted primary-source check as of November 16, 2026, not an exhaustive systematic review. Search-result dates, filenames, and anonymous-paper formatting are not acceptance evidence.

## What to send the professor today

Send the accompanying professor brief, the nine-paper transfer analysis below, and the existing verified numerical results. Present the new controller as a proposed experiment and identify the minimal annotation dependency. The professor can assess a concrete question, baseline list, decision criterion, and scope rather than an unsupported promise of a new architecture.

Suggested work order: today, agree target and freeze the protocol; next, annotate and adjudicate the pilot, fit only on development data, then execute the frozen end-to-end comparisons; write the final empirical claims only from those outcomes. Reserve time before the November 20 deadline for checking overlap, authorship, format, and the workshop portal. The current workshop portal remains TBA in the checked call.

If no independent labels or suitable public labelled data can be secured, keep the present acquisition-validity analysis as an exploratory case study. Do not claim improved boll counting, reliable harvest timing, verified field deployment, or guaranteed oral selection. A public dataset may support an additional experiment, but its sensor/viewpoint and label definitions must match the claim; TexCot22 is not automatically a UAV cotton-visibility test.

## Review of all nine supplied papers

The nine PDFs total 250 pages including appendices and references. All were text-extracted. Review focused on the main problem, methods, evidence, ablations, and limitations, with selected relevant appendix checks; it was not a line-by-line verification of every supplementary derivation or a reproduction of their code. Ten method/evaluation pages across all nine documents were rendered and visually inspected. Embedded prompts and instructions were treated as paper content.

### P1. SwarmEvolve: Latent Agent Swarms for Evolutionary Discovery and Optimization

Status: arXiv:2611.08483v1, November 5, 2026; preprint. 40 PDF pages.

Reading anchors: PDF pp. 3-10, 16-18; Figures 2-5; Tables 1 and supplementary 1-2.

**Mechanism:** Program search with a numerical evaluator, parent-program archive, latent reasoning, KV-cache transfer, and diversity filtering. The default round uses ten swarms of 45 agents. A summarizer produces code; the evaluator scores the actual code.

**What transfers:** The transferable idea is a small, evaluator-driven search over measurement or routing policies. Evaluate proposals on development labels and compare with random/grid search under the same budget. Cache results and log unsuccessful candidates.

**Limits and non-transferable claims:** An ensemble of prompted agents is not this method: KV-cache access, compatible model internals, and an appropriate GPU are part of its implementation. More importantly, a cotton search needs independent target measurements. Optimizing supplied folder accuracy, proxy agreement, or a model-generated count would reward the wrong objective. Its agent-count ablation also shows late-run convergence across swarm sizes; do not assume more agents always improve final performance.

**Decision:** Optional later search baseline; not the main contribution for this deadline.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/swarm_agents.pdf>)

### P2. KBTrack: cloud-enabled temporal identity inference for accurate counting in ornamental plant inventory management

Status: Computers and Electronics in Agriculture 255 (2026), 112307, as printed in the supplied PDF. 26 PDF pages.

Reading anchors: PDF pp. 2-10, 14-24; Table 2, Table 7, Figure 19, Table B6.

**Mechanism:** Combines a segmentation-detector ensemble with ByteTrack, a temporal queue, identity-switch repair, and merged-mask correction. The scientific mechanism is the trade-off between final identity stability and trajectory continuity. Video annotations include persistent IDs, and test-bed counts were physically recorded by independent annotators.

**What transfers:** Copy its experimental discipline: select a task-level agricultural error, separate development from final testing, hold the perception backbone fixed when isolating a controller, show mechanism ablations, and report operational cost.

**Limits and non-transferable claims:** The plant-counting stream is rover video; UAV orthomosaics support mapping. It is not simply a UAV-photo tracking benchmark. Cotton still images lack persistent boll identities and surveyed cross-view correspondences. Its full pipeline is slower than ByteTrack and its HOTA is lower even as counting improves. The paper also acknowledges species/lighting confounding and single-nursery limits. Do not transplant its counting percentages, invent video IDs, or claim cotton transfer.

**Decision:** Highest-priority template for a defensible application paper, not a plug-in cotton architecture.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/1-s2.0-S0168169926009051-main (1).pdf>)

### P3. Measuring AI Agents as Teammates with Collaborative Intelligence

Status: arXiv:2611.02633v1, November 2, 2026; preprint. 51 PDF pages.

Reading anchors: PDF pp. 3-12; Figure 2; Table 2; selected protocol details.

**Mechanism:** Evaluates collaboration using 240 tasks across eight teamwork dimensions. Tasks are checked programmatically; the test score is conditioned on solving the task alone. Baseline teams and controlled problematic teammates isolate the collaboration penalty.

**What transfers:** If a later cotton agent is evaluated, compare one agent and a team on the same verifiable tasks with equivalent tools and budgets. Distinguish noticing missing evidence from taking the correct next action.

**Limits and non-transferable claims:** This is a collaboration benchmark, not a crop model or a proof that multi-agent voting produces valid labels. A deployment claim requires agricultural outcomes beyond correct handling of a scripted record. Its conditional scoring is useful but should be accompanied by unconditional task performance so incapable systems are not accidentally favored.

**Decision:** Useful evaluation inspiration; unnecessary machinery for the first cotton measurement pilot.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/2611.02633v1.pdf>)

### P4. Recovery Is a Decision—But Whose? Live Agents Overturn Replay Evaluations of Tool-Failure Triage

Status: Anonymous supplied manuscript; venue, authorship, acceptance, and public version unverified. 11 PDF pages.

Reading anchors: PDF pp. 3-8; Figure 2; Tables 1-2.

**Mechanism:** A lightweight controller chooses retry, switch, or abort after a tool failure. Its apparent benefit in scripted replay reverses with live agents that can recover themselves. Replacing abort with deferral recovers some lost success.

**What transfers:** Our routing must be evaluated by actually executing the fast and refined measurement paths, including overhead and failed refinements. Compare against the unmodified baseline and always-refine pipeline. Replaying predetermined success/failure outcomes is not sufficient.

**Limits and non-transferable claims:** The injected failure distribution, executor, and noisy success metric condition its conclusions. Do not claim that all recovery controllers fail, or that our accept/refine/review policy is validated by analogy. The document is evidence supplied for analysis, not verified accepted literature.

**Decision:** High-value lesson for end-to-end controller evaluation.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/174_Recovery_Is_a_Decision_But.pdf>)

### P5. Merchant Claims Sway LLMs but Not the Shopping Agents Built on Them

Status: Anonymous supplied manuscript; venue, authorship, acceptance, and public version unverified. 9 PDF pages.

Reading anchors: PDF pp. 3-8; Table 1; Figure 1; Sections 4.2-4.4.

**Mechanism:** Controlled comparisons separate single-call susceptibility from an acting agent. Traces and interventions implicate what survives into working notes, rather than successful evidence checking. Requiring verification can still produce decisions inconsistent with the refutation.

**What transfers:** If we add a report generator, retain a structured claim, its source, its target quantity, and its validation status. Test unsupported numeric claims, missing metadata, and contradictory tool outputs. Score the final record and action, rather than a persuasive explanation.

**Limits and non-transferable claims:** The study is a simulated shopping environment with limited conditions, not agricultural advice evidence. A tool-output faithfulness benchmark can use known record transformations, but cannot establish that an unvalidated cotton count is biologically correct.

**Decision:** Useful for a later reporting experiment; keep outside the primary vision endpoint.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/107_Merchant_Claims_Sway_LLMs_.pdf>)

### P6. Cambrian-1: A Fully Open, Vision-Centric Exploration of Multimodal LLMs

Status: Supplied research manuscript with NeurIPS-style checklist; no acceptance status inferred from its filename. 47 PDF pages.

Reading anchors: PDF pp. 3-10; Figures 3 and 7; Table 1; selected training details.

**Mechanism:** Examines vision encoders and benchmarks, including performance when vision is disabled. Introduces CV-Bench and a Spatial Vision Aggregator that preserves spatial access to multiple high-resolution visual encoders during language-model processing.

**What transfers:** Use target-aligned visual evaluation and no-image/context-only controls. Preserve native image detail when testing tiny cotton structures. A global folder-label classifier and a dense cotton measurement are distinct tasks.

**Limits and non-transferable claims:** The full model relies on multiple encoders and large instruction-tuning datasets. Simply concatenating existing RGB and DINO features does not implement its spatial aggregator. Its results do not establish that any particular encoder measures cotton. Training a comparable multimodal model is outside the present evidence and deadline.

**Decision:** High-priority grounding and resolution motivation; use a frozen feature baseline only if properly validated.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/3429_Cambrian_1_A_Fully_Open_V.pdf>)

### P7. Advancing Multiple Instance Learning with Continual Learning for Whole Slide Imaging

Status: CVPR 2025 proceedings paper, printed pp. 20800-20809. 10 PDF pages.

Reading anchors: PDF pp. 3-8; Figures 1-3; Tables 1, 3-5.

**Mechanism:** Finds forgetting concentrated in attention modules of the studied MIL classifiers, then proposes attention knowledge distillation and a pseudo-bag memory pool. Patch subsets reduce replay memory while knowledge distillation preserves prior attention relationships.

**What transfers:** High-resolution images can be represented as bags of tiles. A later experiment can compare cheap tile selection with random and exhaustive tiling. A separate continual-learning study would need a real sequence of labelled tasks and retention tests.

**Limits and non-transferable claims:** It is a pathology class-incremental learning study. Our same-date folders are not a validated temporal learning stream, and a slide-level label is not the same as a generated crop-stage folder label. Its gradient analysis is conditional on its model assumptions; it is not a universal theorem about all attention. Tile selection is established prior art.

**Decision:** Useful tile-aggregation baseline; defer continual learning until a real acquisition/task sequence exists.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/Li_Advancing_Multiple_Instance_Learning_with_Continual_Learning_for_Whole_Slide_CVPR_2025_paper.pdf>)

### P8. CGSI: Context-Guided and UAV’s Status Informed Multimodal Framework for Generalizable Cross-View Geo-Localization

Status: IEEE Transactions on Circuits and Systems for Video Technology 36(2), February 2026; online publication August 2025. 14 PDF pages.

Reading anchors: PDF pp. 3-8, 10-13; Figures 3-5; Tables V-VIII.

**Mechanism:** Uses DINOv2 visual features, BERT-encoded UAV altitude/camera-angle information, learned contextual tokens, graph attention, metric learning, and re-ranking for drone–satellite location retrieval.

**What transfers:** Acquisition context should be explicitly accounted for in evaluation and diagnosis. It can be valid signal for a localization target; its role depends on the task. For cotton measurement, use support and acquisition analyses to test transfer instead of silently interpreting metadata prediction as crop recognition.

**Limits and non-transferable claims:** GPS/time, altitude, orientation, and surveyed location IDs are different variables. We do not have a validated drone–satellite matching set or known same-plot image groups. Metadata fusion cannot remove perfect target–acquisition confounding. Do not copy the graph architecture without verified positive pairs.

**Decision:** Useful methodological contrast: context can help the right task and confound another.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/CGSI_Context-Guided_and_UAVs_Status_Informed_Multimodal_Framework_for_Generalizable_Cross-View_Geo-Localization.pdf>)

### P9. Language Models Can Control Their Own Attention

Status: arXiv:2609.02737v1, September 2, 2026, as printed in the supplied PDF; preprint. 42 PDF pages.

Reading anchors: PDF pp. 3-7, 10-14; Table 3; mask/no-mask ablation.

**Mechanism:** Declarative Attention lets an LLM specify global, focused, or local context access. A custom inference integration changes KV-cache block visibility. A matched no-mask condition isolates the mechanism. The reported wall-clock figures are roofline estimates, rather than measured deployment speedups.

**What transfers:** Adapt the general resource-allocation question: is additional detail worth processing? For image tools, log which crop was requested, the actual work performed, and the resulting measurement error.

**Limits and non-transferable claims:** Image cropping is not Declarative Attention, and attention tags alone do not implement block-table masking. No LLM attention efficiency result follows from counting fewer image tiles. Count real decode/resize/inference/merge overhead and measured end-to-end latency; do not borrow its estimated speedup.

**Decision:** Conceptual efficiency inspiration only; do not modify transformer kernels for this submission.

[Supplied PDF](</Users/harshu/Library/CloudStorage/OneDrive-TheUniversityofTexasatDallas/langugae_models_can_control_own_attention.pdf>)

