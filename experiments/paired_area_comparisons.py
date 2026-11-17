"""Paired source-parent bootstrap for frozen post-hoc area baselines."""
from pathlib import Path
import pandas as pd,numpy as np,json
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/area_calibration_review';p=pd.read_csv(O/'predictions.csv');manifest=pd.read_csv(B/'manifest.csv').set_index('image');g=p.image.map(manifest.group_id).to_numpy();u=np.unique(g);rng=np.random.default_rng(20261117);w=rng.multinomial(len(u),np.full(len(u),1/len(u)),size=2000)[:,np.searchsorted(u,g)];keep=p.router_accepted.to_numpy();old=pd.read_csv(B/'test_predictions.csv');route=old[old.policy=='error_router'].set_index('image').loc[p.image];router75=np.where(route.action=='R',route.a1,route.a0);results={}
for name,a,b,k in [('development_mean_minus_full_router',p.development_mean,p.error_router,np.ones(40,dtype=bool)),('calibrated_minus_full_router',p.calibrated_fast_OLS,p.error_router,np.ones(40,dtype=bool)),('development_median_minus_router_same_30',p.development_median,router75,keep)]:
 d=100*(abs(np.asarray(a)-p.reference)-abs(np.asarray(b)-p.reference)).to_numpy();den=w[:,k].sum(1);v=den>0;boot=(w[:,k]@d[k])[v]/den[v];results[name]={'difference_pp':float(d[k].mean()),'paired_parent_bootstrap95_pp':np.quantile(boot,[.025,.975]).tolist()}
(O/'paired_area_comparisons.json').write_text(json.dumps(results,indent=2)+'\n')
