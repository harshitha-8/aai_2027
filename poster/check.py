"""Recompute headline metrics from cached predictions with the Python standard library."""
import csv
from pathlib import Path
from statistics import mean, median

results = Path(__file__).resolve().parents[1] / 'results'


def rows(path):
    with (results / path).open(newline='') as source:
        return list(csv.DictReader(source))


def check(label, actual, expected):
    rounded = tuple(round(x, 2) for x in actual)
    if rounded != expected:
        raise ValueError(f'{label}: got {rounded}, expected {expected}')
    print(label, rounded)


def score(truth, router, prior):
    if router.keys() != prior.keys():
        raise ValueError('Router and median must cover identical images')
    return (100 * mean(abs(truth[i] - router[i]) for i in router),
            100 * mean(abs(truth[i] - prior[i]) for i in router),
            100 * sum(truth[i] for i in router) / sum(truth.values()))


public = Path('public_routing_v1')
test = [r for r in rows(public / 'test_predictions.csv') if r['policy'] == 'error_router']
truth = {r['image']: float(r['reference']) for r in test}
router = {r['image']: float(r['a1' if r['action'] == 'R' else 'a0'])
          for r in test if r['action'] != 'D'}
constant = median(float(r['reference']) for r in rows(public / 'dev_measurements.csv'))
check('Held-out counts', [len(truth), len(router), sum(r['action']=='R' for r in test)], (40,30,10))
check('Held-out RF', score(truth, router, dict.fromkeys(router, constant)), (3.74,3.52,51.83))
check('Random median', [float(r['mae_pp']) for r in rows('dense_test_routing/dense_curves.csv')
                        if r['policy']=='random_median' and r['accepted']=='30'], (7.33,))

for study, n_refined, expected in [
        ('nested_grouped_cv',52,(4.44,3.52,58.34,6.01)),
        ('boosted_refiner',22,(4.09,3.85,63.42,8.63))]:
    root = Path(f'posthoc_{study}_2026_11_18')
    truth = {r['image']:float(r['reference']) for r in rows(root / 'out_of_fold_measurements.csv')}
    predictions = rows(root / 'policy_predictions.csv')

    def estimates(policy):
        return {r['image']:float(r['estimate']) for r in predictions
                if r['policy']==policy and r['action']!='D'}

    router = estimates('error_router_75')
    random = estimates('random_routing_75')
    refined = sum(r['action']=='R' and r['policy']=='error_router_75' for r in predictions)
    check('Pooled counts', [len(truth),len(router),refined], (227,171,n_refined))
    check(study, (*score(truth,router,estimates('development_median_75')),
                  100*mean(abs(truth[i]-random[i]) for i in random)), expected)
