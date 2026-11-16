# Can we count cotton bolls without annotations?

Assessment and exploratory code update: November 16, 2026.

**Yes, we can generate candidate counts without new cotton training annotations. No, the current data and prototype cannot establish accurate boll counts without an independent reference.** A pretrained model can have annotation-free inference on this dataset while having used labelled data during its original training. Neither agreement between algorithms nor transformation consistency replaces an independent test.

## What the current Quantum Harvest source actually does

Source checked: https://huggingface.co/spaces/Harshitha09/quantum_Harvest/blob/main/app.py . A reproducibility record, including the retrieved source hash and current Space revision, is in `results/annotation_free_candidates/quantum_harvest_source_audit.json`. This was source inspection, not execution of the remote app or its serialized model.

- A four-feature SVM classifies supplied pre/post categories. This is separate from counting.
- Counting downsizes the entire photograph to a 640-pixel long edge, applies CLAHE, morphological top-hat filters and Otsu thresholding, then filters bright-region contours. The 5,280-pixel original long edge is reduced by 8.25 times, which can merge or remove small visible structures.
- `detect_cotton_bolls` takes the classification label and multiplies the pre-labelled result by **1.6**. The source explicitly calls this an artificial multiplier intended to meet expected counts. It is not a measured occlusion correction and must not be used in a scientific count estimate.
- Its contour area minimum is zero. Very permissive brightness/saturation gates can admit bright background and noise. One contour need not equal one boll: a boll may fragment into several regions, while several bolls may merge into one region.
- When neither a model nor the fallback training CSV is available, classification assigns fixed 65%/35% values. Those are demo outputs, not measured confidence.
- The interface infers readiness for mechanical harvest from post-defoliation classification. This has not been validated by the present project and must not be carried into the paper as an agronomic result.
- A contour-drawing step uses downsampled coordinates directly on the original-resolution image, while its rectangles are rescaled. Consequently, those two overlay elements need not refer to the same original-image coordinates.

The prototype is useful as a UI and historical baseline. It is not ground truth, and its displayed number cannot train or validate a new model as if it were a manual count. The live Space has not been modified by this repository update.

## What the cotton collection supports

The existing audit found 1,549 image paths and 1,346 unique SHA256 images. Exact repeats must be removed before any image-total analysis. Distinct frames can still overlap spatially. No verified physical plot/flight-to-treatment map, boll-centre labels, bounding boxes, or original expert-label mapping has been recovered for this collection. All capture-date headers report September 29, 2025; directory names do not prove a temporal pre/post experiment on the same plots.

The prepared native-resolution crops visibly contain exposed white cotton and substantial background/occlusion. They can support an exploratory visible-cotton counting study, provided the counting unit is defined first. An exposed boll, a visible lint lobe, and a connected white cluster are different targets. Aerial RGB cannot reveal the number of fully occluded bolls. No algorithmic multiplier can recover that quantity without independently justified assumptions and evidence.

Do not sum raw-frame candidate counts into a field total. That requires spatial registration, a sampling design or a georeferenced non-duplicated representation, and overlap handling. The 48 centre crops are a feasibility sample rather than a representative field survey.

## New stage-blind candidate baseline and actual pilot

`experiments/annotation_free_candidates.py` applies fixed white-region thresholds to the same native-resolution crops, removes regions smaller than four pixels, and reports both connected components and distance-transform local-maxima candidates. It uses neither stage labels nor a multiplier. Local-maximum neighbourhood radii of 3, 5 and 7 pixels are an exploratory scale sensitivity study, not agronomically calibrated boll sizes. A local-maximum neighbourhood is not a guaranteed minimum distance between all returned peaks.

Executed on all 48 prepared 512×512 crops, three intensity views and three radii: **432 image/view/parameter records**. At radius 5:

| View | Mean bright-region components | Mean local-maxima candidates | Mean candidate area fraction |
| --- | ---: | ---: | ---: |
| Original | 406.48 | 522.44 | 0.065849 |
| Intensity ×0.8 | 298.21 | 382.92 | 0.050467 |
| Intensity ×1.2 | 541.73 | 661.38 | 0.093459 |

All 48 crops changed their radius-5 local-maxima count under at least one intensity transformation. The same fixed image region is compared within each case. These are measured algorithm outputs, **not measured cotton-boll counts, errors, or accuracy**. The synthetic unit checks passed; that establishes limited software behaviour, not agricultural validity. CSV outputs and explicit scope limitations are in `results/annotation_free_candidates/`.

The findings make a defensible point: simply obtaining a plausible number is insufficient. Even an algorithm without stage-dependent inflation remains sensitive to image conditions. The six-page draft therefore continues to target independently verified visible-area measurements; these new candidate outputs are supplementary exploratory progress, not replacements for its pending results.

## Stronger annotation-light counting route

1. Define the target as **visible exposed bolls within a fixed image region**, and have a cotton specialist decide how to handle partially visible bolls and touching lint clusters. If that unit cannot be reliably distinguished at this resolution, use visible area instead.
2. Evaluate a pretrained text-prompted counter on native-resolution crops, initially with a fixed prompt such as “exposed cotton bolls.” CountGD supports text-only, exemplar-only, and combined prompting; its project and NeurIPS paper describe those capabilities. DAVE is another detect-and-verify counting precedent with low/zero-shot modes. They are candidate baselines, not established cotton solutions or claims about the newest best model.
3. Keep original image support fixed. If using overlapping inference tiles, map predicted centres to original coordinates and use a single ownership rule or duplicate suppression. Check boundary cases. Record model revisions, licences, prompts, tiling, threshold settings, runtime and device. Do not silently compare different crop extents.
4. Use consistency across brightness, flips and tile offsets to flag instability. Also inspect stable false positives. Stability is a diagnostic, not a probability of correctness or a count-error confidence interval.
5. For credible counting results, obtain an independently counted held-out subset. Point clicks or per-crop counts can cost much less than full segmentation masks. Use a double-annotated subset to assess whether the chosen counting unit is observable. Keep all derivatives of the same parent and nearby overlapping imagery together. Choose any settings on separate development images.
6. Report MAE, bias, over/undercounting, performance by cotton density/occlusion and grouped uncertainty, alongside runtime and review coverage. Keep fully hidden-boll estimation, field inventory, yield and harvest readiness outside the claim.

Without any manual reference at all, the publishable claim must be narrowed to an exploratory candidate-generation/consistency study. It cannot claim counting accuracy, successful agronomic decisions, superiority to prior counting work, or safe field deployment. A small genuine count reference is a stronger use of limited time than inventing a correction factor or adding agent terminology.

Primary sources:

- CountGD official project: https://www.robots.ox.ac.uk/~vgg/research/countgd/
- CountGD, NeurIPS 2024: https://papers.nips.cc/paper_files/paper/2024/hash/57c56985d9afe89bf78a8264c91071aa-Abstract-Conference.html
- CountGD official code: https://github.com/niki-amini-naieni/CountGD
- DAVE, CVPR 2024: https://openaccess.thecvf.com/content/CVPR2024/html/Pelhan_DAVE_-_A_Detect-and-Verify_Paradigm_for_Low-Shot_Counting_CVPR_2024_paper.html
- DAVE official code: https://github.com/jerpelhan/DAVE

Reproduce locally (the crop images stay out of Git):

```sh
python experiments/test_annotation_free_candidates.py
python experiments/annotation_free_candidates.py \
  --manifest /Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot/annotation_manifest_TO_LABEL.csv \
  --out results/annotation_free_candidates
```

This command reproduces only the classical candidate pilot. CountGD and DAVE have not been downloaded, run or validated on these cotton images in this update.
