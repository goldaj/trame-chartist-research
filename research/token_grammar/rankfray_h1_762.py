"""H1-762: compare body and wick rank inversions across distance bands."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary

PROTOCOL="bb2092a2d023cd0e0532007b520fe90cce5025f4"
def fields(x):
    o,h,l,c=x.transpose(2,0,1);amp=h-l
    safe=lambda s:np.round(np.divide(s,amp,out=np.zeros_like(s),where=amp>1e-14),12)
    return safe(c-o),safe((h-np.maximum(o,c))-(np.minimum(o,c)-l))
def product(a,b):
    i,j=np.triu_indices(16,1)
    return np.sign(a[:,j]-a[:,i])*np.sign(b[:,j]-b[:,i])
def bands(w):
    i,j=np.triu_indices(16,1);d=j-i
    return np.array([w[:,(d>=a)&(d<=b)].mean(1) for a,b in ((1,2),(3,4),(5,8),(9,15))]).T
def arms(x):
    a,b=fields(x)
    g=np.c_[a.reshape(-1,2,8).mean(2),abs(a.reshape(-1,2,8)).mean(2),b.reshape(-1,2,8).mean(2),abs(b.reshape(-1,2,8)).mean(2)]
    w=product(a,b);z=product(a,np.roll(b,3,axis=1))
    return dict(cross=np.c_[g,bands(w)],displaced=np.c_[g,bands(z)],linked=np.c_[g,bands(abs(w))],
        constant=np.c_[g,np.tile(w.mean(1)[:,None]/2,(1,4))],fields=g),w,z
def check():
    a=np.arange(16)[None,:];b=a.copy()
    assert np.all(product(a,b)==1) and np.all(product(a,b[:,::-1])==-1)
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for a,b,c in zip(fields(f),fields(ff),fields(f+np.log(19))):
        np.testing.assert_equal(a,b);np.testing.assert_equal(a,c)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    choices,w,z=arms(x)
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
      comparison_mix={k:float(np.mean(w[adj]==v)) for k,v in (("ordered",1),("inverted",-1),("tied",0))},
      reordered_fraction=float(np.mean(w[adj]!=z[adj])),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


