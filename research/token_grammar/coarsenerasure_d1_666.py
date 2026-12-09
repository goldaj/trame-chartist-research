"""D1-666: signed detours erased by coarse block aggregation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="fa5f93e510671a7d57b5fb285a49d35cd603d9b2"
def ratio(a,b):
    return np.divide(a,b,out=np.zeros_like(a),where=b>0)
def shapes(r):
    a=abs(r).sum(1);m=[];z=[];n=[]
    for k in (2,4,8):
        x=r.reshape(len(r),-1,k);net=np.round(x.sum(2),12);tot=abs(x).sum(2)
        loss=np.maximum(0.,tot-abs(net))
        m.append(ratio(loss.sum(1),a))
        z.append(ratio((loss*np.sign(net)).sum(1),a))
        n.append(ratio((net*abs(net)).sum(1),a*a))
    return np.column_stack(m),np.column_stack(z),np.column_stack(n)
def fields(x):
    r=np.round(np.diff(np.log(x),axis=1),12);a=abs(r).sum(1)
    g,z,n=shapes(r);_,w,_=shapes(np.roll(r,3,axis=1))
    m=np.c_[g,ratio(r.sum(1),a),ratio(r[:,:8].sum(1),a),ratio(r[:,8:].sum(1),a)]
    return dict(cross=np.c_[m,z],rotated=np.c_[m,w],net=np.c_[m,n],margins=m)
def check():
    a=np.array([[2,-1,-2,2]+[0]*12,[2,2,-1,-2]+[0]*12],dtype=float)
    assert a[0].sum()==a[1].sum() and np.array_equal(np.sort(a[0]),np.sort(a[1]))
    assert shapes(a)[1][0,0]!=shapes(a)[1][1,0]
    net=a.reshape(2,-1,2).sum(2)
    np.testing.assert_equal(np.maximum(a,0).sum(1)-np.maximum(net,0).sum(1),
                            np.maximum(-a,0).sum(1)-np.maximum(-net,0).sum(1))
    x=np.exp(np.c_[np.zeros(2),np.cumsum(a/100,axis=1)])
    f=fields(x);g=fields(x*8)
    for k in f:np.testing.assert_equal(f[k],g[k]);assert not fields(np.ones_like(x))[k].any()
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,17);x[54:]*=10;g,b=gather(t,x,o,17)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,17);fs=fields(x)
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
            feature_rows_changed={k:int(np.any(v[adj,6:]!=fs["cross"][adj,6:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

