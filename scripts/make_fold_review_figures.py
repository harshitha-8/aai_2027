"""Writing-review figures from cached results; no fitting or new bootstrap statistics."""
from pathlib import Path
import os,argparse,json,hashlib,sys
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'experiments'))
import numpy as np,pandas as pd,joblib
from PIL import Image
import matplotlib;matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.text import Text
from matplotlib.transforms import Bbox
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
from run_public_routing import refine,predictions
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc')
plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6})

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(fig,name,out):
 fig.savefig(out/(name+'.png'),dpi=300);fig.savefig(out/(name+'.svg'))
 svg=out/(name+'.svg');svg.write_text('\n'.join(l.rstrip() for l in svg.read_text().splitlines())+'\n')
 p=out/(name+'.pdf');renderPDF.drawToFile(svg2rlg(str(out/(name+'.svg'))),str(p));reader=PdfReader(p);page=reader.pages[0]
 stream=ContentStream(page.get_contents(),reader);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations)
 stream.operations=[(a,op) for a,op in stream.operations if op not in [b'Tf',b'BT',b'ET']];page[NameObject('/Contents')]=stream;page['/Resources'].pop('/Font',None)
 writer=PdfWriter();writer.add_page(page)
 with p.open('wb') as f:writer.write(f)
 plt.close(fig)
def collisions(fig,axes,markers):
 fig.canvas.draw();renderer=fig.canvas.get_renderer();ts=[(t.get_text(),Text.get_window_extent(t,renderer)) for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()];issues=[]
 for i,(name,b) in enumerate(ts):
  for other,c in ts[i+1:]:
   if b.overlaps(c):issues.append(['text-text',name,other])
  for ax,x,y,size,label in markers:
   q=ax.transData.transform((x,y));rad=(size+.7)*fig.dpi/144;m=Bbox.from_extents(q[0]-rad,q[1]-rad,q[0]+rad,q[1]+rad)
   if b.overlaps(m):issues.append(['text-marker',name,label])
  for a in axes:
   q=a.bbox
   edges=[Bbox.from_extents(q.x0,q.y0-.2,q.x1,q.y0+.2)]
   if a.spines['left'].get_visible():edges.append(Bbox.from_extents(q.x0-.2,q.y0,q.x0+.2,q.y1))
   if any(b.overlaps(e) for e in edges):issues.append(['text-axis',name])
  if b.x0<0 or b.y0<0 or b.x1>fig.bbox.width or b.y1>fig.bbox.height:issues.append(['boundary',name])
 return issues

def risk_and_folds(out):
 D=R/'results/dense_test_routing';curve=pd.read_csv(D/'dense_curves.csv');base=R/'results/posthoc_nested_grouped_cv_2026_11_18';m=pd.read_csv(base/'policy_metrics_pooled_and_per_fold.csv');paired=pd.read_csv(base/'paired_comparisons_pooled_and_per_fold.csv')
 fig=plt.figure(figsize=(7,2.5),dpi=150);ax=fig.add_axes([.067,.25,.33,.60]);bx=fig.add_axes([.71,.25,.245,.60]);markers=[]
 ax.set(xlim=(0,100),ylim=(0,12),xticks=[0,25,50,75,100],yticks=[0,4,8,12],xlabel='Automated coverage (%)',ylabel='Accepted-case area MAE (pp)')
 styles={'random_median':('Random','#93521F','-.',None,7.65),'error_router':('Router','#006B70','-','s',5.05),'median_prior':('Median prior','#444444',(0,(5,2)),'D',6.35),'oracle':('Oracle','#222222',':',None,3.85)}
 for key,(label,col,ls,marker,end_y) in styles.items():
  t=curve[curve.policy==key];x=100*t.coverage.to_numpy();y=t.mae_pp.to_numpy()
  if key in ['random_median','error_router']:ax.fill_between(x,t.lo,t.hi,color=col,alpha=.13 if key=='random_median' else .20,lw=0,zorder=1)
  kw={'marker':marker,'markevery':[9,19,29,39],'ms':2.8,'mfc':col,'mew':.6} if marker else {}
  ax.plot(x,y,color=col,ls=ls,lw=.8 if key=='oracle' else 1,zorder=2,**kw)
  if marker:
   markers.extend((ax,float(x[i]),float(y[i]),2.8,key) for i in [9,19,29,39])
  ax.text(104,end_y,label,color=col,ha='left',va='center',clip_on=False)
  if key in ['random_median','error_router']:
   row=t[t.accepted==30].iloc[0];ax.annotate(f'{row.mae_pp:.2f}',xy=(75,row.mae_pp),xytext=(-4,7),textcoords='offset points',ha='right',va='bottom',color=col)
 ax.axvline(75,color='.65',lw=.6,ls=':',zorder=0);ax.text(0,1.045,'(a)',transform=ax.transAxes,va='bottom')
 rows=[]
 for i in range(6):
  scope=f'fold_{i}' if i<5 else 'pooled';r=m[(m.scope==scope)&(m.policy=='error_router_75')].iloc[0];p=m[(m.scope==scope)&(m.policy=='development_median_75')].iloc[0]
  y=7-i if i<5 else .6;lab=f'Fold {i} (n={r.inputs})' if i<5 else 'Pooled (227)'
  bx.plot([p.area_mae_pp,r.area_mae_pp],[y,y],color='.65',lw=.75,zorder=1)
  bx.plot(r.area_mae_pp,y,'o',color='#333333',ms=4,mfc='#333333',mew=.8,zorder=3)
  bx.plot(p.area_mae_pp,y,'o',color='#333333',ms=4,mfc='white',mew=.8,zorder=4)
  markers.extend([(bx,float(r.area_mae_pp),y,4,lab+' router'),(bx,float(p.area_mae_pp),y,4,lab+' median')])
  rows.append({'scope':scope,'label':lab,'y':y,'test_images':int(r.inputs),'accepted':int(r.accepted),'router_mae_pp':float(r.area_mae_pp),'median_mae_pp':float(p.area_mae_pp)})
 bx.set(xlim=(0,8.7),ylim=(-1.5,8.3),xticks=[0,2,4,6,8],xlabel='Area MAE at 75% coverage (pp)')
 bx.set_yticks([v['y'] for v in rows]);bx.set_yticklabels([v['label'] for v in rows]);bx.tick_params(axis='y',length=0,pad=4)
 bx.axhline(2.25,color='.8',lw=.5,zorder=0)
 cp=paired[(paired.scope=='pooled')&(paired.comparator=='development_median_75')].iloc[0]
 note=f'Median − router\n{cp.comparator_minus_router_pp:.2f}\n[{cp.paired_parent_bootstrap_lo_pp:.2f}, {cp.paired_parent_bootstrap_hi_pp:.2f}]'
 bx.text(5.0,.6,note,ha='left',va='center',color='#333333',linespacing=1.05)
 bx.legend(handles=[Line2D([],[],color='#333333',marker='o',mfc='#333333',ls='',ms=4,label='Router'),Line2D([],[],color='#333333',marker='o',mfc='white',ls='',ms=4,label='Median prior')],loc='upper left',bbox_to_anchor=(-.13,1.08),ncol=2,frameon=False,borderaxespad=0,handlelength=.8,handletextpad=.3,columnspacing=.6)
 bx.text(-.60,1.045,'(b)',transform=bx.transAxes,va='bottom')
 for a in [ax,bx]:a.spines[['top','right']].set_visible(False);a.tick_params(axis='x',direction='out',length=2.5,pad=3)
 bx.spines['left'].set_visible(False)
 issues=collisions(fig,[ax,bx],markers)
 report={'width_inches':7,'height_inches':2.5,'minimum_text_pdf_pt':9.2,'normal_text_pdf_pt':9.2,'font':'Helvetica','text_outlined':True,'manual_label_collisions':issues,'panel_a_data_and_encodings_unchanged':True,'panel_b':'RF router and matched median cached outer-fold MAEs; filled/open circles','rows':rows,'pooled_difference_and_interval':cp.to_dict(),'source_hashes':{str(p.relative_to(R)):sha(p) for p in [D/'dense_curves.csv',base/'policy_metrics_pooled_and_per_fold.csv',base/'paired_comparisons_pooled_and_per_fold.csv']}}
 (out/'fold_figure_specification.json').write_text(json.dumps(report,indent=2)+'\n');save(fig,'public_refinement_analysis',out);print('Figure2 collision check:',issues,flush=True)

def public_cases(out):
 C=R/'research/writing_and_fold_review_2026_11_18';cases=pd.read_csv(C/'selected_public_cases.csv');D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');B=R/'results/posthoc_nested_grouped_cv_2026_11_18';manifest=pd.read_csv(D/'manifest.csv').set_index('image');fig=plt.figure(figsize=(7,1.4),dpi=150);details=[]
 for i,c in enumerate(cases.itertuples(index=False)):
  im=Image.open(D/c.image).convert('RGB');assert im.size==(500,500);gt=np.asarray(Image.open(D/manifest.loc[c.image,'mask']))>0
  rfpath=B/f'fold_{c.outer_fold}/models.joblib';forest=joblib.load(rfpath)['segmenter'];a1,mask=refine(im,forest)
  small=im.resize((128,128),Image.Resampling.LANCZOS);fm=predictions(np.asarray(small))['brightness_saturation_exg'];a0=float(fm.mean());fm=Image.fromarray(np.uint8(fm)*255).resize((500,500),Image.Resampling.NEAREST)
  assert abs(a1-c.a1)<1e-12 and abs(a0-c.a0)<1e-12 and abs(gt.mean()-c.reference)<1e-12
  assert sha(D/c.image)==manifest.loc[c.image,'image_sha256']
  start=.012+i*.334;group=.307;tile=.07;h=tile*7/1.4
  for j,(data,label) in enumerate([(im,'RGB'),(gt,f'Reference\n{100*c.reference:.2f}%'),(fm,f'Fast\n{c.e0_pp:.2f} pp'),(mask,f'RF\n{c.e1_pp:.2f} pp')]):
   ax=fig.add_axes([start+j*.078,.39,tile,h]);ax.imshow(data,cmap='gray',interpolation='none',resample=False);ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,labelpad=3)
   for sp in ax.spines.values():sp.set_visible(True);sp.set_linewidth(.5);sp.set_edgecolor('.6')
  fig.text(start+group/2,.94,c.role,ha='center',va='top');fig.add_artist(Line2D([start,start+group],[.80,.80],transform=fig.transFigure,color='.55',lw=.75))
  details.append(dict(role=c.role,image=c.image,outer_fold=int(c.outer_fold),reference_area_pct=100*c.reference,fast_error_pp=c.e0_pp,rf_error_pp=c.e1_pp,rf_area_pct=100*c.a1,near_black_fraction=c.near_black_fraction,model_sha256=sha(rfpath),image_sha256=sha(D/c.image),native_pixels=[500,500],effective_dpi=500/(tile*7)))
 report={'font':'Helvetica','minimum_text_pdf_pt':9.2,'text_outlined':True,'images_are_public_only':True,'no_local_UAV_images':True,'selection_pool':227,'fallback_reason':'Frozen40 split has zero qualifying RF-help and RF-harm cases. Use the 227 RF OOF pool uniformly for all three roles.','selection_rule':'All roles require fraction(maxRGB<5)<0.05 over native500x500 grid. Accept: upper median-ranked absolute Fast error among T actions, tie image name. RF helps: greatest positive(e0-e1) among R actions with RF area >=0.005. RF harms: greatest negative(e0-e1) among R actions. Tie image name. RF for Accept is an offline counterfactual.','cases':details,'strip_width_inches':7,'strip_height_inches':1.4,'minimum_embedded_tile_dpi':500/(.07*7)}
 (out/'public_case_specification.json').write_text(json.dumps(report,indent=2)+'\n');save(fig,'public_test_cases',out);print('Figure3:',json.dumps(details,indent=2),flush=True)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--outdir',type=Path,required=True);a=ap.parse_args();a.outdir.mkdir(parents=True,exist_ok=True);risk_and_folds(a.outdir);public_cases(a.outdir)
if __name__=='__main__':main()
