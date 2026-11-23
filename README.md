# Accept, Refine, or Defer: Area Priors and Deferral in Cotton-Boll Verification

Latest available source package on T9: **18 November 2026**, writing and fold-figure review. The retained ZIP is preserved byte-for-byte. It contains the earlier title above and printed professor placeholders; it has **not** been verified to match the later PDF titled “Accept, Refine, or Defer: Rethinking Accuracy and Coverage in AI-Based Cotton Phenotyping.” Do not describe this package as the submitted final version without obtaining the matching final source.

See [the writing review response](docs/WRITING_AND_FOLD_REVIEW.md). The included draft has six US-letter pages, three figures, four tables, one algorithm and 19 references, using the supplied AAAI 2027 style.

- [Current PDF](output/pdf/AgriAI2027_Expanded_Evaluation_Draft.pdf)
- [Overleaf source ZIP](releases/AgriAI2027_Writing_Review_Overleaf.zip) (under 12 MB)
- Reviewer numerical reproduction: `REVIEWER_REPRODUCTION.zip` **inside the source ZIP**, with cached public results, recorded requirements and replay scripts.
- [Scientific review and results](docs/EXPANDED_EVALUATION_REVIEW.md)
- [Page/font/citation validation](output/qa/expanded_submission_verification.json)

## Evidence

The original 40-image RF results are preserved. A separate post-hoc five-fold outer evaluation tests all 227 eligible public images once, by 133 filename source-parent groups, with inner train/development fitting. Previously excluded validation parents remain excluded. A fixed 200-stage boosted pixel refiner adds a second classical model family. It increases pooled mask IoU from 0.171 to 0.290 but worsens raw area measurement. This unfavourable result and a separately declared post-hoc native-area calibration control are reported. No modern neural segmenter, independent second dataset, field validation or grower benefit is claimed.

At nominal 75% coverage, pooled RF router/median-prior MAEs are 4.44/3.52 pp; HGB router/median-prior MAEs are 4.09/3.85 pp. The median uses the corresponding router-accepted cases. Model-specific source-parent bootstrap intervals and every per-fold metric are supplied. These are internal post-hoc robustness analyses, not external validation.

## Reproduce

For cached numerical checks, extract the embedded `REVIEWER_REPRODUCTION.zip`, install its `requirements_recorded.txt`, and run from that extracted directory:

```sh
python scripts/reproduce_expanded_cached.py --out replay_output
```

With pdfLaTeX and BibTeX installed, compile and validate the active source:

```sh
sh manuscript/build.sh
python scripts/verify_package.py
```

`PDFLATEX` and `BIBTEX` may specify executable paths. The build writes the expanded PDF and leaves the earlier frozen output PDF intact. `scripts/make_expanded_reviewer_bundle.py` and `scripts/make_expanded_overleaf_zip.py` can rebuild packages. Both can read the retained ZIP's embedded reproduction inputs when the old standalone ZIPs are absent. Builders create intermediate archives when explicitly run; the checked-in release directory retains only the complete source ZIP. Full image-based fitting needs the public dataset paths recorded in the experiment scripts and refuses to replace completed studies.

Older AgriAI ZIPs from the T9 root and this repository's release directory were moved to the sibling `aai_2027_to_delete` recovery directory on 23 November 2026. Its manifest records original locations and SHA-256 checksums. Nothing was permanently deleted. Unrelated projects, datasets, manuscript files and experimental results were left in place.

## Data and author actions

Public whole-boll images/annotations: Adke et al. (2022), Sensors 22(10):3688, data DOI 10.6084/m9.figshare.19665096.v1, CC BY 4.0. These masks are whole-boll polygon unions, not local UAV lint masks. Local UAV imagery remains private and unannotated for lint area. The shared collection used in AgriQFS is disclosed in the Introduction.

Complete `ProfessorName`, `ProfessorAffiliation` and `ProfessorEmail` in `manuscript/main.tex` before upload. Their printed placeholders were retained at the author's request. Share the reviewer ZIP through an allowed review route; this repository remains private and nothing was submitted automatically. No unconfirmed funding is included. The draft is AI-assisted and has no acceptance or oral-selection guarantee.

Earlier revision notes are preserved in [the historical README](docs/HISTORICAL_README_BEFORE_EXPANDED_EVALUATION.md); their page counts and analysis statuses do not describe this revision.
