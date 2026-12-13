from datetime import datetime,timezone
from math import ceil,sqrt
from pathlib import Path
from statistics import NormalDist
import hashlib,sys,json
import numpy as np
H=3600
Z=NormalDist().inv_cdf
def unfold(t,v,span):
    i=(t-t.min())//(span*H);n=np.bincount(i);s=np.bincount(i,weights=v)
    return s[n==span]/span, len(n)-int((n==span).sum())
assert unfold(np.array([0,H,2*H,4*H,5*H]),np.arange(5),2)[1]==1
def run(f):
    assert hashlib.sha256(Path(f).read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
    with np.load(f,allow_pickle=False) as d:t,y,prior,p=(d[k] for k in ('t','y','prior','cut'))
    y=y.astype(bool); good=(p>prior)==y
    assert (t%H==0).all() and (np.diff(t)>0).all() and t.max()<datetime(2022,1,1,tzinfo=timezone.utc).timestamp()
    freq=y.mean();m1=good[y].mean();m0=good[~y].mean()
    v=np.where(y,.5*(good-m1)/freq,.5*(good-m0)/(1-freq))
    iid=v.std(ddof=1);out={'n':len(t),'cut':float(50*(m1+m0)),'iid_influence_sd':float(iid),'design':{}}
    for d in (7,28):
        z,dropped=unfold(t,v,24*d);sd=float(z.std(ddof=1));A={}
        for mult in (1,1.5):
            n=lambda f:ceil(((Z(.95)+Z(.8))*sd*mult/(f-.6))**2)
            A[str(mult)]=dict(
                durations_days={str(f):{'normal':d*n(f),'minimum_20_blocks':d*max(20,n(f))} for f in (.605,.61,.62,.63)},
                nominal_pct_for_days={str(k):100*(.6+Z(.95)*sd*mult/sqrt(k//d)) for k in (28,84,168,336)})
        out['design'][d]=dict(blocks=len(z),dropped_blocks=dropped,sd=sd,design_factor=sd**2*d*24/iid**2,scenarios=A)
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
