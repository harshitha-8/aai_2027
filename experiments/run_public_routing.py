"""Exploratory public whole-boll routing benchmark. Never interprets labels as lint masks.
Train segmentation on train parents; error regressors on dev parents; report test only.
Timing reruns inference without masks/target errors, including only selected refinement.
"""
import os
for name in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[name]='1'
import argparse,json,time,hashlib,platform,sys
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
from scipy import ndimage as ndi
from scipy.optimize import linear_sum_assignment
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits
import joblib,sklearn
from evaluate_masks import predictions,scores
SEED=20261116
POLICIES=['fast_only','refine_all','random_routing','clipping_rule','disagreement_only','error_router']
FEATURES=['area0','mean_R','mean_G','mean_B','std_ExG','laplacian_variance','clipped_fraction','threshold_range','intensity_disagreement']

def pixel_features(rgb):
 x=np.asarray(rgb,dtype=np.float32)/255.;h,w=x.shape[:2]
 local=ndi.uniform_filter(x,size=(9,9,1),mode='reflect');gray=x.mean(2)
 std=np.sqrt(np.maximum(ndi.uniform_filter(gray*gray,size=9)-ndi.uniform_filter(gray,size=9)**2,0))
 yy,xx=np.mgrid[:h,:w]
 return np.column_stack([x.reshape(-1,3),local.reshape(-1,3),std.ravel(),xx.ravel()/max(w-1,1),yy.ravel()/max(h-1,1),(2*x[:,:,1]-x[:,:,0]-x[:,:,2]).ravel()]).astype(np.float32)

def preview(rgb,mode='full'):
 p=rgb.resize((128,128),Image.Resampling.LANCZOS);x=np.asarray(p);mask=predictions(x)['brightness_saturation_exg'];a0=float(mask.mean())
 q=np.zeros(9,dtype=float);q[0]=a0
 if mode=='none':return a0,q
 q[6]=float((x.max(2)>=250).mean())
 if mode=='clip':return a0,q
 a=[]
 for f in [.8,1.2]:
  v=np.uint8(np.clip(x.astype(np.float32)*f,0,255));a.append(float(predictions(v)['brightness_saturation_exg'].mean()))
 q[8]=max(abs(v-a0) for v in a)
 if mode=='disagreement':return a0,q
 xf=x.astype(np.float32);r,g,b=xf[:,:,0],xf[:,:,1],xf[:,:,2]
 q[1:4]=xf.mean((0,1))/255;q[4]=float((2*g-r-b).std()/255)
 q[5]=float(ndi.laplace(xf.mean(2)/255).var())
 sat=(xf.max(2)-xf.min(2))/(xf.max(2)+1e-6);rest=(sat<.15)&((2*g-r-b)<5)&(r>140)&(b>140)
 q[7]=float(((xf.mean(2)>150)&rest).mean()-((xf.mean(2)>170)&rest).mean())
 return a0,q

def refine(rgb,forest):
 x=pixel_features(rgb);p=forest.predict_proba(x)[:,1];mask=(p>=.5).reshape(rgb.height,rgb.width)
 return float(mask.mean()),mask

def load_image(row,root):
 with Image.open(root/row.image) as im:return im.convert('RGB')

def assign(policy,q,errors,coverage=.75,refine_fraction=.25):
 n=len(q)
 if policy=='fast_only':return np.full(n,'T')
 if policy=='refine_all':return np.full(n,'R')
 accepted=min(n,int(np.ceil(coverage*n)));budget=min(accepted,int(np.floor(refine_fraction*n)))
 action=np.full(n,'D')
 if policy=='error_router':
  e0,e1=errors;cost_refine=e1+.001
  # Fixed slot capacities implement batch budgets without reference labels.
  types=np.array(['T']*(accepted-budget)+['R']*budget+['D']*(n-accepted))
  cost=np.empty((n,n))
  for j,t in enumerate(types):cost[:,j]=e0 if t=='T' else (np.minimum(e0,cost_refine) if t=='R' else 0.)
  ii,jj=linear_sum_assignment(cost)
  for i,j in zip(ii,jj):
   t=types[j];action[i]='T' if t=='R' and cost_refine[i]>=e0[i] else t
  return action
 if policy=='random_routing':order=np.random.default_rng(SEED).permutation(n)
 else:
  score=q[:,6] if policy=='clipping_rule' else q[:,8]
  order=np.argsort(score,kind='stable')[::-1]
 keep=order[n-accepted:];action[keep]='T';action[keep[:budget]]='R'
 return action

def evaluate_actions(action,a0,a1,y,groups,policy,coverage):
 keep=action!='D';est=np.where(action=='R',a1,a0);err=np.abs(est-y)*100
 row={'policy':policy,'target_coverage':coverage,'auto_coverage':float(keep.mean()),'refine_rate':float((action=='R').mean()),'review_rate':float((action=='D').mean()),'accepted':int(keep.sum()),'inputs':len(action),'area_mae_pp':float(err[keep].mean()) if keep.any() else None}
 unique=np.unique(groups);rng=np.random.default_rng(SEED);boots=[]
 for _ in range(2000):
  ids=np.concatenate([np.flatnonzero(groups==g) for g in rng.choice(unique,len(unique),replace=True)]);selected=ids[keep[ids]]
  if len(selected):boots.append(float(err[selected].mean()))
 if boots:row.update(mae_parent_bootstrap_lo=float(np.quantile(boots,.025)),mae_parent_bootstrap_hi=float(np.quantile(boots,.975)))
 return row

def inference(rows,root,policy,forest,error_models,coverage=.75):
 start=time.perf_counter();a0=[];q=[];images=[]
 mode={'fast_only':'none','refine_all':'none','random_routing':'none','clipping_rule':'clip','disagreement_only':'disagreement','error_router':'full'}[policy]
 for row in rows:
  rgb=load_image(row,root);images.append(rgb)
  if policy=='refine_all':a0.append(0.);q.append(np.zeros(9))
  else:
   a,z=preview(rgb,mode);a0.append(a);q.append(z)
 q=np.array(q);pred=None
 if policy=='error_router':pred=tuple(np.clip(m.predict(q),0,1) for m in error_models)
 action=assign(policy,q,pred,coverage);records=[]
 for i,(row,rgb) in enumerate(zip(rows,images)):
  value=a0[i]
  if action[i]=='R':value,_=refine(rgb,forest)
  records.append({'image':row.image,'action':action[i],'estimate':float(value) if action[i]!='D' else None})
 elapsed=time.perf_counter()-start
 return elapsed,records

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--manifest',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
 args.out.mkdir(parents=True,exist_ok=True);root=args.manifest.parent;df=pd.read_csv(args.manifest)
 if df.image_sha256.duplicated().any():raise ValueError('Duplicate source image')
 if df.groupby('group_id').split.nunique().max()!=1:raise ValueError('Parent crosses splits')
 rows={s:list(df[df.split==s].itertuples(index=False)) for s in ['train','dev','test']}
 if any(len(v)<10 for v in rows.values()):raise ValueError('Too few cases')
 rng=np.random.default_rng(SEED);xx=[];yy=[];start=time.perf_counter()
 for row in rows['train']:
  rgb=load_image(row,root);features=pixel_features(rgb)
  with Image.open(root/row.mask) as im:target=(np.asarray(im)>0).ravel().astype(np.uint8)
  ix=rng.choice(len(target),min(1024,len(target)),replace=False);xx.append(features[ix]);yy.append(target[ix])
 forest=RandomForestClassifier(n_estimators=32,max_depth=12,min_samples_leaf=10,max_features='sqrt',random_state=SEED,n_jobs=1)
 forest.fit(np.concatenate(xx),np.concatenate(yy));fit_s=time.perf_counter()-start
 print('RF trained',len(rows['train']),'images',round(fit_s,2),'s',flush=True)
 cache={}
 for split in ['dev','test']:
  q=[];a0=[];a1=[];y=[];ids=[];iou=[]
  for i,row in enumerate(rows[split]):
   rgb=load_image(row,root);a,z=preview(rgb);b,mask=refine(rgb,forest)
   with Image.open(root/row.mask) as im:true=np.asarray(im)>0
   a0.append(a);a1.append(b);q.append(z);y.append(float(true.mean()));ids.append(row.image)
   fast=np.asarray(Image.fromarray(np.uint8(predictions(np.asarray(rgb.resize((128,128),Image.Resampling.LANCZOS)))['brightness_saturation_exg'])*255).resize(rgb.size,Image.Resampling.NEAREST))>0
   iou.append([scores(fast,true)['iou'],scores(mask,true)['iou']])
   if (i+1)%20==0:print(split,i+1,'cases',flush=True)
  cache[split]={'q':np.array(q),'a0':np.array(a0),'a1':np.array(a1),'y':np.array(y),'images':ids,'iou':np.array(iou)}
 dev=cache['dev'];models=[]
 for a in ['a0','a1']:
  m=make_pipeline(StandardScaler(),Ridge(alpha=1.));m.fit(dev['q'],np.abs(dev[a]-dev['y']));models.append(m)
 test=cache['test'];pred=tuple(np.clip(m.predict(test['q']),0,1) for m in models);groups=np.array([r.group_id for r in rows['test']]);summaries=[];curves=[];predictions_out=[]
 for policy in POLICIES:
  action=assign(policy,test['q'],pred,.75);row=evaluate_actions(action,test['a0'],test['a1'],test['y'],groups,policy,1. if policy in ['fast_only','refine_all'] else .75)
  keep=action!='D';selected_iou=np.where(action=='R',test['iou'][:,1],test['iou'][:,0]);row['accepted_iou']=float(selected_iou[keep].mean())
  for i,im in enumerate(test['images']):predictions_out.append({'image':im,'group_id':groups[i],'policy':policy,'action':action[i],'a0':test['a0'][i],'a1':test['a1'][i],'reference':test['y'][i],'predicted_e0':pred[0][i],'predicted_e1':pred[1][i]})
  # One untimed warm-up then 3 repeated, complete, uncached inference passes.
  inference(rows['test'],root,policy,forest,models)
  times=[]
  for _ in range(3):
   elapsed,records=inference(rows['test'],root,policy,forest,models);times.append(1000*elapsed/len(records))
   expected=action.tolist()
   if [x['action'] for x in records]!=expected:raise ValueError('Timing routing differs from evaluated routing')
  row['ms_per_input']=float(np.median(times));row['timing_passes_ms_per_input']=times;summaries.append(row)
  print(policy,json.dumps(row),flush=True)
  if policy not in ['fast_only','refine_all']:
   for c in [.25,.5,.75,1.]:curves.append(evaluate_actions(assign(policy,test['q'],pred,c),test['a0'],test['a1'],test['y'],groups,policy,c))
 pd.DataFrame([{k:v for k,v in row.items() if k!='timing_passes_ms_per_input'} for row in summaries]).to_csv(args.out/'policy_summary.csv',index=False)
 pd.DataFrame(curves).to_csv(args.out/'risk_coverage.csv',index=False);pd.DataFrame(predictions_out).to_csv(args.out/'test_predictions.csv',index=False)
 for split,item in cache.items():
  d=pd.DataFrame(item['q'],columns=FEATURES);d['image']=item['images'];d['a0']=item['a0'];d['a1']=item['a1'];d['reference']=item['y'];d.to_csv(args.out/(split+'_measurements.csv'),index=False)
 joblib.dump({'segmenter':forest,'error_models':models,'features':FEATURES},args.out/'public_models.joblib')
 scope={'target':'public whole-boll polygon-union area, not exposed lint','splits':{s:{'images':len(v),'groups':len({x.group_id for x in v})} for s,v in rows.items()},'rf_fit_seconds':fit_s,'seed':SEED,'pixel_features':10,'sampled_pixels':sum(len(x) for x in yy),'preview_features':FEATURES,'timings':summaries,'hardware':platform.platform(),'processor':platform.processor(),'python':sys.version,'sklearn':sklearn.__version__,'manifest_sha256':hashlib.sha256(args.manifest.read_bytes()).hexdigest(),'bootstrap':'2000 resamples of test source-image-parent IDs; not physical plant/site guarantees','status':'exploratory fixed-protocol public experiment; no matched local lint validation, specialist outcomes or deployment','local_lint_validated':False,'specialist_study_run':False,'model_target':'supervised whole-boll area; no count/yield/harvest prediction'}
 (args.out/'scope.json').write_text(json.dumps(scope,indent=2)+'\n');print('COMPLETED',flush=True)
if __name__=='__main__':
 with threadpool_limits(limits=1):main()
