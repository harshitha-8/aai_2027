"""Post-hoc missing-baseline audit: development-only OLS calibration, frozen original routes."""
from pathlib import Path
import json,hashlib,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from run_public_routing import assign
import numpy as np,pandas as pd
from sklearn.linear_model import LinearRegression
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/area_calibration_review';O.mkdir(exist_ok=True)
d=pd.read_csv(B/'dev_measurements.csv');t=pd.read_csv(B/'test_measurements.csv');r=pd.read_csv(B/'test_predictions.csv');r=r[r.policy=='error_router'].set_index('image').loc[t.image];keep=r.action.to_numpy()!='D'
m=LinearRegression().fit(d[['a0']],d.reference);c=np.clip(m.predict(t[['a0']]),0,1)
q=t[['area0','mean_R','mean_G','mean_B','std_ExG','laplacian_variance','clipped_fraction','threshold_range','intensity_disagreement']].to_numpy();full=assign('error_router',q,(r.predicted_e0.to_numpy(),r.predicted_e1.to_numpy()),1.)
pred={'development_mean':np.full(len(t),d.reference.mean()),'development_median':np.full(len(t),d.reference.median()),'calibrated_fast_OLS':c,'raw_fast':t.a0.to_numpy(),'RF_all':t.a1.to_numpy(),'error_router':np.where(full=='R',t.a1,t.a0)}
rows=[]
for name,p in pred.items():rows.append({'estimator':name,'full_MAE_pp':100*np.abs(p-t.reference.to_numpy()).mean(),'fixed_router_75_MAE_pp':100*np.abs((np.where(r.action.to_numpy()=='R',t.a1,t.a0) if name=='error_router' else p)[keep]-t.reference.to_numpy()[keep]).mean(),'signed_bias_pp':100*np.mean(p-t.reference.to_numpy())})
pd.DataFrame(rows).to_csv(O/'area_baselines.csv',index=False)
q=pd.DataFrame({'image':t.image,'reference':t.reference,'router_accepted':keep,**pred});q.to_csv(O/'predictions.csv',index=False)
old=pd.read_csv(R/'results/comparative_review/development_feature_ablation.csv');x=old[(old.target=='a0')&(old.variant=='fold_mean')].oof_error_prediction_mae_pp.iloc[0];y=100*abs(t.a0-t.reference).mean()
info={'post_hoc':True,'selection':'OLS y ~ a0 with intercept; fit only original 56 development images; predictions clipped to [0,1]; no test tuning','calibrator':{'slope':float(m.coef_[0]),'intercept':float(m.intercept_)},'reference_area_pct':{'development_mean':100*d.reference.mean(),'development_median':100*d.reference.median(),'test_mean':100*t.reference.mean(),'test_median':100*t.reference.median()},'coincidence_audit':{'development_OOF_fast_error_training_fold_mean_MAE_pp':float(x),'test_raw_fast_measurement_MAE_pp':float(y),'equal_before_rounding':bool(abs(x-y)<1e-12)},'matched_coverage':'same 30 images selected by the frozen original router; no independent acceptance policy learned for calibration; not standalone calibrated routing','models_unchanged_sha256':hashlib.sha256((B/'public_models.joblib').read_bytes()).hexdigest()}
(O/'provenance.json').write_text(json.dumps(info,indent=2)+'\n');print(json.dumps(info,indent=2));print(pd.DataFrame(rows).to_string(index=False))
