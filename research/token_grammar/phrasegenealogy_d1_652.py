"""D1-652: distinguish age of phrase from its own frequency."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="5f25fbac6287c669a11ab721957f1cbb20ecb842"
def stats(z,past):
    hit=past==z[:,None,:]
    age=np.where(hit,np.arange(1,29)[None,:,None],29).min(1)
    reverse=np.where(hit,np.arange(28,0,-1)[None,:,None],29).min(1)
    return hit.mean(1),age/29,reverse/29
def fields(t,x,ht,hx,valid):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    def encode(v):
        return ((v[:,:,-3:]+1)@np.array([9,3,1])).astype(int)
    # Fetch the 28 exact preceding origins, including before the first evaluation day.
    desired=(t[:,None]-np.arange(1,29)*tr.DAY).ravel()
    unique,idx=np.unique(desired,return_inverse=True)
    old,good=source(ht,hx,unique-tr.DAY-2*tr.H1)
    a=encode(w);b=encode(word(old))[idx].reshape(-1,28,2)
    f,age,reverse=stats(a,b);s=w[:,:,-3:].mean(2)
    base=np.c_[m,f]
    return dict(cross=np.c_[base,age*s],reverse=np.c_[base,reverse*s],frequency=base),valid&good[idx].reshape(-1,28).all(1)
def check():
    a=np.ones((2,2),int);b=np.zeros((2,28,2),int)
    b[0,[0,3]]=1;b[1,[8,11]]=1
    f,p,r=stats(a,b)
    np.testing.assert_equal(f[0],f[1]);np.testing.assert_equal(p[:,0],[1/29,9/29])
    np.testing.assert_equal(r[:,0],[25/29,17/29])
    assert (stats(a,np.zeros_like(b))[1]==1).all()
    ht=np.arange(1000)*tr.H1;hx=np.tile([10.,14.,8.,12.,1.],(1000,1))
    t=ht[[900]];end=t-tr.DAY-2*tr.H1
    x,g=source(ht,hx,end);f,g=fields(t,x,ht,hx,g)
    later=hx.copy();later[ht>end[0],:4]*=10
    xx,h=source(ht,later,end);ff,h=fields(t,xx,ht,later,h)
    assert g.all() and h.all()
    for k in f:np.testing.assert_equal(f[k],ff[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);fs,ok=fields(t,x,ht,hx,ok)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            rows_age_changed=int(np.any(fs["reverse"][adj,-2:]!=fs["cross"][adj,-2:],axis=1).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

