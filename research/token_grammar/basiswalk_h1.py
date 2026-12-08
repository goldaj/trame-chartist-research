"""H1-629: relative trajectory crossings, not a quoted spread."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_exotic.binance_full import MONTHS,load_month
PROTOCOL="be7aa207a50988730d0a0f82dd1c6ab80fb06f9e"
def norm(v):return v[:,8:]/np.maximum(np.median(abs(v[:,:8]),axis=1,keepdims=True),1e-10)
def word(a,b):
    s=np.sign(np.round(np.cumsum(a-b,axis=1),12))
    turns=(s[:,1:]*s[:,:-1])<0
    j=turns.argmax(1);m=turns.any(1)
    first=np.where(m,s[np.arange(len(s)),j+1],0)
    confirm=(turns*s[:,1:]*np.sign(np.round(a[:,1:]+b[:,1:],12))).mean(1)
    return np.c_[turns.mean(1),first,confirm]
def check():
    x=np.array([[1.,-2,2,-2,0,0,0,0]])
    b=np.zeros_like(x);z=np.roll(x,-1,axis=1)
    np.testing.assert_equal(np.sort(x),np.sort(z))
    assert word(x,b)[0,0]!=word(z,b)[0,0]
    t=np.arange(80)*tr.H1;q=np.exp(np.arange(80)/1000);o=t[[55]]
    x,a=tr.take(t,q,o-tr.H1,tr.H1,16);q[55:]*=9;y,b=tr.take(t,q,o-tr.H1,tr.H1,16)
    assert a.all() and b.all();np.testing.assert_equal(x,y)
    j=t!=t[53];assert not tr.take(t[j],q[j],o-tr.H1,tr.H1,16)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-2*tr.H1;u,ok=tr.take(ht,hx[:,3],o,tr.H1,16)
    pool={};pins={}
    for month in MONTHS:
        info,v=load_month(Path("crossvenue02"),month,False);assert not pool.keys()&v.keys()
        pool.update(v);pins[month]=info
    bt,bc=map(np.asarray,zip(*sorted(pool.items())))
    v,b=tr.take(bt,bc,o,tr.H1,16);ok&=b
    a,b=norm(u),norm(v)
    d=a-b;net=d.sum(1)
    m=np.c_[net/8,net/np.maximum(abs(d).sum(1),1e-14),(a+b).mean(1),np.sign(a[:,-1]),np.sign(b[:,-1])]
    z=word(a,b);r=word(np.roll(a,3,1),np.roll(b,3,1))
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,r],margins=m,returns=np.c_[m,z[:,:2]])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_sources=pins,with_return=int((z[adj,0]>0).sum()),different_words=int((z[adj]!=r[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
