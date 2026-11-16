"""Exploratory folder-label benchmark, NOT verified crop-stage accuracy.
Compares RGB, frozen DINOv2, RGB+DINO, capture-time-only, and GPS-only probes.
All preprocessing/scaling/classifier fitting is fold-local; DINO stays frozen.
Run with --root RAW --pilot output/raw_pilot/real_image_sensitivity.csv --out OUT.
Requires optional ML dependencies. Images are the deterministic 48-image pilot.
"""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
import pandas as pd
from PIL import Image
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import balanced_accuracy_score,accuracy_score

def coord(g,key,ref):
    v=g.get(key)
    if v is None:return float('nan')
    ans=float(v[0])+float(v[1])/60+float(v[2])/3600
    return -ans if g.get(ref) in ['W','S'] else ans

def rgb_features(image):
    x=np.asarray(image.resize((224,224)),dtype=np.float32)/255
    r,g,b=x[:,:,0],x[:,:,1],x[:,:,2];exg=2*g-r-b
    return [float(exg.std()),float(np.log1p((r/(b+1e-6)).mean())),float(b.mean()),float((exg>0).mean())]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--pilot',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--no-dino',action='store_true');a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    d=pd.read_csv(a.pilot);images=[];gps=[];times=[]
    for row in d.to_dict('records'):
        p=a.root/row['relative_path']
        with Image.open(p) as im:
            g=im.getexif().get_ifd(34853);gps.append([coord(g,2,1),coord(g,4,3)])
            ts=im.getexif().get(306,'');parts=ts.split(' ')[-1].split(':');times.append([int(parts[0])*3600+int(parts[1])*60+int(parts[2])])
            im.draft('RGB',(256,256));images.append(im.convert('RGB').resize((256,256)))
    pd.DataFrame({'sha256':d.sha256,'capture_seconds':[v[0] for v in times],'latitude':[v[0] for v in gps],'longitude':[v[1] for v in gps]}).to_csv(a.out/'acquisition_probe_inputs.csv',index=False)
    y=(d.folder_stage=='post').to_numpy(int)
    variants={'original':images,'exposure08':[Image.fromarray(np.uint8(np.clip(np.asarray(im).astype(float)*.8,0,255))) for im in images],'exposure12':[Image.fromarray(np.uint8(np.clip(np.asarray(im).astype(float)*1.2,0,255))) for im in images],'grayscale':[im.convert('L').convert('RGB') for im in images]}
    features={name:{'rgb':np.array([rgb_features(im) for im in ims])} for name,ims in variants.items()}
    model_meta={}
    if not a.no_dino:
        import torch,transformers
        from transformers import AutoImageProcessor,AutoModel
        torch.set_num_threads(4);torch.manual_seed(20261113)
        model_id='facebook/dinov2-small';revision='ed25f3a31f01632728cabb09d1542f84ab7b0056'
        processor=AutoImageProcessor.from_pretrained(model_id,revision=revision,use_fast=False);model=AutoModel.from_pretrained(model_id,revision=revision,use_safetensors=True).eval()
        model_meta={'model':model_id,'resolved_commit':getattr(model.config,'_commit_hash',None),'torch':torch.__version__,'transformers':transformers.__version__,'device':'cpu','fine_tuning':False}
        start=time.perf_counter()
        for name,ims in variants.items():
            z=[]
            for i in range(0,len(ims),8):
                with torch.inference_mode():r=model(**processor(images=ims[i:i+8],return_tensors='pt')).last_hidden_state[:,0,:]
                z.append(r.numpy())
                if i%256==0 or i+8>=len(ims):print(f'{name} embeddings {min(i+8,len(ims))}/{len(ims)}',flush=True)
            features[name]['dino']=np.concatenate(z)
            features[name]['rgb_dino']=np.concatenate([features[name]['rgb'],features[name]['dino']],axis=1)
        model_meta['embedding_seconds_all_variants']=time.perf_counter()-start
    folds=[]
    for i,(tr,te) in enumerate(StratifiedKFold(4,shuffle=True,random_state=20261113).split(np.zeros(len(y)),y)):folds.append(('random4',str(i),tr,te))
    for pre in sorted(d.loc[d.folder_stage=='pre','folder'].unique()):
        for post in sorted(d.loc[d.folder_stage=='post','folder'].unique()):
            te=np.flatnonzero(d.folder.isin([pre,post]));tr=np.flatnonzero(~d.folder.isin([pre,post]));folds.append(('leave_folder_pair',pre+' | '+post,tr,te))
    predictions=[];metrics=[]
    for protocol,fold,tr,te in folds:
        for name in list(features['original'])+['time_only','gps_only']:
            if name in ['time_only','gps_only']:
                x=np.array(times if name=='time_only' else gps,dtype=float)
                if not np.isfinite(x).all():continue
                learner=DecisionTreeClassifier(max_depth=1,random_state=20261113)
            else:x=features['original'][name];learner=make_pipeline(StandardScaler(),LogisticRegression(C=1,max_iter=2000,random_state=20261113))
            learner.fit(x[tr],y[tr])
            for variant in variants if name not in ['time_only','gps_only'] else ['original']:
                xx=features[variant][name] if name not in ['time_only','gps_only'] else x
                probs=learner.predict_proba(xx[te])[:,1];pred=(probs>=.5).astype(int)
                metrics.append({'protocol':protocol,'fold':fold,'model':name,'variant':variant,'train_n':len(tr),'test_n':len(te),'accuracy':accuracy_score(y[te],pred),'balanced_accuracy':balanced_accuracy_score(y[te],pred)})
                for j,k in enumerate(te):predictions.append({'protocol':protocol,'fold':fold,'model':name,'variant':variant,'sha256':d.iloc[k].sha256,'folder_label_post':int(y[k]),'predicted_post_probability':float(probs[j])})
    m=pd.DataFrame(metrics);m.to_csv(a.out/'fold_metrics.csv',index=False);pd.DataFrame(predictions).to_csv(a.out/'predictions.csv',index=False)
    m.groupby(['protocol','model','variant']).agg(mean_balanced_accuracy=('balanced_accuracy','mean'),fold_sd=('balanced_accuracy','std'),folds=('fold','size')).to_csv(a.out/'summary.csv')
    # Save embeddings for exact exploratory reruns, not raw private images.
    np.savez_compressed(a.out/'features.npz',**{variant+'__'+k:v for variant,fs in features.items() for k,v in fs.items()},y=y)
    (a.out/'sample_ids.csv').write_text(d[['sha256','relative_path','folder','folder_stage']].to_csv(index=False))
    (a.out/'provenance.json').write_text(json.dumps({'pilot_csv_sha256':hashlib.sha256(a.pilot.read_bytes()).hexdigest(),'n':len(d),'seed':20261113,'model':model_meta,'labels':'unverified folder-derived stage labels','caveats':['Exploratory subset, not a frozen independent test.','Folder holdout does not ensure spatial or acquisition independence.','Metadata probes diagnose acquisition shortcuts; never include time/GPS in a crop-only predictor.','Near-perfect folder-label accuracy does not validate cotton counts, yield or harvest readiness.','Fold scores are dependent; no confidence intervals or significance claims are made.']},indent=2))
    print(m.groupby(['protocol','model','variant']).balanced_accuracy.mean().to_string())

if __name__=='__main__':main()
