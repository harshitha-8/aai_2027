"""Fetch the 50-image, polygon-labelled public cotton validation set via ZIP ranges.
Source: Figshare 19665096.v1, file 34923654; CC BY 4.0.
No full 591 MB archive is required. Raw images/masks stay outside the repository.
"""
import argparse,io,json,urllib.request,zipfile,hashlib,csv,re
from pathlib import Path
from PIL import Image,ImageDraw
URL='https://ndownloader.figshare.com/files/34923654';SIZE=590883517
class RangeZip(io.RawIOBase):
 def __init__(self):self.pos=0;self.transferred=0;self.cache=[]
 def seekable(self):return True
 def readable(self):return True
 def tell(self):return self.pos
 def seek(self,o,w=0):self.pos=o if w==0 else (self.pos+o if w==1 else SIZE+o);return self.pos
 def fetch(self,start,n):
  end=start+n-1
  req=urllib.request.Request(URL+'?range_start='+str(start),headers={'Range':f'bytes={start}-{end}'})
  with urllib.request.urlopen(req,timeout=60) as f:
   if f.status!=206 or not f.headers.get('Content-Range','').startswith(f'bytes {start}-{end}/'):raise RuntimeError('Server failed bounded-range check')
   b=f.read(n+1)
  if len(b)!=n:raise RuntimeError('Range length mismatch')
  self.transferred+=n;return b
 def read(self,n=-1):
  n=min(SIZE-self.pos,n if n>=0 else SIZE-self.pos)
  if n<=0:return b''
  for start,b in self.cache:
   if start<=self.pos and self.pos+n<=start+len(b):
    out=b[self.pos-start:self.pos-start+n];self.pos+=n;return out
  b=self.fetch(self.pos,n);self.cache.append((self.pos,b));self.pos+=n;return b

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);a=ap.parse_args()
 a.out.mkdir(parents=True,exist_ok=True);r=RangeZip();z=zipfile.ZipFile(r)
 anno_name='boll dataset/mask_data/val/boll_cropped_mask_val.json'
 anno_bytes=z.read(anno_name);entries=json.loads(anno_bytes)
 if len(entries)!=50:raise RuntimeError('Validation release changed: expected 50 entries')
 infos=[]
 for row in entries.values():
  matches=[f for f in z.infolist() if f.filename.startswith('boll dataset/mask_data/val/') and Path(f.filename).name==row['filename']]
  if len(matches)!=1:raise RuntimeError('Ambiguous image path: '+row['filename'])
  infos.append(matches[0])
 start=min(f.header_offset for f in infos)
 end=min(SIZE,max(f.header_offset+30+len(f.filename.encode())+len(f.extra)+f.compress_size+4096 for f in infos))
 if end-start>12_000_000:raise RuntimeError('Subset span exceeded 12 MB budget')
 r.cache.append((start,r.fetch(start,end-start)))
 (a.out/'images').mkdir(exist_ok=True);(a.out/'masks').mkdir(exist_ok=True)
 (a.out/'boll_cropped_mask_val.json').write_bytes(anno_bytes)
 rows=[]
 for inf,row in zip(infos,entries.values()):
  data=z.read(inf);p=a.out/'images'/row['filename'];p.write_bytes(data)
  with Image.open(p) as im:w,h=im.size
  mask=Image.new('L',(w,h));draw=ImageDraw.Draw(mask)
  regions=row['regions'].values() if isinstance(row['regions'],dict) else row['regions']
  count=0
  for reg in regions:
   shape=reg['shape_attributes'];kind=reg.get('region_attributes',{}).get('class')
   if shape.get('name')!='polygon' or kind!='boll':raise RuntimeError('Unexpected annotation semantics')
   pts=list(zip(shape['all_points_x'],shape['all_points_y']))
   if len(pts)<3:raise RuntimeError('Degenerate polygon')
   draw.polygon(pts,fill=255);count+=1
  maskname=p.stem+'.png';mask.save(a.out/'masks'/maskname)
  parent=re.fullmatch(r'boll_(\d+)_\d+\.jpg',p.name,re.I)
  if not parent:raise RuntimeError('Unknown parent-name structure')
  rows.append({'image':'images/'+p.name,'mask':'masks/'+maskname,'group_id':'parent_'+parent[1],'split':'test','source_dataset':'figshare:19665096.v1','source_archive_member':inf.filename,'image_sha256':hashlib.sha256(data).hexdigest(),'annotation_instances':count,'width':w,'height':h})
 with (a.out/'manifest.csv').open('w') as f:
  writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
 record={'source_doi':'10.6084/m9.figshare.19665096.v1','file_id':34923654,'license':'CC BY 4.0','full_archive_bytes':SIZE,'downloaded_bytes':r.transferred,'images':len(rows),'parent_filename_groups':len({x['group_id'] for x in rows}),'annotation_sha256':hashlib.sha256(anno_bytes).hexdigest(),'selection':'All 50 official mask-validation entries; no filtering by prediction or outcome.','mask_conversion':'Pillow integer-coordinate polygon fill, union of all boll-instance polygons.','scope':'Proximal imagery, not an independent UAV flight. Original annotation conventions are retained. Parent filename grouping is not verified plant/site grouping.','training':'None; validation annotations must not tune frozen thresholds.'}
 (a.out/'download_provenance.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
if __name__=='__main__':main()
