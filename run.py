"""Reproducible validation-selected experiment. Run --quick for a smoke experiment."""
import argparse
import json
import time
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.metrics import f1_score, precision_score, recall_score, accuracy_score
from src.data import load, descriptions, ROOT
from src.model import LazyTopK
from src.budget_plot import plot_budget
from src.splits import split_data
from src.baselines import GRIDS, tune

# Keep the same configuration and tie-breaking order for CLI and imported calls.
METRICS = ['precision','support','lift','confidence','locality','hybrid','random','alpha_weak','proposed','no_complexity','no_diversity']


def scores(y,p):
    pred = np.asarray(p) >= .5
    return dict(macro_f1=f1_score(y,pred,labels=[0,1],average='macro',zero_division=0),
                positive_f1=f1_score(y,pred,zero_division=0),
                precision=precision_score(y,pred,zero_division=0),
                recall=recall_score(y,pred,zero_division=0), accuracy=accuracy_score(y,pred),
                cost_per_case=float(np.mean(np.where((y==1)&~pred,5,np.where((y==0)&pred,1,0)))))


def evaluate(m, x, sets, configs, seed, save_examples=False):
    probs = {c:[] for c in configs}
    sizes = {c:[] for c in configs}
    elapsed = {c:0. for c in configs}
    evidence = []
    gen_time = 0.
    for qi,(q,s) in enumerate(zip(x,sets)):
        start=time.perf_counter()
        candidates=m.candidates(q,s)
        gen_time += time.perf_counter()-start
        for cfg in configs:
            metric,k,pool=cfg
            start=time.perf_counter()
            chosen=m.select(candidates,metric,k,pool,seed+qi)
            p=m.probability(candidates,chosen)
            elapsed[cfg]+=time.perf_counter()-start
            probs[cfg].append(p)
            sizes[cfg].append((len(chosen),float(np.mean([candidates[j]['terms'] for j in chosen])) if chosen else 0))
            if save_examples and qi<5 and metric=='proposed' and k==5 and pool=='shared':
                rules=[]
                for j in chosen:
                    c=candidates[j]
                    rules.append({key:(v.tolist() if isinstance(v,np.ndarray) else sorted(v) if isinstance(v,frozenset) else v)
                                  for key,v in c.items() if key!='cover'})
                evidence.append(dict(query_position=qi,p1=p,rules=rules))
    return probs,sizes,{c:elapsed[c]+gen_time for c in configs},evidence


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true')
    ap.add_argument('--seeds',type=int,default=5)
    ap.add_argument('--split',choices=['grouped','stratified'],default='grouped')
    ap.add_argument('--datasets',nargs='+',default=['raisin','voting','german'])
    args=ap.parse_args()
    out = ROOT / 'results' / (('quick_' if args.quick else 'full_') + args.split)
    out.mkdir(parents=True,exist_ok=True)
    configs=[(metric,k,pool) for metric in METRICS for k in [1,3,5,10] for pool in ['shared','per_class']]
    configs += [('confidence',None,'shared')]
    rows=[]
    baseline_search=[]; baseline_predictions=[]
    for name in args.datasets:
        x,y,numeric=load(name)
        (out/(name+'_eda.json')).write_text(json.dumps(dict(rows=len(x),features=len(x.columns),numeric=numeric,
            class_counts=np.bincount(y).tolist(),unknown_counts=(x=='?').sum().to_dict(),
            numeric_summary=x[numeric].describe().to_dict() if numeric else {}),indent=2))
        for seed in range(1 if args.quick else args.seeds):
            train,val,test=split_data(x,y,seed,args.split)
            if args.quick:
                train=train[:100];val=val[:15];test=test[:20]
            np.savez(out/(name+'_split_%d.npz'%seed),train=train,val=val,test=test)
            a,s=descriptions(x,numeric)
            m=LazyTopK().fit(a[train],[s[i] for i in train],y[train])
            pv,_,_,_=evaluate(m,a[val],[s[i] for i in val],configs,seed)
            # Lock a configuration using validation macro-F1 only. Test curves are descriptive.
            best=max(configs,key=lambda c:scores(y[val],pv[c])['macro_f1'])
            pt,sizes,times,examples=evaluate(m,a[test],[s[i] for i in test],configs,seed,True)
            for cfg in configs:
                metric,k,pool=cfg
                rows.append(dict(dataset=name,seed=seed,method=metric,k=0 if k is None else k,pool=pool,
                    selected=cfg==best,seconds=times[cfg],rules=np.mean([v[0] for v in sizes[cfg]]),
                    terms=np.mean([v[1] for v in sizes[cfg]]),**scores(y[test],pt[cfg])))
            (out/(name+'_examples_%d.json'%seed)).write_text(json.dumps(dict(feature_names=numeric,
                test_ids=test[:5].tolist(),true_labels=y[test[:5]].tolist(),examples=examples),indent=2))
            # Evaluate a predefined threshold grid on the test set for descriptive analysis.
            # No threshold is selected or tuned here; report coverage with accepted-set F1.
            abst=[]
            for threshold in [0,.1,.2,.3,.4]:
                p=np.array(pt[best]);keep=np.abs(p-.5)>=threshold
                abst.append(dict(threshold=threshold,coverage=float(keep.mean()),
                    accepted_macro_f1=float(f1_score(y[test][keep],p[keep]>=.5,labels=[0,1],average='macro',zero_division=0)) if keep.any() else None))
            (out/(name+'_abstention_%d.json'%seed)).write_text(json.dumps(abst,indent=2))
            for label in GRIDS:
                stats, search, p = tune(x,y,numeric,train,val,test,label,seed,scores)
                rows.append(dict(dataset=name,seed=seed,method=label,k=-1,pool='baseline',
                                 selected=False,rules=np.nan,terms=np.nan,**stats))
                baseline_search.extend(dict(dataset=name,seed=seed,method=label,**v) for v in search)
                baseline_predictions.extend(dict(dataset=name,seed=seed,method=label,row=int(i),
                                                 target=int(y[i]),p1=float(v)) for i,v in zip(test,p))
            pd.DataFrame(baseline_search).to_csv(out/'baseline_validation.csv',index=False)
            pd.DataFrame(baseline_predictions).to_csv(out/'baseline_predictions.csv',index=False)
            pd.DataFrame(rows).to_csv(out/'metrics.csv',index=False)
            print(name,seed,'validation choice:',best,'test macro-F1:',scores(y[test],pt[best])['macro_f1'],flush=True)
    results=pd.DataFrame(rows)
    results.groupby(['dataset','method','k','pool'])[['macro_f1','recall','seconds','rules','terms']].agg(['mean','std']).to_csv(out/'summary.csv')
    for name in args.datasets:
        plot_budget(results, name, out, quick=args.quick)
    (out/'run.json').write_text(json.dumps(dict(**vars(args), baseline_selection='validation_macro_f1', baseline_grids=GRIDS, exploratory=True),indent=2))


if __name__=='__main__':
    main()
