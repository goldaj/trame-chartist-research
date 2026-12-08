from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0a06580fda53cfd3993a471511107deec840c465"
from research.token_grammar.arrivalspan_h1 import parse
PIN="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
def net(o,h,a):
    e=(o[:,None]-np.arange(7,0,-1)*tr.DAY)*1000
    j=np.searchsorted(a,e,side="right")-1
    k=j.clip(0,len(a)-1)
    good=(j>=0).all(1)&(e[:,-1]<=a[-1])
    good&=((e-a[k]>=0)&(e-a[k]<=3*tr.H1*1000)).all(1)
    good&=(h[k[:,-1]]-h[k[:,0]])==(j[:,-1]-j[:,0])
    c=np.diff(j,axis=1)
    u=c[:,-1]/np.maximum(np.median(c[:,-5:-1],axis=1),1)
    v=c[:,-2]/np.maximum(np.median(c[:,:4],axis=1),1)
    return u,v,good
def glyph(s,k):
    n=np.arange(len(s));p=np.c_[np.zeros(len(s)),np.cumsum(s,axis=1)]
    a=np.c_[np.zeros(len(s)),np.cumsum(abs(s),axis=1)]
    p0=p[n,k];a0=a[n,k]
    return np.c_[p0/np.maximum(a0,1e-14),np.sign(s[n,k-1]),(p[:,-1]-p0)/np.maximum(a[:,-1]-a0,1e-14),np.sign(s[:,-1])]
def check():
    s=np.array([[1.]*4+[-1.]*8])
    assert not np.array_equal(glyph(s,np.array([4])),glyph(s,np.array([8])))
    a=np.arange(360)*tr.H1*1000;h=np.arange(len(a));o=np.array([13*tr.DAY])
    b=net(o,h,a);assert b[2].all()
    np.testing.assert_equal(b,net(o,np.r_[h,h[-1]+1],np.r_[a,a[-1]+tr.H1*1000]))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    raw=Path("exotic393/private/tape.csv").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    book,amb=parse(raw);assert len(book)==72693 and not amb
    h=np.array(sorted(book));times=np.array([book[i] for i in h]);assert np.all(np.diff(times)>=0)
    o=t-tr.DAY;u,v,netok=net(o,h,times)
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,o-2*tr.H1)
    ok&=netok
    s=np.round(a[:,-12:,3]-a[:,-12:,0],12)
    z,w,f=(glyph(s,k) for k in (np.where(u>1,4,8),np.where(v>1,4,8),np.full(len(t),6)))
    m=np.c_[np.tanh(u-1),s.sum(1)/np.maximum(abs(s).sum(1),1e-14),np.sign(s[:,-1])]
    obs=dict(cross=np.c_[m,z],lag=np.c_[m,w],fixed=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      arrival_sha256=PIN,fast=int((u[adj]>1).sum()),
      boundary_different_vs_lag=int(((u[adj]>1)!=(v[adj]>1)).sum()),
      decisions_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      on_support=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
