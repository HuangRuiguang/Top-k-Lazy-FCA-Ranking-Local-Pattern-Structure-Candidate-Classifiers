"""Pre-specified constraint, missingness, and weak/conflicting evidence diagnostics."""
import numpy as np
import pandas as pd
from run import scores
from src.data import ROOT,load,descriptions
from src.model import LazyTopK
from src.splits import split_data

def main():
    out=ROOT/'results'/'extensions';out.mkdir(parents=True,exist_ok=True)
    rows=[];selective=[]
    for name in ['raisin','voting','german']:
        x,y,numeric=load(name)
        for seed in range(5):
            train,val,test=split_data(x,y,seed)
            for unknown in (['omit','explicit'] if name=='voting' else ['omit']):
                a,s=descriptions(x,numeric,unknown)
                m=LazyTopK().fit(a[train],[s[i] for i in train],y[train])
                predictions={z:[] for z in ['unconstrained','width_025','token_cap_5']}
                lengths={z:[] for z in predictions};fallback={z:0 for z in predictions}
                accepted={z:[] for z in ['none','weak','weak_conflict']}
                for qi in test:
                    c=m.candidates(a[qi],s[qi])
                    for variant in predictions:
                        cs=c if variant=='unconstrained' else [r for r in c if r['width']<=.25] if variant=='width_025' else [r for r in c if len(r['attrs'])<=5]
                        ix=m.select(cs,'proposed',5)
                        p=m.probability(cs,ix);predictions[variant].append(p)
                        lengths[variant].append(np.mean([cs[j]['terms'] for j in ix]) if ix else 0)
                        fallback[variant]+=not bool(ix)
                        if variant=='unconstrained':
                            weights=np.array([cs[j]['confidence'] for j in ix])
                            positive=sum(cs[j]['confidence'] for j in ix if cs[j]['label']==1)
                            agreement=max(positive,weights.sum()-positive)/weights.sum() if weights.size else 0
                            accepted['none'].append(True)
                            accepted['weak'].append(bool(ix) and abs(p-.5)>=.1)
                            accepted['weak_conflict'].append(bool(ix) and abs(p-.5)>=.1 and agreement>=.75)
                for variant,p in predictions.items():
                    if variant=='width_025' and not numeric: continue
                    if variant=='token_cap_5' and len(numeric)==x.shape[1]: continue
                    rows.append(dict(dataset=name,seed=seed,unknown=unknown,variant=variant,mean_terms=np.mean(lengths[variant]),fallback_rate=fallback[variant]/len(test),**scores(y[test],p)))
                p=np.array(predictions['unconstrained'])
                for policy,keep in accepted.items():
                    keep=np.asarray(keep)
                    selective.append(dict(dataset=name,seed=seed,unknown=unknown,policy=policy,coverage=keep.mean(),accepted_n=int(keep.sum()),
                        accepted_macro_f1=scores(y[test][keep],p[keep])['macro_f1'] if keep.any() else np.nan))
            pd.DataFrame(rows).to_csv(out/'constraints.csv',index=False)
            pd.DataFrame(selective).to_csv(out/'abstention.csv',index=False)
            print('extensions',name,seed,flush=True)

if __name__ == '__main__':
    main()
