"""Five randomized-order timing blocks plus one warm-up; frozen models/policies."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import time,json,joblib
import numpy as np,pandas as pd
from run_public_routing import inference,load_image,preview,refine,assign
from reviewer_requested_analysis import score_actions
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/area_calibration_review';t=pd.read_csv(B/'test_measurements.csv');dev=pd.read_csv(B/'dev_measurements.csv');manifest=pd.read_csv(B/'manifest.csv');lookup={r.image:r for r in manifest.itertuples(index=False)};ordered=[lookup[x] for x in t.image];m=joblib.load(B/'public_models.joblib');D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');c=abs(dev.a1-dev.reference).mean();policies=['fast_only','refine_all','random_routing','clipping_rule','disagreement_only','error_router','fast_error_only','constant_refiner_joint'];records=[]
def run(policy):
 if policy not in ['fast_error_only','constant_refiner_joint']:return 1000*inference(ordered,D,policy,m['segmenter'],m['error_models'],.75)[0]/40
 start=time.perf_counter();ims=[];qq=[];a0=[]
 for row in ordered:
  im=load_image(row,D);aa,q=preview(im,'full');ims.append(im);qq.append(q);a0.append(aa)
 q=np.array(qq);e=np.clip(m['error_models'][0].predict(q),0,1)
 action=score_actions(e) if policy=='fast_error_only' else assign('error_router',q,(np.round(e,12),np.full(40,c)),.75)
 output=[]
 for i,im in enumerate(ims):
  value=refine(im,m['segmenter'])[0] if action[i]=='R' else a0[i];output.append({'image':ordered[i].image,'action':action[i],'estimate':float(value) if action[i]!='D' else None})
 return 1000*(time.perf_counter()-start)/40
rng=np.random.default_rng(20261117)
for p in rng.permutation(policies):run(p)
for block in range(5):
 for position,p in enumerate(rng.permutation(policies)):
  ms=run(p);records.append(dict(block=block,position=position,policy=p,ms_input=ms))
 print('completed block',block+1,flush=True)
f=pd.DataFrame(records);f.to_csv(O/'timing_passes.csv',index=False);out=[]
for p in policies:
 x=f[f.policy==p].ms_input.to_numpy();out.append({'policy':p,'median_ms':np.median(x),'q25_ms':np.quantile(x,.25),'q75_ms':np.quantile(x,.75),'min_ms':min(x),'max_ms':max(x),'passes':5})
pd.DataFrame(out).to_csv(O/'timing_summary.csv',index=False);print(pd.DataFrame(out).to_string(index=False))
