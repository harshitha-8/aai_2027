from pathlib import Path
import json,pandas as pd,numpy as np,re
import argparse,subprocess
R=Path(__file__).resolve().parents[1];ap=argparse.ArgumentParser();ap.add_argument('--outdir',type=Path,required=True);O=ap.parse_args().outdir;O.mkdir(parents=True,exist_ok=True);S=R/'results'
rf=pd.read_csv(S/'posthoc_nested_grouped_cv_2026_11_18/policy_metrics_pooled_and_per_fold.csv')
hg=pd.read_csv(S/'posthoc_boosted_refiner_2026_11_18/policy_metrics_pooled_and_per_fold.csv')
pc=pd.read_csv(S/'posthoc_boosted_refiner_2026_11_18/paired_comparisons_pooled_and_per_fold.csv')
rc=pd.read_csv(S/'posthoc_nested_grouped_cv_2026_11_18/paired_comparisons_pooled_and_per_fold.csv')
rd=json.loads((S/'posthoc_nested_grouped_cv_2026_11_18/diagnostics.json').read_text())
hd=json.loads((S/'posthoc_boosted_refiner_2026_11_18/diagnostics.json').read_text())
cal=pd.read_csv(S/'posthoc_refiner_calibration_2026_11_18/metrics.csv')
def m(frame,pol,scope='pooled'):return frame[(frame.scope==scope)&(frame.policy==pol)].iloc[0]
def pair(frame,pol,scope='pooled'):return frame[(frame.scope==scope)&(frame.comparator==pol)].iloc[0]
def ci(p):return f"[{p.paired_parent_bootstrap_lo_pp:.2f},{p.paired_parent_bootstrap_hi_pp:.2f}]"
hr=m(hg,'error_router_75');hm=m(hg,'development_median_75');hfull=m(hg,'refine_all_100');hc=pair(pc,'development_median_75')
cfull=cal[(cal.family=='HGB')&(cal.scope=='pooled')&(cal.coverage==100)].iloc[0]
crf=cal[(cal.family=='RF')&(cal.scope=='pooled')&(cal.coverage==100)].iloc[0]
s=subprocess.check_output(['git','show','6612834:manuscript/main.tex'],cwd=R,text=True)
start=s.index('\\begin{abstract}');end=s.index('\\end{abstract}',start)+len('\\end{abstract}')
abstract=r'''\begin{abstract}
Selective verification can lower reported error by improving estimates or withholding difficult cases. We study this distinction for cotton-boll foreground area using public whole-boll polygon masks. A frozen 40-image experiment gives 3.74 percentage-point MAE at three-quarter coverage, versus 3.52 for a development-median prior on the same accepted images. In a post-hoc five-fold source-parent evaluation of all 227 eligible images, these values become 4.44 and 3.52; the paired median-minus-router interval is $[-1.86,-0.15]$ pp. A 200-stage boosted refiner increases mean mask IoU from 0.171 to HGBIOU but gives HGBMAE pp when applied to every image. Its router gives HGBROUTE pp, compared with HGBPRIOR for the matched median prior. Estimator quality, area calibration and deferral composition therefore require separate evaluation. This evidence supports reporting simple area priors and which observations are withheld before attributing gains over random routing to selective refinement.
\end{abstract}'''.replace('HGBIOU',f"{hd[0]['boosted_mean_iou']:.3f}").replace('HGBMAE',f'{hfull.area_mae_pp:.2f}').replace('HGBROUTE',f'{hr.area_mae_pp:.2f}').replace('HGBPRIOR',f'{hm.area_mae_pp:.2f}')
s=s[:start]+abstract+s[end:]
s=s.replace('Evidence that area priors can match selective estimates despite large gains over random routing.','Matched-case area-prior tests across two classical refiner families and five outer source-parent folds.')
s=s.replace('Budgeted verification using public test image','Baseline RF verification using public test image')
s=s.replace('The contribution here is the empirical verification comparison, rather than a new segmentation architecture.','The contribution is an empirical test of area priors and deferral composition within this decision structure.')
s=s.replace('Refine-capacity slot: use RF only if','Refine-capacity slot: call $F_1$ only if')
s=s.replace('All additional controls and qualitative selections are post-hoc; the segmenter and error-regression models remain fixed.','These controls and qualitative selections are post-hoc; the frozen segmenter and error models remain fixed. The outer evaluation below fits separate models.')
s=s.replace("\\caption{(a) Test risk--coverage with 95\\% bands; the random band is clipped at 12 pp. (b) Paired comparator-minus-router MAE differences and 95\\% source-parent intervals; positive favours routing, open dots include zero. Random uses its own accepted set; the median uses the router's. Dashes mark unavailable matched-coverage timings.}","\\caption{Frozen 40-image RF experiment. (a) Accepted-case risk--coverage with 95\\% bands; the random band is clipped at 12 pp. (b) Comparator-minus-router MAE and paired 95\\% parent intervals; positive favours routing, open dots include zero. Random uses its own accepted set; the median uses the router's. Dashes: unmeasured timings.}")
# Replace a redundant scalar-area scatter with the broader numerical refiner comparison.
s=re.sub(r'\\begin\{figure\}\[t\]\s*\\centering\s*\\includegraphics\[width=\\columnwidth\]\{figures/reference_estimate_scatter.pdf\}.*?\\end\{figure\}\s*','',s,flags=re.S)
s=s.replace("Figure~\\ref{fig:benefit} uses seed 20261116 for the Random compute point and an unattainable test-label oracle over raw Fast/RF actions; this oracle is not a bound for calibrated estimators.","Figure~\\ref{fig:benefit} uses that seed for the paired Random comparison and plots an unattainable test-label oracle over raw Fast/RF actions; it does not bound calibrated estimators.")
s=s.replace('This is a study of a fixed, weak estimator pair; modern segmenters and additional annotated collections are needed before extending its conclusions to stronger systems.','The boosted-refiner analysis below tests sensitivity to this estimator choice; modern segmenters and independent collections remain untested.')
rows=[]
for scope,lab in [('fold_0','40'),('pooled','227 OOF')]:
 for family,frame,diag in [('RF',rf,rd),('HGB',hg,hd)]:
  d=diag[1] if scope=='fold_0' else diag[0]
  iou=d['rf_mean_iou'] if family=='RF' else d['boosted_mean_iou']
  rows.append(f"{lab} & {family} & {d['fast_mean_iou']:.3f} & {iou:.3f} & {m(frame,'error_router_75',scope).area_mae_pp:.2f} & {m(frame,'development_median_75',scope).area_mae_pp:.2f} & {m(frame,'random_routing_75',scope).area_mae_pp:.2f} & {m(frame,'error_router_100',scope).area_mae_pp:.2f} & {m(frame,'refine_all_100',scope).area_mae_pp:.2f} \\\\")
section=r'''\subsection{Post-hoc Outer Evaluation and Refiner Check}
We evaluate every eligible image once in five outer source-parent folds (Table~\ref{tab:outer}). For fold $f\in\{0,\ldots,4\}$, rotate the original parent hash bucket by $20f$ modulo 100; buckets below 60 train the refiner, 60--79 fit error models and priors, and 80--99 form the outer test set. Test sizes are 40, 56, 50, 33 and 48; the 44 previously inspected validation parents remain excluded. Fold 0 reproduces the frozen split. This internal, post-hoc check is not external validation.

We also replace RF with a histogram gradient-boosted pixel classifier \citep{friedman2001}: 200 stages, learning rate 0.1, 31 leaves, minimum leaf size 20, $L_2=1$, training-only class balancing, no early stopping, and threshold 0.5. Its 21 features add $3\times3$ and $21\times21$ RGB means and grayscale standard deviations, intensity, saturation and absolute Laplacian to the original ten. Pixel sampling, seed, preview, error regressors, priors, penalty and capacity rules are unchanged; each fold fits its own models without tuning. Figure~\ref{fig:pipeline} shows the baseline RF configuration.

Pooled MAE weights accepted images, rather than fold means. Nominal three-quarter coverage accepts 171/227 images; RF routing refines 52, against a summed allowance of 56. RF median-minus-router MAE is $-0.92$ pp, paired 95\% interval $[-1.86,-0.15]$; unlike the frozen comparison, this interval excludes zero. Random-minus-router is $1.57$ pp, $[0.79,2.46]$. RF router MAE ranges from 3.12 to 7.02 across folds, and the matched median has lower point error in four of five folds.

BOOSTEDRESULT

A further post-hoc diagnostic fits clipped OLS from native estimated area to reference area on each inner-development split. It gives RFNATCAL/HGBNATCAL pp at full coverage for RF/HGB, without changing masks or routing. Scalar calibration therefore needs checking alongside mask overlap. All outer intervals resample cached predictions by source parent 2,000 times, without refitting or re-routing; they omit training variability and have no multiplicity correction. Timings above concern only the frozen RF experiment.

\begin{table*}[t]
\centering
\begin{tabular}{@{}llrrrrrrr@{}}
\toprule
& & \multicolumn{2}{c}{Mean IoU} & \multicolumn{3}{c}{75\%-coverage MAE (pp)} & \multicolumn{2}{c}{Full-coverage MAE (pp)}\\
Images & Refiner & Fast & Refiner & Router & Median & Random & Router & Refine all\\
\midrule
OUTERROWS
\bottomrule
\end{tabular}
\caption{Post-hoc refiner comparison on the frozen 40-image split and five-fold outer predictions for 227 images/133 source parents. Median uses each router's accepted set; Random uses seed 20261116 and its own set. IoU covers all images. OOF values pool held-out images with per-fold output/refinement capacities; full-coverage MAEs use all cases.}
\label{tab:outer}
\end{table*}

'''
boost=f"Boosting raises pooled refiner IoU from 0.171 to {hd[0]['boosted_mean_iou']:.3f}, but refine-all area MAE is {hfull.area_mae_pp:.2f} pp. HGB routing gives {hr.area_mae_pp:.2f} pp and uses {int(hr.refined)} refinements; its matched median gives {hm.area_mae_pp:.2f}. Median minus router is ${hc.comparator_minus_router_pp:.2f}$ pp, interval ${ci(hc)}$. Better localization alone therefore does not establish better area measurement."
section=section.replace('BOOSTEDRESULT',boost).replace('HGBNATCAL',f'{cfull.area_mae_pp:.2f}').replace('RFNATCAL',f'{crf.area_mae_pp:.2f}').replace('OUTERROWS','\n'.join(rows))
s=s.replace('\\subsection{Who Is Deferred?}',section+'\\subsection{Who Is Deferred?}')
s=s.replace(' (Figure~\\ref{fig:scatter})','')
s=s.replace('At 75\\% coverage the 30 accepted images average','In the frozen RF split, the 30 accepted images average')
s=s.replace('Coverage alone does not describe which agricultural observations remain available.',f'Across outer folds, RF/HGB deferral withholds {rd[0]["reference_foreground_deferred_pct"]:.2f}\\%/{hd[0]["reference_foreground_deferred_pct"]:.2f}\\% of reference foreground while withholding 56/227 images. Coverage alone does not describe which agricultural observations remain available.')
start=s.index('\\section{Conclusion and Limitations}');end=s.index('\\section{Acknowledgments}',start)
conclusion=r'''\section{Conclusion and Limitations}
The frozen experiment and post-hoc outer evaluation show that gains over random routing do not establish a need for native refinement. With RF, the matched median prior has lower pooled MAE than routing, with a conditional paired interval excluding zero. The boosted refiner improves mask IoU but exposes a separate area-calibration problem. Refiner quality, simple area priors and the foreground withheld by deferral should therefore be evaluated together.

Evidence remains limited to one proximal-image dataset and two classical refiners. Filename groups do not verify independent plants or sites. Modern pretrained segmentation, a second dataset, field validation, UAV lint masks and specialist outcomes remain untested; no harvest, yield or grower benefit is established.

'''
s=s[:start]+conclusion+s[end:]
s=s.replace('Code, split manifests, cached public predictions and timing records are planned for public release after acceptance at', 'A reviewer reproduction ZIP accompanies this draft; code and data records are planned for release after acceptance at')
# Do not imply an automatic upload; the reviewer ZIP is bundled, not submitted.
s=s.replace('A reviewer reproduction ZIP accompanies this draft;', 'A reviewer reproduction ZIP is supplied separately;')
# Declare wide floats before the paragraph that would otherwise push them past its page break.
case=re.search(r'\\begin\{figure\*\}\[t\]\s*\\centering\s*\\includegraphics\[width=\\textwidth\]\{figures/public_test_cases.pdf\}.*?\\end\{figure\*\}',s,re.S).group(0)
s=s.replace(case+'\n','').replace('\\subsection{Refinement Benefit and Cost}',case+'\n\n\\subsection{Refinement Benefit and Cost}')
outer=re.search(r'\\begin\{table\*\}\[t\].*?\\label\{tab:outer\}\s*\\end\{table\*\}',s,re.S).group(0)
s=s.replace(outer+'\n','').replace('\\subsection{Routing Results and Interpretation}',outer+'\n\n\\subsection{Routing Results and Interpretation}')
s=s.replace('We evaluate every eligible image once in five outer source-parent folds (Table~\\ref{tab:outer}). For fold $f\\in\\{0,\\ldots,4\\}$, rotate the original parent hash bucket by $20f$ modulo 100; buckets below 60 train the refiner, 60--79 fit error models and priors, and 80--99 form the outer test set. Test sizes are 40, 56, 50, 33 and 48; the 44 previously inspected validation parents remain excluded. Fold 0 reproduces the frozen split. This internal, post-hoc check is not external validation.', 'Five outer source-parent folds rotate the original hash bucket by $20f$ modulo 100, retaining cutoffs 60/80 for inner training/development/outer test (Table~\\ref{tab:outer}). Each eligible image is tested once; fold sizes are 40, 56, 50, 33 and 48. The 44 previously inspected validation parents remain excluded. Fold 0 reproduces the frozen partition; this post-hoc check is internal.')
s=s.replace('Pixel sampling, seed, preview, error regressors, priors, penalty and capacity rules are unchanged; each fold fits its own models without tuning. Figure~\\ref{fig:pipeline} shows the baseline RF configuration.', 'Each fold retains the pixel sampling, seed, preview, error regressors, priors and routing settings, without tuning. Figure~\\ref{fig:pipeline} shows the RF configuration.')
s=s.replace('Pooled MAE weights accepted images, rather than fold means. Nominal three-quarter coverage accepts 171/227 images; RF routing refines 52, against a summed allowance of 56.', 'Pooled MAE weights accepted images. Three-quarter coverage accepts 171/227 images; RF routing uses 52 of 56 allowed refinements.')
s=s.replace('A further post-hoc diagnostic fits clipped OLS from native estimated area to reference area on each inner-development split.', 'A further post-hoc check calibrates native area by clipped inner-development OLS.')
s=s.replace('Scalar calibration therefore needs checking alongside mask overlap. All outer intervals resample cached predictions by source parent 2,000 times, without refitting or re-routing; they omit training variability and have no multiplicity correction. Timings above concern only the frozen RF experiment.', 'Outer intervals use 2,000 source-parent resamples of fixed predictions/actions; training variability and multiplicity correction are excluded. Timings concern the frozen RF experiment.')
s=s.replace('On 56 development images, refinement helps nine, harms 44 and leaves three unchanged (mean benefit $+2.32$ pp; median $-1.08$ pp). Test MAEs for Fast/RF absolute-error prediction are 2.76/3.31 pp, versus 6.35/4.19 pp for constant development-mean forecasts. Figure~\\ref{fig:cases} shows test examples.', 'On 56 development images, RF helps nine, harms 44 and ties three (mean benefit $+2.32$ pp; median $-1.08$ pp). Fast/RF test error-prediction MAEs are 2.76/3.31 pp, versus 6.35/4.19 pp for development-mean forecasts. Figure~\\ref{fig:cases} shows test masks.')
s=s.replace('\\begin{table}[ht]', '\\begin{table}[t]')
s=s.replace(' Figure~\\ref{fig:benefit} reports every accepted count and distinguishes assignment ranges from conditional bootstrap intervals.', '')
s=s.replace('On 56 development images, RF helps nine, harms 44 and ties three (mean benefit $+2.32$ pp; median $-1.08$ pp). Fast/RF test error-prediction MAEs are 2.76/3.31 pp, versus 6.35/4.19 pp for development-mean forecasts. Figure~\\ref{fig:cases} shows test masks.', 'Development refinement helps 9/56 images, harms 44 and ties three (mean benefit $+2.32$ pp; median $-1.08$ pp). Test Fast/RF error-prediction MAEs are 2.76/3.31 pp, versus 6.35/4.19 for development-mean forecasts. Figure~\\ref{fig:cases} shows test examples.')
s=s.replace('Development refinement helps 9/56 images, harms 44 and ties three (mean benefit $+2.32$ pp; median $-1.08$ pp). Test Fast/RF error-prediction MAEs are 2.76/3.31 pp, versus 6.35/4.19 for development-mean forecasts. Figure~\\ref{fig:cases} shows test examples.', 'RF helps 9/56 development images, harms 44 and ties three (mean benefit $+2.32$ pp; median $-1.08$ pp). Test Fast/RF error-forecast MAEs are 2.76/3.31 pp, versus 6.35/4.19 for development-mean constants. Figure~\\ref{fig:cases} shows test masks.')
(O/'main.tex').write_text(s)
b=subprocess.check_output(['git','show','6612834:manuscript/references.bib'],cwd=R,text=True)
start=b.index('@misc{manjunatha2026beyondgreen') if '@misc{manjunatha2026beyondgreen' in b else -1
if start>=0:
 end=b.find('\n}',start)+2
 export=(R/'research/cvf_beyond_green_2026_11_18/publisher_export.bib').read_text().replace('Manjunatha_2026_CVPR','manjunatha2026beyondgreen').replace('9777-9786','9777--9786')
 b=b[:start]+export+b[end:]
b+='\n@article{friedman2001,\n author={Friedman, Jerome H.},\n title={Greedy Function Approximation: A Gradient Boosting Machine},\n journal={The Annals of Statistics},volume={29},number={5},pages={1189--1232},year={2001},doi={10.1214/aos/1013203451}\n}\n'
(O/'references.bib').write_text(b)
print('Prepared new paper source, preserving original measured table rows and all coauthor placeholders.')
