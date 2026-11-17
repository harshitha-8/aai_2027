"""Two-panel, test-only routing figure; Helvetica glyph outlines in SVG/PDF."""
from pathlib import Path
import os,json
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
R=Path(__file__).resolve().parents[1];O=R/'manuscript/figures';D=R/'results/dense_test_routing';r=pd.read_csv(D/'dense_curves.csv');p=pd.read_csv(D/'compute_operating_points.csv').set_index('policy')
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc')
plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.6,'xtick.major.width':.6,'ytick.major.width':.6})
fig=plt.figure(figsize=(7,2.7));ax=fig.add_axes([.075,.31,.39,.55]);bx=fig.add_axes([.60,.31,.38,.55])
styles={'random_median':('Random','#93521F','-.','o',9.3),'disagreement':('Disagree','#555555','-','v',7.9),'fast_priority':('Fast-priority','#6F558A',(0,(4,2)),'^',6.5),'constant_R':('Constant-R','#222222',(0,(2,2)),'D',5.1),'error_router':('Router','#006B70','-','s',3.7),'median_prior':('Median prior','#444444',(0,(5,1,1,1)),'*',10),'calibrated_fast':('Calibrated Fast','#000000',(0,(6,2)),'P',11),'oracle':('Oracle*','#000000',':','x',2.3)}
for name,(label,col,ls,mark,ylab) in styles.items():
 t=r[r.policy==name];x=100*t.coverage.to_numpy();y=t.mae_pp.to_numpy()
 if name in ['random_median','error_router']:ax.fill_between(x,t.lo.to_numpy(),t.hi.to_numpy(),color=col,alpha=.12 if name=='random_median' else .24,lw=.5)
 ax.plot(x,y,label=label,color=col,ls=ls,lw=.8 if name=='disagreement' else 1,marker=mark,markevery=[9,19,29,39],ms=3.5,mfc='white',mew=.7)
ax.axvline(75,lw=.6,color='.65',ls=':');ax.spines['bottom'].set_bounds(0,100)
for key,col in [('fast_only','#555555'),('refine_all','#93521F')]:ax.plot([98.5,101.5],[p.loc[key,'area_mae_pp']]*2,color=col,lw=1.5)
ax.set(xlim=(0,103),ylim=(0,18),xticks=[0,25,50,75,100],yticks=[0,5,10,15],xlabel='Automated coverage (%)',ylabel='Area MAE (pp)');ax.set_title('Test risk–coverage',fontsize=9.2,pad=6)
labels={'fast_only':('Fast only',(3.8,8.6),'o','#555555'),'refine_all':('RF all',(70,6.9),'s','#93521F'),'random_routing':('Random seed',(14,4.6),'o','#93521F'),'clipping_rule':('Clipping',(42,8.6),'v','#555555'),'disagreement_only':('Disagree',(73,5.8),'v','#555555'),'fast_error_only':('Fast-priority',(10,6.0),'^','#6F558A'),'constant_refiner_joint':('Constant-R',(5.5,3.0),'D','#222222'),'error_router':('Router',(35,2.4),'s','#006B70'),'median_prior':('Median prior',(4.4,2.4),'*','#444444'),'calibrated_fast':('Calibrated Fast',(5,5.6),'P','#000000')}
for key,(label,pos,marker,col) in labels.items():
 row=p.loc[key];x=row.ms_per_input;y=row.area_mae_pp;tim=pd.concat([pd.read_csv(R/'results/area_calibration_review/timing_summary.csv'),pd.read_csv(R/'results/completion_review/prior_timing_summary.csv')]).set_index('policy').loc[key];bx.errorbar(x,y,xerr=[[x-tim.q25_ms],[tim.q75_ms-x]],fmt='none',ecolor=col,elinewidth=.6,capsize=1.5);hollow=key in ['fast_only','refine_all']
 bx.plot(x,y,marker=marker,ms=4,mfc='white' if hollow else col,mec=col,mew=.8,ls='none')
 bx.annotate(label,xy=(x,y),xytext=pos,textcoords='data',fontsize=9.2,ha='center',va='center',arrowprops=dict(arrowstyle='-',color=col,lw=.5))
bx.set_xscale('log');bx.set(xlim=(1.9,175),ylim=(2,9.3),xticks=[3,10,30,100],xlabel='Time (ms/input, log scale)',ylabel='Area MAE (pp)');bx.set_xticklabels(['3','10','30','100']);bx.minorticks_off();bx.set_title('Test error–compute',fontsize=9.2,pad=6)
for a in [ax,bx]:a.spines[['top','right']].set_visible(False);a.tick_params(labelsize=9.2,length=2.5)
fig.legend(*ax.get_legend_handles_labels(),loc='lower center',bbox_to_anchor=(.5,.01),ncol=4,frameon=False,fontsize=9.2,handlelength=2,columnspacing=1.2)
fig.savefig(O/'public_refinement_analysis.png',dpi=300)
fig.savefig(O/'public_refinement_analysis.svg')
svg=O/'public_refinement_analysis.svg';svg.write_text('\n'.join(x.rstrip() for x in svg.read_text().splitlines())+'\n')
plt.close(fig)
drawing=svg2rlg(str(O/'public_refinement_analysis.svg'));renderPDF.drawToFile(drawing,str(O/'public_refinement_analysis.pdf'))
# svg2rlg adds an unused default font; remove it after asserting every glyph is a path.
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
pdf=O/'public_refinement_analysis.pdf';reader=PdfReader(pdf);page=reader.pages[0];stream=ContentStream(page.get_contents(),reader)
assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations)
stream.operations=[(args,op) for args,op in stream.operations if op not in [b'Tf',b'BT',b'ET']]
page[NameObject('/Contents')]=stream
page['/Resources'].pop('/Font',None)
writer=PdfWriter();writer.add_page(page)
with pdf.open('wb') as f:writer.write(f)
(D/'figure_specification.json').write_text(json.dumps({'width_inches':7,'height_inches':2.7,'minimum_text_pdf_pt':9.2,'font':'Helvetica','text_outlined':True,'min_stroke_pt':.5,'caption_scope':'Both panels frozen 40-image test set; bands pointwise, assignment variability differs from parent-bootstrap uncertainty; compute markers use five-block randomized-order timing medians/IQRs; oracle unattainable'},indent=2)+'\n')
