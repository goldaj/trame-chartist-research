"""Vectorized shortest-path dominators of two causal visibility graphs."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.trame_parallel.valid_letter_recover import words,W
from research.token_grammar.wickchoir import read
from research.trame_parallel.valid_midnight_marker import check_midnight

def cuts(a):
    n,w=a.shape
    h=np.c_[np.zeros(n,int),a.cumsum(1)]
    dist=np.full((n,4,w+1),w+1,dtype=np.int8);dist[:,:,0]=0
    mask=np.zeros((n,4,w+1),dtype=np.int16)
    out=np.zeros((n,3),dtype=int)
    for k in range(1,w+1):
        for i in range(k):
            j=np.arange(i+1,k)
            u=(h[:,k,None]-h[:,i,None])*(j-i)-(h[:,j]-h[:,i,None])*(k-i)
            ok=np.stack([(u>0).all(1),(u<0).all(1),(u>=0).all(1),(u<=0).all(1)],axis=1)
            cand=dist[:,:,i]+1
            keep=mask[:,:,i]|((1<<i) if i else 0)
            q=mask[:,:,k];d=dist[:,:,k]
            q[:]=np.where(ok&(cand<d),keep,np.where(ok&(cand==d),q&keep,q))
            d[:]=np.where(ok,np.minimum(d,cand),d)
        u,v,x,y=mask[:,:,k].T
        checks=((u!=0)&(v!=0)&((u&v)==0),(u!=0)&(v!=0),(x!=0)&(y!=0)&((x&y)==0))
        for i,m in enumerate(checks):out[(out[:,i]==0)&m,i]=k
    return out

def compare(z):
    a,b,c=z.T
    assert np.all((a==0)|((b>0)&(a>=b)))
    assert np.all((c==0)|((a>0)&(c>=a)))
    return dict(n=len(a),strict=int((a>0).sum()),coexist=int((b>0).sum()),tolerant=int((c>0).sum()),
        strict_delays=int(((b>0)&(a>b)).sum()),strict_removed=int(((b>0)&(a==0)).sum()),
        tolerant_delays=int(((a>0)&(c>a)).sum()),tolerant_removed=int(((a>0)&(c==0)).sum()),
        strict_lengths=np.bincount(a,minlength=W+1).tolist())

def check():
    w=np.array(np.unravel_index(np.arange(3**W),[3]*W)).T-1
    a=cuts(w);r=compare(a)
    assert tuple(r[k] for k in ("strict","coexist","tolerant","strict_delays","strict_removed","tolerant_delays","tolerant_removed"))==(6372,6543,6238,2016,171,1450,134)
    np.testing.assert_equal(a,cuts(-w))
    for k in range(W+1): np.testing.assert_equal(cuts(w[:,:k]),np.where(a<=k,a,0))
    return r
def run():
    r=check();check_midnight(1577836800)
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,h=read("H1",f,tr.H1);out={}
    for name,get,lag,n in (("hour",lambda:tr.hourly(Path("."),54),3*tr.H1,43800),("day",lambda:tr.daily_record(Path("."),38),2*tr.DAY,1826)):
        dt,_=get();t=dt["t"];assert len(t)==n and t.max()<tr.END
        a,ok=words(ht,h,t-lag);assert ok.all()
        out[name]=compare(cuts(a))
    return dict(fixture=r,monitor=out)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
