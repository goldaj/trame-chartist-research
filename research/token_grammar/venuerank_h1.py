"""Causal cross-venue rank grammars using each bar's own range."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.twinspan_h1 import load,gather
P="f3b4a90d8a13b20371b232d1252fcf46e1fa641b"

def rank(x):
    d=x[:,:,1]-x[:,:,2]
    return np.round(np.divide(x[:,:,3]-x[:,:,2],d,out=np.full_like(d,.5),where=d>1e-14),12)

def pack(a,b):
    x=rank(a[:,-4:]);y=rank(b[:,-4:])
    e=y-x;f=abs(e);de=np.diff(f,axis=1)
    return np.c_[e.mean(1),e[:,-1],f.mean(1),f[:,-1],de.mean(1),(de<0).mean(1),
                 ((x-.5)*(y-.5)<0).mean(1)]

def check():
    a=np.tile([0.,1.,-1.,0.],(2,12,1));b=a.copy()
    b[0,-1,3]=1;b[1,-1,3]=-1
    assert pack(a,b)[0,1]==.5 and pack(a,b)[1,1]==-.5
    np.testing.assert_equal(pack(a+3,b-4),pack(a,b))
    assert rank(np.zeros_like(a))[0,-1]==.5
    ts=np.arange(20)*tr.H1;x=np.exp(a.reshape(24,4)[:20]);o=ts[[18]]
    before,c=gather(ts,x,o);x[18:]*=5;after,d=gather(ts,x,o)
    assert c.all() and d.all();np.testing.assert_equal(before,after)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"));o=t-tr.H1
    a,m1=gather(ht,hx,o);b,m2=gather(bt,bx,o)
    bo,m3=gather(bt,bx,o-tr.H1)
    x,r_y=rank(a[:,-4:]),rank(b[:,-4:])
    m=np.c_[x.mean(1),r_y.mean(1),x[:,-1],r_y[:,-1]]
    s=pack(a,b);f=pack(a,bo)
    ok=m1&m2&m3
    obs=dict(cross=np.c_[m,s],lagged=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,features in obs.items(): pred[k][ev]=tr.fit(features,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,mean_abs_rank_gap=float(s[adj,2].mean()),mean_abs_lagged_gap=float(f[adj,2].mean()),opposite_half_pct=float(100*s[adj,6].mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
