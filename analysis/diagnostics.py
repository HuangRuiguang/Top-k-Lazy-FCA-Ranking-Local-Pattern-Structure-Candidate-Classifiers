"""Current order and missing-value diagnostics using saved main splits."""
import argparse
import hashlib
import json
import numpy as np
import pandas as pd
from run import METRICS, evaluate, scores
from src.data import ROOT, load, descriptions
from src.model import LazyTopK
MAIN = ROOT / 'results/full_grouped'
OUT = MAIN

def split(name, seed):
    with np.load(MAIN / f'{name}_split_{seed}.npz') as z:
        return tuple(z[k] for k in ['train', 'val', 'test'])

def save(rows, filename):
    pd.DataFrame(rows).to_csv(OUT / filename, index=False)

def signature(c):
    return (tuple(c['lo']), tuple(c['hi']), tuple(sorted(c['attrs'])), c['label'])


def order_check():
    rows = []
    for name in ['raisin', 'voting', 'german']:
        x, y, numeric = load(name); a, sets = descriptions(x, numeric)
        for seed in range(5):
            tr, _, te = split(name, seed)
            # 20 fixed queries, selected without using labels or correctness.
            queries = te[:20]
            reference = {}
            for perm in range(4):
                ids = tr if perm == 0 else np.random.default_rng(1000 + perm).permutation(tr)
                m = LazyTopK().fit(a[ids], [sets[i] for i in ids], y[ids])
                for qi in queries:
                    c = m.candidates(a[qi], sets[qi])
                    for method in ['precision', 'proposed']:
                        ix = m.select(c, method, 5, 'shared')
                        p = m.probability(c, ix); keys = {signature(c[i]) for i in ix}
                        if perm == 0:
                            reference[(qi, method)] = (p, keys)
                            continue
                        p0, k0 = reference[(qi, method)]
                        rank = m.rank(c, method)
                        rows.append(dict(dataset=name, seed=seed, query=int(qi), permutation=perm,
                                         method=method, prediction_changed=int((p >= .5) != (p0 >= .5)),
                                         vote_absolute_change=abs(p-p0),
                                         top5_jaccard=len(keys & k0)/len(keys | k0),
                                         zero_score_fraction=float(np.mean(rank == 0))))
            save(rows, 'order_sensitivity.csv')
            print('order', name, seed, flush=True)


def voting_explicit():
    x, y, numeric = load('voting'); a, sets = descriptions(x, numeric, unknown='explicit')
    configs = [(m, k, pool) for m in METRICS for k in [1, 3, 5, 10]
               for pool in ['shared', 'per_class']] + [('confidence', None, 'shared')]
    rows, validations, predictions = [], [], []
    for seed in range(5):
        tr, va, te = split('voting', seed)
        m = LazyTopK().fit(a[tr], [sets[i] for i in tr], y[tr])
        pv, _, _, _ = evaluate(m, a[va], [sets[i] for i in va], configs, seed)
        best = max(configs, key=lambda c: scores(y[va], pv[c])['macro_f1'])
        for cfg in configs:
            metric, k, pool = cfg
            validations.append(dict(seed=seed, method=metric, k=k or 0, pool=pool,
                                    selected=cfg == best, **scores(y[va], pv[cfg])))
        pt, sizes, timing, _ = evaluate(m, a[te], [sets[i] for i in te], configs, seed)
        for cfg in configs:
            metric, k, pool = cfg
            rows.append(dict(dataset='voting', seed=seed, unknown='explicit', method=metric,
                             k=k or 0, pool=pool, selected=cfg == best,
                             rules=np.mean([z[0] for z in sizes[cfg]]),
                             terms=np.mean([z[1] for z in sizes[cfg]]),
                             seconds=timing[cfg], **scores(y[te], pt[cfg])))
        predictions.extend(dict(seed=seed, row=int(i), target=int(y[i]), p1=float(p))
                           for i, p in zip(te, pt[best]))
        save(rows, 'voting_explicit.csv'); save(validations, 'voting_validation.csv')
        save(predictions, 'voting_selected_predictions.csv')
        print('explicit voting', seed, 'selected', best, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--task', choices=['order', 'voting', 'all'], default='all')
    args = ap.parse_args()
    hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in MAIN.glob('*.npz')}
    if args.task in ['order','all']: order_check()
    if args.task in ['voting','all']: voting_explicit()
    assert all(hashlib.sha256((MAIN/n).read_bytes()).hexdigest()==v for n,v in hashes.items())
    (OUT/'diagnostics_protocol.json').write_text(json.dumps(dict(
        exploratory=True, seeds=list(range(5)), split_hashes=hashes,
        order_queries=20, order_permutations=[1001,1002,1003],
        order_methods=['precision','proposed'], k=5, pool='shared',
        voting_unknown='explicit', voting_configs=89),indent=2),encoding='utf-8')
    print('Current diagnostics updated.',flush=True)

if __name__ == '__main__': main()
