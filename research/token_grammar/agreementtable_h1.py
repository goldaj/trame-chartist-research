"""H1-702: product-state residual lookup."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="7fb89ab3e9625583557b24a88a833338f399c904"
def fields(x):
    b,w=x.transpose(1,0,2)
    return 1+np.sign(np.c_[b[:,:12].sum(1),b[:,12:].sum(1),
        (b[:,12:]*w[:,12:]).sum(1)]).astype(int)
def code(a):
    return a@np.array([9,3,1])
def table(a,r,b,n):
    counts=np.bincount(a,minlength=n)
    return (np.bincount(a,weights=r,minlength=n)/(counts+30))[b]
def check():
    a=np.indices((3,3,3)).reshape(3,-1).T
    np.testing.assert_equal(code(a),np.arange(27))
    assert table(np.array([1]),np.array([1.]),np.array([0]),3)[0]==0.
    z=np.array([[0,0,0],[0,2,0],[2,0,0],[2,2,0]])
    r=np.array([1.,-1.,-1.,1.])
    assert np.abs(table(code(z),r,code(z),27)).min()>0
    assert all(not table(v,r,v,3).any() for v in z.T)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(f)),fields(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);wx=word(x);a=fields(wx);z=fields(wx[:,:,::-1])
    c=code(a);rev=code(z);f=np.eye(3)[a].reshape(len(t),9)
    pred={k:q.copy() for k in ("base","cross","additive","ridge","reversed")};adj=np.zeros(len(t),bool);mo=tr.month(t);empty=0;lt30=0
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev;r=y[train]-q[train]
        pr=dict(cross=table(c[train],r,c[ev],27),reversed=table(rev[train],r,rev[ev],27),
                additive=np.mean([table(a[train,i],r,a[ev,i],3) for i in range(3)],axis=0))
        for k,v in pr.items():pred[k][ev]=np.clip(q[ev]+.5*v,0,1)
        pred["ridge"][ev]=tr.fit(f,q,y,train,ev)
        n=np.bincount(c[train],minlength=27)[c[ev]];empty+=int((n==0).sum());lt30+=int((n<30).sum())
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      unobserved=empty,less_than_30=lt30,states_observed=int(np.unique(c[adj]).size),
      changed_from_cross={k:int(((v>p)!=(pred["cross"]>p)).sum()) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
