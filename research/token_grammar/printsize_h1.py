"""Average size per Binance trade, rather than raw volume, as a token modifier."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="59a0085be83edca2536979ced9b6abfd27f3e232"

def size(v,n):
    return np.divide(v,n,out=np.ones_like(v),where=n>0)

def encode(data,stale=None):
    v,n=data[:,:,0],data[:,:,2]
    s=size(v,n)
    def rel(z):
        prior=np.maximum(np.median(z[:,4:],1),1e-14)
        return np.clip(np.log(np.maximum(z[:,:4],1e-14)/prior[:,None]),-2,2)/2
    pr=rel(v);sr=rel(s)
    f=np.divide(2*data[:,:4,1]-v[:,:4],v[:,:4],out=np.zeros_like(pr),where=v[:,:4]>0)
    body=data[:,:4,3]
    clash=body*f<0
    m=np.c_[f.mean(1),f[:,0],body.mean(1),clash.mean(1),pr.mean(1)]
    def amplify(x):
        return np.c_[x.mean(1),(x*f).mean(1),(x*f*clash).mean(1)]
    return m,amplify(sr),amplify(pr),((v>0)&(n>0)).all(1),amplify(rel(size(stale[:,:,0],stale[:,:,2]))) if stale is not None else None

def check():
    check_source()
    x=np.tile([10.,8.,5.,-1.],(1,12,1))
    a,s,v,ok,_=encode(x);x[:,:4,2]/=2.
    b,t,w,g,_=encode(x)
    assert ok.all() and g.all() and not np.array_equal(s,t)
    np.testing.assert_equal(a,b);np.testing.assert_equal(v,w)
    x[:,:,0:2]*=100
    np.testing.assert_allclose(encode(x)[1],t)
    tape={i*tr.H1:(3,1,1,1) for i in range(400)}
    at=np.array([250])*tr.H1
    a,aa=window(at-tr.H1,tape,12);tape[250*tr.H1]=(1,0,1,-1)
    b,bb=window(at-tr.H1,tape,12)
    assert aa.all() and bb.all();np.testing.assert_equal(a,b)
    del tape[249*tr.H1];assert not window(at-tr.H1,tape,12)[1].any()

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    tape,src,bad=load_flows(Path("crossvenue02"));o=t-tr.H1
    x,a=window(o-tr.H1,tape,12);ctl,b=window(o-169*tr.H1,tape,12)
    m,s,v,c,lag=encode(x,ctl);d=((ctl[:,:,0]>0)&(ctl[:,:,2]>0)).all(1)
    ok=a&b&c&d
    obs=dict(cross=np.c_[m,s],volume=np.c_[m,v],stale=np.c_[m,lag],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,binance_bad_rows=bad,
      volume_size_corr=float(np.corrcoef(s[adj,0],v[adj,0])[0,1]),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
