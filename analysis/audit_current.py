"""Check current results and write status alongside CSVs; never edits reports."""
import json
import numpy as np
import pandas as pd
from src.data import ROOT
from run import scores


def main():
    out=ROOT/'results/full_grouped'
    d=pd.read_csv(out/'metrics.csv'); v=pd.read_csv(out/'baseline_validation.csv')
    p=pd.read_csv(out/'baseline_predictions.csv'); e=pd.read_csv(out/'voting_explicit.csv')
    ev=pd.read_csv(out/'voting_validation.csv'); ep=pd.read_csv(out/'voting_selected_predictions.csv')
    order=pd.read_csv(out/'order_sensitivity.csv')
    assert len(d)==1395 and len(v)==240 and len(e)==len(ev)==445 and len(order)==1800
    assert not d.duplicated(['dataset','seed','method','k','pool']).any()
    for row in d[d.pool=='baseline'].itertuples():
        sub=v[(v.dataset==row.dataset)&(v.seed==row.seed)&(v.method==row.method)]
        best=sub.loc[sub.validation_macro_f1.idxmax()]
        assert best.params==row.params and np.isclose(best.validation_macro_f1,row.validation_macro_f1)
        pred=p[(p.dataset==row.dataset)&(p.seed==row.seed)&(p.method==row.method)]
        with np.load(out/f'{row.dataset}_split_{row.seed}.npz') as s:
            assert pred.row.tolist()==s['test'].tolist()
        assert np.isclose(scores(pred.target.to_numpy(),pred.p1.to_numpy())['macro_f1'],row.macro_f1)
    for seed in range(5):
        sub=ev[ev.seed==seed]; best=sub.loc[sub.macro_f1.idxmax()]
        selected=e[(e.seed==seed)&e.selected]
        assert len(selected)==1
        row=selected.iloc[0]
        assert (best.method,best.k,best.pool)==(row.method,row.k,row.pool)
        pred=ep[ep.seed==seed]
        assert np.isclose(scores(pred.target.to_numpy(),pred.p1.to_numpy())['macro_f1'],row.macro_f1)
    fmt=lambda s:f'{s.mean():.3f} ± {s.std():.3f}'
    lines = ['Test Macro-F1 across five splits', '',
             'Validation Macro-F1 determined the choice among 89 FCA configurations and four settings per baseline.',
             'The supplementary comparisons were designed after test results had been reviewed.',
             'Baseline timing includes the validation search. FCA timing covers candidate generation, selection and voting on test queries.', '']
    for name in ['raisin','voting','german']:
        sub=d[d.dataset==name]; lines.append(name)
        lines.append('Validation-selected FCA: '+fmt(sub[sub.selected].macro_f1))
        for method in ['logistic','tree','knn','forest']:
            lines.append(method+': '+fmt(sub[sub.method==method].macro_f1))
    lines += ['', 'Voting with explicit unknown votes, validation-selected FCA: '+fmt(e[e.selected].macro_f1),
              'FCA uses attribute sets. The baselines use one-hot encoding.', '',
              'Training order: shared pool, k = 5, 20 queries per split and three permutations']
    for (name,method),g in order.groupby(['dataset','method']):
        lines.append(f'{name}/{method}: prediction change rate={g.prediction_changed.mean():.2%}, mean top-5 Jaccard={g.top5_jaccard.mean():.3f}')
    lines.append('Ties are resolved in candidate order. Each query appears in three paired comparisons.')
    (out/'current_status.txt').write_text('\n'.join(lines),encoding='utf-8')
    print('\n'.join(lines)); print('PASS: current result counts, validation choices and predictions.')


if __name__=='__main__': main()
