"""H1-713: range containment type conditioned closing location."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="52b30f4a02ef21f5d9040c5f98262e4df708b3dd"
def types(hi,lo):
    dh=np.round(np.diff(hi,axis=1),12);dl=np.round(np.diff(lo,axis=1),12)
    proper=(dh!=0)|(dl!=0)
    return ((dh>=0)&(dl<=0)&proper).astype(int)-((dh<=0)&(dl>=0)&proper)
def pack(t,z):
    f=[]
    for i in (-1,1):
        m=t==i;n=np.maximum(1,m.sum(1))
        f.extend([m.mean(1),(m*z).sum(1)/n,(m*abs(z)).sum(1)/n])
    return np.stack(f,axis=1)
def fields(x):
    _,h,l,c=x.transpose(2,0,1);u=types(h,l)[:,:-1]
    amp=np.round(h-l,12);w=np.sign(np.diff(amp,axis=1))[:,:-1];r=np.roll(u,3,axis=1)
    g=(np.maximum(h[:,:-2],h[:,1:-1])+np.minimum(l[:,:-2],l[:,1:-1]))/2
    z=np.sign(np.round(c[:,2:]-g,12))
    b,k=word(x).transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1)]
    f={key:np.c_[m,pack(typ,z)] for key,typ in dict(cross=u,width=w,rotated=r).items()}
    f["margins"]=m
    return f
def check():
    h=np.array([[4.,4.,5.,5.,6.]])
    l=np.array([[1.,2.,1.,1.,2.]])
    np.testing.assert_equal(types(h,l),[[-1,1,0,0]])
    for n in range(2,6):np.testing.assert_equal(types(h[:,:n],l[:,:n]),types(h,l)[:,:n-1])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
    np.testing.assert_equal(fields(f),fields(f+np.log(5.)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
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
      nonempty_nested=int((fs['cross'][adj,8]>0).sum()), nonempty_enclosing=int((fs['cross'][adj,11]>0).sum()),
      feature_rows_changed={k:int(np.any(v[adj,8:]!=fs["cross"][adj,8:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
