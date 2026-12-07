"""One internal boundary in a fully observed UTC daily word."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="3aed267f2aa0aeeb8eb2e5a42e9fc6b261ff37f9"

def ratio(a,b):
    return np.divide(a,b,out=np.zeros_like(a,dtype=float),where=b>0)

def split(r):
    # Nearest midpoint first; for equal distances, the lower index wins.
    k=np.array(sorted(range(6,19),key=lambda j:(abs(j-12),j)))
    e=np.cumsum(r*r,axis=1)
    dev=ratio(e[:,k-1],e[:,-1:])-k[None,:]/24
    return np.where(e[:,-1]>0,k[np.argmax(np.round(abs(dev),12),axis=1)],12)

def glyph(r,k):
    idx=np.arange(len(r))
    s=np.cumsum(r,axis=1);v=np.cumsum(abs(r),axis=1);e=np.cumsum(r*r,axis=1)
    l=s[idx,k-1]; lv=v[idx,k-1]; le=e[idx,k-1]
    return np.c_[ratio(l,lv),ratio(s[:,-1]-l,v[:,-1]-lv),np.where(e[:,-1]>0,ratio(le,e[:,-1])-k/24,0)]

def check():
    tr.check()
    q=np.zeros((2,24))
    q[0,6]=.02; q[1,17]=.02
    np.testing.assert_array_equal(np.sort(q,axis=1)[0],np.sort(q,axis=1)[1])
    np.testing.assert_array_equal(split(q),[7,17])
    np.testing.assert_array_equal(split(np.zeros((1,24))),[12])
    t=np.arange(1,28)*tr.H1
    x=np.exp(np.cumsum(np.sin(np.arange(len(t)))*.001))
    o=np.array([25*tr.H1])
    a,ok=tr.take(t,x,o,tr.H1,24)
    assert ok.all() and not tr.take(t[1:],x[1:],o,tr.H1,24)[1].any()
    x[-2:]*=13
    b,_=tr.take(t,x*11,o,tr.H1,24)
    np.testing.assert_array_equal(a,b)

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    a,ok=tr.take(ht,hx[:,3],t-tr.DAY,tr.H1,24)
    k=split(a)
    obs=dict(cross=glyph(a,k),fixed=glyph(a,np.full(len(t),12)),mirror=glyph(a,24-k))
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                boundary_counts=np.bincount(k[ok],minlength=25)[6:19].tolist(),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
