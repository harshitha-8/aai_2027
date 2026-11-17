> Latest citation status: see SELF_CITATION_AND_LAYOUT_REVIEW.md. Current paper has 18 references. AgriQFS CID 140280J is author-supplied; Beyond Green is conservatively identified as a V4A workshop poster; Ros-AI uses its publisher-deposited DOI export. Earlier audits below describe historical versions.

> **Current final completion:** Six pages, four figures, four tables, Algorithm 1 and 20 references. See COMPLETION_REVIEW_RESPONSE.md. Added reference-backed scatter/cases, prior/calibration curves, deferral composition and reviewer reproduction bundle; earlier five-page/two-figure descriptions below are historical.

> **Current revision:** Five pages, two figures, four tables and 20 references. See [LATEST_REVIEW_RESPONSE.md](LATEST_REVIEW_RESPONSE.md) for calibration/area-prior baselines, revised repeated timings, public 500×500 architecture and corrected table/font requirements. Descriptions of the UAV gallery, embedding figure, old timing session or 26 references below are historical.

> Current architecture update: the active figure now follows the requested five-stage PlotNeuralNet-based layout with own UAV images, consistent colours and conditional dashed RF path. See ARCHITECTURE_OVERLEAF.md. Earlier no-PlotNeuralNet design descriptions below are historical; numerical results are unchanged.

# Citation and availability audit — November 16, 2026

The manuscript uses the provided aaai2027.bst: alphabetic author–year bibliography, not chronological order of first citation. The current paper has 26 cited records; older versions had 29. Compilation checks citation structure; it does not independently prove every publication claim. Unrelated self-citations were removed, not replaced with padding.

## Records specifically rechecked in this revision

| Record | Evidence and decision |
|---|---|
| Agri-FM+ | The [CVF PDF](https://openaccess.thecvf.com/content/CVPR2025W/V4A/papers/Al_Nahian_Agri-FM_A_Self-Supervised_Foundation_Model_for_Agricultural_Vision_CVPRW_2025_paper.pdf) prints 5520–5532. Retrieved CVF landing metadata lists 5550–5562; IEEE-deposited Crossref for DOI 10.1109/CVPRW67362.2025.00548 lists 5511–5523. Cite the PDF edition with explicit pagination note; no claim these are reconciled final IEEE pages. |
| DINOv2 | TMLR 2024; [accepted-record identifier](https://openreview.net/forum?id=a68SUt6zFt). Full 26-author list cross-checked against TMLR index and [author repository](https://github.com/facebookresearch/dinov2). OpenReview publisher retrieval was browser-challenged; do not claim its PDF was inspected. |
| AgriQFS | DOI [10.1117/12.3095168](https://doi.org/10.1117/12.3095168); Crossref verifies title/authors and June 30, 2026 publication. [SPIE record](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/14028/3095168/AgriQFS--quantum-classical-hybrid-feature-selection-for-cotton-defoliation/10.1117/12.3095168.full) contains record ID 3095168; note says publisher record, not CID. Citation export blocked. CID from author screenshot not independently confirmed. |
| Beyond Green | [Author repository](https://github.com/harshitha-8/Beyond-Green-Loropetalum-and-Non-Green-Ornamental-Species-Annotation-Free-Robustness-Metrics) states accepted poster, CVPR 2026 V4A. USDA abstract does not establish archival paper status. Bibliography explicitly states poster and does not assert archival proceedings, pages or DOI. |
| Nursery chapter (removed) | Crossref DOI 10.1007/978-3-032-28469-3_33: print 2027, online August 2, 2026, pp. 512–522. Removed for relevance rather than changing year based on online date. |
| Learning to defer | [Mozannar and Sontag, PMLR 119:7076–7087, 2020](https://proceedings.mlr.press/v119/mozannar20b.html). Closest prediction/referral context; does not confer its theoretical guarantees on this router. |
| Adaptive inference | [Bolukbasi et al., PMLR 70:527–536, 2017](https://proceedings.mlr.press/v70/bolukbasi17a.html). Selective computation context, not a cotton baseline score. |

Remaining references retain the earlier citation audit; no fresh independent certification of every author/page/claim is made here. See existing FORMAT_AND_CITATION_CHECK.md for prior checks. BibTeX resolves current author–year suffixes; DINOv2 author list is not truncated in source. AgriQFS and Beyond Green receive different suffixes automatically if needed.

## Workshop and code/data wording

- [2027 official guidelines](https://agriai-workshop.github.io/aaai2027/): six pages including figures/tables/references; AAAI 2027 format; single-blind author details. No mandatory abstract code-release sentence or checklist requirement appears in the currently published rules. Submission link/camera-ready instructions are still TBA, so later organizer instructions may add requirements.
- Supplied AuthorKit27/CameraReady2027.tex line 473: no references in abstract. Lines 817–819: check whether the conference requires a reproducibility checklist; including it is conditional, not an unconditional instruction to add pages to a six-page workshop paper.
- [2026 program](https://agriai-workshop.github.io/aaai2026/) identifies BloomBench and apple-counting in technical presentation sessions.
- [BloomBench accepted PDF](https://openreview.net/pdf/a67f8d31fb96b4ed684ef16382bda6d7d3d05dac.pdf), page 2: code URL in introduction. Abstract discusses publicly available dataset without an abstract URL. [Author code](https://github.com/WUR-AI/BloomBench) explains credentialed source data and licenses; not all data become unrestricted just because code is public.
- [Apple-counting accepted PDF](https://openreview.net/pdf/9ef77b35afa8aa0736a15cb9e019068748f2374d.pdf): abstract has no code-release promise; no GitHub string found in six-page text. This is a limited observed example, not a claim all accepted papers omit code.
- Our availability paragraph describes a plan, not current public access. No repository visibility change is authorized or made. Local UAV raw imagery/EXIF/GPS remain excluded. Public imagery is retrieved from original CC BY 4.0 source; three small derived illustration panels are attributed in captions/provenance.
- PlotNeuralNet [source](https://github.com/HarisIqbal88/PlotNeuralNet), MIT license: Box primitive copied with license into figures_src/plotneuralnet. Used for vector-feature illustration, not a new neural architecture. The main paper includes its precompiled vector PDF; the main manuscript does not load TikZ/PGF packages.

## Own-image architecture update

Active Figure 1 now uses the author's own pre/post-labelled UAV crop derivatives, and is drawn in original TikZ without the PlotNeuralNet primitive. Its caption no longer cites Adke et al. for images. Figure 3 also uses own local crops. This does not remove the Adke et al. citation from the public quantitative benchmark, whose images, annotations and training target still originate from that release. Historical public figure files remain credited and are excluded from the active Overleaf dependencies. The legacy MIT source remains licensed in repository history; it is not required for the current architecture.

## Added visualization reference

Original publisher record checked: [van der Maaten and Hinton (2008), Visualizing Data using t-SNE](https://jmlr.org/papers/v9/vandermaaten08a.html), Journal of Machine Learning Research 9(86):2579–2605. Cited for the projection method, not for the cotton data, validation or original architecture. Coordinates are fitted unsupervised and folder colours are added afterward.
