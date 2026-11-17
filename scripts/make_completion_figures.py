"""Reference-backed figures from frozen public test predictions, with outlined Helvetica."""
from pathlib import Path
import os,sys,json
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
O=R/'manuscript/figures';D=Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1');B=R/'results/public_routing_v1';t=pd.read_csv(B/'test_predictions.csv');t=t[t.policy=='error_router'];font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc');plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path','axes.linewidth':.6})
def save(fig,name):
 fig.savefig(O/f'{name}.png',dpi=300);fig.savefig(O/f'{name}.svg');plt.close(fig);s=O/f'{name}.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');p=O/f'{name}.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(p));r=PdfReader(p);page=r.pages[0];cs=ContentStream(page.get_contents(),r);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in cs.operations);cs.operations=[(a,b) for a,b in cs.operations if b not in [b'BT',b'ET',b'Tf']];page[NameObject('/Contents')]=cs;page['/Resources'].pop('/Font',None);w=PdfWriter();w.add_page(page)
 with p.open('wb') as f:w.write(f)
fig,ax=plt.subplots(figsize=(3.3125,2.35));markers={'T':'o','R':'s','D':'^'}
for action,marker in markers.items():
 q=t[t.action==action];ax.scatter(100*q.reference,100*q.a0,marker=marker,s=17,facecolors='none',edgecolors='black',linewidths=.6);ax.scatter(100*q.reference,100*q.a1,marker=marker,s=17,facecolors='#666666',edgecolors='black',linewidths=.5)
ax.plot([0,42],[0,42],color='black',ls='--',lw=.7);ax.set(xlim=(0,42),ylim=(0,60),xlabel='Reference area (%)',ylabel='Estimated area (%)');ax.spines[['top','right']].set_visible(False);ax.set_title('Fast: open; RF: filled',fontsize=9.2,pad=5);ax.legend(handles=[Line2D([],[],marker=m,ls='',color='black',mfc='white',ms=4,label=k) for k,m in [('Accept','o'),('Refine','s'),('Defer','^')]],loc='upper left',frameon=False,fontsize=9.2,handletextpad=.3);fig.subplots_adjust(left=.21,right=.97,bottom=.23,top=.86);save(fig,'reference_estimate_scatter')
cases=json.loads((R/'results/completion_review/qualitative_cases.json').read_text())['cases'];manifest=pd.read_csv(B/'manifest.csv').set_index('image');forest=joblib.load(B/'public_models.joblib')['segmenter'];fig,axes=plt.subplots(1,12,figsize=(7,1.25))
for i,c in enumerate(cases):
 im=Image.open(D/c['image']).convert('RGB');gt=np.asarray(Image.open(D/manifest.loc[c['image'],'mask']))>0;small=im.resize((128,128),Image.Resampling.LANCZOS);fast=predictions(np.array(small))['brightness_saturation_exg'];fast=Image.fromarray(np.uint8(fast)*255).resize((500,500),Image.Resampling.NEAREST);a1,rf=refine(im,forest);assert abs(a1-c['a1'])<1e-12 and abs(gt.mean()-c['reference'])<1e-12
 for j,(image,label) in enumerate([(im,'RGB'),(gt,'Ref.'),(fast,f'Fast\n{c["e0_pp"]:.2f} pp'),(rf,f'RF\n{c["e1_pp"]:.2f} pp')]):
  ax=axes[4*i+j];ax.imshow(image,cmap='gray',interpolation='nearest');ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(label,fontsize=9.2,labelpad=2)
  for sp in ax.spines.values():sp.set_visible(False)
 fig.text((i+.5)/3,.94,c['role'],ha='center',va='top',fontsize=9.2)
fig.subplots_adjust(left=.01,right=.99,bottom=.29,top=.79,wspace=.08);save(fig,'public_test_cases')
(R/'results/completion_review/figure_specifications.json').write_text(json.dumps({'font':'Helvetica','minimum_text_pdf_pt':9.2,'text_outlined':True,'source':'frozen 40-image public test set','scatter_width_inches':3.3125,'strip_width_inches':7,'no_ground_truth_in_router':True,'strip_selection':'post-hoc reference-based examples; see qualitative_cases.json'},indent=2)+'\n')
