"""Fetch new public polygon data with deterministic parent splits, excluding old validation parents."""
import argparse,json,zipfile,re,hashlib,csv
from pathlib import Path
from PIL import Image,ImageDraw
from fetch_figshare_cotton_validation import RangeZip,SIZE

def group(filename):
 m=re.fullmatch(r'boll_(\d+)_\d+\.jpg',filename,re.I)
 if not m:raise ValueError(filename)
 return 'parent_'+m[1]
def split(g):
 b=int(hashlib.sha256(('agriai-routing-v1:'+g).encode()).hexdigest(),16)%100
 return 'train' if b<60 else ('dev' if b<80 else 'test')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);ap.add_argument('--previous',type=Path,required=True);a=ap.parse_args()
 old=list(csv.DictReader(a.previous.open()));excluded={x['group_id'] for x in old};r=RangeZip();z=zipfile.ZipFile(r)
 anno_name='boll dataset/mask_data/train/boll_cropped_mask_train.json';raw=z.read(anno_name);allrows=list(json.loads(raw).values())
 chosen=[v for v in allrows if group(v['filename']) not in excluded]
 infos=[]
 for v in chosen:
  match=[f for f in z.infolist() if f.filename.startswith('boll dataset/mask_data/train/') and Path(f.filename).name==v['filename']]
  if len(match)!=1:raise ValueError('Ambiguous image')
  infos.append(match[0])
 start=min(f.header_offset for f in infos);end=min(SIZE,max(f.header_offset+30+len(f.filename.encode())+len(f.extra)+f.compress_size+4096 for f in infos))
 if end-start>40_000_000:raise ValueError('Download exceeds 40 MB safety budget')
 r.cache.append((start,r.fetch(start,end-start)))
 (a.out/'images').mkdir(parents=True,exist_ok=True);(a.out/'masks').mkdir(exist_ok=True)
 (a.out/'source_annotations.json').write_bytes(raw);rows=[];seen={x['image_sha256']:x['group_id'] for x in old}
 for inf,v in zip(infos,chosen):
  g=group(v['filename']);data=z.read(inf);sha=hashlib.sha256(data).hexdigest()
  if sha in seen:raise ValueError('Repeated image hash or previously inspected image')
  seen[sha]=g;p=a.out/'images'/v['filename'];p.write_bytes(data)
  with Image.open(p) as im:w,h=im.size
  m=Image.new('L',(w,h));draw=ImageDraw.Draw(m);regs=v['regions'];regs=list(regs.values()) if isinstance(regs,dict) else regs
  for reg in regs:
   s=reg['shape_attributes']
   if s['name']!='polygon' or reg['region_attributes'].get('class')!='boll':raise ValueError('Unexpected reference semantics')
   draw.polygon(list(zip(s['all_points_x'],s['all_points_y'])),fill=255)
  name=p.stem+'.png';m.save(a.out/'masks'/name)
  rows.append({'image':'images/'+p.name,'mask':'masks/'+name,'group_id':g,'split':split(g),'image_sha256':sha,'width':w,'height':h,'instances':len(regs),'source_member':inf.filename})
 with (a.out/'manifest.csv').open('w') as f:
  out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
 count={s:{'images':sum(v['split']==s for v in rows),'groups':len({v['group_id'] for v in rows if v['split']==s})} for s in ['train','dev','test']}
 if any(v['groups']<10 for v in count.values()):raise ValueError('Insufficient independent filename groups')
 scope={'source':'10.6084/m9.figshare.19665096.v1','license':'CC BY 4.0','available_training_annotations':len(allrows),'excluded_previous_parent_ids':sorted(excluded),'selected_images':len(rows),'splits':count,'downloaded_bytes':r.transferred,'annotation_sha256':hashlib.sha256(raw).hexdigest(),'split_rule':'SHA256 agriai-routing-v1:parentID modulo100; train<60 dev<80 else test','target':'whole-boll polygon union, not exposed lint','group_limit':'Source-image filename groups, not verified plants/sites.'}
 (a.out/'provenance.json').write_text(json.dumps(scope,indent=2)+'\n');print(json.dumps(scope,indent=2))
if __name__=='__main__':main()
