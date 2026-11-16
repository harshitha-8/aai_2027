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

# Modular, image-grounded diagram. The actual method is an image-only preview
# and error-based action controller; no FPN/attention/detection backbone is implied.
fig,ax=plt.subplots(figsize=(7,3.15));fig.subplots_adjust(left=.005,right=.995,bottom=.005,top=.995)
ax.set_xlim(0,14);ax.set_ylim(0,6.3);ax.axis('off')
def text(x,y,s,size=7.3,weight='normal',color=INK,ha='left',va='center',**kw):
    ax.text(x,y,s,fontsize=size,fontweight=weight,color=color,ha=ha,va=va,**kw)
def box(x,y,w,h,face='white',edge=EDGE,dashed=False,r=.08):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.025,rounding_size={r}',facecolor=face,edgecolor=edge,linewidth=.8,linestyle=(0,(3,2)) if dashed else '-'))
def arrow(a,b,color=BLUE,dashed=False,style='-|>',lw=.9,rad=0):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle=style,color=color,lw=lw,linestyle=(0,(3,2)) if dashed else '-',connectionstyle=f'arc3,rad={rad}',shrinkA=0,shrinkB=0))
def image(name,x,y,w,h):
    data=np.asarray(Image.open(ASSETS/name))
    ax.imshow(data,extent=(x,x+w,y,y+h),interpolation='nearest',zorder=3,**({'cmap':'gray','vmin':0,'vmax':255} if data.ndim==2 else {}))
    ax.add_patch(Rectangle((x,y),w,h,fill=False,edgecolor=EDGE,lw=.5,zorder=4))
# Column headers and quiet vertical guides.
for x,num,title in [(.12,'01','IMAGE REGION'),(2.72,'02','PREVIEW + QC'),(6.18,'03','ERROR + COST'),(10.12,'04','ACTION')]:
    text(x,5.99,num,7.3,'bold',TEAL);text(x+.43,5.99,title,7.1,'bold')
for x in [2.46,5.94,9.82]:ax.plot([x,x],[1.5,5.67],color='#E6EBEF',lw=.6)
text(.13,5.49,'UAV input illustrations',6.4,color=MUTED)
image('pre_example.png',.40,3.73,1.35,1.35);text(.40,3.50,'Pre-labelled',7.1)
image('post_example.png',.40,1.96,1.35,1.35);text(.40,1.73,'Post-labelled',7.1)
text(.13,1.38,'Unpaired 512 × 512 source crops',5.5,color=MUTED)
# A shared operator applies to either image, never a supplied stage branch.
ax.plot([2.12,2.31,2.31,2.12],[4.25,4.25,2.64,2.64],lw=.8,color=BLUE)
arrow((2.31,3.45),(2.73,4.72),rad=-.18)
box(2.74,4.02,2.92,1.52,face='#F4F8FA')
image('post_example.png',2.89,4.31,.83,.83)
image('preview_candidate_mask.png',4.08,4.31,.83,.83)
arrow((3.79,4.72),(4.01,4.72))
text(2.89,4.15,'RGB preview',6.0,color=MUTED)
text(4.08,4.15,'Candidate mask',6.0,color=MUTED)
text(5.11,4.72,r'$a_0$',9,'bold',TEAL,ha='center')
text(2.88,5.32,'128 × 128 preview',6.6,'bold')
# Folded flow from same input to preview, then diagnostics.
# Input goes to the preview; diagnostics follow preview processing.
box(2.74,2.11,2.92,1.42,face='#F4F8FA')
text(2.9,3.28,'Preview diagnostics  q(I)',7.0,'bold')
for j,label in enumerate(['blur / clipped pixels','threshold sensitivity','intensity disagreement']):
    ax.add_patch(Rectangle((2.91,2.88-j*.28),.1,.1,facecolor=TEAL,edgecolor='none'))
    text(3.11,2.93-j*.28,label,6.5)
arrow((4.19,4.00),(4.19,3.56),color=TEAL)
arrow((5.69,2.81),(6.24,2.81),color=TEAL)
# Controller: explicitly a proposed compact regressor and cost rule.
box(6.27,2.09,3.23,2.98,face='#F7F8FC',edge=BLUE,dashed=True)
text(6.45,4.81,'Error predictors',7.3,'bold')
box(6.46,3.80,1.28,.63,face='white',edge='#C4CCDA');box(7.99,3.80,1.28,.63,face='white',edge='#C4CCDA')
text(7.1,4.11,r'$\widehat{e}_0(q)$',9,ha='center');text(8.63,4.11,r'$\widehat{e}_1(q)$',9,ha='center')
text(7.86,3.51,'Dev-fitted error estimates',6.4,color=MUTED,ha='center')
ax.plot([6.47,9.27],[3.25,3.25],lw=.6,color=EDGE)
text(7.86,2.97,r'$\min\sum_i \ell_i(a_i)$',8.5,ha='center')
text(7.86,2.41,'Auto Q · refine ≤ K',6.5,color=MUTED,ha='center')
text(6.37,5.37,'PUBLIC PILOT EVALUATED',5.9,'bold',AMBER)
# Three operational outcomes with a conditional native-resolution path.
for y,col,label,sub in [(4.49,TEAL,'TRUST','Return fast estimate  a₀'),(3.12,AMBER,'REFINE','Native RF mask → a₁'),(1.75,MUTED,'DEFER','Specialist image inspection')]:
    box(10.13,y,3.56,1.03,face='#F2F8F6' if label=='TRUST' else ('#FBF5EE' if label=='REFINE' else '#F3F5F7'),edge=col)
    text(10.35,y+.73,label,7.4,'bold',col)
    text(10.35,y+.30,sub,6.8)
arrow((9.52,3.66),(10.10,5.0),color=TEAL)
arrow((9.52,3.66),(10.10,3.64),color=AMBER)
arrow((9.52,3.66),(10.10,2.27),color=MUTED)
text(10.16,1.43,'Refinement runs only if selected.',6.2,color=AMBER)
# Training/evaluation plane is separate from inference, not a flow of GT at test time.
box(.13,.12,13.56,.96,face='#F8FAFB',edge=EDGE,dashed=True)
text(.34,.81,'TASK-SPECIFIC SUPERVISION · PUBLIC PILOT COMPLETE',6.4,'bold',MUTED)
text(.34,.42,'Public whole-boll polygons → actual errors → regressor fitting',6.7)
text(7.64,.42,'Local lint accuracy and specialist utility remain unmeasured',6.5)
arrow((7.85,1.1),(7.85,2.05),color=MUTED,dashed=True)
save(fig,'verification_pipeline')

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
