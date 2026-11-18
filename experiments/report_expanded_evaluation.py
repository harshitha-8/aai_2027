"""Summarize actual RF/HGB outer results and remaining limitations."""
from pathlib import Path
import json,pandas as pd
R=Path(__file__).resolve().parents[1];O=R/'docs/EXPANDED_EVALUATION_REVIEW.md'
rf=R/'results/posthoc_nested_grouped_cv_2026_11_18';hg=R/'results/posthoc_boosted_refiner_2026_11_18'
frames={n:pd.read_csv(p/'policy_metrics_pooled_and_per_fold.csv') for n,p in [('RF',rf),('HGB',hg)]}
pairs={n:pd.read_csv(p/'paired_comparisons_pooled_and_per_fold.csv') for n,p in [('RF',rf),('HGB',hg)]}
def row(f,p,s='pooled'):return frames[f][(frames[f].scope==s)&(frames[f].policy==p)].iloc[0]
def table(headers,rows):return '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+'\n'.join('| '+' | '.join(map(str,x))+' |' for x in rows)+'\n'
lines=['# Expanded evaluation and manuscript review — 18 November 2026\n',
'The 227-image grouped evaluation and a fixed boosted-pixel-refiner check are complete. These are explicitly post-hoc internal analyses on the same public collection, not independent field evidence. No acceptance score or oral-selection prediction is supported.\n',
'## What was run\n',
'Five outer parent-hash-bin folds use the original SHA256 salt and rotated 60/20/20 train/development/test cutoffs. All 227 eligible images (133 source-parent IDs) occur in outer test exactly once; 44 previously inspected validation parents remain excluded. Fold 0 reproduces the original 131/56/40 partition. Routing, priors and calibration are fitted from the inner-development data of each fold. No hyperparameter search or test-based threshold selection occurred.\n',
'The refiner check uses scikit-learn HistGradientBoostingClassifier: 200 stages, rate 0.1, 31 leaves, leaf minimum 20, L2=1, balanced class weights from training pixels, early stopping off, probability threshold 0.5. The same 1,024 uniform pixels/image and seed are retained. Features are the original ten plus 3/21-window RGB means and grayscale standard deviations, intensity, saturation and absolute grayscale Laplacian (21 total). No working torch/torchvision training installation was present, so no neural/MPS result is claimed.\n',
'All five fits finished in under ten minutes total. Development masks chosen by fixed source-hash ranks 0, floor(n/2), n−1 were inspected. They are nondegenerate but show substantial false positives. The model is an alternative with higher mean IoU, not a modern segmentation benchmark or a generally superior area estimator. Its poor area outcomes are retained.\n',
'## Pooled results\n']
rows=[]
for f,p in [('RF',rf),('HGB',hg)]:
 d=json.loads((p/'diagnostics.json').read_text())[0]
 rows.append([f,f"{d['rf_mean_iou'] if f=='RF' else d['boosted_mean_iou']:.3f}",f"{row(f,'error_router_75').area_mae_pp:.3f}",f"{row(f,'development_median_75').area_mae_pp:.3f}",f"{row(f,'random_routing_75').area_mae_pp:.3f}",f"{row(f,'error_router_100').area_mae_pp:.3f}",f"{row(f,'refine_all_100').area_mae_pp:.3f}"])
lines+=[table(['Refiner','Mean IoU','Router 75 MAE','Median same cases','Random 75 MAE','Router full MAE','Refine all MAE'],rows),
'All MAEs are percentage points of image area. Nominal 75% coverage pools 171 accepted images (75.33%); each outer batch applies its own rounded capacities. RF routing uses 52 native calls, HGB 22, against a summed cap of 56. Priors reuse the corresponding router accepted set. Random seed 20261116 uses its own accepted set; its repeated-seed assignment distribution is available separately.\n',
'## Paired uncertainty\n',
'Positive comparator-minus-router differences favour routing. Intervals are pointwise 2,000-parent percentile bootstrap intervals conditional on fitted models and fixed actions, without refitting, re-routing or multiplicity correction. Pooled resampling treats filename source parents as the units; this omits model-training variability and dependencies from overlapping training sets.\n']
rows=[]
for f in ['RF','HGB']:
 for p in ['development_median_75','random_routing_75','refine_all_100','calibrated_fast_100']:
  x=pairs[f][(pairs[f].scope=='pooled')&(pairs[f].comparator==p)].iloc[0]
  rows.append([f,p,f'{x.comparator_minus_router_pp:+.3f}',f'[{x.paired_parent_bootstrap_lo_pp:+.3f}, {x.paired_parent_bootstrap_hi_pp:+.3f}]'])
lines+=[table(['Refiner','Comparator','Difference (pp)','Paired 95% interval'],rows),
'The RF median-minus-router interval now excludes zero, unlike the original 40-image comparison. With HGB it includes zero. Neither supports claiming a universal prior-versus-router ordering. A better mean mask IoU also fails to imply lower area MAE: class-balanced HGB predicts too much foreground. No second model was chosen to replace this unfavourable result.\n',
'## Per-fold central results\n']
rows=[]
for f in ['RF','HGB']:
 for i in range(5):
  scope=f'fold_{i}';r=row(f,'error_router_75',scope)
  rows.append([f,i,r.inputs,r.accepted,r.refined,f'{r.area_mae_pp:.3f}',f"{row(f,'development_median_75',scope).area_mae_pp:.3f}",f"{row(f,'random_routing_75',scope).area_mae_pp:.3f}"])
lines+=[table(['Refiner','Fold','Inputs','Accepted','Refined','Router MAE','Median MAE','Random MAE'],rows),
'Complete per-fold/pooled values and paired intervals for all 20 policy/coverage settings are in `results/posthoc_*_2026_11_18/policy_metrics_pooled_and_per_fold.csv` and `paired_comparisons_pooled_and_per_fold.csv`. The 1,000-seed distributions are in `random_assignment_1000_seeds.csv`.\n',
'## Additional native-area calibration control\n',
'After viewing HGB fold-0 area overestimation, a separate post-hoc protocol was recorded for clipped OLS calibration from native predicted area to reference area. Each calibration uses its inner-development references only and changes neither masks nor routing. This control is distinct from the initial refiner specification and does not count as a tuned refiner.\n']
cal=pd.read_csv(R/'results/posthoc_refiner_calibration_2026_11_18/metrics.csv');cp=pd.read_csv(R/'results/posthoc_refiner_calibration_2026_11_18/paired_intervals.csv');rows=[]
for x in cal[cal.scope=='pooled'].itertuples():
 c=cp[(cp.family==x.family)&(cp.scope==x.scope)&(cp.coverage==x.coverage)].iloc[0]
 rows.append([x.family,x.coverage,f'{x.area_mae_pp:.3f}',f'{c.calibrated_native_minus_router_pp:+.3f} [{c.paired_lo_pp:+.3f}, {c.paired_hi_pp:+.3f}]'])
lines+=[table(['Refiner','Coverage','Calibrated-native MAE','Minus router (pp, paired 95%)'],rows),
'## Manuscript changes and checks\n',
'- Added a clearly labelled post-hoc outer-evaluation subsection and Table 4 covering both the original split and all 227 out-of-fold cases, with IoU and routing/prior/refine-all MAEs. Updated the abstract and conclusion to reflect the mixed results.\n',
'- Preserved the original measured Table 1–3 cells and cached statistical outputs. The acquisition crop strip and identical-value table were already absent in the starting draft. Removed the redundant scalar-area scatter to make space.\n',
'- Retained the corrected public 500×500 RF architecture and real masks. The caption explicitly identifies the baseline RF configuration; the same allocation interface is used for HGB. Public qualitative examples remain unchanged, including the explicit near-empty-RF caveat. No pre/post-treatment labels were added to public images.\n',
'- Risk/paired figure uses the same frozen measurements with 9.2 pt source labels, outlined text and line/marker distinctions. The preview was shown before replacement. Programmatic text/text, text/marker, text/axis and boundary checks found no collisions.\n',
'- Used the publisher-exported CVF proceedings entry for Beyond Green (9777–9786). Added the verified Friedman gradient-boosting reference. The bibliography remains alphabetical under the supplied style.\n',
'- Preserved the professor placeholders exactly: `[Professor name]`, `[Professor affiliation]`, `[Professor email]`. Complete these manually as requested before submission. No funding or additional author details were invented.\n',
'- The repository remains private; a cached reviewer ZIP is supplied for author-controlled sharing. It has not been uploaded to a submission service.\n',
'Validation details, page/font/citation checks and ZIP-import replay are recorded under `output/qa/expanded_submission_verification.json` and `research/expanded_evaluation_paper_2026_11_18/`.\n',
'## What remains unresolved\n',
'The work now has broader internal evaluation and a second classical estimator. It still has one public proximal-image collection, no modern pretrained segmentation comparison, no independent field validation, no local UAV lint references and no measured grower decision outcome. The boosted refiner’s raw area error prevents claiming that the weak-estimator concern has been removed. These limitations are stated in the paper. The appropriate workshop fit is reliability analysis and performance benchmarking under Applications and Real-World Deployment of AI; no field deployment claim is made.\n']
O.write_text('\n'.join(lines));print(O)
if __name__=='__main__':pass
