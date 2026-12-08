"""D1-426: order-dependent agreement between market and two fee-pressure signs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.s3r_d1.blockclock import native
PROTOCOL="2339f6a170ff3a6f45d15262f41f36e108239ffd"
PIN="d0f9aee7dd93223712a6800768f82b4eed24b716adcce0ac00421b47f4742d43"
def fetch(o,tape,lag):
    days=(o[:,None]//tr.DAY-3-lag-np.arange(8,-1,-1))*tr.DAY
    x=np.array([[tape.get(t,(np.nan,)*3) for t in row] for row in days])
    ok=(np.isfinite(x)&(x>0)).all(axis=(1,2))
    s=np.sign(np.diff(np.log(np.where(ok[:,None,None],x,1.)),axis=1))
    return s,ok
def pack(a,b,c):
    return np.c_[(a*c).mean(1),(b*c).mean(1),(a*b*c).mean(1)]
def check():
    a=np.array([[1,-1,1,-1]]);b=np.ones_like(a)
    assert a.mean()==(-a).mean()
    assert np.any(pack(a,b,a)!=pack(-a,b,a))
    d=tr.DAY;tape={i*d:(1,1+i,2+i) for i in range(10,45)}
    o=np.array([40*d]);a,k=fetch(o,tape,0);assert k.all()
    for i in range(38,45):tape[i*d]=(1,99,99)
    b,z=fetch(o,tape,0);assert z.all();np.testing.assert_equal(a,b)
    del tape[35*d];assert not fetch(o,tape,0)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);day=ht%tr.DAY==0
    market={i:(1.,v,v) for i,v in zip(ht[day],hx[day,3])}
    meta,tape=native(Path("network_sources"),False);assert meta["sha256"]==PIN
    n,a=fetch(t-tr.DAY,tape,0);l,b=fetch(t-tr.DAY,tape,7);m,c=fetch(t-tr.DAY,market,0);ok=a&b&c
    A,B,C=n[:,:,1],n[:,:,2],m[:,:,1];ma,mb,mc=(v.mean(1) for v in (A,B,C))
    z=pack(A,B,C);w=pack(l[:,:,1],l[:,:,2],C);u=np.c_[ma*mc,mb*mc,ma*mb*mc];margins=np.c_[ma,mb,mc]
    obs=dict(cross=np.c_[margins,z],lag=np.c_[margins,w],product_margins=np.c_[margins,u],margins=margins)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,network=meta,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_interactions_vs_lag=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      mean_signed_products={k:v[adj].mean(0).tolist() for k,v in (("current",z),("lag",w),("product_margins",u))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
