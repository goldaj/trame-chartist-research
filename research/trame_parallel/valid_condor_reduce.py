"""Equivalent batched cyclic boundary for D1-853 (no predictive refit)."""
import itertools as it,json,time
from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar.condorbar_d1_853 import parse
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read

def oracle(v):
    edge=np.sign(v-v[[1,2,0]])
    return abs(((edge>0).sum(axis=1)>=2).astype(int).sum()-((edge<0).sum(axis=1)>=2).astype(int).sum())==3

def reduced(v):
    """Last axes: three objects, three judges."""
    o=np.argsort(v,axis=-2)
    a,b,c=np.moveaxis(np.take_along_axis(v,o,axis=-2),-2,0)
    strict=(a<b)&(b<c)
    parity=(o[...,1,:]-o[...,0,:])%3
    return strict.all(-1)&(parity==parity[...,:1]).all(-1)&(np.sort(o[...,0,:],axis=-1)==np.arange(3)).all(-1)

def batched(z,lagged=False):
    o,h,l,c,v=np.moveaxis(z,-1,0)
    if lagged:v=np.c_[np.zeros(len(v)),v[:,:-1]]
    a=np.stack([abs(c-o),h-l,v],-1)
    triples=np.stack([a[:,:-2],a[:,1:-1],a[:,2:]],-2)
    flags=reduced(triples)
    if lagged:flags[:,0]=False
    return np.where(flags.any(1),flags.argmax(1)+3,0)

def old(z,lag):
    return np.rint(24*np.array([parse(x,"lagged" if lag else "full")[1] for x in z])).astype(int)

def run():
    orders=[x for x in it.product(range(3),repeat=3) if sorted(set(x))==list(range(len(set(x))))]
    assert len(orders)==13
    allv=np.array(list(it.product(orders,repeat=3))).swapaxes(1,2)
    truth=np.array([oracle(v) for v in allv])
    np.testing.assert_array_equal(reduced(allv),truth)
    rng=np.random.default_rng(853)
    cp=rng.integers(10,30,(10000,24,2));o,c=np.moveaxis(cp,-1,0)
    syn=np.stack([o,np.maximum(o,c)+rng.integers(0,8,o.shape),np.minimum(o,c)-rng.integers(0,8,o.shape),c,rng.integers(0,9,o.shape)],-1)
    ht,hx=read("H1",Path("input"),tr.H1)
    day=86400
    t=np.arange(int(np.datetime64("2017-01-01","s").astype(int)),int(np.datetime64("2022-01-01","s").astype(int)),day)
    expect=t[:,None]-2*day-tr.H1*np.arange(23,-1,-1)
    ix=np.searchsorted(ht,expect)
    assert (ht[ix]==expect).all() and len(t)==1826 and t.max()<tr.END
    x=hx[ix]
    assert np.isfinite(x).all()
    counts={}
    for lag in (False,True):
        np.testing.assert_array_equal(old(syn,lag),batched(syn,lag))
        st=time.perf_counter();a=old(x,lag);oldsecs=time.perf_counter()-st
        st=time.perf_counter();b=batched(x,lag);newsecs=time.perf_counter()-st
        np.testing.assert_array_equal(a,b);counts["lagged" if lag else "native"]=int((a>0).sum())
        print(f"lag={lag} old={oldsecs:.6f}s new={newsecs:.6f}s",file=__import__("sys").stderr)
    print(json.dumps({"weak_order_triads":len(allv),"cyclic":int(truth.sum()),"synthetic_windows":len(syn),"real_windows":len(x),"emissions":counts,"code_sha256":sha256(Path(__file__).read_bytes()).hexdigest(),"h1_sha256":tr.SOURCE},sort_keys=True,indent=2))
if __name__=="__main__":run()
