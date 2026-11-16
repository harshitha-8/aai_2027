from pathlib import Path
import sys,json
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import refine,predictions
import numpy as np,joblib
from PIL import Image
D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');O=ROOT/'manuscript/figures/assets';name='boll_069_022'
im=Image.open(D/'images'/f'{name}.jpg').convert('RGB');im.resize((224,224)).save(O/'public_input.png');prev=im.resize((128,128),Image.Resampling.LANCZOS);prev.save(O/'public_preview.png');m=predictions(np.array(prev))['brightness_saturation_exg'];Image.fromarray(np.uint8(m)*255).save(O/'public_fast_mask.png');a1,m1=refine(im,joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter']);Image.fromarray(np.uint8(m1)*255).resize((224,224),Image.Resampling.NEAREST).save(O/'public_rf_mask.png')
(O/'architecture_public_provenance.json').write_text(json.dumps({'image':f'images/{name}.jpg','split':'development','source':'Adke et al. Sensors 2022; Figshare 19665096.v1','license':'CC BY 4.0','fast_fraction':float(m.mean()),'RF_fraction':a1,'role':'Illustrative stages, not test-policy assignment'},indent=2)+'\n')
