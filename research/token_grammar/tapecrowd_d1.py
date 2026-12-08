"""D1-431: concentrate transaction count over the geometry of another venue."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.s3r_exotic.binance_flows import load_flows,window,check as check_source
PROTOCOL="de1df45f51473a8732297d7ecbf871ac37d67c7a"
def categories(s):
    return np.eye(4)[(s>0).astype(int)+2*(abs(s)>np.median(abs(s),axis=1,keepdims=True))]
def share(a,v):
    x=(a*v[:,:,None]).sum(1)/np.maximum(v.sum(1,keepdims=True),1e-14)
    return (x-a.mean(1))[:,:3]
def feature(s,n,v):
    a=categories(s);m=np.c_[a.mean(1),np.sign(s[:,-1])]
    return m,share(a,n),share(a,np.roll(n,4,axis=1)),share(a,v)
def check():
    check_source();s=np.array([[-1.,2.,-3.,4.]]);n=np.ones_like(s);v=np.ones_like(s)
    a,z,r,w=feature(s,n,v);n[0,0]=4
    b,k,i,e=feature(s,n,v)
    np.testing.assert_equal(a,b);np.testing.assert_equal(w,e);assert np.any(k!=z)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
    tape={int(j):(10,5,7,1) for j in t}
    a,ok=window(o-2*tr.H1,tape,16);tape[o[0]-tr.H1]=(12,4,11,-1)
    b,g=window(o-2*tr.H1,tape,16);assert ok.all() and g.all();np.testing.assert_equal(a,b)
    del tape[o[0]-2*tr.H1];assert not window(o-2*tr.H1,tape,16)[1].any()
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY-2*tr.H1;a,ok=source(ht,hx,o)
    tape,src,bad=load_flows(Path("crossvenue02"));v,mk=window(o,tape,16)
    n=v[:,::-1,2];volume=v[:,::-1,0];ok&=mk&(n.sum(1)>0)&(volume.sum(1)>0)
    s=np.round(a[:,:,3]-a[:,:,0],12);m,z,w,x=feature(s,n,volume)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],volume=np.c_[m,x],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x0 in obs.items():pred[kn][ev]=tr.fit(x0,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,binance_bad_rows=bad,
      absolute_share_excess={k:v[adj].__abs__().mean(0).tolist() for k,v in (("current",z),("rotate",w),("volume",x))},
      difference_vs_volume=float(abs(z[adj]-x[adj]).mean()),different_sign_vs_volume=int((np.sign(z[adj])!=np.sign(x[adj])).any(1).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
