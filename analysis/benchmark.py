"""Check optimized coverage against reference before reporting timings."""
import json
import time
import numpy as np
from src.data import ROOT, load, descriptions
from src.model import LazyTopK

results=[]
for name in ['raisin','voting','german']:
    x,y,numeric=load(name)
    a,s=descriptions(x,numeric)
    rng=np.random.default_rng(42)
    ids=rng.permutation(len(y))
    train,queries=ids[:100],ids[100:105]
    m=LazyTopK().fit(a[train],[s[i] for i in train],y[train])
    for qi in queries:
        timing={}
        outputs={}
        for engine in ['reference','vectorized']:
            runs=[]
            for repeat in range(3):
                start=time.perf_counter()
                outputs[engine]=m.candidates(a[qi],s[qi],engine=engine)
                runs.append(time.perf_counter()-start)
            timing[engine]=float(np.median(runs))
        assert len(outputs['reference'])==len(outputs['vectorized'])
        for left,right in zip(outputs['reference'],outputs['vectorized']):
            np.testing.assert_array_equal(left['cover'],right['cover'])
            assert left['p1']==right['p1']
        results.append(dict(dataset=name,query_id=int(qi),train_size=100,
                            reference_seconds=timing['reference'],vectorized_seconds=timing['vectorized'],
                            speedup=timing['reference']/timing['vectorized']))
out=ROOT/'results'/'benchmark.json'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(results,indent=2))
print('Exact coverage agreement verified for all 15 queries. Results:',out)
