"""A cut chosen by the previous window's volume clock, before the next window."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a42e53d1ad5a84b7a39a33253c6889e382b0f921"
def takecut(v):
    c=np.cumsum(v,axis=1)
    return np.where(c[:,-1]>0,np.clip((c<c[:,-1,None]/2).sum(1)+1,2,14),8)
def clock(t,v,o):
    h=o[:,None]-np.arange(31,15,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,h),len(t)-1)
    return takecut(v[j]),(t[j]==h).all(1)
def pack(r,k):
    u=np.arange(16)[None,:]<k[:,None]
    return np.c_[(r*u).sum(1)/k,(r*~u).sum(1)/(16-k),
                 (abs(r)*u).sum(1)/k,(abs(r)*~u).sum(1)/(16-k)]
def check():
    v=np.zeros((3,16));v[0,2]=10;v[1,11]=10
    np.testing.assert_equal(takecut(v),[3,12,8])
    t=np.arange(100)*tr.H1;vol=np.ones(100);o=t[[90]]
    a,ok=clock(t,vol,o);vol[75:]*=30
    b,k=clock(t,vol,o);assert ok.all() and k.all();np.testing.assert_equal(a,b)
    r=np.r_[np.ones(8),-np.ones(8)][None,:]
    np.testing.assert_equal(pack(r,np.array([8])),[[1,-1,1,1]])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.H1;a,b0=source(ht,hx,o)
    k,c=clock(ht,hx[:,4],o);j,d=clock(ht,hx[:,4],o-24*tr.H1);ok=b0&c&d
    op,hi,lo,cl=np.moveaxis(a,-1,0);b=np.clip(np.round(cl-op,12)/np.maximum(hi-lo,1e-14),-1,1)
    x=pack(b,k);f=pack(b,np.full(len(t),8));w=pack(b,j)
    m=np.c_[np.sign(b[:,0]),np.sign(b[:,-1]),b.mean(1),abs(b).mean(1)]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],lagged=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      split_hours_mean={a:float(b[adj].mean()) for a,b in (("current",k),("lagged",j))},
      split_diff_vs_fixed_pct=float(100*(k[adj]!=8).mean()),
      split_diff_vs_lagged_pct=float(100*(k[adj]!=j[adj]).mean()),
      split_hour_histograms={a:np.bincount(b[adj],minlength=15).tolist() for a,b in (("current",k),("lagged",j))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
