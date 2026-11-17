"""Exploratory acquisition-feature maps. No supervised fitting or accuracy claims."""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:os.environ[key]='1'
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/agriai-mpl')
from pathlib import Path
import json,hashlib,time
import numpy as np,pandas as pd,sklearn
from sklearn.preprocessing import normalize
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE,trustworthiness
from threadpoolctl import threadpool_limits
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
R=Path(__file__).resolve().parents[1];B=R/'output/full_benchmark';O=R/'results/feature_visualization';F=R/'output/exploration';O.mkdir(exist_ok=True);F.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9.2,'svg.fonttype':'none'})
SEED=20261116
with np.load(B/'features.npz',allow_pickle=False) as z:x=z['original__dino'].copy();y=z['y'].copy()
ids=pd.read_csv(B/'sample_ids.csv');assert x.shape==(1346,384) and ids.sha256.is_unique;assert np.array_equal(y,(ids.folder_stage=='post').to_numpy(int))
x=normalize(x,norm='l2');maps={};records=[]
with threadpool_limits(limits=1):
 pca=PCA(n_components=50,svd_solver='full');z=pca.fit_transform(x);maps['pca']=z[:,:2]
 for perp in [15,30,50]:
  start=time.perf_counter();model=TSNE(n_components=2,perplexity=perp,init='pca',learning_rate='auto',max_iter=1500,random_state=SEED,method='barnes_hut',angle=.5,n_jobs=1)
  v=model.fit_transform(z);maps[f'tsne_{perp}']=v
  records.append({'perplexity':perp,'seed':SEED,'KL_divergence':float(model.kl_divergence_),'neighbour_preservation_at_10':float(trustworthiness(x,v,n_neighbors=10,metric='euclidean')),'seconds':time.perf_counter()-start})
  print('Computed t-SNE perplexity',perp,flush=True)
coords=ids[['sha256','folder','folder_stage']].copy()
for name,v in maps.items():coords[name+'_1']=v[:,0];coords[name+'_2']=v[:,1]
coords.to_csv(O/'coordinates.csv',index=False)
folders=sorted(ids.folder.unique());palette=['#345A80','#177D79','#B46732','#79618E','#C15C75','#7A8A3A'];stage_cols={'pre':'#177D79','post':'#B46732'}
# Folder colours are metadata, not inferred clusters. Coordinate fit never sees labels.
def panel(ax,v,colour_by,focus=None):
 if focus is not None:ax.scatter(v[:,0],v[:,1],s=9,c='#D7DDE2',alpha=.24,lw=0)
 levels=folders if colour_by=='folder' else ['pre','post'];cols=palette if colour_by=='folder' else [stage_cols[k] for k in levels]
 for level,col in zip(levels,cols):
  keep=(ids.folder if colour_by=='folder' else ids.folder_stage).to_numpy()==level
  if focus is not None:keep &= ids.folder_stage.to_numpy()==focus
  ax.scatter(v[keep,0],v[keep,1],s=10,c=col,alpha=.80,lw=0,rasterized=False)
 ax.set_xticks([]);ax.set_yticks([])
 for sp in ax.spines.values():sp.set_visible(False)
 ax.margins(.05)
def save(fig,name):
 fig.savefig(F/(name+'.png'),dpi=240,facecolor='white');fig.savefig(F/(name+'.svg'),facecolor='white');p=F/(name+'.svg');p.write_text('\n'.join(line.rstrip() for line in p.read_text().splitlines())+'\n');plt.close(fig)
v=maps['tsne_30'];fig,axes=plt.subplots(1,2,figsize=(8,3.8));panel(axes[0],v,'stage');panel(axes[1],v,'folder');axes[0].set_title('Same embedding · defoliation labels',fontsize=10);axes[1].set_title('Same embedding · source folders',fontsize=10)
axes[0].legend(handles=[Line2D([],[],marker='o',ls='',color=stage_cols[k],label=f'{"Pre" if k=="pre" else "Post"}-defoliation (n={int((ids.folder_stage==k).sum())})') for k in ['pre','post']],loc='lower center',bbox_to_anchor=(.5,-.14),frameon=False,fontsize=9.2,ncol=1)
axes[1].legend(handles=[Line2D([],[],marker='o',ls='',color=c,label=f'F{i+1}') for i,c in enumerate(palette)],loc='lower center',bbox_to_anchor=(.5,-.14),frameon=False,fontsize=9.2,ncol=3)
fig.text(.5,.015,'1,346 frozen DINOv2 image features; t-SNE perplexity 30. Labels applied after projection.',ha='center',fontsize=9.2);fig.subplots_adjust(left=.025,right=.975,top=.88,bottom=.20,wspace=.20);save(fig,'cotton_tsne_stage_and_folder')
fig,axes=plt.subplots(1,2,figsize=(8,3.8))
for ax,stage in zip(axes,['pre','post']):panel(ax,v,'folder',focus=stage);ax.set_title(('Pre' if stage=='pre' else 'Post')+'-defoliation highlighted',fontsize=10)
fig.text(.5,.02,'Same coordinates in both panels. Faded points provide context; colours identify acquisition folders.',ha='center',fontsize=9.2);fig.subplots_adjust(left=.025,right=.975,top=.88,bottom=.10,wspace=.20);save(fig,'cotton_tsne_highlighted_stages')
fig,axes=plt.subplots(1,4,figsize=(12,3.2))
for ax,(key,title) in zip(axes,[('pca','PCA (linear baseline)'),('tsne_15','t-SNE · perplexity 15'),('tsne_30','t-SNE · perplexity 30'),('tsne_50','t-SNE · perplexity 50')]):panel(ax,maps[key],'folder');ax.set_title(title,fontsize=9.2)
fig.text(.5,.025,'Sensitivity views of the same features. Shapes and between-cluster distances are projection-dependent.',ha='center',fontsize=9.2);fig.subplots_adjust(left=.015,right=.99,bottom=.10,top=.84,wspace=.15);save(fig,'cotton_projection_sensitivity')
meta={'scope':'Exploratory feature-space visualization of original local full-image embeddings, not the 512px tile masks or independent crop-state labels.','n':len(ids),'feature_shape':list(x.shape),'pre':680,'post':666,'encoder':json.loads((B/'provenance.json').read_text())['model'],'features_sha256':hashlib.sha256((B/'features.npz').read_bytes()).hexdigest(),'sample_ids_sha256':hashlib.sha256((B/'sample_ids.csv').read_bytes()).hexdigest(),'fit':'L2-normalize original frozen DINOv2 class tokens, unsupervised PCA to 50 components, then t-SNE. No folder/stage labels supplied to either fit.','PCA_first_two_variance_fraction':float(pca.explained_variance_ratio_[:2].sum()),'PCA_50_variance_fraction':float(pca.explained_variance_ratio_.sum()),'tsne':{'primary_perplexity':30,'primary_chosen_before_fitting':True,'max_iter':1500,'learning_rate':'auto','initialization':'pca','seed':SEED,'method':'barnes_hut','angle':.5,'runs':records},'folder_colour_key':{f'F{i+1}':{'folder':f,'colour':palette[i],'n':int((ids.folder==f).sum())} for i,f in enumerate(folders)},'sklearn':sklearn.__version__,'limits':['Projection axes and orientation have arbitrary units.','t-SNE does not preserve all global distances or cluster sizes.','Source-folder association is not proof of crop recognition, defoliation causality or image-model shortcut mechanism.','The entire feature collection is visualized; this is not held-out predictive evaluation.','Selected public routing results and six-page manuscript are unchanged.']}
(O/'provenance.json').write_text(json.dumps(meta,indent=2)+'\n');print(json.dumps({'PCA_2_variance':meta['PCA_first_two_variance_fraction'],'runs':records},indent=2),flush=True)
