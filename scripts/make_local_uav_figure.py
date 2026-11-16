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
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'pdf.fonttype':42,'svg.fonttype':'none'})
legend=[Patch(facecolor='#B8B8B8',label='Shared foreground'),Patch(facecolor='#177D79',label='Fast only'),Patch(facecolor='#B46732',label='RF only (rare)')]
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
 delta=np.zeros((512,512,3),np.uint8);delta[m0&m1]=[184,184,184];delta[m0&~m1]=[23,125,121];delta[m1&~m0]=[180,103,50]
 r['both_mask_pixels']=int(np.sum(m0&m1));r['fast_only_pixels']=int(np.sum(m0&~m1));r['RF_only_pixels']=int(np.sum(m1&~m0));r['background_pixels']=int(np.sum(~(m0|m1)));r['RF_only_image_pct']=100*r['RF_only_pixels']/m0.size
 loaded.append((r,im,m0,m1,delta))
legend[2].set_label(f'RF only ({100*sum(r["RF_only_pixels"] for r in records)/(len(records)*512*512):.2f}%)')
# Full RGB/membership/Fast/RF gallery at its actual seven-inch paper width.
# No post-export shrinking: all labels are 9.2 pt at final inclusion size.
fig,axes=plt.subplots(4,6,figsize=(7,4.45))
for j,(r,im,m0,m1,delta) in enumerate(loaded):
 rr=2*(j//3);cc=2*(j%3);title=['Lowest intensity\ndisagreement','Largest RF area\nreduction','Highest clipped-pixel\nfraction'][j%3]
 metric=(f'I={r["intensity_disagreement_pp"]:.2f} pp' if j%3==0 else f'Drop={r["RF_area_reduction_pp"]:.2f} pp' if j%3==1 else f'Clip={r["clipped_pixels_pct"]:.2f}%')
 draw(axes[rr,cc],im,'RGB',9.2);draw(axes[rr,cc+1],delta,metric,9.2);draw(axes[rr+1,cc],m0,f'Fast {100*r["fast_fraction"]:.2f}%',9.2);draw(axes[rr+1,cc+1],m1,f'RF {100*r["RF_fraction"]:.2f}%',9.2)
 if rr==0:axes[rr,cc].set_title(title,fontsize=9.2,loc='left',pad=5)
fig.text(.017,.73,'Pre-defoliation',rotation=90,ha='center',va='center',fontsize=9.2)
fig.text(.017,.275,'Post-defoliation',rotation=90,ha='center',va='center',fontsize=9.2)
fig.legend(handles=legend,loc='upper center',bbox_to_anchor=(.55,1.005),ncol=3,frameon=False,fontsize=9.2,handlelength=1.2,columnspacing=1.0)
fig.subplots_adjust(left=.065,right=.995,bottom=.06,top=.86,wspace=.15,hspace=.68)
# Same fuller layout replaces the compact active figure and the separate gallery.
for ext in ['pdf','png','svg']:
 p=O/f'local_uav_predictions.{ext}';fig.savefig(p,dpi=300,facecolor='white')
 if ext=='svg':p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
 import shutil
 shutil.copyfile(p,O/f'local_uav_case_gallery.{ext}')
plt.close(fig)
counts=pd.read_csv(ROOT/'results/reviewer_revision/local_uav_case_diagnostics.csv').groupby('stage').size().to_dict();record['candidate_counts']=counts;record['mask_difference_legend']='Both / Fast only / RF only; not a ground-truth error map';record['no_model_refit']=True;record['legend_pixel_totals']={k:sum(int(r[k]) for r in records) for k in ['both_mask_pixels','fast_only_pixels','RF_only_pixels','background_pixels']};record['final_figure_font_pt']=9.2;record['final_figure_width_inches']=7
(ROOT/'results/reviewer_revision/local_uav_figure_provenance.json').write_text(json.dumps(record,indent=2)+'\n');print('Rendered full gallery:',counts);print('Exact mask-membership counts:',record['legend_pixel_totals']);print([(r['stage'],r['case'],r['RF_only_pixels'],r['RF_only_image_pct']) for r in records])
