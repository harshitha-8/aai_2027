"""Post-hoc grouped dev ablation and test random-assignment sensitivity; no model changes."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[key]='1'
from pathlib import Path
import json,hashlib
import numpy as np
import pandas as pd
from sklearn.model_selection import GroupKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/comparative_review';O.mkdir(exist_ok=True)
P=R/'research/comparative_review_2026_11_17/additional_analysis_protocol.json'
protocol=json.loads(P.read_text())
features=['area0','mean_R','mean_G','mean_B','std_ExG','laplacian_variance','clipped_fraction','threshold_range','intensity_disagreement']
dev=pd.read_csv(B/'dev_measurements.csv');manifest=pd.read_csv(B/'manifest.csv');groups=dev.image.map(manifest.set_index('image').group_id).to_numpy();assert len(np.unique(groups))==33
splits=list(GroupKFold(n_splits=5).split(dev,groups=groups));records=[];rows=[]
for target in ['a0','a1']:
 y=np.abs(dev[target].to_numpy()-dev.reference.to_numpy())
 for variant,cols in [('fold_mean',[]),('area_only',['area0']),('all_nine',features)]:
  pred=np.empty(len(dev))
  for fold,(train,held) in enumerate(splits):
   assert not (set(groups[train]) & set(groups[held]))
   if cols:
    m=make_pipeline(StandardScaler(),Ridge(alpha=1));m.fit(dev.iloc[train][cols].to_numpy(),y[train]);pred[held]=np.clip(m.predict(dev.iloc[held][cols].to_numpy()),0,1)
   else:pred[held]=y[train].mean()
   for i in held:records.append({'image':dev.image.iloc[i],'group_id':groups[i],'fold':fold,'target':target,'variant':variant,'true_error':y[i],'predicted_error':pred[i]})
  rows.append({'target':target,'variant':variant,'oof_error_prediction_mae_pp':100*np.mean(np.abs(pred-y)),'images':len(dev),'parents':len(np.unique(groups))})
pd.DataFrame(rows).to_csv(O/'development_feature_ablation.csv',index=False);pd.DataFrame(records).to_csv(O/'development_oof_predictions.csv',index=False)
test=pd.read_csv(B/'test_measurements.csv');n=len(test);accepted=int(np.ceil(.75*n));budget=int(np.floor(.25*n));e0=100*np.abs(test.a0-test.reference).to_numpy();e1=100*np.abs(test.a1-test.reference).to_numpy();values=[]
for seed in range(1000):
 order=np.random.default_rng(seed).permutation(n);keep=order[n-accepted:];refine=keep[:budget];err=e0.copy();err[refine]=e1[refine];values.append(float(err[keep].mean()))
pd.DataFrame({'seed':range(1000),'area_mae_pp':values}).to_csv(O/'random_assignment_seeds.csv',index=False)
summary=pd.read_csv(B/'policy_summary.csv').set_index('policy');router=float(summary.loc['error_router','area_mae_pp'])
result={'status':protocol['status'],'protocol_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'public_models_sha256':hashlib.sha256((B/'public_models.joblib').read_bytes()).hexdigest(),'source_hashes':{n:hashlib.sha256((B/n).read_bytes()).hexdigest() for n in ['dev_measurements.csv','test_measurements.csv','manifest.csv']},'dev_ablation':rows,'random_assignment':{'seeds':1000,'mean_mae_pp':float(np.mean(values)),'median_mae_pp':float(np.median(values)),'central_95_percent_assignment_range_pp':np.quantile(values,[.025,.975]).tolist(),'minimum_maximum_pp':[min(values),max(values)],'analytical_expectation_mae_pp':float((1-budget/accepted)*e0.mean()+(budget/accepted)*e1.mean()),'fraction_at_or_below_frozen_router':float(np.mean(np.asarray(values)<=router)),'frozen_router_mae_pp':router,'original_random_seed':20261116,'original_random_mae_pp':float(summary.loc['random_routing','area_mae_pp']),'caveat':'Assignment quantiles conditional on this batch, not sampling confidence intervals; repeated routes do not add images.'}}
(O/'sensitivity_summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
