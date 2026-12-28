# Accept, Refine, or Defer: Rethinking Accuracy and Coverage in AI-Based Cotton Phenotyping

**Accepted for poster presentation** · [Second International Workshop on AI in Agriculture (AgriAI 2027)](https://agriai-workshop.github.io/aaai2027/) · AAAI 2027

Harshitha Manjunatha · Prabha Sundaravadivel · Prajwal Mahesha Sethurani · Lakshman Tamil · H. Allen Torbert

[Paper](poster/paper.pdf) · [Research poster](poster/poster.pdf) · [Block diagram](poster/pipeline.pdf) · [Results figure](poster/evidence.pdf) · [Reproduce the numbers](#reproduce-the-numbers)

**When a system can skip difficult images, how much of its accuracy comes from better measurements?** We estimate the fraction of an image covered by cotton bolls. On 40 held-out images, error-guided routing cut mean absolute error from 7.33 to 3.74 percentage points compared with the median random assignment. A single number, the median area in the development set, scored **3.52** on the same 30 images the router returned.

## How the router spends its budget

[![Pipeline on 40 test images. A preview feeds two error predictors. The allocator returns 20 preview estimates, refines 10 images and withholds 10. Both the router and a constant baseline are scored on the 30 returned images.](poster/pipeline.png)](poster/pipeline.pdf)

The router extracts nine diagnostics from a 128 × 128 preview. Two ridge regressors fitted on development data predict the absolute errors of the preview and the native-resolution refiner. A minimum-cost assignment returns exactly **Q = ⌈0.75n⌉** measurements and allows at most **K = ⌊0.25n⌋** refinements per batch. Refinement adds a penalty of 0.001 in area-fraction units.

The constant baseline uses the router’s selection. It isolates the value of the estimates **after selection**. It cannot tell us which images a standalone baseline would choose to defer.

## What the router leaves out

[![RF results. Pooled MAE was 4.44 percentage points for routing and 3.52 for the median. The 56 deferred images held 41.66% of all annotated area.](poster/evidence.png)](poster/evidence.pdf)

At nominal 75% coverage, each column below uses its own router. MAE is measured in percentage points of image area. Lower is better.

| Measure | Held-out RF · 40 | Five-fold RF · 227 | Five-fold HGB · 227 |
|:---|---:|---:|---:|
| Random routing MAE | 7.33 | 6.01 | 8.63 |
| Error router MAE | 3.74 | 4.44 | 4.09 |
| Development median MAE on matched images | 3.52 | 3.52 | 3.85 |
| Images returned | 30 | 171 | 171 |
| Refinements used | 10 | 52 | 22 |
| Annotated foreground retained | 51.83% | 58.34% | 63.42% |

RF means random forest. HGB means histogram gradient boosting. The held-out random result is the median of 1,000 assignments. Seed 20261116 gives 4.51 on that split and supplies both five-fold random comparisons.

- **Held-out uncertainty.** The paired 95% interval for median minus router MAE was −1.23 to +0.79 pp. The split leaves the ordering uncertain.
- **Post-hoc five-fold evaluation.** The RF median baseline had 0.92 pp lower pooled MAE (paired 95% parent-bootstrap interval 0.15–1.86 pp). Most of the gap came from fold 2, where one 0.86% reference area received a 67.52% estimate. The HGB difference was inconclusive.
- **Coverage matters.** At full coverage on the held-out split, RF routing scored 5.16 pp against 6.01 for the median. Report how much annotated area survives deferral alongside accepted-case error.

## Data and scope

The [Adke et al. dataset](https://doi.org/10.6084/m9.figshare.19665096.v1) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) supplies proximal images and whole-boll polygons, including visible shells. The diagram uses [a benchmark image and derived masks](manuscript/figures/assets/evaluated_public_provenance.json). The five-fold study reuses the same dataset across 133 source-parent groups. It provides no independent field validation or evidence for measuring exposed lint in UAV imagery.

## Reproduce the numbers

Run the following from the repository root with Python 3.9 or later. It uses the standard library and cached predictions.

```sh
python3 poster/check.py
```

The check recomputes router and matched-median MAE, counts and foreground retention. It checks the held-out random median against the cached curve and recomputes both pooled random values. See the [RF fold comparisons](results/posthoc_nested_grouped_cv_2026_11_18/paired_comparisons_pooled_and_per_fold.csv), [HGB fold comparisons](results/posthoc_boosted_refiner_2026_11_18/paired_comparisons_pooled_and_per_fold.csv) and [figure build instructions](poster/README.md).

For the full cached replay, extract `REVIEWER_REPRODUCTION.zip` from the [November source archive](releases/AgriAI2027_Writing_Review_Overleaf.zip). Inside the extracted reviewer directory, install `requirements_recorded.txt` in a separate environment and run `python scripts/reproduce_expanded_cached.py --out replay_output`.

The [seven-page paper](poster/paper.pdf) is the supplied version. The LaTeX manuscript, ZIPs, review notes and earlier PDFs document earlier drafts. Their build scripts do not recreate this paper.
