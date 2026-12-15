from itertools import product
from collections import Counter
import json

N=6
stats=Counter()
for delays in product((1,2,3), repeat=N):
    arrival=[i+d for i,d in enumerate(delays)]
    order=sorted(range(N),key=lambda i:(arrival[i],i))
    stats['delay_paths']+=1
    stats['out_of_order_paths']+=order!=list(range(N))
    stats['misassigned_by_fifo']+=sum(i!=j for i,j in enumerate(order))
    masks=[tuple(i for i in order if arrival[i]<=t) for t in range(N)]
    assert all(all(i<t for i in m) for t,m in enumerate(masks))
    for labels in product((0,1), repeat=N):
        preds=[labels[m[-1]] if m else 0 for m in masks]
        for i in range(N):
            altered=list(labels);altered[i]^=1
            q=[altered[m[-1]] if m else 0 for m in masks]
            assert all(p==v for t,(p,v) in enumerate(zip(preds,q)) if t<arrival[i])
        fifo=[labels[i] for i in order]
        fast=[0]+list(labels[:-1])
        a=sum(p==y for p,y in zip(preds,labels))
        b=sum(p==y for p,y in zip(preds,fifo))
        c=sum(p==y for p,y in zip(fast,labels))
        stats.update(paths=1,predictions=N,correct_indexed=a,correct_fifo=b,correct_ideal_latency=c,
            fifo_changes_score=b!=a,fifo_higher=b>a,fifo_lower=b<a,
            ideal_changes_score=c!=a,ideal_higher=c>a,ideal_lower=c<a)
print(json.dumps(dict(stats),indent=2,sort_keys=True))
