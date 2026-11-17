"""Package public cached numerical evidence and code, without private UAV data."""
from pathlib import Path
import zipfile,json,hashlib
R=Path(__file__).resolve().parents[1];out=R/'releases/AgriAI2027_Reviewer_Reproduction.zip'
entry='''from pathlib import Path
import numpy as np,pandas as pd
from sklearn.linear_model import LinearRegression
R=Path(__file__).resolve().parent;B=R/'results/public_routing_v1'
d=pd.read_csv(B/'dev_measurements.csv');t=pd.read_csv(B/'test_measurements.csv');p=pd.read_csv(B/'test_predictions.csv');r=p[p.policy=='error_router'].set_index('image').loc[t.image];keep=r.action.to_numpy()!='D';y=t.reference.to_numpy();m=LinearRegression().fit(d[['a0']],d.reference);cal=np.clip(m.predict(t[['a0']]),0,1)
route=np.where(r.action=='R',t.a1,t.a0);prior=np.full(40,d.reference.median());print('Routing 75% MAE (pp):',100*np.abs(route[keep]-y[keep]).mean());print('Median prior same cases (pp):',100*np.abs(prior[keep]-y[keep]).mean());print('Calibrated Fast full MAE (pp):',100*np.abs(cal-y).mean());print('Accepted/deferred mean reference (%):',100*y[keep].mean(),100*y[~keep].mean());print('Area calibration intercept/slope:',m.intercept_,m.coef_[0]);assert abs(100*np.abs(route[keep]-y[keep]).mean()-3.741914440104167)<1e-9
fold=pd.read_csv(R/'results/comparative_review/development_oof_predictions.csv');v=fold[(fold.target=='a0')&(fold.variant=='fold_mean')];print('OOF fold-mean fast-error MAE:',100*np.abs(v.true_error-v.predicted_error).mean());print('Development mean foreground (%):',100*d.reference.mean());print('Test constant-error-prediction MAE (pp):',100*np.abs(np.abs(t.a0-t.reference)-np.abs(d.a0-d.reference).mean()).mean())
'''
readme='''# Reviewer reproduction bundle

This archive contains the scripts, frozen public-data model/prediction records, source-image split manifest and numerical analyses used in the manuscript. It contains no private UAV photographs, GPS tables, credentials or Git history. Public data attribution: Adke et al. (2022), Sensors 22(10):3688, https://doi.org/10.3390/s22103688; images/annotations released at https://doi.org/10.6084/m9.figshare.19665096.v1 under CC BY 4.0. This cached subset permits numeric checks without downloading the images.

Unzip into a new folder. Install numpy, pandas and scikit-learn, then run `python reproduce_cached.py`. It prints central MAEs, the calibration coefficients, deferral composition and the rounding coincidences. Environment versions are recorded in requirements_recorded.txt; a separate environment is recommended. The bundled models were fitted with scikit-learn 1.9.1. Only load joblib files from a source you trust.

For paired uncertainty, run `python experiments/paired_area_comparisons.py`. The area calibration script and source records are included. Dense curves and prior curves retain all accepted counts. Plotting uses matplotlib, svglib and reportlab with Helvetica. Image-based figures and repeated inference timing require the public release to be extracted at the paths configured in the scripts; cached quantities do not reproduce decoding/runtime. No private local audit data are needed for the public numerical checks; the local audit itself cannot be independently reproduced from this public-only archive.

Author action: attach this archive as reviewer supplementary material if the submission system permits it, or arrange another reviewer-accessible delivery. The GitHub repository remains private; the archive has not been uploaded to a conference by the assistant. Do not claim reviewers can access it until it is actually shared. No repository visibility was changed. The manuscript is AI-assisted.
'''
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('reproduce_cached.py',entry);z.writestr('README_REVIEWER.md',readme);z.writestr('requirements_recorded.txt','numpy==2.3.5\npandas==2.2.3\nscikit-learn==1.9.1\nscipy==1.18.1\nPillow==13.0.0\njoblib==1.6.0\n')
 for directory in ['results/public_routing_v1','results/reviewer_revision','results/comparative_review','results/area_calibration_review','results/completion_review','results/dense_test_routing','results/final_figure_review','results/interval_review']:
  for p in (R/directory).iterdir():
   if directory=='results/reviewer_revision' and p.name not in ['analysis.json','development_refinement_gain.csv','fast_error_only_policy.csv','fast_error_only_predictions.csv','constant_refiner_joint_policy.csv','constant_refiner_joint_predictions.csv','diagnostic_costs.csv']:continue
   if p.is_file() and not p.name.startswith('._') and p.suffix in ['.csv','.json','.joblib']:z.write(p,p.relative_to(R).as_posix())
 for name in ['run_public_routing.py','dense_test_routing.py','evaluate_masks.py','reviewer_requested_analysis.py','area_calibration_review.py','paired_area_comparisons.py','completion_review_analysis.py','repeated_timing_review.py','timing_selection_costs.py']:
  z.write(R/'experiments'/name,'experiments/'+name)
with zipfile.ZipFile(out,'a',zipfile.ZIP_DEFLATED) as z:
 for name in ['make_dense_test_figure.py','make_completion_figures.py']:z.write(R/'scripts'/name,'scripts/'+name)
manifest={'bundle_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,'private_UAV_images_included':False,'code_repository_visibility_changed':False}
(R/'output/qa/reviewer_bundle.json').write_text(json.dumps(manifest,indent=2)+'\n');print(out,manifest['bytes'])
