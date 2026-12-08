"""Decode current vs delayed context interactions on frozen INTERLACE."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
from research.token_grammar.interlace_h1 import token,check as check_parent
PROTOCOL="f918c69f8621b8957dd21a4ddbaf0dbebb9f0c5f"
def context(x):
    return x[:,[0,1,2,6]],x[:,[3,4,5,7]]

def lift(h,l):
    return (h[:,:,None]*l[:,None,:]).reshape(len(l),16)

def lag(t):
    old=t-168*tr.H1
    i=np.minimum(np.searchsorted(t,old),len(t)-1)
    return i,t[i]==old

def check():
    check_parent()
    ab=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
    h=np.tile(ab[:,0:1],(1,4));l=np.tile(ab[:,1:2],(1,4))
    np.testing.assert_equal(lift(h,l)[:,0],[1,-1,-1,1])
    assert np.linalg.matrix_rank(np.c_[np.ones(4),ab,lift(h,l)[:,0]])==4
    t=np.arange(172)*tr.H1
    i,ok=lag(t)
    assert not ok[:168].any() and ok[168:].all()
    np.testing.assert_equal(i[168:],np.arange(4))
    _,ok=lag(t[t!=tr.H1])
    assert (t[t!=tr.H1][~ok][-1]//tr.H1)==169

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    x,_=token(r,True)
    i,valid=lag(t);ok&=ok[i]&valid
    h,l=context(x)
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    raw=np.c_[m,x]
    obs=dict(cross=np.c_[raw,lift(h,l)],stale=np.c_[raw,lift(h[i],l)],linear=raw)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      interaction_features=16,delay_hours=168,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
