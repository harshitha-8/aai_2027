# Feature-map exploration — November 16, 2026

## Decision

A plot similar in visual style to the supplied example is possible with our existing data. Actual figures have been generated from 1,346 SHA256-unique local-image DINOv2 feature vectors. No synthetic points, hand-drawn clusters, invented trajectories or supervised separation are used.

At the author's request, the highlighted-stage map is now included as Figure 2 on page 3 of the six-page paper. It remains an **exploratory acquisition-audit visual** and does not replace mask-based error evaluation, matched-budget baselines or risk–coverage analysis. All measured routing results remain unchanged.

## Files

- `output/exploration/cotton_tsne_stage_and_folder.png` and `.svg`: the SAME t-SNE coordinates shown twice, coloured by supplied defoliation labels on the left and six source folders on the right. This is the most informative scientific version.
- `cotton_tsne_highlighted_stages.png` / `.svg`: same coordinates again, highlighting each stage against faint context. This is closest to the supplied screenshot's faded-background style; colours identify folders, not inferred biological classes.
- `cotton_projection_sensitivity.png` / `.svg`: a linear PCA view and t-SNE at perplexities 15, 30 and 50. This shows why the shape/gaps of a 2D map should not be interpreted literally.
- `results/feature_visualization/coordinates.csv`: one row per unique image, with its SHA256, folder, supplied stage and all plotted coordinates. No GPS/time inputs are included.
- `results/feature_visualization/provenance.json`: parameters, source hashes, encoder revision and numerical diagnostics.
- `experiments/visualize_dino_features.py`: regenerates the outputs from the saved feature cache; requires no UMAP installation or retraining.

## Method

Original full-image class-token features from frozen DINOv2-small (384 dimensions, checkpoint `ed25f3a31f01632728cabb09d1542f84ab7b0056`) are L2-normalized, reduced by unsupervised PCA to 50 components, then projected with t-SNE. Folder/stage labels are used only AFTER fitting the coordinates. These are full-image feature vectors, not embeddings of the six 512×512 crop cases.

Main projection: perplexity 30, PCA initialization, automatic learning rate, 1,500 maximum iterations, Barnes–Hut angle 0.5, seed 20261116, one worker/thread, scikit-learn 1.9.1. Perplexity 30 was specified before running; it was not selected for attractive separation. Sensitivity runs use 15 and 50 with the same seed and settings. The first two linear PCA coordinates explain 51.57% of feature variance; this is representation variance, not agricultural accuracy.

The [original t-SNE paper](https://jmlr.org/papers/v9/vandermaaten08a.html) describes a low-dimensional visualization of high-dimensional observations. [Scikit-learn's implementation documentation](https://scikit-learn.org/stable/modules/generated/sklearn.manifold.TSNE.html) describes the nonconvex objective, initialization and perplexity, and recommends preliminary dimensionality reduction for high-dimensional data. This motivates reporting parameters and sensitivity rather than interpreting a single attractive layout as validation.

## What the plots show and do not show

The displayed pre/post-labelled images occupy distinct regions in the main map. Folder colours also exhibit structure within those regions. Coarse separation is visible in PCA and the three t-SNE settings, while their detailed geometry differs. This is consistent with the existing acquisition audit, in which metadata-only controls already predict folder labels perfectly. It does not identify the image encoder's internal mechanism, prove leakage, isolate defoliation from acquisition conditions or establish physical plot correspondence.

All 1,346 images are visualized together; this is not a held-out test or an unseen-farm evaluation. t-SNE axes/orientation are arbitrary, distant-cluster spacing is not a reliable physical/semantic distance, and different layouts are not before/after model-training results. The exploratory neighbour-preservation metric in provenance is not model confidence, crop-state accuracy or a calibrated reliability score. KL values across different perplexities are not a basis for declaring one agricultural model better.

The current paper's stronger evidence remains the independent public masks, measured policies and explicit limits. The included map illustrates acquisition structure and discloses its scope. Do not label these blobs as correct/incorrect cotton detections, ground-truth boll classes, treatment effects or proof of oral-presentation merit.

## Suggested caption

“Exploratory t-SNE projection of 1,346 frozen DINOv2 image embeddings. Both panels use identical coordinates: colours indicate supplied pre/post-defoliation labels (left) or source folders (right). PCA preprocessing, perplexity 30 and a fixed random seed are used without label supervision. Separation illustrates structure in the image collection; it does not establish crop-state validity, measurement accuracy or generalization to independent acquisitions.”

## Folder key

| Code | Folder | Images |
|---|---|---:|
| F1 | 205_Post_Def_rgb | 203 |
| F2 | Part_one_pre_def_rgb | 340 |
| F3 | Post_def_rgb_part1 | 97 |
| F4 | part 2_pre_def_rgb | 340 |
| F5 | part3_post_def_rgb | 340 |
| F6 | part4_post_def_rgb | 26 |

Pre-defoliation: 680 images; post-defoliation: 666. These are supplied directory labels, not independently verified treatment states.

## Paper export

`scripts/make_feature_map_figure.py` redraws the saved perplexity-30 coordinates, without refitting, as `manuscript/figures/acquisition_feature_map.pdf` (7 × 2.15 inches). Both panels have identical limits, aspect and coordinates. Labels are 9.2 PDF points at final inclusion; F1–F6 are the folder colours above. Full source paths are not exposed in the figure. Paper figure provenance records the coordinate CSV hash. The source pipeline and all sensitivity projections remain available in the repository; fitting uses the full collection and is not held-out evaluation.
