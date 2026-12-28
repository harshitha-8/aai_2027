# Poster and figure sources

[View the poster](poster.png) · [Print PDF](poster.pdf) · [Pipeline](pipeline.pdf) · [Results](evidence.pdf)

The poster is a 48 × 42 inch landscape design. Confirm the board dimensions before printing. The standalone PDFs preserve vector text and paths. The diagram uses the cached RGB image, preview and masks for [boll_008_005](../manuscript/figures/assets/evaluated_public_provenance.json) to illustrate alternative actions. Branch counts describe the entire test batch.

## Rebuild

From the repository root in a Python environment with Arial, Arial Bold and Georgia Bold TrueType fonts available, run

```sh
python3 -m pip install reportlab==4.4.10 pypdfium2==5.13.0 Pillow==13.0.0
python3 poster/check.py
python3 poster/render.py
```

The renderer defaults to the macOS Supplemental fonts directory. Set `POSTER_FONTS` for another location containing `Arial.ttf`, `Arial Bold.ttf` and `Georgia Bold.ttf`. Figure labels and values are typeset in the renderer. If the experiment changes, update the values in both scripts and compare the outputs with the new study.

## Version notes

The supplied [paper](paper.pdf) is unchanged. Its title page gives the title and author order used here. Figure 1 and the estimator text mention 512 × 512, while the introduction, caption and cached example indicate 500 × 500. The diagram labels this input “Native RGB” and specifies the common 128 × 128 preview. The illustrated data come from the public benchmark. The private UAV collection is outside this evaluation.

The figures summarize Tables 1, 4 and 5. The poster expresses the RF difference as router minus median, reversing the paper’s signed comparison and interval endpoints. The 75.33% image coverage is 171/227 after rounding within folds.
