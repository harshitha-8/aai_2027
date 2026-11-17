# Comparative scientific review — November 17, 2026

## Assessment

The defensible research question is: **Under fixed output and refinement allowances, does predicting the errors of two cotton-area estimators improve measurement triage beyond simple routing?** The proposed user is an analyst assembling a scouting report. The action is accept a preview estimate, run a native-resolution refiner, or withhold the estimate for inspection. Area fractions are measured on image grids; they are not boll counts, yield, physical field area or treatment recommendations.

The work has a coherent workshop-scale contribution as an exploratory verification study with negative controls. It does not have the dataset breadth, independently annotated local targets, model novelty or stakeholder validation needed to claim parity with all the attached larger papers. Oral selection cannot be inferred from their presentation style. The strongest improvement is a clear decision problem with accountable evidence, not extra agents, attention modules or attractive feature clusters.

The current [workshop call](https://agriai-workshop.github.io/aaai2027/) permits six pages including references and invites methodology, benchmark and system research. The best theme fit remains Applications and Real-World Deployment of AI, specifically reliability analysis and benchmarking; Decision Intelligence is secondary. Theme fit does not establish deployment. No external submission was made.

## Sources and scope

Read the complete extracted main texts of the four supplied PDFs, including methods, tables, experiment discussions and limitations. Rendered the main architecture/results pages to compare presentation. Reference sections were inspected structurally; this comparison does not independently certify each citation in those other papers. Their claims are attributed to those papers, not adopted as verified facts about our system.

| Supplied paper | Specific strength relevant to this revision | What transfers to our paper | What does not |
|---|---|---|---|
| Chang et al., *Reconstruction Using the Invisible* (NIRSplat), 9 supplied pages | Connects sparse views, illumination and occlusion to NIR/text fusion and geometric anchoring. Tables 2–4 compare reconstruction methods, fusion variants and positional encoding; Figures 4–6 connect architecture, mechanism and visual cases. | Each design choice needs a corresponding comparison; distinguish architecture illustration from quantitative evidence. | Our RGB collection has no calibrated NIR, depth or multi-view geometry. Adding a fusion block would be unsupported. Reconstruction metrics cannot be compared with area MAE. |
| Yan et al., *AgriEval*, 9 pages | Explicit task taxonomy, provenance, expert annotation checks, 51-model evaluation, prompting/option-order analyses and annotated errors. Figure 2 is an embedding view, while actual capability evidence is in task evaluations. | Define the measured target, label source, metrics and failure types before claims; an embedding plot is contextual evidence. | Question-answer accuracy and LLM judging do not validate cotton masks. We cannot claim expert involvement because this paper has it. Its broad benchmark does not imply our small benchmark is comprehensive. |
| Gupta and Sobti, *Time2Agri*, 9 pages | Agricultural seasonality motivates three pretext tasks; regional/national evaluations and temporal-gap comparisons test those choices. Tables show task-dependent trade-offs rather than universal wins. | Organize evaluation around explicit questions and report where complexity fails. | Our folders lack verified paired plots and temporal trajectories. They cannot support future-frame prediction, phenological progression or treatment-effect experiments. |
| Cantonjos and Biswas, *AgroAskAI*, 7 pages | Defines a farmer query, information needs, specialist agent roles and a complete response workflow; reports a reviewer removal comparison and examples of missing-information handling. | Explain what the next action does, what evidence it uses, and what an ablation isolates. | This is IAAI's Emerging Applications track, not an interchangeable AAAI main-track evidence standard. Its supplied text places extensive farmer testing in future work. A multi-agent design or internal reviewer does not establish agronomic usefulness or independent human validation. |

AgroAskAI's [publisher record](https://ojs.aaai.org/index.php/AAAI/article/view/41458) explicitly identifies the IAAI Technical Track on Emerging Applications of AI. The other files have AAAI-26 proceedings headers; not every track label was independently retrievable because publisher pages returned access challenges. No claim about oral/highlight status is made. The 9/9/9/7-page supplied papers are not six-page workshop templates.

## Agriculture discussion: what was actually reviewed

The [AGX event](https://agx.community/event/researching-what-matters-new-directions-for-ai-in-agriculture-2/) embeds [IAAI Dialogue #5](https://www.youtube.com/watch?v=BTxhFkbM1PE). Retrieved and reviewed the English auto-caption transcript (1,940 segments), not an independently corrected transcript or direct audio verification. Names and fine technical statements can contain ASR errors. The event's Institute for Agriculture and Artificial Intelligence is distinct from AAAI's Innovative Applications of AI conference.

Relevant discussion: SafeMaize distinguishes public-data benchmarking from planned farmer cases, requests better evidence and evaluates answer/retake/review decisions (approximately 16–25 min). DECIDE-Ag emphasizes local fit, uncertainty communication and co-design with farmers (49–65 min). Knowledge Pipeline asks whether further evidence can change a decision under a cost budget and proposes blinded agronomist assessment against a strong same-information baseline (68–78 min). The closing panel notes that repeated clarification and failed escalation have practical costs (80–86 min). Many targets are proposed validation goals, not completed results. These are research themes, not workshop acceptance rules.

Our application of these themes is narrower: retain image-area errors, define defer as withholding, expose information and computation costs, and keep specialist outcomes unclaimed. We do not borrow proposed percentage targets or label our uncalibrated regressions as a safety gate.

## Changes made to the six-page paper

1. Rewrote the abstract and introduction around one decision problem and an intended analyst workflow. The method is evaluated as verification, not a new segmenter or deployed adviser.
2. Separated evidence roles: local directory-label audit, public supervised whole-boll evaluation, and unannotated local illustration. Public and local targets are explicitly different; the paper does not present them as cross-dataset validation.
3. Renamed the data section Local Acquisition Audit and evaluation section Public Whole-Boll Evaluation. Shortened repeated implementation prose while preserving formulas, splits, model settings, budgets and limitations.
4. Added a grouped development feature ablation (Table 3). All variants and folds were specified in a post-hoc analysis note before executing the new script. No final model, existing test prediction, split or operating point changed.
5. Added a 1,000-seed random-assignment sensitivity analysis. Retained the original fixed-seed baseline and paired parent-bootstrap interval. Assignment variability is explicitly distinguished from sampling uncertainty.
6. Added an explicit conclusion explaining what was learned and what must be measured before deployment. Deferred cases do not imply that expert review occurred or succeeded.
7. Preserved the four figures and 26 references. Did not insert unrelated LLM, reconstruction or temporal citations solely because the papers were accepted. Their detailed comparative role is documented here.

## Additional analyses executed

### Grouped development ablation

Data: 56 public development images, 33 source parents, fixed trained segmenter. GroupKFold with five folds; no parent crosses a fold. Every fold fits its scaler and ridge (alpha 1) on the other folds. Mean baseline uses only training-fold errors. Predictions are clipped to [0,1]. Pooled out-of-fold error-prediction MAE is in percentage points:

| Error predictor | Fast error | Refined error |
|---|---:|---:|
| Training-fold mean | 7.70 | 3.26 |
| Area-only ridge | 3.70 | 3.46 |
| Nine-feature ridge | 4.80 | 3.25 |

Area-only is better for fast-error regression on these grouped development folds; nine features barely improve refined-error regression over a constant. This does **not** establish area-only routing superiority, because those are different objectives. It does limit claims that all diagnostics are needed. We did not select a new final model using these outcomes or report in-sample development fit as validation.

### Random-assignment sensitivity

Same 40 test images and frozen fast/refined predictions; each route accepts 30 images, refines ten and withholds ten. Seeds 0–999 follow the original uniform-permutation policy. Median MAE is 7.3284 pp; central 95% of assignments span 5.4454–9.2979 pp. Original seed 20261116 gives 4.5087 pp. The new range measures assignment variability conditional on this batch, not a confidence interval or independent replications of the agricultural study. It does not replace the original paired bootstrap difference, whose interval includes zero.

Numerical outputs: `results/comparative_review/`. Executable analysis: `experiments/comparative_review_sensitivity.py`. Analysis specification: `research/comparative_review_2026_11_17/additional_analysis_protocol.json`. Frozen public-model SHA256 is unchanged: `462d643c43ad37a8228d57fa06f210080296ab74969209684820640c5091220c`.

## Evidence and remaining concerns

| Concern | Current treatment | Remaining evidence needed |
|---|---|---|
| Agricultural user and next action | Analyst report triage, explicit accept/refine/withhold outputs | Observe that workflow with agricultural specialists |
| Target ambiguity | Public whole-boll grid fraction; local exposed lint remains an intended distinct target | Independent local masks with a written annotation definition |
| Counts/yield/treatment inference | Excluded from claims | Appropriate counts, field records and agronomic validation if those tasks are pursued |
| Acquisition shortcuts | Metadata controls, deduplication, folder holdouts and exploratory map | Physical plots/flight overlap and independent acquisitions |
| Two-dataset stitching | Different evidence roles stated in introduction and conclusion | Matched target/domain test before claiming transfer |
| Method novelty | Known selective computation/deferral framework; empirical verification contribution | Broader novel method evidence if claiming architectural novelty |
| Segmentation fit | Public train labels only | Modern segmentation baselines before any SOTA segmentation claim |
| Error-regression validation | Development-fitted final models; post-hoc source-grouped OOF ablation | Additional independent collections or repeated grouped splits |
| Full diagnostic vector necessary? | Newly tested; evidence does not support necessity for fast-error regression | More development evidence, with a frozen prospective test after selection |
| Case-specific refined error necessary? | Same-solver constant-R control is cheaper and competitive | Equal realized-cost comparisons across budgets |
| Random baseline luck | Original seed preserved; new assignment sensitivity reported | More independent samples, not more permutations of the same ones |
| Confirmed superiority | No claim; original paired interval includes zero | Larger independent test groups and a predeclared analysis |
| Area error versus localization | MAE and IoU disagreement reported | Target-specific overlap/count requirements if needed by users |
| Budget meaning | Exact output count / refinement-call cap | Real latency, energy or staffing constraints, if claimed |
| Deferral utility | Withholds the estimate; no assumed perfect expert | Specialist availability, review time and corrected outcome measurements |
| Tolerance gate | No calibrated failure/tolerance claim | Agronomist-set tolerances and independent violation-rate evaluation |
| Timing | Three warmed uncached-inference passes, one CPU thread, stage-specific diagnostics | Exact hardware characterization, cold start, tails, energy and field transport |
| Reproducibility | Code, model hashes, manifests and numeric outputs; repository currently private | Public access and approved dataset/derivative sharing before claiming public reproducibility |
| Prior publication overlap | AgriQFS cited as classification context; new verification evidence distinguished | Authors must confirm overlap and publication rights |
| Figures and citations | Measured plots, own illustrative crops, labelled exploratory embeddings; 26 used references | Final author fact-check and organizer-specific instructions |

## What should happen next

For this deadline, prioritize a consistent, bounded exploratory submission over an unsupported architectural pivot. Additional random seeds and development ablations strengthen diagnosis; they do not supply missing agricultural ground truth. If an agronomist and annotations are available, the highest-value next study is an independent, group-separated local annotation and specialist decision/time evaluation with tolerances fixed before outcomes. Do not backfill invented results or use automatic predictions as independent reference masks.

Final review conclusion: the revised narrative is more coherent and the ablation claims are now evidence-backed, including negative findings. The strongest defensible message is that acquisition-label accuracy and expensive refinement can mislead agricultural measurement verification. Acceptance and oral selection remain uncertain; this review is not a certification of novelty over all literature, human-only authorship or field readiness.
