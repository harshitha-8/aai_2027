"""Review-triggered figures from frozen public measurements and real development images."""
from pathlib import Path
import sys,json,hashlib
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import load_image,refine,predictions
import joblib,numpy as np,pandas as pd
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=ROOT/'manuscript/figures';DATA=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1')
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'pdf.fonttype':42,'svg.fonttype':'none','axes.linewidth':.7})
def save(fig,name):
 for ext in ['pdf','png','svg']:
  fig.savefig(OUT/f'{name}.{ext}',dpi=220,facecolor='white',bbox_inches=None)
  if ext=='svg':
   p=OUT/f'{name}.{ext}';p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
 plt.close(fig)
# Active test-only figure; old development ECDF has been retired.
import runpy
runpy.run_path(str(ROOT/'scripts/make_dense_test_figure.py'),run_name='__main__')
# Every shown mask is a real model output; GT is released manual polygon union.
manifest=pd.read_csv(ROOT/'results/public_routing_v1/manifest.csv').set_index('image');dev=pd.read_csv(ROOT/'results/public_routing_v1/dev_measurements.csv').set_index('image');info=json.loads((ROOT/'results/reviewer_revision/analysis.json').read_text());forest=joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter']
fig,axes=plt.subplots(2,6,figsize=(7,2.7));provenance=[]
for c,case in enumerate(info['failure_examples']):
 name=case['image'];row=manifest.loc[name];assert row.split=='dev';im=Image.open(DATA/name).convert('RGB');gt=np.array(Image.open(DATA/row['mask']))>0;small=im.resize((128,128),Image.Resampling.LANCZOS);m0=predictions(np.array(small))['brightness_saturation_exg'];m0native=np.asarray(Image.fromarray(np.uint8(m0)*255).resize(im.size,Image.Resampling.NEAREST))>0;a1,m1=refine(im,forest);a0=float(m0.mean());y=float(gt.mean());record=dev.loc[name]
 assert abs(a0-record.a0)<1e-12 and abs(a1-record.a1)<1e-12
 # Avoid assigning background semantics from intensity alone.
 title=['Low disagreement','Refinement harm','High clipping'][c]
 for ax,img,label in [(axes[0,2*c],im,'RGB'),(axes[0,2*c+1],gt,'Reference'),(axes[1,2*c],m0native,f'Fast: {abs(a0-y)*100:.2f} pp'),(axes[1,2*c+1],m1,f'RF: {abs(a1-y)*100:.2f} pp')]:
  ax.imshow(img,cmap='gray',vmin=0,vmax=1 if isinstance(img,np.ndarray) else None,interpolation='nearest');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,fontsize=6.5,labelpad=2)
  for s in ax.spines.values():s.set_visible(False)
 axes[0,2*c].set_title(title,fontsize=7.4,loc='left',pad=4)
 provenance.append({'image':name,'split':'dev','group_id':row.group_id,'sha256':row.image_sha256,'selection':case['kind'],'e0_pp':abs(a0-y)*100,'e1_pp':abs(a1-y)*100,'intensity_disagreement':float(record.intensity_disagreement),'clipped_fraction':float(record.clipped_fraction),'annotation':'Released whole-boll polygon union, not lint','license':'CC BY 4.0; Adke et al. 2022; Figshare 19665096.v1'})
fig.subplots_adjust(left=.005,right=.995,bottom=.08,top=.91,wspace=.06,hspace=.36);save(fig,'public_failure_cases')
(ROOT/'results/reviewer_revision/failure_figure_provenance.json').write_text(json.dumps(provenance,indent=2)+'\n')
print('Saved development-benefit/test-risk figure and real development failure plate.')
