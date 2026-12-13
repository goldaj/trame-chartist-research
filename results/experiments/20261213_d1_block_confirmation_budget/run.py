from datetime import datetime,timezone
from math import ceil,sqrt
from pathlib import Path
from statistics import NormalDist
import hashlib,sys,json
import numpy as np
H=86400
Z=NormalDist().inv_cdf
def unfold(t,v,span):
    i=(t-t.min())//(span*H);n=np.bincount(i);s=np.bincount(i,weights=v)
    return s[n==span]/span, len(n)-int((n==span).sum())
assert unfold(np.array([0,H,2*H,4*H,5*H]),np.arange(5),2)[1]==1
def run(f):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
    with np.load(f,allow_pickle=False) as d:t,y,prior,p=(d[k] for k in ('t','y','prior','additive'))
    y=y.astype(bool); good=(p>prior)==y
    assert (t%H==0).all() and (np.diff(t)>0).all() and t.max()<datetime(2022,1,1,tzinfo=timezone.utc).timestamp()
    assert np.array_equal(t,np.arange(int(datetime(2017,1,1,tzinfo=timezone.utc).timestamp()),int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp()),H))
    freq=y.mean();m1=good[y].mean();m0=good[~y].mean()
    v=np.where(y,.5*(good-m1)/freq,.5*(good-m0)/(1-freq))
    iid=v.std(ddof=1);out={'n':len(t),'twin':float(50*(m1+m0)),'iid_influence_sd':float(iid),'design':{}}
    for d,k in [(d,k) for d in (1,7,28,56) for k in sorted({0,d//2})]:
        z,dropped=unfold(t[k:],v[k:],d);sd=float(z.std(ddof=1));A={}
        for mult in (1,1.5):
            n=lambda f:ceil(((Z(.95)+Z(.8))*sd*mult/(f-.6))**2)
            A[str(mult)]=dict(
                durations_days={str(f):{'normal':d*n(f),'minimum_20_blocks':d*max(20,n(f))} for f in (.605,.61,.62,.63)},
                nominal_pct_for_days={str(k):100*(.6+Z(.95)*sd*mult/sqrt(k//d)) for k in (84,168,336)})
        out['design'][f'{d}d_offset{k}']=dict(blocks=len(z),dropped_blocks=dropped,sd=sd,design_factor=sd**2*d/iid**2,scenarios=A)
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
