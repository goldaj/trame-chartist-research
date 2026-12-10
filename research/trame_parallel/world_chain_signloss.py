"""Information loss when keeping only on-chain signs, not magnitudes."""
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
import json
import sys
from research.trame_parallel.world_chain_intensity import read, cl, word, PIN

def mode(c):
    return min(c, key=lambda x:(-c[x],x))

def evaluate(data, indices):
    train=defaultdict(Counter)
    monitor=defaultdict(Counter)
    base=Counter()
    for d, key, label in data:
        k=tuple(key[i] for i in indices)
        if d.year<2020:
            train[k][label]+=1
            base[label]+=1
        else:
            monitor[k][label]+=1
    default=mode(base)
    hit=lambda k,c:c[mode(train[k])] if k in train else c[default]
    return dict(n=sum(map(Counter.total, monitor.values())), keys=len(monitor),
                hits=sum(hit(k,c) for k,c in monitor.items()),
                necessary_misses=sum(c.total()-max(c.values()) for c in monitor.values()),
                unseen=sum(c.total() for k,c in monitor.items() if k not in train))

def main(path):
    h,a=read(Path(path));assert h==PIN
    assert min(a)==date(2017,1,1) and max(a)==date(2021,12,31)
    data=[]
    for d in sorted(a):
        e=d-timedelta(days=1)
        if e not in a:
            assert d==min(a);continue
        data.append((d,tuple(cl(x,y) for x,y in zip(a[d],a[e],strict=True)),word(a[d],a[e])))
    print(json.dumps({k:evaluate(data,ix) for k,ix in (("constant",()),("two",(0,2)),("three",(0,1,2)))},sort_keys=True,indent=2))

if __name__=="__main__":main(sys.argv[1])
