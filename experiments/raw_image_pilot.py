"""Real-image sensitivity pilot, not accuracy validation.
Rehash all raw files and inspect EXIF. Evaluate 8 deterministic unique images
per folder at 1024px long edge; never use folder stage as extraction input.
"""
import argparse,collections,csv,hashlib,json,time
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image,ImageDraw

def hashes(p):
    md5=hashlib.md5();sha=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):md5.update(b);sha.update(b)
    return md5.hexdigest(),sha.hexdigest()

def fraction(x,t=160,s=.15,e=5,rmin=140,bmin=140):
    x=np.asarray(x,dtype=np.float32);r,g,b=x[:,:,0],x[:,:,1],x[:,:,2]
    sat=(x.max(2)-x.min(2))/(x.max(2)+1e-6)
    return float(((x.mean(2)>t)&(sat<s)&((2*g-r-b)<e)&(r>rmin)&(b>bmin)).mean())

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    rows=[];errors=[]
    for p in sorted(a.root.rglob('*')):
        if not p.is_file() or p.name.startswith('.') or p.suffix.lower() not in {'.jpg','.jpeg','.png','.tif','.tiff'}:continue
        try:
            md5,sha=hashes(p)
            with Image.open(p) as im:
                ex=im.getexif();ts=ex.get(306,'');model=ex.get(272,'');w,h=im.size
            rows.append({'relative_path':str(p.relative_to(a.root)),'folder':p.parent.name,'folder_stage':'post' if 'post' in p.parent.name.lower() else 'pre','width':w,'height':h,'exif_datetime':ts,'camera_model':model,'md5':md5,'sha256':sha})
        except Exception as exc:errors.append({'path':str(p),'error':str(exc)})
        if len(rows)%250==0:print(f'Hashed and read metadata: {len(rows)}',flush=True)
    d=pd.DataFrame(rows);d.to_csv(a.out/'local_image_manifest.csv',index=False)
    unique=d.drop_duplicates('sha256').copy();selected=[]
    for folder,g in unique.groupby('folder',sort=True):
        g=g.sort_values('relative_path');indices=np.unique(np.linspace(0,len(g)-1,min(8,len(g)),dtype=int));selected.extend(g.iloc[indices].to_dict('records'))
    results=[];tiles=a.out/'annotation_tiles';tiles.mkdir(exist_ok=True)
    for idx,r in enumerate(selected):
        p=a.root/r['relative_path']
        with Image.open(p) as im:
            rgb=im.convert('RGB');w,h=rgb.size
            # Reusable human annotation material, not synthetic labels.
            box=((w-512)//2,(h-512)//2,(w+512)//2,(h+512)//2)
            rgb.crop(box).save(tiles/f'tile_{idx:03d}.png')
            rgb.thumbnail((1024,1024),Image.Resampling.LANCZOS);x=np.asarray(rgb)
        t0=time.perf_counter();f=fraction(x)
        # Same image, both legacy RGB threshold sets; morphology intentionally absent.
        loose=fraction(x,150,.20,10,130,130);strict=fraction(x,160,.15,5,140,140)
        vals={f'exposure_{q}':fraction(np.clip(x.astype(float)*q,0,255)) for q in [.8,1.,1.2]}
        results.append({**r,'tile_id':f'tile_{idx:03d}','tile_crop_xyxy':str(box),'analysis_width':x.shape[1],'analysis_height':x.shape[0],'fixed_white_fraction':f,'legacy_loose_rgb_only':loose,'legacy_strict_rgb_only':strict,'loose_minus_strict':loose-strict,**vals,'measurement_latency_s':time.perf_counter()-t0})
    p=pd.DataFrame(results);p.to_csv(a.out/'real_image_sensitivity.csv',index=False)
    summary=p.groupby('folder_stage').agg(n=('tile_id','size'),fixed_mean=('fixed_white_fraction','mean'),loose_mean=('legacy_loose_rgb_only','mean'),strict_mean=('legacy_strict_rgb_only','mean'),exposure08_mean=('exposure_0.8','mean'),exposure12_mean=('exposure_1.2','mean'))
    summary.to_csv(a.out/'pilot_summary.csv')
    # Crop manifest has no automatic stage labels in the image itself.
    ann=pd.DataFrame({'image':['annotation_tiles/'+r['tile_id']+'.png' for r in results],'mask':['' for _ in results],'group_id':['' for _ in results],'split':['' for _ in results],'source_relative_path':[r['relative_path'] for r in results],'source_sha256':[r['sha256'] for r in results],'crop_xyxy':[r['tile_crop_xyxy'] for r in results]})
    ann.to_csv(a.out/'annotation_manifest_TO_LABEL.csv',index=False)
    # Contact sheet only for reviewing selected image content; no predicted labels.
    sheet=Image.new('RGB',(6*256,((len(results)+5)//6)*278),'white');draw=ImageDraw.Draw(sheet)
    for i,r in enumerate(results):
        with Image.open(tiles/(r['tile_id']+'.png')) as im:im=im.resize((256,256));sheet.paste(im,((i%6)*256,(i//6)*278))
        draw.text(((i%6)*256+5,(i//6)*278+259),r['tile_id'],fill='black')
    sheet.save(a.out/'annotation_contact_sheet.jpg',quality=92)
    facts={'raw_paths_hashed':len(d),'unique_sha256':len(unique),'repeated_paths':len(d)-len(unique),'stages_unique':unique.groupby('folder_stage').size().to_dict(),'dates':d.exif_datetime.str[:10].value_counts().to_dict(),'dimensions':d.groupby(['width','height']).size().to_dict().__str__(),'pilot_images':len(p),'sample_rule':'eight evenly spaced unique SHA256 images per folder; full-frame RGB resized to <=1024px long edge; center 512px crops supplied for human annotation only','mask_accuracy_evaluated':False,'limitations':['Folder stage labels are not independently verified.','No paired plot IDs; same-day capture does not establish longitudinal before-after treatment.','Threshold comparison omits morphology; not a reproduction of legacy component counts.','Exposure perturbation is software sensitivity, not a calibrated field-illumination model.','Human crops are different spatial support from full-frame pilot measurements.'],'errors':errors}
    (a.out/'raw_pilot.json').write_text(json.dumps(facts,indent=2)+'\n');print(json.dumps(facts,indent=2));print(summary.to_string())

if __name__=='__main__':main()
