"""Descriptive coincidence of frozen block-level success flags."""
from pathlib import Path
from hashlib import sha256
import json
import sys
import numpy as np
from research.trame_parallel.world_failure_budget import PINS,NAMES


def tally(mask,hit):
    return int(mask.sum()),int((mask&hit).sum())


def controls(a,macro,groups):
    rng=np.random.default_rng(20261210)
    sims=np.zeros((2000,2),dtype=np.int32)
    for k in np.unique(groups):
        block=a[groups==k]; b=macro[groups==k]
        n=len(block)
        idx=np.arange(n)
        shift=rng.integers(n,size=(2,len(sims),1))
        draw1=block[(idx+shift[0])%n,1]
        draw2=block[(idx+shift[1])%n,2]
        assert (draw1.sum(1)==block[:,1].sum()).all()
        assert (draw2.sum(1)==block[:,2].sum()).all()
        flag=draw1&draw2&block[:,0]
        sims[:,0]+=flag.sum(1)
        sims[:,1]+=(flag&b).sum(1)
    return dict(mean=sims.mean(0).tolist(),limits=np.quantile(sims,[.025,.975],axis=0).tolist())


def main(paths):
    fixture=controls(np.array([[True,False,True],[True,True,True]]),
                     np.array([True,False]),np.arange(2))
    assert fixture['limits']==[[1,0],[1,0]]
    out={}
    for (h,n,count,pin),p in zip(PINS,paths,strict=True):
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as d:
            t=d['t'].astype('datetime64[s]')
            assert len(t)==n and (t[1:]>t[:-1]).all() and t.max()<np.datetime64('2022-01-01')
            def ok(m):
                s=d[m+'_mask']; w=d[m+'_payload']
                return (d[m+'_conditional_mask'].argmax(1)==s)&((s!=2)|(d[m+'_conditional_word'].argmax(1)==w))
            a=np.stack([ok(m) for m in NAMES],1)
        macro=a[:,3:].all(1); x=a[:,:3]
        observed=tally(x.all(1),macro)
        assert observed[1]==count
        month=t.astype('datetime64[M]').astype(int)
        clock=t.astype('datetime64[h]').astype(int)%24 if h=='H1' else (t.astype('datetime64[D]').astype(int)+3)%7
        out[h]=dict(n=n,source_sha256=pin,observed=observed,individual=x.sum(0).tolist(),
                    month_only=controls(x,macro,month),month_and_clock=controls(x,macro,month*24+clock))
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main(list(map(Path,sys.argv[1:])))
