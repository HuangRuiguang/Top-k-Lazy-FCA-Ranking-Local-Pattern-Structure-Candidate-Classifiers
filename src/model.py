"""GitHub-conformant source-labelled candidates. Literature-inspired extensions are explicit."""
import numpy as np


class LazyTopK:
    def fit(self, numeric, sets, y):
        self.x = np.asarray(numeric, dtype=float)
        self.sets = list(sets)
        self.y = np.asarray(y, dtype=int)
        self.scale = np.ptp(self.x, axis=0)
        self.scale[self.scale == 0] = 1
        self.prior = float(np.mean(self.y))
        self.tokens = sorted(set().union(*self.sets))
        self.token_index = {t: i for i, t in enumerate(self.tokens)}
        self.incidence = np.array([[t in s for t in self.tokens] for s in self.sets], dtype=bool)
        return self

    def candidates(self,q,attrs,engine='vectorized',max_terms=None):
        q=np.asarray(q,dtype=float)
        totals=np.bincount(self.y,minlength=2)
        records=[];seen=set();coverage_cache={}
        for source_id,(row,source,label) in enumerate(zip(self.x,self.sets,self.y)):
            label=int(label)
            lo,hi=np.minimum(q,row),np.maximum(q,row)
            common=frozenset(attrs & source)
            description=(tuple(lo),tuple(hi),tuple(sorted(common)))
            key=(description,label)  # same premise with opposite consequents must survive
            terms=len(q)+len(common)
            if key in seen or (max_terms is not None and terms>max_terms):continue
            seen.add(key)
            if description in coverage_cache:
                covered=coverage_cache[description]
            elif engine=='reference':
                covered=np.array([np.all(r>=lo) and np.all(r<=hi) and common<=s for r,s in zip(self.x,self.sets)])
            else:
                covered=np.all((self.x>=lo)&(self.x<=hi),axis=1)
                if common:covered &= self.incidence[:,[self.token_index[t] for t in common]].all(axis=1)
            coverage_cache[description]=covered
            tp=int(np.sum(covered & (self.y==label)));fp=int(np.sum(covered & (self.y!=label)))
            pc=int(totals[label]);nc=int(totals[1-label]);n=tp+fp
            precision=tp/n
            support=tp/pc
            fp_rate=fp/nc if nc else 0.
            prior=pc/len(self.y)
            width=float(np.mean((hi-lo)/self.scale)) if len(q) else 0.
            # Depends only on query and candidate, not the first generating source.
            set_locality=len(common)/len(attrs) if attrs else 1.
            locality=(1/(1+width))*set_locality
            confidence=(tp+1)/(n+2)
            positive=int(self.y[covered].sum())
            records.append(dict(lo=lo,hi=hi,attrs=common,cover=covered,source_id=source_id,
                n=n,label=label,tp=tp,fp=fp,fn=pc-tp,tn=nc-fp,precision=precision,purity=precision,
                support=support,coverage_fraction=n/len(self.y),prior=prior,lift=precision/prior,
                fp_rate=fp_rate,confidence=confidence,locality=locality,terms=terms,width=width,
                compactness=1/(1+terms),p1=(positive+1)/(n+2)))
        return records

    @staticmethod
    def rank(candidates,metric):
        if metric in ['precision','purity','support','lift','confidence','locality','compactness']:
            return np.array([c[metric] for c in candidates])
        if metric in ['hybrid','alpha_weak']:
            return np.array([c['precision']*c['locality'] for c in candidates])
        if metric in ['proposed','no_complexity','no_diversity']:
            # Own extension: class-normalized supporter/opposer separation.
            # Not a formula attributed to any of the six papers.
            return np.array([max(0.,c['support']-c['fp_rate'])*c['precision']*c['locality']/
                (1 if metric=='no_complexity' else np.sqrt(1+c['terms'])) for c in candidates])
        if metric=='random':return np.zeros(len(candidates))
        raise ValueError('Unknown ranking metric: '+metric)

    def select(self,candidates,metric='proposed',k=5,pool='shared',seed=0):
        if not candidates:return []
        if metric=='alpha_weak':
            valid=[i for i,c in enumerate(candidates) if c['fp_rate']<=.1]
            return [valid[j] for j in self.select([candidates[i] for i in valid],'hybrid',k,pool,seed)]
        if k is None:return list(range(len(candidates)))
        budget=min(k,len(candidates));score=self.rank(candidates,metric)
        if metric=='random':score=np.random.default_rng(seed).random(len(candidates))
        labels=np.array([c['label'] for c in candidates]);available=np.ones(len(candidates),dtype=bool)
        diverse=metric in ['proposed','no_complexity']
        covers=np.stack([c['cover'] for c in candidates]) if diverse else None
        counts=covers.sum(axis=1) if diverse else None
        redundancy=np.zeros(len(candidates));selected=[];quotas=[budget//2]*2;used=[0,0]
        for step in range(budget):
            eligible=available.copy()
            # Equal total budget. For odd k the extra slot is score-selected, not majority-selected.
            if pool=='per_class' and step<2*(budget//2):
                eligible &= np.array([used[c]<quotas[c] for c in labels])
                if not eligible.any():eligible=available.copy()
            adjusted=np.where(eligible,score*(1-.5*redundancy),-np.inf)
            best=int(np.argmax(adjusted));selected.append(best);available[best]=False;used[labels[best]]+=1
            if diverse:
                intersection=(covers & covers[best]).sum(axis=1)
                redundancy=np.maximum(redundancy,intersection/np.maximum(1,counts+counts[best]-intersection))
        return selected

    def probability(self,candidates,indices):
        if not indices:return self.prior
        # Explicit consequent voting, with precision as nonnegative reliability weight.
        weights=np.array([candidates[i]['precision'] for i in indices])
        labels=np.array([candidates[i]['label'] for i in indices])
        return float(np.average(labels,weights=weights)) if weights.sum() else self.prior
