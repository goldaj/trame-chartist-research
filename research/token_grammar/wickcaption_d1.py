"""D1-619: frozen prefix coding of body with wick as side information."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="c9950bbd49f70250591735eb29dafaebdcf126b8"
def probs(x):
    b,w=(x+1).transpose(1,0,2);eye=np.eye(3)
    p=eye[b[:,:12]].sum(1)+.5
    cond={}
    for k,j in (("cross",0),("shift",3)):
        wk=eye[np.roll(w[:,:12],j,axis=1)]
        cc=np.einsum("ntw,ntb->nwb",wk,eye[b[:,:12]])+.5
        cc/=cc.sum(2,keepdims=True)
        cond[k]=cc
    return p/p.sum(1,keepdims=True),cond
def fields(x):
    b,w=(x+1).transpose(1,0,2);un,cond=probs(x)
    wk=w[:,12:];bk=b[:,12:]
    zz={k:v[np.arange(len(x))[:,None],wk] for k,v in cond.items()}
    zz["unconditional"]=np.broadcast_to(un[:,None,:],(len(x),4,3))
    f={};diag={}
    for k,z in zz.items():
        bit=-np.log2(np.take_along_axis(z,bk[...,None],axis=-1)[...,0])
        f[k]=np.c_[bit.mean(1),(bit*(bk-1)).mean(1)]
        diag[k]=(bit,(z.argmax(-1)==bk))
    return f,diag
def check():
    z=np.tile(np.arange(16)%3-1,(1,2,1))
    u,q=probs(z)
    np.testing.assert_allclose(q["cross"].sum(-1),1)
    f,_=fields(z);assert f["cross"][0,0]<f["unconditional"][0,0]
    h=z.copy();h[:,:,12:]*=-1
    np.testing.assert_equal(probs(z),probs(h))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(f)),fields(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);i,ok=source(ht,hx,t-tr.DAY-2*tr.H1);x=word(i);b,z=x.transpose(1,0,2)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            z.mean(1),abs(z).mean(1),z[:,-4:].mean(1),abs(z[:,-4:]).mean(1)]
    f,diag=fields(x)
    fs={k:np.c_[m,v] for k,v in f.items()};fs["margins"]=m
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
      descriptive_encoding={k:dict(bits=float(v[0].mean()),map_accuracy=float(v[1].mean()),
            suffix_symbols=int(v[0].size)) for k,v in diag.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      changed_from_cross={k:int(((w>p)!=(pred["cross"]>p)).sum()) for k,w in pred.items() if k!="cross"},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
