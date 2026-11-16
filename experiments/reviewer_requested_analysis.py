"""Review-triggered exploratory analyses. Frozen models/splits; no refitting or test tuning."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[key]='1'
from pathlib import Path
import json,time,hashlib
import numpy as np
import pandas as pd
import joblib
from scipy.optimize import linear_sum_assignment
from sklearn.metrics import mean_absolute_error
from threadpoolctl import threadpool_limits
from run_public_routing import load_image,preview,refine,evaluate_actions
ROOT=Path(__file__).resolve().parents[1];BASE=ROOT/'results/public_routing_v1';OUT=ROOT/'results/reviewer_revision';OUT.mkdir(exist_ok=True)
DATA=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1')

def score_actions(e0,coverage=.75,refine_fraction=.25):
 n=len(e0);keep=int(np.ceil(coverage*n));budget=min(keep,int(np.floor(refine_fraction*n)))
 order=np.argsort(e0,kind='stable')[::-1];action=np.full(n,'D');ix=order[n-keep:];action[ix]='T';action[ix[:budget]]='R';return action

def oracle(e0,e1,coverage=1.,fraction=1.):
 n=len(e0);Q=int(np.ceil(coverage*n));K=min(Q,int(np.floor(fraction*n)));slots=['T']*(Q-K)+['R']*K+['D']*(n-Q)
 costs=np.column_stack([e0 if s=='T' else (np.minimum(e0,e1) if s=='R' else np.zeros(n)) for s in slots]);ii,jj=linear_sum_assignment(costs);a=np.full(n,'D')
 for i,j in zip(ii,jj):a[i]='T' if slots[j]=='R' and e0[i]<=e1[i] else slots[j]
 keep=a!='D';return float(np.where(a=='R',e1,e0)[keep].mean()*100),int((a=='R').sum())

def main():
 manifest=pd.read_csv(BASE/'manifest.csv');dev=pd.read_csv(BASE/'dev_measurements.csv');test=pd.read_csv(BASE/'test_measurements.csv');models=joblib.load(BASE/'public_models.joblib');features=models['features'];reg=models['error_models'];forest=models['segmenter']
 e0=abs(dev.a0-dev.reference).to_numpy();e1=abs(dev.a1-dev.reference).to_numpy();delta=100*(e0-e1)
 head={'n':len(dev),'improves':int((delta>1e-10).sum()),'harms':int((delta< -1e-10).sum()),'ties':int((abs(delta)<=1e-10).sum()),'mean_gain_pp':float(delta.mean()),'median_gain_pp':float(np.median(delta)),'gain_q10_q90_pp':np.quantile(delta,[.1,.9]).tolist(),'fast_MAE_pp':float(100*e0.mean()),'refine_all_MAE_pp':float(100*e1.mean()),'unlimited_oracle_MAE_pp':oracle(e0,e1)[0],'budget_oracle_100auto_25refine_MAE_pp':oracle(e0,e1,1.,.25)[0],'joint_oracle_75auto_25refine_MAE_pp':oracle(e0,e1,.75,.25)[0],'scope':'Development-only headroom. Oracle uses true labels and is unattainable at inference.'}
 out=dev[['image']].copy();out['e0_pp']=100*e0;out['e1_pp']=100*e1;out['delta_pp']=delta;out.to_csv(OUT/'development_refinement_gain.csv',index=False)
 pred=[np.clip(m.predict(test[features].to_numpy()),0,1) for m in reg];prediction_metrics=[]
 for i,name in enumerate(['a0','a1']):
  true=abs(test[name]-test.reference).to_numpy();constant=float(abs(dev[name]-dev.reference).mean())
  prediction_metrics.append({'action':name,'error_prediction_MAE_pp':100*mean_absolute_error(true,pred[i]),'constant_dev_mean_MAE_pp':100*mean_absolute_error(true,np.full(len(true),constant)),'scope':'Predicting absolute measurement error; not probability of a tolerance violation.'})
 groups=test.image.map(manifest.set_index('image').group_id).to_numpy();action=score_actions(pred[0]);row=evaluate_actions(action,test.a0.to_numpy(),test.a1.to_numpy(),test.reference.to_numpy(),groups,'fast_error_only',.75)
 rows={r.image:r for r in manifest.itertuples(index=False)};ordered=[rows[im] for im in test.image]
 def infer():
  start=time.perf_counter();images=[];a0=[];q=[]
  for row in ordered:
   im=load_image(row,DATA);images.append(im);value,z=preview(im,'full');a0.append(value);q.append(z)
  e=np.clip(reg[0].predict(np.array(q)),0,1);a=score_actions(e);records=[]
  for j,(im,row) in enumerate(zip(images,ordered)):
   value=a0[j]
   if a[j]=='R':value,_=refine(im,forest)
   records.append({'image':row.image,'action':a[j],'estimate':float(value) if a[j]!='D' else None})
  return 1000*(time.perf_counter()-start)/len(records),a
 infer();times=[]
 for _ in range(3):
  t,a=infer();assert np.array_equal(a,action);times.append(t)
 row['ms_per_input']=float(np.median(times));row['analysis_status']='Review-triggered exploratory ablation; original test labels already inspected; no model refitting.'
 pd.DataFrame([row]).to_csv(OUT/'fast_error_only_policy.csv',index=False)
 pd.DataFrame({'image':test.image,'group_id':groups,'action':action,'reference':test.reference,'a0':test.a0,'a1':test.a1,'predicted_fast_error':pred[0]}).to_csv(OUT/'fast_error_only_predictions.csv',index=False)
 # Compare joint errors with a one-error priority score using common parent resamples.
 old=pd.read_csv(BASE/'test_predictions.csv');joint=old[old.policy=='error_router'].set_index('image').loc[test.image].reset_index();rng=np.random.default_rng(20261116);unique=np.unique(groups);diff=[]
 err_single=np.abs(np.where(action=='R',test.a1,test.a0)-test.reference).to_numpy()*100
 err_joint=np.abs(np.where(joint.action=='R',joint.a1,joint.a0)-joint.reference).to_numpy()*100
 for _ in range(2000):
  ids=np.concatenate([np.flatnonzero(groups==g) for g in rng.choice(unique,len(unique),replace=True)]);s=ids[action[ids]!='D'];j=ids[joint.action.to_numpy()[ids]!='D']
  if len(s) and len(j):diff.append(float(err_single[s].mean()-err_joint[j].mean()))
 comparison={'fast_error_only_minus_joint_MAE_pp':row['area_mae_pp']-float(err_joint[joint.action!='D'].mean()),'parent_bootstrap_lo':float(np.quantile(diff,.025)),'parent_bootstrap_hi':float(np.quantile(diff,.975))}
 # Diagnostic-family cost profiling is development-only and post hoc.
 devrows=[rows[im] for im in dev.image];profile=[]
 for mode in ['none','clip','disagreement','full','native_rf']:
  times=[]
  for repetition in range(4):
   start=time.perf_counter()
   for dr in devrows:
    im=load_image(dr,DATA)
    if mode=='native_rf':refine(im,forest)
    else:preview(im,mode)
   t=1000*(time.perf_counter()-start)/len(devrows)
   if repetition:times.append(t)
  profile.append({'family':mode,'median_ms_per_input':float(np.median(times)),'passes':3,'images':len(devrows),'includes_decode':True,'phase':'posthoc development profile'})
  print('profile',mode,round(profile[-1]['median_ms_per_input'],3),flush=True)
 pd.DataFrame(profile).to_csv(OUT/'diagnostic_costs.csv',index=False)
 # Deterministic development-only qualitative examples, not frequency estimates.
 d=dev.copy();d['e0']=e0;d['e1']=e1;d['delta']=delta;used=set();chosen=[]
 pool=d[d.intensity_disagreement<=d.intensity_disagreement.quantile(.25)]
 a=pool.sort_values(['e0','image'],ascending=[False,True]).iloc[0];chosen.append({'kind':'Stable but wrong','image':a.image});used.add(a.image)
 a=d[~d.image.isin(used)].sort_values(['delta','image']).iloc[0];chosen.append({'kind':'Harmful refinement','image':a.image});used.add(a.image)
 pool=d[(~d.image.isin(used))&(d.clipped_fraction>=d.clipped_fraction.quantile(.75))].copy();pool['positive_bias']=pool.a0-pool.reference;a=pool.sort_values(['positive_bias','image'],ascending=[False,True]).iloc[0];chosen.append({'kind':'Bright-background risk','image':a.image})
 record={'refinement_headroom':head,'error_prediction':prediction_metrics,'fast_error_only':row,'ablation_timing_passes_ms':times if False else 'see diagnostic_costs.csv and policy row','joint_vs_fast_error_only':comparison,'failure_examples':chosen,'model_sha256':hashlib.sha256((BASE/'public_models.joblib').read_bytes()).hexdigest(),'status':'All new analyses are review-triggered and exploratory; model and split unchanged. No local lint or specialist outcomes.'}
 (OUT/'analysis.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2),flush=True)
if __name__=='__main__':
 with threadpool_limits(limits=1):main()
