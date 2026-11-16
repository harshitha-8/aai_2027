"""Own-data diagnostic cases; predicted areas only, never reference errors or refinement harm."""
from pathlib import Path
import os,sys,json,hashlib
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/agriai-mpl')
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'experiments'))
from run_public_routing import preview,refine,predictions
import numpy as np,pandas as pd,joblib
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
S=Path('/Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot');O=ROOT/'manuscript/figures';record=json.loads((ROOT/'results/reviewer_revision/local_uav_case_selection.json').read_text());forest=joblib.load(ROOT/'results/public_routing_v1/public_models.joblib')['segmenter'];records=record['examples'];loaded=[]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none'})
legend=[Patch(facecolor='#E1E1E1',label='Both masks'),Patch(facecolor='#0097AC',label='Fast only'),Patch(facecolor='#C76E2C',label='RF only')]
def save(fig,name):
 for ext in ['pdf','png','svg']:
  p=O/f'{name}.{ext}';fig.savefig(p,dpi=210,facecolor='white')
  if ext=='svg':p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
 plt.close(fig)
def draw(ax,img,label,fs=6.3):
 ax.imshow(img,cmap='gray',interpolation='nearest');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,fontsize=fs,labelpad=2)
 for sp in ax.spines.values():sp.set_visible(False)
for r in records:
 p=S/r['image'];assert hashlib.sha256(p.read_bytes()).hexdigest()==r['tile_sha256'];im=Image.open(p).convert('RGB');a0,q=preview(im);a1,m1=refine(im,forest);assert abs(a0-r['fast_fraction'])<1e-12 and abs(a1-r['RF_fraction'])<1e-12
 small=im.resize((128,128),Image.Resampling.LANCZOS);m0=predictions(np.asarray(small))['brightness_saturation_exg'];m0=np.asarray(Image.fromarray(np.uint8(m0)*255).resize(im.size,Image.Resampling.NEAREST))>0
 delta=np.zeros((512,512,3),np.uint8);delta[m0&m1]=[225,225,225];delta[m0&~m1]=[0,151,172];delta[m1&~m0]=[199,110,44]
 loaded.append((r,im,m0,m1,delta))
# Compact version for the six-page manuscript: three diagnostic cases per supplied stage.
fig,axes=plt.subplots(2,6,figsize=(7,2.35))
for j,(r,im,m0,m1,delta) in enumerate(loaded):
 row,col=j//3,2*(j%3)
 metric=(f'I={r["intensity_disagreement_pp"]:.2f} pp' if j%3==0 else f'Drop={r["RF_area_reduction_pp"]:.2f} pp' if j%3==1 else f'Clip={r["clipped_pixels_pct"]:.2f}%')
 draw(axes[row,col],im,metric)
 draw(axes[row,col+1],delta,f'F {100*r["fast_fraction"]:.2f}% | RF {100*r["RF_fraction"]:.2f}%')
 if row==0:axes[row,col].set_title(['Lowest disagreement','Largest mask reduction','Highest clipping'][j%3],fontsize=7,loc='left',pad=5)
fig.text(.012,.68,'Pre-defoliation',rotation=90,ha='center',va='center',fontsize=7)
fig.text(.012,.25,'Post-defoliation',rotation=90,ha='center',va='center',fontsize=7)
fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.56,1.005),ncol=3,frameon=False,fontsize=6.4)
fig.subplots_adjust(left=.055,right=.995,bottom=.10,top=.80,wspace=.15,hspace=.43);save(fig,'local_uav_predictions')
# Larger gallery inspired by the requested RGB/diagnostic/Fast/RF arrangement.
fig,axes=plt.subplots(4,6,figsize=(12,7.4))
for j,(r,im,m0,m1,delta) in enumerate(loaded):
 rr=2*(j//3);cc=2*(j%3);title=['Lowest intensity disagreement','Largest RF area reduction','Highest clipped-pixel fraction'][j%3]
 metric=(f'I = {r["intensity_disagreement_pp"]:.2f} pp' if j%3==0 else f'Area drop = {r["RF_area_reduction_pp"]:.2f} pp' if j%3==1 else f'Clipped pixels = {r["clipped_pixels_pct"]:.2f}%')
 draw(axes[rr,cc],im,'RGB tile',9);draw(axes[rr,cc+1],delta,metric,9);draw(axes[rr+1,cc],m0,f'Fast area: {100*r["fast_fraction"]:.2f}%',9);draw(axes[rr+1,cc+1],m1,f'RF area: {100*r["RF_fraction"]:.2f}%',9)
 axes[rr,cc].set_title(title,fontsize=10,loc='left',pad=6)
fig.text(.012,.74,'Pre-defoliation (folder label)',rotation=90,ha='center',va='center',fontsize=11)
fig.text(.012,.29,'Post-defoliation (folder label)',rotation=90,ha='center',va='center',fontsize=11)
fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.54,.998),ncol=3,frameon=False,fontsize=10)
fig.text(.52,.012,'Predicted fractions and diagnostics only: no independent local reference masks, accuracy errors, or proven refinement harm.',ha='center',fontsize=10)
fig.subplots_adjust(left=.055,right=.99,bottom=.075,top=.92,wspace=.13,hspace=.43);save(fig,'local_uav_case_gallery')
counts=pd.read_csv(ROOT/'results/reviewer_revision/local_uav_case_diagnostics.csv').groupby('stage').size().to_dict();record['candidate_counts']=counts;record['mask_difference_legend']='Both / Fast only / RF only; not a ground-truth error map';record['no_model_refit']=True
(ROOT/'results/reviewer_revision/local_uav_figure_provenance.json').write_text(json.dumps(record,indent=2)+'\n');print('Rendered six real cases from candidate counts:',counts)
