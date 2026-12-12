import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from scipy.special import expit,logit
from source_input import read,H,END
from duration_input import packets,SPLIT
from daily_input import gather,segment
from twin_input import DAY,daily,live_one
from research.token_grammar import triscope as tr

PILOT='c6af815c860a72763615dcfe84dc884f6a9f7211ccf0da4b8a9381fefaefad9d'
TWIN='4995630cc65141550660805def7194a710013ccdaf5331aeeec63c0d5c66a49f'

def pinned(path,want):
    raw=Path(path).read_bytes()
    assert sha256(raw).hexdigest()==want
    return json.loads(raw)
def bump(x,dev):
    u=((np.asarray(x)-dev['mean'])/dev['scale'])@np.asarray(dev['coef'])
    return np.clip(u,-dev['clip'],dev['clip'])*dev['weight']
def point(o,grid,P,t,v,vol,ref,dev):
    assert grid[-1]==o and t[-1]==o
    if len(P)<24 or any(None in p for p in P[-24:]):return None
    if len(t)<21 or np.any(np.diff(t[-21:])!=DAY):return None
    z=segment(grid,P,None)
    local=z[(z[:,0]>o-DAY)&(z[:,0]<=o)] if z.size else np.empty((0,4))
    f=[len(local),*local[:,1:].mean(0)] if len(local) else [0]*4
    m=np.log(v[-1,-1]/v[-2,-1])
    q=live_one(t[-21:],v[-21:],vol[-21:],ref)
    return q,float(expit(logit(q)+bump([m,*f],dev)))

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('twin');ap.add_argument('candidate');args=ap.parse_args()
    ref=pinned(args.twin,TWIN);ref={k:np.asarray(v) if k in ('mean','norm','weights') else v for k,v in ref.items()}
    dev=pinned(args.candidate,PILOT)
    grid,P,_=packets()
    delay=[(None,)*3]+P[:-1]
    cut=(SPLIT-grid[0])//H
    grid,delay=grid[cut:],delay[cut:]
    tt,raw=read('H1',Path('input'),H)
    k=np.searchsorted(tt,END)
    t,p=daily(tt[:k]-H,raw[:k,3]);tv,v=daily(tt[:k]-H,raw[:k,4])
    np.testing.assert_array_equal(t,tv)
    days=[s for s in grid if s%DAY==0]
    batch=gather(grid,delay,days,None)
    record,pin=tr.daily_record(Path('.'),38)
    assert pin=='d3a7e4f0c5a511cc44ee367ad127800241e4e583b856468f699481f81c94ec2b'
    end,y,prior,q=(record[k] for k in ('t','y','prior','additive'))
    eligible=(end-DAY>=SPLIT)&(end<END)&np.array([t-DAY in batch for t in end])
    end,y,prior,q=(p[eligible] for p in (end,y,prior,q))
    assert len(y)==147 and np.all(prior==ref['prior'])
    bb=[];ss=[];base=[];miss=0
    for target,label,baseline in zip(end,y,q):
        o=target-DAY
        i=np.searchsorted(t,o)
        gi=(o-grid[0])//H+1
        future=np.searchsorted(t,target)
        assert t[future]==target and (p[future,-1]>p[i,-1])==label
        m=np.log(p[i,-1]/p[i-1,-1])
        bb.append(float(expit(logit(baseline)+bump([m,*batch[o][1]],dev))))
        a,b=point(o,grid[:gi],delay[:gi],t[:i+1],p[:i+1],v[:i+1],ref,dev)
        base.append(a);ss.append(b)
        if miss==0:
            muted=delay[:gi-1]+[(None,)*3]
            assert point(o,grid[:gi],muted,t[:i+1],p[:i+1],v[:i+1],ref,dev) is None
            miss=1
    np.testing.assert_allclose(q,base,rtol=0,atol=1e-12)
    np.testing.assert_allclose(bb,ss,rtol=0,atol=1e-12)
    np.testing.assert_array_equal(np.array(bb)>prior,np.array(ss)>prior)
    ok=(np.array(ss)>prior)==y;baseok=(q>prior)==y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    assert int((ok&~baseok).sum())==9 and int((~ok&baseok).sum())==5
    print(json.dumps(dict(n=len(y),max_proba_gap=float(np.max(abs(np.array(bb)-ss))),
       max_twin_gap=float(np.max(abs(np.array(base)-q))),BA=float(w@ok),
       brier=float(np.mean((np.array(ss)-y)**2)),missing_cases_rejected=miss)))
