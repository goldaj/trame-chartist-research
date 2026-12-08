"""H1-524: rank clauses and signed transitions."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="a49c5f0624aaaf39435848efdddfa6b24a6a51ec"
def clauses(raw):
    a,b,c=np.moveaxis(raw.reshape(-1,5,3),-1,0)
    distinct=(a!=b)&(a!=c)&(b!=c)
    s=np.sign(b-a)
    same=np.sign(c-b)==s
    return s*distinct*same,s*distinct*~same
def transitions(m,i):
    return np.c_[(m[:,:-1]*i[:,1:]).mean(1),(i[:,:-1]*m[:,1:]).mean(1)]
def semantic(a):
    raw=np.round(a[:,1:,3]-a[:,1:,0],12)
    m,i=clauses(raw);order=[0,2,4,1,3]
    s=np.sign(raw).reshape(-1,5,3)
    margin=np.c_[s.mean(1),s[:,-1,-1]]
    marg=np.c_[margin,m.mean(1),i.mean(1)]
    return margin,marg,transitions(m,i),transitions(m[:,order],i[:,order]),np.c_[m,i]
def check():
    raw=np.array([[0,1,2,0,2,1,1,1,2,2,1,0,1,0,2]])
    m,i=clauses(raw)
    np.testing.assert_equal(m,[[1,0,0,-1,0]])
    np.testing.assert_equal(i,[[0,1,0,0,-1]])
    for a,b in zip(clauses(raw),clauses(raw*2+10)):np.testing.assert_equal(a,b)
    o=[0,2,4,1,3]
    assert np.any(transitions(m,i)!=transitions(m[:,o],i[:,o]))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all()
    for u,v in zip(semantic(f),semantic(y)):np.testing.assert_equal(u,v)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,l,z,w,acc=semantic(a)
    obs=dict(cross=np.c_[l,z],shift=np.c_[l,w],frequencies=l,margins=m)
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
      neutral_rate=float((acc[adj]==0).mean()*2-1),different_transition_words=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_vs_frequencies=int(((pred["cross"]>p)!=(pred["frequencies"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
