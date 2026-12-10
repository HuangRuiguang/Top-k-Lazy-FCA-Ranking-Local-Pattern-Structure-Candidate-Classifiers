"""Fixed unseen queries, five resampled training pools; exact-description comparisons."""
import itertools
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from src.data import load, descriptions, ROOT
from src.model import LazyTopK
from src.splits import split_data

def signature(c):
    return (tuple(c['lo']),tuple(c['hi']),tuple(sorted(c['attrs'])))

def main():
    out=ROOT/'results'/'stability';out.mkdir(parents=True,exist_ok=True)
    pairs=[];predictions=[]
    for name in ['raisin','voting','german']:
        x,y,numeric=load(name);a,s=descriptions(x,numeric)
        tr,va,te=split_data(x,y,2026)
        development=np.concatenate([tr,va]);queries=te[:10]
        groups=pd.factorize(pd.MultiIndex.from_frame(x.iloc[development]))[0]
        unique=np.unique(groups)
        histories={}
        for seed in range(5):
            rng=np.random.default_rng(seed)
            chosen=rng.choice(unique,size=max(1,int(.8*len(unique))),replace=False)
            ids=development[np.isin(groups,chosen)]
            m=LazyTopK().fit(a[ids],[s[i] for i in ids],y[ids])
            for qi in queries:
                c=m.candidates(a[qi],s[qi]);keys=[(signature(z),z['label']) for z in c]
                for method in ['purity','confidence','proposed']:
                    rank=m.rank(c,method);selected=m.select(c,method,5)
                    p=m.probability(c,selected)
                    histories[(int(qi),method,seed)]=(dict(zip(keys,rank)),set(keys[i] for i in selected))
                    predictions.append(dict(dataset=name,query=int(qi),seed=seed,method=method,p1=p,target=int(y[qi]),train_n=len(ids)))
            print('stability',name,seed,flush=True)
        for qi in queries:
            for method in ['purity','confidence','proposed']:
                for i,j in itertools.combinations(range(5),2):
                    r1,t1=histories[(int(qi),method,i)];r2,t2=histories[(int(qi),method,j)]
                    common=sorted(r1.keys()&r2.keys());u=[r1[z] for z in common];v=[r2[z] for z in common]
                    rho=float(spearmanr(u,v).statistic) if len(common)>2 and np.std(u)>0 and np.std(v)>0 else None
                    pairs.append(dict(dataset=name,query=int(qi),method=method,seed_a=i,seed_b=j,
                        common_candidates=len(common),score_spearman=rho,top5_jaccard=len(t1&t2)/max(1,len(t1|t2))))
        pd.DataFrame(pairs).to_csv(out/'pairs.csv',index=False)
        pd.DataFrame(predictions).to_csv(out/'predictions.csv',index=False)
    pd.DataFrame(pairs).groupby(['dataset','method'])[['common_candidates','score_spearman','top5_jaccard']].mean().to_csv(out/'summary.csv')
    (out/'protocol.json').write_text(json.dumps(dict(holdout_seed=2026,query_count=10,training_group_fraction=.8,seeds=list(range(5)),
       note='Spearman compares base scores on identical descriptions shared by two pools; proposed greedy diversity order is assessed by top-5 Jaccard, not Spearman. Pairs are dependent. No significance claim.'),indent=2))

if __name__ == '__main__':
    main()
