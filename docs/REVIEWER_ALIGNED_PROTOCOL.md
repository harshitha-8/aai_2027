> Latest update: the public whole-boll routing experiment is now executed. See `ROUTING_RESULTS_AND_LIMITS.md`. This earlier plan/audit remains applicable to its stated scope; local lint and specialist requirements are not satisfied by the public results.

# Reviewer-aligned research and submission protocol

Prepared November 16, 2026. This protocol supplements the nine-paper research decision. It does not certify acceptance, establish new results, or replace the current manuscript. The review screenshot is feedback on an IAAI submission; its track-specific deployment standard is not automatically an Agri AI workshop requirement. The earlier review PDF is a separate source. Reviews are diagnostic evidence, not current workshop instructions or promises of future acceptance.

## Research position

**Research problem:** Can a lightweight controller help a cotton-scouting specialist identify unreliable visible-cotton measurements, allocate reprocessing, and reduce manual review while retaining useful automated coverage?

**Working title:** When to Trust, Refine, or Defer: Budgeted Verification for UAV Cotton Monitoring.

**Operational task:** A specialist receives a crop image and an estimated visible-cotton fraction. The specialist must choose whether to report the observation, request higher-resolution reprocessing, or inspect it manually. The output is a quality-controlled observation and a review queue. This is not a harvest, spraying, yield, or total-inventory recommendation.

The primary workshop connection is Applications and Real-World Deployment of AI: reliability analysis and performance benchmarking. The secondary connection is Decision Intelligence and Scalable AI Models: allocating processing and review effort. An evaluation on field-collected imagery is a retrospective application study until it is tested in an operational field workflow. The workshop permits original methods, benchmarks and case studies; production deployment is not a stated requirement for every submission. Source: https://agriai-workshop.github.io/aaai2027/ .

## Exact alignment to the call

| Theme in the call | Defensible connection | Claim boundary |
|---|---|---|
| Reliability analysis and performance benchmarking | Independent visible-cotton error, action-value tests and failure analysis | Current folder accuracy does not establish agricultural accuracy |
| Decision support for precision farming | Support the specialist's measurement-quality triage | User benefit needs actual task evidence; no harvest recommendation |
| Resource-constrained AI | Compare measured processing cost at equal coverage/review budgets | No edge-energy or scalability claim without measurements |
| Foundation models for agricultural vision | Optional frozen DINO patch-feature baseline | Existing global stage classifier is not a cotton-area estimator |
| Responsible AI / transparency | Show provenance, target definition, uncertainty limitations and reasons for referral | A trace or an abstention is not a formal safety/privacy guarantee |

There is no need to cover every bullet. Federated learning, crop recommendation, longitudinal deployment, cross-region adaptation and satellite fusion are outside the present evidence.

## What must change in response to the reviews

### No specialist evaluation

Source: IAAI screenshot, reviewer 1.

Action: A blinded, counterbalanced task study with cotton/agricultural-image specialists; report objective triage outcomes and actual usefulness responses.

Closure evidence: Specialist forms, reference decisions, case allocation, timings, anonymized responses.

Status: **Not run**.

### No passing thresholds for gates

Source: IAAI screenshot, reviewer 1.

Action: Freeze explicit error, automated-coverage, cost and harmful-acceptance criteria before final testing; distinguish research feasibility from domain-certified limits.

Closure evidence: Timestamped protocol with tolerance rationale and no post-test retuning.

Status: **Proposed criteria only**.

### No clear end user or useful endpoint

Source: IAAI screenshot, reviewer 2.

Action: Cotton-scouting specialist reviews visible-cotton observations and chooses report, reprocess, or manual inspection.

Closure evidence: A completed task with recorded decision and time, not only generated prose.

Status: **Defined; utility unmeasured**.

### Obvious pre/post contrast presented as contribution

Source: IAAI screenshot, reviewer 2.

Action: Treat folder classification as an acquisition-validity diagnostic. Evaluate visible-cotton error and the measured value of refinement instead.

Closure evidence: Human masks; fixed-support measurements; fast/refined errors; executed routing results.

Status: **Existing diagnostic complete; new endpoints pending**.

### Weak organization and reasoning

Source: IAAI screenshot, reviewer 2.

Action: Use one question, one target quantity, one controller, matched baselines, and a results table answering the question.

Closure evidence: Six-page argument and traceable claim-to-result references.

Status: **Structure specified**.

### Limited prior cotton literature

Source: IAAI screenshot, reviewer 2.

Action: Compare cotton detection, multi-date assessment, video tracking, selective prediction and adaptive inference; distinguish published own work.

Closure evidence: Verified citations and a concrete novelty comparison.

Status: **Targeted review complete; final related work depends on implemented study**.

### Visibility proxy lacks independent validation

Source: Earlier review PDF, reviewer 1.

Action: Annotate visible exposed-cotton masks for the claimed area target. Counts/yield need corresponding labels if claimed.

Closure evidence: Independent mask agreement, area error and IoU/Dice on held-out cases.

Status: **Missing labels**.

### Qualitative language outputs lack agronomic assessment

Source: Earlier review PDF, reviewer 1.

Action: Use a structured evidence report for the primary study; evaluate any optional language layer separately against the same source record.

Closure evidence: Numeric/scope fidelity plus real specialist task outcomes; no generated agronomic truth.

Status: **Primary scope defined; user evaluation pending**.

### Distributed/HPC claims lack measurements

Source: Earlier review PDF, reviewer 1.

Action: Report actual hardware and end-to-end latency. Distributed scaling, energy and privacy guarantees require their own evidence.

Closure evidence: Measured timing traces; scaling curves only if actually run.

Status: **No new scaling claim**.

### Outcomes unclear

Source: Earlier review PDF, reviewer 3.

Action: State visible-fraction error, automated coverage, refinement benefit, processing cost, and specialist false acceptance explicitly.

Closure evidence: Main results and failure examples with denominators.

Status: **Proposed endpoints; not new results**.

## Measurement protocol: make the gates evaluable

The following numbers are **initial research feasibility proposals**. They are not agronomic standards, power calculations, observed performance, reviewer requirements, or acceptance criteria for the workshop. A domain specialist/professor must justify or revise the tolerance before the final test is labelled/scored; record the rationale and freeze it. If that justification is unavailable, present sensitivity curves and keep the work exploratory. Do not revise thresholds after test outcomes simply to label the system successful.

Visible fraction is in [0,1]. An absolute error of 0.005 means **0.5 percentage points**, not 0.5 percent relative error. If true visible cotton is 1%, a 0.5-point error is 50% relative error; this tolerance therefore needs task-specific justification. Report low-visibility and zero-cotton cases separately, and avoid MAPE when the target is near zero.

| Gate | Proposed numerical criterion | Required interpretation |
|---|---|---|
| Reference validity | Plan 48 masked crops and 12 independently double-labelled crops; report all disagreement and exclusions | Planning workload only. Adjudication and group identity matter more than a target sample count. More independent data are preferable. |
| Automated measurement | At least 75% automated coverage, with at least 90% of automated estimates within the justified tolerance; illustrate initially with tolerance 0.005 | The denominator is automatically reported cases, and coverage is reported alongside error. Confidence limits and case counts must accompany any pilot result. |
| Incremental policy value | At the same coverage, processing and review budgets, at least 20% lower mean absolute area error than the strongest simple baseline | A candidate effect-size target, not a promised result. Compare to random routing and simple thresholds; show uncertainty and raw group outcomes. |
| Compute | At most 80% of the always-refine end-to-end time while achieving its accepted-case error at matched coverage | A candidate efficiency target. If latency or error is worse, report the trade-off rather than claiming this gate passes. |
| Specialist usefulness | At least 80% reference-correct triage decisions and at least 20% shorter median case time than the baseline; no observed increase in false acceptance | A pilot feasibility screen only. With two specialists, no population-level utility or safety certification follows. Report per-specialist results and uncertainty. |
| Report integrity | Zero observed numeric/unit/source mismatches and zero observed unsupported yield/harvest assertions in the tested records | Empirical tested-record fidelity, not a guarantee against all failures. Include the number and types of cases. |

These are separate gates; do not combine a passed runtime threshold with missing accuracy labels and call the system deployment-ready. No threshold has passed merely because it is written here. If fast and refined masks do not deliver sufficient accuracy, changing the target, adding a validated lightweight segmenter, or reporting a negative result is preferable to manipulating cutoffs.

## Small specialist study that answers the missing-usefulness criticism

### Participants and cases

Plan two specialists with relevant cotton/agricultural-imagery experience and 24 distinct held-out parent-frame cases. This is a small feasibility study, not a statistically powered deployment trial. Record their actual expertise, not an assumed title. They must not have annotated or adjudicated the same test cases. Reference labels come from separate annotators and a domain adjudicator, or from disjoint cases for any person with overlapping roles.

Select the case sample before seeing final labels or controller outcomes. Keep the principal sample representative of the declared crop-sampling frame. A separate deliberately enriched failure-case set can test difficult cases, but its prevalence must not be passed off as a field error rate. Include cotton-poor, low-light, glare/background, and dense-cotton strata where genuinely present; do not invent weather or treatment metadata.

### Conditions and counterbalancing

Baseline condition: the crop image, raw fast measurement, unit/target definition, provenance record, and access to the same image inspection/reprocessing controls.

Proposed condition: the same underlying image and measurement tools plus quality diagnostics, the controller's suggested next action, and a structured reason for it. No final reference mask or true error is shown.

Split cases into matched sets A and B. Specialist 1 sees A with baseline and B with the proposed display; specialist 2 sees A with the proposed display and B with baseline. Randomize case order and use neutral display labels. Each specialist sees each case only once, reducing recall of a repeated image. This yields 48 decisions across 24 cases, with 24 decisions per condition. It does not create 48 independent images or a large participant sample.

The system must not display test-error-derived oracle actions. Reference actions are computed offline: report if fast error is within the justified tolerance; reprocess if fast error exceeds tolerance and the refined error meets it; otherwise request manual inspection. This action reference tests this specific measurement-quality task, not agronomic judgment about harvest. Review preferences can vary with action cost; report disagreements and inspect whether they reflect a reasonable alternative to the reference rule.

### Outcomes

Record report/reprocess/manual-inspection choice, case time, whether the tool was actually invoked, triage correctness, false acceptance of an out-of-tolerance measurement, unnecessary manual review, and a 1-5 usefulness rating with a free-text reason. Factual fidelity is distinct from usefulness. Record over-reliance: a specialist following an incorrect controller suggestion is an error, not a successful interaction.

Report per-case, per-specialist and aggregate outcomes. Treat expert and parent-frame dependence explicitly. Never bootstrap 48 decisions as if all were independent. With only two specialists, emphasize descriptive results and use case-level resampling, if used, as conditional on these participants; it does not estimate general specialist-population uncertainty.

If no specialists are available, do not claim this criticism is closed. The workshop can still consider a methodological benchmark, but the manuscript must limit its utility claims accordingly. Do not replace specialists with an LLM judge and label the result expert validation.

## Minimal implementation and evidence ownership

Keep the three-action controller small: preview diagnostics to predicted measurement error; execute higher-resolution processing only when selected; measure real action value against independent masks. Compare fast-only, refine-all, fixed threshold, disagreement-only, random budget-matched routing, and the candidate controller. A deterministic structured report is the primary interface. A language layer is optional and needs separate fidelity/utility testing. A new multi-agent stack would not close the missing validation.

Current completed evidence: exact-image accounting, frozen-feature/RGB probes, acquisition-only controls, stress tests, published-work review, and six-page format checks. Pending evidence: independent masks, physical sampling groups, target-specific controller comparisons, real-user study, and defensible operational thresholds. Proposed forms below are empty templates, not collected responses.

The 425-row descriptor subset, the 48-crop pilot, and the 1,346-image benchmark are different populations; name each accurately. The old generated counts and inventory records do not constitute an independent accuracy test. Do not write “orthomosaic” if the tested inputs are raw DJI frames/crops. Do not call same-day folders a longitudinal treatment experiment.

## Scientific narrative and six-page plan

Lead with one agricultural task and one falsifiable question. Related work should establish what prior cotton classification/counting, robustness metrics, adaptive inference and selective prediction already do. Describe the target, groups and annotation before the controller. The main results table must state error, automated coverage, compute and review rate under the same protocol; a second small table can report specialist outcomes if measured. Use one method figure and one error-cost/coverage figure with failure examples only if space permits. PCA is secondary diagnostic material.

Reserve roughly one page or more for the bibliography, with the exact total determined by the official six-page format. Prioritize citations that support actual claims; do not append all nine inspirational papers automatically. The author-year style, single-blind author block and unmodified author-kit files remain required. Keep published AgriQFS, Beyond Green and other relevant own work visible; removing the rejected-work repository citation does not make shared data newly collected or erase published overlap.

## Before a submission can be called ready

1. Scientific: claimed results have actual outputs, matching populations, leakage controls, baseline comparisons, uncertainty limits and independent target labels where accuracy is claimed.
2. Utility: the stated specialist task is clear. If a user study is claimed, real responses exist; if absent, user-benefit and deployment claims are limited.
3. Novelty/eligibility: the contribution is distinct from published work and satisfies the workshop's unpublished/no-concurrent-review rule. A new name or architecture is not sufficient.
4. Manuscript: title/abstract match the completed study; methods agree with code; all numbers, references, figures and captions are reconciled. Proposed work is not written as completed.
5. Format: no more than six pages including references, official template unchanged, author/affiliation/contact details confirmed, all citations resolve and all pages inspected.
6. Logistics: verify the live submission portal, submission timezone, final author list, and in-person presentation requirement. The November 16 public page lists the portal as TBA. Oral selection remains a separate decision with unpublished criteria.

## Today's professor-ready position

“I propose a cotton-image quality-control study: use a small controller to choose report, higher-resolution reprocessing, or manual inspection. The new evaluation will connect visible-cotton measurement error to processing cost and specialist triage. Existing acquisition controls motivate the problem. Independent masks and a small blinded specialist study are the outstanding evidence, with numerical feasibility criteria frozen before final testing.”

The immediate deliverable is this concrete protocol and the existing verified findings. The next work order is domain justification of tolerance, independent annotation/grouping, development-only fitting, untouched comparison, specialist task study, and then revision of claims. If these cannot be completed by the deadline, the current draft remains an exploratory study; it must not be advertised as guaranteed acceptance or validated deployment.
