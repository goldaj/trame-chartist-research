"""Compare hourly body votes and four-hour aggregate wick opposition."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import check as check_source
PROTOCOL="0027f94d7e27a12e7c4e914955f797e4236b995a"
SEED=20261208

def glyph(a):
    x=a.reshape(-1,4,4,5)
    body=np.sign(np.round(np.log(x[:,:,:,3]/x[:,:,:,0]),12))
    o=x[:,:,0,0];c=x[:,:,-1,3]
    h=x[:,:,:,1].max(2);l=x[:,:,:,2].min(2)
    wick=np.log(np.minimum(o,c)/l)-np.log(h/np.maximum(o,c))
    return np.sign(body.sum(2)),np.sign(np.round(wick,12))

def source(t,x,origin):
    wanted=(origin-2*tr.H1)[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return (*glyph(x[i]),(t[i]==wanted).all(1))

def dispute(a,b):
    conflict=a*b<0
    return np.c_[conflict.mean(1),(a*conflict).mean(1),a[:,-1]*conflict[:,-1]],conflict

def check():
    check_source()
    t=np.arange(80)*tr.H1
    x=np.tile([10.,14.,9.,11.,1.],(80,1))
    o=t[[62]]
    a,b,ok=source(t,x,o)
    assert ok.all() and (a==1).all() and (b==-1).all()
    assert dispute(a,b)[1].all() and not dispute(a,-b)[1].any()
    x[61:]*=10
    for v,z in zip((a,b,ok),source(t,x*2,o)):np.testing.assert_equal(v,z)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,b,ok=source(ht,hx,t-tr.DAY)
    x,c=dispute(a,b);z,w=dispute(a,b[:,[1,2,0,3]])
    m=np.c_[a.mean(1),b.mean(1),a[:,-1],b[:,-1]]
    obs=dict(cross=np.c_[m,x],permuted=np.c_[m,z],margins=m)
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
      conflict_pct={k:float(100*v[adj].mean()) for k,v in (("current",c),("permuted",w))},
      window_conflict_changed_pct=float(100*np.any(c[adj]!=w[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
