"""Write a separate report from completed post-hoc results. Does not edit manuscript."""
from pathlib import Path
import json
import pandas as pd
R=Path(__file__).resolve().parents[1]
O=R/'results/posthoc_nested_grouped_cv_2026_11_18'
P=R/'research/posthoc_nested_grouped_cv_2026_11_18'
M=pd.read_csv(O/'policy_metrics_pooled_and_per_fold.csv')
C=pd.read_csv(O/'paired_comparisons_pooled_and_per_fold.csv')
D=json.loads((O/'diagnostics.json').read_text())
A=json.loads((O/'random_assignment_summary.json').read_text())
F=json.loads((P/'protocol.json').read_text())
names={'error_router':'Router','random_routing':'Random (seed 20261116)',
 'development_median':'Development median','development_mean':'Development mean',
 'calibrated_fast':'Calibrated Fast (OLS)','constant_refiner':'Constant-R',
 'fast_priority':'Fast-error priority','clipping_rule':'Clipping','disagreement_only':'Disagreement',
 'fast_only':'Fast only','refine_all':'RF all'}
def label(p):return names[p.rsplit('_',1)[0]]
def md(headers,rows):
 return '| '+' | '.join(headers)+' |\n| '+' | '.join(['---']*len(headers))+' |\n'+'\n'.join('| '+' | '.join(map(str,row))+' |' for row in rows)+'\n'
def point(policy,scope='pooled'):
 return M[(M.scope==scope)&(M.policy==policy)].iloc[0]
def pair(comp,coverage='75',scope='pooled'):
 return C[(C.scope==scope)&(C.comparator==comp+'_'+coverage)].iloc[0]
pool=M[M.scope=='pooled'];diag=D[0];random=A[0]
parts=['# Post-hoc nested grouped evaluation — 18 November 2026\n',
'**Separate results for author review. The manuscript, bibliography, frozen results, figures, PDF and existing Overleaf/reviewer ZIPs have not been edited.**\n',
'## Finding and change from the frozen 40-image experiment\n',
'On 227 out-of-fold images, the router has an accepted-case area MAE of **4.44 pp**, compared with **3.52 pp** for the inner-development median on the same 171 accepted images. Median minus router is **−0.92 pp**, with a paired source-parent bootstrap interval of **[−1.86, −0.15] pp**. The corresponding frozen 40-image point difference was −0.22 pp with an interval including zero. This new conditional interval favours the median prior; the earlier statement that the two could not be distinguished no longer describes the pooled post-hoc result. It does not establish that a prior outperforms routing on other datasets or stronger estimators.\n',
'The router also beats fixed-seed random routing here: **6.01 − 4.44 = 1.57 pp**, with paired interval **[0.79, 2.46] pp**. The frozen 40-image random-minus-router interval included zero. At full coverage, selective refinement retains a lower error than refining every image: router **5.09 pp**, RF all **5.60 pp**, difference **0.52 pp [0.10, 0.88]**. This difference is smaller than the frozen 1.31 pp.\n',
'The median prior does **not** beat the router in every fold: at nominal 75% coverage fold 1 favours the router (3.12 versus 3.76 pp); the other four fold point estimates favour the median. The router varies from **3.12 to 7.02 pp** across folds. The result supports checking area priors and deferral composition, rather than a universal claim that routing or priors are superior.\n',
'## Protocol and provenance\n',
'- All 227 eligible images and 133 filename source-parent groups were evaluated out of fold exactly once. The 44 previously inspected validation parents remain excluded; overlap is zero. No additional dataset was introduced.\n',
'- Parent bucket `b = int(SHA256("agriai-routing-v1:" + parent), 16) % 100`. Outer fold `f` uses `(b + 20*f) % 100`: train below 60, development 60–79, outer test 80–99. These are five cyclic **parent-hash-bin folds**, not balanced GroupKFold. Fold 0 is exactly the frozen split. Each outer complement has one fixed inner train/development split; no hyperparameter search or final refit on development occurs.\n',
'- The 32-tree pixel forest is trained only on inner-training masks (1,024 uniform pixels/image, depth 12, minimum leaf 10, square-root features, seed 20261116). Two scaled ridge regressors with alpha 1 learn absolute estimator errors only on inner development. Preview threshold, nine diagnostics, refinement penalty and assignment solver are unchanged. Development mean/median and OLS area calibration use inner development only.\n',
'- Outer predictions and actions were saved before opening that fold’s test masks for scoring. All 227 released mask files were separately checked against rasterized source polygons and matched exactly. The target remains whole-boll polygon-union image area, including released padding, rather than lint area, boll count or an agricultural outcome.\n',
'- Per-fold budgets are `Q = ceil(0.75*n_test)` automated outputs and at most `K = floor(0.25*n_test)` refinements. Pooled values sum accepted-case errors across folds and divide by total accepted images; they are not unweighted fold averages. Priors at 75% reuse router acceptance; heuristic/random policies use their own accepted images.\n',
'- Pointwise percentile intervals use 2,000 common source-parent bootstrap resamples with seed 20261116. The pooled analysis resamples all 133 out-of-fold parents; each fold resamples its test parents. Predictions and actions stay fixed; there is no refitting, re-routing or multiplicity correction. These conditional intervals omit training variability and the dependence induced by overlapping training sets. Filename groups are not verified independent plants, fields or sites.\n',
'- This protocol was saved before new fitting at **'+F['timestamp_utc']+'**. Dataset, exclusion, code and original tracked-file hashes are archived. The collection and frozen split had already been inspected, so this is a post-hoc internal robustness analysis, not a new prospective or external validation.\n',
'### Fold sizes\n',md(['Outer fold','Train images / parents','Development images / parents','Test images / parents'],[[x['outer_fold']]+[f"{x[s]['images']} / {x[s]['parents']}" for s in ['train','dev','test']] for x in F['folds']]),
'## Pooled policy results\n',
'Errors are percentage points of image area. Intervals below are conditional source-parent bootstrap intervals. Actual pooled nominal-75% coverage is **171/227 = 75.33%**. Router refinement is **52/227 = 22.91%**; full-coverage router refinement is **56/227 = 24.67%**. No new inference-latency claim is made. Original timings must not be paired with these new pooled MAEs.\n']
for suffix,title in [('75','Nominal 75% coverage'),('100','Full coverage')]:
 parts+=['### '+title+'\n']
 rows=[]
 for r in pool[pool.policy.str.endswith('_'+suffix)].itertuples():
  rows.append([label(r.policy),f'{r.area_mae_pp:.3f}',f'[{r.mae_parent_bootstrap_lo_pp:.3f}, {r.mae_parent_bootstrap_hi_pp:.3f}]',r.accepted,r.refined])
 parts+=[md(['Policy','MAE (pp)','95% interval (pp)','Accepted','Refined'],rows)]
parts+=['## Paired differences from the router\n',
'Positive values favour the router; negative values favour the comparator. Every 75% prior comparison uses exactly the router’s accepted images. Random and other routing rules have the same target coverage and capacity, but their own accepted sets. Full-coverage comparisons use all images.\n']
for suffix,title in [('75','Nominal 75% coverage'),('100','Full coverage')]:
 rows=[]
 for r in C[(C.scope=='pooled')&(C.coverage_group.astype(str)==suffix)].itertuples():
  rows.append([label(r.comparator),f'{r.comparator_minus_router_pp:+.3f}',f'[{r.paired_parent_bootstrap_lo_pp:+.3f}, {r.paired_parent_bootstrap_hi_pp:+.3f}]'])
 parts+=['### '+title+'\n',md(['Comparator minus router','Difference (pp)','Paired 95% interval (pp)'],rows)]
parts+=['## Every fold\n','All policy point estimates are given below. Every per-fold policy interval and paired comparator interval is in the two accompanying CSV files at full precision.\n']
for suffix,title in [('75','Nominal 75% coverage: per-fold MAE (pp)'),('100','Full coverage: per-fold MAE (pp)')]:
 rows=[]
 for policy in sorted(pool[pool.policy.str.endswith('_'+suffix)].policy):
  rows.append([label(policy)]+[f"{point(policy,f'fold_{f}').area_mae_pp:.3f}" for f in range(5)]+[f'{point(policy).area_mae_pp:.3f}'])
 parts+=['### '+title+'\n',md(['Policy','Fold 0','Fold 1','Fold 2','Fold 3','Fold 4','Pooled'],rows)]
parts+=['### Key per-fold paired intervals\n']
rows=[]
for f in range(5):
 a=pair('development_median',scope=f'fold_{f}');b=pair('random_routing',scope=f'fold_{f}')
 rows.append([f,f'{a.comparator_minus_router_pp:+.3f} [{a.paired_parent_bootstrap_lo_pp:+.3f}, {a.paired_parent_bootstrap_hi_pp:+.3f}]',f'{b.comparator_minus_router_pp:+.3f} [{b.paired_parent_bootstrap_lo_pp:+.3f}, {b.paired_parent_bootstrap_hi_pp:+.3f}]'])
parts+=[md(['Fold','Median minus router (pp, 95%)','Random minus router (pp, 95%)'],rows)]
parts+=['## Random-assignment distribution\n',
f"The pooled 1,000-seed median random MAE is **{random['median_mae_pp']:.3f} pp**, with 2.5–97.5% assignment range **[{random['assignment_2p5_pp']:.3f}, {random['assignment_97p5_pp']:.3f}] pp**. This describes allocation randomness conditional on fitted models; it is not a bootstrap confidence interval. The frozen seed 20261116 gives **{random['fixed_seed_mae_pp']:.3f} pp**, again especially favourable to random (below all 1,000 seed-0–999 draws). No one of these 1,000 pooled draws beats the router. Each seed is reset in each outer batch, matching the per-batch RNG convention; pooled fold assignments therefore share a seed.\n",
md(['Scope','Random median MAE','2.5–97.5% assignment range','Fixed seed MAE'],[[r['scope'],f"{r['median_mae_pp']:.3f}",f"[{r['assignment_2p5_pp']:.3f}, {r['assignment_97p5_pp']:.3f}]",f"{r['fixed_seed_mae_pp']:.3f}"] for r in A]),
'## Foreground composition and estimator quality\n',
f"The 56 deferred images average **{diag['deferred_reference_area_pct']:.3f}%** reference foreground, compared with **{diag['accepted_reference_area_pct']:.3f}%** for the 171 accepted images. Deferral withholds **{diag['reference_foreground_deferred_pct']:.3f}%** of the total reference foreground while withholding 24.67% of images. Deferred mean foreground is higher in every fold, although fold 3 differs only slightly. This preserves the original composition finding (17.09% versus 6.13%, and 48.17% withheld foreground on the original 40-image split). It does not measure a grower’s loss from deferral.\n",
md(['Scope','Accepted','Refined','Accepted mean foreground (%)','Deferred mean foreground (%)','Foreground withheld (%)'],[[r.scope,r.accepted,r.refined,f'{r.accepted_mean_reference_area_pct:.3f}',f'{r.deferred_mean_reference_area_pct:.3f}',f'{r.reference_foreground_deferred_pct:.3f}'] for r in M[M.policy=='error_router_75'].itertuples()]),
f"Pooled mean/median reference area is **{diag['mean_reference_area_pct']:.3f}% / {diag['median_reference_area_pct']:.3f}%**. Mean IoU is **{diag['fast_mean_iou']:.3f}** for Fast and **{diag['rf_mean_iou']:.3f}** for RF. RF reduces absolute area error on **{diag['rf_improves']}** images, increases it on **{diag['rf_harms']}**, and ties on **{diag['rf_ties']}**. Mean refinement benefit is **{diag['mean_refinement_benefit_pp']:.3f} pp**, median **{diag['median_refinement_benefit_pp']:.3f} pp**. These are outer-test out-of-fold diagnostics, not the frozen 56-image development headroom result. The weak-estimator concern remains. No modern segmenter, second dataset, agronomist evaluation or harvest/yield outcome was added.\n",
'## Verification and deliverables\n',
'- Fold 0 reproduced all frozen Fast/RF measurements, nine preview features, references, error predictions, all six original-policy action arrays and 3.741914440104167 pp router MAE (maximum numerical measurement difference below 1e−12).\n',
'- A separate cached replay reconstructs actions and controls from inner-development records and checks every pooled/per-fold MAE, all paired intervals and all 6,000 scope-by-seed random results. It requires no images or model deserialization.\n',
'- All 277 existing tracked files were SHA-256 checked and remained byte-identical. A final preservation check also covers the existing external Overleaf ZIP. No paper text, citation, figure or frozen reported number was changed.\n',
'- The supplied CVF page was retrieved successfully. Its publisher BibTeX lists *Beyond Green* in CVPR Workshops 2026, pp. 9777–9786; the exact export is saved under `research/cvf_beyond_green_2026_11_18/`. The paper bibliography remains unchanged pending your review.\n',
'Files: `policy_metrics_pooled_and_per_fold.csv`, `paired_comparisons_pooled_and_per_fold.csv`, `out_of_fold_measurements.csv`, `policy_predictions.csv`, `fold_plan.csv`, `random_assignment_1000_seeds.csv`, `diagnostics.json`, per-fold caches/models, protocol, hashes and replay script. All result files are new and explicitly post-hoc.\n',
'**Next decision:** review these numbers before any manuscript revision. The appropriate new claim is a stronger internal caution about priors and selection composition, with clear fold sensitivity; this evaluation does not supply broader crop/site evidence or establish oral-presentation suitability.\n']
(P/'REPORT.md').write_text('\n'.join(parts))
print(P/'REPORT.md')
