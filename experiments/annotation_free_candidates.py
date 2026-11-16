"""Stage-blind bright-region/peak candidates, NOT validated cotton-boll counts.
No model training, labels, stage corrections, or hidden-boll extrapolation.
All pixel-scale settings are uncalibrated exploratory parameters.
"""
import argparse,csv,hashlib,json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def candidates(rgb, min_area=4, peak_radius=5):
    x=np.asarray(rgb,dtype=np.float32)
    if x.ndim!=3 or x.shape[2]!=3:raise ValueError('Expected H x W x 3 RGB image')
    if min_area<1 or peak_radius<1:raise ValueError('Positive pixel parameters required')
    if x.min()<0 or x.max()>255:raise ValueError('RGB values must be in [0,255]')
    r,g,b=x[:,:,0],x[:,:,1],x[:,:,2]
    v=x.mean(2); sat=(x.max(2)-x.min(2))/(x.max(2)+1e-6)
    mask=(v>160)&(sat<.15)&((2*g-r-b)<5)&(r>140)&(b>140)
    labels,n=ndi.label(mask,structure=np.ones((3,3),int))
    sizes=np.bincount(labels.ravel());keep=sizes>=min_area;keep[0]=False
    mask=keep[labels]
    labels,n=ndi.label(mask,structure=np.ones((3,3),int))
    # Padding handles image-edge candidates explicitly.
    dist=ndi.distance_transform_edt(np.pad(mask,1))[1:-1,1:-1]
    maxima=mask&(dist==ndi.maximum_filter(dist,size=2*peak_radius+1,mode='constant'))
    plateau,pn=ndi.label(maxima,structure=np.ones((3,3),int))
    points=[]
    for ident,sl in enumerate(ndi.find_objects(plateau),start=1):
        if sl is None:continue
        lab=plateau[sl]
        ys,xs=np.nonzero(lab==ident)
        y=int(ys[len(ys)//2]+sl[0].start);xx=int(xs[len(xs)//2]+sl[1].start)
        points.append((xx,y))
    return {'candidate_components':int(n),'candidate_peaks':len(points),'candidate_fraction':float(mask.mean()),'points_xy':points,'mask':mask}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--manifest',type=Path,required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--min-area',type=int,default=4)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    rows=[]
    manifest=list(csv.DictReader(a.manifest.open()))
    if not manifest:raise ValueError('Empty input manifest')
    for row in manifest:
        p=Path(row['image'])
        if not p.is_absolute():p=a.manifest.parent/p
        with Image.open(p) as im:rgb=np.asarray(im.convert('RGB'))
        variants={'original':rgb,'intensity08':np.uint8(np.clip(rgb.astype(float)*.8,0,255)),'intensity12':np.uint8(np.clip(rgb.astype(float)*1.2,0,255))}
        for variant,im in variants.items():
            for sep in (3,5,7):
                res=candidates(im,a.min_area,sep)
                rows.append({'image':row['image'],'parent_sha256':row.get('source_sha256',''),'crop_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'variant':variant,'min_area_pixels':a.min_area,'peak_radius_pixels':sep,'height':im.shape[0],'width':im.shape[1],**{k:v for k,v in res.items() if k not in {'mask','points_xy'}},'status':'unvalidated image-region candidates; not boll ground truth'})
    with (a.out/'candidate_sensitivity.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    status={'input_manifest_sha256':hashlib.sha256(a.manifest.read_bytes()).hexdigest(),'images':len(manifest),'rows':len(rows),'manual_ground_truth_used':False,'cotton_accuracy_measured':False,'stage_used_as_algorithm_input':False,'stage_multiplier':None,'target':'unvalidated bright-region components and distance-transform peaks on fixed image crops','pixel_parameters':'exploratory, not agronomically calibrated','limitations':['Connected bright regions can merge bolls or include soil/glare.','Multiple peaks can split one boll. Occluded bolls are unobservable.','Agreement or sensitivity ranges are not confidence intervals.','Crop counts cannot be summed across overlapping source frames to estimate a field total.','Changing pixel resolution changes the meaning of fixed pixel parameters.']}
    (a.out/'scope.json').write_text(json.dumps(status,indent=2)+'\n')
    print(json.dumps(status,indent=2))
if __name__=='__main__':main()
