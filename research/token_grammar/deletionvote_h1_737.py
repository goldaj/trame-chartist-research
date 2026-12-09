"""H1-737: leave-one-hour-out compositional stability."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="74b4655ec7eb589c25922760c8909a6e4ffbce21"
def spans(a):
    prev=np.zeros(a.shape[:-1],dtype=np.int8)
    latest=np.zeros((*prev.shape,4),dtype=np.int8)
    longest=np.zeros_like(latest)
    for s in np.moveaxis(a,-1,0):
        pos=s==1;neg=s==-1
        latest[...,0]=np.where(pos,latest[...,0]+1,0)
        latest[...,1]=np.where(neg,latest[...,1]+1,0)
        alt=np.maximum(latest[...,2],latest[...,3])
        u=1+np.where(prev==-s,alt,0)
        latest[...,2]=np.where(pos,u,0)
        latest[...,3]=np.where(neg,u,0)
        longest=np.maximum(longest,latest)
        prev=s
    return longest.reshape(a.shape[0],8)
def fields(x):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    gl=[];ng=[]
    for i in range(16):
        gl.append(spans(np.concatenate([w[:,:,:i],w[:,:,i+1:]],axis=2)))
        q=w.copy();q[:,:,i]=0;ng.append(spans(q))
    a=np.stack(gl);b=np.stack(ng)
    f=dict(cross=np.c_[m,a.mean(0)/15],nojoin=np.c_[m,b.mean(0)/15],
           intact=np.c_[m,spans(w)/16],margins=m)
    return f,a.std(0).mean(1)/15
def check():
    w=np.tile([1,0,1,-1,1],(1,2,1))
    np.testing.assert_equal(spans(w),[[1,1,3,2,1,1,3,2]])
    np.testing.assert_equal(spans(w[:,:,[0,2,3,4]]),[[2,1,3,2,2,1,3,2]])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();ff,d=fields(f);gg,e=fields(g)
    for k in ff:np.testing.assert_equal(ff[k],gg[k])
    np.testing.assert_equal(d,e)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs,dispersion=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            mean_internal_deletion_dispersion=float(dispersion[adj].mean()),feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

