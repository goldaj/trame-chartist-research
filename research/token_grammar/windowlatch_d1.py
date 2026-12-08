"""Encode a latch that persists between jointly qualified hourly impulses."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="f2f714bcde915cfdad6f1710500f1b3632f3d21f"
def pack(r,v,hold=True):
    hot=(abs(r)>=.5)&(v>=1)
    n=r.shape[1];m=np.where(hot,np.arange(n)[None,:],-1)
    last=np.maximum.accumulate(m,axis=1)
    if hold:
        state=np.where(last>=0,np.sign(np.take_along_axis(r,np.maximum(last,0),axis=1)),0.)
    else:
        state=np.where(hot,np.sign(r),0.)
    age=n-1-last[:,-1]
    return np.c_[state[:,-1],state.mean(1),(np.diff(state,axis=1)!=0).mean(1),state[:,-1]*age/n],hot
def check():
    check_source();r=np.array([[1.,-.1,-1.,.1]]);v=np.ones_like(r)
    a,h=pack(r,v);b,h2=pack(r,v,False)
    np.testing.assert_equal(h,h2)
    np.testing.assert_allclose(a,[[-1.,0.,1/3,-.25]])
    np.testing.assert_allclose(b,[[0.,0.,1.,0.]])
    z,_=pack(r,np.zeros_like(v));np.testing.assert_equal(z,[[0,0,0,0]])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s=np.sign(r);x,h=pack(r,v);f,g=pack(r,v,False);w,j=pack(r,np.roll(v,4,axis=1))
    np.testing.assert_equal(h,g)
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],reset=np.c_[m,f],rotated=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      qualified_hour_pct=float(100*h[adj].mean()),terminal_diff_vs_reset_pct=float(100*(x[adj,0]!=f[adj,0]).mean()),
      window_diff_vs_reset_pct=float(100*np.any(x[adj]!=f[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
