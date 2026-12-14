import json
import numpy as np
from collections import defaultdict

def fit(x,y,k):
    n=np.bincount(x,minlength=k)
    p=np.bincount(x,weights=y,minlength=k)
    return n,p*y.size>n*y.sum()

def ba(pred,y):
    return float((pred[y==1].mean()+1-pred[y==0].mean())/2)

def run():
    results=defaultdict(list)
    for seed in range(32):
        rng=np.random.default_rng(seed)
        x,m=rng.integers(4096,size=(2,4096))
        u,v=rng.random((2,4096))
        for mode in ("iid","signal"):
            y=(u < (.5 if mode=="iid" else .3+.4*(x%2))).astype(int)
            z=(v < (.5 if mode=="iid" else .3+.4*(m%2))).astype(int)
            _,fallback=fit(x%4,y,4)
            last=-1
            for k in (4,64,1024,4096):
                a,b=x%k,m%k
                n,table=fit(a,y,k)
                changed=z.copy()
                changed[2048:]^=1
                xa,ya=np.r_[a,b],np.r_[y,changed]
                _,mirror=fit(xa[:len(a)],ya[:len(a)],k)
                assert np.array_equal(table[b],mirror[b])
                _,oracle=fit(b,z,k)
                sc=ba(oracle[b],z)
                assert sc+1e-12>=last
                last=sc
                safe=np.where(n[b]>=8,table[b],fallback[m%4])
                results[f"{mode}:{k}"].append([float((n[b]>0).mean()),sc,ba(table[b],z),ba(safe,z)])
    return {"columns":["seen","oracle","train","train_backoff"],"means":{key:np.mean(val,axis=0).tolist() for key,val in results.items()}}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
