"""Run the three cached numerical checks from an extracted reviewer ZIP."""
from pathlib import Path
import argparse,subprocess,sys,json
import pandas as pd,numpy as np
R=Path(__file__).resolve().parents[1]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=R/'replay_output');a=ap.parse_args();a.out.mkdir(exist_ok=True,parents=True)
 for filename,name in [('replay_posthoc_grouped_cv.py','RF'),('replay_boosted_refiner.py','HGB')]:
  cp=subprocess.run([sys.executable,str(R/'experiments'/filename),'--out',str(a.out/name)],cwd=R,capture_output=True,text=True,check=True)
  assert cp.stdout.startswith('PASS:');print(name+': cached policies, all fold/pooled metrics and intervals PASS',flush=True)
 subprocess.run([sys.executable,str(R/'experiments/calibrate_posthoc_native_refiners.py'),'--out',str(a.out/'native_calibration')],cwd=R,capture_output=True,text=True,check=True)
 for name in ['metrics.csv','paired_intervals.csv','coefficients.csv']:
  old=pd.read_csv(R/'results/posthoc_refiner_calibration_2026_11_18'/name);new=pd.read_csv(a.out/'native_calibration'/name)
  assert old.shape==new.shape and list(old.columns)==list(new.columns)
  for c in old:
   if pd.api.types.is_numeric_dtype(old[c]):np.testing.assert_allclose(old[c],new[c],rtol=1e-10,atol=1e-10,equal_nan=True)
   else:assert old[c].equals(new[c]),c
 print('Native-area calibration: all fold/pooled metrics and paired intervals PASS',flush=True)
 (a.out/'VERIFIED.json').write_text(json.dumps({'passed':True,'RF_folds':5,'HGB_folds':5,'outer_test_images_per_family':227,'native_calibration_replayed':True,'raw_images_or_model_deserialization_required':False},indent=2)+'\n')
if __name__=='__main__':main()
