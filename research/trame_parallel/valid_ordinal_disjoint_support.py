"""Vectorized disjoint ordinal paths on pinned causal price windows."""
import json,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.triscope import validate_minute_sources
from research.token_grammar.m1_nested_all_orders_h1_1311 import tr,read
def extrema(x):
    def order(w):
        L=np.ones(x.shape,dtype=np.int8);R=L.copy()
        for i in range(1,x.shape[1]):L[:,i]=1+np.max(np.where(w[:,i,None]>w[:,:i],L[:,:i],0),axis=1)
        for i in range(x.shape[1]-2,-1,-1):R[:,i]=1+np.max(np.where(w[:,i,None]<w[:,i+1:],R[:,i+1:],0),axis=1)
        maxL=L.max(1);return maxL,(L+R-1)==maxL[:,None]
    return (*order(x),*order(-x))
def cut(x):
    out=np.zeros((len(x),5))
    for k in range(5,x.shape[1]+1):
        a,A,b,B=extrema(x[:,:k])
        hit=(a>=3)&(b>=3)&~(A&B).any(1)&(out[:,0]==0)
        out[hit]=np.c_[np.full(len(x),k),a,b,A.sum(1),B.sum(1)][hit]
    return out
def fixture():
    x=np.array([[10,9,4,5,10,11,6,6,5,4,12,14],[10,4,14,6,5,11,6,9,10,5,12,4]],float)
    z=cut(x);assert z[:,0].tolist()==[9,0]
    np.testing.assert_array_equal(z,cut(x*3+12))
def run():
    fixture();root=Path(".");f=root/"input"
    pins=validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60);ht,hx=read("H1",f,tr.H1)
    out={}
    for name,get,t,x,lag,step,orig,pad in [("H1",lambda:tr.hourly(root,54),mt,mx,3*tr.H1,900,ht,20*tr.H1),("D1",lambda:tr.daily_record(root,38),ht,hx,2*tr.DAY,6*tr.H1,ht[ht%tr.DAY==0],20*tr.DAY)]:
        ev,ref=get();o=ev["t"];assert o.max()<tr.END
        d=lambda s:int(np.datetime64(s,"s").astype(int))
        train=orig[(orig>=d("2013-01-01"))&(orig<d("2017-01-01")-pad)]
        parts={}
        for tag,O in [("TRAIN",train),("MONITOR",o)]:
            agg=np.zeros(12,dtype=int);n=0;ends=set()
            for batch in range(0,len(O),1024):
                tt=O[batch:batch+1024]
                grid=tt[:,None]-lag-step*np.arange(11,-1,-1)
                j=np.minimum(np.searchsorted(t,grid),len(t)-1);p=x[j,3]
                v=(grid==t[j]).all(1)&(p>0).all(1)&np.isfinite(p).all(1)
                a=cut(p[v]);k=a[:,0].astype(int);n+=int(v.sum())
                for u in range(1,13):agg[u-1]+=(k==u).sum()
                b=k>0
                ends.update((tt[v][b]-lag-step*(12-k[b])).tolist())
            parts[tag]=dict(n=n,closures=int(agg.sum()),distinct_closure_times=len(ends),by_first_prefix=agg.tolist())
        out[name]=dict(parts,reference_sha256=ref)
    return dict(result=out,minute_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
