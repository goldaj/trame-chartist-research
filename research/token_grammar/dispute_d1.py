"""Model whether a real archived directional disagreement is worth acting on."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import bits
from research.token_grammar.grammarrout_d1 import inventory
from research.token_grammar.margincal_h1 import sigmoid

PROTOCOL="ae0a6a99a4183163c2bdf46fff6a21f8a2d943b3"

def opponent(pool,p):
    mask=(pool>p[:,None])!=(pool[:,[0]]>p[:,None])
    result=np.zeros(len(pool),int)
    vote=np.zeros((len(pool),4))
    vote[:,0]=mask[:,1:].mean(1)
    vote[:,3]=abs(pool[:,0]-p)
    for i in np.flatnonzero(mask.any(1)):
        k=np.flatnonzero(mask[i])
        z=pool[i,k]
        med=np.median(z)
        result[i]=k[np.argmin(abs(z-med))]
        vote[i,1:3]=[abs(z-p[i]).max(),abs(med-p[i])]
    return result,vote

def price(r):
    v=np.abs(r)
    path=np.c_[np.zeros(len(r)),np.cumsum(r[:,-24:],axis=1)]
    compress=(path[:,-1]-path.min(1))/np.maximum(np.ptp(path,axis=1),1e-14)
    return np.c_[r.sum(1)/np.maximum(v.sum(1),1e-14),2*v[:,-24:].sum(1)/np.maximum(v[:,:48].sum(1),1e-14),compress]

def evaluate(z,y,wrong,train,ev):
    o=y[train]
    if o.all() or not o.any(): return np.zeros(ev.sum(),bool)
    raw=z[train]; mu=raw.mean(0); sd=np.maximum(.02,raw.std(0))
    x=np.c_[np.ones(train.sum()),((raw-mu)/sd).clip(-8,8)]
    a=np.c_[np.ones(ev.sum()),((z[ev]-mu)/sd).clip(-8,8)]
    w=np.where(o,.5/o.sum(),.5/(~o).sum())
    l2=np.eye(x.shape[1])*.1
    b=np.zeros(x.shape[1])
    target=wrong[train]
    for _ in range(12):
        h=sigmoid(x@b)
        g=x.T@(w*(h-target))+l2@b
        H=x.T@(x*(w*h*(1-h))[:,None])+l2
        b-=.5*np.linalg.solve(H,g)
    return (a@b)>0

def check():
    a=np.array([[.49,.6,.55,.3],[.6,.65,.7,.52]])
    p=np.full(2,.5)
    k,v=opponent(a,p)
    assert k[0]>0 and k[1]==0 and a[0,k[0]]>.5
    assert not evaluate(v,np.array([False,False]),np.ones(2,bool),np.array([True,False]),np.array([False,True])).any()
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    pool,ids,refs,_=inventory(t,y,p,q)
    before=json.loads(Path("daily335/a/metrics.json").read_text())
    assert refs==before["accepted_cycles"] and len(ids)==41
    other,v=opponent(pool,p)
    wrong=(q>p)!=y
    assert np.all(((pool[np.arange(len(t)),other]>p)!=(q>p))==(other>0))
    ht,hx=read("H1",folder,tr.H1)
    o=t-tr.DAY
    paths,ok=tr.take(ht,hx[:,3],o,tr.H1,72)
    lag,lk=tr.take(ht,hx[:,3],o-7*tr.DAY,tr.H1,72)
    ok&=lk
    contexts=dict(cross=np.c_[v,price(paths)],stale=np.c_[v,price(lag)],vote=v,price=price(paths))
    pred={k:q.copy() for k in ("base",*contexts)}
    route={k:np.zeros(len(t),int) for k in contexts}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t); ix=np.arange(len(t))
    possible=ok&(other>0)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=possible&(t<start-20*tr.DAY); ev=possible&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in contexts.items():
            f=evaluate(z,y,wrong,train,ev)
            selected=np.where(f,other[ev],0)
            route[key][ev]=selected
            pred[key][ev]=pool[ix[ev],selected]
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    repair={key:[int((wrong&((v>p)==y)).sum()),int((~wrong&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable_disagreements=int(adj.sum()),
                all_disagreements=int(possible.sum()),repairs_damages=repair,
                routes={k:dict(Counter(np.asarray(ids)[v].tolist())) for k,v in route.items()},
                logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
