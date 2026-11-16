"""Own UAV crop illustrations, with actual frozen-model outputs and source provenance."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import refine,predictions
import numpy as np,joblib,pandas as pd
from PIL import Image
D=Path('/Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot');O=ROOT/'manuscript/figures/assets';m=pd.read_csv(D/'annotation_manifest_TO_LABEL.csv');forest=joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter'];records=[]
for idx,name in [(8,'uav_pre'),(0,'uav_post')]:
 r=m.iloc[idx];p=D/r.image;im=Image.open(p).convert('RGB');assert im.size==(512,512)
 im.resize((224,224),Image.Resampling.LANCZOS).save(O/f'{name}_input.png');prev=im.resize((128,128),Image.Resampling.LANCZOS);prev.save(O/f'{name}_preview.png');mask=predictions(np.array(prev))['brightness_saturation_exg'];Image.fromarray(np.uint8(mask)*255).save(O/f'{name}_fast_mask.png');a1,m1=refine(im,forest);Image.fromarray(np.uint8(m1)*255).resize((224,224),Image.Resampling.NEAREST).save(O/f'{name}_rf_mask.png')
 records.append({'name':name,'source_relative_path':r.source_relative_path,'parent_sha256':r.source_sha256,'crop_xyxy':r.crop_xyxy,'tile_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'fast_fraction':float(mask.mean()),'RF_fraction':a1})
(O/'architecture_uav_provenance.json').write_text(json.dumps({'examples':records,'unpaired':True,'independent_masks':False,'role':'Own UAV illustrations and unvalidated public-model transfer outputs; not local error evaluation','model_sha256':hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest(),'artwork':'Original five-stage composition using MIT-licensed PlotNeuralNet Box for diagnostic feature planes'},indent=2)+'\n')
