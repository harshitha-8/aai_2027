from pathlib import Path
import sys,json,hashlib,os
sys.path.insert(0,'/Volumes/T9/aai_2027/experiments');os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import posthoc_boosted_refiner as b
import run_public_routing as f
import pandas as pd,numpy as np,joblib
from PIL import Image
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path('/Volumes/T9/aai_2027');D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1')
m=pd.read_csv(D/'manifest.csv');rows=m[m.split=='dev'].sort_values('image_sha256');rows=rows.iloc[[0,len(rows)//2,len(rows)-1]]
hgb=joblib.load(R/'results/posthoc_boosted_refiner_2026_11_18/fold_0/models.joblib')['segmenter'];rf=joblib.load(R/'results/posthoc_nested_grouped_cv_2026_11_18/fold_0/models.joblib')['segmenter']
fig,axes=plt.subplots(3,4,figsize=(8,6),dpi=150);records=[]
for i,row in enumerate(rows.itertuples()):
 im=Image.open(D/row.image).convert('RGB');true=np.asarray(Image.open(D/row.mask))>0
 a,rm=f.refine(im,rf);c,hm=b.refine(im,hgb)
 for j,x in enumerate([np.asarray(im),true,rm,hm]):
  ax=axes[i,j];ax.imshow(x,cmap='gray',vmin=0,vmax=1 if j else 255);ax.set_xticks([]);ax.set_yticks([])
  if i==0:ax.set_title(['RGB','Reference','RF','HGB'][j])
 axes[i,0].set_ylabel(Path(row.image).stem,fontsize=8)
 records.append({'image':row.image,'split':'development','sha256':row.image_sha256,'RF_area':a,'HGB_area':c,'reference_area':float(true.mean()),'RF_IoU':f.scores(rm,true)['iou'],'HGB_IoU':f.scores(hm,true)['iou']})
fig.tight_layout();o=R/'research/expanded_evaluation_paper_2026_11_18';fig.savefig(o/'boosted_mask_sanity.png',dpi=180)
(o/'boosted_mask_sanity.json').write_text(json.dumps({'selection':'Sort fold0 development images by source SHA256; select indices0, floor(n/2), n-1. No outcome-based selection.','examples':records},indent=2)+'\n')
print(json.dumps(records,indent=2))
