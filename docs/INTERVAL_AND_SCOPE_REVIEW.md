# Interval plot, public-data architecture and scope review — November 17, 2026

This revision addresses the latest supplied figure/layout comments. Current paper: six pages, four figures, three tables, Algorithm 1 and 18 references. The original held-out measurements, models, timings, dense curves and bootstrap intervals are unchanged. New plotting reads existing cached statistics only.

## Removed audit floats and condensed motivation

The acquisition-folder crop strip and its identical-value table are removed from the active manuscript and Overleaf dependencies. Their historical files/provenance remain in the private repository. A single Introduction paragraph preserves the 1,346-image collection, author-confirmed reuse from AgriQFS, same-date/unverified-folder caveat, and the original finding: RGB/DINOv2 logistic probes and capture-time/GPS depth-one trees all reach 100% balanced accuracy over eight folder-pair holdouts. The separate audit heading is removed. The obsolete section reference in the Conclusion is changed to “local acquisition-label audit”; its substantive limitations and the Who Is Deferred analysis are otherwise unchanged.

## Figure 1: public test data and matching pipeline

The three-panel architecture has one real public input, `images/boll_008_005.jpg`, labelled 500 × 500. It uses the same verified source RGB and real Fast/RF masks; no own-UAV photos, generated pictures, placeholder masks or invented reference images are inserted. The source SHA256 and actual mask pixels were checked against the existing model/assets in the preceding review.

A explicitly returns a0; R uses native RGB pixel features and returns a1 after RF; D contains text only and withholds the measurement. The dashed route denotes conditional native RF inference, not conditional source-image decoding. RGB threshold text is clear of the elbow line. Preview/mask tiles are displayed at 342 dpi or higher, rather than being enlarged or given artificial new detail. All native images exceed 300 dpi. Both candidates were shown in chat before replacing the active PDFs. The diagram remains editable TikZ; no data/architecture contribution is fabricated.

## Figure 2: cached evidence rather than duplicated compute points

The routing figure is 7.0 × 2.2 inches. Left panel shows only random median + 95% assignment range, router + conditional parent-bootstrap band, matched-selector median prior, and raw-pair oracle. Lines are directly labelled at the right; no legend. Only router and median have markers at quarter-coverage operating points. Labels 7.33 and 3.74 identify the existing 75% point; the random band is clipped at 12 pp as the caption states.

Right panel shows six already cached comparator-minus-router differences with paired 95% source-parent intervals. Positive values favour the router. Open dots mean the interval includes zero; filled dots mean it excludes zero. The optional Fast-only comparison was found in `results/dense_test_routing/provenance.json` and is included without recomputing statistics. Normal text is 8-point Helvetica, with the explicitly requested 7-point numerical annotations; text is outlined. These font sizes are documented exceptions to the kit's general 9-point guidance. The programmatic report records zero text/text, text/marker or text/axis overlaps.

Two requested labels needed correction to match the cached records:

1. The original random-minus-router interval uses common parent resampling but **policy-specific accepted sets**. It is not a comparison on identical accepted images. The group is labelled “75% coverage”; only the median-prior row says “same cases.”
2. The cached 4.62 ms calibration timing applies to its **75%-coverage matched-selector** policy. It is not a measured full-coverage calibration time. Full-coverage mean-prior timing was also not measured. Those two timing cells contain dashes rather than substituted or invented times. Random, median-prior, RF-all and Fast-only use the appropriate existing timing records.

Exact row data and source-file hashes are retained in `results/interval_review/`. No new confidence interval, timing or selected-case statistic was computed in producing this figure. Four of the six intervals include zero; both cached raw-estimator full-coverage intervals exclude zero. This does not establish dominance over priors or stronger segmenters.

## Public examples, related work and text flow

The public reference/error examples are retained as Figure 3, byte-for-byte unchanged. They still use the released annotated benchmark; the unannotated UAV collection is not substituted. Their near-empty-RF and padding qualifications remain in the caption. The reference-versus-estimate plot becomes Figure 4 and is also unchanged.

The Beyond Green sentence is moved before the paragraph's closing contribution statement. The ablation section now describes the experiment before its table, using in-place placement. The refinement-benefit paragraph is shortened without changing any values, so its final few words are not stranded on the next page. No negative spacing, altered margins or compressed reference/body fonts are introduced.

## Beyond Green publication record

A publisher-listed proceedings entry was not verified. The available primary author record still identifies an accepted V4A poster: https://github.com/harshitha-8/Beyond-Green-Loropetalum-and-Non-Green-Ornamental-Species-Annotation-Free-Robustness-Metrics . Primary publisher searches did not supply a DOI/page record; CVPR site access was blocked by robots rules. The existing conservative workshop-poster citation is retained rather than relabelled as verified archival proceedings. An official publisher URL/DOI/BibTeX has been requested from the author and can replace it if supplied. No missing fields are guessed.

## Evaluation over all 227 images

No completed end-to-end cross-validation result over the 227 public images was found in either supplied project copy. The existing 56-image grouped development ablation is not such an evaluation. The 227 count describes the source-grouped train/development/test partition, with 40 held-out test images. The paper does not claim otherwise. No new 227-image routing statistic is inserted silently. A new nested grouped experiment would need fold-specific segmenter training, a separate inner development split for error models/priors and held-out outer parents; it cannot reuse in-sample segmenter errors as independent cross-validation. The author has been offered this as a separate explicit evaluation choice.

## Table value 7.70 and remaining author tasks

The old Table 3 is now Table 2. Its training-fold-mean error-prediction MAE is 7.696389993383897 pp; the test Fast-only measurement MAE is 7.702079589843749 pp. They round to the same display value but are distinct saved calculations; fresh reviewer replay checks both. Original numeric table rows remain unchanged.

Printed ProfessorName, ProfessorAffiliation and ProfessorEmail fields remain as confirmed by the author. Complete them before submission. Repository stays private; reviewer ZIP access requires a permitted delivery route. No unconfirmed funding is added. The small held-out sample, single collection, weak estimators and absent agronomic outcome remain empirical limitations; neither figure cleanup nor space reclaimed is described as resolving them.
