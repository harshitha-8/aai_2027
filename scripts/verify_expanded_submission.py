"""Validate the expanded manuscript against data, author kit and compiled PDF."""
from pathlib import Path
import re,json,hashlib,subprocess,zipfile,os
import numpy as np,pandas as pd
from pypdf import PdfReader
R=Path(__file__).resolve().parents[1]
tex=(R/'manuscript/main.tex').read_text();bib=(R/'manuscript/references.bib').read_text()
build=R/'output/build_expanded';pdf=R/'output/pdf/AgriAI2027_Expanded_Evaluation_Draft.pdf'
r=PdfReader(pdf);assert len(r.pages)==6
assert all(abs(float(p.mediabox.width)-612)<.01 and abs(float(p.mediabox.height)-792)<.01 for p in r.pages)
log=(build/'main.log').read_text();problems=[l for l in log.splitlines() if any(x in l for x in ['Overfull','undefined','LaTeX Warning:','! LaTeX Error'])];assert not problems,problems
keys=set(re.findall(r'@\w+\{\s*([^,]+),',bib));cited={k.strip() for block in re.findall(r'\\cite\w*\{([^}]+)\}',tex) for k in block.split(',')};assert keys==cited and len(keys)==19
bbl=(build/'main.bbl').read_text();assert len(re.findall(r'\\bibitem',bbl))==19
labels=set(re.findall(r'\\label\{([^}]+)\}',tex));refs=set(re.findall(r'\\ref\{([^}]+)\}',tex));assert refs<=labels
assert len(labels)==8,(len(labels),labels)
for image in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',tex):assert (R/'manuscript'/image).is_file(),image
assert tex.count('\\begin{table}')==3 and tex.count('\\begin{table*}')==1
assert tex.count('\\begin{figure*}')==3 and '\\begin{figure}' not in tex
for block in re.findall(r'\\begin\{table\*?\}.*?\\end\{table\*?\}',tex,re.S):assert block.index('\\caption')>block.index('\\end{tabular}')
assert not any(x in tex for x in ['\\vspace','\\vskip','\\small','\\footnotesize','\\scriptsize','\\tiny','\\setlength','\\baselinestretch'])
style_checks={}
with zipfile.ZipFile('/Users/harshu/Downloads/AuthorKit27.zip') as z:
 for name in ['aaai2027.sty','aaai2027.bst']:
  entry=next(n for n in z.namelist() if n.endswith('/'+name));assert (R/'manuscript'/name).read_bytes()==z.read(entry)
  style_checks[name]=hashlib.sha256((R/'manuscript'/name).read_bytes()).hexdigest()
# Preserve each cell of the original three numerical tables.
old=subprocess.check_output(['git','show','6612834:manuscript/main.tex'],cwd=R,text=True)
def cells(s,label):
 b=next(b for b in re.findall(r'\\begin\{table\}.*?\\end\{table\}',s,re.S) if '\\label{'+label+'}' in b)
 return b[b.index('\\begin{tabular}'):b.index('\\end{tabular}')]
for label in ['tab:routing','tab:ablation','tab:area-priors']:assert cells(tex,label)==cells(old,label),label
# New comparative table must be reconstructed exactly from the completed outer caches.
for directory,name in [('posthoc_nested_grouped_cv_2026_11_18','RF'),('posthoc_boosted_refiner_2026_11_18','HGB')]:
 o=R/'results'/directory;m=pd.read_csv(o/'policy_metrics_pooled_and_per_fold.csv');ds=json.loads((o/'diagnostics.json').read_text())
 assert json.loads((o/'COMPLETED.json').read_text())['all_227_images_outer_test_once']
 for scope,lab in [('fold_0','40'),('pooled','227 OOF')]:
  d=next(d for d in ds if d['scope']==scope);mean_iou=d['rf_mean_iou'] if name=='RF' else d['boosted_mean_iou']
  def value(p):return m[(m.scope==scope)&(m.policy==p)].iloc[0].area_mae_pp
  row=f"{lab} & {name} & {d['fast_mean_iou']:.3f} & {mean_iou:.3f} & "+' & '.join(f'{value(p):.2f}' for p in ['error_router_75','development_median_75','random_routing_75','error_router_100','refine_all_100'])
  assert row in tex,row
 plan=pd.read_csv(o/'fold_plan.csv');assert plan.groupby(['outer_fold','group_id']).role.nunique().max()==1
 assert plan[plan.role=='test'].groupby('image').size().eq(1).all()
 previous=pd.read_csv(R/'results/public_cotton_stress_test/manifest.csv');assert not(set(plan.group_id)&set(previous.group_id))
# Every formerly frozen result file is unchanged. Paper/figure edits are intentional and separate.
snapshot=json.loads((R/'research/posthoc_boosted_refiner_2026_11_18/frozen_tracked_files_before.json').read_text())
changed_results=[n for n,h in snapshot.items() if n.startswith('results/') and hashlib.sha256((R/n).read_bytes()).hexdigest()!=h]
assert not changed_results,changed_results
# Native-calibration numbers are data-derived, not estimates read from a plot.
cal=pd.read_csv(R/'results/posthoc_refiner_calibration_2026_11_18/metrics.csv')
a=[cal[(cal.scope=='pooled')&(cal.coverage==100)&(cal.family==f)].iloc[0].area_mae_pp for f in ['RF','HGB']]
assert f'calibrated RF gives {a[0]:.2f} pp' in tex and f'Calibrated HGB gives {a[1]:.2f} pp' in tex
# Audit the writing revision against its own full cached-result snapshot and case provenance.
review=R/'research/writing_and_fold_review_2026_11_18'
for n,h in json.loads((review/'frozen_result_hashes.json').read_text()).items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
cases=json.loads((review/'public_case_specification.json').read_text())
assert cases['images_are_public_only'] and cases['no_local_UAV_images'] and cases['selection_pool']==227
for c in cases['cases']:
 assert c['near_black_fraction']<.05
 if c['role']=='RF helps':assert c['rf_area_pct']>=.5 and c['fast_error_pp']>c['rf_error_pp']
 if c['role']=='RF harms':assert c['rf_error_pp']>c['fast_error_pp']
 assert c['effective_dpi']>=300
assert 'comprise' not in tex and 'The targets and data roles remain distinct' not in tex and 'These findings limit the evidence for diagnostic complexity' not in tex
assert 'available on request' in tex
# Explicitly verify the earlier 7.70 rounding coincidence.
v=pd.read_csv(R/'results/comparative_review/development_oof_predictions.csv');v=v[(v.target=='a0')&(v.variant=='fold_mean')]
fold_mean_mae=float(100*np.abs(v.true_error-v.predicted_error).mean());t=pd.read_csv(R/'results/public_routing_v1/test_measurements.csv');test_fast_mae=float(100*np.abs(t.a0-t.reference).mean());assert not np.isclose(fold_mean_mae,test_fast_mae,atol=1e-8,rtol=0)
# Traverse all embedded fonts, including form resources.
fonts=[];seen=set()
def walk(resources):
 if resources is None:return
 resources=resources.get_object()
 for f in resources.get('/Font',{}).values():
  o=f.get_object();key=str(f)
  if key in seen:continue
  seen.add(key);assert o.get('/Subtype')=='/Type1',o
  descriptor=o.get('/FontDescriptor');descriptor=descriptor.get_object() if descriptor else {}
  assert any(k in descriptor for k in ['/FontFile','/FontFile2','/FontFile3']),o
  fonts.append(dict(name=str(o.get('/BaseFont')),type=str(o.get('/Subtype')),embedded=True))
 for x in resources.get('/XObject',{}).values():
  x=x.get_object()
  if x.get('/Subtype')=='/Form':walk(x.get('/Resources'))
for p in r.pages:walk(p.get('/Resources'))
assert fonts
spec=json.loads((R/'research/writing_and_fold_review_2026_11_18/fold_figure_specification.json').read_text());assert not spec['manual_label_collisions'] and spec['minimum_text_pdf_pt']==9.2
assert spec['minimum_text_pdf_pt']*(6.875/7)>9*(72/72.27)
for name in ['ProfessorName','ProfessorAffiliation','ProfessorEmail']:
 assert re.search(r'\\newcommand\{\\'+name+r'\}\{[^}]+\}',tex)
text='\n'.join(p.extract_text() for p in r.pages)
for x in ['[Professor name]','[Professor affiliation]','[Professor email]','harshitha.manjunatha@utdallas.edu']:assert x in text,x
assert 'Poster, CVPR' not in bbl and '9777--9786' in bbl
assert '512' not in re.search(r'\\caption\{Baseline RF.*?\\label\{fig:pipeline\}',tex,re.S).group(0)
pdfimages=Path('/Users/harshu/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/poppler/bin/pdfimages')
image_listing=subprocess.check_output([str(pdfimages),'-list',str(pdf)],text=True)
resolution=[]
for line in image_listing.splitlines()[2:]:
 fields=line.split()
 if fields and fields[0].isdigit():resolution.append([int(fields[-4]),int(fields[-3])])
assert resolution and min(min(x) for x in resolution)>=300,resolution
result=dict(pages=6,paper_size='US letter',references=19,figure_files_resolve=True,citations_and_refs_resolve=True,figures=3,tables=4,algorithm=1,
 minimum_embedded_image_dpi=min(min(x) for x in resolution),latex_warnings=[],all_pdf_fonts_embedded_type1=True,type3_fonts=0,cid_fonts=0,fonts=fonts,
 author_kit_style_sha256=style_checks,original_three_table_cells_unchanged=True,frozen_result_files_changed=[],
 all227_outer_test_once=True,previous44_validation_parents_excluded=True,plot_minimum_source_points=9.2,plot_text_collisions=[],
 original_7p70_coincidence=dict(training_fold_mean_error_MAE=fold_mean_mae,independent_test_fast_MAE=test_fast_mae,equal_before_rounding=False),
 author_placeholders=['[Professor name]','[Professor affiliation]','[Professor email]'],
 pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest())
(R/'output/qa/expanded_submission_verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='fonts'},indent=2))
