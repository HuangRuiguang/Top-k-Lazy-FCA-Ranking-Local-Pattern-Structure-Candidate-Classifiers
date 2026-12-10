import numpy as np
from sklearn.model_selection import train_test_split, StratifiedGroupKFold


def split_data(x, y, seed=0, mode='grouped'):
    """Keep identical feature rows together. Grouped sizes are approximately 60/20/20."""
    ids=np.arange(len(y))
    if mode=='stratified' or not x.duplicated().any():
        trainval,test=train_test_split(ids,test_size=.2,stratify=y,random_state=seed)
        train,val=train_test_split(trainval,test_size=.25,stratify=y[trainval],random_state=seed)
    else:
        # Exact row equality, not a hash-only identity check.
        import pandas as pd
        groups=pd.factorize(pd.MultiIndex.from_frame(x))[0]
        outer=StratifiedGroupKFold(n_splits=5,shuffle=True,random_state=seed)
        trainval,test=next(outer.split(x,y,groups))
        inner=StratifiedGroupKFold(n_splits=4,shuffle=True,random_state=seed)
        a,b=next(inner.split(x.iloc[trainval],y[trainval],groups[trainval]))
        train,val=trainval[a],trainval[b]
        assert not (set(groups[train]) & set(groups[val]) or set(groups[train]) & set(groups[test]) or set(groups[val]) & set(groups[test]))
    return train,val,test
