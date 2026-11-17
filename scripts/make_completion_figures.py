"""Native-raster public test examples and square-root reference scatter; outlined Helvetica."""
from pathlib import Path
import os,sys,json,argparse
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
import numpy as np,pandas as pd,joblib
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.lines import Line2D
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'experiments'));from run_public_routing import refine,predictions
args=argparse.ArgumentParser();args.add_argument('--outdir',type=Path,default=R/'manuscript/figures');opt=args.parse_args();O=opt.outdir;O.mkdir(parents=True,exist_ok=True)
D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');B=R/'results/public_routing_v1';t=pd.read_csv(B/'test_predictions.csv');t=t[t.policy=='error_router'].copy();font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc');plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.75})
def save(fig,name):
 fig.savefig(O/f'{name}.png',dpi=300);fig.savefig(O/f'{name}.svg');plt.close(fig);s=O/f'{name}.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');p=O/f'{name}.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(p));r=PdfReader(p);page=r.pages[0];cs=ContentStream(page.get_contents(),r);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in cs.operations);cs.operations=[(a,b) for a,b in cs.operations if b not in [b'BT',b'ET',b'Tf']];page[NameObject('/Contents')]=cs;page['/Resources'].pop('/Font',None);w=PdfWriter();w.add_page(page)
 with p.open('wb') as f:w.write(f)
fig=plt.figure(figsize=(3.3125,2.25));markers={'T':'o','R':'s','D':'^'}
for k,(name,col) in enumerate([('Fast','a0'),('RF','a1')]):
 ax=fig.add_axes([.18+k*.415,.365,.34,.5006]);ax.set_xscale('function',functions=(np.sqrt,np.square));ax.set_yscale('function',functions=(np.sqrt,np.square));ax.set(xlim=(0,64),ylim=(0,64),xticks=[0,4,16,64],yticks=[0,4,16,64]);ax.set_box_aspect(1)
 for action,marker in markers.items():
  q=t[t.action==action];ax.scatter(100*q.reference,100*q[col],marker=marker,s=16,facecolors='#444444' if action=='D' else 'none',edgecolors='black',linewidths=.75,alpha=.8,zorder=3)
 ax.plot([0,64],[0,64],color='.5',ls='--',lw=.75,zorder=1);ax.spines[['top','right']].set_visible(False);ax.set_title(name,fontsize=9.2,pad=4);ax.tick_params(labelsize=9.2,length=2,pad=2)
 if k:ax.tick_params(labelleft=False)
fig.text(.56,.195,'Reference area (%)',ha='center',va='center',fontsize=9.2);fig.text(.035,.61,'Estimated area (%)',rotation=90,ha='center',va='center',fontsize=9.2)
fig.legend(handles=[Line2D([],[],marker=m,ls='',color='black',mfc='#444444' if k=='Defer' else 'white',ms=4,mew=.75,label=k) for k,m in [('Accept','o'),('Refine','s'),('Defer','^')]],loc='lower center',bbox_to_anchor=(.55,.01),ncol=3,frameon=False,fontsize=9.2,handletextpad=.3,columnspacing=.8);save(fig,'reference_estimate_scatter')
# Cases remain post-hoc. Only the padded RF-help example changes to the next-ranked gain.
p=t.copy();p['e0_pp']=100*abs(p.a0-p.reference);p['e1_pp']=100*abs(p.a1-p.reference);p['gain_pp']=p.e0_pp-p.e1_pp
accepted=p[p.action=='T'].sort_values(['e0_pp','image']);a=accepted.iloc[len(accepted)//2];ref=p[p.action=='R'];ranked=ref.sort_values(['gain_pp','image'],ascending=[False,True]);low_padding=ranked[ranked.image.map(lambda n: (np.array(Image.open(D/n).convert('RGB')).max(2)<5).mean()<.05)];helped=low_padding.iloc[0];harmed=ref.sort_values(['gain_pp','image']).iloc[0]
assert helped.image=='images/boll_037_007.jpg' and helped.gain_pp>0 and harmed.gain_pp<0
cases=[dict(role=role,**row.to_dict()) for role,row in [('Accept',a),('RF helps',helped),('RF harms',harmed)]]
manifest=pd.read_csv(B/'manifest.csv').set_index('image');forest=joblib.load(B/'public_models.joblib')['segmenter'];fig=plt.figure(figsize=(7,1.4));details=[]
for i,c in enumerate(cases):
 im=Image.open(D/c['image']).convert('RGB');assert im.size==(500,500);gt=np.asarray(Image.open(D/manifest.loc[c['image'],'mask']))>0;small=im.resize((128,128),Image.Resampling.LANCZOS);fast=predictions(np.array(small))['brightness_saturation_exg'];fast=Image.fromarray(np.uint8(fast)*255).resize((500,500),Image.Resampling.NEAREST);a1,rf=refine(im,forest);assert abs(a1-c['a1'])<1e-12 and abs(gt.mean()-c['reference'])<1e-12
 start=.012+i*.334;group_width=.307;tile_width=.07;tile_height=tile_width*7/1.4
 for j,(image,label) in enumerate([(im,'RGB'),(gt,f'Reference\n{100*c["reference"]:.2f}%'),(fast,f'Fast\n{c["e0_pp"]:.2f} pp'),(rf,f'RF\n{c["e1_pp"]:.2f} pp')]):
  ax=fig.add_axes([start+j*.078,.39,tile_width,tile_height]);ax.imshow(image,cmap='gray',interpolation='none',resample=False);ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,fontsize=9.2,labelpad=3)
  for sp in ax.spines.values():sp.set_visible(True);sp.set_linewidth(.5);sp.set_edgecolor('.6')
 fig.text(start+group_width/2,.94,c['role'],ha='center',va='top',fontsize=9.2);fig.add_artist(Line2D([start,start+group_width],[.80,.80],transform=fig.transFigure,color='.55',lw=.75))
 details.append({'image':c['image'],'native_pixels':[500,500],'tile_width_inches':tile_width*7,'effective_dpi':500/(tile_width*7),'near_black_fraction':float((np.array(im).max(2)<5).mean())})
save(fig,'public_test_cases')
provenance={'cases':cases,'selection':'post-hoc: median-ranked Fast error among direct-accept cases; largest measured RF benefit among refined cases with under 5% near-black pixels (second-ranked overall); largest measured RF harm among refined cases retained because all harmed refined cases have release padding; RF for Accept is an offline counterfactual','changed_case':{'old':'images/boll_025_009.jpg','new':helped.image,'new_reference_pct':100*helped.reference,'new_fast_error_pp':helped.e0_pp,'new_rf_error_pp':helped.e1_pp,'reason':'next-ranked benefit case; near-black release padding decreases from about 37% to about 3%; no crop or denominator changes'},'native_raster_audit':details}
(R/'results/completion_review/qualitative_cases.json' if O==R/'manuscript/figures' else O/'qualitative_cases.json').write_text(json.dumps(provenance,indent=2)+'\n')
(R/'results/completion_review/figure_specifications.json' if O==R/'manuscript/figures' else O/'completion_figure_specifications.json').write_text(json.dumps({'font':'Helvetica','minimum_text_pdf_pt':9.2,'text_outlined':True,'source':'frozen 40-image public test set','scatter_width_inches':3.3125,'scatter_axes':'sqrt on both axes, identical 0–64% limits, square panels','strip_width_inches':7,'native_tile_pixels':500,'minimum_embedded_tile_dpi':500/.49,'no_ground_truth_in_router':True,'strip_selection':'post-hoc; see qualitative_cases.json'},indent=2)+'\n')
print(json.dumps(provenance['changed_case'],indent=2))
