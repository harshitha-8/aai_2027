"""Frozen RGB stress diagnostic against public whole-boll silhouettes.
These annotations do NOT match the paper exposed-lint target.
No training, threshold tuning or controller evaluation. Proximal public images.
"""
import argparse,json,hashlib,csv,time
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
from evaluate_masks import predictions,scores

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--manifest',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
 entries=list(csv.DictReader(a.manifest.open()));rows=[]
 if len(entries)!=50:raise ValueError('Expected the complete 50-image official mask-validation set')
 for row in entries:
  ip=a.manifest.parent/row['image'];mp=a.manifest.parent/row['mask']
  if hashlib.sha256(ip.read_bytes()).hexdigest()!=row['image_sha256']:raise ValueError('Image checksum mismatch')
  with Image.open(ip) as im:rgb=im.convert('RGB');x=np.asarray(rgb);size=rgb.size;preview=np.asarray(rgb.resize((128,128),Image.Resampling.LANCZOS))
  with Image.open(mp) as im:true=np.asarray(im.convert('L'))>0
  if true.shape!=x.shape[:2]:raise ValueError('Mask shape mismatch')
  if not true.any():raise ValueError('This release entry unexpectedly has an empty reference')
  p=predictions(x)
  small=predictions(preview)['brightness_saturation_exg']
  native_fast=np.asarray(Image.fromarray(np.uint8(small)*255).resize(size,Image.Resampling.NEAREST))>0
  methods={'preview128_fixed_RGB':(native_fast,float(small.mean())),'native_fixed_RGB':(p['brightness_saturation_exg'],float(p['brightness_saturation_exg'].mean())),'native_brightness':(p['brightness'],float(p['brightness'].mean())),'native_brightness_saturation':(p['brightness_saturation'],float(p['brightness_saturation'].mean()))}
  for name,(mask,estimate) in methods.items():
   s=scores(mask,true);err=abs(estimate-float(true.mean()))
   rows.append({'image':row['image'],'group_id':row['group_id'],'method':name,'reference_fraction':float(true.mean()),'estimated_fraction':estimate,'area_error_pp':100*err,'signed_area_error_pp':100*(estimate-float(true.mean())),'iou':s['iou'],'dice':s['dice'],'within_0p5pp':int(err<=.005),'annotation_instances':int(row['annotation_instances'])})
 d=pd.DataFrame(rows);a.out.mkdir(parents=True,exist_ok=True);d.to_csv(a.out/'per_image.csv',index=False)
 summary=[];rng=np.random.default_rng(20261116)
 for method,g in d.groupby('method'):
  parent=g.groupby('group_id')[['area_error_pp','signed_area_error_pp','iou','dice','within_0p5pp']].mean()
  for metric in parent:
   values=parent[metric].to_numpy();boot=values[rng.integers(0,len(values),(2000,len(values)))].mean(1)
   summary.append({'method':method,'metric':metric,'equal_parent_mean':float(values.mean()),'parent_bootstrap_95lo':float(np.quantile(boot,.025)),'parent_bootstrap_95hi':float(np.quantile(boot,.975)),'image_mean':float(g[metric].mean()),'images':len(g),'parent_filename_groups':len(parent)})
 pd.DataFrame(summary).to_csv(a.out/'summary.csv',index=False)
 q=d.pivot(index=['group_id','image'],columns='method',values='area_error_pp');delta=q.preview128_fixed_RGB-q.native_fixed_RGB
 record={'images':len(entries),'parent_filename_groups':int(d.group_id.nunique()),'manual_reference':'union of released boll-instance polygons, rasterized using Pillow; not generated pseudo-labels','dataset':'Figshare 19665096.v1 official 50-image mask validation set','thresholds':'unchanged fixed RGB rule from manuscript; min intensity160, saturation0.15, excess green5, R140, B140','training_or_tuning':False,'controller_evaluated':False,'exposed_lint_accuracy_evaluated':False,'annotation_target_matches_current_paper':False,'semantic_warning':'Released polygons outline whole bolls, including shells, rather than exposed white lint; metrics are a broader-target stress diagnostic, not exposed-lint validation.','actual_cross_dataset_transfer_evaluated':False,'local_UAV_accuracy_evaluated':False,'specialist_utility_evaluated':False,'refinement_lower_error_images':int((delta>1e-12).sum()),'refinement_higher_error_images':int((delta< -1e-12).sum()),'refinement_tied_images':int((abs(delta)<=1e-12).sum()),'mean_refinement_gain_pp':float(delta.mean()),'manifest_sha256':hashlib.sha256(a.manifest.read_bytes()).hexdigest(),'limits':['External proximal-image benchmark, not a new UAV site/flight.','Filename parents control crop dependence; physical plant/site identities are not verified.','The public validation data have now been inspected. Future model/threshold choices require a new untouched test.','0.5pp is the previously proposed discussion tolerance, not an agronomic safety standard.','Bootstrap intervals summarize this sample under parent-group resampling, not guaranteed cross-farm generalization.','No learned model results or deployed-user benefits are inferred.']}
 (a.out/'scope.json').write_text(json.dumps(record,indent=2)+'\n')
 print(pd.DataFrame(summary).pivot(index='method',columns='metric',values='equal_parent_mean').round(5).to_string());print(json.dumps(record,indent=2))
if __name__=='__main__':main()
