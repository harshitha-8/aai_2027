"""Training-only view augmentation and selective consistency diagnostic.
Uses cached DINO features; no image re-download or foundation-model fine-tuning.
The target remains supplied folder labels, not adjudicated crop condition.
"""
from pathlib import Path
import json,argparse
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.metrics import balanced_accuracy_score

root=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser();ap.add_argument('--benchmark-dir',type=Path,default=root/'output'/'shortcut_benchmark');out=ap.parse_args().benchmark_dir
z=np.load(out/'features.npz');d=pd.read_csv(out/'sample_ids.csv');y=z['y'];variants=['original','exposure08','exposure12','grayscale']
folds=[('random4',str(i),tr,te) for i,(tr,te) in enumerate(StratifiedKFold(4,shuffle=True,random_state=20261113).split(np.zeros(len(y)),y))]
for pre in sorted(d.loc[d.folder_stage=='pre','folder'].unique()):
    for post in sorted(d.loc[d.folder_stage=='post','folder'].unique()):
        te=np.flatnonzero(d.folder.isin([pre,post]));tr=np.flatnonzero(~d.folder.isin([pre,post]));folds.append(('leave_folder_pair',pre+' | '+post,tr,te))
rows=[];selected=[]
for protocol,fold,tr,te in folds:
    for method in ['dino_original_training','dino_view_augmented_training']:
        train_views=['original'] if method=='dino_original_training' else variants
        x=np.concatenate([z[v+'__dino'][tr] for v in train_views]);target=np.tile(y[tr],len(train_views))
        # Keep total per-original-image loss weight fixed as view count changes.
        # sklearn's C scales the sum of losses; four views therefore use C=1/4.
        model=make_pipeline(StandardScaler(),LogisticRegression(C=1/len(train_views),max_iter=2000,random_state=20261113));model.fit(x,target)
        probs=np.stack([model.predict_proba(z[v+'__dino'][te])[:,1] for v in variants]);pred=probs>=.5
        for i,v in enumerate(variants):rows.append({'protocol':protocol,'fold':fold,'method':method,'variant':v,'balanced_accuracy':balanced_accuracy_score(y[te],pred[i]),'original_disagreement':float(np.mean(pred[i]!=pred[0]))})
        for gate in ['all_four_views_agree','brightness_views_agree']:
            views=pred if gate=='all_four_views_agree' else pred[:3];keep=np.all(views==views[0],axis=0)
            for label,mask in [('all',np.ones(len(te),bool)),('pre',y[te]==0),('post',y[te]==1)]:
                accepted=keep&mask
                selected.append({'protocol':protocol,'fold':fold,'method':method,'gate':gate,'class':label,'n':int(mask.sum()),'accepted':int(accepted.sum()),'coverage':float(accepted.sum()/mask.sum()),'accepted_error':float(np.mean(pred[0,accepted]!=y[te][accepted])) if accepted.any() else None})
pd.DataFrame(rows).to_csv(out/'robust_probe_folds.csv',index=False)
summary=pd.DataFrame(rows).groupby(['protocol','method','variant']).agg(mean_balanced_accuracy=('balanced_accuracy','mean'),mean_disagreement=('original_disagreement','mean'))
summary.to_csv(out/'robust_probe_summary.csv');pd.DataFrame(selected).to_csv(out/'selective_diagnostics.csv',index=False)
(out/'robust_probe_scope.json').write_text(json.dumps({'status':'exploratory post-hoc ablation motivated by observed colour sensitivity','not_confirmatory':True,'target':'folder labels','views':'original, intensity x0.8, intensity x1.2, grayscale; altered after PIL JPEG draft/resize','training':'frozen DINO features; all scaling and logistic fitting only on outer-training images and their views; C=1/number_of_training_views to hold total loss weight per original image fixed','split_limit':'same site/day; folder splits do not ensure spatial independence','gate_limit':'agreement is a diagnostic; not calibrated uncertainty, conformal prediction, or an agronomic safety guarantee'},indent=2))
print(summary.to_string())
