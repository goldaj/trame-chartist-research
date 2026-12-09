"""H1-780: random phase coupling and parameter-controlled baselines."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="695e75101a4518e47feeeef0a4504c850ac42d3f"
def margins(w):
    g=w.reshape(-1,2,4,4)
    return np.concatenate([g.mean(3),abs(g).mean(3)],axis=2)
def project(m):
    rng=np.random.default_rng(780)
    a=rng.standard_normal((96,8)).T/np.sqrt(8)
    b=rng.standard_normal((96,8)).T/np.sqrt(8)
    return m[:,0]@a,m[:,1]@b
def interact(a,b):
    return np.sin(a)*np.sin(b)
def arms(w):
    m=margins(w);base=m.reshape(-1,16);a,b=project(m)
    feats={"fields":base}
    for k in (24,96):
        u,v=a[:,:k],b[:,:k]
        values={"cross":interact(u,v),"even":np.cos(u)*np.cos(v)-1.,
                "add":.5*(np.sin(u)+np.sin(v)),"rotate":interact(u,np.roll(v,5,axis=1))}
        for n,x in values.items():feats[n if k==96 else n+"_24"]=np.c_[base,x/np.sqrt(k)]
    return feats
def check():
    a=np.array([[.2,1.3,1.8]]);b=np.array([[.6,.8,-1.7]])
    np.testing.assert_equal(interact(-a,b),-interact(a,b))
    np.testing.assert_equal(interact(-a,-b),interact(a,b))
    w=np.arange(128).reshape(-1,2,16)%3-1
    f=arms(w)
    np.testing.assert_allclose(f["cross"][:,16:40]*np.sqrt(96),f["cross_24"][:,16:]*np.sqrt(24))
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for k,v in arms(word(f)).items():np.testing.assert_equal(v,arms(word(ff))[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices=arms(word(x).astype(int))
    pred={k:q.copy() for k in ("base",*choices)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        for k,v in choices.items():pred[k][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


