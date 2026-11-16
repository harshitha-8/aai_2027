from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'manuscript'/'figures'
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':9})
fig,ax=plt.subplots(figsize=(7,1.7))
ax.set_xlim(0,10); ax.set_ylim(0,3); ax.axis('off')
def box(x,y,w,h,label,color='#edf3f7'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=0.05',linewidth=.8,edgecolor='#334e60',facecolor=color))
    ax.text(x+w/2,y+h/2,label,ha='center',va='center',fontsize=8)
def arrow(a,b):
    ax.annotate('',xy=b,xytext=a,arrowprops=dict(arrowstyle='->',lw=.9,color='#334e60'))
box(.05,1.05,1.45,.85,'Fixed image\nregion')
box(2,1.05,1.85,.85,'Preview estimate\n+ diagnostics')
box(4.4,1.05,1.6,.85,'Predicted errors\n+ action costs')
box(7,2.05,2.8,.65,'TRUST: fast estimate','#e8f2ed')
box(7,1.05,2.8,.65,'REFINE: native resolution','#edf3f7')
box(7,.05,2.8,.65,'DEFER: specialist inspection','#f8eee5')
arrow((1.5,1.47),(2,1.47)); arrow((3.85,1.47),(4.4,1.47))
for y in (2.375,1.375,.375): arrow((6,1.47),(7,y))
ax.text(.05,.25,'Independent masks: development supervision and held-out evaluation only',fontsize=8,color='#444444')
ax.text(.05,2.57,'PROPOSED METHOD — controller and outcome evaluation pending',fontsize=8,fontweight='bold',color='#334e60')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(OUT/'verification_pipeline.pdf'); plt.close(fig)
fig,ax=plt.subplots(figsize=(3.3,1.55))
ax.set_xlim(0,100); ax.set_ylim(0,1)
ax.set_xlabel('Automated coverage (%)',fontsize=8)
ax.set_ylabel('Area MAE (pp)',fontsize=8)
ax.set_xticks([0,25,50,75,100]); ax.set_yticks([])
ax.spines[['right','top']].set_visible(False)
ax.text(.5,.65,'RESULTS PENDING',transform=ax.transAxes,ha='center',va='center',fontsize=10,fontweight='bold',color='#606060')
ax.text(.5,.33,'No empirical curves\nVertical scale not yet defined',transform=ax.transAxes,ha='center',va='center',fontsize=8,color='#606060')
ax.tick_params(labelsize=7)
fig.subplots_adjust(left=.14,right=.98,bottom=.28,top=.94)
fig.savefig(OUT/'pending_risk_coverage.pdf'); plt.close(fig)
# Measured results, not simulated routing outcomes.
import pandas as pd
s=pd.read_csv(ROOT/'results'/'robust_probe_summary.csv')
fig,ax=plt.subplots(figsize=(3.3,1.8))
labels=['Original','Grayscale']; x=[0,1]; width=.32
for offset,method,label,color in [(-width/2,'dino_original_training','Original training','#385d78'),(width/2,'dino_view_augmented_training','View augmentation','#ac603c')]:
 vals=[100*s.loc[(s.protocol=='leave_folder_pair')&(s.method==method)&(s.variant==v),'mean_balanced_accuracy'].iloc[0] for v in ['original','grayscale']]
 bars=ax.bar([v+offset for v in x],vals,width,label=label,color=color)
 for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+2,f'{v:.2f}',ha='center',fontsize=7)
ax.set_ylim(0,118);ax.set_yticks([0,50,100]);ax.set_ylabel('Balanced accuracy (%)',fontsize=8)
ax.set_xticks(x,labels);ax.tick_params(labelsize=8);ax.spines[['top','right']].set_visible(False)
ax.legend(loc='lower center',bbox_to_anchor=(.5,1.01),ncol=2,frameon=False,fontsize=7)
fig.subplots_adjust(left=.16,right=.99,bottom=.17,top=.79)
fig.savefig(OUT/'measured_robustness.pdf');plt.close(fig)
