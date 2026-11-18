"""Structural checks, not certification of research validity or acceptance."""
# Dispatch the active expanded manuscript to its data-aware verification suite.
from pathlib import Path as _Path
if r"\label{tab:outer}" in (_Path(__file__).resolve().parents[1]/'manuscript/main.tex').read_text():
 import runpy
 runpy.run_path(str(_Path(__file__).with_name('verify_expanded_submission.py')),run_name='__main__')
 raise SystemExit(0)

from pathlib import Path
import hashlib,json,re,csv,zipfile
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
tex=(ROOT/'manuscript/main.tex').read_text()
bib=(ROOT/'manuscript/references.bib').read_text()
keys=set(re.findall(r'@\w+\{\s*([^,]+),',bib))
cited=set()
for block in re.findall(r'\\cite\w*\{([^}]+)\}',tex):cited.update(x.strip() for x in block.split(','))
bbl=(ROOT/'manuscript/main.bbl').read_text()
rendered=len(re.findall(r'\\bibitem',bbl))
pdf=ROOT/'output/pdf/AgriAI2027_Trust_Refine_Defer_Draft.pdf'
pages=PdfReader(pdf).pages
log_path=ROOT/'manuscript/main.log'
log=log_path.read_text() if log_path.exists() else ''
problems=[line for line in log.splitlines() if any(x in line for x in ['Overfull','undefined','LaTeX Warning:','! LaTeX Error'])]
kit=Path('/Users/harshu/Downloads/AuthorKit27.zip')
style={}
if kit.exists():
 with zipfile.ZipFile(kit) as z:
  for name in ['aaai2027.sty','aaai2027.bst']:
   matches=[n for n in z.namelist() if n.endswith('/'+name) or n==name]
   assert matches,name
   actual=(ROOT/'manuscript'/name).read_bytes()
   style[name]={'matches_user_author_kit':actual==z.read(matches[0]),'sha256':hashlib.sha256(actual).hexdigest()}
else:
 style={'local_author_kit':'Not available on this machine; bundled styles preserved.'}
with (ROOT/'output/raw_pilot/annotation_manifest_TO_LABEL.csv').open() as f:annot=list(csv.DictReader(f))
assert 1<=len(pages)<=6,len(pages)
assert keys==cited,(keys-cited,cited-keys)
assert rendered==len(keys)==18
assert not problems,problems
assert all(v['matches_user_author_kit'] for k,v in style.items() if isinstance(v,dict))
assert len(annot)==48 and all(not r['mask'] for r in annot)
available_crops=sum((ROOT/'output/raw_pilot'/r['image']).exists() for r in annot)
assert available_crops in (0,48), 'Partially reconstructed crop set'
text='\n'.join(p.extract_text() for p in pages)
assert 'harshitha.manjunatha@utdallas.edu' in text
assert 'RESULTSPENDING' not in re.sub(r'\s+', '', text)
assert '3.74' in text and '136.04' in text
assert 'public_refinement_analysis.pdf' in tex and 'local_uav_predictions.pdf' not in tex and 'acquisition_feature_map.pdf' not in tex
assert not re.search(r'github\.com/harshitha-8/SC26',tex+bib,re.I)
# Verify active measured rows and the public partition before accepting the paper.
import pandas as pd
summary=pd.concat([pd.read_csv(ROOT/'results/public_routing_v1/policy_summary.csv'),pd.read_csv(ROOT/'results/reviewer_revision/fast_error_only_policy.csv'),pd.read_csv(ROOT/'results/reviewer_revision/constant_refiner_joint_policy.csv')],ignore_index=True).set_index('policy')
new_timing=pd.read_csv(ROOT/'results/area_calibration_review/timing_summary.csv').set_index('policy')
for key in summary.index:summary.loc[key,'ms_per_input']=new_timing.loc[key,'median_ms']
labels={'fast_only':'Fast only','refine_all':'RF refine all','random_routing':'Random','clipping_rule':'Clipping rule','disagreement_only':'Disagreement','fast_error_only':r'Fast-error priority$\dagger$','constant_refiner_joint':r'Constant-R joint$\dagger$','error_router':'Error router'}
for key,label in labels.items():
 row=summary.loc[key];expected=f'{label} & {row.area_mae_pp:.2f} & {100*row.auto_coverage:.0f} & {100*row.refine_rate:g} & {row.ms_per_input:.2f}'
 assert expected in tex,expected
manifest=pd.read_csv(ROOT/'results/public_routing_v1/manifest.csv')
assert manifest.groupby('group_id').split.nunique().max()==1
assert manifest.image_sha256.is_unique
assert manifest.groupby('split').size().to_dict()=={'dev':56,'test':40,'train':131}
old=pd.read_csv(ROOT/'results/public_cotton_stress_test/manifest.csv')
assert not set(old.group_id)&set(manifest.group_id)
curve=pd.read_csv(ROOT/'results/public_routing_v1/risk_coverage.csv')
assert len(curve)==16 and curve.refine_rate.le(.25).all()

# Check own-dataset diagnostic figures retain the correct units and lack invented references.
local=json.loads((ROOT/'results/reviewer_revision/local_uav_figure_provenance.json').read_text())
assert len(local['examples'])==6 and local['candidate_counts']=={'Post-defoliation':32,'Pre-defoliation':16}
assert local['no_independent_masks'] is True
assert local['model_sha256']==hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest()

# Frozen-model provenance for the post-hoc analyses.
analysis=json.loads((ROOT/'results/reviewer_revision/analysis.json').read_text())
assert analysis['model_sha256']==hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest()
assert analysis['refinement_headroom']['improves']==9 and analysis['refinement_headroom']['harms']==44
assert 'ACCEPT' not in tex or 'TRUST' not in tex

# Comparative-review analyses must match rendered rows and keep every source parent in one OOF fold.
sensitivity=json.loads((ROOT/'results/comparative_review/sensitivity_summary.json').read_text())
assert sensitivity['public_models_sha256']==hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest()
for name,digest in sensitivity['source_hashes'].items():assert hashlib.sha256((ROOT/'results/public_routing_v1'/name).read_bytes()).hexdigest()==digest
ablation=pd.read_csv(ROOT/'results/comparative_review/development_feature_ablation.csv').set_index(['target','variant'])
for variant,label in [('fold_mean','Training-fold mean'),('area_only','Area-only ridge'),('all_nine','Nine-feature ridge')]:
 expected=f'{label} & {ablation.loc[("a0",variant),"oof_error_prediction_mae_pp"]:.2f} & {ablation.loc[("a1",variant),"oof_error_prediction_mae_pp"]:.2f}'
 assert expected in tex,expected
folds=pd.read_csv(ROOT/'results/comparative_review/development_oof_predictions.csv')
assert len(folds)==56*6 and folds.groupby('group_id').fold.nunique().max()==1
assert set(folds.image)==set(pd.read_csv(ROOT/'results/public_routing_v1/dev_measurements.csv').image)
random=pd.read_csv(ROOT/'results/comparative_review/random_assignment_seeds.csv')
assert random.seed.tolist()==list(range(1000))
assert '7.33' in tex and '5.45,9.30' in tex

dense=pd.read_csv(ROOT/'results/dense_test_routing/dense_curves.csv')
assert len(dense)==320
assert dense.groupby('policy').accepted.apply(list).apply(lambda x:x==list(range(1,41))).all()
floor=dense[dense.policy=='oracle'].set_index('accepted').mae_pp
for _,row in dense[~dense.policy.isin(['median_prior','calibrated_fast'])].iterrows():assert row.mae_pp>=floor.loc[row.accepted]-1e-9
at100=dense[(dense.policy=='error_router')&(dense.accepted==40)].iloc[0]
assert abs(at100.mae_pp-5.158502607421875)<1e-10 and at100.refinements==10
assert '5.16' in tex and '5.52' in tex and '3.52' in tex
for block in re.findall(r'\\begin\{table\}.*?\\end\{table\}',tex,re.S):assert block.index('\\caption')>block.index('\\end{tabular}')

area=pd.read_csv(ROOT/'results/area_calibration_review/area_baselines.csv').set_index('estimator')
for key,label in [('development_mean','Development mean'),('development_median','Development median'),('calibrated_fast_OLS','Calibrated Fast (OLS)'),('raw_fast','Raw Fast'),('RF_all','RF all'),('error_router','Error router')]:
 expected=f'{label} & {area.loc[key,"full_MAE_pp"]:.2f} & {area.loc[key,"fixed_router_75_MAE_pp"]:.2f}'
 assert expected in tex,expected
coincidence=json.loads((ROOT/'results/area_calibration_review/provenance.json').read_text())['coincidence_audit'];assert coincidence['equal_before_rounding'] is False
assert tex.count('\\begin{table}')==3 and tex.count('\\begin{figure*}')==3 and tex.count('\\begin{figure}')==1
assert 'public_test_cases.pdf' in tex and 'reference_estimate_scatter.pdf' in tex
assert '\\label{alg:allocation}' in tex and r'\sum_i\mathbf{1}' in tex

defer=json.loads((ROOT/'results/area_calibration_review/deferral_audit.json').read_text())
assert defer['accepted_n']==30 and defer['deferred_n']==10
assert '6.13' in tex and '17.09' in tex and '48.17' in tex
assert '[-0.29,1.56]' in tex
for policy,key in [('median_prior','development_median'),('calibrated_fast','calibrated_fast_OLS')]:
 value=dense[(dense.policy==policy)&(dense.accepted==30)].mae_pp.iloc[0]
 assert abs(value-area.loc[key,'fixed_router_75_MAE_pp'])<1e-10

# Latest presentation checks retain frozen evidence and explicit author-requested placeholders.
assert 'Area Priors and Deferral in Cotton-Boll Verification' in tex
assert all(x not in tex for x in ['supplementary logs','reviewer reproduction bundle','More decisively','The task is measurement verification.'])
assert all(('\\newcommand{\\'+name+'}') in tex for name in ['ProfessorName','ProfessorAffiliation','ProfessorEmail'])
figure_spec=json.loads((ROOT/'results/dense_test_routing/figure_specification.json').read_text())
assert figure_spec['manual_label_collisions']==[] and figure_spec['height_inches']==2.2
case_spec=json.loads((ROOT/'results/completion_review/qualitative_cases.json').read_text())
assert case_spec['changed_case']['new']=='images/boll_037_007.jpg'
assert all(x['native_pixels']==[500,500] and x['effective_dpi']>=300 for x in case_spec['native_raster_audit'])

result={'pages':len(pages),'bibliography_entries':len(keys),'cited_keys':len(cited),'rendered_references':rendered,'missing_or_unused_citations':[],'latex_warnings_or_overflows':problems,'latex_log_available':log_path.exists(),'style_files':style,'prepared_crops_in_manifest':len(annot),'crop_images_available_locally':available_crops,'completed_local_lint_masks':0,'visual_inspection':'Manual page-render inspection is separate; this script checks structure and numerical consistency.','research_status':'Folder-label diagnostics and public whole-boll routing/timing experiment completed. Public target differs from exposed lint; local lint accuracy and specialist outcomes remain unmeasured.','development_ablation':'5 source-parent-grouped folds; six predictor/target combinations verified','random_sensitivity_seeds':len(random),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()}
(ROOT/'output/qa/repository_verification.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
