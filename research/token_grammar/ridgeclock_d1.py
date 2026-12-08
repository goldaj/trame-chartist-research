"""D1-628: volume-peak rhythm across four closed four-hour bars."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="106e070bf276443c22b1ecf4e45d2ee9bcfa03b6"
def sourcev(t,x,end):
    a,ok=source(t,x,end)
    want=end[:,None]-np.arange(15,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,want),len(t)-1)
    return a,x[j,4],ok
def tempo(v):
    u=v.reshape(len(v),4,4);total=u.sum(2,keepdims=True)
    p=np.divide(u,total,out=np.zeros_like(u),where=total>0)
    return (p.argmax(2)>=2).astype(int)
def pack(s,t,b,w):
    d=t[:,1:]-s
    return np.c_[(d*b[:,1:]).mean(1),(d*w[:,1:]).mean(1),
        (d*b[:,:-1]>0).mean(1),(d*w[:,:-1]>0).mean(1)]
def fields(x,v):
    b,w=word(x).transpose(1,0,2);z=tempo(v);r=z[:,::-1]
    d,e=(np.sign(c.reshape(len(c),4,4).sum(2)) for c in (b,w))
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            w.mean(1),abs(w).mean(1),w[:,-4:].mean(1),abs(w[:,-4:]).mean(1),z.mean(1),z[:,-1]]
    return dict(cross=np.c_[m,pack(z[:,:-1],z,d,e)],reverse=np.c_[m,pack(r[:,:-1],r,d,e)],
        no_time=np.c_[m,pack(1-z[:,1:],z,d,e)],margins=m)
def check():
    v=np.array([[0.,0.,0.,0.,1.,1.,0.,0.,0.,0.,4.,1.,0.,0.,1.,9.]])
    np.testing.assert_equal(tempo(v),[[0,0,1,1]])
    np.testing.assert_equal(tempo(v*50),tempo(v))
    z=np.array([[1,0,1,0]]);p=pack(z[:,:-1],z,z,z);assert p[0,0]==1/3 and p[0,2]==0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,v,a=sourcev(t,x,o);g=x.copy();g[54:]*=10;h,u,b=sourcev(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f,v),fields(h,u))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,v,ok=sourcev(ht,hx,t-tr.DAY-2*tr.H1)
    fs=fields(i,v);z=tempo(v)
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
      changing_tempos=int((np.diff(z[adj],axis=1)!=0).any(1).sum()),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
