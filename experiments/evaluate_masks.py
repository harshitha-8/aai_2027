"""Fixed stage-blind mask ablations with group-level bootstrap intervals.
Human labels: RGB image, same-sized binary PNG mask, physical group, frozen split.
No model training or threshold selection. Test set is evaluated only as configured.
"""
import argparse,csv,json
from pathlib import Path
import numpy as np
from PIL import Image

def predictions(rgb):
    x=np.asarray(rgb,dtype=np.float32);r,g,b=x[:,:,0],x[:,:,1],x[:,:,2]
    intensity=x.mean(2);sat=(x.max(2)-x.min(2))/(x.max(2)+1e-6)
    bright=intensity>160
    return {'brightness':bright,'brightness_saturation':bright&(sat<.15),'brightness_saturation_exg':bright&(sat<.15)&((2*g-r-b)<5)&(r>140)&(b>140)}

def scores(pred,true):
    intersection=(pred&true).sum();union=(pred|true).sum();total=pred.sum()+true.sum()
    return {'iou':float(intersection/union) if union else 1.,'dice':float(2*intersection/total) if total else 1.,'fraction_absolute_error':float(abs(pred.mean()-true.mean()))}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--manifest',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--split',default='test',choices=['train','dev','test']);a=ap.parse_args()
    entries=list(csv.DictReader(a.manifest.open()))
    if not entries: raise ValueError('No labels: populate the manifest with real human masks before evaluation')
    if any(not e.get(k,'').strip() for e in entries for k in ['image','mask','group_id','split']):raise ValueError('All image/mask/group/split fields are required')
    if any(e['split'] not in {'train','dev','test'} for e in entries):raise ValueError('Unknown split')
    groups={}
    for e in entries:
        if e['group_id'] in groups and groups[e['group_id']]!=e['split']:raise ValueError('Physical group crosses split boundary')
        groups[e['group_id']]=e['split']
    if len({e['image'] for e in entries})!=len(entries):raise ValueError('Repeated image paths in manifest')
    rows=[]
    for e in entries:
        if e['split']!=a.split:continue
        # Relative paths resolve from the manifest directory.
        ip=Path(e['image']);mp=Path(e['mask'])
        if not ip.is_absolute():ip=a.manifest.parent/ip
        if not mp.is_absolute():mp=a.manifest.parent/mp
        with Image.open(ip) as im:rgb=np.asarray(im.convert('RGB'))
        with Image.open(mp) as im:mask=np.asarray(im.convert('L'))
        if mask.shape!=rgb.shape[:2]:raise ValueError(f'Mask size mismatch: {ip}')
        if not set(np.unique(mask)).issubset({0,1,255}):raise ValueError(f'Mask must use binary values: {mp}')
        for model,p in predictions(rgb).items():rows.append({'image':e['image'],'group_id':e['group_id'],'model':model,**scores(p,mask>0)})
    if not rows:raise ValueError('Selected split contains no labelled images')
    a.out.mkdir(parents=True,exist_ok=True)
    with (a.out/'per_tile.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    rng=np.random.default_rng(20261113);summary=[]
    for model in sorted({r['model'] for r in rows}):
        selected=[r for r in rows if r['model']==model];g=sorted({r['group_id'] for r in selected})
        for metric in ['iou','dice','fraction_absolute_error']:
            values=np.array([np.mean([r[metric] for r in selected if r['group_id']==k]) for k in g])
            ci=None
            if len(g)>=2:
                boots=values[rng.integers(0,len(g),(2000,len(g)))].mean(1);ci=np.quantile(boots,[.025,.975]).tolist()
            summary.append({'model':model,'metric':metric,'equal_group_mean':float(values.mean()),'groups':len(g),'tiles':len(selected),'group_bootstrap_95ci':ci})
    (a.out/'summary.json').write_text(json.dumps({'split':a.split,'results':summary,'warning':'Few or dependent groups make bootstrap intervals unreliable; these are not cross-farm guarantees.'},indent=2))
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()
