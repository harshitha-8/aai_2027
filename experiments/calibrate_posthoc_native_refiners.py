"""Additional post-hoc scalar native-area calibration; never re-route or change masks."""
from pathlib import Path
import json,argparse
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from posthoc_nested_grouped_cv import bootstrap_weights
R=Path(__file__).resolve().parents[1];O=R/'results/posthoc_refiner_calibration_2026_11_18'

def main():
 global O
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=O);O=ap.parse_args().out
 O.mkdir(exist_ok=True)
 results=[];predictions=[];paired=[];coeff=[]
 for family,directory in [('RF','posthoc_nested_grouped_cv_2026_11_18'),('HGB','posthoc_boosted_refiner_2026_11_18')]:
  b=R/'results'/directory
  assert (b/'COMPLETED.json').exists(),'Never analyze incomplete refiner runs'
  t=pd.read_csv(b/'out_of_fold_measurements.csv');records=pd.read_csv(b/'policy_predictions.csv')
  cal=np.zeros(len(t))
  for f in range(5):
   d=pd.read_csv(b/f'fold_{f}/dev_measurements.csv');model=LinearRegression().fit(d[['a1']].to_numpy(),d.reference.to_numpy())
   k=t.outer_fold.to_numpy()==f;cal[k]=np.clip(model.predict(t.loc[k,['a1']].to_numpy()),0,1)
   coeff.append(dict(family=family,fold=f,intercept=float(model.intercept_),slope=float(model.coef_[0])))
  t['calibrated_native_area']=cal
  predictions.append(t.assign(family=family))
  for scope,k in [('pooled',np.ones(len(t),bool))]+[(f'fold_{f}',t.outer_fold.to_numpy()==f) for f in range(5)]:
   frame=t[k];weights=bootstrap_weights(frame.group_id.to_numpy());y=frame.reference.to_numpy()
   for coverage in ['75','100']:
    r=records[records.policy=='error_router_'+coverage].set_index('image').loc[frame.image]
    keep=r.action.to_numpy()!='D';native=frame.calibrated_native_area.to_numpy();router=r.estimate.to_numpy()
    err=np.abs(native-y)*100;routererr=np.abs(router-y)*100
    denominator=weights@keep.astype(float);num=weights@(err*keep);difference=weights@((err-routererr)*keep)
    boots=np.divide(num,denominator,out=np.full(len(weights),np.nan),where=denominator>0)
    delta=np.divide(difference,denominator,out=np.full(len(weights),np.nan),where=denominator>0)
    lo,hi=np.nanquantile(boots,[.025,.975]);dl,dh=np.nanquantile(delta,[.025,.975])
    results.append(dict(family=family,scope=scope,coverage=coverage,accepted=int(keep.sum()),area_mae_pp=float(err[keep].mean()),bootstrap_lo_pp=float(lo),bootstrap_hi_pp=float(hi)))
    paired.append(dict(family=family,scope=scope,coverage=coverage,calibrated_native_minus_router_pp=float((err-routererr)[keep].mean()),paired_lo_pp=float(dl),paired_hi_pp=float(dh)))
 pd.DataFrame(results).to_csv(O/'metrics.csv',index=False);pd.DataFrame(paired).to_csv(O/'paired_intervals.csv',index=False)
 pd.concat(predictions,ignore_index=True).to_csv(O/'predictions.csv',index=False);pd.DataFrame(coeff).to_csv(O/'coefficients.csv',index=False)
 (O/'scope.json').write_text(json.dumps({'status':'Additional post-hoc control, defined after boosted fold0 area bias was inspected','protocol':'research/posthoc_boosted_refiner_2026_11_18/calibration_addendum_protocol.json','training':'Inner-development scalar area OLS only, no mask or routing changes','point_intervals':'2000 common-parent fixed-prediction percentile bootstrap, seed20261116','no_mask_iou_change':True},indent=2)+'\n')
 print(pd.DataFrame(results).query('scope=="pooled"').to_string(index=False))
if __name__=='__main__':main()
