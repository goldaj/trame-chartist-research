from itertools import product, accumulate, combinations
from collections import defaultdict
import json
from gram import emit

def brute(w):
    x=[0,*accumulate(w)]
    for k in range(2,len(x)):
        hits=set()
        for i,j in combinations(range(k),2):
            for s in (-1,1):
                if s*(x[i]-x[j])>=2 and s*(x[k]-x[j])>=2: hits.add(s)
        if hits:return k,sum(hits)
    return 0,0

def main():
    prefixes={}
    n=0
    for w in product((-1,0,1),repeat=8):
        result=emit(w,True)
        assert brute(w)==result
        n+=1
        k,s=result
        if k:
            assert w[:k] not in prefixes or prefixes[w[:k]]==s
            prefixes[w[:k]]=s
    out={}
    for name in ('full','minus_terminal','minus_histogram_and_terminal'):
        groups=defaultdict(dict)
        for w,s in prefixes.items():
            x=[0,*accumulate(w)]
            key=(len(w),min(x),max(x))
            if name!='minus_histogram_and_terminal': key+=tuple(w.count(q) for q in (-1,0,1))
            if name=='full': key+=(x[-1],)
            groups[key].setdefault(s,w)
        mixed=[g for g in groups.values() if len(g)>1]
        out[name]=dict(classes=len(groups),mixed=len(mixed),fixture=mixed[0] if mixed else None)
    print(json.dumps(dict(words=n,prefixes=len(prefixes),results=out),indent=2))
if __name__=="__main__":main()
