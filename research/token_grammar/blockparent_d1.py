"""Attach four-hour words by fine or coarse size."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
from research.token_grammar.parentpath_h1 import parents
PROTOCOL="2b72bec57a2f20915099ac52bae90acfd5f1448b"
SEED=20261208

def features(r,mode):
    x=r.reshape(len(r),4,4)
    net=x.sum(2);sign=np.sign(net);peak=abs(x).max(2)
    if mode=="net":size=abs(net)
    elif mode=="shift":size=peak[:,[2,0,1,3]]
    else:size=peak
    p,z=parents(size)
    s=np.where(p>=0,sign*np.take_along_axis(sign,np.maximum(p,0),1),0)
    gap=np.where(p[:,-1]>=0,(3-p[:,-1])/3,0)
    return np.c_[z.mean(1)/3,z[:,-1]/3,(p<0).mean(1),s.mean(1),s[:,-1],gap],p

def check():
    check_source()
    w=np.array([[4.,-3,0,0,2,0,0,0,0,2,0,0,1,0,0,0]])
    a,p=features(w,"peak");b,q=features(w,"net")
    np.testing.assert_equal(p,[[-1,0,0,2]])
    np.testing.assert_equal(q,[[-1,-1,-1,2]])
    np.testing.assert_equal(features(w*8,"peak")[0],a)
    assert a[0,0]!=b[0,0]

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    c,zc=features(r,"peak");f,zf=features(r,"net");w,zw=features(r,"shift")
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],net=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      terminal_link_changed_vs_net_pct=float(100*(zc[adj,-1]!=zf[adj,-1]).mean()),
      structure={k:dict(depth=float(3*v_[adj,0].mean()),roots_pct=float(100*v_[adj,2].mean()))
         for k,v_ in (("current",c),("net",f),("shuffled",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
