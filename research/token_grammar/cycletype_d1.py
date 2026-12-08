"""Detect majority ranking cycles among three concurrent views."""
from itertools import combinations
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="ef7ac855ba4c624763bece28a3fcf0bb849d2185"
SEED=20261208

def order(r,v,w):
    n=r.shape[1]//4
    x=np.stack([a[:,:4*n].reshape(len(a),n,4) for a in (r,v,w)],axis=-1)
    return (x[:,:,:,None,:]>x[:,:,None,:,:]).sum(axis=-1)>=2

def features(r,v,w):
    win=order(r,v,w)
    cyc=[]
    for a,b,c in combinations(range(4),3):
        cyc.append((win[:,:,a,b]&win[:,:,b,c]&win[:,:,c,a])|
                   (win[:,:,b,a]&win[:,:,c,b]&win[:,:,a,c]))
    z=np.stack(cyc,axis=-1)
    return (np.c_[z.mean((1,2)),z.any(2).mean(1),z[:,-1].mean(1),z[:,-1,1:].any(1)],
       z,np.c_[win.sum((1,2,3))/(6*win.shape[1]),win[:,-1,3].sum(1)/3])

def wick(t,h,o):
    h_=o[:,None]-(2+np.arange(15,-1,-1))*tr.H1
    i=np.minimum(np.searchsorted(t,h_),len(t)-1)
    vv=h[i]; width=vv[:,:,1]-vv[:,:,2]
    return np.divide(2*vv[:,:,3]-vv[:,:,1]-vv[:,:,2],width,
                     out=np.zeros_like(width),where=width>0)

def check():
    check_source()
    a=np.array([[3,2,1,0.]])
    b=np.array([[1,3,2,0.]])
    c=np.array([[2,1,3,0.]])
    assert features(a,b,c)[1][0,0].tolist()==[True,False,False,False]
    assert not features(a,a,a)[1].any()
    assert not order(a*0,a*0,a*0).any()
    assert order(a[:,:3],b[:,:3],c[:,:3]).shape[1]==0
    t=np.arange(80)*tr.H1;h=np.ones((80,5))
    h[:,1]=3.;h[:,3]=2.5
    k=wick(t,h,t[[62]]);h[61:,3]=2
    np.testing.assert_equal(wick(t,h,t[[62]]),k)
    assert (k==.5).all()

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    w=wick(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    c,zc,edges=features(r,v,w);f,zf,_=features(r,v[:,ii],w)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4,edges]
    obs=dict(cross=np.c_[m,c],shuffled=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cycles={k:dict(triples=int(v_[adj].sum()),windows=int((adj&v_.any((1,2))).sum()))
         for k,v_ in (("current",zc),("shuffled",zf))},
      triples=int(adj.sum())*16,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
