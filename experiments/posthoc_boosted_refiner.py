"""Post-hoc richer boosted-refiner five-fold evaluation; no frozen files are written.
Run from the project with the same environment as run_public_routing.py.
All decisions use inner train/dev data only. This is NOT a second dataset.
"""
import os
for key in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS']:
    os.environ[key] = '1'
from pathlib import Path
import sys, json, hashlib, subprocess, time, platform
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from PIL import Image
import joblib, sklearn
from sklearn.ensemble import HistGradientBoostingClassifier
from scipy import ndimage as ndi
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits
from run_public_routing import (SEED, FEATURES, pixel_features as base_pixel_features, preview,
                                load_image, assign, predictions, scores)

ROOT = Path(__file__).resolve().parents[1]
DATA = Path('/Volumes/T9/AgriAI2027_external_data/public_routing_v1')
OUT = ROOT / 'results/posthoc_boosted_refiner_2026_11_18'
RESEARCH = ROOT / 'research/posthoc_boosted_refiner_2026_11_18'
B = 2000

def pixel_features(rgb):
    # Original ten features plus fine/coarse context and intensity/edge cues.
    base = base_pixel_features(rgb)
    x=np.asarray(rgb,dtype=np.float32)/255.; gray=x.mean(2)
    extra=[]
    for size in [3,21]:
        local=ndi.uniform_filter(x,size=(size,size,1),mode='reflect')
        local_gray=ndi.uniform_filter(gray,size=size)
        std=np.sqrt(np.maximum(ndi.uniform_filter(gray*gray,size=size)-local_gray**2,0))
        extra.extend([local.reshape(-1,3),std.reshape(-1,1)])
    sat=(x.max(2)-x.min(2))/(x.max(2)+1e-6)
    extra.extend([gray.reshape(-1,1),sat.reshape(-1,1),np.abs(ndi.laplace(gray)).reshape(-1,1)])
    return np.column_stack([base]+extra).astype(np.float32)

def refine(rgb,model):
    p=model.predict_proba(pixel_features(rgb))[:,1]
    mask=(p>=.5).reshape(rgb.height,rgb.width)
    return float(mask.mean()),mask

def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1024*1024), b''):
            h.update(block)
    return h.hexdigest()

def save_json(path, obj):
    path.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n')

def fast_priority(e0, coverage=.75):
    n = len(e0); q = int(np.ceil(coverage*n)); k = min(q, int(np.floor(.25*n)))
    order = np.argsort(e0, kind='stable')[::-1]
    a = np.full(n, 'D'); keep = order[n-q:]; a[keep] = 'T'; a[keep[:k]] = 'R'
    return a

def make_policies(q, a0, a1, pred, dev):
    c = float(np.abs(dev.a1-dev.reference).mean())
    models = {}
    estimates = {}
    for suffix, coverage in [('75', .75), ('100', 1.)]:
        for name in ['error_router', 'random_routing', 'clipping_rule', 'disagreement_only']:
            models[name+'_'+suffix] = assign(name, q, pred, coverage)
        models['fast_priority_'+suffix] = fast_priority(pred[0], coverage)
        models['constant_refiner_'+suffix] = assign('error_router', q,
                    (np.round(pred[0], 12), np.full(len(q), c)), coverage)
    models['fast_only_100'] = np.full(len(q), 'T')
    models['refine_all_100'] = np.full(len(q), 'R')
    for name, action in models.items():
        estimates[name] = np.where(action == 'R', a1, a0)
    mean = float(dev.reference.mean()); median = float(dev.reference.median())
    cal = LinearRegression().fit(dev[['a0']].to_numpy(), dev.reference.to_numpy())
    area = {'development_mean': np.full(len(q), mean),
            'development_median': np.full(len(q), median),
            'calibrated_fast': np.clip(cal.predict(a0[:,None]), 0, 1)}
    for name, values in area.items():
        for suffix in ['75', '100']:
            models[name+'_'+suffix] = (np.where(models['error_router_75'] != 'D', 'T', 'D')
                                      if suffix == '75' else np.full(len(q), 'T'))
            estimates[name+'_'+suffix] = values
    return models, estimates, {'mean': mean, 'median': median, 'calibration': cal,
                              'constant_refiner_error': c}

def measurements(rows, forest, get_labels):
    records = []; mask_cache = []
    for i, row in enumerate(rows):
        rgb = load_image(row, DATA); a0, q = preview(rgb); a1, mask = refine(rgb, forest)
        rec = dict(image=row.image, group_id=row.group_id, a0=a0, a1=a1,
                   **dict(zip(FEATURES, q)))
        if get_labels:
            with Image.open(DATA/row.mask) as im:
                rec['reference'] = float((np.asarray(im)>0).mean())
        records.append(rec); mask_cache.append(mask)
    return pd.DataFrame(records), mask_cache

def bootstrap_weights(groups):
    # Same sampled parent multiplicities for all policies in each analysis.
    parents = np.unique(groups); rng = np.random.default_rng(SEED)
    counts = np.zeros((B, len(parents)), dtype=np.int64)
    for b in range(B):
        chosen = rng.choice(len(parents), len(parents), replace=True)
        counts[b] = np.bincount(chosen, minlength=len(parents))
    return counts[:,np.searchsorted(parents, groups)]

def analyze_scope(frame, records, scope):
    groups = frame.group_id.to_numpy(); y = frame.reference.to_numpy()
    weights = bootstrap_weights(groups)
    metrics = []; bootstrap = {}; point = {}
    for policy, r in records.groupby('policy', sort=True):
        r = r.set_index('image').loc[frame.image]
        assert np.array_equal(r.group_id.to_numpy(), groups)
        keep = r.action.to_numpy() != 'D'; ref = r.action.to_numpy() == 'R'
        estimate = r.estimate.to_numpy(); err = np.abs(estimate-y)*100
        numerator = weights @ (err*keep); denominator = weights @ keep.astype(float)
        vals = np.divide(numerator, denominator, out=np.full(B,np.nan), where=denominator>0)
        bootstrap[policy] = vals; point[policy] = float(err[keep].mean())
        lo, hi = np.nanquantile(vals,[.025,.975])
        total = float(y.sum())
        metrics.append(dict(scope=scope, policy=policy, inputs=len(y), parents=len(np.unique(groups)),
            accepted=int(keep.sum()), refined=int(ref.sum()), deferred=int((~keep).sum()),
            automated_coverage_pct=100*float(keep.mean()), refined_pct=100*float(ref.mean()),
            area_mae_pp=point[policy], mae_parent_bootstrap_lo_pp=float(lo),
            mae_parent_bootstrap_hi_pp=float(hi), signed_bias_pp=float(((estimate-y)*100)[keep].mean()),
            mean_reference_area_pct=100*float(y.mean()),
            accepted_mean_reference_area_pct=100*float(y[keep].mean()),
            deferred_mean_reference_area_pct=100*float(y[~keep].mean()) if (~keep).any() else None,
            reference_foreground_deferred_pct=100*float(y[~keep].sum())/total if total else None,
            bootstrap_valid=int(np.isfinite(vals).sum())))
    pairs = []
    for suffix in ['75','100']:
        router = 'error_router_'+suffix
        for comparator in sorted(p for p in point if p.endswith('_'+suffix) and p != router):
            d = bootstrap[comparator] - bootstrap[router]
            lo, hi = np.nanquantile(d,[.025,.975])
            pairs.append(dict(scope=scope, coverage_group=suffix, comparator=comparator,
                router=router, comparator_minus_router_pp=point[comparator]-point[router],
                paired_parent_bootstrap_lo_pp=float(lo), paired_parent_bootstrap_hi_pp=float(hi),
                bootstrap_valid=int(np.isfinite(d).sum()),
                acceptance_match='same router-accepted images' if comparator.startswith(('development_','calibrated_')) or suffix=='100' else 'each policy own accepted images'))
    # Assignment randomness only, with fixed models/predictions and per-fold budgets.
    qerr = []
    for seed in range(1000):
        numerator = 0.; denominator = 0
        for fold, f in frame.groupby('outer_fold', sort=True):
            n=len(f); Q=int(np.ceil(.75*n)); K=int(np.floor(.25*n))
            order=np.random.default_rng(seed).permutation(n)
            action=np.full(n,'D'); action[order[n-Q:]]='T'; action[order[n-Q:n-Q+K]]='R'
            err=np.abs(np.where(action=='R',f.a1.to_numpy(),f.a0.to_numpy())-f.reference.to_numpy())*100
            numerator+=float(err[action!='D'].sum()); denominator+=Q
        qerr.append(dict(scope=scope,seed=seed,area_mae_pp=numerator/denominator))
    vals=np.array([r['area_mae_pp'] for r in qerr])
    rand=dict(scope=scope,seeds=1000,median_mae_pp=float(np.median(vals)),
        assignment_2p5_pp=float(np.quantile(vals,.025)),assignment_97p5_pp=float(np.quantile(vals,.975)),
        min_mae_pp=float(vals.min()),max_mae_pp=float(vals.max()),
        fixed_seed_mae_pp=point['random_routing_75'],
        fraction_random_seed_mae_below_router=float((vals<point['error_router_75']).mean()),
        interpretation='Conditional assignment distribution; not a confidence interval. Each seed is reset within each outer batch; no refitting.')
    router = records[records.policy=='error_router_75'].set_index('image').loc[frame.image]
    k=router.action.to_numpy()!='D'; rf_gain=(np.abs(frame.a0-y)-np.abs(frame.a1-y)).to_numpy()*100
    diag=dict(scope=scope, images=len(frame),parents=int(frame.group_id.nunique()),
        mean_reference_area_pct=float(y.mean()*100),median_reference_area_pct=float(np.median(y)*100),
        fast_mean_iou=float(frame.fast_iou.mean()),rf_mean_iou=float(frame.rf_iou.mean()),
        rf_improves=int((rf_gain>1e-10).sum()),rf_harms=int((rf_gain< -1e-10).sum()),rf_ties=int((np.abs(rf_gain)<=1e-10).sum()),
        mean_refinement_benefit_pp=float(rf_gain.mean()),median_refinement_benefit_pp=float(np.median(rf_gain)),
        fast_error_prediction_mae_pp=float(np.mean(np.abs(frame.predicted_e0-np.abs(frame.a0-y)))*100),
        refined_error_prediction_mae_pp=float(np.mean(np.abs(frame.predicted_e1-np.abs(frame.a1-y)))*100),
        accepted_reference_area_pct=float(y[k].mean()*100),
        deferred_reference_area_pct=float(y[~k].mean()*100),
        reference_foreground_deferred_pct=float(y[~k].sum()/y.sum()*100))
    return metrics,pairs,qerr,rand,diag

def main():
    if (OUT/'COMPLETED.json').exists():
        raise RuntimeError('Completed result exists; refusing to overwrite. Use cached outputs.')
    if OUT.exists() and any(OUT.iterdir()):
        raise RuntimeError('Partial run exists; inspect it before any restart.')
    OUT.mkdir(parents=True,exist_ok=True); RESEARCH.mkdir(parents=True,exist_ok=True)
    tracked=subprocess.check_output(['git','ls-files','-z'],cwd=ROOT).decode().split('\0')
    frozen={p:digest(ROOT/p) for p in tracked if p and (ROOT/p).is_file()}
    save_json(RESEARCH/'frozen_tracked_files_before.json',frozen)
    df=pd.read_csv(DATA/'manifest.csv'); frozen_manifest=pd.read_csv(ROOT/'results/public_routing_v1/manifest.csv')
    pd.testing.assert_frame_equal(df,frozen_manifest)
    assert len(df)==227 and df.group_id.nunique()==133 and not df.image_sha256.duplicated().any()
    assert all(digest(DATA/r.image)==r.image_sha256 for r in df.itertuples())
    provenance=json.loads((DATA/'provenance.json').read_text())
    excluded=set(provenance['excluded_previous_parent_ids'])
    old=pd.read_csv(ROOT/'results/public_cotton_stress_test/manifest.csv')
    overlap=set(df.group_id)&set(old.group_id)
    assert not overlap and not(set(df.group_id)&excluded)
    bucket=df.group_id.map(lambda g:int(hashlib.sha256(('agriai-routing-v1:'+g).encode()).hexdigest(),16)%100).to_numpy()
    plans=[]; counts=[]
    for f in range(5):
        z=(bucket+20*f)%100; role=np.where(z<60,'train',np.where(z<80,'dev','test'))
        plan=df[['image','group_id']].copy();plan['outer_fold']=f;plan['base_hash_bucket']=bucket;plan['rotated_hash_bucket']=z;plan['role']=role
        assert plan.groupby('group_id').role.nunique().max()==1
        if f==0: assert np.array_equal(role,df.split.to_numpy())
        plans.append(plan)
        counts.append(dict(outer_fold=f,**{s:dict(images=int((role==s).sum()),parents=int(df.loc[role==s,'group_id'].nunique())) for s in ['train','dev','test']}))
    plan=pd.concat(plans,ignore_index=True)
    assert (plan[plan.role=='test'].groupby('image').size()==1).all()
    plan.to_csv(OUT/'fold_plan.csv',index=False)
    protocol=dict(status='Post-hoc, authorized before results; paper and frozen outputs preserved',
        timestamp_utc=datetime.now(timezone.utc).isoformat(),git_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        code_sha256=digest(__file__),reused_core_sha256=digest(ROOT/'experiments/run_public_routing.py'),
        input_manifest_sha256=digest(DATA/'manifest.csv'),source_annotation_sha256=digest(DATA/'source_annotations.json'),
        candidate_status='Classical alternative chosen because torch/torchvision are absent; no working neural training setup. Fixed candidate, not tuned against test outcomes. Report whether IoU actually improves.',
        time_limit_seconds=3600,
        sanity_rule='Finite probabilities and errors, predicted areas within [0,1], not all-zero/all-one masks across development. No minimum test-IoU gate or performance-based model dropping.',
        exclusion_provenance_sha256=digest(DATA/'provenance.json'),previous_validation_manifest_sha256=digest(ROOT/'results/public_cotton_stress_test/manifest.csv'),
        excluded_previous_parents=sorted(excluded),excluded_validation_overlap=sorted(overlap),folds=counts,
        grouping='Filename source-parent IDs, not verified physical plants/sites.',
        split_rule='b=SHA256(agriai-routing-v1:+parent) modulo 100; fold f uses (b+20*f) modulo 100: train<60, dev60..79, test80..99. Fold 0 equals original split. Each parent tested once.',
        nesting='Outer test parents never used in that fold training/development. One inner grouped train/dev split, 75/25 of the non-test hash range; no hyperparameter search.',
        boosted_refiner=dict(implementation='sklearn HistGradientBoostingClassifier',max_iter=200,learning_rate=.1,max_leaf_nodes=31,min_samples_leaf=20,l2_regularization=1.,class_weight='balanced (inner training only)',early_stopping=False,random_state=SEED,uniform_pixels_per_train_image=1024,pixel_features=21,probability_threshold=.5),
        error_models='Two StandardScaler + Ridge(alpha=1), fitted to inner-dev absolute area errors, clipped [0,1].',
        priors='Inner-dev mean/median area; OLS y~intercept+a0 fitted on inner dev only, clipped [0,1]. 75% priors reuse the router acceptance mask.',
        routing='Q=ceil(coverage*n_test), K=floor(.25*n_test), per outer batch. Existing Hungarian solver and .001 fraction refinement penalty; same RNG seed, stable tie rules. Constant-R rounds e0 to 12 decimals as in frozen control.',
        seed=SEED,coverages=[.75,1.],no_tuning=True,
        bootstrap=dict(resamples=B,seed=SEED,unit='source parent',pooled='Resample all 133 OOF parents with replacement; keep their cached predictions/actions fixed.',per_fold='Resample outer-fold test parents with replacement.',pairing='Common parent multiplicities for both policies; each own accepted-case denominator unless matched.',interval='Percentile pointwise 2.5/97.5%; conditional on fitted models and routing, no refitting/rerouting; no multiplicity correction.'),
        random_distribution='1000 seeds 0..999, reset per outer batch, fixed estimators; pooled accepted-case MAE; assignment range, not a CI.',
        pooling='Sum absolute errors over all accepted OOF images / total accepted images, with per-fold Q/K. Not an unweighted fold average or a pooled re-routing.',
        predefined_outputs='Per-fold/pooled policies, paired intervals vs router at matched target coverage, random distribution, area/IoU/error-prediction diagnostics, foreground deferral composition.',
        checks='Fold0 preview features, raw Fast and reference measurements must reproduce frozen values. New refiner outputs and retrained error models intentionally differ. All five folds use exactly the previously fixed plan.',
        limitation='All 227 images belong to the same previously examined public collection. Fold0 reuses the original split; this is post-hoc internal robustness, not independent external validation.',
        hardware=platform.platform(),python=sys.version,sklearn=sklearn.__version__)
    save_json(RESEARCH/'protocol.json',protocol)
    print('Protocol written; exclusions verified; starting fixed fits.',flush=True)
    alltest=[];allrecords=[];fitinfo=[]
    run_started=time.perf_counter()
    for f in range(5):
        if time.perf_counter()-run_started>3600: raise TimeoutError('Fixed 60-minute refiner study stop reached; do not use partial results.')
        start=time.perf_counter();fd=OUT/f'fold_{f}';fd.mkdir(exist_ok=True)
        p=plan[plan.outer_fold==f].set_index('image')
        rows={s:list(df[df.image.map(p.role)==s].itertuples(index=False)) for s in ['train','dev','test']}
        rng=np.random.default_rng(SEED);xx=[];yy=[]
        for row in rows['train']:
            rgb=load_image(row,DATA);feat=pixel_features(rgb)
            with Image.open(DATA/row.mask) as im: target=(np.asarray(im)>0).ravel().astype(np.uint8)
            ix=rng.choice(len(target),min(1024,len(target)),replace=False)
            xx.append(feat[ix]);yy.append(target[ix])
        forest=HistGradientBoostingClassifier(max_iter=200,learning_rate=.1,max_leaf_nodes=31,min_samples_leaf=20,l2_regularization=1.,class_weight='balanced',early_stopping=False,random_state=SEED)
        forest.fit(np.concatenate(xx),np.concatenate(yy));del xx,yy
        print(f'fold {f}: HGB fit on {len(rows["train"])} images; measuring development',flush=True)
        dev,_=measurements(rows['dev'],forest,True)
        assert np.isfinite(dev.a1).all() and dev.a1.between(0,1).all() and 0<float(dev.a1.mean())<1
        dev.to_csv(fd/'dev_measurements.csv',index=False)
        em=[]
        for a in ['a0','a1']:
            m=make_pipeline(StandardScaler(),Ridge(alpha=1.))
            m.fit(dev[FEATURES].to_numpy(),np.abs(dev[a]-dev.reference).to_numpy());em.append(m)
        test,masks=measurements(rows['test'],forest,False);q=test[FEATURES].to_numpy()
        pred=tuple(np.clip(m.predict(q),0,1) for m in em)
        actions,est,priors=make_policies(q,test.a0.to_numpy(),test.a1.to_numpy(),pred,dev)
        test['predicted_e0']=pred[0];test['predicted_e1']=pred[1];test['outer_fold']=f
        test.to_csv(fd/'test_predictions_before_scoring.csv',index=False)
        pending=[]
        for policy in actions:
            for j,row in enumerate(rows['test']):
                pending.append(dict(outer_fold=f,image=row.image,group_id=row.group_id,policy=policy,action=actions[policy][j],estimate=float(est[policy][j])))
        rec=pd.DataFrame(pending);rec.to_csv(fd/'policy_predictions_before_scoring.csv',index=False)
        # Predictions/actions are now saved. Only now read outer test reference masks.
        ys=[];fastious=[];rfious=[]
        for row,rm in zip(rows['test'],masks):
            with Image.open(DATA/row.mask) as im:true=np.asarray(im)>0
            rgb=load_image(row,DATA);fm=predictions(np.asarray(rgb.resize((128,128),Image.Resampling.LANCZOS)))['brightness_saturation_exg']
            fm=np.asarray(Image.fromarray(np.uint8(fm)*255).resize(rgb.size,Image.Resampling.NEAREST))>0
            ys.append(float(true.mean()));fastious.append(scores(fm,true)['iou']);rfious.append(scores(rm,true)['iou'])
        del masks
        test['reference']=ys;test['fast_iou']=fastious;test['rf_iou']=rfious
        if f==0:
            olddev=pd.read_csv(ROOT/'results/public_routing_v1/dev_measurements.csv').set_index('image').loc[dev.image]
            oldtest=pd.read_csv(ROOT/'results/public_routing_v1/test_measurements.csv').set_index('image').loc[test.image]
            errors={}
            for name,now,oldm in [('dev',dev,olddev),('test',test,oldtest)]:
                for col in list(FEATURES)+['a0','reference']:
                    errors[name+'_'+col]=float(np.max(np.abs(now[col].to_numpy()-oldm[col].to_numpy())))
            assert max(errors.values())<1e-12,errors
            save_json(fd/'frozen_fast_reproduction_check.json',dict(passed=True,max_abs_difference=max(errors.values()),new_refiner_intentionally_different=True))
            print('fold0 frozen Fast/features/references reproduced. New boosted refiner IoU:',float(test.rf_iou.mean()),flush=True)
        joblib.dump(dict(segmenter=forest,error_models=em,features=FEATURES,area_baselines=priors),fd/'models.joblib',compress=3)
        test.to_csv(fd/'test_measurements.csv',index=False);alltest.append(test);allrecords.append(rec)
        meta=dict(outer_fold=f,train_images=len(rows['train']),dev_images=len(rows['dev']),test_images=len(rows['test']),elapsed_seconds=time.perf_counter()-start,
                  mean_reference_dev=priors['mean'],median_reference_dev=priors['median'],constant_refiner_error_dev=priors['constant_refiner_error'],
                  calibration_intercept=float(priors['calibration'].intercept_),calibration_slope=float(priors['calibration'].coef_[0]),
                  pre_score_predictions_sha256=digest(fd/'test_predictions_before_scoring.csv'),pre_score_actions_sha256=digest(fd/'policy_predictions_before_scoring.csv'))
        fitinfo.append(meta);save_json(fd/'fit_metadata.json',meta)
        print(f'fold {f}: completed in {meta["elapsed_seconds"]:.1f}s',flush=True)
    oof=pd.concat(alltest,ignore_index=True);rec=pd.concat(allrecords,ignore_index=True)
    assert len(oof)==227 and oof.image.nunique()==227 and set(oof.image)==set(df.image)
    assert oof.groupby('group_id').outer_fold.nunique().max()==1
    oof.to_csv(OUT/'out_of_fold_measurements.csv',index=False);rec.to_csv(OUT/'policy_predictions.csv',index=False)
    metrics=[];pairs=[];seedrows=[];random=[];diagnostics=[]
    for scope,frame in [('pooled',oof)]+[(f'fold_{f}',oof[oof.outer_fold==f].copy()) for f in range(5)]:
        records=rec[rec.image.isin(frame.image)]
        a,b,c,d,e=analyze_scope(frame,records,scope)
        metrics.extend(a);pairs.extend(b);seedrows.extend(c);random.append(d);diagnostics.append(e)
    pd.DataFrame(metrics).to_csv(OUT/'policy_metrics_pooled_and_per_fold.csv',index=False)
    pd.DataFrame(pairs).to_csv(OUT/'paired_comparisons_pooled_and_per_fold.csv',index=False)
    pd.DataFrame(seedrows).to_csv(OUT/'random_assignment_1000_seeds.csv',index=False)
    save_json(OUT/'random_assignment_summary.json',random);save_json(OUT/'diagnostics.json',[{k.replace('rf_', 'boosted_'):v for k,v in d.items()} for d in diagnostics])
    save_json(OUT/'fit_metadata.json',fitinfo)
    changed=[p for p,h in frozen.items() if not (ROOT/p).exists() or digest(ROOT/p)!=h]
    assert not changed,changed
    save_json(OUT/'COMPLETED.json',dict(status='Complete; explicitly post-hoc; paper unchanged',timestamp_utc=datetime.now(timezone.utc).isoformat(),
        all_227_images_outer_test_once=True,parents=133,excluded_validation_overlap=[],fold0_frozen_fast_reproduces=True,refiner='HistGradientBoostingClassifier',
        existing_tracked_files_checked=len(frozen),existing_tracked_files_changed=changed,protocol_sha256=digest(RESEARCH/'protocol.json'),
        code_sha256=digest(__file__)))
    pooled=pd.DataFrame(metrics).query('scope=="pooled"')
    print(pooled[['policy','accepted','refined','area_mae_pp']].to_string(index=False),flush=True)
    print('COMPLETED; all original tracked files unchanged.',flush=True)

if __name__=='__main__':
    with threadpool_limits(limits=1):main()
