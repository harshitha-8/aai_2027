"""Original scientific artwork; measured metrics and actual example-image derivatives.
No borrowed architecture blocks, synthetic outcomes, or generated cotton imagery.
"""
from pathlib import Path
import csv,json,hashlib
import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle,Circle
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'manuscript/figures';ASSETS=OUT/'assets';ASSETS.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':8,'pdf.fonttype':42,'svg.fonttype':'none','axes.linewidth':.7})
INK='#243648';MUTED='#607080';TEAL='#177D79';BLUE='#345A80';AMBER='#B46732';EDGE='#CFD8DF'
def save(fig,name):
    for ext in ['pdf','svg','png']:
        fig.savefig(OUT/f'{name}.{ext}',dpi=300,facecolor='white')
        if ext=='svg':
            p=OUT/f'{name}.{ext}';p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n')
    plt.close(fig)
def prepare_assets():
    source=Path('/Volumes/T9/AgriAI2027_Trust_Refine_Defer/output/raw_pilot')
    manifest=source/'annotation_manifest_TO_LABEL.csv'
    if not manifest.exists():return
    entries=list(csv.DictReader(manifest.open()));provenance=[]
    for name,index in [('pre_example',8),('post_example',0)]:
        row=entries[index];p=source/row['image']
        with Image.open(p) as im:
            thumb=im.convert('RGB').resize((128,128),Image.Resampling.LANCZOS)
        thumb.save(ASSETS/f'{name}.png')
        provenance.append({'asset':name+'.png','source_relative_path':row['source_relative_path'],'parent_sha256':row['source_sha256'],'crop_xyxy':row['crop_xyxy'],'source_crop_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'figure_thumbnail_pixels':[128,128],'role':'unpaired illustrative input example; not a ground-truth mask'})
    rgb=np.asarray(Image.open(ASSETS/'post_example.png'),dtype=np.float32)
    r,g,b=rgb[:,:,0],rgb[:,:,1],rgb[:,:,2];v=rgb.mean(2);s=(rgb.max(2)-rgb.min(2))/(rgb.max(2)+1e-6)
    m=(v>160)&(s<.15)&((2*g-r-b)<5)&(r>140)&(b>140)
    Image.fromarray(np.uint8(m)*255).save(ASSETS/'preview_candidate_mask.png')
    (ASSETS/'provenance.json').write_text(json.dumps({'examples':provenance,'mask':'Fixed image-only RGB threshold mask computed on the post example preview. Algorithm output, not manual ground truth.','pre_post':'Different original frames, not paired observations or a measured treatment effect.'},indent=2)+'\n')
prepare_assets()

# A paired mean-dot chart: dot positions encode performance; right-hand column
# reports augmentation minus original-training means in percentage points.
s=pd.read_csv(ROOT/'results/robust_probe_summary.csv')
conditions=[('original','Original RGB'),('exposure08','Intensity ×0.8'),('exposure12','Intensity ×1.2'),('grayscale','Grayscale')]
fig=plt.figure(figsize=(3.3,2.0));ax=fig.add_axes([.29,.22,.52,.59])
for i,(variant,label) in enumerate(conditions):
    y=3-i
    a=100*s.loc[(s.protocol=='leave_folder_pair')&(s.method=='dino_original_training')&(s.variant==variant),'mean_balanced_accuracy'].iloc[0]
    b=100*s.loc[(s.protocol=='leave_folder_pair')&(s.method=='dino_view_augmented_training')&(s.variant==variant),'mean_balanced_accuracy'].iloc[0]
    ax.axhline(y,color='#EDF1F4',lw=.6,zorder=0)
    ax.plot([a,b],[y,y],color=TEAL if b>=a else AMBER,lw=2,zorder=2)
    ax.scatter(a,y,s=27,c=BLUE,marker='o',zorder=4)
    ax.scatter(b,y,s=25,c='white',edgecolor=AMBER,linewidth=1,marker='D',zorder=5)
    ax.text(1.18,y,f'{b-a:+.2f}',transform=ax.get_yaxis_transform(),ha='center',va='center',fontsize=7.4,color=TEAL if b>a else AMBER,fontweight='bold')
    if variant=='grayscale':
        ax.text(a,y+.22,f'{a:.2f}',ha='center',fontsize=6.8,color=BLUE)
        ax.text(b,y+.22,f'{b:.2f}',ha='center',fontsize=6.8,color=AMBER)
ax.text(1.18,3.67,'Δ (pp)',transform=ax.get_yaxis_transform(),ha='center',fontsize=7,color=MUTED)
ax.set_xlim(50,102);ax.set_ylim(-.48,3.65)
ax.set_yticks([3,2,1,0],[x[1] for x in conditions],fontsize=7)
ax.tick_params(axis='y',length=0,pad=5);ax.tick_params(axis='x',labelsize=7)
ax.set_xticks([50,75,100]);ax.spines[['top','right','left']].set_visible(False)
ax.spines['bottom'].set_color(EDGE);ax.set_xlabel('Balanced accuracy (%)',fontsize=7.5,labelpad=4)
fig.text(.29,.92,'●  Original training',fontsize=7.1,color=BLUE)
fig.text(.29,.84,'◇  View augmentation',fontsize=7.1,color=AMBER)
save(fig,'measured_robustness')

# The active architecture is editable PlotNeuralNet/TikZ, not this older Matplotlib layout.
import subprocess
subprocess.run(['sh',str(ROOT/'scripts/build_architecture.sh')],check=True)

# Measured whole-boll risk--coverage, fixed test parents and action caps.
r=pd.read_csv(ROOT/'results/public_routing_v1/risk_coverage.csv')
fig,ax=plt.subplots(figsize=(3.3,2.05))
styles=[('random_routing','Random',BLUE,'o','--'),('clipping_rule','Clipping',AMBER,'D',':'),('disagreement_only','Disagreement','#79618E','^','-.'),('error_router','Error router',TEAL,'s','-')]
for policy,label,col,marker,ls in styles:
    d=r[r.policy==policy].sort_values('auto_coverage')
    ax.plot(d.auto_coverage*100,d.area_mae_pp,color=col,marker=marker,markersize=3,linewidth=1.1 if policy=='error_router' else .8,linestyle=ls,label=label)
    if policy=='error_router':
        ax.errorbar(d.auto_coverage*100,d.area_mae_pp,yerr=[d.area_mae_pp-d.mae_parent_bootstrap_lo,d.mae_parent_bootstrap_hi-d.area_mae_pp],fmt='none',ecolor=col,elinewidth=.6,capsize=2,alpha=.6)
ax.set_xlim(20,105);ax.set_ylim(0,10)
ax.set_xticks([25,50,75,100]);ax.set_yticks([0,2,4,6,8,10]);ax.tick_params(labelsize=7)
ax.set_xlabel('Automated coverage (%)',fontsize=7.5);ax.set_ylabel('Accepted-area MAE (pp)',fontsize=7.5)
ax.spines[['top','right']].set_visible(False);ax.spines[['left','bottom']].set_color(EDGE)
ax.grid(axis='y',color='#EEF1F3',linewidth=.6)
ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),ncol=2,frameon=False,fontsize=6.8,columnspacing=.8,handlelength=2)
fig.subplots_adjust(left=.16,right=.98,bottom=.22,top=.76)
save(fig,'public_risk_coverage')
