"""Paper-sized rendering of saved unsupervised coordinates; never refits t-SNE."""
from pathlib import Path
import hashlib,json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/'results/feature_visualization/coordinates.csv')
meta=json.loads((ROOT/'results/feature_visualization/provenance.json').read_text())
assert len(df)==meta['n']==1346 and df.sha256.is_unique
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'pdf.fonttype':42,'svg.fonttype':'none'})
fig,axes=plt.subplots(1,2,figsize=(7,2.15))
fig.subplots_adjust(left=.015,right=.985,bottom=.02,top=.80,wspace=.08)
x,y=df.tsne_30_1,df.tsne_30_2
for ax,stage,title in zip(axes,['pre','post'],['Pre-defoliation highlighted','Post-defoliation highlighted']):
 ax.scatter(x,y,s=4,c='#DDE1E4',alpha=.30,linewidths=0,rasterized=True)
 for key,item in meta['folder_colour_key'].items():
  keep=df.folder.eq(item['folder']) & df.folder_stage.eq(stage)
  ax.scatter(x[keep],y[keep],s=5,c=item['colour'],alpha=.8,linewidths=0,rasterized=True)
 ax.set(xlim=(x.min()-4,x.max()+4),ylim=(y.min()-4,y.max()+4))
 ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=9.2,pad=3)
handles=[Line2D([],[],marker='o',linestyle='',markersize=4,color=v['colour'],label=k) for k,v in meta['folder_colour_key'].items()]
fig.legend(handles=handles,loc='upper center',bbox_to_anchor=(.5,1.025),ncol=6,frameon=False,columnspacing=1.4,handletextpad=.3)
out=ROOT/'manuscript/figures/acquisition_feature_map'
for ext in ['pdf','png','svg']:fig.savefig(out.with_suffix('.'+ext),dpi=300)
plt.close(fig)
record={'coordinates_sha256':hashlib.sha256((ROOT/'results/feature_visualization/coordinates.csv').read_bytes()).hexdigest(),'render_only':True,'figure_inches':[7,2.15],'font_pdf_pt':9.2,'folder_key':meta['folder_colour_key'],'coordinates':'tsne_30_1, tsne_30_2','limits':'Exploratory full-collection acquisition view, not held-out prediction or measurement accuracy.'}
(ROOT/'results/feature_visualization/paper_figure_provenance.json').write_text(json.dumps(record,indent=2)+'\n')
