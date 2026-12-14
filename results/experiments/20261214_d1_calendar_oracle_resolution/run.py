import argparse, datetime as dt, hashlib, json
from pathlib import Path
import numpy as np

def measure(q, x, w):
    sums=np.bincount(x,weights=w)
    n=np.bincount(x)
    return dict(cells=int((n>0).sum()),median_cell=float(np.median(n[n>0])),
                singleton_cells=int((n==1).sum()),
                oracle=float(q+np.maximum(sums,0).sum()))

def run(h, path):
    config={
       'H1':(3600,'cut',43800,'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'),
       'D1':(86400,'additive',1826,'2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'),
    }
    H, key, size, wanted=config[h]
    digest=hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest==wanted
    with np.load(path,allow_pickle=False) as d:
        target=d['t'].astype('int64').ravel()
        y=d['y'].astype('int64').ravel()
        act=(d[key]>d['prior']).ravel()
    assert target.size==size and set(y)=={0,1} and np.all(np.diff(target)>0)
    assert np.all(target % H==0)
    origin=target-H
    D=[dt.datetime.fromtimestamp(int(t),dt.timezone.utc) for t in origin]
    assert set(d.year for d in D) <= {2016,2017,2018,2019,2020,2021}
    K=np.array([d.weekday()*(24 if h=='H1' else 1)+(d.hour if h=='H1' else 0) for d in D])
    M=K*12+np.array([d.month-1 for d in D])
    F=M*5+np.array([(d.day-1)//7 for d in D])
    Y=np.array([d.year for d in D])
    w=.5/np.bincount(y)[y]*np.where(act==y,-1,1)
    q=float(-w[w<0].sum())
    groups=[np.flatnonzero((Y==a)&(K==b)) for a in np.unique(Y) for b in np.unique(K)]
    null=[[],[]]
    for i in range(1,32):
        ww=w.copy()
        for ids in groups:
            ww[ids]=np.roll(w[ids],i)
        assert np.allclose(np.bincount(K,weights=ww),np.bincount(K,weights=w))
        for j,z in enumerate((M,F)):
            null[j].append(measure(q,z,ww)['oracle'])
    return dict(count=size, sha256=digest, origin_first=D[0].isoformat(),origin_last=D[-1].isoformat(),baseline=q,
                base=measure(q,K,w),month=measure(q,M,w),week_in_month=measure(q,F,w),
                null=[dict(median=float(np.median(v)),max=float(np.max(v)), min=float(np.min(v))) for v in null])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('h',choices=['H1','D1']);p.add_argument('path',type=Path)
    a=p.parse_args()
    print(json.dumps(run(a.h,a.path),indent=2))
