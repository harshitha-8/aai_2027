"""Post-hoc same-solver control: per-image fast error, constant dev-mean refiner error."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import time,json,joblib
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from run_public_routing import assign,evaluate_actions,preview,refine,load_image
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/reviewer_revision';D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1')
def main():
 dev=pd.read_csv(B/'dev_measurements.csv');test=pd.read_csv(B/'test_measurements.csv');manifest=pd.read_csv(B/'manifest.csv');model=joblib.load(B/'public_models.joblib');f=model['features'];m=model['error_models'][0];forest=model['segmenter']
 c=float(abs(dev.a1-dev.reference).mean());e0=np.clip(m.predict(test[f].to_numpy()),0,1);e0=np.round(e0,12);pred=(e0,np.full(len(e0),c));q=test[f].to_numpy();action=assign('error_router',q,pred,.75)
 groups=test.image.map(manifest.set_index('image').group_id).to_numpy();result=evaluate_actions(action,test.a0.to_numpy(),test.a1.to_numpy(),test.reference.to_numpy(),groups,'constant_refiner_joint',.75)
 lookup={x.image:x for x in manifest.itertuples(index=False)};ordered=[lookup[n] for n in test.image]
 def infer():
  start=time.perf_counter();ims=[];aa=[];qq=[]
  for row in ordered:
   im=load_image(row,D);v,z=preview(im,'full');ims.append(im);aa.append(v);qq.append(z)
  z=np.array(qq);e=np.round(np.clip(m.predict(z),0,1),12);a=assign('error_router',z,(e,np.full(len(e),c)),.75);records=[]
  for i,(im,row) in enumerate(zip(ims,ordered)):
   v=aa[i]
   if a[i]=='R':v,_=refine(im,forest)
   records.append({'image':row.image,'action':a[i],'estimate':float(v) if a[i]!='D' else None})
  return 1000*(time.perf_counter()-start)/len(records),a
 infer();times=[]
 for _ in range(3):
  t,a=infer();assert np.array_equal(a,action);times.append(t)
 result['ms_per_input']=float(np.median(times));result['analysis_status']='Post-hoc same-solver ablation; frozen models, constant native error from development only.'
 pd.DataFrame([result]).to_csv(O/'constant_refiner_joint_policy.csv',index=False)
 pd.DataFrame({'image':test.image,'group_id':groups,'action':action,'a0':test.a0,'a1':test.a1,'reference':test.reference}).to_csv(O/'constant_refiner_joint_predictions.csv',index=False)
 (O/'constant_refiner_joint_scope.json').write_text(json.dumps({'constant_development_refiner_error':c,'timing_passes_ms_per_input':times,'same_assignment_solver':True,'numeric_tie_handling':'Fast-error predictions rounded to 12 decimals to make cached and fresh inference identical under constant-refiner cost ties','no_refit_or_test_tuning':True,'scope':result},indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
 with threadpool_limits(limits=1):main()
