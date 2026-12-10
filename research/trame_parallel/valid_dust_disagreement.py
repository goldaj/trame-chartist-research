"""Audit paired timing/masked variants with aggregate-only output."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np


def audit(t,y,a,b,prior):
    ha,hb=a>prior,b>prior
    win=(ha==y)&(hb!=y)
    loss=(hb==y)&(ha!=y)
    correct=win.astype(int)-loss.astype(int)
    m, i=np.unique(t.astype('datetime64[M]'),return_inverse=True)
    stats=np.array([[correct[(i==j)&y].sum(),correct[(i==j)&~y].sum(),
                     ((i==j)&y).sum(),((i==j)&~y).sum()] for j in range(len(m))])
    sample=np.random.default_rng(20261210).integers(len(m),size=(2000,len(m)))
    def score(p):
        return .5*(p[...,0]/p[...,2]+p[...,1]/p[...,3])
    return dict(n=len(t),win=int(win.sum()),loss=int(loss.sum()),
                delta_ba=float(score(stats.sum(0))),
                delta_brier=float(np.mean((a-y)**2-(b-y)**2)),
                delta_ci95=np.quantile(score(stats[sample].sum(1)),[.025,.975]).tolist(),
                by_year={str(j):[int(win[t.astype('datetime64[Y]')==j].sum()),
                                 int(loss[t.astype('datetime64[Y]')==j].sum())]
                         for j in np.unique(t.astype('datetime64[Y]'))})


def main(path):
    pin=sha256(path.read_bytes()).hexdigest()
    assert pin=='61819155b2bf9ff12052fc7757218fa694c0acda5b093b7508af9381a457009c'
    t=np.array(['2020-01-01','2020-01-02'],dtype='datetime64[D]')
    y=np.array([True,False]); p=np.array([.5,.5]); a=np.array([.9,.1]); b=1-a
    assert audit(t,y,a,a,p)['delta_ci95']==[0,0]
    assert audit(t,y,a,b,p)['delta_ba']==-audit(t,y,b,a,p)['delta_ba']==1
    with np.load(path,allow_pickle=False) as d:
        t=d['t'].astype('datetime64[s]')
        assert len(t)==43800 and np.all(t[:-1]<t[1:]) and t.min()>=np.datetime64('2017-01-01') and t.max()<np.datetime64('2022-01-01')
        y=d['y']; p=d['prior']
        out={'source_sha256':pin,
             'long':audit(t,y,d['cross'],d['masked_long'],p),
             'short':audit(t,y,d['timed_short'],d['masked_short'],p)}
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main(Path(sys.argv[1]))
