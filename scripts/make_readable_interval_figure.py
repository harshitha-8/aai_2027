"""Risk–coverage and cached paired uncertainty; never refit or bootstrap here."""
from pathlib import Path
import os,json,argparse,hashlib
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.text import Text
from matplotlib.transforms import Bbox
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R=Path(__file__).resolve().parents[1];ap=argparse.ArgumentParser();ap.add_argument('--outdir',type=Path,default=R/'manuscript/figures');O=ap.parse_args().outdir;O.mkdir(parents=True,exist_ok=True)
D=R/'results/dense_test_routing';curves=pd.read_csv(D/'dense_curves.csv');base=json.loads((R/'results/public_routing_v1/paired_comparison.json').read_text());prior=json.loads((R/'results/area_calibration_review/paired_area_comparisons.json').read_text());full=json.loads((D/'provenance.json').read_text())['full_coverage']['paired_comparisons'];tim=pd.concat([pd.read_csv(R/'results/area_calibration_review/timing_summary.csv'),pd.read_csv(R/'results/completion_review/prior_timing_summary.csv')]).set_index('policy')
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc');plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6})
fig=plt.figure(figsize=(7,2.2),dpi=150);ax=fig.add_axes([.067,.27,.33,.56]);bx=fig.add_axes([.77,.27,.15,.56]);ax.set(xlim=(0,100),ylim=(0,12),xticks=[0,25,50,75,100],yticks=[0,4,8,12],xlabel='Automated coverage (%)',ylabel='Accepted-case area MAE (pp)')
styles={'random_median':('Random','#93521F','-.',None,7.65),'error_router':('Router','#006B70','-','s',5.05),'median_prior':('Median prior','#444444',(0,(5,2)),'D',6.35),'oracle':('Oracle','#222222',':',None,3.85)};markers=[];end_labels=[]
for key,(label,col,ls,marker,end_y) in styles.items():
 t=curves[curves.policy==key];x=100*t.coverage.to_numpy();y=t.mae_pp.to_numpy()
 if key in ['random_median','error_router']:ax.fill_between(x,t.lo.to_numpy(),t.hi.to_numpy(),color=col,alpha=.13 if key=='random_median' else .20,lw=0,zorder=1)
 kw={'marker':marker,'markevery':[9,19,29,39],'ms':2.8,'mfc':col,'mew':.6} if marker else {}
 ax.plot(x,y,color=col,ls=ls,lw=.8 if key=='oracle' else 1,zorder=2,**kw)
 if marker:
  for i in [9,19,29,39]:markers.append((ax,float(x[i]),float(y[i]),2.8,key))
 ax.text(104,end_y,label,color=col,ha='left',va='center',clip_on=False,fontsize=9.2)
 end_labels.append({'policy':key,'endpoint_mae_pp':float(y[-1]),'label_y_pp':end_y})
 if key in ['random_median','error_router']:
  row=t[t.accepted==30].iloc[0];assert f'{row.mae_pp:.2f}'==('7.33' if key=='random_median' else '3.74');ax.annotate(f'{row.mae_pp:.2f}',xy=(75,row.mae_pp),xytext=(-4,7),textcoords='offset points',ha='right',va='bottom',fontsize=9.2,color=col)
ax.axvline(75,color='.65',lw=.6,ls=':',zorder=0);ax.text(0,1.045,'(a)',transform=ax.transAxes,ha='left',va='bottom',fontsize=9.2)
rows=[]
def add(key,label,y,diff,lo,hi,time_key,scope):
 rows.append({'key':key,'label':label,'y':y,'difference_pp':float(diff),'lo':float(lo),'hi':float(hi),'time_ms_input':None if time_key is None else float(tim.loc[time_key,'median_ms']),'scope':scope})
add('random75','Random',7.2,base['random_minus_router_MAE_pp'],base['paired_parent_bootstrap_95lo'],base['paired_parent_bootstrap_95hi'],'random_routing','75% coverage, policy-specific accepted sets; common parent resampling')
v=prior['development_median_minus_router_same_30'];add('median75','Median prior',6.2,v['difference_pp'],*v['paired_parent_bootstrap95_pp'],'median_prior','75% coverage, same router-accepted images')
for key,label,y,source,time_key in [('calibrated100','Calibrated Fast',4.2,prior['calibrated_minus_full_router'],None),('mean100','Mean prior',3.2,prior['development_mean_minus_full_router'],None)]:add(key,label,y,source['difference_pp'],*source['paired_parent_bootstrap95_pp'],time_key,'Full coverage; no matched full-coverage time recorded')
for key,label,y,time_key in [('refine_all','RF-all',2.2,'refine_all'),('fast_only','Fast-only',1.2,'fast_only')]:
 v=full[key];add(key,label,y,v['reference_minus_router_pp'],*v['paired_parent_bootstrap_95'],time_key,'Full coverage; cached paired interval')
bx.set(xlim=(-1.6,5.9),ylim=(.3,8.4),xticks=[0,2,4],xlabel='MAE difference\nfrom router (pp)');bx.set_yticks([v['y'] for v in rows]);bx.set_yticklabels([v['label'] for v in rows],ha='left')
for t in bx.get_yticklabels():t.set_x(-1.22)
bx.tick_params(axis='y',length=0,pad=0)
for v in rows:
 inside=v['lo']<=0<=v['hi'];bx.errorbar(v['difference_pp'],v['y'],xerr=[[v['difference_pp']-v['lo']],[v['hi']-v['difference_pp']]],fmt='o',ms=3.4,mfc='white' if inside else '#333333',mec='#333333',mew=.7,ecolor='#333333',elinewidth=.8,capsize=1.8,zorder=3);markers.append((bx,v['difference_pp'],v['y'],3.4,v['key']));v['interval_includes_zero']=inside
 bx.text(1.2,v['y'],'--' if v['time_ms_input'] is None else f'{v["time_ms_input"]:.2f}',transform=bx.get_yaxis_transform(),ha='center',va='center',fontsize=9.2,clip_on=False)
bx.axvline(0,color='.65',lw=.6,zorder=0);bx.text(-1.22,8.1,'75% coverage',transform=bx.get_yaxis_transform(),ha='left',va='center',fontstyle='italic',fontsize=9.2);bx.text(-1.22,5.1,'Full coverage',transform=bx.get_yaxis_transform(),ha='left',va='center',fontstyle='italic',fontsize=9.2);bx.text(1.2,8.1,'ms/input',transform=bx.get_yaxis_transform(),ha='center',va='center',fontsize=9.2);bx.text(-1.22,8.95,'(b)',transform=bx.get_yaxis_transform(),ha='left',va='bottom',fontsize=9.2,clip_on=False)
for a in [ax,bx]:a.spines[['top','right']].set_visible(False);a.tick_params(direction='out',labelsize=9.2,length=2.5,pad=3)
bx.spines['left'].set_visible(False);bx.tick_params(axis='y',length=0,pad=0)
fig.canvas.draw();renderer=fig.canvas.get_renderer();texts=[(f'{i}:{t.get_text()}',Text.get_window_extent(t,renderer)) for i,t in enumerate(fig.findobj(Text)) if t.get_visible() and t.get_text().strip()];collisions=[]
for i,(name,box) in enumerate(texts):
 for other,b in texts[i+1:]:
  if box.overlaps(b):collisions.append({'kind':'text-text','first':name,'second':other})
 for a,x,y,size,key in markers:
  point=a.transData.transform((x,y));rad=(size+.7)*fig.dpi/144;mb=Bbox.from_extents(point[0]-rad,point[1]-rad,point[0]+rad,point[1]+rad)
  if box.overlaps(mb):collisions.append({'kind':'text-marker','first':name,'second':key})
 for k,a in enumerate([ax,bx]):
  b=a.bbox;spines=[Bbox.from_extents(b.x0,b.y0-.2,b.x1,b.y0+.2)]
  if a.spines['left'].get_visible():spines.append(Bbox.from_extents(b.x0-.2,b.y0,b.x0+.2,b.y1))
  if any(box.overlaps(line) for line in spines):collisions.append({'kind':'text-axis','first':name,'second':k})
 if box.x0<0 or box.y0<0 or box.x1>fig.bbox.width or box.y1>fig.bbox.height:collisions.append({'kind':'figure-boundary','first':name})
report={'width_inches':7,'height_inches':2.2,'minimum_text_pdf_pt':9.2,'normal_text_pdf_pt':9.2,'font':'Helvetica','text_outlined':True,'font_size_note':'All labels 9.2 PDF points at source width 7 inches; final inclusion at kit text width remains at least 9 TeX points.','manual_label_collisions':collisions,'text_box_count':len(texts),'checked_plot_marker_count':len(markers),'no_legend':True,'paired_statistics_reused_without_recomputation':True,'right_group_label_correction':'Random and router use different accepted sets at 75%; only the median-prior row is case-matched.','missing_times':'No full-coverage calibrated-Fast or mean-prior timing is cached; the existing 4.62 ms calibration timing concerns 75% coverage and is not substituted.','paired_rows':rows,'end_labels':end_labels,'source_hashes':{n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in ['results/dense_test_routing/dense_curves.csv','results/dense_test_routing/provenance.json','results/public_routing_v1/paired_comparison.json','results/area_calibration_review/paired_area_comparisons.json']}}
(R/'research/expanded_evaluation_paper_2026_11_18/figure_specification.json' if O==R/'manuscript/figures' else O/'dense_figure_specification.json').write_text(json.dumps(report,indent=2)+'\n');fig.savefig(O/'public_refinement_analysis.png',dpi=300);fig.savefig(O/'public_refinement_analysis.svg');plt.close(fig)
s=O/'public_refinement_analysis.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');pdf=O/'public_refinement_analysis.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(pdf));reader=PdfReader(pdf);page=reader.pages[0];stream=ContentStream(page.get_contents(),reader);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations);stream.operations=[(args,op) for args,op in stream.operations if op not in [b'Tf',b'BT',b'ET']];page[NameObject('/Contents')]=stream;page['/Resources'].pop('/Font',None);writer=PdfWriter();writer.add_page(page)
with pdf.open('wb') as f:writer.write(f)
print(json.dumps({'collisions':collisions,'rows':len(rows),'text_boxes':len(texts)},indent=2))
