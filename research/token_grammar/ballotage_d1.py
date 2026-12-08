"""D1-427: nearest old words vote on a residual."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="e9621aa3f0eac73352478ff2b45c91e7ad3bea99"
def encode(a):
    return np.sign(np.round(a[:,:,3]-a[:,:,0],12)).astype(np.int8)
def warp(s,o):
    h=s.reshape(-1,2,8)
    return np.take_along_axis(h,(np.arange(8)[None,None,:]-(o//tr.DAY%8)[:,None,None])%8,axis=2).reshape(-1,16)
def neighbors(x,train,ev,k=32):
    ids=np.flatnonzero(train)[::-1]
    d=(x[ev,None,:]!=x[None,ids,:]).sum(2)
    order=np.argsort(d,axis=1,kind="stable")[:,:k]
    return ids[order],np.take_along_axis(d,order,axis=1)
def check():
    x=np.array([[0,1],[1,0],[0,1],[0,1],[1,0]])
    a=np.arange(5)<3
    ids,d=neighbors(x,a,~a,1)
    np.testing.assert_equal(ids[:,0],[2,1]);np.testing.assert_equal(d[:,0],[0,0])
    ids,d=neighbors(np.sort(x,axis=1),a,~a,1)
    np.testing.assert_equal(ids[:,0],[2,2])
    s=np.resize([-1,1,1,0,1,0,0],(3,16))
    np.testing.assert_equal(np.sort(warp(s,np.arange(3)*tr.DAY).reshape(-1,2,8)),np.sort(s.reshape(-1,2,8)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
    targets=np.array([1.,0.,1.,0.,1.])
    q=targets.copy();q[3:]=1-q[3:]
    np.testing.assert_equal(targets[ids],q[ids])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);s=encode(a)
    sorted_s=np.sort(s.reshape(-1,2,8),axis=2).reshape(-1,16)
    obs=dict(cross=s,sorted=sorted_s,rotated=warp(s,t-tr.DAY))
    pred={k:q.copy() for k in ("base","uniform",*obs)};md={k:[] for k in obs}
    adj=np.zeros(len(t),bool);mo=tr.month(t);res=y-q
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():
            i,dist=neighbors(x,train,ev);md[kn].extend(dist[:,0].tolist())
            pred[kn][ev]=np.clip(q[ev]+.5*res[i].mean(1),0,1)
        pred["uniform"][ev]=np.clip(q[ev]+.5*res[train].mean(),0,1)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      min_word_distance_mean={k:float(np.mean(v)) for k,v in md.items()},
      min_word_distance_zero={k:int(v.count(0)) for k,v in md.items()},
      decisions_vs_sorted=int(((pred["cross"]>p)!=(pred["sorted"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
