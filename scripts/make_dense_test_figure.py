"""Matched policy encodings and empirical compute frontier from unchanged cached results."""
from pathlib import Path
import os,json,argparse,hashlib
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from matplotlib.text import Text
from matplotlib.transforms import Bbox
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--outdir',type=Path,default=R/'manuscript/figures');opt=a.parse_args();O=opt.outdir;O.mkdir(parents=True,exist_ok=True)
D=R/'results/dense_test_routing';r=pd.read_csv(D/'dense_curves.csv');p=pd.read_csv(D/'compute_operating_points.csv').set_index('policy')
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc')
plt.rcParams.update({'font.family':'Helvetica','font.size':8,'svg.fonttype':'path','axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6})
fig=plt.figure(figsize=(7,2.2),dpi=150);ax=fig.add_axes([.065,.36,.395,.50]);bx=fig.add_axes([.555,.36,.420,.50])
styles={'random_median':('Random','#93521F','-.','o'),'error_router':('Router','#006B70','-','s'),'median_prior':('Median prior','#444444',(0,(5,1,1,1)),'D'),'calibrated_fast':('Calibrated Fast','#222222',(0,(6,2)),'^'),'oracle':('Oracle*','#000000',':','x')}
marker_records=[]
def remember(axis,x,y,size,label):
 for xx,yy in zip(np.atleast_1d(x),np.atleast_1d(y)):
  if axis.get_xlim()[0]<=xx<=axis.get_xlim()[1] and axis.get_ylim()[0]<=yy<=axis.get_ylim()[1]:marker_records.append((axis,float(xx),float(yy),size,label))
for name in ['disagreement','fast_priority','constant_R']:
 t=r[r.policy==name];ax.plot(100*t.coverage,t.mae_pp,color='.75',lw=.6,zorder=1)
ax.set(xlim=(0,103),ylim=(0,12),xticks=[0,25,50,75,100],yticks=[0,4,8,12],xlabel='Automated coverage (%)',ylabel='Area MAE (pp)')
for name,(label,col,ls,mark) in styles.items():
 t=r[r.policy==name];x=100*t.coverage.to_numpy();y=t.mae_pp.to_numpy()
 if name in ['random_median','error_router']:ax.fill_between(x,t.lo.to_numpy(),t.hi.to_numpy(),color=col,alpha=.13 if name=='random_median' else .20,lw=0,zorder=2)
 ax.plot(x,y,label=label,color=col,ls=ls,lw=1,marker=mark,markevery=[9,19,29,39],ms=3.5,mfc=col,mew=.65,zorder=3);remember(ax,x[[9,19,29,39]],y[[9,19,29,39]],3.5,label)
ax.axvline(75,lw=.6,color='.65',ls=':',zorder=0)
for key,col in [('fast_only','#555555'),('refine_all','#93521F')]:ax.plot([98,102],[p.loc[key,'area_mae_pp']]*2,color=col,lw=1.2,clip_on=False)
# Same colour, shape and fill for the four common policies in both panels.
common={'random_routing':'random_median','error_router':'error_router','median_prior':'median_prior','calibrated_fast':'calibrated_fast'}
other={'disagreement_only','fast_error_only','constant_refiner_joint'}
standalone={'fast_only':('Fast only','o','#555555'),'refine_all':('RF all','s','#93521F'),'clipping_rule':('Clipping','v','#555555')}
bx.set_xscale('log');bx.set(xlim=(1.8,350),ylim=(0,12),xticks=[3,10,30,100],yticks=[0,4,8,12],xlabel='Time (ms/input, log scale)');bx.set_xticklabels(['3','10','30','100']);bx.minorticks_off()
ordered=p.sort_values('ms_per_input');front_y=np.minimum.accumulate(ordered.area_mae_pp.to_numpy());bx.step(ordered.ms_per_input,front_y,where='post',color='.7',lw=.6,zorder=0)
tim=pd.concat([pd.read_csv(R/'results/area_calibration_review/timing_summary.csv'),pd.read_csv(R/'results/completion_review/prior_timing_summary.csv')]).set_index('policy')
point_styles={}
for key,row in p.iterrows():
 if key in common:
  label,col,_,marker=styles[common[key]];size=3.5
 elif key in other:label='Other controls';col='.75';marker='o';size=2.8
 else:label,marker,col=standalone[key];size=3.5
 fill='white' if key in ['fast_only','refine_all'] else col;x=row.ms_per_input;y=row.area_mae_pp;q=tim.loc[key]
 bx.errorbar(x,y,xerr=[[x-q.q25_ms],[q.q75_ms-x]],fmt='none',ecolor=col,elinewidth=.65,capsize=1.3,zorder=2)
 bx.plot(x,y,marker=marker,ms=size,mfc=fill,mec=col,mew=.65,ls='none',zorder=4);remember(bx,x,y,size,key);point_styles[key]={'colour':col,'marker':marker,'fill':fill}
 if key in standalone:bx.annotate(label,xy=(x,y),xytext=(5,0),textcoords='offset points',ha='left',va='center',fontsize=8,bbox=dict(facecolor='white',edgecolor='none',pad=.25))
for i,a in enumerate([ax,bx]):
 a.spines[['top','right']].set_visible(False);a.tick_params(direction='out',labelsize=8,length=2.5,pad=3);a.text(0,1.045,'(a)' if i==0 else '(b)',transform=a.transAxes,ha='left',va='bottom',fontweight='normal')
h,l=ax.get_legend_handles_labels();h.append(Line2D([],[],color='.75',lw=.6,marker='o',ms=2.8,mfc='.75',mew=.65));l.append('Other controls')
legend=fig.legend(h,l,loc='lower center',bbox_to_anchor=(.5,.015),ncol=6,frameon=False,fontsize=8,handlelength=1.9,columnspacing=1,handletextpad=.45)
fig.canvas.draw();renderer=fig.canvas.get_renderer();texts=[]
for i,t in enumerate(fig.findobj(Text)):
 if t.get_visible() and t.get_text().strip():
  box=Text.get_window_extent(t,renderer);texts.append((f'{i}:{t.get_text()}',box))
collisions=[]
for i,(name,box) in enumerate(texts):
 for other_name,other_box in texts[i+1:]:
  if box.overlaps(other_box):collisions.append({'kind':'text-text','first':name,'second':other_name})
 for axis,x,y,size,label in marker_records:
  center=axis.transData.transform((x,y));rad=.5*(size+.65)*fig.dpi/72;mb=Bbox.from_extents(center[0]-rad,center[1]-rad,center[0]+rad,center[1]+rad)
  if box.overlaps(mb):collisions.append({'kind':'text-marker','first':name,'second':label})
 for k,axis in enumerate([ax,bx]):
  # Check actual visible axes, not removed top/right spines.
  b=axis.bbox;lines=[Bbox.from_extents(b.x0-.3,b.y0,b.x0+.3,b.y1),Bbox.from_extents(b.x0,b.y0-.3,b.x1,b.y0+.3)]
  if any(box.overlaps(line) for line in lines):collisions.append({'kind':'text-axis','first':name,'second':k})
 # Legend symbol bounding boxes (middle marker in the legend handle).
 for handle,label in zip(legend.legend_handles,l):
  if handle.get_marker() in ['',None,'None']:continue
  xx=np.asarray(handle.get_xdata());yy=np.asarray(handle.get_ydata());center=handle.get_transform().transform((xx[len(xx)//2],yy[len(yy)//2]));rad=.5*handle.get_markersize()*fig.dpi/72;mb=Bbox.from_extents(center[0]-rad,center[1]-rad,center[0]+rad,center[1]+rad)
  if box.overlaps(mb):collisions.append({'kind':'text-legend-marker','first':name,'second':label})
report={'width_inches':7,'height_inches':2.2,'minimum_text_pdf_pt':8,'font':'Helvetica','text_outlined':True,'font_size_note':'8 pt explicitly requested by author; author-kit guidance is 9 pt','main_line_pt':1,'other_control_line_pt':.6,'same_y_limits':[0,12],'same_y_ticks':[0,4,8,12],'text_box_count':len(texts),'checked_plot_marker_count':len(marker_records),'manual_label_collisions':collisions,'one_shared_legend':True,'point_encodings':point_styles,'right_point_random_seed':20261116,'pareto_steps':[{'ms_input':float(x),'mae_pp':float(y)} for x,y in zip(ordered.ms_per_input,front_y)],'pareto_scope':'descriptive lower envelope across plotted points; coverage differs, no dominance claim across coverage','source_hashes':{n:hashlib.sha256((D/n).read_bytes()).hexdigest() for n in ['dense_curves.csv','compute_operating_points.csv']}}
(D/'figure_specification.json' if O==R/'manuscript/figures' else O/'dense_figure_specification.json').write_text(json.dumps(report,indent=2)+'\n')
fig.savefig(O/'public_refinement_analysis.png',dpi=300);fig.savefig(O/'public_refinement_analysis.svg');plt.close(fig)
s=O/'public_refinement_analysis.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');pdf=O/'public_refinement_analysis.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(pdf));reader=PdfReader(pdf);page=reader.pages[0];stream=ContentStream(page.get_contents(),reader);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations);stream.operations=[(args,op) for args,op in stream.operations if op not in [b'Tf',b'BT',b'ET']];page[NameObject('/Contents')]=stream;page['/Resources'].pop('/Font',None);writer=PdfWriter();writer.add_page(page)
with pdf.open('wb') as f:writer.write(f)
print(json.dumps({'text_boxes':len(texts),'plot_markers':len(marker_records),'collisions':collisions},indent=2))
