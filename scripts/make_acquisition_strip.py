"""Four native RGB centre crops selected by within-folder median full-image brightness."""
from pathlib import Path
import os,argparse,json,hashlib
from concurrent.futures import ThreadPoolExecutor,as_completed
os.environ['MPLCONFIGDIR']='/private/tmp/agriai-mpl'
from PIL import Image,ImageStat
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from pypdf import PdfReader,PdfWriter
from pypdf.generic import ContentStream,NameObject
R=Path(__file__).resolve().parents[1]
a=argparse.ArgumentParser();a.add_argument('--outdir',type=Path,required=True);a.add_argument('--root',type=Path,default=Path('/Volumes/T9/ICML'));opt=a.parse_args();O=opt.outdir;O.mkdir(parents=True,exist_ok=True)
ids=pd.read_csv(R/'output/full_benchmark/sample_ids.csv');pre=sorted(ids[ids.folder_stage=='pre'].folder.unique())[:2];post=sorted(ids[ids.folder_stage=='post'].folder.unique())[:2];folders=list(pre)+list(post)
cache=O/'brightness_candidates.csv'
if cache.exists():rows=pd.read_csv(cache).to_dict('records')
else:
 paths=[]
 for folder in folders:
  paths.extend(sorted(p for p in (opt.root/folder).iterdir() if p.is_file() and not p.name.startswith('._') and p.suffix.lower() in ['.jpg','.jpeg','.png','.tif','.tiff']))
 def measure(p):
  with Image.open(p) as im:
   rgb=im.convert('RGB');mean=sum(ImageStat.Stat(rgb).mean)/3
  return {'folder':p.parent.name,'relative_path':p.relative_to(opt.root).as_posix(),'mean_rgb_brightness_0_255':mean}
 rows=[]
 with ThreadPoolExecutor(max_workers=4) as pool:
  futures=[pool.submit(measure,p) for p in paths]
  for f in as_completed(futures):
   rows.append(f.result())
   if len(rows)%100==0:print(f'Measured {len(rows)}/{len(paths)} full-resolution images',flush=True)
 pd.DataFrame(rows).sort_values(['folder','relative_path']).to_csv(cache,index=False)
t=pd.DataFrame(rows);records=[];images=[]
for i,folder in enumerate(folders):
 q=t[t.folder==folder].sort_values(['mean_rgb_brightness_0_255','relative_path']);row=q.iloc[(len(q)-1)//2];path=opt.root/row.relative_path
 with Image.open(path) as im:
  rgb=im.convert('RGB');w,h=rgb.size;side=min(512,w,h);x=(w-side)//2;y=(h-side)//2;box=(x,y,x+side,y+side);crop=rgb.crop(box)
 output=O/f'audit_crop_{i+1}.png';crop.save(output);images.append(crop);records.append({'folder':folder,'folder_label':'Pre folder' if i<2 else 'Post folder','relative_path':row.relative_path,'file_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'candidate_count':len(q),'zero_based_median_rank':(len(q)-1)//2,'mean_rgb_brightness_0_255':row.mean_rgb_brightness_0_255,'crop_xyxy':box,'crop_pixels':list(crop.size),'crop_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),'print_width_inches':3.3125*.22,'effective_dpi':side/(3.3125*.22)})
font_manager.fontManager.addfont('/System/Library/Fonts/Helvetica.ttc');plt.rcParams.update({'font.family':'Helvetica','font.size':9.2,'svg.fonttype':'path'})
fig=plt.figure(figsize=(3.3125,1.1))
for i,(im,record) in enumerate(zip(images,records)):
 ax=fig.add_axes([.02+i*.247,.23,.22,.22*3.3125/1.1]);ax.imshow(im,interpolation='none',resample=False);ax.set_xticks([]);ax.set_yticks([]);ax.set_xlabel(record['folder_label'],labelpad=3,fontsize=9.2)
 for sp in ax.spines.values():sp.set_linewidth(.5);sp.set_color('.6')
fig.savefig(O/'uav_acquisition_strip.png',dpi=300);fig.savefig(O/'uav_acquisition_strip.svg');plt.close(fig)
s=O/'uav_acquisition_strip.svg';s.write_text('\n'.join(x.rstrip() for x in s.read_text().splitlines())+'\n');pdf=O/'uav_acquisition_strip.pdf';renderPDF.drawToFile(svg2rlg(str(s)),str(pdf));reader=PdfReader(pdf);page=reader.pages[0];stream=ContentStream(page.get_contents(),reader);assert not any(op in [b'Tj',b'TJ',b"'",b'"'] for _,op in stream.operations);stream.operations=[(args,op) for args,op in stream.operations if op not in [b'Tf',b'BT',b'ET']];page[NameObject('/Contents')]=stream;page['/Resources'].pop('/Font',None);writer=PdfWriter();writer.add_page(page)
with pdf.open('wb') as f:writer.write(f)
report={'selection_rule':'Use both lexicographically ordered pre folders and the first two lexicographically ordered post folders. Within each folder enumerate all non-sidecar RGB image files, rank by full-resolution mean of the three RGB channel means (0–255); break ties by relative filename; choose the lower median image at zero-based rank (n−1)//2. Display its native central 512×512 crop without resizing. No outcomes, masks, treatment claims or hand-picked image content enter selection.','folder_scope':'All actual image paths in each chosen folder; cross-folder duplicates are not removed from within-folder candidate sets.','width_inches':3.3125,'height_inches':1.1,'font':'Helvetica','minimum_text_pdf_pt':9.2,'text_outlined':True,'examples':records}
(O/'acquisition_strip_selection.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
