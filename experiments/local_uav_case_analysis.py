"""Exploratory, reference-free local diagnostics. No harm/error or treatment-effect labels."""
from pathlib import Path
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[key]='1'
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import preview,refine
import joblib,numpy as np,pandas as pd
from PIL import Image
from threadpoolctl import threadpool_limits
S=Path('/Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot');O=ROOT/'results/reviewer_revision';m=pd.read_csv(S/'annotation_manifest_TO_LABEL.csv');forest=joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter'];records=[]
with threadpool_limits(limits=1):
 for idx,row in m.iterrows():
  stage='Pre-defoliation' if 'pre_def' in row.source_relative_path.lower() else 'Post-defoliation'
  assert ('pre_def' in row.source_relative_path.lower()) or ('post_def' in row.source_relative_path.lower()),row.source_relative_path
  im=Image.open(S/row.image).convert('RGB');a0,q=preview(im);a1,_=refine(im,forest)
  records.append({'manifest_index':idx,'stage':stage,'image':row.image,'source_relative_path':row.source_relative_path,'source_sha256':row.source_sha256,'crop_xyxy':row.crop_xyxy,'fast_fraction':a0,'RF_fraction':a1,'RF_area_reduction_pp':100*(a0-a1),'intensity_disagreement_pp':100*float(q[8]),'clipped_pixels_pct':100*float(q[6]),'tile_sha256':hashlib.sha256((S/row.image).read_bytes()).hexdigest()})
d=pd.DataFrame(records);d.to_csv(O/'local_uav_case_diagnostics.csv',index=False);chosen=[]
for stage in ['Pre-defoliation','Post-defoliation']:
 pool=d[d.stage==stage];used=set()
 for case,sort,ascending in [('Low disagreement','intensity_disagreement_pp',True),('Largest RF area reduction','RF_area_reduction_pp',False),('Highest clipping','clipped_pixels_pct',False)]:
  eligible=pool[~pool.manifest_index.isin(used)]
  if case=='Low disagreement':eligible=eligible[eligible.fast_fraction>.001]
  r=eligible.sort_values([sort,'source_relative_path'],ascending=[ascending,True]).iloc[0];used.add(int(r.manifest_index));record=r.to_dict();record['case']=case;chosen.append(record)
record={'status':'Exploratory illustration selection on 48 existing centre crops; no independent local references','model_sha256':hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest(),'stage_provenance':'Pre_def and Post_Def source-folder names only; no independent treatment log or physical plot pairing','selection':'Within each stage, smallest intensity disagreement among fast-fraction>0.001; then largest signed fast-minus-RF area; then largest clipped-pixel fraction. Exclude already selected cases; break ties by source path.','RF_target':'Public proximal whole-boll polygons; local transfer accuracy unknown','clipping_definition':'Percentage of 128x128 preview pixels with max RGB channel >=250; not a calibrated camera-saturation diagnosis','no_independent_masks':True,'examples':chosen}
(O/'local_uav_case_selection.json').write_text(json.dumps(record,indent=2)+'\n');print(d.groupby('stage')[['intensity_disagreement_pp','RF_area_reduction_pp','clipped_pixels_pct']].agg(['min','max']).to_string());print(json.dumps(chosen,indent=2))
