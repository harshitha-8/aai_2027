"""Post-hoc RF-only per-image cost, same segmenter and 40 test inputs; three shuffled passes."""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS']:os.environ[k]='1'
from pathlib import Path
import time,joblib
import numpy as np,pandas as pd
from run_public_routing import refine
from PIL import Image
R=Path(__file__).resolve().parents[1];B=R/'results/public_routing_v1';O=R/'results/area_calibration_review';t=pd.read_csv(B/'test_measurements.csv');m=joblib.load(B/'public_models.joblib');D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');ims=[Image.open(D/x).convert('RGB') for x in t.image];rng=np.random.default_rng(20261117);records=[]
refine(ims[0],m['segmenter'])
for block in range(3):
 for i in rng.permutation(40):
  start=time.perf_counter();refine(ims[i],m['segmenter']);records.append({'pass':block,'image':t.image.iloc[i],'RF_only_ms':1000*(time.perf_counter()-start)})
f=pd.DataFrame(records);f.to_csv(O/'RF_per_image_timing.csv',index=False);cost=f.groupby('image').RF_only_ms.median();actions=pd.read_csv(B/'test_predictions.csv');out=[]
for policy in ['random_routing','clipping_rule','disagreement_only','error_router']:
 s=actions[actions.policy==policy];chosen=s[s.action=='R'].image;out.append({'policy':policy,'selected_RF_calls':len(chosen),'RF_only_charge_ms_per_all_input':cost.loc[chosen].sum()/40})
pd.DataFrame(out).to_csv(O/'selected_RF_costs.csv',index=False);print(pd.DataFrame(out).to_string(index=False))
