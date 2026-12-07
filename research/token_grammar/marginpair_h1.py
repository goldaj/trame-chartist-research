"""One fixed-budget pairwise margin correction for CUT."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.margincal_h1 import logit, sigmoid

PROTOCOL="ab512c1a533774289a08f232dc3862935f2cc0d6"

def word(a):
    r=a.reshape(-1,4,3)
    v=np.abs(r).sum(2)
    return np.c_[r.sum(2)/np.maximum(v,1e-14),v/np.maximum(v.sum(1,keepdims=True),1e-14),(r>0).mean(2)]

def design(x,y,margin,mode):
    up=np.flatnonzero(y); down=np.flatnonzero(~y)
    if mode=="single":
        ysign=2*y.astype(float)-1
        return x*ysign[:,None],margin*ysign,np.where(y,.5/len(up),.5/len(down))
    n=min(len(up),len(down),2048)
    def pick(k):
        a=k[np.argsort(margin[k],kind="stable")]
        return a[((np.arange(n)+.5)*len(a)/n).astype(int)]
    a,b=pick(up),pick(down)
    if mode=="turn": b=np.roll(b,n//2)
    return x[a]-x[b],margin[a]-margin[b],np.full(n,1/n)

def fit(x,q,p,y,train,ev,mode):
    a=x[train]
    mu=a.mean(0); sd=np.maximum(1.,a.std(0))
    k=y[train]
    if k.all() or not k.any(): return q[ev].copy()
    z,m,w=design((a-mu)/sd,k,logit(q[train])-logit(p[train]),mode)
    beta=np.zeros(x.shape[1])
    for _ in range(50):
        beta+=.15*(z.T@(w*np.maximum(0,1-m-z@beta))-.1*beta)
    return sigmoid(logit(q[ev])+((x[ev]-mu)/sd)@beta)

def check():
    x=np.arange(80,dtype=float)[:,None]%10/10
    q=np.array(np.tile([.60,.55,.50,.45],20)); p=np.full(80,.5)
    y=x[:,0]>.4
    train=np.arange(len(y))<60
    ev=~train
    a=fit(x,q,p,y,train,ev,"pair")
    b=fit(x,q,p,y,train,ev,"single")
    assert a[-1]>=q[ev][-1] and np.max(np.abs(a-b))>1e-5
    y[ev]=~y[ev]
    np.testing.assert_array_equal(a,fit(x,q,p,y,train,ev,"pair"))
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    r,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,12)
    x=word(r)
    pred={key:q.copy() for key in ("base","cross","ridge","single","turn")}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t); pairs=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        pairs.append(min(int(y[train].sum()),int((~y[train]).sum()),2048))
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
        for key,mode in [("cross","pair"),("single","single"),("turn","turn")]:
            pred[key][ev]=fit(x,q,p,y,train,ev,mode)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                pairs_min=min(pairs),pairs_max=max(pairs),repairs_damages=repair,
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
