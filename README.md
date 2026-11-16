# When to Trust, Refine, or Defer: Budgeted Verification for UAV Cotton Monitoring

Professor-review package, November 16, 2026. The six-page paper is `output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf`; editable source is `manuscript/main.tex`.

**Primary workshop theme:** Applications and Real-World Deployment of AI, specifically reliability analysis and performance benchmarking. **Secondary theme:** Decision Intelligence and Scalable AI Models. The workshop website lists research themes, not separate submission tracks; choose the corresponding topic if the submission portal requests one.

**In one sentence:** We test whether cheap image diagnostics can identify unreliable visible-cotton measurements and decide when extra image processing or specialist review is worth its cost.

## Read the evidence status first

The document is complete as a six-page internal research draft, including references. Its proposed method is not empirically complete. Table 1 and the augmentation chart report completed folder-label experiments. The routing-comparison table contains explicitly pending cells; the risk–coverage panel has no curves or simulated results. Independent cotton masks, trained routing models, end-to-end latency, and specialist outcomes are not available. The six-page paper preserves the existing benchmark and does not claim newly completed mask/controller experiments. A separate supplementary candidate-count sensitivity pilot was run on 48 crops after that draft; see `docs/COUNTING_FEASIBILITY.md`.

The research contribution being tested is the link between diagnostics, actual cotton-area error, and the value of refinement or deferral. Neither an architecture name nor a literature survey establishes novelty. The result may support a simple threshold instead of a learned controller. Published AgriQFS and Beyond Green are cited and distinguished. This is not a claim of unpublished novelty for prior classification or robustness work. Oral selection and acceptance remain decisions of the workshop committee.

The paper is AI-assisted, not “100% human-generated.” The authors must check the reasoning, evidence, citations, authorship, and final wording. The live AAAI-27 main call currently permits judicious generative-AI assistance and assigns full responsibility to authors; workshop-specific details should be checked before submission. This supersedes any blanket prohibition claimed in older planning notes. Do not disguise AI assistance or fabricate labels, experiments, expertise, or outcomes.

## Contents

- `manuscript/`: six-page LaTeX manuscript, 29-entry bibliography, supplied official AAAI 2027 style and bibliography files, three editable vector figure PDFs, and build script.
- `output/pdf/`: professor-review paper.
- `output/full_benchmark/`: existing frozen-feature cache, sample identifiers, acquisition-control results, predictions, fold summaries, and recorded environment/provenance; the exact-GPS input table is excluded. These predict supplied folders, not independently labelled crop state.
- `output/raw_pilot/`: real-image sensitivity outputs and an UNLABELLED annotation manifest; the 48 prepared crops remain local and are excluded from Git.
- `experiments/`: existing benchmark, augmentation, mask baseline, pilot, independent-mask evaluation, and the new exploratory stage-blind candidate counter with software checks. The proposed routing controller is specified in the paper but has not been implemented or trained in this package.
- `scripts/`: figure regeneration and package verification.
- `results/`: compact copies of the measured summaries used by the paper.
- `docs/`: annotation and experimental plan, reviewer mapping, blank specialist form, and provisional feasibility targets. Proposed targets are not passed results or workshop requirements.
- `output/qa/`: rendered pages and verification report.

The original full-resolution collection remains at `/Volumes/T9/ICML`; it is not duplicated here. The prepared crops and acquisition metadata are included for the user's private research review. Check dataset ownership, location privacy, participant permissions, and coauthor agreement before making a public release. No repository was pushed or external submission made.

## Build and reproduce

Install PDFLaTeX/BibTeX with the packages required by the official author kit. Then run from the package root:

```sh
sh manuscript/build.sh
```

The current machine's working binaries are in `/private/tmp/agriai-tex/TinyTeX/bin/universal-darwin`. Example:

```sh
PATH=/private/tmp/agriai-tex/TinyTeX/bin/universal-darwin:$PATH sh manuscript/build.sh
```

For Python analysis, use the recorded dependency versions in `experiments/requirements.txt` and `experiments/optional_ml_requirements.txt`. They document the existing run environment, not a guarantee that a clean installation works on every platform. Recompute the full benchmark (requires original images and a download or cached copy of the pinned DINOv2 checkpoint):

```sh
python experiments/shortcut_benchmark.py --root /Volumes/T9/ICML --pilot output/raw_pilot/unique_images_for_benchmark.csv --out output/full_benchmark_recomputed
python experiments/fit_robust_probe.py --benchmark-dir output/full_benchmark_recomputed
```

The benchmark script's historical docstring mentions 48 images; its actual sample count comes from the supplied CSV. The full-collection CSV in this command has 1,346 unique parent images. Running the augmentation code against the included cache reproduces the exploratory linear-probe ablation; it does not train the new verification method:

```sh
python experiments/fit_robust_probe.py --benchmark-dir output/full_benchmark
```

Regenerate manuscript graphics from the existing measured summaries:

```sh
python scripts/make_figures.py
```

Do not run the independent-mask evaluation until genuine masks and groups have been entered in a COPY of `output/raw_pilot/annotation_manifest_TO_LABEL.csv`. The evaluator intentionally rejects missing labels and split assignments. See `docs/ANNOTATION_AND_VALIDATION.md`.

## Official sources checked November 16, 2026

- Workshop: https://agriai-workshop.github.io/aaai2027/
- Official author kit: https://aaai.org/authorkit27/
- Main conference AI-use statement: https://aaai.org/conference/aaai/aaai-27/main-technical-track-call/

The workshop states six pages total, including references; single-blind review; author names, affiliations and contact information; November 20, 2026 AoE submission deadline; and in-person presentation by at least one accepted author. It lists presentation details and submission site as TBA. A theme match does not guarantee an oral invitation.

## GitHub copy

This repository preserves the current research progress and draft, not an external conference submission. The raw dataset, prepared image crops, exact GPS table, and large mixed-data ZIP are excluded from Git. Reconstruct the local crop paths from the annotation manifest and `/Volumes/T9/ICML`, or use the private local full package. Cached image features and non-GPS evaluation outputs are included. Local full package: `/Volumes/T9/AgriAI2027_Trust_Refine_Defer_Full_Package.zip`.

See `docs/COUNTING_FEASIBILITY.md` for the current Quantum Harvest audit and annotation-free counting assessment.

## Overleaf import

Use [`releases/AgriAI2027_Overleaf_Source.zip`](releases/AgriAI2027_Overleaf_Source.zip), rather than the full research archive. It contains only the manuscript dependencies, with `main.tex` at the root. Select **pdfLaTeX** if asked. Dataset files, cached features and QA renders are excluded. Regenerate it with `python scripts/make_overleaf_zip.py`.

Working-title alternatives are in [`docs/TITLE_OPTIONS.md`](docs/TITLE_OPTIONS.md). The manuscript title has not been changed automatically.

## Figure redesign, November 16

The paired mean-dot plot replaces the bars and shows all four image conditions with changes in percentage points. The architecture now includes low-resolution derivatives of real pre- and post-labelled input examples, the preview-mask path, diagnostics, action-specific error prediction, and conditional refinement/review. Examples are unpaired and the mask is algorithm-generated, not ground truth. The controller and independent validation remain proposed. All figure elements are original; no SlideShare slide or published detector artwork was copied. See `docs/FIGURE_REDESIGN.md`.

Paper figures have editable SVG, vector PDF and 300-dpi PNG versions in `manuscript/figures/`. The supplied reference papers have been added as relevant counting context (29 references total). The current PDF remains six pages.

Download all editable figure formats and regeneration code from [`releases/AgriAI2027_Redesigned_Figures.zip`](releases/AgriAI2027_Redesigned_Figures.zip). The separate Overleaf archive remains approximately 262 KB and has been verified from a fresh extraction.

## Public-data evaluation decision

Read [`docs/EXTERNAL_EVALUATION_DECISION.md`](docs/EXTERNAL_EVALUATION_DECISION.md). A 50-image public cotton polygon subset was retrieved using about 5.18 MB and the frozen baseline was screened. The labels outline whole bolls rather than exposed lint, so the results are a broader-target stress diagnostic, not primary lint validation or evidence of cross-UAV generalization. Scripts and results are included; third-party images and masks stay local. Specialist usefulness and justified operating thresholds remain unmeasured.
