"""Frozen interval grammar with an offset, class-balanced square-hinge head."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.spanclause_h1 import pack,gather,hist,check as check_source
PROTOCOL="c52704fc3447057520550fc168ff19351c53e79b"

def hinge(s,q,p,y,train,ev,balanced):
    a=s[train]; mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    target=2*y[train].astype(float)-1
    w=np.ones(len(u))
    if balanced:
        h=np.mean(y[train]);assert 0<h<1
        w=np.where(target>0,.5/h,.5/(1-h))
    off=(q[train]-p[train])/.04
    beta=np.zeros(u.shape[1])
    for _ in range(32):
        resid=np.maximum(1-target*(off+u@beta),0)
        beta-=.1*(-2*(u.T@(w*target*resid))/len(u)+.6*beta)
    return np.clip(q[ev]+.04*np.clip(((s[ev]-mu)/sd)@beta,-1,1),0,1)

def check():
    check_source()
    s=np.tile([-1.,1.],80)[:,None];q=p=np.full(len(s),.5)
    y=s[:,0]>0;t=np.arange(len(s))<100
    a=hinge(s,q,p,y,t,~t,True);assert np.array_equal(a>.5,y[~t]) and np.max(abs(a-.5))<=.04
    y[~t]=~y[~t];np.testing.assert_equal(hinge(s,q,p,y,t,~t,True),a)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=gather(ht,hx,t-tr.H1)
    one,z,_,_=pack(x);two,_,_,_=pack(x,True)
    ret=np.log(x[:,:,3]/x[:,:,0]);amp=np.maximum(np.median(abs(ret),1),1e-14)
    simple=np.c_[np.sign(ret).mean(1),np.clip(ret.sum(1)/amp,-12,12)/12,
                 np.clip(ret[:,-1]/amp,-4,4)/4]
    state=np.c_[simple,hist(z,7)];real=np.c_[state,one];sham=np.c_[state,two]
    pred={k:q.copy() for k in ("base","cross","uniform","permuted","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        pred["cross"][ev]=hinge(real,q,p,y,train,ev,True)
        pred["uniform"][ev]=hinge(real,q,p,y,train,ev,False)
        pred["permuted"][ev]=hinge(sham,q,p,y,train,ev,True)
        pred["ridge"][ev]=tr.fit(real,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    original=Path("exotic442/a/private_predictions.npz")
    with np.load(original) as a:
        np.testing.assert_equal(a["cross"],pred["ridge"])
        np.testing.assert_equal(a["adjustable"],adj)
    res={}
    for k,v in pred.items():
        prev=(q>p)==y;new=(v>p)==y
        res[k]=dict(repairs=int((~prev&new).sum()),harms=int((prev&~new).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=sha256(original.read_bytes()).hexdigest(),h1_sha256=tr.SOURCE,reference_sha256=ref,
      coverage=int(ok.sum()),adjustable=int(adj.sum()),changes=res,pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
