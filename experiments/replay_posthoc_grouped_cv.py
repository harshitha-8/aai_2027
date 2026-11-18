"""Verify the separate post-hoc cached study without public images or model loading.
Usage: python experiments/replay_posthoc_grouped_cv.py [--out /tmp/replay]
"""
from pathlib import Path
import argparse, json, hashlib, sys
import numpy as np
import pandas as pd
from posthoc_nested_grouped_cv import analyze_scope, make_policies, FEATURES

ROOT=Path(__file__).resolve().parents[1]
RESULT=ROOT/'results/posthoc_nested_grouped_cv_2026_11_18'

def close(a,b,name):
    np.testing.assert_allclose(a,b,rtol=1e-10,atol=1e-10,err_msg=name,equal_nan=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path);args=ap.parse_args()
    oof=pd.read_csv(RESULT/'out_of_fold_measurements.csv')
    records=pd.read_csv(RESULT/'policy_predictions.csv')
    plan=pd.read_csv(RESULT/'fold_plan.csv')
    assert len(oof)==oof.image.nunique()==227 and oof.group_id.nunique()==133
    assert oof.groupby('group_id').outer_fold.nunique().eq(1).all()
    assert plan[plan.role=='test'].groupby('image').size().eq(1).all()
    assert plan.groupby(['outer_fold','group_id']).role.nunique().eq(1).all()
    saved=pd.read_csv(RESULT/'policy_metrics_pooled_and_per_fold.csv')
    paired=pd.read_csv(RESULT/'paired_comparisons_pooled_and_per_fold.csv')
    observed=[];differences=[];random=[];seedrows=[];diag=[]
    for f in range(5):
        test=oof[oof.outer_fold==f].copy();dev=pd.read_csv(RESULT/f'fold_{f}/dev_measurements.csv')
        actions,est,_=make_policies(test[FEATURES].to_numpy(),test.a0.to_numpy(),test.a1.to_numpy(),
            (test.predicted_e0.to_numpy(),test.predicted_e1.to_numpy()),dev)
        Q=int(np.ceil(.75*len(test)));K=int(np.floor(.25*len(test)))
        for policy in actions:
            r=records[(records.outer_fold==f)&(records.policy==policy)].set_index('image').loc[test.image]
            assert np.array_equal(actions[policy],r.action.to_numpy()),(f,policy)
            close(est[policy],r.estimate.to_numpy(),f'{f} {policy} estimates')
            if policy.endswith('_75'):
                assert (actions[policy]!='D').sum()==Q,(f,policy)
                assert (actions[policy]=='R').sum()<=K,(f,policy)
        train=set(plan[(plan.outer_fold==f)&(plan.role=='train')].group_id)
        devp=set(dev.group_id);testp=set(test.group_id)
        assert not(train&devp or train&testp or devp&testp)
    for scope,frame in [('pooled',oof)]+[(f'fold_{f}',oof[oof.outer_fold==f]) for f in range(5)]:
        m,p,s,r,d=analyze_scope(frame,records[records.image.isin(frame.image)],scope)
        observed.extend(m);differences.extend(p);seedrows.extend(s);random.append(r);diag.append(d)
    fresh=pd.DataFrame(observed).sort_values(['scope','policy']).reset_index(drop=True)
    existing=saved.sort_values(['scope','policy']).reset_index(drop=True)
    assert list(fresh.columns)==list(existing.columns)
    for col in fresh:
        if col in ['scope','policy']:assert fresh[col].equals(existing[col])
        else:close(fresh[col].to_numpy(float),existing[col].to_numpy(float),col)
    freshp=pd.DataFrame(differences).sort_values(['scope','comparator']).reset_index(drop=True)
    oldp=paired.sort_values(['scope','comparator']).reset_index(drop=True)
    for col in ['comparator_minus_router_pp','paired_parent_bootstrap_lo_pp','paired_parent_bootstrap_hi_pp']:
        close(freshp[col],oldp[col],col)
    oldseeds=pd.read_csv(RESULT/'random_assignment_1000_seeds.csv').sort_values(['scope','seed'])
    newseeds=pd.DataFrame(seedrows).sort_values(['scope','seed'])
    close(newseeds.area_mae_pp,oldseeds.area_mae_pp,'1000-seed random results')
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
        fresh.to_csv(args.out/'replayed_policy_metrics.csv',index=False)
        freshp.to_csv(args.out/'replayed_paired_comparisons.csv',index=False)
        (args.out/'verification.json').write_text(json.dumps(dict(passed=True,images=227,parents=133,folds=5,
            policies_per_fold=int(len(records)/227),policy_metric_rows=len(fresh),paired_rows=len(freshp),
            checked='Disjoint parent roles; complete OOF coverage; cached actions/estimates from dev-only controls; per-fold budgets; all pooled/per-fold MAEs and 2000-parent-bootstrap intervals; all 6000 random-seed results.'),indent=2)+'\n')
    print('PASS: all 227 OOF images, 5 disjoint-parent folds, cached policy actions/estimates, all MAEs, paired intervals, and random-seed results replayed.')
    print(fresh[fresh.scope=='pooled'][['policy','accepted','refined','area_mae_pp']].to_string(index=False))

if __name__=='__main__':main()
