"""Test-only routing figure from frozen predictions; outlined Helvetica, native-size export."""
from pathlib import Path
import os,json,argparse
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--outdir',type=Path,default=R/'manuscript/figures');opt=a.parse_args();O=opt.outdir;O.mkdir(parents=True,exist_ok=True)
D=R/'results/dense_test_routing';r=pd.read_csv(D/'dense_curves.csv');p=pd.read_csv(D/'compute_operating_points.csv').set_index('policy')
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc')
plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.75,'xtick.major.width':.75,'ytick.major.width':.75})
fig=plt.figure(figsize=(7,2.3));ax=fig.add_axes([.075,.36,.365,.47]);bx=fig.add_axes([.575,.36,.405,.47])
for name in ['disagreement','fast_priority','constant_R']:
 t=r[r.policy==name];ax.plot(100*t.coverage,t.mae_pp,color='.7',lw=.75,zorder=1)
styles={'random_median':('Random','#93521F','-.','o'),'error_router':('Router','#006B70','-','s'),'median_prior':('Median prior','#444444',(0,(5,1,1,1)),'D'),'calibrated_fast':('Calibrated Fast','#222222',(0,(6,2)),'^'),'oracle':('Oracle*','#000000',':','x')}
for name,(label,col,ls,mark) in styles.items():
 t=r[r.policy==name];x=100*t.coverage.to_numpy();y=t.mae_pp.to_numpy()
 if name in ['random_median','error_router']:ax.fill_between(x,t.lo.to_numpy(),t.hi.to_numpy(),color=col,alpha=.13 if name=='random_median' else .20,lw=0,zorder=2)
 ax.plot(x,y,label=label,color=col,ls=ls,lw=.9,marker=mark,markevery=[9,19,29,39],ms=3.4,mfc='white',mew=.75,zorder=3)
ax.axvline(75,lw=.75,color='.65',ls=':',zorder=0)
for key,col in [('fast_only','#555555'),('refine_all','#93521F')]:ax.plot([98,102],[p.loc[key,'area_mae_pp']]*2,color=col,lw=1.3,clip_on=False)
ax.set(xlim=(0,103),ylim=(0,12),xticks=[0,25,50,75,100],yticks=[0,4,8,12],xlabel='Automated coverage (%)',ylabel='Area MAE (pp)');ax.set_title('Test risk–coverage',fontsize=9.2,pad=6)
# Fixed data-coordinate label positions; straight leaders, collision audit below.
labels={'fast_only':('Fast only',(4.1,9.1),'o','#555555'),'refine_all':('RF all',(130,8.9),'s','#93521F'),'random_routing':('Random seed',(101,3.25),'o','#93521F'),'clipping_rule':('Clipping',(28,9.7),'v','#555555'),'disagreement_only':('Disagree',(107,5.15),'v','#555555'),'fast_error_only':('Fast-priority',(13,6.6),'^','#6F558A'),'constant_refiner_joint':('Constant-R',(11.5,3.05),'D','#222222'),'error_router':('Router',(31,1.95),'s','#006B70'),'median_prior':('Median prior',(3.7,1.65),'D','#444444'),'calibrated_fast':('Calibrated Fast',(5,5.2),'^','#222222')}
tim=pd.concat([pd.read_csv(R/'results/area_calibration_review/timing_summary.csv'),pd.read_csv(R/'results/completion_review/prior_timing_summary.csv')]).set_index('policy');annotations=[];points=[]
for key,(label,pos,marker,col) in labels.items():
 row=p.loc[key];x=row.ms_per_input;y=row.area_mae_pp;q=tim.loc[key];bx.errorbar(x,y,xerr=[[x-q.q25_ms],[q.q75_ms-x]],fmt='none',ecolor=col,elinewidth=.75,capsize=1.5)
 bx.plot(x,y,marker=marker,ms=4,mfc='white' if key in ['fast_only','refine_all'] else col,mec=col,mew=.75,ls='none');points.append((key,x,y))
 annotations.append((key,bx.annotate(label,xy=(x,y),xytext=pos,textcoords='data',fontsize=9.2,ha='center',va='center',arrowprops=dict(arrowstyle='-',color=col,lw=.75,shrinkA=2,shrinkB=3))))
bx.set_xscale('log');bx.set(xlim=(1.8,240),ylim=(1,10.7),xticks=[3,10,30,100],yticks=[2,4,6,8,10],xlabel='Time (ms/input, log scale)',ylabel='Area MAE (pp)');bx.set_xticklabels(['3','10','30','100']);bx.minorticks_off();bx.set_title('Test error–compute',fontsize=9.2,pad=6)
for a in [ax,bx]:a.spines[['top','right']].set_visible(False);a.tick_params(labelsize=9.2,length=2.5,pad=2)
h,l=ax.get_legend_handles_labels();h.append(Line2D([],[],color='.7',lw=.75));l.append('Other controls')
legend=fig.legend(h,l,loc='lower center',bbox_to_anchor=(.5,.015),ncol=6,frameon=False,fontsize=9.2,handlelength=1.8,columnspacing=.8,handletextpad=.4)
fig.canvas.draw();renderer=fig.canvas.get_renderer()
# Text-only extents omit leader lines, unlike Annotation.get_window_extent().
from matplotlib.text import Text
boxes={key:Text.get_window_extent(a,renderer).expanded(1.02,1.08) for key,a in annotations};collisions=[]
for i,(key,b) in enumerate(boxes.items()):
 for k,c in list(boxes.items())[i+1:]:
  if b.overlaps(c):collisions.append([key,k])
 for k,x,y in points:
  pt=bx.transData.transform((x,y))
  if b.padded(3).contains(*pt):collisions.append([key,'marker:'+k])
 if not (bx.bbox.contains(b.x0,b.y0) and bx.bbox.contains(b.x1,b.y1)):collisions.append([key,'axes_boundary'])
report={'width_inches':7,'height_inches':2.3,'minimum_text_pdf_pt':9.2,'font':'Helvetica','text_outlined':True,'min_stroke_pt':.75,'manual_label_collisions':collisions,'caption_scope':'Both panels fixed public test set; random central assignment range clipped at 12 pp; router conditional parent-bootstrap band; matched-selector priors; raw-pair oracle unattainable'}
(D/'figure_specification.json' if O==R/'manuscript/figures' else O/'dense_figure_specification.json').write_text(json.dumps(report,indent=2)+'\n')
fig.savefig(O/'public_refinement_analysis.png',dpi=300);fig.savefig(O/'public_refinement_analysis.svg');plt.close(fig)
s=O/'public_refinement_analysis.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');pdf=O/'public_refinement_analysis.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(pdf));reader=PdfReader(pdf);page=reader.pages[0];stream=ContentStream(page.get_contents(),reader);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations);stream.operations=[(args,op) for args,op in stream.operations if op not in [b'Tf',b'BT',b'ET']];page[NameObject('/Contents')]=stream;page['/Resources'].pop('/Font',None);writer=PdfWriter();writer.add_page(page)
with pdf.open('wb') as f:writer.write(f)
print(json.dumps(report,indent=2))
