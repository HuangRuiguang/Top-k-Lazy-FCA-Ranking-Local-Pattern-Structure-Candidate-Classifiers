"""Dataset audit plus training-only exploratory plots. No automatic outlier removal."""
import json
import math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from src.data import ROOT, load
from src.splits import split_data


def main():
    out=ROOT/'results'/'eda'
    out.mkdir(parents=True,exist_ok=True)
    summaries=[]
    notes = ['# Exploratory data analysis\n',
             'I checked class counts, missing values and duplicate records across each full dataset. Distributions, correlations and outlier summaries use only the training partition for seed 0. I retained observations flagged as outliers.\n']
    for name in ['raisin','voting','german']:
        x,y,numeric=load(name)
        trainval,test=train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=0)
        train,val=train_test_split(trainval,test_size=.25,stratify=y[trainval],random_state=0)
        ordinary_train,ordinary_test=train.copy(),test.copy()
        train,val,test=split_data(x,y,0)
        frame=x.iloc[train]
        full=x.assign(target=y)
        hashes=pd.util.hash_pandas_object(x,index=False).to_numpy()
        overlap=len(set(hashes[ordinary_train]) & set(hashes[ordinary_test]))
        conflicts=int(full.groupby(list(x.columns),dropna=False).target.nunique().gt(1).sum())
        missing=x.isna() | x.eq('?')
        summary=dict(dataset=name,rows=len(x),features=x.shape[1],numeric=len(numeric),
                     categorical=x.shape[1]-len(numeric),class_0=int((y==0).sum()),class_1=int((y==1).sum()),
                     missing_cells=int(missing.sum().sum()),duplicate_feature_rows=int(x.duplicated().sum()),
                     duplicate_labeled_rows=int(full.duplicated().sum()),conflicting_feature_groups=conflicts,
                     train=len(train),validation=len(val),test=len(test),ordinary_train_test_shared_feature_patterns=overlap,
                     grouped_train_test_shared_feature_patterns=len(set(hashes[train]) & set(hashes[test])))
        summaries.append(summary)
        pd.DataFrame({'feature':x.columns,'representation':['interval' if c in numeric else 'token' for c in x.columns],
                      'dtype':x.dtypes.astype(str).values,'missing_full':missing.sum().values,
                      'unique_training':frame.nunique(dropna=False).values}).to_csv(out/(name+'_features.csv'),index=False)
        np.savez(out/(name+'_split_0.npz'),train=train,val=val,test=test)
        fig,ax=plt.subplots(figsize=(6,4))
        for i,(label,ids) in enumerate([('Train',train),('Validation',val),('Test',test)]):
            counts=np.bincount(y[ids],minlength=2)
            ax.bar(np.arange(2)+(i-1)*.23,counts,width=.23,label=label)
        ax.set(xticks=[0,1],xticklabels=['Class 0','Class 1'],ylabel='Rows',title=name+' | split balance')
        ax.legend();fig.tight_layout();fig.savefig(out/(name+'_balance.png'),dpi=150);plt.close(fig)
        if numeric:
            frame[numeric].describe().T.to_csv(out/(name+'_training_numeric.csv'))
            fig,axes=plt.subplots(math.ceil(len(numeric)/3),3,figsize=(13,3.2*math.ceil(len(numeric)/3)))
            for ax,c in zip(axes.flat,numeric):
                bins=np.histogram_bin_edges(frame[c],bins=20)
                for label in [0,1]:
                    ax.hist(frame.loc[y[train]==label,c],bins=bins,alpha=.5,label='Class '+str(label))
                ax.set(title=c,ylabel='Training rows');ax.legend(fontsize=8)
            for ax in list(axes.flat)[len(numeric):]: ax.axis('off')
            fig.suptitle(name+' | training distributions');fig.tight_layout();fig.savefig(out/(name+'_distributions.png'),dpi=150);plt.close(fig)
            corr=frame[numeric].corr()
            fig,ax=plt.subplots(figsize=(8,7))
            im=ax.imshow(corr,vmin=-1,vmax=1,cmap='coolwarm')
            ax.set(xticks=range(len(numeric)),yticks=range(len(numeric)),xticklabels=numeric,yticklabels=numeric,title=name+' | training Pearson correlation')
            plt.setp(ax.get_xticklabels(),rotation=45,ha='right');fig.colorbar(im,ax=ax);fig.tight_layout();fig.savefig(out/(name+'_correlation.png'),dpi=150);plt.close(fig)
            q1,q3=frame[numeric].quantile(.25),frame[numeric].quantile(.75)
            flags=(frame[numeric].lt(q1-1.5*(q3-q1)) | frame[numeric].gt(q3+1.5*(q3-q1)))
            flags.sum().rename('training_iqr_flag_count').to_csv(out/(name+'_outlier_flags.csv'))
        categorical=[c for c in x.columns if c not in numeric]
        if categorical:
            records=[]
            fig,axes=plt.subplots(math.ceil(len(categorical)/4),4,figsize=(15,3*math.ceil(len(categorical)/4)))
            for ax,c in zip(axes.flat,categorical):
                tab=pd.crosstab(frame[c],y[train]).reindex(columns=[0,1],fill_value=0)
                tab.plot.bar(ax=ax,rot=45,legend=False);ax.set(title=c,xlabel='',ylabel='Training rows')
                for value,row in tab.iterrows():
                    records.append(dict(feature=c,value=value,class_0=int(row[0]),class_1=int(row[1])))
            for ax in list(axes.flat)[len(categorical):]: ax.axis('off')
            fig.suptitle(name+' | training categories (blue=0, orange=1)');fig.tight_layout();fig.savefig(out/(name+'_categories.png'),dpi=150);plt.close(fig)
            pd.DataFrame(records).to_csv(out/(name+'_training_frequencies.csv'),index=False)
        title = {'raisin': 'Raisin', 'voting': 'Congressional Voting Records', 'german': 'German Credit'}[name]
        notes.extend([
            f'## {title}\n',
            f"{len(x)} records, {x.shape[1]} features and {summary['missing_cells']} missing or unknown entries. Class 0 contains {summary['class_0']} records and class 1 contains {summary['class_1']}.\n",
            f"Repeated rows beyond the first occurrence: {summary['duplicate_feature_rows']}. Feature patterns with conflicting labels: {conflicts}. Patterns shared by training and test sets under a row-wise split: {overlap}.\n"
        ])
        if overlap:
            notes.append('Grouping identical feature patterns kept each pattern in a single partition. The training figures use this grouped split.\n')
        if name == 'raisin':
            notes.append('Kecimen is class 0 and Besni is class 1. Each rule uses seven numerical intervals. The correlation plot shows which measurements may convey similar information.\n')
        elif name == 'voting':
            notes.append('Democrats are class 0 and Republicans are class 1. A question mark denotes an unknown vote. The main analysis keeps the record and omits that vote. A separate comparison encodes it explicitly. Different legislators can share the same voting pattern.\n')
        else:
            notes.append('Good credit risk is class 0 and bad credit risk is class 1. A2, A5, A8, A11, A13, A16 and A18 are numerical. The other fields are categorical. The evaluation records Macro-F1, bad-risk recall and misclassification cost with a 5:1 cost ratio.\n')
    pd.DataFrame(summaries).to_csv(out/'overview.csv',index=False)
    (out/'overview.json').write_text(json.dumps(summaries,indent=2),encoding='utf-8')
    (out/'EDA_README.md').write_text('\n'.join(notes),encoding='utf-8')
    print(pd.DataFrame(summaries).to_string(index=False))


if __name__=='__main__': main()
