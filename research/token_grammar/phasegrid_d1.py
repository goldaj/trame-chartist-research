"""D1-614: interday phase-grid grammar."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="df178602bc2be24db876289930ca94c8c5415d97"
def cube(ht,hx,end):
    rows=[source(ht,hx,end-k*tr.DAY) for k in range(7)]
    return np.stack([word(x) for x,_ in rows],1),np.logical_and.reduce([k for _,k in rows])
def cells(x):
    return np.sign(x.reshape(len(x),7,2,4,4).sum(axis=-1))
def drift(z):
    return np.stack([np.roll(z[:,k],k,axis=-1) for k in range(7)],1)
def relation(z):
    p=z[:,:-1]*z[:,1:]
    return np.c_[p[:,0].mean(-1),p.mean(axis=(1,3))]
def check():
    z=np.tile([1,-1,1,-1],(1,7,2,1))
    r=drift(z)
    np.testing.assert_equal(np.sort(r,axis=-1),np.sort(z,axis=-1))
    np.testing.assert_equal(relation(z),np.ones((1,4)))
    np.testing.assert_equal(relation(r),-np.ones((1,4)))
    t=np.arange(200)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(200,1))
    o=t[[175]];z,a=cube(t,x,o);g=x.copy();g[176:,:4]*=10;r,b=cube(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(z,r)
    g=x.copy();g[175,:4]=[12.,14.,8.,10.];r,b=cube(t,g,o)
    np.testing.assert_equal(cells(z)[:,1:],cells(r)[:,1:])
    assert not cube(np.delete(t,175),np.delete(x,175,axis=0),o)[1][0]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=cube(ht,hx,t-tr.DAY-2*tr.H1)
    b,z=x[:,0].transpose(1,0,2);c=cells(x)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1),
            c.mean(axis=(1,3)),abs(c).mean(axis=(1,3))]
    a=relation(c);r=relation(drift(c))
    fs=dict(cross=np.c_[m,a],rotated=np.c_[m,r],margins=m)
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
      width={k:v.shape[1] for k,v in fs.items()},
      changed_features_by_permutation=int(np.any(a!=r,axis=1).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
