"""Post-hoc dense test curves; frozen models. Bootstrap conditions on fixed actions."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import sys,json,hashlib,time
import numpy as np,pandas as pd,joblib
from run_public_routing import assign,inference
from reviewer_requested_analysis import score_actions,oracle
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/dense_test_routing';O.mkdir(exist_ok=True)
t=pd.read_csv(B/'test_measurements.csv');dev=pd.read_csv(B/'dev_measurements.csv');manifest=pd.read_csv(B/'manifest.csv');m=joblib.load(B/'public_models.joblib');q=t[m['features']].to_numpy();pred=tuple(np.clip(x.predict(q),0,1) for x in m['error_models']);constant=abs(dev.a1-dev.reference).mean();c_pred=(np.round(pred[0],12),np.full(len(t),constant));n=len(t);groups=t.image.map(manifest.set_index('image').group_id).to_numpy();unique=np.unique(groups);rng=np.random.default_rng(20261116);counts=rng.multinomial(len(unique),np.full(len(unique),1/len(unique)),size=2000);weights=counts[:,np.searchsorted(unique,groups)];e0=100*abs(t.a0-t.reference).to_numpy();e1=100*abs(t.a1-t.reference).to_numpy();perms=np.array([np.random.default_rng(s).permutation(n) for s in range(1000)]);rows=[];actions={}
for accepted in range(1,n+1):
 cov=accepted/n;K=min(accepted,n//4);random=[]
 for order in perms:
  keep=order[n-accepted:];ref=keep[:K];err=e0.copy();err[ref]=e1[ref];random.append(err[keep].mean())
 vals=np.quantile(random,[.025,.5,.975]);rows.append(dict(policy='random_median',accepted=accepted,coverage=cov,mae_pp=vals[1],lo=vals[0],hi=vals[2]))
 for name in ['error_router','constant_R','fast_priority','disagreement']:
  a=assign('error_router',q,pred,cov) if name=='error_router' else assign('error_router',q,c_pred,cov) if name=='constant_R' else score_actions(pred[0],cov) if name=='fast_priority' else assign('disagreement_only',q,None,cov)
  keep=a!='D';err=np.where(a=='R',e1,e0);row=dict(policy=name,accepted=accepted,coverage=cov,mae_pp=err[keep].mean(),refinements=int((a=='R').sum()),lo=np.nan,hi=np.nan)
  if name=='error_router':
   den=weights[:,keep].sum(1);valid=den>0;boot=(weights[:,keep]@err[keep])[valid]/den[valid];row.update(lo=np.quantile(boot,.025),hi=np.quantile(boot,.975));actions[accepted]=a
  rows.append(row)
 floor,num=oracle(e0/100,e1/100,cov,.25);rows.append(dict(policy='oracle',accepted=accepted,coverage=cov,mae_pp=floor,refinements=num,lo=np.nan,hi=np.nan))
df=pd.DataFrame(rows);df.to_csv(O/'dense_curves.csv',index=False)
# Existing operating points must reproduce exactly (bootstrap RNG intentionally recorded separately).
old=pd.read_csv(B/'risk_coverage.csv')
for row in old[old.policy=='error_router'].itertuples():assert abs(df[(df.policy=='error_router')&(df.accepted==row.accepted)].mae_pp.iloc[0]-row.area_mae_pp)<1e-10
s=pd.concat([pd.read_csv(B/'policy_summary.csv'),pd.read_csv(R/'results/reviewer_revision/fast_error_only_policy.csv'),pd.read_csv(R/'results/reviewer_revision/constant_refiner_joint_policy.csv')]);timing_file=R/'results/area_calibration_review/timing_summary.csv'
if timing_file.exists():
 timing=pd.read_csv(timing_file).set_index('policy');s['ms_per_input']=[timing.loc[k,'median_ms'] for k in s.policy]
s.to_csv(O/'compute_operating_points.csv',index=False)
a=actions[40];err=np.where(a=='R',e1,e0);paired={}
for name,base in [('fast_only',e0),('refine_all',e1)]:
 d=base-err;boot=(weights@d)/weights.sum(1);paired[name]={'reference_minus_router_pp':float(d.mean()),'paired_parent_bootstrap_95':np.quantile(boot,[.025,.975]).tolist()}
record={'post_hoc':True,'n':40,'source_groups':22,'accepted_counts':list(range(1,41)),'random_seeds':'0..999','random_band':'pointwise central assignment range, not sampling confidence','router_band':'pointwise 2000 parent resamples, fixed predictions and routing decisions; no re-routing or refitting; replicates with zero accepted weight omitted','bootstrap_seed':20261116,'oracle':'test-reference-label minimum MAE at exact output count, <=10 refinements, zero processing penalty; unattainable','full_coverage':{'mae_pp':float(err.mean()),'refinements':int((a=='R').sum()),'paired_comparisons':paired},'model_sha256':hashlib.sha256((B/'public_models.joblib').read_bytes()).hexdigest()}
print(json.dumps(record['full_coverage']),flush=True)
lookup={r.image:r for r in manifest.itertuples(index=False)};ordered=[lookup[name] for name in t.image];D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');timings={}
for policy in ['error_router','refine_all']:
 inference(ordered,D,policy,m['segmenter'],m['error_models'],1.);times=[]
 for _ in range(3):
  elapsed,records=inference(ordered,D,policy,m['segmenter'],m['error_models'],1.);times.append(1000*elapsed/n)
  if policy=='error_router':assert [r['action'] for r in records]==a.tolist()
 timings[policy]={'median_ms_input':float(np.median(times)),'three_passes_ms_input':times}
record['fresh_full_coverage_timing']=timings;record['timing_scope']='same-session warmed full-inference runs; separate from historical Table 2 timing session; one CPU thread'
(O/'provenance.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(timings),flush=True)
