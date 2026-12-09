"""H1-791: signed area of body/wick trajectories, same marginal bars."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="0149ce1a811ef5a13e485cc2da8c1af83e9a3f87"
PERM=[2,0,3,1]
def divide(x,y):
    return np.divide(x,y,out=np.zeros_like(x),where=y>1e-14)
def area(v):
    b,w=v[...,0],v[...,1]
    bp,wp=np.cumsum(b,axis=-1)-b,np.cumsum(w,axis=-1)-w
    return divide((bp*w-wp*b).sum(-1),abs(b).sum(-1)*abs(w).sum(-1))
def axes(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    r=np.round(hi-lo,12)
    b=divide(np.round(cl-op,12),r)
    w=divide(np.round(hi-np.maximum(op,cl)-np.minimum(op,cl)+lo,12),r)
    return np.stack((b,w),axis=2).reshape(-1,4,4,2)
def fields(a):
    v=axes(a)
    m=np.c_[v.mean(2).reshape(-1,8),abs(v).mean(2).reshape(-1,8)]
    t=area(v);u=area(v[:,:,PERM,:])
    return m,t,u
def check():
    v=np.array([[1.,0.],[0.,1.],[0.,0.],[0.,0.]])
    assert area(v)==1 and area(v[::-1])==-1
    np.testing.assert_equal(v.mean(0),v[::-1].mean(0))
    k=np.arange(100)*tr.H1;x=np.tile([[10.,14.,8.,12.,1.],[10.,15.,9.,10.,1.]],(len(k)//2,1));o=k[[80]]
    a,ok=source(k,x,o);x[81:,:4]*=10
    b,g=source(k,x*7,o)
    assert ok.all() and g.all()
    assert np.any(abs(fields(a)[1])>1e-12)
    for i,j in zip(fields(a),fields(b),strict=True):np.testing.assert_allclose(i,j,atol=1e-12)

def run(out):
    check();folder=Path("input");r=Path(".")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(r,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-3*tr.H1)
    m,z,u=fields(a);mats=dict(cross=np.c_[m,z],rotate=np.c_[m,u],unsigned=np.c_[m,abs(z)],margins=m)
    pred={k:q.copy() for k in ("base",*mats)}
    mo=tr.month(t);adj=np.zeros(len(t),bool)
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,x in mats.items():pred[k][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_order=int(np.sum(ok&(abs(z-u)>1e-12).any(1))),
      has_orientation=int(np.sum(ok&(abs(z)>1e-12).any(1))),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
