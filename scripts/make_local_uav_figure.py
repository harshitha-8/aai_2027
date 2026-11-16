"""Illustrative predictions on two real, unpaired local UAV crops. No reference masks/errors."""
from pathlib import Path
import os
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/agriai-mpl')
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import preview,refine,predictions
import joblib,numpy as np,pandas as pd
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
OUT=ROOT/'manuscript/figures';DATA=Path('/Volumes/T9/ICML');SOURCE=Path('/Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot');manifest=pd.read_csv(SOURCE/'annotation_manifest_TO_LABEL.csv')
forest=joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,axes=plt.subplots(2,4,figsize=(7,2.35));records=[]
for row_id,(idx,stage) in enumerate([(8,'Pre-labelled'),(0,'Post-labelled')]):
 row=manifest.iloc[idx];tile=SOURCE/row.image
 assert tile.exists(),tile
 assert ('pre' in row.source_relative_path.lower())==(stage=='Pre-labelled')
 im=Image.open(tile).convert('RGB');assert im.size==(512,512)
 a0,q=preview(im);small=im.resize((128,128),Image.Resampling.LANCZOS);m0=predictions(np.array(small))['brightness_saturation_exg'];m0=np.array(Image.fromarray(np.uint8(m0)*255).resize(im.size,Image.Resampling.NEAREST))>0;a1,m1=refine(im,forest)
 diff=np.zeros((512,512,3),dtype=np.uint8);diff[m0&m1]=[225,225,225];diff[m0&~m1]=[0,151,172];diff[m1&~m0]=[199,110,44]
 for col,(img,label) in enumerate([(im,stage+' RGB tile'),(m0,f'Fast candidate: {100*a0:.2f}%'),(m1,f'RF transfer: {100*a1:.2f}%'),(diff,'Prediction disagreement')]):
  ax=axes[row_id,col];ax.imshow(img,cmap='gray',interpolation='nearest');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,fontsize=7,labelpad=2)
  for spine in ax.spines.values():spine.set_visible(False)
 records.append({'stage_label':stage,'source_relative_path':row.source_relative_path,'parent_sha256':row.source_sha256,'crop_xyxy':row.crop_xyxy,'tile_sha256':hashlib.sha256(tile.read_bytes()).hexdigest(),'image_pixels':[512,512],'fast_fraction':a0,'public_RF_fraction':a1,'intensity_disagreement':float(q[8]),'mask_pixel_disagreement_fraction':float(np.mean(m0!=m1)),'independent_reference':False,'role':'Unpaired illustrative transfer case. Predicted fractions, not measurement errors or treatment effects.'})
fig.legend(handles=[Patch(facecolor='#E1E1E1',label='Both masks'),Patch(facecolor='#0097AC',label='Fast only'),Patch(facecolor='#C76E2C',label='RF only')],loc='upper center',bbox_to_anchor=(.5,.99),ncol=3,frameon=False,fontsize=7)
fig.subplots_adjust(left=.01,right=.99,bottom=.08,top=.89,wspace=.10,hspace=.34)
for ext in ['pdf','png','svg']:
 p=OUT/f'local_uav_predictions.{ext}';fig.savefig(p,dpi=250,facecolor='white',bbox_inches=None)
 if ext=='svg':p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
plt.close(fig)
record={'model_sha256':hashlib.sha256((ROOT/'results/public_routing_v1/public_models.joblib').read_bytes()).hexdigest(),'no_model_refit':True,'selection':'Previously used illustrative crop indices 8 and 0, selected before running this transfer visualization. Not matched physical plots.','RF_training_target':'Public proximal whole-boll polygons, not local UAV exposed lint','difference_map':'Pixelwise set differences between predictions, not a ground-truth error map','examples':records}
(ROOT/'results/reviewer_revision/local_uav_figure_provenance.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
