"""H1-509: temporal order between high print counts and large mean print size."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="573dd5bc2a682d2238032003309489b0ddda6a6e"
def high(z):
    return z[:,:8][:,::-1]>np.median(z[:,8:],axis=1,keepdims=True)
def join(a,b):
    return np.c_[(a[:,:-1]&b[:,1:]).mean(1),(b[:,:-1]&a[:,1:]).mean(1),(a&b).mean(1)]
def encode(x):
    v,n=x[:,:,0],x[:,:,2];s=np.divide(v,n,out=np.zeros_like(v),where=n>0)
    a,b,c=map(high,(n,s,v));vol=v[:,:8].sum(1)
    flow=np.divide((2*x[:,:8,1]-v[:,:8]).sum(1),vol,out=np.zeros_like(vol),where=vol>0)
    m=np.c_[a.mean(1),b.mean(1),c.mean(1),flow]
    return m,join(a,b),join(a,np.roll(b,3,axis=1)),join(c,b),((v>0)&(n>0)).all(1),a,b
def check():
    check_source()
    v=np.tile([12.,8.,3.,1.],(1,16,1))
    v[0, :8,2]=[4,2,4,2,4,2,4,2]
    w=v.copy();w[0,:8,2]=w[0,:8,2][::-1]
    a,z,_,_,ok,*_=encode(v);b,y,_,_,oo,*_=encode(w)
    assert ok.all() and oo.all() and (z!=y).any()
    np.testing.assert_equal(a,b);np.testing.assert_equal(z,encode(v*np.array([3,3,1,1]))[1])
    tape={i*tr.H1:(3,1,1,1) for i in range(50)};o=np.array([40])*tr.H1
    a,m=window(o-tr.H1,tape,16);tape[40*tr.H1]=(1,0,1,-1)
    b,n=window(o-tr.H1,tape,16);assert m.all() and n.all()
    np.testing.assert_equal(a,b);del tape[39*tr.H1];assert not window(o-tr.H1,tape,16)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    tape,src,bad=load_flows(Path("crossvenue02"));x,ok=window(t-2*tr.H1,tape,16)
    m,z,w,v,pv,a,b=encode(x);ok&=pv
    obs=dict(cross=np.c_[m,z],shift=np.c_[m,w],volume=np.c_[m,v],margins=m)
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
      binance_archive_sha256=src,binance_bad_rows=bad,
      count_high=float(a[adj].mean()),size_high=float(b[adj].mean()),
      words_change_vs_shift=float(np.any(z[adj]!=w[adj],axis=1).mean()),
      mean_transition={k:x[adj].mean(0).tolist() for k,x in (("cross",z),("shift",w),("volume",v))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
