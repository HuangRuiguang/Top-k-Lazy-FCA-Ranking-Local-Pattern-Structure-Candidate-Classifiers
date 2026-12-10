"""Decision-tree local path length versus fixed proposed top-5 evidence."""
import json
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder,StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import make_pipeline
from src.data import load,ROOT
from src.splits import split_data

metrics=pd.read_csv(ROOT/'results/full_grouped/metrics.csv')
rows=[]
for name in ['raisin','voting','german']:
    x,y,num=load(name);cat=[c for c in x.columns if c not in num]
    for seed in range(5):
        tr,va,te=split_data(x,y,seed)
        prep=ColumnTransformer([('num',StandardScaler(),num),('cat',OneHotEncoder(handle_unknown='ignore'),cat)])
        record=metrics[(metrics.dataset==name)&(metrics.seed==seed)&(metrics.method=='tree')].iloc[0]
        tree=DecisionTreeClassifier(random_state=seed,**json.loads(record.params))
        pipe=make_pipeline(prep,tree);pipe.fit(x.iloc[tr],y[tr])
        z=prep.transform(x.iloc[te]);length=np.asarray(tree.decision_path(z).sum(axis=1)).ravel()-1
        rows.append(dict(dataset=name,seed=seed,mean_tree_path_tests=float(length.mean()),max_tree_path_tests=int(length.max()),tree_leaves=tree.get_n_leaves()))
out=ROOT/'results'/'compactness';out.mkdir(parents=True,exist_ok=True)
pd.DataFrame(rows).to_csv(out/'tree_paths.csv',index=False)
print('Saved 15 decision-tree path summaries.')
