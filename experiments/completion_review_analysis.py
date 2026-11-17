"""Post-hoc completion checks; matched-selector prior curves and costs."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import json,time,joblib
import pandas as pd,numpy as np
from PIL import Image
from run_public_routing import assign,load_image,preview
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/completion_review';O.mkdir(exist_ok=True);t=pd.read_csv(B/'test_measurements.csv');d=pd.read_csv(B/'dev_measurements.csv');m=joblib.load(B/'public_models.joblib');f=m['features'];q=t[f].to_numpy();pred=tuple(np.clip(x.predict(q),0,1) for x in m['error_models']);coef=json.loads((R/'results/area_calibration_review/provenance.json').read_text())['calibrator'];est={'median_prior':np.full(40,d.reference.median()),'calibrated_fast':np.clip(coef['intercept']+coef['slope']*t.a0,0,1)};old=pd.read_csv(R/'results/dense_test_routing/dense_curves.csv');old=old[~old.policy.isin(est)];rows=[]
for n in range(1,41):
 action=assign('error_router',q,pred,n/40);keep=action!='D';assert keep.sum()==n
 for key,p in est.items():rows.append({'policy':key,'accepted':n,'coverage':n/40,'mae_pp':100*abs(np.asarray(p)[keep]-t.reference.to_numpy()[keep]).mean(),'refinements':0,'lo':np.nan,'hi':np.nan})
pd.concat([old,pd.DataFrame(rows)],ignore_index=True).to_csv(R/'results/dense_test_routing/dense_curves.csv',index=False)
manifest=pd.read_csv(B/'manifest.csv');lookup={x.image:x for x in manifest.itertuples(index=False)};ordered=[lookup[x] for x in t.image];D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');records=[]
def run(key):
 start=time.perf_counter();aa=[];qq=[]
 for row in ordered:
  im=load_image(row,D);a,z=preview(im,'full');aa.append(a);qq.append(z)
 qq=np.array(qq);ee=tuple(np.clip(x.predict(qq),0,1) for x in m['error_models']);a=assign('error_router',qq,ee,.75);v=np.full(40,d.reference.median()) if key=='median_prior' else np.clip(coef['intercept']+coef['slope']*np.array(aa),0,1)
 output=[{'image':r.image,'estimate':float(v[i]) if a[i]!='D' else None} for i,r in enumerate(ordered)]
 assert np.array_equal(a,assign('error_router',q,pred,.75));return 1000*(time.perf_counter()-start)/40
rng=np.random.default_rng(20261117)
for k in est:run(k)
for block in range(5):
 for k in rng.permutation(list(est)):records.append({'policy':k,'block':block,'ms_input':run(k)})
x=pd.DataFrame(records);x.to_csv(O/'prior_timing_passes.csv',index=False);s=[]
for key in est:
 v=x[x.policy==key].ms_input;s.append({'policy':key,'median_ms':v.median(),'q25_ms':v.quantile(.25),'q75_ms':v.quantile(.75)})
s=pd.DataFrame(s);s.to_csv(O/'prior_timing_summary.csv',index=False);points=pd.read_csv(R/'results/dense_test_routing/compute_operating_points.csv');points=points[~points.policy.isin(est)]
for key in est:
 v=s[s.policy==key].iloc[0];row=next(r for r in rows if r['policy']==key and r['accepted']==30);points=pd.concat([points,pd.DataFrame([{'policy':key,'auto_coverage':.75,'refine_rate':0,'area_mae_pp':row['mae_pp'],'ms_per_input':v.median_ms}])],ignore_index=True)
points.to_csv(R/'results/dense_test_routing/compute_operating_points.csv',index=False)
p=pd.read_csv(B/'test_predictions.csv');p=p[p.policy=='error_router'].copy();p['e0_pp']=100*abs(p.a0-p.reference);p['e1_pp']=100*abs(p.a1-p.reference);p['gain_pp']=p.e0_pp-p.e1_pp
accepted=p[p.action=='T'].sort_values(['e0_pp','image']);a=accepted.iloc[len(accepted)//2];ref=p[p.action=='R'];ranked=ref.sort_values(['gain_pp','image'],ascending=[False,True]);helped=ranked[ranked.image.map(lambda n:(np.array(Image.open(D/n).convert('RGB')).max(2)<5).mean()<.05)].iloc[0];harmed=ref.sort_values(['gain_pp','image']).iloc[0];assert helped.gain_pp>0 and harmed.gain_pp<0
cases=[dict(role=role,**r.to_dict()) for role,r in [('Accept',a),('RF helps',helped),('RF harms',harmed)]];(O/'qualitative_cases.json').write_text(json.dumps({'cases':cases,'selection':'post-hoc: median-ranked fast error among A; greatest measured RF benefit among R with under 5% near-black pixels; greatest harm among R; reference labels used for selection; RF output on A is offline counterfactual'},indent=2)+'\n');print(s.to_string(index=False));print([(c['role'],c['image'],c['e0_pp'],c['e1_pp']) for c in cases])
