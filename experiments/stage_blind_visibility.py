"""Stage-blind measurement prototype, not a validated cotton detector.
No label, directory name, or model-generated stage enters measure().
Requires numpy and Pillow only; fixed thresholds are an explicit baseline.
"""
import argparse, csv, hashlib, json, time
from pathlib import Path
import numpy as np
from PIL import Image

def measure(rgb):
    x=np.asarray(rgb,dtype=np.float32)
    if x.ndim!=3 or x.shape[2]!=3 or x.size==0 or not np.isfinite(x).all():
        raise ValueError('Expected finite H x W x 3 RGB pixels in [0,255]')
    if x.min()<0 or x.max()>255: raise ValueError('RGB range must be [0,255]')
    r,g,b=x[:,:,0],x[:,:,1],x[:,:,2]
    intensity=x.mean(2); sat=(x.max(2)-x.min(2))/(x.max(2)+1e-6); exg=2*g-r-b
    mask=(intensity>160)&(sat<.15)&(exg<5)&(r>140)&(b>140)
    # Sensitivity grid is a diagnostic, not a calibrated uncertainty interval.
    fractions=[float(((intensity>t)&(sat<s)&(exg<e)&(r>140)&(b>140)).mean()) for t in [150,160,170] for s in [.10,.15,.20] for e in [0,5,10]]
    return {'height':int(x.shape[0]),'width':int(x.shape[1]),'white_fraction':float(mask.mean()),'mean_exg':float(exg.mean()),'threshold_grid_min':min(fractions),'threshold_grid_max':max(fractions),'measurement':'fixed_RGB_mask_no_morphology','validation_status':'unvalidated_visibility_proxy','yield_estimate':None,'harvest_recommendation':'requires_agronomist_review'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args();a.out.parent.mkdir(parents=True,exist_ok=True)
    seen=set(); records=[]; errors=[]
    for p in sorted(a.root.rglob('*')):
        if not p.is_file() or any(q.startswith('.') for q in p.relative_to(a.root).parts) or p.suffix.lower() not in {'.jpg','.jpeg','.png','.tif','.tiff'}: continue
        h=hashlib.sha256(p.read_bytes()).hexdigest()
        if h in seen: continue
        seen.add(h)
        try:
            t=time.perf_counter()
            with Image.open(p) as im: result=measure(im.convert('RGB'))
            result.update(path=str(p.relative_to(a.root)),sha256=h,latency_s=time.perf_counter()-t)
            records.append(result)
        except Exception as exc: errors.append({'path':str(p),'error':str(exc)})
    a.out.write_text(''.join(json.dumps(r)+'\n' for r in records))
    a.out.with_suffix('.errors.json').write_text(json.dumps(errors,indent=2))
    print(json.dumps({'processed_unique_images':len(records),'errors':len(errors),'no_stage_input':True}))

if __name__=='__main__':main()
