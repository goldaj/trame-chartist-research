import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from source_input import FIRST,END,H,read,assets,vec,verdict
SPLIT=1625097600
SEED=20261212
MASK=(1<<32)-1

def packets():
    t,x=read('H1',Path('input'),H)
    j=np.searchsorted(t,END)
    t,x=t[:j],x[:j]
    pin=sha256(t.astype('<i8').tobytes()+x.astype('<f8').tobytes()).hexdigest()
    assert pin=='bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3'
    B={int(z):tuple(v) for z,v in zip(t,x[:,[0,3,4]]) if FIRST-H<=z<END}
    E,pe=assets(Path('triangle864_sources'),'ETHUSDT')
    G,pg=assets(Path('gold803/source'),'PAXGUSDT')
    grid=range(FIRST,END,H)
    return grid,[tuple(vec(m.get(t),m.get(t-H)) for m in (B,E,G)) for t in grid],pe|pg

def unit(seed,hour):
    x=(seed+(hour+1)*0x9e3779b9)&MASK
    x=((x^(x>>16))*0x21f0aaad)&MASK
    x=((x^(x>>15))*0x735a2d97)&MASK
    return (x^(x>>15))/(1<<32)

def stream(grid,rows,hazard=None):
    seen=[set(),set(),set()];age=0
    out=[]
    for t,p in zip(grid,rows):
        if None in p:
            if age:out.append((t,age,'censor'))
            age=0;seen=[set(),set(),set()]
            continue
        age+=1
        for s,v in zip(seen,p):s.add(v)
        good=verdict(seen,'platform') if hazard is None else unit(SEED,t//H)<hazard[age]
        if good or age==8:
            out.append((t,age,'close' if good else 'expire'))
            age=0;seen=[set(),set(),set()]
    if age:out.append((grid[-1]+H,age,'censor'))
    return out

def estimate(events):
    risk=np.zeros(9,int)
    close=np.zeros(9,int)
    for t,age,kind in events:
        risk[1:age+1]+=1
        if kind=='close':close[age]+=1
    return np.divide(close,risk,out=np.zeros(9),where=risk>0),risk,close

def summarize(events):
    e=[n for t,n,k in events if k!='censor']
    dist=np.bincount(e,minlength=9)
    return dict(boundaries=len(e),mean=float(np.mean(e)),histogram=dist.tolist(),
        expire=sum(k=='expire' for t,n,k in events),censor=sum(k=='censor' for t,n,k in events))

if __name__=='__main__':
    hz,_,_=estimate([(i,k,s) for i,(k,s) in enumerate([(2,'close')]*4+[(3,'close')]*2+[(4,'close'),(4,'censor')])])
    np.testing.assert_array_equal(hz[1:6],[0,.5,.5,.5,0])
    grid,P,pins=packets()
    delay=[(None,)*3]+P[:-1]
    cut=(SPLIT-FIRST)//H
    h,risk,close=estimate(stream(grid[:cut],delay[:cut]))
    res={}
    sets={}
    x=grid[cut:]
    for name,p in [('delay',delay[cut:]),('same',P[cut:])]:
        a=stream(x,p);b=stream(x,p,h)
        k=len(x)//2
        for seq,policy in [(a,None),(b,h)]:
            assert [e for e in stream(x[:k],p[:k],policy) if e[0]<x[k]]==[e for e in seq if e[0]<x[k]]
        r,s=map(summarize,(a,b))
        tv=float(.5*np.abs(np.array(r['histogram'])/r['boundaries']-np.array(s['histogram'])/s['boundaries']).sum())
        sets[name]={t for t,n,k in a if k!='censor'}
        res[name]=dict(observations=sum(None not in row for row in p),adaptive=r,witness=s,TV=tv,
                       duration_rel=s['mean']/r['mean']-1)
    jaccard=len(sets['delay']&sets['same'])/len(sets['delay']|sets['same'])
    print(json.dumps(dict(risk=risk.tolist(),close=close.tolist(),hazard=h.tolist(),results=res,jaccard=jaccard),sort_keys=True))
