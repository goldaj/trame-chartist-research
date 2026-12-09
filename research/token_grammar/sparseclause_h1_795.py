"""H1-795: share a clause readout but learn sparse or soft routing."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.signedloop_h1_791 import axes,check as check_axes
PROTOCOL="90aeec96dd947f2c4355dddea083a3f42f9cc3ac"
def descriptor(a):
    v=axes(a)
    k=np.broadcast_to(np.linspace(-1.,1.,4),(len(v),4))[:,:,None]
    return np.concatenate((v.mean(2),abs(v).mean(2),k),axis=2)
def project(x,mode):
    if mode=="uniform":return np.full_like(x,.25)
    if mode=="soft":
        t=np.exp(x-x.max(1,keepdims=True));return t/t.sum(1,keepdims=True)
    s=np.sort(x,axis=1)[:,::-1];c=np.cumsum(s,axis=1);k=np.arange(1,5)
    n=(1+k*s>c).sum(1)
    return np.maximum(x-(c[np.arange(len(x)),n-1]-1)[:,None]/n[:,None],0)
def backward(k,v,mode):
    if mode=="sparse":
        a=k>0
        return a*(v-(v*a).sum(1,keepdims=True)/a.sum(1,keepdims=True))
    if mode=="soft":
        return k*(v-(k*v).sum(1,keepdims=True))
    return np.zeros_like(v)
def learn(x,e,target,mode):
    g0=np.array([0.,0.,1.5,0.,0.]);g=g0.copy();v=np.zeros(5)
    flat=x.reshape(-1,5)
    for _ in range(32):
        att=project(x@g,mode);val=x@v
        err=((att*val).sum(1)-target)/len(x)
        vg=flat.T@(err[:,None]*att).ravel()
        gg=flat.T@(err[:,None]*backward(att,val,mode)).ravel()
        v-=.5*(vg+.01*v);g-=.5*(gg+.01*(g-g0))
    k=project(e@g,mode)
    return (k*(e@v)).sum(1),k,g,v
def check():
    check_axes()
    m=np.array([[0.,.1,.2,2.1],[-.25,.1,.3,0.]])
    v=np.array([[.4,.3,.2,-.4],[.3,.8,.2,-.8]])
    assert project(m,"sparse")[0,3]==1
    for mode in ("uniform","sparse","soft"):
        k=project(m,mode)
        assert k.min()>=0 and np.allclose(k.sum(1),1)
        dx=1e-6
        expected=((project(m+dx*v,mode)-project(m-dx*v,mode))*v).sum(1)/(2*dx)
        np.testing.assert_allclose((backward(k,v,mode)*v).sum(1),expected,atol=1e-8)
    np.testing.assert_allclose((v*project(m,"uniform")).sum(1),v.mean(1))
def run(out):
    check();root=Path(".");folder=root/"input"
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(root,54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-3*tr.H1);x=descriptor(a)
    pred={k:q.copy() for k in ("base","cross","soft","uniform","ridge")}
    mo=tr.month(t);adj=np.zeros(len(t),bool);slots=np.zeros((len(t),4));single=[]
    for h in np.unique(mo):
        start=int(h.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==h)
        if train.sum()<720 or not ev.any():continue
        assert t[train].max()<t[ev].min()
        adj|=ev
        for k,r in (("cross","sparse"),("soft","soft"),("uniform","uniform")):
            resid,w,g,v=learn(x[train],x[ev],y[train]-q[train],r)
            pred[k][ev]=np.clip(q[ev]+.5*resid,0,1)
            if k=="cross":slots[ev]=w
            single.append(np.r_[g,v])
        pred["ridge"][ev]=tr.fit(x.reshape(-1,20),q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      weights_sha256=sha256(np.array(single,dtype="<f8").tobytes()).hexdigest(),
      active_counts=np.bincount((slots[adj]>0).sum(1),minlength=5).tolist(),
      mean_slot_weights=slots[adj].mean(0).tolist(),
      repairs_harms={k:[int(np.sum(((v>p)==y)&((q>p)!=y))),int(np.sum(((v>p)!=y)&((q>p)==y)))] for k,v in pred.items()},
      changed_vs_cross={k:int(np.sum((v>p)!=(pred["cross"]>p))) for k,v in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
