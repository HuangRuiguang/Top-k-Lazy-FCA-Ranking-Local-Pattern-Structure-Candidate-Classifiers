import json
import hashlib
import numpy as np
import pandas as pd
from src.data import ROOT,load,descriptions
from src.model import LazyTopK
from src.budget_plot import plot_budget

out=ROOT/'results/full_grouped'
df=pd.read_csv(out/'metrics.csv')
report=ROOT/'reports';report.mkdir(exist_ok=True)
checks=[]
overview = [
    '# Test Macro-F1',
    '',
    'Each entry gives the mean test Macro-F1 ± one sample standard deviation over five splits. The first FCA column uses the configuration with the highest validation Macro-F1 on each split. The second uses the same five-rule budget throughout.',
    '',
    '| Dataset | Validation-selected FCA | Proposed, shared pool, k = 5 | Random forest |',
    '|---|---|---|---|'
]
for name in ['raisin','voting','german']:
    title = {'raisin': 'Raisin', 'voting': 'Voting', 'german': 'German Credit'}[name]
    sub=df[df.dataset==name];assert len(sub)==465
    def fmt(g):return f'{g.macro_f1.mean():.3f} ± {g.macro_f1.std():.3f}'
    overview.append(f'| {title} | {fmt(sub[sub.selected])} | {fmt(sub[(sub.method=="proposed")&(sub.k==5)&(sub.pool=="shared")])} | {fmt(sub[sub.method=="forest"])} |')
    x,y,num=load(name)
    for seed in range(5):
        split=np.load(out/f'{name}_split_{seed}.npz')
        parts=[split[k] for k in ['train','val','test']]
        assert len(set(np.concatenate(parts)))==len(x) and sum(map(len,parts))==len(x)
        values=[set(map(tuple,x.iloc[ids].to_numpy())) for ids in parts]
        assert not(values[0]&values[1] or values[0]&values[2] or values[1]&values[2])
        r=sub[sub.seed==seed];assert len(r)==93 and r.selected.sum()==1
        checks.append(dict(dataset=name,seed=seed,rows=len(r),partition_sizes=list(map(len,parts))))
    plot_budget(sub, name, out)
    split=np.load(out/f'{name}_split_0.npz');train=split['train']
    a,sets=descriptions(x,num);m=LazyTopK().fit(a[train],[sets[i] for i in train],y[train])
    e=json.loads((out/f'{name}_examples_0.json').read_text())
    labels = {'raisin': ('Kecimen', 'Besni'), 'voting': ('Democrat', 'Republican'), 'german': ('Good risk', 'Bad risk')}[name]
    notes = [
        f'# {title} test cases',
        '',
        'I used the first five test records from the split with seed 0. For each record, I selected up to five rules from a shared pool using the proposed score. Row numbers start at zero.',
        '',
        'Each rule votes for its source class with a weight equal to its training precision. TP counts supporting records and FP counts counterexamples. FN and TN count the uncovered records of the same and opposite classes, respectively.',
        ''
    ]
    for i, ex in enumerate(e['examples']):
        row = e['test_ids'][i]
        truth = e['true_labels'][i]
        predicted = int(ex['p1'] >= .5)
        votes = [sum(r['precision'] for r in ex['rules'] if r['label'] == c) for c in (0, 1)]
        assert np.isclose(votes[1] / sum(votes), ex['p1'])
        notes.extend([f'## Row {row} · {labels[truth]} predicted as {labels[predicted]}', '',
                      f'**Weighted vote**  {labels[0]} {votes[0]:.4f} / {labels[1]} {votes[1]:.4f} ({ex["p1"]:.4f} of the total for {labels[1]}).', ''])
        minority = [(j, r) for j, r in enumerate(ex['rules'], 1) if r['label'] != predicted]
        if minority:
            index, rule = max(minority, key=lambda pair: pair[1]['precision'])
            if rule['fp'] == 0:
                notes.append(f'R{index} supported {labels[rule["label"]]} with perfect training precision, based on {rule["tp"]} matching records. The other class received more weight overall.')
            else:
                notes.append(f'R{index} supported {labels[rule["label"]]}. Its training precision was {rule["precision"]:.4f} ({rule["tp"]} of {rule["n"]} matching records).')
        else:
            pure = sum(r['fp'] == 0 for r in ex['rules'])
            notes.append(f'All five rules supported {labels[predicted]}. The number of rules with no training counterexamples was {pure}.')
        features = ', '.join(f'{c}={x.iloc[row][c]}' for c in x.columns)
        notes.extend(['', f'**Input**  {features}', '',
                      '| Rule | Class | TP | FP | FN | TN | Precision | Support | Lift | Locality |',
                      '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|'])
        ranking = ['','| Rule | Source row | Base score | Score at selection |','|---|---:|---:|---:|']
        premises = ['', '### Retained conditions', '']
        previous=[]
        for j,r in enumerate(ex['rules']):
            assert r['label']==int(y[train[r['source_id']]])
            assert r['tp']+r['fp']==r['n']
            assert abs(r['support']-r['tp']/np.sum(y[train]==r['label']))<1e-12
            cover=np.all((a[train]>=r['lo'])&(a[train]<=r['hi']),axis=1)
            cover &= np.array([set(r['attrs'])<=sets[k] for k in train])
            score=float(m.rank([r],'proposed')[0])
            penalty=max((np.sum(cover&old)/np.sum(cover|old) for old in previous),default=0.)
            effective=score*(1-.5*penalty);previous.append(cover)
            terms=[f'{f} ∈ [{lo:.5g}, {hi:.5g}]' for f,lo,hi in zip(num,r['lo'],r['hi'])]+r['attrs']
            notes.append(f'| R{j+1} | {labels[r["label"]]} | {r["tp"]} | {r["fp"]} | {r["fn"]} | {r["tn"]} | {r["precision"]:.4f} | {r["support"]:.4f} | {r["lift"]:.4f} | {r["locality"]:.4f} |')
            ranking.append(f'| R{j+1} | {int(train[r["source_id"]])} | {score:.6f} | {effective:.6f} |')
            premises.append(f'- **R{j+1}**  ' + (', '.join(terms) or 'Empty premise'))
        notes.extend(ranking + premises + [''])
    (report/f'{name}_five_cases.md').write_text('\n'.join(notes),encoding='utf-8')
overview += ['\nThe validation search included the option to retain all candidates. On Raisin, it selected that option for seed 2. See [Supplementary analyses](SUPPLEMENT.txt) for the comparison of fixed and tuned baselines.',
             '\nSee [Method and literature notes](../LITERATURE_ALIGNMENT.md) for definitions.']
(report/'RESULTS.md').write_text('\n'.join(overview),encoding='utf-8')
(ROOT/'results/audit.json').write_text(json.dumps(dict(checks=checks,rows=len(df),source_sha256=hashlib.sha256((ROOT/'src/model.py').read_bytes()).hexdigest()),indent=2))
print('PASS: 1395 rows; 15 isolated partitions; example source labels/support formulas checked.')
print('\n'.join(overview[:8]))
