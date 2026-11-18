# Post-hoc grouped-evaluation addendum (18 November 2026)

Read research/posthoc_nested_grouped_cv_2026_11_18/REPORT.md first.
This is a separate cached numerical reproduction package, not an Overleaf project or an updated manuscript. All frozen manuscript text, figures, tables, PDFs and previous ZIPs remain unchanged. It covers the authorized post-hoc internal evaluation on all 227 eligible public images, five parent-hash-bin outer folds and fixed inner train/development splits. It is not external validation or a second dataset.

## Check the numbers without images

Use a fresh Python 3.12 environment, install requirements_recorded.txt, then run:

    python experiments/replay_posthoc_grouped_cv.py --out replay_output

This reconstructs all routing/area-control actions from cached inner-development and outer predictions, verifies parent separation and capacities, and replays pooled/per-fold MAEs, paired 2,000-parent-bootstrap intervals and 1,000-seed random distributions. It does not read public images or deserialize models. Verification logs and the initial protocol are included. The ZIP has no Git history, credentials or private UAV images/metadata.

## Scope of reproduction

Public source: Adke et al. (2022), Sensors 22(10):3688,
https://doi.org/10.3390/s22103688 . Images/annotations:
https://doi.org/10.6084/m9.figshare.19665096.v1 , CC BY 4.0.
The measured target is whole-boll polygon-union image area, not lint area or counts. Source-parent filename groups are not verified sites/plants. All 44 previously inspected validation parents remain excluded.

The new training script and five fitted model bundles are supplied for inspection. Full image-based retraining uses experiments/posthoc_nested_grouped_cv.py in the original Git checkout, with the public data path configured there; it refuses to overwrite a completed study. Fetch scripts and the previous public validation manifest are included for provenance. Raw public images/masks are not in this cache-only ZIP. Forest/feature extraction provenance, source hashes and package versions are in the protocol. No new inference timing was measured; elapsed fitting times are not latency benchmarks.

Only load joblib model files from a source you trust. The replay command above does not load them.

The repository remains private. This ZIP must be attached or otherwise shared with reviewers by the author; its creation does not make it reviewer-accessible. The supplied CVF BibTeX is saved separately, without modifying the manuscript bibliography. No acceptance or oral-selection claim is made.
